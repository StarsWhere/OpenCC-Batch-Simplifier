# 繁体转简体批量工具

<!-- starswhere-docs-overview -->

## 项目概览

**定位**：一个 Python 批量文本转换工具，使用 OpenCC 将繁体内容转换为简体。

**核心功能**：
- 批量处理文本文件
- 调用 OpenCC 完成繁简转换
- 单脚本入口便于直接使用
- 适合文档清洗和文本预处理

**技术栈**：Python、OpenCC；Python 环境建议使用 uv。

**目录与模块**：`convert_to_simplified.py` 是主脚本；`requirements.txt` 列出依赖。

**使用方式**：使用 `uv venv` 和 `uv pip install -r requirements.txt` 准备环境，然后运行 `uv run convert_to_simplified.py`。

**配置说明**：输入输出路径和转换规则由脚本参数或脚本内配置决定。

**适用场景**：适合 Markdown、字幕、小说、资料库等文本批量简体化。

**注意事项**：批量覆盖前建议备份原文件，避免不可逆替换。

<!-- /starswhere-docs-overview -->

使用 `opencc` 将资料夹中的所有 `.txt` 文件由繁体中文转换为简体中文，可选择输出到新目录或直接覆盖原文件。

## 环境需求
- Python 3.8+
- 依赖：`opencc`

安装依赖：
```bash
pip install -r requirements.txt
```

## 用法
```bash
python convert_to_simplified.py -i <输入目录> [-o <输出目录>] [--in-place] [--encoding 编码]
```

参数说明：
- `-i/--input-dir`：必填，来源资料夹路径，将递归处理其中所有 `.txt`。
- `-o/--output-dir`：选填，输出资料夹路径，默认在同层生成 `<来源名>_simplified`。
- `--in-place`：选填，直接覆盖原文件，使用时会忽略 `--output-dir`。
- `--encoding`：选填，文件编码（默认 `utf-8`），若遇到编码错误可改为 `big5`、`gbk` 等。

## 示例
- 将 `chapters` 目录批量转换到新目录 `chapters_simplified`（本仓库已执行，输出位于 `chapters_simplified/`）：
  ```bash
  python convert_to_simplified.py -i chapters -o chapters_simplified
  ```
- 覆盖原文件（谨慎）：
  ```bash
  python convert_to_simplified.py -i chapters --in-place
  ```
- 指定编码：
  ```bash
  python convert_to_simplified.py -i chapters -o chapters_simplified --encoding big5
  ```

## 注意
- 覆盖原文件前请务必自行备份。
- 若未安装 `opencc`，程序会提示安装命令。
