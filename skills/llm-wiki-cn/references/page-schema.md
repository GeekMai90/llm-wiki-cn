# 页面规范

## 通用 frontmatter

```yaml
---
tags: [标签1, 标签2]
sources: [raw/path/to/source.md]
created: YYYY-MM-DD
updated: YYYY-MM-DD
aliases: []
---
```

## 来源摘要页 frontmatter

```yaml
---
tags: [来源资料, 文章]
sources: [raw/articles/example.md]
source_hash: sha256:...
source_type: 文章
source_url:
source_author:
source_platform:
captured_at:
ingested_at: YYYY-MM-DD
created: YYYY-MM-DD
updated: YYYY-MM-DD
aliases: []
---
```

## 来源摘要页正文

```markdown
# 来源标题

## 来源信息

## 摘要

## 关键主张

## 提到的实体

## 覆盖的概念

## 对本 wiki 的意义
```

来源摘要页保持事实性。解释、比较、判断和跨资料洞察优先放到 `wiki/概念/` 或 `wiki/综合/`。

## 链接

内部链接使用 Obsidian `[[wikilink]]`。优先链接首次出现和关键上下文，不要机械地每次出现都链接。
