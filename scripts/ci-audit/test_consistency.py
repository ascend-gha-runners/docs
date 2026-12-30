#!/usr/bin/env python3
"""跨文件一致性门禁：锁住「同一规则在多处出现」的副本，防止改一半漂移。

锁定的对象与唯一事实源：
- 缓存维度顺序：`repo_table.CACHE_DIMS`（权威）↔ `repos.txt` 表头与行字段数
  ↔ `check_cache_from_logs.sh` 输出表头 / 输出行 mark 变量 / `write_stat` 参数 /
  stat 读取变量 ↔ `repo_table.CACHE_HEADERS` ↔ `docs/cache-audit-strategy-zh.md`
  引用的 `WIRING_*_PATTERN` 常量与图例文案。
- badge 归属枚举：`export_tree_view.BADGE_TEXT`（权威）↔ `problem-report.js`
  的 `LEAF_BADGES`（key 与文案）。
- 决策树路径表：`case-induction/tree-view.md` 必须与 `export_tree_view.py` 的
  当前输出同步（忽略时间戳与「🆕 新增」基线标记）。
"""

import html
import os
import re
import shlex
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(os.path.dirname(HERE))

for _sub in ("scripts/ci-audit", "scripts/case-induction"):
    _p = os.path.join(REPO_ROOT, _sub)
    if _p not in sys.path:
        sys.path.insert(0, _p)

import repo_table  # noqa: E402
import export_tree_view  # noqa: E402

# 维度 key 到脚本内变量名 / 显示名的映射（维度集合本身以 CACHE_DIMS 为准）。
DIM_SH = {
    "ccache": {"mark": "ccache_mark", "stat": "s_ccache", "read": "sc"},
    "uv": {"mark": "uv_mark", "stat": "s_uv", "read": "su"},
    "buildkit": {"mark": "buildkit_mark", "stat": "s_buildkit", "read": "sbk"},
    "squid": {"mark": "squid_mark", "stat": "s_squid", "read": "ssq"},
    "gitcdn": {"mark": "gitcdn_mark", "stat": "s_gitcdn", "read": "sgc"},
    "runson": {"mark": "runson_mark", "stat": "s_runson", "read": "srs"},
}
STAT_TAIL_VARS = ("s_no_cache", "s_no_npu", "s_error")
READ_TAIL_VARS = ("sn", "snn", "se")
WIRING_CONSTANTS = (
    "WIRING_BUILDKIT_PATTERN",
    "WIRING_SQUID_PATTERN",
    "WIRING_GITCDN_PATTERN",
)


def _read(*parts):
    with open(os.path.join(REPO_ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def _norm(label):
    """表头 / 文案归一化：反转义 HTML 实体后只保留小写字母数字。"""
    return re.sub(r"[^a-z0-9]", "", html.unescape(label).lower())


def _dim_of_label(label):
    """把显示名映射回维度 key（"CCache"→ccache，"runs-on/cache"→runson）。"""
    n = _norm(label)
    for dim in repo_table.CACHE_DIMS:
        if n.startswith(dim):
            return dim
    return None


def test_dim_mapping_covers_cache_dims():
    """维度集合变化时，本测试里的脚本变量映射必须同步更新。"""
    assert set(repo_table.CACHE_DIMS) == set(DIM_SH)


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


def test_repo_table_headers_match_cache_dims():
    """repo_table.CACHE_HEADERS 的缓存列必须与 CACHE_DIMS 一一对应且同序。"""
    headers = repo_table.CACHE_HEADERS
    assert len(headers) == len(repo_table.CACHE_DIMS) + 1, (
        f"CACHE_HEADERS {headers} 应为首列 Repo + {len(repo_table.CACHE_DIMS)} 个缓存列")
    assert [_dim_of_label(h) for h in headers[1:]] == list(repo_table.CACHE_DIMS), (
        f"CACHE_HEADERS {headers[1:]} 与 CACHE_DIMS {repo_table.CACHE_DIMS} 顺序/名称不一致")


def test_audit_script_output_header_matches_cache_dims():
    sh = _read("scripts", "ci-audit", "check_cache_from_logs.sh")
    m = re.search(r'echo "\| 仓库 \(Repository\) \| Run \| Runner \|(.*?)\| 证据', sh)
    assert m, "未找到 check_cache_from_logs.sh 的输出表头行"
    cache_cols = [c.strip() for c in m.group(1).split("|")]
    assert [_dim_of_label(c) for c in cache_cols] == list(repo_table.CACHE_DIMS), (
        f"审计脚本输出表头缓存列 {cache_cols} 与 CACHE_DIMS {repo_table.CACHE_DIMS} 不一致")


def _format_row_calls(sh):
    """取出所有 format_row 调用（按 shlex 拆成参数列表）。"""
    calls = []
    for ln in sh.splitlines():
        if 'format_row "$REPO"' not in ln:
            continue
        frag = ln[ln.index("format_row"):].rstrip()
        if frag.endswith(")"):
            frag = frag[:-1].rstrip()
        if '> "$row_file"' in frag:
            frag = frag.split('> "$row_file"')[0].rstrip()
        calls.append(shlex.split(frag))
    return calls


def test_audit_script_rows_go_through_format_row_helper():
    sh = _read("scripts", "ci-audit", "check_cache_from_logs.sh")
    n = len(repo_table.CACHE_DIMS)
    assert re.search(r"^format_row\(\) \{", sh, re.M), "缺少 format_row 辅助函数"
    assert not re.search(r'row="\| \$REPO', sh), "存在绕过 format_row 的手写输出行"
    assert not re.search(r'echo "\| \$REPO', sh), "存在绕过 format_row 的 echo 输出行"

    block = re.search(r"format_row\(\) \{(.*?)\n\}", sh, re.DOTALL)
    assert block, "无法解析 format_row 函数体"
    assert block.group(1).count("%s") == n + 4, (
        f"format_row 的 printf 占格数 {block.group(1).count('%s')} != "
        f"3(repo/run/runner) + {n}(CACHE_DIMS) + 1(evidence)")

    calls = _format_row_calls(sh)
    assert len(calls) >= 6, f"format_row 调用少于预期：{len(calls)}"
    for tokens in calls:
        args = tokens[1:]
        assert len(args) == 3 + n + 1, (
            f"format_row 参数个数 {len(args)} != 3 + {n} + 1: {tokens}")


def test_audit_script_row_marks_follow_cache_dims_order():
    sh = _read("scripts", "ci-audit", "check_cache_from_logs.sh")
    n = len(repo_table.CACHE_DIMS)
    calls = _format_row_calls(sh)
    main_calls = [t for t in calls if len(t) > 3 and t[2] == "$repo_run"]
    assert len(main_calls) == 1, f"预期 1 个主输出行 format_row 调用，实际 {len(main_calls)}"
    marks = main_calls[0][4:4 + n]
    assert marks == ["$" + DIM_SH[d]["mark"] for d in repo_table.CACHE_DIMS], (
        f"审计输出行的标记列顺序 {marks} 与 CACHE_DIMS 不一致")


def test_readme_docs_links_are_in_mkdocs_nav():
    """root README 里链接的 docs/*.md 必须真实存在且登记在 mkdocs.yml 的 nav。"""
    readme = _read("README.md")
    mkdocs = _read("mkdocs.yml")
    nav_part = mkdocs.split("nav:", 1)[1]
    nav_pages = set(re.findall(r"([\w.-]+\.md)", nav_part))
    linked = set(re.findall(r"\(docs/([\w.-]+\.md)\)", readme))
    assert linked, "README 未找到 docs/*.md 链接"
    missing_files = sorted(p for p in linked
                           if not os.path.isfile(os.path.join(REPO_ROOT, "docs", p)))
    assert not missing_files, f"README 链接的页面不存在：{missing_files}"
    not_in_nav = sorted(linked - nav_pages)
    assert not not_in_nav, f"README 链接了未登记在 mkdocs.yml nav 的页面：{not_in_nav}"


def test_audit_script_stat_writes_use_single_helper_with_dim_order():
    sh = _read("scripts", "ci-audit", "check_cache_from_logs.sh")
    assert re.search(r"^write_stat\(\) \{", sh, re.M), "缺少 write_stat 辅助函数"
    assert not re.search(r">\s*\"?\$stat_file\"?", sh), (
        "存在绕过 write_stat 直接写 $stat_file 的行，请统一走 write_stat")

    calls = [ln.strip() for ln in sh.splitlines()
             if ln.strip().startswith("write_stat ")]
    assert len(calls) >= 4, f"write_stat 调用少于预期：{calls}"

    expected_vars = [DIM_SH[d]["stat"] for d in repo_table.CACHE_DIMS] + list(STAT_TAIL_VARS)
    for call in calls:
        args = shlex.split(call)[1:]
        assert args[0] == "$stat_file", f"write_stat 第一个参数应为 $stat_file：{call}"
        vals = args[1:]
        assert len(vals) == len(expected_vars), (
            f"write_stat 字段数 {len(vals)} != {len(expected_vars)}：{call}")
        if vals[0] == "0":  # 全字面量回退（9 个数字）
            assert vals == ["0"] * (len(expected_vars) - 1) + ["1"], call
        else:
            assert vals == ["$" + v for v in expected_vars], (
                f"write_stat 参数顺序 {vals} 与 CACHE_DIMS 顺序不一致：{call}")


def test_audit_script_stat_read_order_matches_cache_dims():
    sh = _read("scripts", "ci-audit", "check_cache_from_logs.sh")
    m = re.search(r"IFS='\|' read -r ([a-z ]+) < \"\$stat_file\"", sh)
    assert m, "未找到 check_cache_from_logs.sh 的 stat 读取行"
    names = m.group(1).split()
    expected = [DIM_SH[d]["read"] for d in repo_table.CACHE_DIMS] + list(READ_TAIL_VARS)
    assert names == expected, f"stat 读取字段 {names} 与预期 {expected} 不一致"


def test_audit_script_wiring_constants_match_strategy_doc():
    sh = _read("scripts", "ci-audit", "check_cache_from_logs.sh")
    doc = _read("docs", "cache-audit-strategy-zh.md")
    for name in WIRING_CONSTANTS:
        assert re.search(r"^" + name + r"='", sh, re.M), f"脚本缺少常量定义：{name}"
        assert re.search(r"\$\{?" + name + r"\}?", sh), f"脚本未使用常量：{name}"
        assert name in doc, f"策略文档未引用常量：{name}"


def test_strategy_doc_legend_matches_repo_table():
    doc = _read("docs", "cache-audit-strategy-zh.md")
    legend = repo_table.legend("")  # Markdown 表图例（= HTML 图例的公共前缀）
    assert legend in doc, "策略文档的标记图例与 repo_table.legend() 不一致"


def test_problem_report_js_badges_match_export_tree_view():
    js = _read("docs", "javascripts", "problem-report.js")
    m = re.search(r"var LEAF_BADGES = \{(.*?)\};", js, re.DOTALL)
    assert m, "未找到 problem-report.js 的 LEAF_BADGES"
    js_map = dict(re.findall(r"'([a-z-]+)':\s*\{\s*text:\s*'([^']*)'", m.group(1)))
    assert js_map == dict(export_tree_view.BADGE_TEXT), (
        f"problem-report.js 的 LEAF_BADGES {js_map} 与 "
        f"export_tree_view.BADGE_TEXT {dict(export_tree_view.BADGE_TEXT)} 不一致")


def _normalize_tree_view(text):
    """去掉与「相对 git HEAD 的新增」相关的不确定内容，只比对路径表主体。"""
    out = []
    for line in text.splitlines():
        if line.startswith("> 生成时间："):
            continue
        if line.startswith("## 新增路径复查清单"):
            break
        line = re.sub(r"其中新增 \d+ 条", "其中新增 <n> 条", line)
        out.append(line.replace("🆕", ""))
    return out


def test_root_maps_cover_top_level_entries():
    """README.md 与 AGENTS.md 的仓库地图必须覆盖仓库顶层所有目录 / 入口。"""
    if os.path.isdir(os.path.join(REPO_ROOT, ".git")):
        tracked = subprocess.run(
            ["git", "ls-files", "-z"], cwd=REPO_ROOT,
            capture_output=True, check=True).stdout.decode()
        entries = sorted({p.split("/", 1)[0] for p in tracked.split("\0") if p})
    else:
        entries = sorted(os.listdir(REPO_ROOT))
    entries = [e for e in entries if e not in (".gitignore", ".git", "site", ".pytest_cache")]
    readme = _read("README.md")
    agents = _read("AGENTS.md")
    missing_readme = [e for e in entries if e not in readme]
    missing_agents = [e for e in entries if e not in agents]
    assert not missing_readme, f"README.md 仓库地图缺少顶层条目：{missing_readme}"
    assert not missing_agents, f"AGENTS.md 仓库地图缺少顶层条目：{missing_agents}"
    if "scripts" in entries:
        assert "scripts/README.md" in readme, "README.md 未指向 scripts/README.md"
        assert "scripts/README.md" in agents, "AGENTS.md 未指向 scripts/README.md"


def _section_lines(text, heading):
    start = text.index(heading)
    rest = text[start + len(heading):]
    nxt = rest.find("\n## ")
    body = rest if nxt == -1 else rest[:nxt]
    return [ln for ln in body.splitlines() if ln.strip()]


def test_root_maps_stay_compact_and_grouped():
    """顶层地图保持精简：只给分组 + 指针，不把细节平铺进顶层地图。"""
    agents_map = _section_lines(_read("AGENTS.md"), "## 仓库地图")
    readme_map = _section_lines(_read("README.md"), "## Repository map")
    assert len(agents_map) <= 16, f"AGENTS.md 仓库地图过长（{len(agents_map)} 行），请下钻到 skill/索引"
    assert len(readme_map) <= 16, f"README.md Repository map 过长（{len(readme_map)} 行），请下钻到 scripts/README.md"


def test_scripts_index_covers_all_files():
    """scripts/README.md 必须登记 scripts/ 下每一个文件（除它自己）。"""
    index = _read("scripts", "README.md")
    scripts_root = os.path.join(REPO_ROOT, "scripts")
    missing = []
    for root, dirs, files in os.walk(scripts_root):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        for name in files:
            rel = os.path.relpath(os.path.join(root, name), scripts_root)
            if rel == "README.md":
                continue
            if rel not in index:
                missing.append(rel)
    assert not missing, f"scripts/README.md 未登记以下文件：{sorted(missing)}"


def test_tree_view_is_in_sync_with_problem_tree():
    with tempfile.TemporaryDirectory() as tmp:
        out_path = os.path.join(tmp, "tree-view.md")
        subprocess.run(
            [sys.executable,
             os.path.join(REPO_ROOT, "scripts", "case-induction", "export_tree_view.py"),
             "--out", out_path],
            cwd=REPO_ROOT, check=True, capture_output=True, text=True)
        generated = open(out_path, encoding="utf-8").read()
    committed = _read("case-induction", "tree-view.md")
    assert _normalize_tree_view(generated) == _normalize_tree_view(committed), (
        "case-induction/tree-view.md 与 problem-tree.json 不同步，"
        "请运行 python3 scripts/case-induction/export_tree_view.py 后一并提交")
