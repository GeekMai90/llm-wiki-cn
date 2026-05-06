# LLM Wiki CN

中文 LLM Wiki 第二大脑工程包。

它把 Karpathy 的 LLM Wiki 方法论扩展成适合中文 Obsidian、Readwise 自动导入、网页剪藏和转录资料的工程模板：资料先进入 `raw/`，AI 先分流，再把真正有价值的内容编译进 `wiki/`。

## 最终效果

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

## 核心工作流

```text
自动收集 raw
→ AI 来源分流
→ 选择性摄入
→ 更新 wiki
→ 定期体检
→ 知识库持续复利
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

## 许可证

MIT
