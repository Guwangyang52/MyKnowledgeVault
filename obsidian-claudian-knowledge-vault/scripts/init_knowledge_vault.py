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
# {title} AI 知识库规则

你正在一个本地 Obsidian 知识库中工作。

这个知识库分为两层：

```text
raw/   原始资料
wiki/  已整理、可复用的知识
```

## 核心原则

不要把这个知识库当成临时草稿目录。`raw/` 用来保存源资料，`wiki/` 用来保存人和 AI 都能复用的结构化知识。

## 查询流程

1. 先读取 `wiki/index.md`。
2. 检索相关的 `wiki/**/manifest.yaml` 和链接的 Markdown 页面。
3. 优先复用或改写已有知识，不要每次从零开始。
4. 临时输出、日志和实验结果不要写入 `wiki/`。
5. 只有任务成功且用户确认可复用后，才建议更新正式 wiki。

## 导入流程

1. 把原始论文、数据、脚本、截图和笔记放入 `raw/`。
2. 保留原始资料，并保持来源可追溯。
3. 将可复用知识整理到 `wiki/analyses/`、`wiki/sources/`、`wiki/concepts/` 或 `wiki/synthesis/`。
4. 更新 `wiki/index.md` 和 `wiki/log.md`。

## 不要做

- 不要覆盖用户原始资料。
- 不要发布隐私、敏感、密钥或未授权文件。
- 不要在可复用模板中写死本地绝对路径。
- 不要把失败或未经验证的结果沉淀为长期知识。
"""


def index_md(title: str) -> str:
    today = date.today().isoformat()
    return f"""
# {title}

这是人和 AI 代理共同使用的知识库入口。

## 主要区域

- [[analyses/README|分析模板]]
- [[sources/README|资料来源]]
- [[concepts/README|概念]]
- [[synthesis/README|主题综述]]

## 当前可复用知识

将 raw 资料整理成正式 wiki 后，在这里补充链接。

## 维护信息

- 创建日期：{today}
- 新增、重命名或沉淀 wiki 页面时，请更新本索引。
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
# {title}

从这里开始：

- 把原始资料放入 `raw/`。
- 把长期可复用知识整理到 `wiki/`。
- 让 AI 代理在工作前先读取 `CLAUDE.md`、`AGENTS.md` 和 `wiki/index.md`。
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
# 分析模板 README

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
        "templates/analysis-template/data",
        "templates/analysis-template/output",
    ]:
        mkdir(target / folder)

    files = {
        "CLAUDE.md": claude_rules(title),
        "AGENTS.md": claude_rules(title),
        "首页.md": home_md(title),
        "raw/README.md": readme_for_raw(),
        "raw/analyses/README.md": "# raw analyses\n\n这里放原始分析项目。\n",
        "raw/papers/README.md": "# raw papers\n\n这里放论文文件或论文笔记。\n",
        "raw/sources/README.md": "# raw sources\n\n这里放其他原始资料。\n",
        "wiki/index.md": index_md(title),
        "wiki/log.md": log_md(),
        "wiki/analyses/README.md": readme_for_wiki_area("analyses"),
        "wiki/concepts/README.md": readme_for_wiki_area("concepts"),
        "wiki/sources/README.md": readme_for_wiki_area("sources"),
        "wiki/synthesis/README.md": readme_for_wiki_area("synthesis"),
        "templates/analysis-template/README.md": analysis_template(),
        "templates/analysis-template/manifest.yaml": manifest_template(),
        "templates/analysis-template/output/README.md": "# 预期输出\n\n在这里说明预期输出文件和解释方式。\n",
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
