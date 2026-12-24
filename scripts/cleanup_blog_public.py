
#!/usr/bin/env python3
from pathlib import Path
import argparse
import shutil
import tempfile
import json
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "apps/blog/public"
LOG = ROOT / "scripts/1.txt"

KEEP = {
    "2026-in-review-claude-dropped-my-database",
    "building-the-stack-for-the-next-million-products",
    "prisma-compute-generally-available",
    "prisma-orm-8-closes-330-most-requested-issues",
    "host-a-test-version-without-replacing-production",
    "authors",
    "logo",
}


def log(message):
    print(message, flush=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(message + "\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--rollback")
    args = parser.parse_args()

    LOG.parent.mkdir(parents=True, exist_ok=True)
    LOG.write_text("", encoding="utf-8")

    if args.rollback:
        backup = Path(args.rollback).resolve()
        manifest = json.loads(
            (backup / "manifest.json").read_text(encoding="utf-8")
        )
        for relative in manifest["targets"]:
            relative = Path(relative)
            if relative.is_absolute() or ".." in relative.parts:
                raise RuntimeError(f"Unsafe path: {relative}")

            source = backup / "files" / relative
            target = ROOT / relative

            if target.exists():
                raise RuntimeError(f"Target already exists: {target}")

            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(source, target, symlinks=True)
            log(f"RESTORED {relative}")
        return

    if not PUBLIC.is_dir():
        raise RuntimeError(f"Public directory not found: {PUBLIC}")

    targets = sorted(
        (
            p for p in PUBLIC.iterdir()
            if p.is_dir()
            and not p.is_symlink()
            and p.name not in KEEP
        ),
        key=lambda p: p.name,
    )

    log("===== BLOG PUBLIC CLEANUP =====")
    log(f"Keep directories: {', '.join(sorted(KEEP))}")
    log(f"Delete directories: {len(targets)}")

    for path in targets:
        log(f"DELETE {path.relative_to(ROOT)}")

    if not args.apply:
        log("DRY RUN: nothing deleted. Use --apply to execute.")
        return

    backup = Path(tempfile.mkdtemp(prefix="prisma-blog-public-"))
    manifest = {
        "created_at": datetime.now().astimezone().isoformat(),
        "targets": [str(p.relative_to(ROOT)) for p in targets],
    }

    for path in targets:
        relative = path.relative_to(ROOT)
        destination = backup / "files" / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(path, destination, symlinks=True)

    (backup / "manifest.json").write_text(
        json.dumps(manifest, indent=2),
        encoding="utf-8",
    )

    log(f"Backup: {backup}")

    try:
        for path in targets:
            log(f"Removing {path.name}")
            shutil.rmtree(path)

        remaining = [
            p.name for p in PUBLIC.iterdir()
            if p.is_dir() and not p.is_symlink() and p.name not in KEEP
        ]
        if remaining:
            raise RuntimeError(f"Unexpected remaining directories: {remaining}")

        log("Public cleanup completed.")

    except Exception:
        log("ERROR: restoring backup.")
        for relative in manifest["targets"]:
            relative = Path(relative)
            source = backup / "files" / relative
            target = ROOT / relative
            if not target.exists():
                shutil.copytree(source, target, symlinks=True)
        raise


if __name__ == "__main__":
    main()
