# LLM Wiki 中文工程包使用教程

这份教程写给想把中文 Obsidian vault 改造成 LLM Wiki 第二大脑的使用者。

这套工程包的目标不是帮你“多存一些资料”，而是让 AI 持续维护一个中文 wiki：原始资料自动进入 `raw/`，AI 先分流，再把真正有价值的内容编译进 `wiki/`，最后形成可链接、可追溯、会更新的知识结构。

## 一、这个方法论是什么

LLM Wiki 的核心思想是：

```text
raw 原始资料
→ LLM 阅读、判断、编译
→ wiki 结构化知识层
→ 以后查询优先查 wiki
```

它和普通“AI 总结资料”不同。

普通总结通常是：

```text
给 AI 一篇文章
→ AI 输出一篇摘要
→ 摘要和其他资料之间没有持续关系
```

LLM Wiki 要做的是：

```text
给 AI 一份资料
→ AI 创建来源页
→ 更新相关实体页
→ 更新相关概念页
→ 标记矛盾
→ 补充交叉链接
→ 必要时生成综合页
→ 更新索引和日志
```

也就是说，资料不是被简单保存，而是被编译进一个会持续演化的 wiki。

## 二、最终会实现什么效果

安装并持续使用后，你会得到一个这样的知识库：

```text
第二大脑/
  raw/                 # 原始资料层
    readwise/
    articles/
    papers/
    transcripts/
    assets/
  wiki/                # AI 维护的知识层
    来源资料/
    实体/
    概念/
    综合/
    index.md
    log.md
    来源资料索引.md
  output/              # 报告和导出内容
  scripts/             # 扫描、体检、索引脚本
  AGENTS.md            # AI 操作规则
```

### 1. raw 是证据库

`raw/` 放原始资料，例如：

- Readwise 划线
- 网页剪藏
- 论文和报告
- 播客、视频、会议转录
- 图片和附件

AI 默认不修改 `raw/`。它只读取这些资料，把它们作为事实来源。

### 2. wiki 是知识层

`wiki/` 由 AI 维护。它不是剪藏仓库，而是编译后的知识结构。

常见页面包括：

- `wiki/来源资料/某篇文章.md`
- `wiki/实体/某个人.md`
- `wiki/概念/某个方法.md`
- `wiki/综合/某个跨资料判断.md`

### 3. index 是目录

`wiki/index.md` 是 AI 和人都能读的总目录。查询时，AI 会先看索引，再进入相关页面。

### 4. log 是时间线

`wiki/log.md` 记录每次分流、摄入、查询保存、体检和维护操作。它让 AI 知道最近做过什么。

### 5. 来源资料索引是处理状态表

`wiki/来源资料索引.md` 用来解决自动来源流入的问题。

它记录：

```text
raw 路径
处理状态
内容 hash
对应来源页
最近处理日期
说明
```

这样 AI 每天处理 `raw/` 时，不需要把所有资料重新读一遍，而是可以判断：

```text
没登记过 = 新资料
已登记且 hash 没变 = 已处理，跳过
已登记但 hash 变了 = 有更新，增量处理
状态为忽略 = 跳过
状态为暂存观察 = 等待更多相关资料
```

## 三、为什么需要“来源分流”

Karpathy 原始 LLM Wiki 模式默认是：

```text
人挑一份资料
→ 放进 raw
→ 让 LLM 摄入
```

但很多人的真实使用方式是：

```text
Readwise / 网页剪藏 / 转录
→ 每天自动进入 raw
→ 希望 AI 定期处理
```

这就多了一个风险：如果 AI 把所有自动流入的碎片都写进 `wiki/`，wiki 会变成自动摘要垃圾场。

所以本工程包增加了“来源分流”：

```text
自动进入 raw
→ AI 分流
→ 建议摄入 / 暂存观察 / 忽略 / 有更新 / 已摄入
→ 只把值得编译的内容写入 wiki
```

分流层的作用是保护 `wiki/` 的质量。

## 四、工程包包含什么

当前工程包目录是：

```text
技能模板/
  LLM Wiki 中文工程包使用教程.md
  README.md
  skills/
    llm-wiki-cn/
      SKILL.md
      agents/
        openai.yaml
      assets/
        AGENTS.template.md
      references/
        methodology.md
        vault-schema.md
        page-schema.md
        source-triage.md
        readwise-workflow.md
      scripts/
        scan_raw.py
        wiki_health.py
        rebuild_index.py
```

其中：

- `SKILL.md`：给 AI 看的总操作说明。
- `assets/AGENTS.template.md`：初始化新 vault 时复制的规则模板。
- `references/`：方法论、目录规范、页面规范、分流标准、Readwise 工作流。
- `scripts/`：可复制到 vault 根目录的确定性脚本。
- `agents/openai.yaml`：Codex 技能列表中展示用的元数据。

## 五、如何安装到一个新 vault

下面假设你的目标 Obsidian vault 是：

```text
/path/to/你的Vault
```

### 第一步：复制 Skill

把这个目录复制到 Codex skills 目录，或分发给其他用户安装：

```text
技能模板/skills/llm-wiki-cn/
```

如果只是自己使用，不安装 Skill 也可以，直接把模板和脚本复制进目标 vault。

### 第二步：创建 vault 结构

在目标 vault 中创建：

```text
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
output/
scripts/
```

### 第三步：复制 AGENTS 模板

把：

```text
技能模板/skills/llm-wiki-cn/assets/AGENTS.template.md
```

复制为目标 vault 根目录的：

```text
AGENTS.md
```

然后把标题中的 `{{知识库名称}}` 改成你的知识库名称。

### 第四步：创建三个核心文件

在 `wiki/` 下创建：

```text
wiki/index.md
wiki/log.md
wiki/来源资料索引.md
```

最小内容可以是：

```markdown
# 索引

## 来源资料

## 实体

## 概念

## 综合
```

```markdown
# 日志

按时间记录所有操作。
```

```markdown
---
tags: [系统, 来源分流, 维护]
sources: []
created: YYYY-MM-DD
updated: YYYY-MM-DD
aliases: [来源处理登记表, Source Registry]
---

# 来源资料索引

| raw 路径 | 状态 | hash | 对应来源页 | 最近处理 | 说明 |
|---|---|---|---|---|---|
```

### 第五步：复制脚本

把 Skill 中的脚本复制到目标 vault 的 `scripts/`：

```text
skills/llm-wiki-cn/scripts/scan_raw.py
skills/llm-wiki-cn/scripts/wiki_health.py
skills/llm-wiki-cn/scripts/rebuild_index.py
```

复制后可运行：

```bash
python3 scripts/scan_raw.py --vault .
python3 scripts/wiki_health.py --vault .
python3 scripts/rebuild_index.py --vault .
```

## 六、安装后日常怎么用

### 场景 1：每天处理新资料

你可以对 AI 说：

```text
处理一下今天 raw 里的新资料，先分流，不要直接摄入。
```

AI 应该做：

```text
运行 scripts/scan_raw.py
→ 找出未处理和有更新的来源
→ 给出分流报告
→ 更新 来源资料索引
→ 追加 log
```

分流报告大概长这样：

```markdown
## 今日来源分流

### 建议摄入
- `raw/readwise/articles/a.md` — 与已有 [[LLM Wiki]]、[[摄入]] 主题高度相关。

### 暂存观察
- `raw/readwise/books/b.md` — 单条划线有启发，但上下文不足。

### 忽略
- `raw/articles/c.md` — 工具更新公告，短期价值高，长期知识价值低。
```

### 场景 2：确认摄入某些来源

你可以说：

```text
把刚才建议摄入的两篇处理进 wiki。
```

AI 应该做：

```text
完整读取来源
→ 先给 3-5 个关键洞察
→ 询问是否有强调或忽略方向
→ 创建或更新来源页
→ 更新实体、概念、综合页
→ 更新 index/log/来源资料索引
```

### 场景 3：基于第二大脑提问

你可以说：

```text
基于第二大脑，讲讲 LLM Wiki 和 RAG 的区别。
```

AI 应该做：

```text
先读 wiki/index.md
→ 读取相关 wiki 页面
→ 必要时回源
→ 用 [[页面名]] 引用回答
→ 如果回答有长期价值，询问是否保存为综合页
```

### 场景 4：体检知识库

你可以说：

```text
给第二大脑做一次体检。
```

AI 应该做：

```text
运行 scripts/wiki_health.py
→ 检查断链、孤儿页、缺 frontmatter、索引缺失
→ 检查矛盾、过时判断、重复概念、来源登记问题
→ 输出错误 / 警告 / 建议
→ 必要时修复并追加 log
```

### 场景 5：Readwise 自动导入

推荐让 Readwise 导入到：

```text
raw/readwise/
```

如果你的 Readwise 同步工具会反复更新同一个文件，不要担心。`scan_raw.py` 会计算 hash，AI 可以根据 `source_hash` 判断是否有更新。

Readwise 划线不要直接全部变成 wiki 页面。默认规则是：

```text
单条孤立划线 = 暂存观察
多条划线指向同一主题 = 建议摄入
能更新已有概念/实体 = 建议摄入
多个来源重复出现的判断 = 综合页候选
```

## 七、推荐的日常节奏

### 每天

```text
处理 raw 新资料，先分流。
```

如果分流结果里有明确高价值来源，再让 AI 摄入。

### 每周

```text
检查本周暂存观察的来源，有没有值得合并摄入的主题。
```

重点看多个来源是否反复出现同一概念。

### 每月

```text
做一次第二大脑体检。
```

重点检查：

- 是否有断链
- 是否有孤儿页
- 是否有重复概念
- 是否有过时判断
- 是否有来源登记不一致
- 是否需要生成新的综合页

## 八、判断这套系统有没有跑对

跑对的表现：

- `wiki/` 页面数量增长不快，但质量越来越高。
- 概念页会被多份来源持续更新。
- 查询时 AI 能先查 `index.md`，再读相关页面，而不是重读所有 raw。
- `wiki/log.md` 能看出知识库演化历史。
- `wiki/来源资料索引.md` 能清楚区分新资料、已摄入资料和有更新资料。
- Readwise 划线不会直接污染 wiki，而是先被分流。

跑偏的表现：

- 每条划线都变成一个页面。
- `wiki/来源资料/` 只有摘要，没有更新任何概念或实体。
- `index.md` 长期不更新。
- `log.md` 没有操作记录。
- AI 每次查询都重新扫全部 `raw/`。
- 页面之间没有 `[[wikilinks]]`。

## 九、最小可用提示词

### 初始化

```text
按 llm-wiki-cn 的规则，帮我把当前目录初始化成中文 LLM Wiki 第二大脑。
```

### 每日分流

```text
处理一下 raw 里的新增资料：先分流，更新来源资料索引和日志，不要直接摄入。
```

### 摄入

```text
摄入 raw/readwise/articles/xxx.md，先给我关键洞察和建议建页对象，等我确认后再写 wiki。
```

### 查询

```text
基于第二大脑回答这个问题：……
```

### 体检

```text
给第二大脑做一次体检，按错误、警告、建议输出。
```

## 十、一句话总结

这套工程包把 Karpathy 的 LLM Wiki 方法论扩展成适合自动来源流入的中文 Obsidian 工作流：

```text
自动收集 raw
→ AI 分流
→ 选择性摄入
→ 更新 wiki
→ 定期体检
→ 让知识库持续复利
```

它真正保护的是 `wiki/` 的质量：不是所有资料都进知识层，只有经过分流和编译的内容才进入。
