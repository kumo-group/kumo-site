
#!/usr/bin/env python3
import json
from pathlib import Path, PurePosixPath
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "apps/docs/content/docs"
LOG = ROOT / "1.txt"

PAGE_EXTENSIONS = (".mdx", ".md")


def normalize_target(folder: str, item: str) -> str:
    parts = list(PurePosixPath(folder).parts)

    for segment in item.replace("\\", "/").split("/"):
        if segment in ("", "."):
            continue
        if segment == "..":
            if parts:
                parts.pop()
            continue
        parts.append(segment)

    return "/".join(parts)


def main():
    if not DOCS.is_dir():
        raise SystemExit(f"Docs content directory not found: {DOCS}")

    page_paths = set()
    for path in DOCS.rglob("*"):
        if path.is_file() and path.suffix in PAGE_EXTENSIONS:
            page_paths.add(path.relative_to(DOCS).with_suffix("").as_posix())

    changed = []
    removed = []

    for meta_path in sorted(DOCS.rglob("meta.json")):
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except Exception as exc:
            raise SystemExit(f"Cannot parse {meta_path}: {exc}")

        hidden_pages = meta.get("hiddenPages")
        if not isinstance(hidden_pages, list):
            continue

        folder = meta_path.parent.relative_to(DOCS).as_posix()
        if folder == ".":
            folder = ""

        valid = []
        invalid = []

        for item in hidden_pages:
            if not isinstance(item, str):
                invalid.append(item)
                continue

            target = normalize_target(folder, item)
            if target in page_paths:
                valid.append(item)
            else:
                invalid.append(item)

        if not invalid:
            continue

        if valid:
            meta["hiddenPages"] = valid
        else:
            meta.pop("hiddenPages", None)

        meta_path.write_text(
            json.dumps(meta, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

        changed.append(meta_path.relative_to(ROOT).as_posix())
        removed.extend(
            f"{meta_path.relative_to(ROOT).as_posix()}: {item}"
            for item in invalid
        )

    lines = [
        f"Started: {datetime.now().isoformat(timespec='seconds')}",
        f"Changed meta files: {len(changed)}",
        *[f"  MODIFY {item}" for item in changed],
        "",
        f"Removed invalid hiddenPages entries: {len(removed)}",
        *[f"  REMOVE {item}" for item in removed],
    ]

    LOG.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"Changed meta files: {len(changed)}")
    print(f"Removed invalid entries: {len(removed)}")
    print(f"Log: {LOG}")


if __name__ == "__main__":
    main()
