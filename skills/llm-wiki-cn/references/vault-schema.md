# Vault Schema

## 推荐结构

```text
vault/
  AGENTS.md
  raw/
    readwise/
    articles/
    papers/
    transcripts/
    assets/
  wiki/
    来源资料/
    实体/
    概念/
    综合/
    index.md
    log.md
    来源资料索引.md
  output/
  scripts/
    scan_raw.py
    wiki_health.py
    rebuild_index.py
```

## 规则

- `raw/` 默认不可修改。自动同步工具可以写入，LLM 不直接改。
- `wiki/` 由 LLM 维护，必须可追溯到来源。
- `output/` 放报告和导出物，不作为长期知识结构。
- 新增或删除 wiki 页面后必须更新 `wiki/index.md`。
- 摄入、分流、体检、结构维护后必须追加 `wiki/log.md`。

## 来源资料索引

`wiki/来源资料索引.md` 使用表格：

```markdown
| raw 路径 | 状态 | hash | 对应来源页 | 最近处理 | 说明 |
|---|---|---|---|---|---|
| raw/readwise/a.md | 已摄入 | sha256:... | [[A]] | 2026-05-06 | 说明 |
```

状态：

- `未处理`
- `建议摄入`
- `暂存观察`
- `已摄入`
- `有更新`
- `忽略`
