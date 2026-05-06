#!/usr/bin/env python3
"""Scan raw/ and classify files by source page and hash."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

FM_RE = re.compile(r"^---\s*\n(.*?)\n---", re.DOTALL)
ROW_RE = re.compile(r"^\|\s*(raw/[^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|", re.MULTILINE)


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return "sha256:" + h.hexdigest()


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def fm(path: Path) -> str:
    m = FM_RE.match(text(path))
    return m.group(1) if m else ""


def scalar(block: str, key: str) -> str:
    m = re.search(rf"^{re.escape(key)}:\s*(.+?)\s*$", block, re.MULTILINE)
    return m.group(1).strip().strip('"\'') if m else ""


def sources(block: str) -> list[str]:
    m = re.search(r"^sources:\s*\[(.*?)\]\s*$", block, re.MULTILINE)
    if m:
        return [x.strip().strip('"\'') for x in m.group(1).split(",") if x.strip()]
    m = re.search(r"^sources:\s*\n((?:\s*-\s*.+\n?)+)", block, re.MULTILINE)
    if m:
        return [x.strip().strip('"\'') for x in re.findall(r"^\s*-\s*(.+)$", m.group(1), re.MULTILINE)]
    return []


def norm(src: str) -> str:
    src = src.strip().removeprefix("./")
    return src if src.startswith("raw/") else f"raw/{src}"


def source_pages(vault: Path) -> dict[str, dict]:
    out = {}
    folder = vault / "wiki" / "来源资料"
    if not folder.exists():
        return out
    for page in sorted(folder.glob("*.md")):
        block = fm(page)
        for src in sources(block):
            out[norm(src)] = {"page": f"[[{page.stem}]]", "hash": scalar(block, "source_hash")}
    return out


def registry(vault: Path) -> dict[str, dict]:
    path = vault / "wiki" / "来源资料索引.md"
    if not path.exists():
        return {}
    return {
        raw.strip(): {"status": status.strip(), "hash": h.strip(), "page": page.strip()}
        for raw, status, h, page in ROW_RE.findall(text(path))
    }


def raw_files(vault: Path) -> list[Path]:
    root = vault / "raw"
    if not root.exists():
        return []
    files = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        parts = path.relative_to(vault).parts
        if len(parts) > 1 and parts[1] == "assets":
            continue
        if path.name == ".DS_Store":
            continue
        files.append(path)
    return sorted(files)


def classify(vault: Path) -> list[dict]:
    pages = source_pages(vault)
    rows = registry(vault)
    out = []
    for path in raw_files(vault):
        rel = str(path.relative_to(vault))
        h = digest(path)
        page = pages.get(rel)
        row = rows.get(rel, {})
        if page:
            status = "有更新" if page.get("hash") and page["hash"] != h else "已摄入"
            target = page["page"]
        elif row:
            status = row.get("status", "未处理")
            if row.get("hash") and row["hash"] != h and status in {"已摄入", "暂存观察", "忽略"}:
                status = "有更新"
            target = row.get("page", "")
        else:
            status = "未处理"
            target = ""
        out.append({"path": rel, "status": status, "hash": h, "source_page": target})
    return out


def report(items: list[dict]) -> str:
    lines = ["# raw 来源扫描报告", ""]
    for status in ["未处理", "建议摄入", "有更新", "暂存观察", "已摄入", "忽略"]:
        rows = [x for x in items if x["status"] == status]
        if not rows:
            continue
        lines += [f"## {status}", ""]
        for row in rows:
            target = f" -> {row['source_page']}" if row["source_page"] else ""
            lines.append(f"- `{row['path']}` `{row['hash']}`{target}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--vault", default=".")
    p.add_argument("--json", action="store_true")
    args = p.parse_args()
    items = classify(Path(args.vault).expanduser().resolve())
    print(json.dumps(items, ensure_ascii=False, indent=2) if args.json else report(items), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
