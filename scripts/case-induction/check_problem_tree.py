#!/usr/bin/env python3
"""校验「问题登记」决策树 docs/assets/problem-tree.json 的数据完整性（CI 门禁）。

用法:
    python3 scripts/case-induction/check_problem_tree.py
    python3 scripts/case-induction/check_problem_tree.py --tree PATH --docs-dir PATH

退出码:
    0  全部通过，打印一行汇总。
    1  存在问题：逐条打印（节点 id / href / 原因），最后一行是汇总。

检查项（把 .claude/skills/case-induction/SKILL.md 硬性规则 4「叶子锚点必须指向
案例库中真实存在的标题」、规则 5「新增叶子必须带 badge 归属」的人工检查变成机器校验）:
    a. 结构：JSON 可解析；start 指向的节点存在；每个 branches[].to 都指向存在的节点。
    b. 每个叶子的 links[].href：
       - 站内链接（以 /docs/ 开头）：去掉该前缀与末尾斜杠、加 .md 后缀，文件必须存在于
         docs 目录；带 #锚点 时，锚点必须是该页面里用 attr_list 写的显式锚点（{ #id }）。
       - 站外链接（以 http:// 或 https:// 开头）：不校验、不联网，只在汇总里计数。
       - 其他格式（空字符串、相对路径、裸锚点等）：判为失败。
    c. 被链接的页面里出现重复的显式锚点 id：判为失败（目标不唯一）。
    d. badge 归属：每个叶子必须带 badge，取值在白名单内（枚举唯一权威：
       scripts/case-induction/export_tree_view.py 的 BADGE_TEXT）。

说明:
    - 依赖仅 Python 3.7+ 标准库；默认路径按本脚本位置推出仓库根目录。
    - CI 的 docs-build job（.github/workflows/ci.yml）运行同一命令，失败则 PR 变红。
"""

import argparse
import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from export_tree_view import BADGE_TEXT  # noqa: E402  (badge 枚举的唯一权威)

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEFAULT_TREE = os.path.join(REPO_ROOT, "docs", "assets", "problem-tree.json")
DEFAULT_DOCS_DIR = os.path.join(REPO_ROOT, "docs")

SITE_PREFIX = "/docs/"  # 站内链接前缀（mkdocs.yml 中 site_url 的路径部分）
# attr_list 显式锚点 { #id }：花括号内可带其它属性；id 可含中文、字母、数字、下划线、
# 连字符、点（与 mkdocs 实际生成的 id 一致，中文锚点是合法写法）
ATTR_BLOCK_RE = re.compile(r"\{[^{}]*\}")
ANCHOR_ID_RE = re.compile(r"#([\w.-]+)")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")  # 围栏代码块：其中的 { #id } 不是锚点

KIND_TEXT = {"a": "结构", "b": "链接", "c": "锚点", "d": "归属"}
LINK_KINDS = ("links_internal_anchor", "links_internal_page", "links_external", "links_other")


def explicit_anchor_counts(page_path):
    """统计页面里显式锚点 id 的出现次数，返回 {id: 次数}。"""
    counts = collections.Counter()
    with open(page_path, encoding="utf-8") as f:
        fence = None
        for line in f:
            m = FENCE_RE.match(line)
            if m:
                if fence is None:
                    fence = m.group(1)
                elif m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence):
                    fence = None
                continue
            if fence is None:
                for block in ATTR_BLOCK_RE.findall(line):
                    counts.update(ANCHOR_ID_RE.findall(block))
    return counts


def check_structure(tree, problems, stats):
    """检查项 a；返回 (nodes: {id: 节点}, start, leaves: [(id, 叶子节点)])。"""
    nodes, leaves, start = {}, [], None
    if tree is None:  # 读取 / 解析失败，调用方已记录
        return nodes, start, leaves
    if not isinstance(tree, dict):
        problems.append(("a", f"决策树顶层必须是 JSON 对象，实际是 {type(tree).__name__}"))
        return nodes, start, leaves
    start = tree.get("start")
    if isinstance(tree.get("nodes"), dict):
        nodes = tree["nodes"]
    else:
        problems.append(("a", "顶层 nodes 必须是对象"))
    if not (isinstance(start, str) and start in nodes):
        problems.append(("a", f"start 指向的节点 {start!r} 不存在"))
    for node_id, node in nodes.items():
        if not isinstance(node, dict):
            problems.append(("a", f"节点 {node_id}：节点必须是对象"))
            continue
        if node.get("type") == "leaf":
            leaves.append((node_id, node))
        branches = node.get("branches") or []
        if not isinstance(branches, list):
            problems.append(("a", f"节点 {node_id}：branches 必须是数组"))
            continue
        for branch in branches:
            stats["branches"] += 1
            to = branch.get("to") if isinstance(branch, dict) else None
            if isinstance(to, str) and to in nodes:
                continue
            stats["dangling"] += 1
            label = branch.get("label") if isinstance(branch, dict) else None
            problems.append(("a", f"节点 {node_id}：分支 {label!r} 的 to={to!r} 指向不存在的节点"))
    return nodes, start, leaves


def reachable_nodes(nodes, start):
    """从 start 出发 DFS 求可达节点集合（带 visited，分支成环也不会死循环）。"""
    seen = set()
    stack = [start] if isinstance(start, str) and start in nodes else []
    while stack:
        node_id = stack.pop()
        if node_id in seen:
            continue
        seen.add(node_id)
        node = nodes[node_id]
        if not isinstance(node, dict) or node.get("type") == "leaf":
            continue
        branches = node.get("branches")
        for branch in branches if isinstance(branches, list) else []:
            to = branch.get("to") if isinstance(branch, dict) else None
            if isinstance(to, str) and to in nodes:
                stack.append(to)
    return seen


def check_badges(leaves, problems, stats):
    """检查项 d：每个叶子必须带 badge，且在 BADGE_TEXT 白名单内。"""
    allowed = ", ".join(BADGE_TEXT)
    for leaf_id, leaf in leaves:
        badge = leaf.get("badge")
        if not isinstance(badge, str) or not badge:
            problems.append(("d", f"节点 {leaf_id}：叶子缺少 badge 归属（可选值：{allowed}）"))
        elif badge not in BADGE_TEXT:
            problems.append(("d", f"节点 {leaf_id}：badge={badge!r} 不在白名单（可选值：{allowed}）"))
        else:
            stats["badge_ok"] += 1


def check_links(leaves, docs_dir, problems, stats):
    """检查项 b、c；返回被链接的站内页面 {相对 docs 目录的路径: 绝对路径}。"""
    docs_root = os.path.abspath(docs_dir)
    pages = collections.OrderedDict()
    anchor_counts = {}  # 已读取页面的锚点统计 {页面路径: {id: 次数}}；读取失败记为 None

    def page_anchors(page_rel):
        """读取页面显式锚点统计并缓存；读取失败返回 None（已记为问题）。"""
        if page_rel not in anchor_counts:
            shown = os.path.relpath(pages[page_rel])
            try:
                anchor_counts[page_rel] = explicit_anchor_counts(pages[page_rel])
            except (OSError, UnicodeError) as e:
                anchor_counts[page_rel] = None
                problems.append(("c", f"页面 {shown}：无法读取：{e}"))
        return anchor_counts[page_rel]

    for leaf_id, node in leaves:
        links = node.get("links") or []
        if not isinstance(links, list):
            problems.append(("b", f"节点 {leaf_id}：links 必须是数组"))
            continue
        if not links:
            stats["leaves_no_links"] += 1
        for index, link in enumerate(links):
            href = link.get("href") if isinstance(link, dict) else None
            if not isinstance(href, str):
                stats["links_other"] += 1
                problems.append(("b", f"节点 {leaf_id}：links[{index}] 的 href={href!r} 不是字符串"))
                continue
            if not href.startswith(SITE_PREFIX):
                if href.startswith(("http://", "https://")):
                    stats["links_external"] += 1  # 站外链接：不校验、不联网，只计数
                else:
                    stats["links_other"] += 1
                    reason = "href 为空字符串" if not href else "无法识别的链接格式"
                    problems.append(("b", f"节点 {leaf_id}：href {href!r}：{reason}"))
                continue
            # 站内链接：/docs/<页面>/#<锚点> → docs/<页面>.md 中的显式锚点 <锚点>
            page_part, _, anchor = href.partition("#")
            stats["links_internal_anchor" if anchor else "links_internal_page"] += 1
            page_rel = page_part[len(SITE_PREFIX):].rstrip("/") + ".md"
            page_path = os.path.normpath(os.path.join(docs_root, page_rel))
            if not page_path.startswith(docs_root + os.sep):
                problems.append(("b", f"节点 {leaf_id}：href {href!r}：站内链接越出 docs 目录（{page_rel}）"))
                continue
            if not os.path.isfile(page_path):
                problems.append(("b", f"节点 {leaf_id}：href {href!r}：页面文件不存在："
                                        f"{os.path.relpath(page_path)}"))
                continue
            pages[page_rel] = page_path
            anchors = page_anchors(page_rel)
            if anchor and anchors is not None and anchor not in anchors:
                problems.append(("b", f"节点 {leaf_id}：href {href!r}：页面 {os.path.relpath(page_path)} "
                                        f"中不存在显式锚点 {anchor!r}"))

    for page_rel in pages:
        counts = page_anchors(page_rel)
        for anchor_id, times in sorted(counts.items()) if counts else []:
            if times > 1:
                problems.append(("c", f"页面 {os.path.relpath(pages[page_rel])}：显式锚点 id "
                                      f"{anchor_id!r} 重复出现 {times} 次（目标不唯一）"))
    return pages


def main():
    parser = argparse.ArgumentParser(description="校验问题登记决策树 problem-tree.json")
    parser.add_argument("--tree", default=DEFAULT_TREE, help="problem-tree.json 路径")
    parser.add_argument("--docs-dir", default=DEFAULT_DOCS_DIR, help="站点的 docs 目录，用于校验站内链接")
    args = parser.parse_args()

    problems = []  # [(检查项, 问题描述)]
    stats = collections.Counter()

    try:
        with open(args.tree, encoding="utf-8") as f:
            tree = json.load(f)
    except (OSError, ValueError, RecursionError) as e:
        tree = None
        problems.append(("a", f"无法读取或解析决策树 {args.tree}：{e}"))

    nodes, start, leaves = check_structure(tree, problems, stats)
    check_badges(leaves, problems, stats)
    pages = check_links(leaves, args.docs_dir, problems, stats)

    # CI 上同时输出 GitHub 注解（::error::），PR 页面可直接看到失败原因
    fail_prefix = "::error::" if os.environ.get("GITHUB_ACTIONS") == "true" else "[失败] "
    for kind, message in problems:
        print(f"{fail_prefix}[{KIND_TEXT[kind]}] {message}")

    orphans = sorted(set(nodes) - reachable_nodes(nodes, start))
    summary = (
        f"节点 {len(nodes)} 个（不可达 {len(orphans)} 个），"
        f"叶子 {len(leaves)} 个（无 links {stats['leaves_no_links']} 个，badge 合法 {stats['badge_ok']} 个），"
        f"分支引用 {stats['branches']} 个（悬空 {stats['dangling']} 个），"
        f"链接 {sum(stats[k] for k in LINK_KINDS)} 个"
        f"（站内带锚点 {stats['links_internal_anchor']} / 站内不带锚点 {stats['links_internal_page']}"
        f" / 站外 {stats['links_external']} / 其他 {stats['links_other']}），"
        f"校验站内页面 {len(pages)} 个")
    if orphans:
        summary += f"；不可达节点：{', '.join(orphans)}"

    if problems:
        by_kind = collections.Counter(kind for kind, _ in problems)
        detail = " / ".join(f"{KIND_TEXT[kind]} {by_kind[kind]}" for kind in "abcd" if by_kind[kind])
        print(f"{fail_prefix}决策树校验未通过：共 {len(problems)} 个问题（{detail}）；{summary}")
        return 1
    print(f"[通过] 决策树校验通过：{summary}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
