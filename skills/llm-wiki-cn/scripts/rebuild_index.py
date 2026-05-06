#!/usr/bin/env python3
"""Generate a draft wiki/index.md."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

SECTIONS = [("来源资料", "wiki/来源资料"), ("实体", "wiki/实体"), ("概念", "wiki/概念"), ("综合", "wiki/综合")]


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def summary(path: Path) -> str:
    body = re.sub(r"^---\s*\n.*?\n---\s*", "", text(path), flags=re.DOTALL)
    for line in body.splitlines():
        line = line.strip()
        if line and not line.startswith("#") and not line.startswith("|") and not line.startswith("-"):
            return re.sub(r"\*\*|`", "", line)[:80].rstrip("，。；;") + "。"
    return "记录该主题的结构化知识。"


def build(vault: Path) -> str:
    lines = ["# 索引", "", "这是 wiki 层的总目录。每次摄入资料后都要更新。", ""]
    for title, rel in SECTIONS:
        lines += [f"## {title}", ""]
        folder = vault / rel
        paths = sorted(folder.glob("*.md")) if folder.exists() else []
        if title == "综合":
            special = vault / "wiki" / "来源资料索引.md"
            if special.exists():
                paths.append(special)
        for path in sorted(paths, key=lambda p: p.stem.lower()):
            lines.append(f"- [[{path.stem}]] — {summary(path)}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--vault", default=".")
    p.add_argument("--write", action="store_true")
    args = p.parse_args()
    vault = Path(args.vault).expanduser().resolve()
    content = build(vault)
    if args.write:
        (vault / "wiki" / "index.md").write_text(content, encoding="utf-8")
    else:
        print(content, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
