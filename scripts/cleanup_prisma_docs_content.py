#!/usr/bin/env python3
"""Remove Prisma documentation content and retain the Kumo Docs structure."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "apps/docs/content/docs"
INDEX = DOCS / "(index)"
SIDEBAR = ROOT / "apps/docs/src/lib/sidebar-sections.tsx"
BACKUP_ROOT = ROOT / ".migration-backups"

PRISMA_DIRS = [
    "accelerate",
    "ai",
    "cli",
    "composer",
    "compute",
    "console",
    "guides",
    "local-development",
    "orm",
    "postgres",
    "query-insights",
    "rest-api",
    "storage",
    "studio",
]

INDEX_PRISMA_DIRS = [
    "prisma-orm",
    "prisma-postgres",
    "v7",
]

KUMO_DIRS = ["shark", "turalyon", "melon"]

SIDEBAR_REPLACEMENT = '''export const sidebarSectionGroups: SidebarSectionGroup[] = [
  {
    heading: "Kumo",
    sections: [
      { url: "/shark" },
      { url: "/turalyon" },
      { url: "/melon" },
    ],
  },
];

/** Flat list of every section URL in the grouped hierarchy. */
export const sidebarSectionUrls: string[] = sidebarSectionGroups.flatMap((group) =>
  group.sections.map((section) => section.url),
);
'''

HOME_BODY = """# Kumo Documentation

Welcome to Kumo Docs.

## Projects

- [Shark](/shark)
- [Turalyon](/turalyon)
- [Melon](/melon)
"""


def log(message: str) -> None:
    print(message)
    with (ROOT / "1.txt").open("a", encoding="utf-8") as stream:
        stream.write(message + "\n")


def read_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as stream:
        value = json.load(stream)
    if not isinstance(value, dict):
        raise ValueError(f"Expected JSON object: {path}")
    return value


def write_json(path: Path, value: dict) -> None:
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def filter_pages(meta: dict, removed_names: set[str]) -> dict:
    pages = meta.get("pages")
    if not isinstance(pages, list):
        raise ValueError("meta.json must contain a pages array")

    filtered = []
    for entry in pages:
        if not isinstance(entry, str):
            filtered.append(entry)
            continue

        normalized = entry.lstrip("./")
        first = normalized.split("/", 1)[0]
        if first not in removed_names:
            filtered.append(entry)

    meta["pages"] = filtered
    return meta


def update_homepage(path: Path) -> str:
    original = path.read_text(encoding="utf-8")

    match = re.match(r"\A(---\s*\n.*?\n---\s*\n)(.*)\Z", original, re.S)
    if not match:
        raise ValueError(f"Homepage has no valid YAML frontmatter: {path}")

    frontmatter, _ = match.groups()
    lines = frontmatter.splitlines()

    replacements = {
        "title": "Kumo Documentation",
        "metaTitle": "Kumo Documentation",
        "metaDescription": "Documentation for Kumo projects and libraries.",
        "description": "Documentation for Kumo projects and libraries.",
        "url": "/",
    }

    found = set()
    updated = []
    for line in lines:
        key_match = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):", line)
        if key_match and key_match.group(1) in replacements:
            key = key_match.group(1)
            updated.append(f'{key}: "{replacements[key]}"')
            found.add(key)
        else:
            updated.append(line)

    for key in ("title", "metaTitle", "metaDescription", "url"):
        if key not in found:
            updated.insert(-1, f'{key}: "{replacements[key]}"')

    return "\n".join(updated) + "\n" + HOME_BODY


def update_sidebar(path: Path) -> str:
    source = path.read_text(encoding="utf-8")

    start = source.find(
        "export const sidebarSectionGroups: SidebarSectionGroup[] = ["
    )
    if start < 0:
        raise ValueError("sidebarSectionGroups declaration not found")

    end_marker = "/** Flat list of every section URL in the grouped hierarchy. */"
    end = source.find(end_marker, start)
    if end < 0:
        raise ValueError("sidebarSectionUrls marker not found")

    # Replace both exported navigation data declarations, preserving imports
    # and the SidebarSectionGroup interface above them.
    flat_end = source.find(");", end)
    if flat_end < 0:
        raise ValueError("sidebarSectionUrls declaration end not found")

    flat_end += 2
    return source[:start] + SIDEBAR_REPLACEMENT.rstrip() + source[flat_end:]


def validate() -> list[Path]:
    required = [
        DOCS / "meta.json",
        INDEX / "meta.json",
        INDEX / "index.mdx",
        SIDEBAR,
    ]
    required.extend(DOCS / name / "meta.json" for name in KUMO_DIRS)

    missing = [path for path in required if not path.is_file()]
    if missing:
        raise FileNotFoundError(
            "Required files are missing:\n" +
            "\n".join(f"  - {path.relative_to(ROOT)}" for path in missing)
        )

    for name in KUMO_DIRS:
        read_json(DOCS / name / "meta.json")

    read_json(DOCS / "meta.json")
    read_json(INDEX / "meta.json")

    return required


def build_changes() -> tuple[dict[Path, str], list[Path]]:
    """Return text replacements and directories to remove."""
    validate()

    changes: dict[Path, str] = {}

    root_meta_path = DOCS / "meta.json"
    root_meta = read_json(root_meta_path)
    changes[root_meta_path] = json.dumps(
        filter_pages(root_meta, set(PRISMA_DIRS)),
        ensure_ascii=False,
        indent=2,
    ) + "\n"

    index_meta_path = INDEX / "meta.json"
    index_meta = read_json(index_meta_path)
    changes[index_meta_path] = json.dumps(
        filter_pages(index_meta, set(INDEX_PRISMA_DIRS)),
        ensure_ascii=False,
        indent=2,
    ) + "\n"

    homepage_path = INDEX / "index.mdx"
    changes[homepage_path] = update_homepage(homepage_path)

    changes[SIDEBAR] = update_sidebar(SIDEBAR)

    directories = [
        DOCS / name
        for name in PRISMA_DIRS
        if (DOCS / name).exists()
    ]
    directories.extend(
        INDEX / name
        for name in INDEX_PRISMA_DIRS
        if (INDEX / name).exists()
    )

    return changes, directories


def backup_targets(
    backup_dir: Path,
    changes: dict[Path, str],
    directories: list[Path],
) -> None:
    for path in changes:
        relative = path.relative_to(ROOT)
        destination = backup_dir / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, destination)

    for path in directories:
        relative = path.relative_to(ROOT)
        destination = backup_dir / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(path, destination)


def restore_backup(backup_dir: Path) -> None:
    if not backup_dir.is_dir():
        raise FileNotFoundError(f"Backup directory not found: {backup_dir}")

    for source in backup_dir.rglob("*"):
        if not source.is_file():
            continue

        relative = source.relative_to(backup_dir)
        destination = ROOT / relative
        destination.parent.mkdir(parents=True, exist_ok=True)

        if destination.exists():
            if destination.is_dir():
                shutil.rmtree(destination)
            else:
                destination.unlink()

        shutil.copy2(source, destination)

    log(f"Rollback restored from: {backup_dir}")


def apply_changes(
    changes: dict[Path, str],
    directories: list[Path],
    backup_dir: Path,
) -> None:
    backup_targets(backup_dir, changes, directories)
    log(f"Backup created: {backup_dir.relative_to(ROOT)}")

    try:
        for path, content in changes.items():
            path.write_text(content, encoding="utf-8")
            log(f"UPDATED {path.relative_to(ROOT)}")

        for path in directories:
            shutil.rmtree(path)
            log(f"REMOVED {path.relative_to(ROOT)}")

    except Exception:
        log("ERROR: operation failed; restoring backup")
        restore_backup(backup_dir)
        raise


def main() -> int:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--rollback", metavar="BACKUP_DIR")
    args = parser.parse_args()

    if args.rollback:
        backup_dir = Path(args.rollback)
        if not backup_dir.is_absolute():
            backup_dir = ROOT / backup_dir
        restore_backup(backup_dir)
        return 0

    changes, directories = build_changes()

    log("===== Prisma Docs content cleanup =====")
    log(f"Repository: {ROOT}")
    log("Files to update:")
    for path in changes:
        log(f"  UPDATE {path.relative_to(ROOT)}")

    log("Directories to remove:")
    for path in directories:
        log(f"  REMOVE {path.relative_to(ROOT)}")

    log("Directories to preserve:")
    for name in KUMO_DIRS:
        log(f"  KEEP apps/docs/content/docs/{name}")

    if args.dry_run:
        log("DRY RUN: no files changed.")
        return 0

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup_dir = BACKUP_ROOT / f"prisma-content-{timestamp}"

    apply_changes(changes, directories, backup_dir)
    log("Cleanup completed.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)