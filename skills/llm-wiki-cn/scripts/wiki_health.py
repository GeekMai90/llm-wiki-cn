#!/usr/bin/env python3
"""Basic LLM Wiki health check."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

FM_RE = re.compile(r"^---\s*\n(.*?)\n---", re.DOTALL)
LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")
WIKI_DIRS = ["来源资料", "实体", "概念", "综合"]


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def pages(vault: Path) -> list[Path]:
    out = []
    for name in WIKI_DIRS:
        folder = vault / "wiki" / name
        if folder.exists():
            out += sorted(folder.glob("*.md"))
    for special in ["来源资料索引.md", "index.md", "log.md"]:
        path = vault / "wiki" / special
        if path.exists():
            out.append(path)
    return sorted(set(out))


def check(vault: Path) -> list[dict]:
    all_pages = pages(vault)
    names = {p.stem for p in all_pages}
    issues = []
    for page in all_pages:
        rel = str(page.relative_to(vault))
        body = text(page)
        if page.name not in {"index.md", "log.md"} and not FM_RE.match(body):
            issues.append({"severity": "错误", "type": "缺少 frontmatter", "file": rel})
        for link in LINK_RE.findall(body):
            if Path(link).stem not in names:
                issues.append({"severity": "警告", "type": "断链", "file": rel, "target": link})
    index = vault / "wiki" / "index.md"
    if index.exists():
        indexed = set(LINK_RE.findall(text(index)))
        for page in all_pages:
            if page.name in {"index.md", "log.md"}:
                continue
            if page.stem not in indexed:
                issues.append({"severity": "警告", "type": "索引缺失", "file": str(page.relative_to(vault)), "target": page.stem})
    return issues


def markdown(issues: list[dict]) -> str:
    if not issues:
        return "# Wiki 体检报告\n\n未发现基础结构问题。\n"
    lines = ["# Wiki 体检报告", ""]
    for sev in ["错误", "警告", "建议"]:
        rows = [x for x in issues if x["severity"] == sev]
        if not rows:
            continue
        lines += [f"## {sev}", ""]
        for row in rows:
            target = f" -> [[{row['target']}]]" if row.get("target") else ""
            lines.append(f"- {row['type']}：`{row['file']}`{target}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--vault", default=".")
    p.add_argument("--json", action="store_true")
    args = p.parse_args()
    issues = check(Path(args.vault).expanduser().resolve())
    print(json.dumps(issues, ensure_ascii=False, indent=2) if args.json else markdown(issues), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
