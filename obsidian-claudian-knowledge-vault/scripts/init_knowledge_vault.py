from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path


def write_if_missing(path: Path, content: str) -> bool:
    if path.exists():
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.strip() + "\n", encoding="utf-8")
    return True


def mkdir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def claude_rules(title: str) -> str:
    return f"""
# {title} — AI 知识库使用手册

你正在一个本地 Obsidian + LLM Wiki 知识库中工作。这个知识库的目标是把用户随手丢进来的原始资料，整理成适合人和 AI 长期复用的结构化知识。

## 这是什么

这是一个本地优先的 AI 可读知识库：

```text
raw/         原始素材，用户随便丢，只读不删改
wiki/        LLM 编译后的结构化知识，核心在这里
_templates/  Obsidian 和 AI 共用的标准模板
```

## 标准目录

```text
raw/
├── papers/                 论文 PDF、Word、网页存档、文献资料
└── analyses/               原始分析项目，可以包含 R/Python/Excel/图片/笔记

wiki/
├── sources/                文献或资料来源笔记，每篇/每个来源一张
├── concepts/               核心概念、方法、术语
├── analyses/               整理后的数据分析项目
│   └── <项目名>/
│       ├── README.md       问题、方法、结论、解释、适配指南
│       ├── manifest.yaml   检索元数据
│       ├── code.py 或 code.R
│       ├── data/
│       └── output/
├── synthesis/              跨资料综合、方法对比、主题综述
├── index.md                全局索引
└── log.md                  操作日志
```

## 铁规则

- `raw/` 是原始资料层，只读、可追溯，不要随意删除或覆盖。
- `wiki/` 是结构化知识层，必须整洁、可检索、可复用。
- **分析项目必须是目录，不允许写成 `wiki/analyses/某方法.md` 这种扁平文件。**
- 分析项目统一写成 `wiki/analyses/<项目名>/README.md`，并配套 `manifest.yaml`、代码、data、output。
- 临时运行结果、日志和实验输出不要直接写入正式 `wiki/`。
- 不要把隐私数据、患者数据、密钥、本地绝对路径、未授权 PDF/PPT/Word 文件放进可发布内容。

## Query：用户提问时

1. 先读 `wiki/index.md`。
2. 如果是分析或代码任务，优先查 `wiki/analyses/*/manifest.yaml`。
3. 对命中的项目，读取 `README.md`、`manifest.yaml`、`code.py` 或 `code.R`。
4. 优先复用已有分析模板，而不是从零写。
5. 如需执行任务，把临时任务放到用户指定项目目录，不要污染 `wiki/`。

## Ingest：添加新资料时

### 添加新分析项目

用户只需要把资料放到：

```text
raw/analyses/<原始项目名>/
```

AI 必须整理成：

```text
wiki/analyses/<整理后的项目名>/
├── README.md
├── manifest.yaml
├── code.py 或 code.R
├── data/
└── output/
```

`README.md` 必须包含：

- 问题背景
- 适用场景
- 输入数据要求
- 环境和依赖
- 代码逻辑
- 输出解释
- 新数据适配指南
- AI 使用提示
- 原始资料路径

### 添加新文献或资料

整理到：

```text
wiki/sources/<资料名>.md
```

### 添加新概念

整理到：

```text
wiki/concepts/<概念名>.md
```

不允许留下空白概念节点。发现空白概念文件时，应根据上下文补全定义、要点、使用场景和关联链接。

### 添加综合主题

整理到：

```text
wiki/synthesis/<主题>.md
```

## 每次整理后必须更新

- `wiki/index.md`
- `wiki/log.md`

`index.md` 是 AI 的入口，不更新索引就等于知识没有真正入库。
"""


def index_md(title: str) -> str:
    today = date.today().isoformat()
    return f"""
# {title} · 全局索引

> AI 使用入口：收到用户问题后，先扫描此索引定位相关内容。
> 每次新增或修改正式 wiki 内容后，请更新这里。

---

## 目录概览

| 目录 | 说明 | 条目数 |
|---|---|---|
| `wiki/sources/` | 文献或资料来源笔记 | 0 |
| `wiki/concepts/` | 核心概念、方法、术语 | 0 |
| `wiki/analyses/` | 数据分析项目 | 0 |
| `wiki/synthesis/` | 主题综述和综合比较 | 0 |

---

## 文献笔记 Sources

| # | 文献/资料 | 年份 | 主题 |
|---|---|---|---|

## 核心概念 Concepts

| 概念 | 说明 |
|---|---|

## 数据分析项目 Analyses

> 分析项目必须链接到 `wiki/analyses/<项目名>/README.md`。

| # | 项目 | 问题类型 | 方法 | 工具 | 日期 |
|---|---|---|---|---|---|

## 综合主题 Synthesis

| 主题 | 说明 |
|---|---|

## 维护信息

- 创建日期：{today}
- 新增、重命名或沉淀 wiki 页面时，请更新本索引和 `wiki/log.md`。
"""


def log_md() -> str:
    today = date.today().isoformat()
    return f"""
# 知识库日志

## {today}

- 初始化知识库结构。
- 尚未整理 raw 资料。
"""


def home_md(title: str) -> str:
    return f"""
---
title: 首页
description: {title} 入口
---

# {title}

这是一个 **人和 AI 共用** 的 Obsidian 知识库。

---

## 数据分析项目

整理后的分析项目放在：

```text
wiki/analyses/<项目名>/README.md
```

## 核心概念

核心概念放在：

```text
wiki/concepts/
```

## 文献与资料

文献或资料来源笔记放在：

```text
wiki/sources/
```

## 使用方式

- **记**：素材丢到 `raw/`，再让 AI 整理成 `wiki/` 标准格式。
- **问**：提问前让 AI 先读 `CLAUDE.md`、`AGENTS.md`、`wiki/index.md`。
- **查**：用 Obsidian 查看知识点和项目链接。
"""


def readme_for_raw() -> str:
    return """
# raw

这里保存原始资料，包括笔记、脚本、公开数据集、网页导出、论文笔记和项目文件夹。

`raw/` 不要求整洁，重点是保留来源和可追溯性。
"""


def readme_for_wiki_area(area: str) -> str:
    descriptions = {
        "analyses": "可复用的分析、代码、统计或工作流模板。",
        "concepts": "解释方法、术语和可复用想法的简短概念笔记。",
        "sources": "论文、书籍、网页、数据集和其他资料来源的结构化笔记。",
        "synthesis": "跨资料总结、主题地图和更高层次的结论。",
    }
    return f"""
# {area}

{descriptions[area]}
"""


def analysis_template() -> str:
    return """
---
title:
problem_type:
method:
tool:
tags:
  - analysis
---

# 分析项目标题

## 问题背景

## 适用场景

## 输入数据要求

## 环境和依赖

## 代码逻辑

## 输出解释

## 新数据适配指南

## AI 使用提示

## 关联链接
"""


def code_r_template() -> str:
    return """
# analysis-code.R
# 从项目目录运行，输入默认来自 data/，输出默认写入 output/。

dir.create("output", showWarnings = FALSE)

# TODO: 读取 data/ 中的数据
# TODO: 编写分析流程
# TODO: 保存图表或表格到 output/
"""


def code_py_template() -> str:
    return """
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUTPUT = ROOT / "output"
OUTPUT.mkdir(exist_ok=True)


def main() -> None:
    # TODO: 读取 DATA 中的数据
    # TODO: 编写分析流程
    # TODO: 保存图表或表格到 OUTPUT
    pass


if __name__ == "__main__":
    main()
"""


def concept_template() -> str:
    return """
---
title:
aliases: []
tags:
  - concept
---

# 概念名称

## 定义

## 使用场景

## 关键要点

## 关联
"""


def source_template() -> str:
    return """
---
title:
authors:
year:
journal:
doi:
tags:
  - source
---

# 资料标题

## 这份资料解决什么问题

## 方法或主要内容

## 关键结论

## 可复用知识

## 关联概念和分析项目
"""


def manifest_template() -> str:
    return """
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
"""


def create_vault(target: Path, title: str) -> list[Path]:
    created: list[Path] = []

    for folder in [
        "raw/analyses",
        "raw/papers",
        "raw/sources",
        "wiki/analyses",
        "wiki/concepts",
        "wiki/sources",
        "wiki/synthesis",
        "_templates",
    ]:
        mkdir(target / folder)

    files = {
        ".gitignore": ".obsidian/workspace.json\n.claudian/sessions/\n*.log\n.Rhistory\n.Rproj.user/\n",
        "CLAUDE.md": claude_rules(title),
        "AGENTS.md": claude_rules(title),
        "首页.md": home_md(title),
        "raw/README.md": readme_for_raw(),
        "raw/analyses/README.md": "# raw analyses\n\n这里放原始分析项目。\n",
        "raw/papers/README.md": "# raw papers\n\n这里放论文文件或论文笔记。\n",
        "raw/sources/README.md": "# raw sources\n\n这里放其他原始资料。\n",
        "wiki/index.md": index_md(title),
        "wiki/log.md": log_md(),
        "wiki/analyses/README.md": readme_for_wiki_area("analyses") + "\n\n分析项目必须使用 `wiki/analyses/<项目名>/README.md` 目录结构，不要创建扁平的 `wiki/analyses/<方法名>.md` 文件。\n",
        "wiki/concepts/README.md": readme_for_wiki_area("concepts"),
        "wiki/sources/README.md": readme_for_wiki_area("sources"),
        "wiki/synthesis/README.md": readme_for_wiki_area("synthesis"),
        "_templates/analysis-README.md": analysis_template(),
        "_templates/analysis-manifest.yaml": manifest_template(),
        "_templates/analysis-code.R": code_r_template(),
        "_templates/analysis-code.py": code_py_template(),
        "_templates/concept.md": concept_template(),
        "_templates/source.md": source_template(),
    }

    for relative, content in files.items():
        path = target / relative
        if write_if_missing(path, content):
            created.append(path)

    return created


def main() -> int:
    parser = argparse.ArgumentParser(description="初始化一个 Obsidian-first 的 AI 知识库。")
    parser.add_argument("target", help="目标知识库目录")
    parser.add_argument("--title", default="AI 知识库", help="知识库标题")
    args = parser.parse_args()

    target = Path(args.target).expanduser().resolve()
    created = create_vault(target, args.title)

    print(f"知识库已初始化：{target}")
    print(f"新建文件数：{len(created)}")
    if created:
        for path in created:
            print(f"- {path.relative_to(target)}")
    else:
        print("没有新建文件；已有文件均已保留。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
