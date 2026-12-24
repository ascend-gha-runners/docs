#!/usr/bin/env python3
"""
docs/Repo.md 缓存审计表格的共享解析 / 渲染工具。

表格有两种形态，脚本启动时按内容自动识别，并**按原格式写回**，
因此日常 bot 不会改变页面展示方式：

  1. Markdown 表（历史格式，8 列缓存维度）
  2. HTML 表（Repo 页带 Karmada Integration 分组表头，a2/a3/a5 三列）

每行的数据模型统一为 11 个格子：
  [pypi, apt, ccache, uv, buildkit, squid, gitcdn, runson, a2, a3, a5]
Markdown 表只有前 8 格；a2/a3/a5 三个格子由人工维护，脚本原样保留。
"""

import re

TABLE_START = "<!-- CACHE_AUDIT_TABLE_START -->"
TABLE_END = "<!-- CACHE_AUDIT_TABLE_END -->"

CACHE_DIMS = ("pypi", "apt", "ccache", "uv", "buildkit", "squid", "gitcdn", "runson")
KARMADA_DIMS = ("a2", "a3", "a5")
CELL_COUNT = len(CACHE_DIMS) + len(KARMADA_DIMS)

CACHE_HEADERS = ("Repo", "PyPI", "APT", "CCache", "uv",
                 "BuildKit", "Squid", "git-cdn", "runs&#8209;on")

REPO_PATTERN = r"[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+"

MD_REPO = re.compile(r"\[(" + REPO_PATTERN + r")\]\(https://github\.com/")
HTML_REPO = re.compile(r'<a href="https://github\.com/(' + REPO_PATTERN + r')">')
HTML_ROW_REPO = re.compile(r'<td class="repo">.*?<a href="https://github\.com/('
                           + REPO_PATTERN + r')">.*?</a></td>')
TD_RE = re.compile(r"<td(?:\s+[^>]*)?>(.*?)</td>", re.DOTALL)
TAG_RE = re.compile(r"<[^>]+>")


def is_html(content):
    """表格区域是否使用 HTML 分组表头格式。"""
    region = table_region(content)
    return bool(region and "<table" in region)


def table_region(content):
    m = re.search(re.escape(TABLE_START) + r"(.*?)" + re.escape(TABLE_END),
                  content, re.DOTALL)
    return m.group(1) if m else None


def repos_in_order(content):
    """按文档出现顺序返回仓库名（兼容 Markdown 链接与 HTML 锚点）。"""
    order, _rows = parse(content)
    return order


def _html_cells(line):
    """从一行 HTML 表格行里取出状态格子（仓库列之后的所有 td）。"""
    head, sep, tail = line.partition("</a></td>")
    if not sep:
        return []
    cells = [TAG_RE.sub("", c).strip() for c in TD_RE.findall(tail)]
    return cells


def _md_cells(cols):
    """把 Markdown 行的列转换为 11 格数据模型（兼容历史列数）。"""
    # cols 已去掉首尾空元素：cols[0]=repo, cols[1:]=状态列
    vals = cols[1:]
    if len(vals) >= CELL_COUNT:
        return vals[:CELL_COUNT]
    if len(vals) == 9:
        # 兼容：8 列缓存 + 1 个位置待定的旧列，按 a2 处理
        return vals + ["-"] * (CELL_COUNT - len(vals))
    if len(vals) == 8:
        return vals + ["-"] * len(KARMADA_DIMS)
    if len(vals) == 7:
        # 7 列旧格式（pypi..squid、runson，无 gitcdn）：在 squid 之后补 gitcdn
        return vals[:6] + ["-"] + vals[6:] + ["-"] * len(KARMADA_DIMS)
    if len(vals) >= 4:
        # 更旧格式（4 个缓存列 + Last Checked），其余维度补 "-"
        return vals[:4] + ["-"] * (len(CACHE_DIMS) - 4) + ["-"] * len(KARMADA_DIMS)
    return ["-"] * CELL_COUNT


def parse(content):
    """解析表格区域。

    返回 (order, rows)：order 是仓库顺序，rows[repo] 是 11 格字符串列表。
    无法识别的行会被忽略，保证坏行不会把整张表带崩。
    """
    region = table_region(content)
    if region is None:
        return [], {}

    order = []
    rows = {}
    for line in region.splitlines():
        line = line.strip()
        if not line.startswith(("| [", "<tr")):
            continue

        if line.startswith("|"):
            cols = [c.strip() for c in line.strip("|").split("|")]
            if not cols:
                continue
            m = re.match(r"\[(" + REPO_PATTERN + r")\]", cols[0])
            if not m:
                continue
            repo, cells = m.group(1), _md_cells(cols)
        else:
            m = HTML_ROW_REPO.search(line)
            if not m:
                continue
            repo, cells = m.group(1), _html_cells(line)
            cells = (cells + ["-"] * CELL_COUNT)[:CELL_COUNT]

        if repo not in rows:
            order.append(repo)
        rows[repo] = cells

    return order, rows


def _repo_cell(repo):
    org, name = repo.split("/", 1)
    return ('<td class="repo"><a href="https://github.com/%s">'
            '<span class="repo-org">%s/</span><wbr>'
            '<span class="repo-name">%s</span></a></td>' % (repo, org, name))


def render_html(order, rows):
    out = ["<table data-cache-audit>", "  <thead>", "    <tr>"]
    for h in CACHE_HEADERS:
        out.append('      <th rowspan="2">%s</th>' % h)
    out += ['      <th colspan="%d">Karmada Integration</th>' % len(KARMADA_DIMS),
            "    </tr>", "    <tr>"]
    for h in KARMADA_DIMS:
        out.append("      <th>%s</th>" % h)
    out += ["    </tr>", "  </thead>", "  <tbody>"]
    for repo in order:
        cells = (rows.get(repo) or ["-"] * CELL_COUNT)
        cells = (list(cells) + ["-"] * CELL_COUNT)[:CELL_COUNT]
        out.append("    <tr>" + _repo_cell(repo)
                   + "".join("<td>%s</td>" % c for c in cells) + "</tr>")
    out += ["  </tbody>", "</table>"]
    return "\n".join(out)


def render_markdown(order, rows):
    out = ["| " + " | ".join(CACHE_HEADERS) + " |",
           "| :--- | " + " | ".join([":---:"] * len(CACHE_DIMS)) + " |"]
    for repo in order:
        cells = (rows.get(repo) or ["-"] * CELL_COUNT)[:len(CACHE_DIMS)]
        cells = (list(cells) + ["-"] * len(CACHE_DIMS))[:len(CACHE_DIMS)]
        out.append("| [%s](https://github.com/%s) | " % (repo, repo)
                   + " | ".join(cells) + " |")
    return "\n".join(out)


def render(content, order, rows):
    """按当前文件的表格形态渲染。"""
    return render_html(order, rows) if is_html(content) else render_markdown(order, rows)


def replace_table(content, order, rows):
    """替换 TABLE_START/TABLE_END 之间的表格，保留表格外的内容。"""
    table = render(content, order, rows)
    block = TABLE_START + "\n" + table + "\n" + TABLE_END
    if TABLE_START in content and TABLE_END in content:
        return re.sub(re.escape(TABLE_START) + r".*?" + re.escape(TABLE_END),
                      lambda _m: block, content, flags=re.DOTALL)
    return content.rstrip() + "\n\n" + block + "\n"


def legend(content):
    """表格下方图例：HTML 表额外解释 a2/a3/a5 的四种标记。"""
    base = "\u2705 = confirmed in use \u00b7 \u274c = confirmed NOT in use \u00b7 - = unknown"
    if not is_html(content):
        return base
    return (base + " (a2/a3/a5 columns: \u2705 = switched to federation via alias \u00b7 "
            "\U0001f7e1 = fed registered, traffic not yet switched \u00b7 "
            "\u274c = in use but no federation tier \u00b7 - = not applicable / unused)")
