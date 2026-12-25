#!/usr/bin/env python3
from pathlib import Path
import subprocess
import sys
import shutil

ROOT = Path(__file__).resolve().parent.parent
WORKSPACE = ROOT / "pnpm-workspace.yaml"
PATCHES = ROOT / "patches"

def main():
    if not WORKSPACE.exists():
        raise RuntimeError("pnpm-workspace.yaml not found")

    original = WORKSPACE.read_text()
    lines = original.splitlines(keepends=True)

    result = []
    skipping = False
    found = False

    for line in lines:
        if line.startswith("patchedDependencies:"):
            found = True
            skipping = True
            continue

        if skipping:
            if line and not line[0].isspace() and not line.lstrip().startswith("#"):
                skipping = False
            else:
                continue

        result.append(line)

    if not found:
        print("No patchedDependencies section found.")
        return

    backup = WORKSPACE.read_bytes()
    backup_dir = ROOT / ".patch-cleanup-backup"
    if backup_dir.exists():
        shutil.rmtree(backup_dir)
    backup_dir.mkdir()

    if PATCHES.exists():
        shutil.copytree(PATCHES, backup_dir / "patches")

    try:
        WORKSPACE.write_text("".join(result))
        if PATCHES.exists():
            shutil.rmtree(PATCHES)

        subprocess.run(
            ["pnpm", "install", "--lockfile-only", "--ignore-scripts"],
            cwd=ROOT,
            check=True,
        )

        shutil.rmtree(backup_dir)
        print("SUCCESS: unused patches removed and lockfile updated.")

    except Exception:
        WORKSPACE.write_bytes(backup)
        if PATCHES.exists():
            shutil.rmtree(PATCHES)
        saved = backup_dir / "patches"
        if saved.exists():
            shutil.copytree(saved, PATCHES)
        print("FAILED: original files restored.", file=sys.stderr)
        raise

if __name__ == "__main__":
    main()
