#!/usr/bin/env python3
"""
打印 docs/Repo.md 中登记仓库的列表（每行一个，保持文档顺序）。

用于 check-cache-audit workflow 生成审计输入；兼容 Markdown 表与
带 Karmada Integration 分组表头的 HTML 表，避免用 grep 匹配单一格式。

用法：
  python3 list_repos.py [docs/Repo.md]
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import repo_table  # noqa: E402

path = sys.argv[1] if len(sys.argv) > 1 else "docs/Repo.md"
with open(path, encoding="utf-8") as f:
    for repo in repo_table.repos_in_order(f.read()):
        print(repo)
