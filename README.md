# Obsidian + Claudian AI 知识库 Skill

这是一个用于搭建本地 AI 可读知识库的 Codex skill。它帮助用户用 Obsidian 管理知识，用 Claudian、Codex、Claude Code 或其他 AI 代理把原始资料整理成结构化 `wiki/` 知识库。

## 它能做什么

这个项目提供：

- 一个 Codex skill：`obsidian-claudian-knowledge-vault/`
- 一个初始化脚本：生成接近“医学科研进化知识库”风格的 Obsidian 知识库目录、`CLAUDE.md`、`AGENTS.md`、`raw/`、`wiki/`、`_templates/` 和日志
- 一套知识库编译规则：规定 raw 资料如何整理成可被 Codex / Claude Code 调用的 wiki 知识
- 一组提示词模板：指导 Claudian、Codex 或 Claude Code 逐步整理知识库
- 一个质检脚本：检查分析项目是否达到结构和复用标准

它不是 Obsidian 插件，也不是独立桌面软件。它的定位是：

```text
Obsidian 作为知识库界面
Claudian / Codex / Claude Code 作为整理和执行助手
本 skill 提供规则、流程、模板和初始化脚本
```

## 适合谁

适合想要建立这类系统的用户：

```text
raw 原始资料
-> Obsidian / Claudian / AI 整理
-> wiki 结构化知识
-> Codex / Claude Code 执行任务时读取知识库
-> 成功经验再沉淀回 wiki
```

## 安装到 Codex

先 clone 本仓库：

```powershell
git clone <你的 GitHub 仓库地址>
cd <仓库目录>
```

把 skill 文件夹复制到 Codex skills 目录：

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.codex\skills"
Copy-Item -Recurse -Force ".\obsidian-claudian-knowledge-vault" "$env:USERPROFILE\.codex\skills\"
```

安装后，可以在 Codex 中这样说：

```text
Use $obsidian-claudian-knowledge-vault 帮我在 D:\MyKnowledgeVault 初始化一个 Obsidian 知识库，并指导我后续用 Claudian 整理 raw 资料。
```

## 不安装 Codex 也能用

如果你暂时不用 Codex，也可以直接运行初始化脚本：

```powershell
python .\obsidian-claudian-knowledge-vault\scripts\init_knowledge_vault.py "D:\MyKnowledgeVault" --title "我的知识库"
```

初始化后会生成类似下面的结构：

```text
D:\MyKnowledgeVault\
├── CLAUDE.md
├── AGENTS.md
├── 首页.md
├── raw/
│   ├── analyses/
│   ├── papers/
│   └── sources/
├── wiki/
│   ├── analyses/
│   ├── concepts/
│   ├── sources/
│   ├── synthesis/
│   ├── index.md
│   └── log.md
└── _templates/
    ├── analysis-README.md
    ├── analysis-manifest.yaml
    ├── analysis-code.R
    ├── analysis-code.py
    ├── data-README.md
    ├── output-README.md
    ├── concept.md
    └── source.md
└── tools/
    └── audit_knowledge_vault.py
```

然后用 Obsidian 打开：

```text
D:\MyKnowledgeVault
```

接着让 Claudian、Claude Code、Codex 或其他 AI 先读取：

```text
D:\MyKnowledgeVault\CLAUDE.md
D:\MyKnowledgeVault\AGENTS.md
D:\MyKnowledgeVault\wiki\index.md
```

## 第一次整理资料

把原始资料放入：

```text
D:\MyKnowledgeVault\raw\
```

例如：

```text
D:\MyKnowledgeVault\raw\analyses\我的Python分析项目\
D:\MyKnowledgeVault\raw\papers\某篇论文\
D:\MyKnowledgeVault\raw\sources\某个主题资料\
```

然后在 Claudian、Claude Code 或 Codex 中使用类似提示：

```text
请按照这个 Obsidian 知识库的 CLAUDE.md / AGENTS.md 规则，整理 raw/analyses/我的Python分析项目/。

要求：
1. 先读取 CLAUDE.md、AGENTS.md、wiki/index.md。
2. 盘点 raw 中的文件，判断资料类型。
3. 保留 raw 原始资料，不要覆盖或删除。
4. 如果是分析项目，生成或更新 wiki/analyses/<项目名>/。
5. 至少包含 README.md、manifest.yaml、code.py 或 code.R、data/、output/README.md。
6. 更新 wiki/index.md 和 wiki/log.md。
7. 标记隐私数据、未授权文件、大文件和不适合发布到 GitHub 的内容。
```

注意：分析项目必须生成目录结构：

```text
wiki/analyses/<项目名>/README.md
```

不要生成这种扁平结构：

```text
wiki/analyses/线性回归.md
wiki/analyses/逻辑回归.md
```

内容也不能只是摘要。每个分析项目必须整理到足够让 Codex / Claude Code 复用的程度：

- `README.md` 写清问题背景、适用/不适用场景、输入字段表、依赖、代码逻辑、运行方式、输出解释、新数据适配、常见错误和 AI 使用提示。
- `code.R` 或 `code.py` 从 raw 代码中清理出来，使用相对路径，默认读 `data/`、写 `output/`。
- `data/` 放公开/脱敏示例数据，或至少放字段说明。
- `output/` 放输出说明，解释每个图表/表格/文件的含义。
- `manifest.yaml` 写清检索关键词、输入要求、输出、原始资料路径和适合的用户请求。

整理后可以运行：

```powershell
python .\tools\audit_knowledge_vault.py "D:\MyKnowledgeVault"
```

如果提示错误，说明这个知识单元还没有达到可复用入库标准。

更多提示词见：

```text
obsidian-claudian-knowledge-vault/references/prompt_templates.md
```

## 需要哪些工具

最低需要：

- Obsidian：打开和维护本地知识库
- Python：运行初始化脚本

推荐搭配：

- Claudian：在 Obsidian 中辅助整理 raw 资料
- Codex：安装本 skill 后按规则初始化和维护知识库
- Claude Code：读取 `CLAUDE.md` / `AGENTS.md` 后参与整理和任务执行

## 重要边界

- 这个 skill 不能替代 AI 模型本身。它提供规则和脚手架，真正整理资料需要 Claudian、Codex、Claude Code 或其他 AI。
- Obsidian 负责保存和展示知识库，不负责自动理解和重写资料。
- `raw/` 保存原始资料，`wiki/` 保存可复用知识。
- 不要把隐私数据、患者数据、密钥、本地绝对路径、未授权 PDF/PPT/Word 文件发布到 GitHub。

## 推荐工作方式

1. 用脚本初始化 Obsidian 知识库。
2. 用 Obsidian 打开知识库。
3. 把资料放入 `raw/`。
4. 用 Claudian 或其他 AI 按 `CLAUDE.md` / `AGENTS.md` 规则整理。
5. 把可复用内容沉淀到 `wiki/`。
6. 以后让 Codex 或 Claude Code 执行任务前先读取 `wiki/index.md` 和相关知识单元。

