
#!/usr/bin/env python3
from pathlib import Path
import shutil
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent
LOG = ROOT / "1.txt"

deleted = []
kept = []

def remove_file(path: Path):
    path.unlink()
    deleted.append(str(path.relative_to(ROOT)))

def clean_category(directory: Path, keep: set[Path]):
    for path in sorted(directory.rglob("*.mdx")):
        if path not in keep:
            remove_file(path)
        else:
            kept.append(str(path.relative_to(ROOT)))

def remove_empty_dirs(directory: Path):
    for path in sorted(directory.rglob("*"), reverse=True):
        if path.is_dir():
            try:
                path.rmdir()
            except OSError:
                pass

# Site: answers
site_answers = ROOT / "apps/site/content/answers"
for category in ("compute", "postgres"):
    directory = site_answers / category
    files = sorted(directory.glob("*.mdx"))
    keep = set(files[:3])
    clean_category(directory, keep)

# Site: changelog, keep the latest three dated entries.
changelog = ROOT / "apps/site/content/changelog"
files = sorted(changelog.glob("*.mdx"), reverse=True)
clean_category(changelog, set(files[:3]))

# Docs: keep three samples per top-level category.
docs = ROOT / "apps/docs/content/docs"

for category in (
    "accelerate", "ai", "cli", "composer", "compute", "console",
    "guides", "local-development", "orm", "postgres",
    "query-insights", "rest-api", "storage", "studio",
):
    directory = docs / category
    if not directory.is_dir():
        continue

    files = sorted(directory.rglob("*.mdx"))
    index = directory / "index.mdx"

    keep = set()
    if index.is_file():
        keep.add(index)

    for path in files:
        if len(keep) >= 3:
            break
        keep.add(path)

    clean_category(directory, keep)

# Docs landing pages: retain the three main entry pages.
landing = docs / "(index)"
landing_keep = {
    landing / "index.mdx",
    landing / "getting-started.mdx",
    landing / "full-stack-tutorial.mdx",
}
clean_category(landing, landing_keep)

# Remove empty content directories only.
remove_empty_dirs(site_answers)
remove_empty_dirs(changelog)
remove_empty_dirs(docs)

lines = [
    f"Cleanup started: {datetime.now().isoformat(timespec='seconds')}",
    "",
    f"Kept: {len(kept)}",
    *[f"  KEEP {p}" for p in kept],
    "",
    f"Deleted: {len(deleted)}",
    *[f"  DELETE {p}" for p in deleted],
]
LOG.write_text("\n".join(lines) + "\n")

print(f"Kept: {len(kept)}")
print(f"Deleted: {len(deleted)}")
print(f"Log: {LOG}")
