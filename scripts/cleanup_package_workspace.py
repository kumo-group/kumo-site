
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import copy
import json
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
LOG = ROOT / "1.txt"
EXPECTED_BRANCH = "feat/package_realease_dev"

REMOVE_PATHS = [
    "composer",
    "module.ts",
    "prisma.config.ts",
    "turbo.json",
    "COMPOSER.md",
    "COMPOSER_FINDINGS.md",
    "COMPUTE_CUTOVER_REMEDIATION.md",
    ".env.example",
    "vercel.json",
    "patches",
]

REMOVE_WORKFLOWS = [
    "blog-posthog-tiles.yml",
    "blog-sync-search.yml",
    "blog-test.yml",
    "composer.yml",
    "docs-bump-prisma-versions.yml",
    "docs-prose.yml",
    "docs-sync-search.yml",
    "docs-test.yml",
    "error-reference-check.yml",
    "indexnow.yml",
    "prisma-deploy.yml",
    "site-sync-search.yml",
    "site-test.yml",
    "sync-error-reference-docs.yml",
    "sync-extensions-catalog.yml",
    "sync-management-api-docs.yml",
    "ui-test.yml",
]


def log(message):
    print(message)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(message + "\n")


def run(command):
    log("$ " + " ".join(command))
    result = subprocess.run(
        command,
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    if result.stdout:
        with LOG.open("a", encoding="utf-8") as f:
            f.write(result.stdout)
        print(result.stdout, end="")
    if result.returncode:
        raise RuntimeError(
            f"Command failed with exit code {result.returncode}: {command}"
        )


def check_branch():
    branch = subprocess.check_output(
        ["git", "branch", "--show-current"],
        cwd=ROOT,
        text=True,
    ).strip()

    if branch != EXPECTED_BRANCH:
        raise RuntimeError(
            f"Wrong branch: {branch!r}; expected {EXPECTED_BRANCH!r}"
        )


def get_package_manifests():
    packages_dir = ROOT / "packages"
    manifests = sorted(packages_dir.glob("*/package.json"))

    if len(manifests) != 3:
        raise RuntimeError(
            f"Expected 3 package manifests (plus root workspace), found {len(manifests)}:\n"
            + "\n".join(str(p.relative_to(ROOT)) for p in manifests)
        )

    for manifest in manifests:
        data = json.loads(manifest.read_text(encoding="utf-8"))
        log(f"  workspace: {data.get('name', manifest.parent.name)}")

    return manifests


def parse_yaml_sections(content):
    lines = content.splitlines()
    sections = []
    current_key = None
    current_lines = []

    for line in lines:
        if line and not line[0].isspace() and re.match(
            r"^[A-Za-z_][A-Za-z0-9_-]*:", line
        ):
            if current_key is not None:
                sections.append((current_key, current_lines))
            current_key = line.split(":", 1)[0]
            current_lines = [line]
        elif current_key is not None:
            current_lines.append(line)
        elif line.strip():
            raise RuntimeError(f"Unsupported YAML top-level line: {line}")

    if current_key is not None:
        sections.append((current_key, current_lines))

    return sections


def build_workspace_yaml():
    workspace_file = ROOT / "pnpm-workspace.yaml"
    original = workspace_file.read_text(encoding="utf-8")
    sections = dict(parse_yaml_sections(original))

    if "catalog" not in sections:
        raise RuntimeError("Cannot find original default catalog")

    manifests = [ROOT / "package.json"]
    manifests.extend(get_package_manifests())

    required = set()

    for manifest in manifests:
        data = json.loads(manifest.read_text(encoding="utf-8"))

        for section in (
            "dependencies",
            "devDependencies",
            "peerDependencies",
            "optionalDependencies",
        ):
            for name, spec in data.get(section, {}).items():
                if spec == "catalog:":
                    required.add(name)

    catalog_entries = {}

    for line in sections["catalog"][1:]:
        match = re.match(
            r'^\s{2}("[^"]+"|\'[^\']+\'|[^:]+):\s*(.*?)\s*$',
            line,
        )
        if match:
            name = match.group(1).strip("\"'")
            catalog_entries[name] = match.group(2)

    missing = sorted(required - catalog_entries.keys())
    if missing:
        raise RuntimeError(
            "Missing catalog entries:\n"
            + "\n".join(f"  - {name}" for name in missing)
        )

    result = [
        "packages:",
        '  - "packages/*"',
        "",
        "catalog:",
    ]

    for name in sorted(required):
        result.append(f'  "{name}": {catalog_entries[name]}')

    result.append("")

    # 保留其他仍然有效的 workspace 配置。
    for key, lines in parse_yaml_sections(original):
        if key in ("packages", "catalog", "patchedDependencies"):
            continue

        # 移除 Composer 专属 override。
        if key == "overrides":
            lines = [
                line for line in lines
                if "@prisma/composer-cli" not in line
            ]

        # 移除 Composer 专属 release-age 排除项。
        if key == "minimumReleaseAgeExclude":
            lines = [
                line for line in lines
                if "@prisma/composer" not in line
            ]

        result.extend(lines)
        result.append("")

    return "\n".join(result).rstrip() + "\n"


def build_root_package():
    path = ROOT / "package.json"
    data = json.loads(path.read_text(encoding="utf-8"))

    data["name"] = "kumo-packages-workspace"
    data["private"] = True
    data["type"] = "module"

    data["scripts"] = {
        "build": "pnpm --recursive --sort --if-present run build",
        "check": "pnpm --recursive --if-present run check",
        "test": "pnpm --recursive --if-present run test",
        "types:check": "pnpm --recursive --if-present run types:check",
        "clean": "pnpm --recursive --if-present run clean",
    }

    data.pop("dependencies", None)
    data["devDependencies"] = {
        "oxfmt": "catalog:",
        "oxlint": "catalog:",
    }

    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def collect_targets():
    targets = [
        ROOT / "package.json",
        ROOT / "pnpm-workspace.yaml",
        ROOT / "pnpm-lock.yaml",
    ]

    for relative in REMOVE_PATHS:
        targets.append(ROOT / relative)

    workflow_dir = ROOT / ".github" / "workflows"
    for name in REMOVE_WORKFLOWS:
        targets.append(workflow_dir / name)

    return targets


def create_backup(targets):
    backup_root = Path(tempfile.mkdtemp(prefix="kumo-workspace-backup-"))

    for index, target in enumerate(targets):
        if not target.exists():
            continue

        backup = backup_root / str(index)

        if target.is_dir():
            shutil.copytree(target, backup)
        else:
            backup.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(target, backup)

    return backup_root


def restore_backup(targets, backup_root):
    for index, target in enumerate(targets):
        backup = backup_root / str(index)

        if target.is_dir():
            shutil.rmtree(target)

        elif target.exists():
            target.unlink()

        if not backup.exists():
            continue

        target.parent.mkdir(parents=True, exist_ok=True)

        if backup.is_dir():
            shutil.copytree(backup, target)
        else:
            shutil.copy2(backup, target)


def cleanup_files():
    for relative in REMOVE_PATHS:
        target = ROOT / relative

        if not target.exists():
            continue

        if target.is_dir():
            shutil.rmtree(target)
            log(f"  removed directory: {relative}")
        else:
            target.unlink()
            log(f"  removed file: {relative}")

    for name in REMOVE_WORKFLOWS:
        target = ROOT / ".github" / "workflows" / name

        if target.exists():
            target.unlink()
            log(f"  removed workflow: {name}")


def main():
    LOG.write_text(
        f"Package workspace cleanup\nStarted: {datetime.now().isoformat()}\n",
        encoding="utf-8",
    )

    backup_root = None
    targets = []

    try:
        log("[Preflight] Checking branch and workspace")

        check_branch()
        manifests = get_package_manifests()

        if not (ROOT / "pnpm-lock.yaml").exists():
            raise RuntimeError("pnpm-lock.yaml not found")

        # 在修改文件之前完成所有配置生成和检查。
        workspace_content = build_workspace_yaml()
        package_content = build_root_package()

        targets = collect_targets()
        backup_root = create_backup(targets)

        log("[1/4] Replacing root package configuration")

        (ROOT / "package.json").write_text(
            package_content, encoding="utf-8"
        )
        (ROOT / "pnpm-workspace.yaml").write_text(
            workspace_content, encoding="utf-8"
        )

        log("[2/4] Removing application and Composer files")
        cleanup_files()

        log("[3/4] Regenerating workspace lockfile")

        run([
            "pnpm",
            "install",
            "--lockfile-only",
            "--ignore-scripts",
        ])

        log("[4/4] Verifying workspace configuration")

        final_manifests = sorted(
            (ROOT / "packages").glob("*/package.json")
        )

        if len(final_manifests) != len(manifests):
            raise RuntimeError("Workspace package count changed")

        final_yaml = (ROOT / "pnpm-workspace.yaml").read_text(
            encoding="utf-8"
        )

        if "patchedDependencies:" in final_yaml:
            raise RuntimeError("Unexpected patchedDependencies section")

        if '  - "packages/*"' not in final_yaml:
            raise RuntimeError("Packages workspace declaration missing")

        log("SUCCESS: package workspace cleanup completed.")

        shutil.rmtree(backup_root)
        backup_root = None

    except Exception as exc:
        log(f"ERROR: {exc}")

        if backup_root is not None:
            log("Restoring modified files...")
            restore_backup(targets, backup_root)
            shutil.rmtree(backup_root)
            log("Rollback completed.")

        sys.exit(1)


if __name__ == "__main__":
    main()
