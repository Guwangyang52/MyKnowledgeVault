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

### 分析项目内容深度标准

整理分析项目时，不允许只写概念性摘要。必须把它整理成 Codex / Claude Code 能直接复用的“方法模板”。

每个 `wiki/analyses/<项目名>/README.md` 至少要写清楚：

- **这个方法解决什么问题**：适合什么研究问题、数据类型、结局类型或任务类型。
- **什么时候适用/不适用**：列出适用场景、前提假设、常见误用和局限。
- **输入数据格式**：说明文件格式、必需列、可选列、变量含义、单位、编码方式；如果能从 raw 中提取示例，放到 `data/`。
- **依赖环境**：R/Python 版本、关键包、安装说明、外部软件依赖。
- **完整代码逻辑**：解释代码从读取数据、清洗、建模、诊断、绘图到导出结果的每一步。
- **可执行代码**：整理出 `code.R` 或 `code.py`，使用相对路径，默认读 `data/`、写 `output/`，不能写死本机绝对路径。
- **输出结果**：列出输出文件、图表、表格、模型对象；说明每个输出怎么看、如何解释、应注意什么。
- **新数据适配指南**：说明用户替换新数据时要改哪些列名、参数、模型公式、包和输出路径。
- **常见错误和排查**：列出依赖缺失、列名不匹配、模型不收敛、样本量不足、图表乱码等问题。
- **AI 调用提示**：写明 Codex/Claude Code 下次如何根据这个模板执行类似任务。

如果 raw 中有代码，必须尽量清理为可运行模板；如果暂时无法运行，必须在 README 中明确说明原因、缺失文件、需要用户补充什么，以及下一步修复建议。

### 代码整理标准

- 保留核心分析逻辑，不机械复制杂乱探索代码。
- 去掉本地绝对路径、个人目录、临时调试语句和无关输出。
- 使用清晰分段：读取数据、预处理、建模、诊断、输出。
- 关键参数必须注释其含义。
- 输出目录统一为 `output/`。
- 示例数据或字段说明放入 `data/`，不能公开的数据只写说明，不复制入可发布目录。

### 数据和输出整理标准

- `data/` 至少应包含一个可公开示例数据，或一个 `README.md` 说明字段结构。
- `output/` 至少应包含 `README.md`，说明运行后会产生哪些图表/表格/文件。
- 如果 raw 中已有可公开输出图表，可以整理进 `output/` 并解释含义。
- 对不可公开数据或输出，只保留结构说明和脱敏示例。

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

## 完成前自检

整理完成后，运行或人工执行以下检查：

```text
[ ] 分析项目没有写成 wiki/analyses/*.md 扁平文件
[ ] 每个分析项目都有 README.md、manifest.yaml、code.R/code.py、data/、output/
[ ] README.md 足够让另一个 AI 复用，而不是只有摘要
[ ] manifest.yaml 包含检索关键词、方法、语言、输入要求和输出
[ ] 代码使用相对路径，默认读 data/、写 output/
[ ] data/ 有示例数据或字段说明
[ ] output/ 有输出说明
[ ] wiki/index.md 已加入链接
[ ] wiki/log.md 已记录本次整理
[ ] 没有隐私数据、密钥、未授权文件或本地绝对路径
```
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
language:
source_raw:
status: draft
tags:
  - analysis
---

# 分析项目标题

## 问题背景

说明这个分析方法解决什么科研或工程问题，原始资料来自哪里，为什么值得沉淀为可复用模板。

## 适用场景

列出适合使用本模板的场景、数据类型、结局变量类型、研究设计或任务类型。

## 不适用或谨慎使用场景

列出前提假设、局限、常见误用和需要用户判断的风险。

## 输入数据要求

说明输入文件格式、必需列、可选列、变量含义、单位、编码方式、缺失值处理方式。

| 字段 | 必需 | 类型 | 含义 | 示例 |
|---|---|---|---|---|

## 环境和依赖

列出 R/Python 版本、关键包、安装命令、外部软件依赖。

## 代码逻辑

按执行顺序解释代码：读取数据、预处理、建模、诊断、绘图、导出结果。说明关键参数含义。

## 运行方式

```text
# 在本目录运行
python code.py
# 或
Rscript code.R
```

## 输出解释

列出 `output/` 中每个输出文件的含义、怎么看、如何解读、有哪些注意事项。

| 输出文件 | 类型 | 含义 | 解读要点 |
|---|---|---|---|

## 新数据适配指南

说明替换新数据时要检查哪些列、改哪些参数、如何确认模型和输出仍然有效。

## 常见错误和排查

列出依赖缺失、列名不匹配、模型不收敛、样本量不足、图表乱码等问题的排查方法。

## AI 使用提示

告诉 Codex / Claude Code 下次如何检索、读取和复用此模板，包括适合的用户请求表达。

## 关联链接

- 原始资料：
- 相关概念：
- 相关文献/资料：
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
  raw_path:
  license:
  sensitivity:
input_requirements:
  data_format: []
  required_columns: []
  optional_columns: []
  example_data:
outputs: []
ai_usage:
  retrieval_keywords: []
  adaptation_rules: []
  suitable_user_requests: []
  required_reading:
    - README.md
    - manifest.yaml
links:
  raw:
  concepts: []
  sources: []
tags: []
updated:
"""


def output_readme_template() -> str:
    return """
# output

这里说明运行 `code.R` 或 `code.py` 后应产生的输出。

| 输出文件 | 类型 | 产生步骤 | 含义 | 解读注意事项 |
|---|---|---|---|---|

不要把大体积、隐私或未授权输出放入可发布知识库。可以用脱敏示例或文字说明代替。
"""


def data_readme_template() -> str:
    return """
# data

这里说明模板所需的数据结构。若不能提供公开示例数据，至少写清楚字段表。

| 字段 | 必需 | 类型 | 含义 | 示例 | 备注 |
|---|---|---|---|---|---|
"""


def audit_script_template() -> str:
    return r'''
from __future__ import annotations

import argparse
import re
from pathlib import Path


REQUIRED_README_SECTIONS = [
    "问题背景",
    "适用场景",
    "输入数据要求",
    "环境和依赖",
    "代码逻辑",
    "输出解释",
    "新数据适配指南",
    "AI 使用提示",
]


def has_any(path: Path, names: list[str]) -> bool:
    return any((path / name).exists() for name in names)


def check_vault(root: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    for required in ["CLAUDE.md", "wiki/index.md", "wiki/log.md", "raw", "wiki/analyses"]:
        if not (root / required).exists():
            errors.append(f"缺少 {required}")

    analyses = root / "wiki" / "analyses"
    if analyses.exists():
        for item in analyses.iterdir():
            if item.name == "README.md":
                continue
            if item.is_file() and item.suffix.lower() == ".md":
                errors.append(f"分析项目不能是扁平文件：{item.relative_to(root)}")
            if not item.is_dir():
                continue

            rel = item.relative_to(root)
            readme = item / "README.md"
            manifest = item / "manifest.yaml"
            if not readme.exists():
                errors.append(f"{rel} 缺少 README.md")
                continue
            if not manifest.exists():
                errors.append(f"{rel} 缺少 manifest.yaml")
            if not has_any(item, ["code.R", "code.py"]):
                errors.append(f"{rel} 缺少 code.R 或 code.py")
            if not (item / "data").exists():
                errors.append(f"{rel} 缺少 data/")
            if not (item / "output").exists():
                errors.append(f"{rel} 缺少 output/")

            text = readme.read_text(encoding="utf-8", errors="ignore")
            for section in REQUIRED_README_SECTIONS:
                if re.search(rf"^##\s+{re.escape(section)}", text, re.M) is None:
                    errors.append(f"{rel}/README.md 缺少章节：{section}")
            if len(text) < 1200:
                warnings.append(f"{rel}/README.md 内容偏短，可能不足以支持 AI 复用")

            if manifest.exists():
                mtext = manifest.read_text(encoding="utf-8", errors="ignore")
                for key in ["retrieval_keywords", "required_columns", "outputs", "raw_path"]:
                    if key not in mtext:
                        warnings.append(f"{rel}/manifest.yaml 可能缺少 {key}")

            for code_name in ["code.R", "code.py"]:
                code = item / code_name
                if code.exists():
                    ctext = code.read_text(encoding="utf-8", errors="ignore")
                    if re.search(r"[A-Za-z]:\\|/Users/|/home/", ctext):
                        errors.append(f"{rel}/{code_name} 含疑似本地绝对路径")
                    if "output" not in ctext:
                        warnings.append(f"{rel}/{code_name} 未明显写入 output/")

            if (item / "data").exists() and not any((item / "data").iterdir()):
                warnings.append(f"{rel}/data 为空；至少应放字段说明 README.md")
            if (item / "output").exists() and not any((item / "output").iterdir()):
                warnings.append(f"{rel}/output 为空；至少应放输出说明 README.md")

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="检查 Obsidian AI 知识库是否符合参考库结构和复用标准。")
    parser.add_argument("vault", nargs="?", default=".", help="知识库根目录")
    args = parser.parse_args()

    root = Path(args.vault).resolve()
    errors, warnings = check_vault(root)

    print(f"检查目录：{root}")
    if errors:
        print("\n错误：")
        for item in errors:
            print(f"- {item}")
    if warnings:
        print("\n提醒：")
        for item in warnings:
            print(f"- {item}")
    if not errors and not warnings:
        print("通过：知识库结构和基础复用标准未发现问题。")
    elif not errors:
        print("\n基础结构通过，但建议处理提醒项。")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
'''.strip() + "\n"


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
        "tools",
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
        "_templates/data-README.md": data_readme_template(),
        "_templates/output-README.md": output_readme_template(),
        "_templates/concept.md": concept_template(),
        "_templates/source.md": source_template(),
        "tools/audit_knowledge_vault.py": audit_script_template(),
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
