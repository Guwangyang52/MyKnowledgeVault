# 提示词模板

## 把 raw 项目整理成 wiki

```text
请按照本 Obsidian 知识库的 CLAUDE.md / AGENTS.md 规则，整理 raw/<路径>/。

要求：
1. 先读取 CLAUDE.md、AGENTS.md、wiki/index.md。
2. 盘点 raw/<路径>/ 中的文件，判断资料类型：R/Python 分析项目、PDF/文献资料、方法概念、主题资料或混合项目。
3. 保留 raw 原始资料，不要覆盖或删除。
4. 如果是分析项目，生成或更新 wiki/analyses/<项目名>/，至少包含 README.md、manifest.yaml、code.R/code.py、data/、output/README.md。
5. 如果是文献资料，生成或更新 wiki/sources/<文献名>.md。
6. 如果是方法概念，生成或更新 wiki/concepts/<概念名>.md。
7. 如果是主题综述，生成或更新 wiki/synthesis/<主题>.md。
8. 更新 wiki/index.md 和 wiki/log.md。
9. 标记隐私数据、未授权文件、大文件和不适合发布到 GitHub 的内容。

重要结构要求：
- 分析项目必须是目录：wiki/analyses/<项目名>/README.md。
- 不要创建 wiki/analyses/线性回归.md、wiki/analyses/逻辑回归.md 这类扁平文件。
- 如果一个 raw 项目包含多个方法，应拆成多个 wiki/analyses/<方法名>/ 目录，或创建一个 synthesis 总览后链接到多个分析目录。

重要内容要求：
- README.md 不能只是摘要，必须写清问题背景、适用/不适用场景、输入字段表、依赖、代码逻辑、运行方式、输出解释、新数据适配、常见错误、AI 使用提示。
- code.R/code.py 必须从 raw 代码中清理出来，使用相对路径，默认读 data/、写 output/，并保留关键注释。
- data/ 必须有公开/脱敏示例数据，或 README.md 字段说明。
- output/ 必须有 README.md，解释每个预期图表/表格/文件。
- manifest.yaml 必须包含 retrieval_keywords、required_columns、outputs、raw_path、suitable_user_requests。
- 整理完成后运行 tools/audit_knowledge_vault.py，修复错误后再认为入库完成。
```

## 执行任务前先使用知识库

```text
执行这个任务前，请先读取本项目知识库：

1. CLAUDE.md
2. AGENTS.md
3. wiki/index.md

然后检索 wiki/analyses/*/manifest.yaml，找出是否已有可复用模板。若有匹配模板，先读取其 README.md、manifest.yaml 和 code.R/code.py，再决定如何执行。临时输出不要写入 wiki/，任务成功后再总结可沉淀内容。
```

## 把成功任务沉淀回知识库

```text
请把这次已经验证成功的任务总结成可沉淀知识候选：

1. 总结任务目标、输入、方法、关键代码、输出和限制。
2. 判断它应该进入 wiki/analyses、wiki/concepts、wiki/sources、wiki/synthesis，还是 my-skills。
3. 生成一份 knowledge_candidate.md。
4. 如果进入 wiki/analyses，必须整理成 README.md、manifest.yaml、code.R/code.py、data/、output/README.md 的目录结构。
5. 在我确认前，不要直接改写正式 wiki。
```
