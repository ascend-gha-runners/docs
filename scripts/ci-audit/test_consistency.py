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
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(os.path.dirname(HERE))

for _sub in ("scripts/ci-audit", "scripts/case-induction"):
    _p = os.path.join(REPO_ROOT, _sub)
    if _p not in sys.path:
        sys.path.insert(0, _p)

import pytest  # noqa: E402
import yaml  # noqa: E402

import repo_table  # noqa: E402
import export_tree_view  # noqa: E402

# 维度 key 到脚本内 stat 读取缩写变量的映射；mark/stat 变量名按维度名推导，
# 维度集合本身以 CACHE_DIMS 为准。
READ_VARS = {
    "ccache": "sc",
    "uv": "su",
    "buildkit": "sbk",
    "squid": "ssq",
    "gitcdn": "sgc",
    "runson": "srs",
}
STAT_TAIL_VARS = ("s_no_cache", "s_no_npu", "s_error")
READ_TAIL_VARS = ("sn", "snn", "se")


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


def _mark_var(dim):
    return dim + "_mark"


def _stat_var(dim):
    return "s_" + dim


def test_dim_mapping_covers_cache_dims():
    """维度集合变化时，本测试里的 stat 读取变量映射必须同步更新。"""
    assert set(repo_table.CACHE_DIMS) == set(READ_VARS)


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


def test_audit_script_output_separator_matches_header_columns():
    sh = _read("scripts", "ci-audit", "check_cache_from_logs.sh")
    hdr_m = re.search(r'echo "(\| 仓库 \(Repository\)[^"]*)"', sh)
    sep_m = re.search(r'echo "(\| :---[^"]*)"', sh)
    assert hdr_m and sep_m, "未找到审计输出的表头或分隔行"
    hdr_cells = [c.strip() for c in hdr_m.group(1).split("|")[1:-1]]
    sep_cells = [c.strip() for c in sep_m.group(1).split("|")[1:-1]]
    assert len(sep_cells) == len(hdr_cells), (
        f"分隔行列数 {len(sep_cells)} != 表头列数 {len(hdr_cells)}")


def _format_row_calls(sh):
    """取出所有 format_row 调用（按 shlex 拆成参数列表，忽略尾部的管道/重定向）。"""
    calls = []
    for ln in sh.splitlines():
        if 'format_row "$REPO"' not in ln or ln.lstrip().startswith('#'):
            continue
        frag = ln[ln.index("format_row"):].rstrip()
        for sep in (" | ", " > ", " && "):
            if sep in frag:
                frag = frag.split(sep, 1)[0].rstrip()
        if frag.endswith(")"):
            frag = frag[:-1].rstrip()
        calls.append(shlex.split(frag))
    return calls


def test_audit_script_rows_go_through_format_row_helper():
    sh = _read("scripts", "ci-audit", "check_cache_from_logs.sh")
    n = len(repo_table.CACHE_DIMS)
    assert re.search(r"^format_row\(\) \{", sh, re.M), "缺少 format_row 辅助函数"
    assert not re.search(r"\|\s*\$(\{)?REPO", sh), "存在绕过 format_row 的输出行"

    calls = _format_row_calls(sh)
    assert calls, "未找到任何 format_row 调用"
    for tokens in calls:
        args = tokens[1:]
        assert len(args) == 3 + n + 1, (
            f"format_row 参数个数 {len(args)} != 3 + {n} + 1: {tokens}")


def test_audit_script_format_row_emits_one_cell_per_argument():
    """format_row 不写死列数：传入 3 个元信息 + n 个标记 + evidence 时产出 n+4 格。"""
    sh = _read("scripts", "ci-audit", "check_cache_from_logs.sh")
    block = re.search(r"^format_row\(\) \{.*?\n\}", sh, re.M | re.DOTALL)
    assert block, "无法解析 format_row 函数体"
    positional = [int(x) for x in re.findall(r"\$(\d+)", block.group(0))]
    assert all(x <= 3 for x in positional), (
        f"format_row 不应写死维度列位置（发现 {positional}）")
    n = len(repo_table.CACHE_DIMS)
    mark_args = " ".join(f'"m{i}"' for i in range(n))
    cmd = f'{block.group(0)}\nformat_row "repo" "run" "runner" {mark_args} "evidence"\n'
    proc = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr
    cells = [c.strip() for c in proc.stdout.strip().strip("|").split("|")]
    assert cells == ["repo", "run", "runner", *[f"m{i}" for i in range(n)], "evidence"]


def test_audit_script_per_dimension_vars_are_initialised_and_summarised():
    sh = _read("scripts", "ci-audit", "check_cache_from_logs.sh")
    summary = sh.split("# ---------- Summary ----------", 1)[1]
    for dim in repo_table.CACHE_DIMS:
        assert f"s_{dim}=0" in sh, f"缺少统计变量初始化：s_{dim}=0"
        assert f"STAT_{dim.upper()}=0" in sh, f"缺少全局汇总变量初始化：STAT_{dim.upper()}=0"
        assert f"$STAT_{dim.upper()}" in summary, f"Summary 缺少维度 {dim} 的汇总行"
    confirmed_lines = [ln for ln in summary.splitlines() if "confirmed (✅)" in ln]
    assert len(confirmed_lines) == len(repo_table.CACHE_DIMS), (
        f"Summary 的 confirmed 行数 {len(confirmed_lines)} != {len(repo_table.CACHE_DIMS)}")


def _workflow_run_steps(name):
    data = yaml.safe_load(_read(".github", "workflows", name))
    runs = []
    for job in (data.get("jobs") or {}).values():
        for step in job.get("steps") or []:
            if isinstance(step, dict) and isinstance(step.get("run"), str):
                runs.append(step["run"])
    return runs


def test_sensitive_check_has_single_implementation():
    """所有 workflow 的 run 步骤里都不出现手抄敏感正则；3 个 workflow 在真实 run 行里调用脚本。

    用 YAML 解析后的 `run` 字段做断言，写进 `# 注释` 里的同名文本不算。
    """
    wf_dir = os.path.join(REPO_ROOT, ".github", "workflows")
    forbidden = (
        "10\\.[0-9]{1,3}", "172\\.(1[6-9]", "192\\.168",
        "\\.internal", "base_image/ascend-ci",
        "liqo\\.io/managed-by-namespace-map",
        "ascend-ci-deployment/(pull|issues)",
        "ghp_[A-Za-z0-9]{20,}", "github_pat_[A-Za-z0-9_]{20,}",
        "BEGIN [A-Z ]*PRIVATE KEY",
    )
    workflows = sorted(n for n in os.listdir(wf_dir) if n.endswith((".yml", ".yaml")))
    assert workflows, "未找到 workflow 文件"
    for name in workflows:
        runs = _workflow_run_steps(name)
        assert runs, f"{name} 没有任何 run 步骤"
        for run in runs:
            for frag in forbidden:
                assert frag not in run, f"{name} 的 run 步骤复制了敏感正则片段 {frag!r}"

    def calls(wf, pattern):
        return any(re.search(pattern, r) for r in _workflow_run_steps(wf))

    assert calls("ci.yml", r"(^|\s)bash scripts/case-induction/sensitive_check\.sh\s*$"), (
        "ci.yml 未在 run 步骤里调用 sensitive_check.sh")
    assert calls("update-cluster-resources.yml",
                 r"sensitive_check\.sh\s+docs/cluster-resources\.md\s+docs/assets/cluster-resources\.json"), (
        "update-cluster-resources.yml 未调用 sensitive_check.sh 扫生成物")
    assert calls("update-model-library.yml",
                 r"sensitive_check\.sh\s+docs/Model-Library\.md"), (
        "update-model-library.yml 未调用 sensitive_check.sh 扫生成物")


SENSITIVE_SCRIPT = os.path.join(REPO_ROOT, "scripts", "case-induction", "sensitive_check.sh")


@pytest.mark.parametrize("content", [
    "clean text\n",
])
def test_sensitive_check_clean_file_passes_behaviour(tmp_path, content):
    f = tmp_path / "clean.txt"
    f.write_text(content, encoding="utf-8")
    p = subprocess.run(["bash", SENSITIVE_SCRIPT, str(f)], capture_output=True, text=True)
    assert p.returncode == 0, p.stdout + p.stderr
    assert "sensitive-check: OK" in p.stdout


@pytest.mark.parametrize("bad", [
    "10.12.34.56",
    "172.20.1.5",
    "192.168.1.10",
    "api-cluster-01.internal",
    "base_image/ascend-ci:latest",
    "liqo.io/managed-by-namespace-map: tenant-x/gy-001",
    "https://github.com/opensourceways/ascend-ci-deployment/pull/1234",
    "token = ghp_" + "a1" * 12,
    "token = github_pat_" + "A_1" * 8,
    "-----BEGIN OPENSSH PRIVATE KEY-----",
])
def test_sensitive_check_catches_each_sensitive_category_behaviour(tmp_path, bad):
    f = tmp_path / "bad.txt"
    f.write_text(f"prefix {bad} suffix\n", encoding="utf-8")
    p = subprocess.run(["bash", SENSITIVE_SCRIPT, str(f)], capture_output=True, text=True)
    assert p.returncode != 0, f"漏检：{bad}\n{p.stdout}"
    assert "sensitive-check: OK" not in p.stdout, f"拦截时不得打印 OK：{bad}"


def test_sensitive_check_missing_path_fails_closed_behaviour(tmp_path):
    missing = str(tmp_path / "does-not-exist.md")
    p = subprocess.run(["bash", SENSITIVE_SCRIPT, missing], capture_output=True, text=True)
    assert p.returncode != 0 and "sensitive-check: OK" not in p.stdout


@pytest.mark.parametrize("grep_exit", [3, 127])
def test_sensitive_check_grep_error_or_missing_fails_closed_behaviour(tmp_path, grep_exit):
    """grep 不存在（127）或异常退出（3）时，必须非零退出且绝不打印 OK。"""
    clean = tmp_path / "clean.txt"
    clean.write_text("nothing sensitive\n", encoding="utf-8")
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    if grep_exit == 127:
        # PATH 只给 git 与 dirname，不放 grep → 真实触发 command not found (127)
        for tool in ("git", "dirname"):
            src = shutil.which(tool)
            assert src, f"找不到 {tool}"
            os.symlink(src, bin_dir / tool)
        env = {"PATH": str(bin_dir)}
    else:
        stub = bin_dir / "grep"
        stub.write_text(f"#!/bin/sh\nexit {grep_exit}\n", encoding="utf-8")
        stub.chmod(0o755)
        env = dict(os.environ, PATH=str(bin_dir) + ":" + os.environ["PATH"])
    bash_bin = shutil.which("bash")
    p = subprocess.run([bash_bin, SENSITIVE_SCRIPT, str(clean)], capture_output=True, text=True, env=env)
    assert p.returncode != 0, f"grep 异常（{grep_exit}）仍放行：{p.stdout}"
    assert "sensitive-check: OK" not in p.stdout


def test_sensitive_check_git_ls_files_failure_fails_closed_behaviour(tmp_path):
    """默认模式（仓库门禁）下 git ls-files 失败时，不得吞错继续报 OK。"""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    git_real = shutil.which("git")
    stub = bin_dir / "git"
    stub.write_text(f'#!/usr/bin/env bash\nif [ "$1" = "ls-files" ]; then exit 2; fi\nexec "{git_real}" "$@"\n',
                    encoding="utf-8")
    stub.chmod(0o755)
    env = dict(os.environ, PATH=str(bin_dir) + ":" + os.environ["PATH"])
    p = subprocess.run(["bash", SENSITIVE_SCRIPT], cwd=REPO_ROOT,
                       capture_output=True, text=True, env=env)
    assert p.returncode != 0, p.stdout + p.stderr
    assert "sensitive-check: OK" not in p.stdout
    assert "git ls-files 执行失败" in p.stdout


def test_sensitive_check_rejects_tracked_dump_behaviour(tmp_path):
    """模拟 git ls-files 返回被跟踪的 case-induction/dump-*.md → 默认模式必须拦截。"""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    git_real = shutil.which("git")
    stub = bin_dir / "git"
    stub.write_text(
        f'#!/usr/bin/env bash\n'
        f'if [ "$1" = "ls-files" ]; then printf "case-induction/dump-2026-01-01.md\\n"; exit 0; fi\n'
        f'exec "{git_real}" "$@"\n', encoding="utf-8")
    stub.chmod(0o755)
    env = dict(os.environ, PATH=str(bin_dir) + ":" + os.environ["PATH"])
    p = subprocess.run(["bash", SENSITIVE_SCRIPT], cwd=REPO_ROOT,
                       capture_output=True, text=True, env=env)
    assert p.returncode != 0 and "sensitive-check: OK" not in p.stdout
    assert "禁止入库" in p.stdout


TREE_SCRIPT = os.path.join(REPO_ROOT, "scripts", "case-induction", "check_problem_tree.py")


def _run_tree_check(tmp_path, mutate):
    tree = json.loads(_read("docs", "assets", "problem-tree.json"))
    mutate(tree)
    tp = tmp_path / "problem-tree.json"
    tp.write_text(json.dumps(tree, ensure_ascii=False), encoding="utf-8")
    return subprocess.run(
        [sys.executable, TREE_SCRIPT, "--tree", str(tp),
         "--docs-dir", os.path.join(REPO_ROOT, "docs")],
        cwd=REPO_ROOT, capture_output=True, text=True)


def test_check_problem_tree_clean_passes_behaviour(tmp_path):
    p = _run_tree_check(tmp_path, lambda t: None)
    assert p.returncode == 0, p.stdout + p.stderr


@pytest.mark.parametrize("bad_badge", [None, {"x": 1}, ["check-workflow"], "", "not-a-real-badge"])
def test_check_problem_tree_rejects_bad_badge_behaviour(tmp_path, bad_badge):
    """负向行为测试：删掉 check_badges 调用或 TypeError 崩溃都会失败。"""
    def mut(t):
        target = bad_badge
        node = t["nodes"]["leaf_other"]
        if target is None:
            node.pop("badge", None)
        else:
            node["badge"] = target
    p = _run_tree_check(tmp_path, mut)
    assert p.returncode == 1, f"坏 badge {bad_badge!r} 未被拦截：{p.stdout}\n{p.stderr}"
    assert "Traceback" not in p.stderr, p.stderr
    assert "leaf_other" in p.stdout and "[归属]" in p.stdout

def test_audit_script_row_marks_follow_cache_dims_order():
    sh = _read("scripts", "ci-audit", "check_cache_from_logs.sh")
    n = len(repo_table.CACHE_DIMS)
    calls = _format_row_calls(sh)
    expected_marks = ["$" + _mark_var(d) for d in repo_table.CACHE_DIMS]
    for tokens in calls:
        marks = tokens[4:4 + n]
        assert marks == expected_marks or marks == ["-"] * n, (
            f"format_row 调用维度槽位顺序与 CACHE_DIMS 不一致：{tokens}")


def _walk_strings(node):
    if isinstance(node, str):
        yield node
    elif isinstance(node, list):
        for item in node:
            yield from _walk_strings(item)
    elif isinstance(node, dict):
        for v in node.values():
            yield from _walk_strings(v)


def test_readme_docs_links_are_in_mkdocs_nav():
    """root README 里链接的 docs/*.md 必须真实存在且出现在 mkdocs.yml 解析后的 nav 中（注释不算）。"""
    readme = _read("README.md")
    cfg = yaml.safe_load(_read("mkdocs.yml"))
    nav_pages = {s for s in _walk_strings(cfg.get("nav", [])) if s.endswith(".md")}
    linked = set(re.findall(r"\(docs/([\w.-]+\.md)\)", readme))
    assert linked, "README 未找到 docs/*.md 链接"
    missing_files = sorted(p for p in linked
                           if not os.path.isfile(os.path.join(REPO_ROOT, "docs", p)))
    assert not missing_files, f"README 链接的页面不存在：{missing_files}"
    not_in_nav = sorted(linked - nav_pages)
    assert not not_in_nav, f"README 链接了未登记在 mkdocs.yml nav 的页面（被注释或未写）：{not_in_nav}"


def test_audit_script_stat_writes_use_single_helper_with_dim_order():
    sh = _read("scripts", "ci-audit", "check_cache_from_logs.sh")
    assert re.search(r"^write_stat\(\) \{", sh, re.M), "缺少 write_stat 辅助函数"
    assert not re.search(r">\s*\"?\$stat_file\"?", sh), (
        "存在绕过 write_stat 直接写 $stat_file 的行，请统一走 write_stat")

    calls = [ln.strip() for ln in sh.splitlines()
             if ln.strip().startswith("write_stat ")]
    assert len(calls) >= 4, f"write_stat 调用少于预期：{calls}"

    expected_vars = [_stat_var(d) for d in repo_table.CACHE_DIMS] + list(STAT_TAIL_VARS)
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



def test_write_stat_helper_writes_all_arguments_behaviour(tmp_path):
    """真正执行 write_stat：把函数体改成 echo "$1" 之类会直接失败。"""
    sh = _read("scripts", "ci-audit", "check_cache_from_logs.sh")
    m = re.search(r"^write_stat\(\) \{.*?\n\}", sh, re.M | re.DOTALL)
    assert m, "无法解析 write_stat 函数体"
    out_file = tmp_path / "s.stat"
    vals = [str(i) for i in range(1, len(repo_table.CACHE_DIMS) + 4)]
    cmd = m.group(0) + f'\nwrite_stat "{out_file}" ' + " ".join(vals)
    proc = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr
    assert out_file.read_text(encoding="utf-8").strip() == "|".join(vals)


def test_combine_fallback_emits_processing_error_to_stdout_behaviour(tmp_path):
    """真正执行主循环的兜底块：worker 没写 .row 时，stdout 必须出现一行 Processing error。"""
    sh = _read("scripts", "ci-audit", "check_cache_from_logs.sh")
    frow = re.search(r"^format_row\(\) \{.*?\n\}", sh, re.M | re.DOTALL)
    wstat = re.search(r"^write_stat\(\) \{.*?\n\}", sh, re.M | re.DOTALL)
    assert frow and wstat
    fb_start = sh.index('    if [ -f "$row_file" ]; then\n        cat "$row_file"')
    fb_end = sh.index("    if [ -f \"$stat_file\" ]", fb_start)
    fb_block = sh[fb_start:fb_end]
    # 用占位替换 REPO/safe/TMPDIR，直接在 bash 中执行这个分支块
    script = (frow.group(0) + "\n" + wstat.group(0) + f"""
TMPDIR="{tmp_path}"
while IFS=, read -r REPO safe; do
    row_file="$TMPDIR/${{safe}}.row"
    stat_file="$TMPDIR/${{safe}}.stat"
{fb_block}done <<'ROWS'
org/missing,org_missing
org/present,org_present
ROWS
""")
    present_row = format_row_line(len(repo_table.CACHE_DIMS))
    (tmp_path / "org_present.row").write_text(present_row, encoding="utf-8")
    proc = subprocess.run(["bash", "-c", script], capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr
    lines = proc.stdout.splitlines()
    assert len(lines) == 2, f"stdout 应有 2 行（1 报错 + 1 正常），实际：{lines}"
    err_cells = [c.strip() for c in lines[0].strip("|").split("|")]
    assert len(err_cells) == len(repo_table.CACHE_DIMS) + 4
    assert "Processing error — no output" in err_cells[-1]
    assert lines[1] == present_row.strip()
    stat = (tmp_path / "org_missing.stat").read_text(encoding="utf-8").strip().split("|")
    assert stat == ["0"] * (len(repo_table.CACHE_DIMS) + 2) + ["1"]


def format_row_line(n):
    cells = ["org/present", "run", "runner"] + ["-"] * n + ["evidence"]
    return "| " + " | ".join(cells) + " |"


def test_audit_script_stat_read_order_matches_cache_dims():
    sh = _read("scripts", "ci-audit", "check_cache_from_logs.sh")
    m = re.search(r"IFS='\|' read -r ([a-z ]+) < \"\$stat_file\"", sh)
    assert m, "未找到 check_cache_from_logs.sh 的 stat 读取行"
    names = m.group(1).split()
    expected = [READ_VARS[d] for d in repo_table.CACHE_DIMS] + list(READ_TAIL_VARS)
    assert names == expected, f"stat 读取字段 {names} 与预期 {expected} 不一致"


def test_audit_script_pattern_constants_are_used_and_documented():
    """每个 *_PATTERN 必须在脚本内使用，并在策略文档的正确区块里按名引用。

    部署接线型（WIRING_*）只应出现在「B 类：基建注入型」区块；日志匹配常量
    只应出现在「B 类各维度的日志证据」及其后（含历史说明）——防止张冠李戴。
    """
    sh = _read("scripts", "ci-audit", "check_cache_from_logs.sh")
    doc = _read("docs", "cache-audit-strategy-zh.md")
    names = re.findall(r"^([A-Z][A-Z0-9_]*_PATTERN)='", sh, re.M)
    assert names, "脚本未定义任何 *_PATTERN 常量"
    assert len(names) == len(set(names)), f"*_PATTERN 常量重复定义：{names}"
    deploy_start = doc.index("### B 类：基建注入型")
    log_start = doc.index("### B 类各维度的日志证据")
    assert log_start > deploy_start
    deploy_part, log_part = doc[deploy_start:log_start], doc[log_start:]
    for name in names:
        assert re.search(r"\$\{?" + name + r"\}?", sh), f"脚本未使用常量：{name}"
        pat = r"(?<![A-Za-z0-9_])" + re.escape(name) + r"(?![A-Za-z0-9_])"
        assert re.search(pat, doc), f"策略文档未引用常量：{name}"
        if name.startswith("WIRING_"):
            assert re.search(pat, deploy_part), f"WIRING 常量未出现在部署接线区块：{name}"
            assert not re.search(pat, log_part), f"WIRING 常量不应出现在日志区块/历史：{name}"
        else:
            assert re.search(pat, log_part), f"日志常量未出现在日志证据区块：{name}"
            assert not re.search(pat, deploy_part), f"日志常量不应出现在部署接线区块：{name}"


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


def _map_section(text, heading):
    return "\n".join(_section_lines(text, heading))


def test_root_maps_cover_top_level_entries():
    """README.md 与 AGENTS.md 的仓库地图小节覆盖 `git ls-files` 的全部一级条目（含 .gitignore）。

    用 `git ls-files` 作为口径：git worktree 下 .git 是文件也照常工作；
    本地未跟踪的临时文件 / .DS_Store 不进入口径、不会误报。非 git 目录（源码包）回退 os.listdir 并排除 .git。
    """
    proc = subprocess.run(["git", "ls-files", "-z"], cwd=REPO_ROOT,
                          capture_output=True, text=True)
    if proc.returncode == 0:
        entries = sorted({p.split("/", 1)[0] for p in proc.stdout.split("\0") if p})
    else:
        entries = sorted(e for e in os.listdir(REPO_ROOT) if e != ".git")
    assert entries, "顶层条目为空，无法校验地图覆盖"
    readme_map = _map_section(_read("README.md"), "## Repository map")
    agents_map = _map_section(_read("AGENTS.md"), "## 仓库地图")

    def missing_in(text):
        return [e for e in entries
                if not re.search(r"(?<![A-Za-z0-9_.-])" + re.escape(e)
                                 + r"(?![A-Za-z0-9_-])", text)]

    assert not missing_in(readme_map), f"README.md 仓库地图缺少顶层条目：{missing_in(readme_map)}"
    assert not missing_in(agents_map), f"AGENTS.md 仓库地图缺少顶层条目：{missing_in(agents_map)}"
    assert "scripts/README.md" in readme_map, "README.md 仓库地图未指向 scripts/README.md"
    assert "scripts/README.md" in agents_map, "AGENTS.md 仓库地图未指向 scripts/README.md"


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
    """scripts/README.md 的每个文件列在其所属子目录小节下、无重复，且与实际文件精确一致。"""
    index = _read("scripts", "README.md")
    scripts_root = os.path.join(REPO_ROOT, "scripts")
    actual_files = set()
    for root, dirs, files in os.walk(scripts_root):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        for name in files:
            rel = os.path.relpath(os.path.join(root, name), scripts_root).replace(os.sep, "/")
            if rel != "README.md":
                actual_files.add("scripts/" + rel)
    actual_dirs = {d for d in os.listdir(scripts_root)
                   if os.path.isdir(os.path.join(scripts_root, d)) and d != "__pycache__"}

    listed_dirs = re.findall(r"^\| `scripts/([^/`]+)/`", index, re.M)
    assert len(listed_dirs) == len(set(listed_dirs)), f"第一层子目录表有重复：{listed_dirs}"
    assert set(listed_dirs) == actual_dirs, (
        f"scripts/README.md 第一层子目录表与实际不一致："
        f"缺 {sorted(actual_dirs - set(listed_dirs))}，多 {sorted(set(listed_dirs) - actual_dirs)}")

    # 第二层：按 `### `scripts/<dir>/`` 小节解析，逐条核对归属目录与去重
    sections = re.findall(r"^### `scripts/([^/`]+)/`$", index, re.M)
    assert len(sections) == len(set(sections)), f"文件清单小节重复：{sections}"
    assert set(sections) == actual_dirs, f"文件清单小节未覆盖全部子目录：{sorted(sections)}"
    listed_all = []
    for subdir in sections:
        m = re.search(r"^### `scripts/" + re.escape(subdir) + r"/`$\n(.*?)(?=^##|\Z)",
                      index, re.M | re.S)
        items = re.findall(r"^- `(scripts/[^`]+)`", m.group(1), re.M)
        assert items, f"小节 scripts/{subdir}/ 没有任何文件条目"
        for full in items:
            assert full.startswith(f"scripts/{subdir}/"), (
                f"文件 {full} 放在了错误的小节 scripts/{subdir}/ 下")
        listed_all.extend(items)
    assert len(listed_all) == len(set(listed_all)), (
        f"scripts/README.md 文件条目有重复：{len(listed_all) - len(set(listed_all))} 处")
    listed_set = set(listed_all)
    assert listed_set == actual_files, (
        f"scripts/README.md 文件清单与实际不一致："
        f"缺 {sorted(actual_files - listed_set)}，多 {sorted(listed_set - actual_files)}")


def test_table_markers_only_defined_in_repo_table():
    ci_audit = os.path.join(REPO_ROOT, "scripts", "ci-audit")
    for name in sorted(os.listdir(ci_audit)):
        if not name.endswith(".py") or name in ("repo_table.py", "test_consistency.py"):
            continue
        src = _read("scripts", "ci-audit", name)
        for token in ("CACHE_AUDIT_TABLE_START", "CACHE_AUDIT_TABLE_END"):
            assert token not in src, f"{name} 复制了表格标记 {token}，应引用 repo_table"


def test_map_relative_links_resolve():
    for rel in ("README.md", "AGENTS.md", "scripts/README.md"):
        text = _read(*rel.split("/"))
        base = os.path.dirname(os.path.join(REPO_ROOT, rel))
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            path = target.split("#", 1)[0]
            if path:
                assert os.path.exists(os.path.join(base, path)), f"{rel} 链接失效：{target}"


def test_problem_tree_passes_check():
    proc = subprocess.run(
        [sys.executable,
         os.path.join(REPO_ROOT, "scripts", "case-induction", "check_problem_tree.py")],
        cwd=REPO_ROOT, capture_output=True, text=True)
    assert proc.returncode == 0, proc.stdout + proc.stderr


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
