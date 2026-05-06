#!/usr/bin/env python3
"""Initialize a vault with the LLM Wiki CN template."""

from __future__ import annotations

import argparse
import shutil
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "templates" / "vault"


def copy_file(src: Path, dst: Path, *, force: bool = False, replacements: dict[str, str] | None = None) -> str:
    if dst.exists() and not force:
        return "exists"
    dst.parent.mkdir(parents=True, exist_ok=True)
    if replacements:
        text = src.read_text(encoding="utf-8")
        for old, new in replacements.items():
            text = text.replace(old, new)
        dst.write_text(text, encoding="utf-8")
    else:
        shutil.copy2(src, dst)
    return "written"


def ensure_dirs(vault: Path) -> list[str]:
    dirs = [
        "raw/readwise",
        "raw/articles",
        "raw/papers",
        "raw/transcripts",
        "raw/assets",
        "wiki/来源资料",
        "wiki/实体",
        "wiki/概念",
        "wiki/综合",
        "output",
        "scripts",
    ]
    created = []
    for rel in dirs:
        path = vault / rel
        if not path.exists():
            path.mkdir(parents=True, exist_ok=True)
            created.append(rel)
    return created


def init(vault: Path, name: str, force: bool = False) -> dict:
    vault = vault.expanduser().resolve()
    vault.mkdir(parents=True, exist_ok=True)
    created_dirs = ensure_dirs(vault)
    today = date.today().isoformat()

    results = {}
    results["AGENTS.md"] = copy_file(
        TEMPLATE / "AGENTS.md",
        vault / "AGENTS.md",
        force=force,
        replacements={"{{知识库名称}}": name},
    )
    for rel in ["wiki/index.md", "wiki/log.md", "wiki/来源资料索引.md"]:
        results[rel] = copy_file(
            TEMPLATE / rel,
            vault / rel,
            force=force,
            replacements={"YYYY-MM-DD": today},
        )
    for script in ["scan_raw.py", "wiki_health.py", "rebuild_index.py"]:
        results[f"scripts/{script}"] = copy_file(TEMPLATE / "scripts" / script, vault / "scripts" / script, force=force)
    return {"vault": str(vault), "created_dirs": created_dirs, "files": results}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--vault", required=True, help="Target Obsidian vault path")
    parser.add_argument("--name", default="第二大脑", help="Knowledge base name")
    parser.add_argument("--force", action="store_true", help="Overwrite existing template files")
    args = parser.parse_args()

    result = init(Path(args.vault), args.name, args.force)
    print(f"Vault: {result['vault']}")
    if result["created_dirs"]:
        print("Created directories:")
        for rel in result["created_dirs"]:
            print(f"- {rel}")
    print("Files:")
    for rel, status in result["files"].items():
        print(f"- {rel}: {status}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
