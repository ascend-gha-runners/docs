#!/usr/bin/env python3
"""跨文件一致性门禁：锁住「同一规则在多处出现」的副本，防止改一半漂移。

- `repos.txt` 表头与每行字段数 ↔ `repo_table.CACHE_DIMS`（维度顺序唯一权威）
- `check_cache_from_logs.sh` 输出表头/统计字段数 ↔ `repo_table.CACHE_DIMS`
- `problem-report.js` 的 `LEAF_BADGES` ↔ `export_tree_view.BADGE_TEXT`（badge 枚举）
"""

import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(os.path.dirname(HERE))

import sys  # noqa: E402

for _sub in ("scripts/ci-audit", "scripts/case-induction"):
    _p = os.path.join(REPO_ROOT, _sub)
    if _p not in sys.path:
        sys.path.insert(0, _p)

import repo_table  # noqa: E402
import export_tree_view  # noqa: E402


def _read(*parts):
    with open(os.path.join(REPO_ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def test_repos_txt_header_matches_cache_dims():
    lines = _read("scripts", "ci-audit", "repos.txt").splitlines()
    expected = "# org/repo|workflow-file.yml|" + "|".join(
        d + "_default" for d in repo_table.CACHE_DIMS)
    assert lines[0] == expected


def test_repos_txt_entry_field_count():
    for line in _read("scripts", "ci-audit", "repos.txt").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        fields = line.split("|")
        assert len(fields) == 2 + len(repo_table.CACHE_DIMS), (
            f"repos.txt 行字段数不符：{line!r} 有 {len(fields)} 列，"
            f"应为 {2 + len(repo_table.CACHE_DIMS)}（2 + CACHE_DIMS）")


def test_audit_script_output_columns_match_cache_dims():
    sh = _read("scripts", "ci-audit", "check_cache_from_logs.sh")
    n = len(repo_table.CACHE_DIMS)

    m = re.search(r'echo "\| 仓库 \(Repository\) \| Run \| Runner \|(.*?)\| 证据', sh)
    assert m, "未找到 check_cache_from_logs.sh 的输出表头行"
    cache_cols = [c.strip() for c in m.group(1).split("|")]
    assert len(cache_cols) == n, (
        f"审计脚本输出表头缓存列数 {len(cache_cols)} != CACHE_DIMS {n}: {cache_cols}")

    m = re.search(r"IFS='\|' read -r ((?:s[a-z]+ )+s[a-z]+) ", sh)
    assert m, "未找到 check_cache_from_logs.sh 的 stat 字段解析行"
    # 统计字段：6 个缓存维度 + no_cache / no_npu / error 三个汇总
    names = m.group(1).split()
    assert len(names) == n + 3, (
        f"审计脚本 stat 字段数 {len(names)} != CACHE_DIMS {n} + 3: {names}")


def test_problem_report_js_badges_match_export_tree_view():
    js = _read("docs", "javascripts", "problem-report.js")
    m = re.search(r"var LEAF_BADGES = \{(.*?)\};", js, re.DOTALL)
    assert m, "未找到 problem-report.js 的 LEAF_BADGES"
    keys = set(re.findall(r"'([a-z-]+)':", m.group(1)))
    assert keys == set(export_tree_view.BADGE_TEXT), (
        f"problem-report.js 的 LEAF_BADGES {sorted(keys)} 与 "
        f"export_tree_view.BADGE_TEXT {sorted(export_tree_view.BADGE_TEXT)} 不一致")
