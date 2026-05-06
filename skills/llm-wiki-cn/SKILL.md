---
name: llm-wiki-cn
description: 初始化、维护和分发中文 LLM Wiki 第二大脑工作流。适用于 Obsidian vault、raw/wiki/output 三层知识库、Readwise 或网页剪藏自动流入、来源分流、摄入、查询、体检、索引和日志维护。
---

# 中文 LLM Wiki

把自动流入的原始资料编译成可链接、可追溯、会更新的中文 wiki。核心不是总结资料，而是维护一个介于 `raw/` 和用户之间的知识层。

## 先读本地规则

如果 vault 根目录存在 `AGENTS.md`、`CLAUDE.md`、`_CLAUDE.md` 或类似规则文件，先读它。本 Skill 只提供通用工作流；本地规则优先。

## 目录模型

默认结构：

```text
raw/                 # 原始资料层，LLM 默认不修改
wiki/                # LLM 编译和维护的知识层
  来源资料/
  实体/
  概念/
  综合/
  index.md
  log.md
  来源资料索引.md
output/              # 查询报告和导出产物
scripts/             # 扫描、体检、索引脚本
```

详细目录、frontmatter 和模板见 `references/vault-schema.md`。

## 操作选择

- 用户说“初始化第二大脑”：复制 `assets/AGENTS.template.md`，创建目录、`wiki/index.md`、`wiki/log.md`、`wiki/来源资料索引.md`，再复制 `scripts/`。
- 用户说“处理 raw / 每日处理 / 处理 Readwise / 看看新资料”：执行来源分流。
- 用户指定某个来源并说“摄入”：执行摄入。
- 用户基于第二大脑提问：执行查询。
- 用户说“体检 / 审计 / lint / 健康检查”：执行体检。
- 用户要把这套方案给别人用：保留本 Skill 目录，按 `references/vault-schema.md` 和 `assets/AGENTS.template.md` 初始化目标 vault。

## 来源分流

来源分流替代“人手动挑选一个来源”的动作，适合 Readwise、网页剪藏、转录等自动进入 `raw/` 的场景。

1. 运行 `scripts/scan_raw.py --vault <vault>`，或等价扫描 `raw/`。
2. 对照 `wiki/来源资料索引.md` 和来源页 frontmatter 的 `sources`、`source_hash`。
3. 给出分流报告：`建议摄入`、`暂存观察`、`忽略`、`有更新`、`已摄入`。
4. 只在用户确认或本地规则授权时摄入。
5. 分流后更新 `wiki/来源资料索引.md`，并追加 `wiki/log.md`。

分流标准见 `references/source-triage.md`。Readwise 特殊规则见 `references/readwise-workflow.md`。

## 摄入

摄入不是保存摘要，而是把来源编译进 wiki。

1. 完整读取来源。
2. 先给用户 3-5 个关键洞察、建议建页对象和可能矛盾点。
3. 确认后创建或更新 `wiki/来源资料/`。
4. 更新相关 `wiki/实体/`、`wiki/概念/`、`wiki/综合/` 页面。
5. 补 `[[wikilinks]]`，保留来源依据。
6. 更新 `wiki/index.md`、`wiki/log.md`、`wiki/来源资料索引.md`。

摄入后，wiki 应该变得更准确、更连接、更当前；不应该只是多一篇摘要。

## 查询

1. 先读 `wiki/index.md`。
2. 再读相关 wiki 页面，并顺着关键 `[[wikilinks]]` 扩展。
3. 必要时回到 `wiki/来源资料/` 和 `raw/`。
4. 用中文回答，并引用 `[[页面名]]`。
5. 如果回答产生可复用的新判断，询问是否保存到 `wiki/综合/`。

## 体检

运行 `scripts/wiki_health.py --vault <vault>`，再做 LLM 判断：

- 断链、孤儿页、缺 frontmatter、索引缺失。
- 旧判断是否被新来源替代。
- 页面之间是否有矛盾。
- 多次出现但没有独立页面的重要概念。
- `wiki/来源资料索引.md` 是否与 `raw/` 和来源页一致。

体检报告默认按“错误 / 警告 / 建议”输出。

## 参考文件

- `references/methodology.md`：方法论解释。
- `references/vault-schema.md`：目录、页面和状态文件规范。
- `references/source-triage.md`：来源分流标准。
- `references/readwise-workflow.md`：Readwise 自动流入处理。
- `references/page-schema.md`：页面 frontmatter 和正文模板。
