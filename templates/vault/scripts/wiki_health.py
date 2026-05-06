#!/usr/bin/env python3
"""Basic health checks for the Chinese LLM Wiki vault."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---", re.DOTALL)
LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")
INDEX_LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")
WIKI_DIRS = ["来源资料", "实体", "概念", "综合"]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def wiki_pages(vault: Path) -> list[Path]:
    pages = []
    for dirname in WIKI_DIRS:
        folder = vault / "wiki" / dirname
        if folder.exists():
            pages.extend(sorted(folder.glob("*.md")))
    for special in ["index.md", "log.md", "来源资料索引.md"]:
        path = vault / "wiki" / special
        if path.exists():
            pages.append(path)
    return sorted(set(pages))


def has_frontmatter(path: Path) -> bool:
    if path.name in {"index.md", "log.md"}:
        return True
    return bool(FRONTMATTER_RE.match(read_text(path)))


def page_names(vault: Path) -> set[str]:
    return {p.stem for p in wiki_pages(vault)}


def check(vault: Path) -> list[dict]:
    issues = []
    pages = wiki_pages(vault)
    names = page_names(vault)

    for page in pages:
        rel = str(page.relative_to(vault))
        if not has_frontmatter(page):
            issues.append({"type": "缺少 frontmatter", "severity": "错误", "file": rel})
        for link in LINK_RE.findall(read_text(page)):
            target = Path(link).stem
            if target not in names:
                issues.append({"type": "断链", "severity": "警告", "file": rel, "target": link})

    index = vault / "wiki" / "index.md"
    if index.exists():
        index_links = set(INDEX_LINK_RE.findall(read_text(index)))
        for page in pages:
            if page.name in {"index.md", "log.md"}:
                continue
            if page.stem not in index_links:
                issues.append({
                    "type": "索引缺失",
                    "severity": "警告",
                    "file": str(page.relative_to(vault)),
                    "target": page.stem,
                })
    return issues


def markdown(issues: list[dict]) -> str:
    if not issues:
        return "# Wiki 体检报告\n\n未发现基础结构问题。\n"
    groups = ["错误", "警告", "建议"]
    lines = ["# Wiki 体检报告", ""]
    for group in groups:
        rows = [x for x in issues if x["severity"] == group]
        if not rows:
            continue
        lines.extend([f"## {group}", ""])
        for issue in rows:
            detail = f" -> [[{issue['target']}]]" if "target" in issue else ""
            lines.append(f"- {issue['type']}：`{issue['file']}`{detail}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--vault", default=".")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    vault = Path(args.vault).expanduser().resolve()
    issues = check(vault)
    if args.json:
        print(json.dumps(issues, ensure_ascii=False, indent=2))
    else:
        print(markdown(issues), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
