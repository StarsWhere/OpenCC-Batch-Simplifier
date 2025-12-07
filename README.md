# 繁体转简体批量工具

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
