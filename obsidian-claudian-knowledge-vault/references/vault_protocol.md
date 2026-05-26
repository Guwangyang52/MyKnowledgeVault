# 知识库协议

## 边界

知识库是长期记忆，应同时方便人在 Obsidian 中阅读，也方便 Codex、Claude Code 等代理通过普通文件系统读取。

使用原则：

- `raw/` 保存原始资料。
- `wiki/` 保存整理后的可复用知识。
- 外部项目目录保存执行任务、实验结果、构建产物、日志和临时输出。

## raw 约定

推荐目录：

```text
raw/analyses/<项目名>/
raw/papers/<论文或主题>/
raw/sources/<资料主题>/
```

可复用分析项目建议包含：

```text
README.md
SOURCE.md
data/
code/
output/
notes/
```

`README.md` 说明资料是什么。`SOURCE.md` 记录来源、授权、敏感性、是否可以再分发。

## wiki 约定

推荐目录：

```text
wiki/analyses/
wiki/concepts/
wiki/sources/
wiki/synthesis/
```

每个可复用分析单元建议包含：

```text
README.md
manifest.yaml
code.R 或 code.py
data/
output/
```

用 `output/README.md` 描述预期输出。不要把日常运行输出堆进 wiki。

## 分析知识单元深度标准

`wiki/analyses/<项目名>/README.md` 必须让另一个 AI 能独立复用该模板，至少包含：

- 问题背景
- 适用场景
- 不适用或谨慎使用场景
- 输入数据要求和字段表
- 环境和依赖
- 代码逻辑
- 运行方式
- 输出解释
- 新数据适配指南
- 常见错误和排查
- AI 使用提示
- 原始资料路径和关联链接

`code.R` 或 `code.py` 必须使用相对路径，默认读取 `data/`，默认写入 `output/`。如果 raw 代码不可运行，README 必须解释原因和修复建议。

`data/` 必须有公开/脱敏示例数据，或 `README.md` 字段说明。`output/` 必须有 `README.md` 说明预期输出和解读方式。

## manifest.yaml

基础模板：

```yaml
id:
title:
type: analysis_template
version: 0.1.0
status: draft
reuse_level:
problem_type:
methods: []
language:
main_code:
packages: []
source:
input_requirements:
  data_format: []
  required_columns: []
outputs: []
ai_usage:
  retrieval_keywords: []
  adaptation_rules: []
links:
  raw:
  concepts: []
  sources: []
tags: []
updated:
```

好的检索关键词应包含同义词、中文术语、英文术语、简称、包名和用户常见说法。

## 必须更新的索引

新增或重命名正式 wiki 页面时，更新 `wiki/index.md`。

更新 `wiki/log.md`，记录：

- 日期
- 新增或修改的知识单元
- raw 原始路径
- 敏感性和是否适合发布
- 未解决问题

## 质量检查清单

在把某个 wiki 单元称为“可复用”前，检查：

```text
[ ] 已链接 raw 原始路径
[ ] README 说明适用场景和限制
[ ] README 包含输入字段表、运行方式、输出解释、新数据适配和 AI 使用提示
[ ] manifest.yaml 存在并包含检索关键词
[ ] 代码使用相对路径或有明确输入说明
[ ] 数据是公开、合成或明确仅本地私有
[ ] 输出行为已说明
[ ] index 和 log 已更新
[ ] 没有密钥、隐私数据或本地绝对路径
```
