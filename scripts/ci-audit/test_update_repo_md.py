#!/usr/bin/env python3
"""update_repo_md.py 的单元测试。

被测脚本在模块顶层直接读取 sys.argv，没有 __main__ 保护，不能 import，
所以按文件头给出的用法通过命令行调用；输入文件全部写在 pytest 的 tmp_path。
夹具以历史的 Markdown 表格写法为主，另有 HTML 表格夹具覆盖 Karmada 人工列的保留与补齐。

运行（仓库根目录）：python -m pytest -q scripts/ci-audit
"""

import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

SCRIPT = Path(__file__).with_name("update_repo_md.py")

sys.path.insert(0, str(Path(__file__).resolve().parent))
import repo_table  # noqa: E402  (列顺序唯一权威)

TABLE_START = repo_table.TABLE_START
TABLE_END = repo_table.TABLE_END
# 夹具输入用的表头：历史的 Markdown 表格写法（没有 Last Checked 列；连字符为普通 -）
TABLE_HEADER = "| " + " | ".join(h.replace("&#8209;", "-") for h in repo_table.CACHE_HEADERS) + " |"
TABLE_ALIGN = "| :--- | " + " | ".join([":---:"] * len(repo_table.CACHE_DIMS)) + " |"
# 脚本写出的表头：最后一列由 repo_table.py 写成不换行连字符（runs&#8209;on）
TABLE_HEADER_OUT = "| " + " | ".join(repo_table.CACHE_HEADERS) + " |"

RUN_URL = "https://github.com/example-org/example-repo/actions/runs/12345678901"
OLD_RUN_URL = "https://github.com/example-org/example-repo/actions/runs/98765432109"

# 缓存格数量 / 顺序 = repo_table.CACHE_DIMS；夹具按维度 key 描述，避免手抄列序
def marks(overrides, default="-"):
    return tuple(overrides.get(d, default) for d in repo_table.CACHE_DIMS)


def dim_index(dim):
    return repo_table.CACHE_DIMS.index(dim)


DASHES = marks({})
ALPHA_OLD = marks({"uv": "✅", "buildkit": "❌", "squid": "✅", "runson": "❌"})
GAMMA_OLD = marks({"ccache": "✅", "uv": "❌", "buildkit": "✅", "gitcdn": "✅", "runson": "✅"})
BETA_DEFAULTS = marks({"ccache": "✅", "uv": "❌", "buildkit": "✅",
                       "squid": "❌", "gitcdn": "✅", "runson": "❌"})
# 在 ALPHA_OLD 有值的 4 格上取相反值（另 2 格旧值为 -），用于验证取值优先级
ALPHA_DEFAULTS_OPPOSITE = marks({"ccache": "❌", "uv": "❌", "buildkit": "✅",
                                 "squid": "❌", "gitcdn": "✅", "runson": "✅"})

# 缩小版 docs/Repo.md，使用历史的 Markdown 表格写法：标题、段落、另一个小节和
# 另一张表都在缓存表格之前，表格之后只有上一轮生成的 footer。
REPO_MD = f"""\
# Integrated Repositories

`NPU runners` have been integrated into the following repositories:

## Scope

Runner pools are listed on the cluster map page.

| Cluster | Runner | Label |
| :--- | :--- | :--- |
| east-1 | runner-a | linux-aarch64 |

{TABLE_START}
{TABLE_HEADER}
{TABLE_ALIGN}
| [org/alpha](https://github.com/org/alpha) | {' | '.join(ALPHA_OLD)} |
| [org/beta](https://github.com/org/beta) | {' | '.join(DASHES)} |
| [org/gamma](https://github.com/org/gamma) | {' | '.join(GAMMA_OLD)} |
{TABLE_END}

> Cache audit runs daily (incremental).
>
> ✅ = confirmed in use · ❌ = confirmed NOT in use · - = unknown
>
> Last checked: 2020-01-01
>
> Results sourced from [{OLD_RUN_URL}]({OLD_RUN_URL})
"""

# HTML 表格夹具：a2/a3/a5 人工列由 repo_table.py 保留；beta 行故意只有 a2/a3 两格，验证补齐。
KARMADA_ALPHA = {"a2": "✅", "a3": "🟡", "a5": "❌"}
KARMADA_BETA = {"a2": "-", "a3": "✅"}  # 故意缺 a5


def html_cells_row(repo, cache_marks, karmada):
    org, name = repo.split("/", 1)
    cells = list(cache_marks) + [karmada[d] for d in repo_table.KARMADA_DIMS if d in karmada]
    tds = "".join(f"<td>{c}</td>" for c in cells)
    return (f'    <tr><td class="repo"><a href="https://github.com/{repo}">'
            f'<span class="repo-org">{org}/</span><wbr>'
            f'<span class="repo-name">{name}</span></a></td>{tds}</tr>')


_HTML_CACHE_HEAD = "\n".join(f'      <th rowspan="2">{h}</th>' for h in repo_table.CACHE_HEADERS)
_HTML_KARMADA_HEAD = "\n".join(f'      <th>{d}</th>' for d in repo_table.KARMADA_DIMS)
REPO_MD_HTML = f"""\
# Integrated Repositories

{TABLE_START}
<table data-cache-audit>
  <thead>
    <tr>
{_HTML_CACHE_HEAD}
      <th colspan="{len(repo_table.KARMADA_DIMS)}">Karmada Integration</th>
    </tr>
    <tr>
{_HTML_KARMADA_HEAD}
    </tr>
  </thead>
  <tbody>
{html_cells_row("org/alpha", ALPHA_OLD, KARMADA_ALPHA)}
{html_cells_row("org/beta", DASHES, KARMADA_BETA)}
  </tbody>
</table>
{TABLE_END}

> Cache audit runs daily (incremental).
"""

# 与 scripts/ci-audit/repos.txt 相同的行格式：第 2 个字段是 workflow 槽位（可为空），
# 从第 3 个字段起是各维度默认值（顺序 = repo_table.CACHE_DIMS）。
def repos_line(repo, workflow="", defaults=()):
    values = list(defaults) + [""] * (len(repo_table.CACHE_DIMS) - len(defaults))
    return "|".join([repo, workflow, *values])


REPOS_TXT = "\n".join([
    "# org/repo|workflow-file.yml|" + "|".join(d + "_default" for d in repo_table.CACHE_DIMS),
    repos_line("org/alpha", "pr_test.yaml"),
    repos_line("org/beta", "ci-npu.yml", BETA_DEFAULTS),
    repos_line("org/gamma"),
]) + "\n"

LEGEND_LINE = "> ✅ = confirmed in use · ❌ = confirmed NOT in use · - = unknown"
FOOTER_WITHOUT_RUN_URL = (
    "> Cache audit runs daily (full scan).\n"
    ">\n"
    f"{LEGEND_LINE}\n"
    ">\n"
    "> Last checked: <date>"
)
FOOTER_WITH_RUN_URL = FOOTER_WITHOUT_RUN_URL + f"\n>\n> Results sourced from [{RUN_URL}]({RUN_URL})"


# ---------- 夹具与工具 ----------

def audit_row(repo, marks):
    """check_cache_from_logs.sh 输出的一行：仓库、run、runner、各缓存格（顺序同 CACHE_DIMS）、证据。"""
    return (
        f"| {repo} | main/CI | linux-aarch64 | " + " | ".join(marks)
        + f" | CCache: 未发现缓存; [日志](https://github.com/{repo}/actions/runs/1/job/2) |"
    )


_SCRIPT_CACHE_HEADERS = [h.replace("&#8209;", "-") for h in repo_table.CACHE_HEADERS[1:]]
_SCRIPT_CACHE_HEADERS[-1] += "/cache"  # 脚本输出表头用 runs-on/cache
SCRIPT_TABLE_HEADER = ("| 仓库 (Repository) | Run | Runner | "
                       + " | ".join(_SCRIPT_CACHE_HEADERS) + " | 证据 (Evidence) |")
SCRIPT_TABLE_ALIGN = ("| :--- | :--- | :--- | "
                      + " | ".join([":---:"] * len(repo_table.CACHE_DIMS)) + " | :--- |")


def audit_result(*rows):
    """一份完整的审计结果：含脚本会跳过的说明行、表头和 Summary。"""
    lines = [
        f"Processing {len(rows)} repos with 4 parallel workers, 2 audit token(s).",
        "",
        SCRIPT_TABLE_HEADER,
        SCRIPT_TABLE_ALIGN,
        *rows,
        "",
        "## Summary",
        "",
        f"- Total repos checked: **{len(rows)}**",
    ]
    return "\n".join(lines) + "\n"


def run_update(tmp_path, audit, repos=REPOS_TXT, repo_md=REPO_MD, extra_args=(RUN_URL,)):
    """按文件头的用法调用脚本：<audit> <repos.txt> <Repo.md> [run_url] [incremental]。"""
    paths = {name: tmp_path / name for name in ("audit_result.md", "repos.txt", "Repo.md")}
    tmp_path.mkdir(parents=True, exist_ok=True)
    paths["audit_result.md"].write_text(audit, encoding="utf-8")
    paths["repos.txt"].write_text(repos, encoding="utf-8")
    paths["Repo.md"].write_text(repo_md, encoding="utf-8")
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), *(str(p) for p in paths.values()), *extra_args],
        capture_output=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONUTF8": "1"},
    )
    assert proc.returncode == 0, proc.stderr or proc.stdout
    return paths["Repo.md"].read_text(encoding="utf-8")


def cells(content, repo):
    """某个仓库行的缓存格（个数与顺序同 CACHE_DIMS / 表头）。"""
    prefix = f"| [{repo}](https://github.com/{repo}) |"
    line = next(l for l in content.splitlines() if l.startswith(prefix))
    return tuple(c.strip() for c in line.split("|")[2:-1])


def table(content):
    """两个标记之间的表格区域（含标记）。"""
    start = content.index(TABLE_START)
    return content[start:content.index(TABLE_END) + len(TABLE_END)]


def footer(content):
    """表格下方的说明文字；日期行归一化为 <date>，避免依赖运行时刻。"""
    text = content[content.index(TABLE_END) + len(TABLE_END):].strip()
    return re.sub(r"^> Last checked: \d{4}-\d{2}-\d{2}$", "> Last checked: <date>", text, flags=re.M)


def cst_today():
    """脚本写入 footer 的日期：UTC+8 的当天。"""
    return datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d")


# ---------- 单元格取值 ----------

def test_check_mark_evidence_updates_cell(tmp_path):
    out = run_update(tmp_path, audit_result(audit_row("org/alpha", marks({"buildkit": "✅"}))))
    assert cells(out, "org/alpha")[dim_index("buildkit")] == "✅"  # 旧值 ❌ 被 ✅ 覆盖


def test_cross_mark_evidence_updates_cell(tmp_path):
    out = run_update(tmp_path, audit_result(audit_row("org/alpha", marks({"uv": "❌"}))))
    assert cells(out, "org/alpha")[dim_index("uv")] == "❌"  # 旧值 ✅ 被 ❌ 覆盖


def test_no_evidence_keeps_old_value(tmp_path):
    out = run_update(tmp_path, audit_result(audit_row("org/alpha", DASHES)))
    assert cells(out, "org/alpha") == ALPHA_OLD


def test_no_evidence_and_no_old_value_falls_back_to_default(tmp_path):
    out = run_update(tmp_path, audit_result(audit_row("org/beta", DASHES)))
    assert cells(out, "org/beta") == BETA_DEFAULTS


def test_no_evidence_without_default_stays_dash(tmp_path):
    out = run_update(tmp_path, audit_result(audit_row("org/beta", DASHES)), repos="")
    assert cells(out, "org/beta") == DASHES


def test_incremental_mode_updates_table_like_full_scan(tmp_path):
    audit = audit_result(
        audit_row("org/alpha", marks({"buildkit": "✅"})),
        audit_row("org/beta", DASHES),
    )
    full = run_update(tmp_path / "full", audit)
    incremental = run_update(tmp_path / "incremental", audit, extra_args=(RUN_URL, "true"))
    assert table(incremental) == table(full)


def test_no_evidence_old_value_wins_over_default(tmp_path):
    # 没有证据、旧值不是 -、repos.txt 又有默认值：保留旧值；
    # 只有旧值为 - 的格子（CCache、git-cdn）才取默认值
    repos = repos_line("org/alpha", "pr_test.yaml", ALPHA_DEFAULTS_OPPOSITE) + "\n"
    out = run_update(tmp_path, audit_result(audit_row("org/alpha", DASHES)), repos=repos)
    assert cells(out, "org/alpha") == marks({"ccache": "❌", "uv": "✅", "buildkit": "❌",
                                           "squid": "✅", "gitcdn": "✅", "runson": "❌"})


def test_evidence_beats_old_value_and_default(tmp_path):
    # 有旧值的 4 格上，旧值与默认值一致、审计证据相反：证据胜出
    defaults = marks({"ccache": "✅", "uv": "✅", "buildkit": "❌",
                      "squid": "✅", "gitcdn": "❌", "runson": "❌"})
    evidence_marks = marks({"ccache": "❌", "uv": "❌", "buildkit": "✅",
                            "squid": "❌", "gitcdn": "✅", "runson": "✅"})
    repos = repos_line("org/alpha", "pr_test.yaml", defaults) + "\n"
    out = run_update(tmp_path, audit_result(audit_row("org/alpha", evidence_marks)), repos=repos)
    assert cells(out, "org/alpha") == evidence_marks


# ---------- 表格结构与表格下方的说明 ----------

def test_table_has_no_last_checked_column(tmp_path):
    out = run_update(tmp_path, audit_result())
    assert table(out).splitlines()[1:3] == [TABLE_HEADER_OUT, TABLE_ALIGN]
    assert "Last Checked" not in out


def test_footer_has_legend_date_and_run_link(tmp_path):
    out = run_update(tmp_path, audit_result())
    assert footer(out) == FOOTER_WITH_RUN_URL


def test_footer_date_is_today_in_cst(tmp_path):
    before = cst_today()
    out = run_update(tmp_path, audit_result())
    after = cst_today()
    date_lines = [l for l in out.splitlines() if l.startswith("> Last checked: ")]
    assert date_lines in ([f"> Last checked: {before}"], [f"> Last checked: {after}"])


def test_footer_without_run_url_has_no_source_line(tmp_path):
    out = run_update(tmp_path, audit_result(), extra_args=())
    assert footer(out) == FOOTER_WITHOUT_RUN_URL


@pytest.mark.parametrize("incremental, label", [("false", "full scan"), ("true", "incremental")])
def test_footer_mode_label(tmp_path, incremental, label):
    out = run_update(tmp_path, audit_result(), extra_args=(RUN_URL, incremental))
    assert footer(out).splitlines()[0] == f"> Cache audit runs daily ({label})."


def test_old_footer_is_removed(tmp_path):
    out = run_update(tmp_path, audit_result())
    assert "Last checked: 2020-01-01" not in out
    assert OLD_RUN_URL not in out


def test_html_table_keeps_karmada_columns_and_pads_a5(tmp_path):
    audit = audit_result(
        audit_row("org/alpha", marks({"ccache": "✅"})),
        audit_row("org/beta", DASHES),
    )
    out = run_update(tmp_path, audit, repo_md=REPO_MD_HTML)
    assert f'<th colspan="{len(repo_table.KARMADA_DIMS)}">Karmada Integration</th>' in out
    for d in repo_table.KARMADA_DIMS:
        assert f"<th>{d}</th>" in out
    assert "(a2/a3/a5 columns:" in out

    def row_tds(repo):
        line = next(l for l in out.splitlines() if f"github.com/{repo}\"" in l)
        return re.findall(r"<td>(.*?)</td>", line)

    n_k = len(repo_table.KARMADA_DIMS)
    expected_len = len(repo_table.CACHE_DIMS) + n_k
    alpha = row_tds("org/alpha")
    assert len(alpha) == expected_len
    assert alpha[dim_index("ccache")] == "✅"
    assert alpha[-n_k:] == [KARMADA_ALPHA[d] for d in repo_table.KARMADA_DIMS]
    beta = row_tds("org/beta")
    assert len(beta) == expected_len
    assert beta[-n_k:] == [KARMADA_BETA.get(d, "-") for d in repo_table.KARMADA_DIMS]


# ---------- 仓库行与 repos.txt ----------

def test_content_before_table_is_untouched(tmp_path):
    out = run_update(tmp_path, audit_result(audit_row("org/alpha", ("✅",) * len(repo_table.CACHE_DIMS))))
    assert out.startswith(REPO_MD[:REPO_MD.index(TABLE_START)])


def test_repo_missing_from_audit_keeps_its_row(tmp_path):
    out = run_update(tmp_path, audit_result(audit_row("org/alpha", ("✅",) * len(repo_table.CACHE_DIMS))))
    assert cells(out, "org/gamma") == GAMMA_OLD


def test_audit_rows_for_repos_not_in_repo_md_are_ignored(tmp_path):
    out = run_update(tmp_path, audit_result(audit_row("org/delta", ("✅",) * len(repo_table.CACHE_DIMS))))
    assert "org/delta" not in out
    assert len([l for l in table(out).splitlines() if l.startswith("| [")]) == 3


def test_targeted_repos_txt_entry_applies_to_its_repo(tmp_path):
    out = run_update(tmp_path, audit_result(audit_row("org/alpha", DASHES), audit_row("org/beta", DASHES)))
    assert cells(out, "org/beta") == BETA_DEFAULTS
    assert cells(out, "org/alpha") == ALPHA_OLD


def test_default_columns_without_workflow_slot_are_off_by_one(tmp_path):
    # 回归保护：仓库名后直接跟全部默认值列、漏掉第 2 列（workflow 槽位）的行不符合
    # README Usage 的格式（默认值固定从第 3 个字段起读）。这种行会整体错位一格：
    # 第 1 个默认值（CCache）落在 workflow 列里、不会被读取，其余默认值依次前移一格，
    # 最后一个维度取不到默认值。本测试固定脚本对这种错误写法的实际行为。
    out = run_update(tmp_path, audit_result(audit_row("org/beta", DASHES)),
                     repos="|".join(("org/beta",) + BETA_DEFAULTS) + "\n")
    assert cells(out, "org/beta") == tuple(BETA_DEFAULTS[1:]) + ("-",)
