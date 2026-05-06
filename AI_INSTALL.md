# AI 安装说明

这份文件写给 AI agent。用户会把本仓库链接和 Obsidian vault 路径发给你。你的任务是把中文 LLM Wiki 工程包安装到目标 vault，并在支持 Skill 的环境中安装 `llm-wiki-cn` Skill。

## 用户需要提供

- 目标 Obsidian vault 路径。
- 知识库名称，默认 `第二大脑`。
- 是否允许覆盖已有文件。默认不覆盖。

## 安装原则

1. 不要复制示例内容到用户 vault，除非用户明确要求。
2. 如果目标 vault 已有 `AGENTS.md`、`CLAUDE.md` 或 `_CLAUDE.md`，不要直接覆盖，先展示差异或创建 `AGENTS.llm-wiki-cn.md`。
3. 如果目标 vault 已有 `wiki/index.md`、`wiki/log.md` 或 `wiki/来源资料索引.md`，不要覆盖，保留用户已有内容。
4. 可以创建缺失目录和缺失文件。
5. 安装后运行基础验证脚本。

## Codex Skill 安装

如果当前环境支持 Codex Skill 安装，安装：

```text
skills/llm-wiki-cn/
```

安装目标通常是：

```text
~/.codex/skills/llm-wiki-cn
```

安装完成后告诉用户重启 Codex。

如果不能直接安装 Skill，就读取 `skills/llm-wiki-cn/SKILL.md`，按其中工作流操作。

## Vault 初始化步骤

设目标路径为 `<vault>`。

1. 创建目录：

```text
<vault>/raw/readwise/
<vault>/raw/articles/
<vault>/raw/papers/
<vault>/raw/transcripts/
<vault>/raw/assets/
<vault>/wiki/来源资料/
<vault>/wiki/实体/
<vault>/wiki/概念/
<vault>/wiki/综合/
<vault>/output/
<vault>/scripts/
```

2. 复制脚本：

```text
templates/vault/scripts/scan_raw.py -> <vault>/scripts/scan_raw.py
templates/vault/scripts/wiki_health.py -> <vault>/scripts/wiki_health.py
templates/vault/scripts/rebuild_index.py -> <vault>/scripts/rebuild_index.py
```

3. 创建规则文件：

```text
templates/vault/AGENTS.md -> <vault>/AGENTS.md
```

把 `{{知识库名称}}` 替换为用户提供的名称。

如果 `<vault>/AGENTS.md` 已存在，不要覆盖。创建：

```text
<vault>/AGENTS.llm-wiki-cn.md
```

并提醒用户需要合并规则。

4. 创建基础 wiki 文件。

如果不存在，创建 `<vault>/wiki/index.md`：

```markdown
# 索引

这是 wiki 层的总目录。每次摄入资料后都要更新。

## 来源资料

## 实体

## 概念

## 综合
```

如果不存在，创建 `<vault>/wiki/log.md`：

```markdown
# 日志

按时间记录所有操作。
```

如果不存在，创建 `<vault>/wiki/来源资料索引.md`：

```markdown
---
tags: [系统, 来源分流, 维护]
sources: []
created: YYYY-MM-DD
updated: YYYY-MM-DD
aliases: [来源处理登记表, Source Registry]
---

# 来源资料索引

这个文件记录 raw 中原始资料的处理状态，供每日来源分流和摄入流程使用。

| raw 路径 | 状态 | hash | 对应来源页 | 最近处理 | 说明 |
|---|---|---|---|---|---|
```

5. 运行验证：

```bash
python3 <vault>/scripts/scan_raw.py --vault <vault>
python3 <vault>/scripts/wiki_health.py --vault <vault>
```

6. 给用户交付结果：

- 已创建哪些目录。
- 已复制哪些脚本。
- 是否安装 Skill。
- 是否发现已有规则文件冲突。
- 下一步建议用户把 Readwise 或剪藏资料导入 `raw/`。

## 安装后默认日常操作

用户说“处理 raw / 每日处理 / 处理 Readwise”时：

1. 运行 `scripts/scan_raw.py`。
2. 对照 `wiki/来源资料索引.md`。
3. 输出分流报告。
4. 不直接摄入，除非用户确认或本地规则授权。

用户说“摄入”时：

1. 完整读取来源。
2. 先给 3-5 个关键洞察。
3. 确认后更新 `wiki/来源资料/`、`wiki/实体/`、`wiki/概念/`、`wiki/综合/`。
4. 更新 `index.md`、`log.md`、`来源资料索引.md`。

用户查询时：

1. 先读 `wiki/index.md`。
2. 再读相关 wiki 页面。
3. 必要时回源到 `raw/`。

用户体检时：

1. 运行 `scripts/wiki_health.py`。
2. 检查断链、孤儿页、索引缺失、来源登记不一致、过时判断和矛盾。
