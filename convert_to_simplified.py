#!/usr/bin/env python3
"""
将资料夹下的所有 .txt 文件由繁体中文转换成简体中文。
"""

import argparse
from pathlib import Path

try:
    from opencc import OpenCC
except ImportError as exc:
    raise SystemExit(
        "缺少 opencc 套件，请先安装：pip install opencc"
    ) from exc


def parse_args() -> argparse.Namespace:
    """解析命令行参数。"""
    parser = argparse.ArgumentParser(
        description="批量将资料夹中的 .txt 由繁体转简体，保留原有子目录结构。"
    )
    parser.add_argument(
        "-i",
        "--input-dir",
        required=True,
        type=Path,
        help="来源资料夹（递归寻找其中的 .txt 文件）",
    )
    parser.add_argument(
        "-o",
        "--output-dir",
        type=Path,
        default=None,
        help="输出资料夹（默认与来源同层的 <来源名>_simplified）",
    )
    parser.add_argument(
        "--in-place",
        action="store_true",
        help="直接覆盖原文件（谨慎使用）。指定此选项时会忽略 --output-dir。",
    )
    parser.add_argument(
        "--encoding",
        default="utf-8",
        help="文件编码（默认 utf-8）。若遇到编码错误可改为 big5、gbk 等。",
    )
    return parser.parse_args()


def build_converter() -> OpenCC:
    """建立繁转简转换器。"""
    return OpenCC("t2s")


def convert_file(
    path: Path, source_root: Path, target_root: Path, converter: OpenCC, encoding: str
) -> None:
    """将单一文件转换并写入目标路径。"""
    relative_path = path.relative_to(source_root)
    target_path = target_root / relative_path
    target_path.parent.mkdir(parents=True, exist_ok=True)

    text = path.read_text(encoding=encoding)
    simplified = converter.convert(text)
    target_path.write_text(simplified, encoding=encoding)


def main() -> None:
    args = parse_args()
    source_root = args.input_dir.expanduser().resolve()

    if not source_root.exists() or not source_root.is_dir():
        raise SystemExit(f"来源资料夹不存在或不是资料夹：{source_root}")

    if args.in_place:
        target_root = source_root
    else:
        if args.output_dir is not None:
            target_root = args.output_dir.expanduser().resolve()
        else:
            target_root = source_root.with_name(f"{source_root.name}_simplified")
        target_root.mkdir(parents=True, exist_ok=True)

    converter = build_converter()

    txt_files = sorted(source_root.rglob("*.txt"))
    if not txt_files:
        print(f"未在 {source_root} 找到任何 .txt 文件。")
        return

    for file_path in txt_files:
        convert_file(file_path, source_root, target_root, converter, args.encoding)
        print(f"已处理：{file_path} -> {(target_root / file_path.relative_to(source_root))}")

    print("轉換完成！")


if __name__ == "__main__":
    main()
