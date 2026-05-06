# LLM Wiki CN

![LLM Wiki CN 封面图](assets/llm-wiki-cn-cover.png)

中文 LLM Wiki 第二大脑工程包。

这个项目把 Andrej Karpathy 提出的 **LLM Wiki** 方法论，整理成一套适合中文 Obsidian 用户使用的工程模板：包含 vault 目录结构、AI 操作规则、Codex Skill、来源分流机制、Readwise 自动流入工作流、初始化脚本和日常维护脚本。

它的目标不是“让 AI 帮你多总结几篇文章”，而是让 AI 持续维护一个真正会积累、会连接、会更新的个人中文 wiki。

## 背景：为什么需要 LLM Wiki

很多人的知识管理系统会经历同一个问题：

```text
资料越来越多
→ 剪藏、划线、PDF、网页、转录散落在各处
→ 每次提问都要重新翻资料
→ 摘要和摘要之间没有连接
→ 旧判断不会被新资料更新
→ 最后知识库变成一个“保存过但很少再用”的仓库
```

传统 RAG、文件上传、NotebookLM 或普通 AI 摘要，通常是在你提问时临时检索资料，再让模型拼出一个答案。它们有用，但知识并没有真正沉淀下来。下次再问，AI 还是要重新找、重新读、重新拼。

LLM Wiki 的思路不同：

```text
原始资料进入 raw
→ LLM 读取并理解
→ 把重要信息编译进 wiki
→ 更新实体、概念、综合判断和交叉链接
→ 以后查询优先读 wiki，而不是每次重新扫 raw
```

换句话说，AI 不是临时回答问题，而是在维护一个持续演化的知识库。

## 最终能达到什么效果

持续使用后，你会得到一个这样的 Obsidian 第二大脑：

- 原始资料保存在 `raw/`，作为可追溯证据。
- AI 编译后的知识保存在 `wiki/`，包括来源页、实体页、概念页和综合页。
- 每次摄入资料时，AI 不只是写摘要，还会更新已有页面。
- 新资料和旧判断冲突时，AI 会标记矛盾或更新旧页面。
- 查询时，AI 会先读 `wiki/index.md`，再进入相关页面，而不是每次重读所有原始资料。
- Readwise、网页剪藏、转录等自动流入后，会先被分流，不会直接污染 wiki。
- `wiki/log.md` 会保留知识库的演化历史。
- `wiki/来源资料索引.md` 会记录哪些 raw 文件未处理、已摄入、暂存观察或发生更新。

最终效果是：

```text
资料被保存
→ 资料被分流
→ 资料被编译
→ 概念被连接
→ 判断被更新
→ 查询能复用已有结构
→ 知识库随时间复利增长
```

## 方法论来源

本项目的核心方法论来自 Andrej Karpathy 的 LLM Wiki 想法文件：

- [LLM Wiki by Andrej Karpathy](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)

Karpathy 原文提出了三个关键层次：

- **Raw sources**：不可修改的原始资料，是事实来源。
- **Wiki**：由 LLM 维护的 Markdown 知识层。
- **Schema**：告诉 LLM 如何维护这个 wiki 的规则文件，例如 `CLAUDE.md` 或 `AGENTS.md`。

原文还强调三个核心操作：

- **Ingest**：把新资料编译进 wiki。
- **Query**：基于 wiki 提问，并把有价值答案沉淀回 wiki。
- **Lint**：定期体检，检查矛盾、过时判断、孤儿页和缺失链接。

本项目在这个基础上做了中文化和工程化扩展。

## 参考项目

本项目也参考了 `obsidian-second-brain` 的工程化思路：

- [eugeniughelbur/obsidian-second-brain](https://github.com/eugeniughelbur/obsidian-second-brain)

这个项目把 LLM Wiki 思路扩展成更完整的 Obsidian/Claude Code 工作流，强调：

- 每次 ingest 不只是新增页面，而是重写和更新已有页面。
- 使用 scheduled agents 做夜间维护、综合和体检。
- 用 `content_hash` 等字段帮助判断来源是否变化。
- 让 vault 不是变大，而是变聪明。

LLM Wiki CN 借鉴了这些工程化方向，但针对中文 Obsidian 用户和自动来源流入场景做了重新设计。

## 本项目做了哪些扩展

Karpathy 原始方法更偏向：

```text
人手动选择一份资料
→ 放进 raw
→ 让 LLM 摄入
```

很多中文用户的真实工作流更像：

```text
Readwise / 网页剪藏 / 播客转录 / 视频转录
→ 每天自动进入 raw
→ 希望 AI 定期处理
```

这会带来一个新问题：如果所有自动流入的碎片都直接进入 wiki，wiki 很快会变成低质量摘要堆。

所以本项目增加了一个关键层：

```text
来源分流 Source Triage
```

AI 会先判断 `raw/` 中的资料属于：

- `建议摄入`
- `暂存观察`
- `忽略`
- `已摄入`
- `有更新`

只有真正值得编译的内容才进入 `wiki/`。

## 项目结构

```text
llm-wiki-cn/
  README.md                 # 项目介绍
  AI_INSTALL.md             # 给 AI 看的安装说明
  USER_GUIDE.md             # 给人看的完整教程
  LICENSE
  scripts/
    init_vault.py           # 初始化目标 Obsidian vault
  skills/
    llm-wiki-cn/            # Codex Skill
      SKILL.md
      agents/
      references/
      assets/
      scripts/
  templates/
    vault/                  # 可复制到 Obsidian vault 的模板
      AGENTS.md
      raw/
      wiki/
      output/
      scripts/
```

初始化后的 Obsidian vault 结构：

```text
你的 Obsidian Vault/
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

## 适合谁

- 用中文维护 Obsidian 第二大脑的人。
- Readwise、网页剪藏、转录资料每天自动进入 vault 的人。
- 想让 AI 不只是总结资料，而是持续维护知识结构的人。
- 想把原始资料、来源页、概念页、实体页和综合判断分层管理的人。
- 想把自己的知识库变成可查询、可追溯、可演化 wiki 的人。

## 不适合谁

- 只想做临时摘要，不需要长期维护知识库的人。
- 不希望 AI 修改任何 Markdown 文件的人。
- 资料量很少，直接手写笔记更高效的人。
- 只想要纯 RAG 搜索，不想维护 wiki 结构的人。

## 核心工作流

```text
自动收集 raw
→ AI 来源分流
→ 选择性摄入
→ 更新 wiki
→ 定期体检
→ 知识库持续复利
```

更具体地说：

```text
1. Readwise / 网页 / 转录进入 raw/
2. AI 扫描 raw/，对照 来源资料索引
3. AI 输出分流报告
4. 用户确认哪些值得摄入
5. AI 创建来源页，更新实体页、概念页和综合页
6. AI 更新 index.md、log.md、来源资料索引.md
7. 后续查询优先基于 wiki
```

## 快速安装

如果你使用 Codex，可以把这个仓库链接发给 AI：

```text
请按这个仓库的 AI_INSTALL.md，帮我安装中文 LLM Wiki 工程包：
https://github.com/GeekMai90/llm-wiki-cn

我的 Obsidian vault 路径是：/path/to/my-vault
```

如果你想手动初始化：

```bash
git clone https://github.com/GeekMai90/llm-wiki-cn.git
cd llm-wiki-cn
python3 scripts/init_vault.py --vault "/path/to/my-vault" --name "第二大脑"
```

然后在 AI 工具里打开目标 vault，让 AI 先读取 `AGENTS.md`。

## Codex Skill 安装

Codex 可以从 GitHub repo/path 安装 Skill：

```text
请从这个 GitHub 路径安装 Skill：
https://github.com/GeekMai90/llm-wiki-cn/tree/main/skills/llm-wiki-cn
```

安装后重启 Codex，使 Skill 生效。

## 日常使用提示词

每日分流：

```text
处理一下 raw 里的新增资料：先分流，更新来源资料索引和日志，不要直接摄入。
```

摄入来源：

```text
摄入 raw/readwise/articles/xxx.md，先给我关键洞察和建议建页对象，等我确认后再写 wiki。
```

查询：

```text
基于第二大脑回答这个问题：……
```

体检：

```text
给第二大脑做一次体检，按错误、警告、建议输出。
```

## 文档

- [AI_INSTALL.md](AI_INSTALL.md)：给 AI 看的安装指令。
- [USER_GUIDE.md](USER_GUIDE.md)：给人类看的完整教程。
- [skills/llm-wiki-cn/SKILL.md](skills/llm-wiki-cn/SKILL.md)：Codex Skill。
- [templates/vault/](templates/vault/)：可复制到 Obsidian vault 的模板。

## 致谢

本项目基于 Andrej Karpathy 的 LLM Wiki 方法论，并参考了 `obsidian-second-brain` 的工程化实践。LLM Wiki CN 的重点是中文化、Obsidian 模板化、Readwise/自动来源流入适配，以及可由 AI 直接安装和执行的工程包。

## 许可证

MIT
