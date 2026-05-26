---
name: obsidian-claudian-knowledge-vault
description: 用 Obsidian、Claudian、Claude Code、Codex 或其他本地 AI 编程代理建立和维护 AI 可读的知识库。适用于用户想创建可复用知识库、把原始笔记/代码/PDF 笔记/项目资料整理成结构化 wiki、设计 CLAUDE.md/AGENTS.md 规则、初始化 raw/wiki Obsidian 目录，或让 AI 在写代码、科研分析、文档整理和任务执行前自动参考本地知识库的场景。
---

# Obsidian + Claudian 知识库

## 核心思想

建立一个以 Obsidian 为主界面的本地知识库，并把内容分成两层：

```text
raw/   原始资料、笔记、导入文件、原始代码、数据
wiki/  已整理、结构化、可复用、适合 AI 阅读的知识
```

用 Claudian 或其他 LLM 把 `raw/` 中的资料编译成 `wiki/` 中的知识单元。让 Codex 或 Claude Code 在执行任务前读取 `wiki/index.md`、相关 `manifest.yaml` 和链接页面。

知识库负责长期记忆。临时代码、分析输出、日志和实验结果应放在用户的项目目录或执行目录中，不要直接污染 `wiki/`。

## 快速开始

如果用户要创建一个新知识库，运行：

```powershell
python <skill-dir>/scripts/init_knowledge_vault.py <目标知识库路径> --title "我的知识库"
```

然后提示用户用 Obsidian 打开 `<目标知识库路径>`，并让 Claudian、Codex 或 Claude Code 先读取：

```text
CLAUDE.md
AGENTS.md
wiki/index.md
```

如果用户已有 Obsidian 库，不要覆盖。先检查现有内容，只补充缺失目录和规则文件。

## 推荐目录

除非用户已有强约定，否则使用：

```text
<vault>/
  CLAUDE.md
  AGENTS.md
  首页.md
  raw/
    analyses/
    papers/
    sources/
  wiki/
    index.md
    log.md
    analyses/
    concepts/
    sources/
    synthesis/
  templates/
```

`raw/` 用于保存可追溯的原始资料。`wiki/` 用于保存已经清理、总结、结构化、互相链接、可复用的知识。

## 导入资料流程

当用户要求导入、整理或知识库化某批资料时：

1. 读取 `CLAUDE.md`、`AGENTS.md` 和 `wiki/index.md`。
2. 检查目标 `raw/` 文件夹，判断资料类型：分析项目、论文/资料来源、概念材料、主题综述或混合材料。
3. 保留原始文件，不要随意删除、覆盖或“清理”源资料。
4. 将可长期复用的内容整理到对应的 `wiki/` 区域。
5. 更新 `wiki/index.md` 和 `wiki/log.md`。
6. 在发布或分享前，标记隐私、敏感、大体积、未授权或不适合开源的文件。

详细标准见 `references/vault_protocol.md`。

## 分析模板流程

对于可复用的 R/Python/统计/代码项目，创建：

```text
wiki/analyses/<项目名>/
  README.md
  manifest.yaml
  code.R 或 code.py
  data/
  output/
```

不要把分析项目整理成 `wiki/analyses/线性回归.md`、`wiki/analyses/逻辑回归.md` 这种扁平文件。即使只是单个方法，也必须使用目录结构：`wiki/analyses/<项目名>/README.md`。

`README.md` 必须说明：

- 问题背景
- 适用场景
- 不适用或谨慎使用场景
- 输入数据要求
- 环境和依赖
- 代码逻辑
- 运行方式
- 输出解释
- 新数据适配指南
- 常见错误和排查
- AI 使用提示
- 原始资料和相关概念链接

内容不能停留在摘要层面。整理目标是让另一个 Codex / Claude Code 只读该目录，就能判断何时复用、如何准备数据、如何运行代码、如何解释输出、如何适配新任务。

代码整理要求：

- 清理 raw 中的探索性代码，沉淀成 `code.R` 或 `code.py`。
- 使用相对路径，默认读取 `data/`，默认写入 `output/`。
- 按读取数据、预处理、建模、诊断、输出分段。
- 对关键参数、变量列和输出文件写注释。
- 如果 raw 代码暂时不可运行，在 README 中说明缺失文件、错误原因和修复建议。

数据和输出要求：

- `data/` 至少包含公开/脱敏示例数据，或 `README.md` 字段说明。
- `output/` 至少包含 `README.md` 输出说明。
- 对已有可公开图表/表格，应整理进 `output/` 并解释含义。

`manifest.yaml` 用于后续检索。关键词要覆盖用户真实可能说出的自然语言、简称、中文/英文术语和常用包名。

整理后可运行 `scripts/audit_knowledge_vault.py <vault>` 检查基础结构和复用标准。

## 文献、概念和综述流程

单篇论文或资料来源写入：

```text
wiki/sources/<资料名>.md
```

方法、术语或概念写入：

```text
wiki/concepts/<概念名>.md
```

多资料合成的主题写入：

```text
wiki/synthesis/<主题>.md
```

资料笔记要事实清楚、来源可追溯。综述笔记要明确哪些判断来自哪些来源。

## 提示词模板

当用户需要 Claudian/Codex/Claude Code 的提示词时，读取 `references/prompt_templates.md` 并按具体路径改写。优先使用简短、明确、指向规则文件和具体 `raw/` 路径的提示词。

## 边界

- 不发布、不提交隐私数据、患者数据、密钥、本地绝对路径、未授权 PDF/PPT/Word 文件。
- 不在 `wiki/` 里执行临时任务或保存普通运行输出。
- 未验证的一次性结果不要直接沉淀为长期知识，先让用户确认。
- 除非用户明确需要，否则不要把知识库绑定到自定义平台。
- 第一版优先使用 Markdown、相对路径、YAML manifest 和简单脚本，不要过早引入数据库、服务端或复杂 UI。

## 什么时候建议做平台

如果用户主要需要知识沉淀、检索、AI 可读规则和模板复用，保持为 skill + Obsidian 知识库协议即可。

只有当用户反复需要自动上下文路由、多 Agent 编排、定时维护、权限发布、非技术用户 UI 时，才建议另做平台层。
