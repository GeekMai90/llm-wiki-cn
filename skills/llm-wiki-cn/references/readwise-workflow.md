# Readwise 工作流

Readwise 划线默认是原始资料线索，应该进入 `raw/`，不要直接进入 `wiki/`。

## 推荐结构

```text
raw/readwise/
  articles/
  books/
  tweets/
  podcasts/
```

如果同步工具会反复修改同一个文件，可以使用：

```text
raw/readwise-sync/      # 自动同步镜像
raw/readwise-snapshot/  # 摄入时生成的稳定快照
```

简单版本可以只用 `raw/readwise/`，但要依赖 `source_hash` 识别变化。

## 分流原则

- 单条孤立划线通常 `暂存观察`。
- 同一本书或同一文章中多条划线共同指向一个主题，可以 `建议摄入`。
- 多个不同来源反复出现同一概念，优先考虑综合页。
- 用户写了 note/comment 的划线，比纯划线优先级更高。
- 直接触发已有 wiki 页面更新的划线，优先摄入。

## 摄入方式

摄入 Readwise 时，不要把每条划线变成页面。优先：

- 为一本书、一篇文章或一个来源创建 `wiki/来源资料/`。
- 更新相关 `wiki/概念/`。
- 如果多个来源重复出现同一判断，创建或更新 `wiki/综合/`。
