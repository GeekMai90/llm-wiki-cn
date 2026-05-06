#!/usr/bin/env python3
"""Generate a draft wiki/index.md from current wiki pages."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

SECTIONS = [
    ("来源资料", "wiki/来源资料"),
    ("实体", "wiki/实体"),
    ("概念", "wiki/概念"),
    ("综合", "wiki/综合"),
]
SPECIAL = [("综合", "wiki/来源资料索引.md")]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def first_summary(path: Path) -> str:
    text = re.sub(r"^---\s*\n.*?\n---\s*", "", read_text(path), flags=re.DOTALL)
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("|") or line.startswith("-"):
            continue
        line = re.sub(r"\*\*|`", "", line)
        return line[:80].rstrip("，。；;") + "。"
    return "记录该主题的结构化知识。"


def build(vault: Path) -> str:
    lines = [
        "# 索引",
        "",
        "这是第二大脑 wiki 层的总目录。每次摄入资料后都要更新。",
        "",
    ]
    extras = {section: [] for section, _ in SECTIONS}
    for section, rel in SPECIAL:
        path = vault / rel
        if path.exists():
            extras.setdefault(section, []).append(path)

    for section, rel_dir in SECTIONS:
        lines.extend([f"## {section}", ""])
        paths = []
        folder = vault / rel_dir
        if folder.exists():
            paths.extend(sorted(folder.glob("*.md")))
        paths.extend(extras.get(section, []))
        for path in sorted(paths, key=lambda p: p.stem.lower()):
            lines.append(f"- [[{path.stem}]] — {first_summary(path)}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--vault", default=".")
    parser.add_argument("--write", action="store_true", help="Overwrite wiki/index.md")
    args = parser.parse_args()
    vault = Path(args.vault).expanduser().resolve()
    content = build(vault)
    if args.write:
        (vault / "wiki" / "index.md").write_text(content, encoding="utf-8")
    else:
        print(content, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
