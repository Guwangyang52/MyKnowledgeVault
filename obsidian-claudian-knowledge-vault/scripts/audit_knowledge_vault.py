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
