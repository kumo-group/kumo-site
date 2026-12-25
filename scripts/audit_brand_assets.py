
#!/usr/bin/env python3
from __future__ import annotations

from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORT = ROOT / "1.txt"

IGNORED_DIRS = {
    ".git",
    ".next",
    ".turbo",
    ".prisma-composer",
    "node_modules",
    "dist",
    "build",
    "coverage",
    ".cache",
}

IMAGE_EXTENSIONS = {
    ".svg",
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".avif",
    ".ico",
    ".gif",
    ".bmp",
    ".tif",
    ".tiff",
}


def find_images() -> list[Path]:
    images = []

    for path in ROOT.rglob("*"):
        if not path.is_file() or path.is_symlink():
            continue

        relative = path.relative_to(ROOT)

        if any(part in IGNORED_DIRS for part in relative.parts):
            continue

        if path.suffix.lower() in IMAGE_EXTENSIONS:
            images.append(path)

    return sorted(
        images,
        key=lambda path: path.relative_to(ROOT).as_posix().lower(),
    )


def main() -> None:
    images = find_images()
    groups = defaultdict(list)

    for path in images:
        relative = path.relative_to(ROOT)
        groups[relative.parent.as_posix()].append(relative.as_posix())

    lines = [
        "KUMO SITE IMAGE ASSET INVENTORY",
        "=" * 88,
        f"Repository: {ROOT}",
        f"Total images: {len(images)}",
        "",
    ]

    for directory, paths in sorted(groups.items()):
        lines.append(f"[{directory}] ({len(paths)} files)")

        for path in paths:
            lines.append(f"  {path}")

        lines.append("")

    lines.extend([
        "=" * 88,
        "SUMMARY",
        "=" * 88,
        f"Total images: {len(images)}",
        f"Total directories: {len(groups)}",
    ])

    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"Image inventory complete: {REPORT}")
    print(f"Total images: {len(images)}")
    print(f"Total directories: {len(groups)}")


if __name__ == "__main__":
    main()
