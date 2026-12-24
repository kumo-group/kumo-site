
#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import shutil
import sys
import tempfile
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent

BLOG_CONTENT = ROOT / "apps/blog/content/blog"
BLOG_PUBLIC = ROOT / "apps/blog/public"

LOG_FILE = ROOT / "scripts/1.txt"

KEEP = {
    "2026-in-review-claude-dropped-my-database",
    "building-the-stack-for-the-next-million-products",
    "prisma-compute-generally-available",
    "prisma-orm-8-closes-330-most-requested-issues",
    "host-a-test-version-without-replacing-production",
}


def log(message: str) -> None:
    print(message, flush=True)
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(message + "\n")


def is_real_directory(path: Path) -> bool:
    return path.is_dir() and not path.is_symlink()


def get_targets() -> tuple[list[Path], list[Path]]:
    if not BLOG_CONTENT.is_dir():
        raise RuntimeError(f"Blog content directory not found: {BLOG_CONTENT}")

    missing = []
    for slug in sorted(KEEP):
        article = BLOG_CONTENT / slug
        if not is_real_directory(article):
            missing.append(str(article))
        elif not (article / "index.mdx").is_file():
            missing.append(str(article / "index.mdx"))

    if missing:
        raise RuntimeError(
            "Required retained articles are missing:\n"
            + "\n".join(f"  {item}" for item in missing)
        )

    content_dirs = sorted(
        (
            path for path in BLOG_CONTENT.iterdir()
            if is_real_directory(path) and path.name not in KEEP
        ),
        key=lambda p: p.name,
    )

    public_dirs = []
    for article in content_dirs:
        asset_dir = BLOG_PUBLIC / article.name
        if is_real_directory(asset_dir):
            public_dirs.append(asset_dir)

    return content_dirs, public_dirs


def validate_target(path: Path, parent: Path) -> None:
    resolved_parent = parent.resolve()
    resolved_path = path.resolve()

    if resolved_path.parent != resolved_parent:
        raise RuntimeError(f"Unsafe deletion target: {path}")

    if path.is_symlink():
        raise RuntimeError(f"Refusing to delete symlink: {path}")


def create_backup(targets: list[Path]) -> Path:
    backup_root = Path(
        tempfile.mkdtemp(prefix="prisma-blog-cleanup-")
    )

    manifest = {
        "created_at": datetime.now().astimezone().isoformat(),
        "repository": str(ROOT),
        "targets": [],
    }

    for target in targets:
        if target == BLOG_CONTENT or target == BLOG_PUBLIC:
            raise RuntimeError(f"Invalid backup target: {target}")

        if target.parent not in (BLOG_CONTENT, BLOG_PUBLIC):
            raise RuntimeError(f"Unexpected target parent: {target}")

        relative = target.relative_to(ROOT)
        destination = backup_root / "files" / relative
        destination.parent.mkdir(parents=True, exist_ok=True)

        shutil.copytree(target, destination, symlinks=True)

        manifest["targets"].append(str(relative))

    (backup_root / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    return backup_root


def restore_backup(backup_root: Path) -> None:
    manifest_file = backup_root / "manifest.json"
    if not manifest_file.is_file():
        raise RuntimeError(f"Backup manifest not found: {manifest_file}")

    manifest = json.loads(manifest_file.read_text(encoding="utf-8"))

    for relative in manifest["targets"]:
        relative_path = Path(relative)

        if relative_path.is_absolute() or ".." in relative_path.parts:
            raise RuntimeError(f"Unsafe backup path: {relative}")

        destination = ROOT / relative_path
        source = backup_root / "files" / relative_path

        if not source.exists():
            raise RuntimeError(f"Backup content missing: {source}")

        if destination.exists() or destination.is_symlink():
            raise RuntimeError(
                f"Cannot restore because destination already exists: {destination}"
            )

        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source, destination, symlinks=True)
        log(f"RESTORED {relative}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Keep five Blog articles and delete all other articles."
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Perform deletion. Without this flag, only show the plan.",
    )
    parser.add_argument(
        "--rollback",
        metavar="BACKUP_DIR",
        help="Restore deleted directories from a previous backup.",
    )
    args = parser.parse_args()

    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    LOG_FILE.write_text("", encoding="utf-8")

    try:
        if args.rollback:
            backup_root = Path(args.rollback).expanduser().resolve()
            log(f"Rollback from: {backup_root}")
            restore_backup(backup_root)
            log("Rollback completed.")
            return 0

        content_dirs, public_dirs = get_targets()

        for path in content_dirs:
            validate_target(path, BLOG_CONTENT)

        for path in public_dirs:
            validate_target(path, BLOG_PUBLIC)

        targets = content_dirs + public_dirs

        log("===== BLOG CLEANUP =====")
        log(f"Repository: {ROOT}")
        log(f"Retained articles: {len(KEEP)}")
        for slug in sorted(KEEP):
            log(f"  KEEP   {slug}")

        log(f"Articles to delete: {len(content_dirs)}")
        for path in content_dirs:
            log(f"  DELETE {path.relative_to(ROOT)}")

        log(f"Public asset directories to delete: {len(public_dirs)}")
        for path in public_dirs:
            log(f"  DELETE {path.relative_to(ROOT)}")

        if not args.apply:
            log("")
            log("DRY RUN: nothing was deleted.")
            log("Run with --apply to perform the cleanup.")
            return 0

        if not targets:
            log("Nothing to delete.")
            return 0

        log("")
        log("Creating backup...")
        backup_root = create_backup(targets)
        log(f"Backup created: {backup_root}")

        try:
            for path in targets:
                log(f"Deleting: {path.relative_to(ROOT)}")
                shutil.rmtree(path)

            # Verify the five retained articles still exist.
            for slug in KEEP:
                article = BLOG_CONTENT / slug
                if not article.is_dir() or not (article / "index.mdx").is_file():
                    raise RuntimeError(
                        f"Retained article verification failed: {slug}"
                    )

            # Verify all planned deletion targets are gone.
            remaining = [
                path for path in targets
                if path.exists() or path.is_symlink()
            ]
            if remaining:
                raise RuntimeError(
                    "Some deletion targets remain:\n"
                    + "\n".join(str(p) for p in remaining)
                )

            log("")
            log("Cleanup completed successfully.")
            log(f"Backup directory: {backup_root}")
            log("Only Blog article directories and matching public assets were changed.")
            return 0

        except Exception:
            log("ERROR: cleanup failed; restoring from backup...")
            restore_backup(backup_root)
            log("Rollback completed.")
            raise

    except Exception as exc:
        log(f"FAILED: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
