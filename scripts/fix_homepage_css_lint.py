
#!/usr/bin/env python3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
path = ROOT / "src/app/(external)/landing.module.css"

css = path.read_text()

def move_before(source: str, target: str) -> None:
    global css

    start = css.find(source)
    if start < 0:
        raise RuntimeError(f"Selector not found: {source}")

    end = css.find("\n}", start)
    if end < 0:
        raise RuntimeError(f"Rule end not found: {source}")
    end += 2

    block = css[start:end]
    css = css[:start] + css[end:]

    target_pos = css.find(target)
    if target_pos < 0:
        raise RuntimeError(f"Target selector not found: {target}")

    css = css[:target_pos] + block + "\n\n" + css[target_pos:]

# Higher-specificity rules must precede lower-specificity rules.
move_before(".nav a:hover,", ".headerLink {")
move_before(".hero h1 span,", ".coreNode > span {")
move_before(".projectCard:hover .projectCardTop,", ".projectCardBottom {")
move_before(".projectCard:hover p {", ".foundationMain p {")

path.write_text(css)
print(f"Updated {path.relative_to(ROOT)}")
