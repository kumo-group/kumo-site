#!/usr/bin/env python3
from pathlib import Path
from datetime import datetime
import re
import shutil
import sys

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "src/app/(external)/page.tsx"
BACKUP = TARGET.with_suffix(".tsx.bak")
LOG = ROOT / "1.txt"

def log(message: str) -> None:
    print(message)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(message + "\n")

def fail(message: str) -> None:
    log(f"ERROR: {message}")
    raise SystemExit(1)

def main() -> None:
    if not TARGET.is_file():
        fail(f"文件不存在：{TARGET}")

    source = TARGET.read_text(encoding="utf-8")
    original = source

    # 修复多 class JSX 写法。
    class_fixes = {
        "className={styles.orbit orbitOuter}":
            'className={`${styles.orbit} ${styles.orbitOuter}`}',
        "className={styles.orbit orbitInner}":
            'className={`${styles.orbit} ${styles.orbitInner}`}',
        "className={styles.orbit orbitCore}":
            'className={`${styles.orbit} ${styles.orbitCore}`}',
        "className={styles.visualCross horizontal}":
            'className={`${styles.visualCross} ${styles.horizontal}`}',
        "className={styles.visualCross vertical}":
            'className={`${styles.visualCross} ${styles.vertical}`}',
    }

    for old, new in class_fixes.items():
        count = source.count(old)
        if count > 1:
            fail(f"发现重复匹配，拒绝修改：{old}（{count} 处）")
        if count == 1:
            source = source.replace(old, new)
            log(f"修复 JSX：{old}")

    # 删除 lucide-react 中不存在的 Github 导入。
    import_match = re.search(
        r'import\s*\{(?P<items>.*?)\}\s*from\s*"lucide-react";',
        source,
        re.S,
    )
    if not import_match:
        fail("未找到 lucide-react 命名导入，无法安全修复图标。")

    items = import_match.group("items")
    if re.search(r"\bGithub\b", items):
        items = re.sub(r",?\s*\bGithub\b\s*,?", "", items)
        items = re.sub(r",\s*,", ",", items)
        items = re.sub(r",\s*$", "", items)
        source = (
            source[:import_match.start("items")]
            + items
            + source[import_match.end("items"):]
        )
        log("移除 lucide-react 中不存在的 Github 导入。")

    # 将 Github 组件替换为已导入的 Code2。
    github_count = len(re.findall(r"<Github(?=[\s/>])", source))
    if github_count:
        source = re.sub(r"<Github(?=[\s/>])", "<Code2", source)
        source = re.sub(r"</Github\s*>", "</Code2>", source)
        log(f"替换 Github 组件：{github_count} 处。")

    if source == original:
        log("没有发现需要修复的内容，文件保持不变。")
        return

    # 确认剩余错误写法已经清除。
    invalid_class = re.search(
        r'className=\{styles\.[\w-]+\s+[\w-]+',
        source,
    )
    if invalid_class:
        fail(f"仍存在可疑 className：{invalid_class.group(0)}")

    if re.search(r"\bGithub\b", source):
        fail("修复后仍存在 Github 引用，拒绝写入。")

    # 备份并写入。
    if BACKUP.exists():
        fail(f"备份文件已存在，为防止覆盖请先处理：{BACKUP}")

    shutil.copy2(TARGET, BACKUP)
    try:
        TARGET.write_text(source, encoding="utf-8")
    except Exception:
        shutil.copy2(BACKUP, TARGET)
        raise

    log(f"修复完成：{TARGET}")
    log(f"原文件备份：{BACKUP}")

if __name__ == "__main__":
    LOG.write_text(
        f"Homepage compile fix: {datetime.now().isoformat()}\n",
        encoding="utf-8",
    )
    main()
