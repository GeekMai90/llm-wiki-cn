#!/usr/bin/env python3
"""Scan raw/ and classify source files for LLM Wiki triage."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---", re.DOTALL)
TABLE_ROW_RE = re.compile(r"^\|\s*(raw/[^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|", re.MULTILINE)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return "sha256:" + h.hexdigest()


def frontmatter(text: str) -> str:
    match = FRONTMATTER_RE.match(text)
    return match.group(1) if match else ""


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def parse_scalar(fm: str, key: str) -> str:
    match = re.search(rf"^{re.escape(key)}:\s*(.+?)\s*$", fm, re.MULTILINE)
    if not match:
        return ""
    return match.group(1).strip().strip('"\'')


def parse_sources(fm: str) -> list[str]:
    inline = re.search(r"^sources:\s*\[(.*?)\]\s*$", fm, re.MULTILINE)
    if inline:
        items = [x.strip().strip('"\'') for x in inline.group(1).split(",")]
        return [x for x in items if x]
    block = re.search(r"^sources:\s*\n((?:\s*-\s*.+\n?)+)", fm, re.MULTILINE)
    if block:
        return [x.strip().strip('"\'') for x in re.findall(r"^\s*-\s*(.+)$", block.group(1), re.MULTILINE)]
    return []


def normalize_source(source: str) -> str:
    source = source.strip()
    if source.startswith("./"):
        source = source[2:]
    if source.startswith("raw/"):
        return source
    return "raw/" + source


def load_source_pages(vault: Path) -> dict[str, dict]:
    result: dict[str, dict] = {}
    source_dir = vault / "wiki" / "来源资料"
    if not source_dir.exists():
        return result
    for page in sorted(source_dir.glob("*.md")):
        fm = frontmatter(read_text(page))
        page_link = f"[[{page.stem}]]"
        source_hash = parse_scalar(fm, "source_hash")
        for source in parse_sources(fm):
            result[normalize_source(source)] = {
                "page": page_link,
                "page_path": str(page.relative_to(vault)),
                "source_hash": source_hash,
            }
    return result


def load_registry(vault: Path) -> dict[str, dict]:
    path = vault / "wiki" / "来源资料索引.md"
    if not path.exists():
        return {}
    text = read_text(path)
    rows = {}
    for raw_path, status, file_hash, page in TABLE_ROW_RE.findall(text):
        rows[raw_path.strip()] = {
            "status": status.strip(),
            "hash": file_hash.strip(),
            "page": page.strip(),
        }
    return rows


def raw_files(vault: Path) -> list[Path]:
    raw = vault / "raw"
    if not raw.exists():
        return []
    files = []
    for path in raw.rglob("*"):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(vault).parts
        if len(rel_parts) > 1 and rel_parts[1] == "assets":
            continue
        if path.name == ".DS_Store":
            continue
        files.append(path)
    return sorted(files)


def classify(vault: Path) -> list[dict]:
    pages = load_source_pages(vault)
    registry = load_registry(vault)
    items = []
    for path in raw_files(vault):
        rel = str(path.relative_to(vault))
        file_hash = sha256(path)
        page_record = pages.get(rel)
        reg_record = registry.get(rel, {})
        page_hash = page_record.get("source_hash", "") if page_record else ""
        reg_hash = reg_record.get("hash", "")

        if page_record:
            if page_hash and page_hash != file_hash:
                status = "有更新"
            else:
                status = "已摄入"
            page = page_record["page"]
        elif reg_record:
            status = reg_record.get("status") or "未处理"
            if reg_hash and reg_hash != file_hash and status in {"已摄入", "暂存观察", "忽略"}:
                status = "有更新"
            page = reg_record.get("page", "")
        else:
            status = "未处理"
            page = ""

        items.append({
            "path": rel,
            "status": status,
            "hash": file_hash,
            "source_page": page,
            "registry_status": reg_record.get("status", ""),
        })
    return items


def markdown_report(items: list[dict]) -> str:
    groups = ["未处理", "建议摄入", "有更新", "暂存观察", "已摄入", "忽略"]
    lines = ["# raw 来源扫描报告", ""]
    for group in groups:
        rows = [x for x in items if x["status"] == group]
        if not rows:
            continue
        lines.extend([f"## {group}", ""])
        for item in rows:
            target = f" -> {item['source_page']}" if item["source_page"] else ""
            lines.append(f"- `{item['path']}` `{item['hash']}`{target}")
        lines.append("")
    if len(lines) == 2:
        lines.append("未发现 raw 来源文件。")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--vault", default=".", help="Vault root path")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    vault = Path(args.vault).expanduser().resolve()
    items = classify(vault)
    if args.json:
        print(json.dumps(items, ensure_ascii=False, indent=2))
    else:
        print(markdown_report(items), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
