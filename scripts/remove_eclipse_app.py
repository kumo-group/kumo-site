#!/usr/bin/env python3
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
LOG = ROOT / "1.txt"

REPLACEMENTS = {
    "composer/build.ts": [
        (
            'const names = ["site", "docs", "blog", "handbook", "eclipse"];',
            'const names = ["site", "docs", "blog", "handbook"];',
        ),
        (
            "Serialize the five Next builds and their workers",
            "Serialize the four Next builds and their workers",
        ),
    ],
    "composer/website.ts": [
        (
            '  handbook: common,\n  eclipse: common,\n',
            '  handbook: common,\n',
        ),
    ],
    "composer/gateway/config.ts": [
        (
            '["site", "docs", "blog", "handbook", "eclipse"]',
            '["site", "docs", "blog", "handbook"]',
        ),
    ],
    "composer/gateway/service.ts": [
        (
            '    handbook: rawHttp(),\n    eclipse: rawHttp(),\n',
            '    handbook: rawHttp(),\n',
        ),
    ],
    "module.ts": [
        (
            'import eclipse from "./composer/eclipse.ts";\n',
            '',
        ),
        (
            '      handbook: provision(handbook, { input: websiteInputs.handbook }).http,\n'
            '      eclipse: provision(eclipse, { input: websiteInputs.eclipse }).http,\n',
            '      handbook: provision(handbook, { input: websiteInputs.handbook }).http,\n',
        ),
    ],
    "composer/integrations.ts": [
        (
            'type Website = "site" | "docs" | "blog" | "handbook" | "eclipse";',
            'type Website = "site" | "docs" | "blog" | "handbook";',
        ),
    ],
    "composer/request-origin.ts": [
        (
            'new Set(["site", "docs", "blog", "handbook", "eclipse"])',
            'new Set(["site", "docs", "blog", "handbook"])',
        ),
    ],
    "composer/static-assets.ts": [
        (
            r'    /^\/(docs|blog|handbook|eclipse)\/_next\/static\//,',
            r'    /^\/(docs|blog|handbook)\/_next\/static\//,',
        ),
    ],
    "composer/retained-assets.ts": [
        (
            'const sites = ["site", "docs", "blog", "handbook", "eclipse"];',
            'const sites = ["site", "docs", "blog", "handbook"];',
        ),
        (
            r'/^\/(?:site|docs|blog|handbook|eclipse)-static\/_next\/static\/.+/',
            r'/^\/(?:site|docs|blog|handbook)-static\/_next\/static\/.+/',
        ),
        (
            "shared by the five apps",
            "shared by the four apps",
        ),
    ],
    "composer/gateway/server.ts": [
        (
            r'.replace(/^\/(docs|blog|handbook|eclipse)-static\/_next\//, "/$1/_next/")',
            r'.replace(/^\/(docs|blog|handbook)-static\/_next\//, "/$1/_next/")',
        ),
    ],
}


def main():
    LOG.write_text("", encoding="utf-8")

    changes = {}

    # 完整预检：所有匹配通过之前，不修改任何文件。
    for filename, replacements in REPLACEMENTS.items():
        path = ROOT / filename
        if not path.is_file():
            raise RuntimeError(f"文件不存在：{filename}")

        original = path.read_text(encoding="utf-8")
        updated = original

        for old, new in replacements:
            count = updated.count(old)
            if count != 1:
                raise RuntimeError(
                    f"{filename}: 预期匹配一次，实际 {count} 次\n"
                    f"匹配内容：{old!r}"
                )
            updated = updated.replace(old, new, 1)

        changes[path] = updated

    obsolete = ROOT / "composer/eclipse.ts"
    if not obsolete.is_file():
        raise RuntimeError("composer/eclipse.ts 不存在，拒绝继续")

    # 备份内存中的原始内容，以便写入失败时回滚。
    originals = {
        path: path.read_text(encoding="utf-8")
        for path in changes
    }
    originals[obsolete] = obsolete.read_text(encoding="utf-8")

    written = []

    try:
        for path, content in changes.items():
            path.write_text(content, encoding="utf-8")
            written.append(path)

        obsolete.unlink()
        written.append(obsolete)

    except Exception:
        for path in reversed(written):
            path.write_text(originals[path], encoding="utf-8")
        raise

    messages = [
        f"UPDATED {path.relative_to(ROOT)}"
        for path in changes
    ]
    messages.append("DELETED composer/eclipse.ts")
    messages.append("PRESERVED turbo.json")
    messages.append("PRESERVED pnpm-workspace.yaml")
    messages.append("PRESERVED packages/eclipse (@prisma/eclipse)")

    with LOG.open("a", encoding="utf-8") as f:
        for message in messages:
            print(message)
            f.write(message + "\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
