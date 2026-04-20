#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pathlib import Path


# ===== 在这里直接修改配置 =====

# 忽略指定名字的文件/文件夹
IGNORE_NAMES = {
    ".git",
    ".idea",
    ".vscode",
    "__pycache__",
    "node_modules",
    ".DS_Store",
    "build",     # 示例：忽略 build 文件夹
    "dist",      # 示例：忽略 dist 文件夹
}

# 忽略指定扩展名的文件
IGNORE_EXTS = {
    ".txt",
    ".jpg",
    ".tmp",
    ".bak",
}

# 最大显示深度，None 表示不限制
MAX_DEPTH = None

# 要扫描的目录，"." 表示当前目录
ROOT_DIR = "."

# 是否保存到文件
OUTPUT_FILE = None   # 例如改成 "tree.txt"


def should_ignore(path: Path) -> bool:
    # 按名字忽略（文件和文件夹都生效）
    if path.name in IGNORE_NAMES:
        return True

    # 按扩展名忽略（只对文件生效）
    if path.is_file() and path.suffix.lower() in IGNORE_EXTS:
        return True

    return False


def build_tree(
    root: Path,
    prefix: str = "",
    depth: int = 0,
    lines: list[str] | None = None,
) -> list[str]:
    if lines is None:
        lines = []

    if MAX_DEPTH is not None and depth > MAX_DEPTH:
        return lines

    try:
        entries = [
            p for p in root.iterdir()
            if not should_ignore(p)
        ]
        entries = sorted(entries, key=lambda p: (p.is_file(), p.name.lower()))
    except PermissionError:
        lines.append(prefix + "[权限不足]")
        return lines

    total = len(entries)
    for i, entry in enumerate(entries):
        is_last = i == total - 1
        branch = "└── " if is_last else "├── "
        lines.append(prefix + branch + entry.name)

        if entry.is_dir():
            extension = "    " if is_last else "│   "
            build_tree(
                entry,
                prefix=prefix + extension,
                depth=depth + 1,
                lines=lines,
            )

    return lines


def main():
    root = Path(ROOT_DIR).resolve()

    lines = [root.name]
    build_tree(root, lines=lines)

    result = "\n".join(lines)
    print(result)

    if OUTPUT_FILE:
        Path(OUTPUT_FILE).write_text(result, encoding="utf-8")


if __name__ == "__main__":
    main()