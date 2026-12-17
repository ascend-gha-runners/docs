#!/usr/bin/env python3
"""按故障域批量给 issue 打标签 + assign 负责人（默认只预览，不改动）。

用法:
    # 1) 首次使用：创建 domain:* 标签（幂等）
    python3 backfill.py --setup-labels

    # 2) 预览（默认 dry-run，不写 GitHub）
    python3 backfill.py --state open
    python3 backfill.py --state all --out preview.tsv

    # 3) 真正执行（只处理没有 assignee 的 issue，已有责任人的跳过）
    python3 backfill.py --state open --apply
    python3 backfill.py --state all --apply --sleep 1.5

参数:
    --repo              仓库，默认 ascend-gha-runners/docs
    --state             open / closed / all，默认 open
    --include-assigned  连已有 assignee 的也处理（默认跳过，避免覆盖人工归属）
    --apply             实际写入；不带此参数只打印预览
    --limit             最多处理 N 条（按 issue 编号从新到旧）
    --sleep             每条之间的间隔秒数，默认 1.0，避免二级限流
    --out               预览结果写入 TSV（便于逐条核对）
    --setup-labels      只创建/更新 domain:* 标签，不动 issue

说明:
    - 依赖 gh CLI（已登录，或设置 GH_TOKEN / GITHUB_TOKEN）。
    - 分类规则在 classify_issue.py，负责人配置在 owners.json。
    - 只处理没有 assignee 的 issue；跳过周报指标 / 自助解决 / 验证单。
"""

import argparse
import json
import os
import subprocess
import sys
import time

from classify_issue import classify, load_config

DEFAULT_REPO = "ascend-gha-runners/docs"


def gh(args, check=True):
    proc = subprocess.run(["gh", *args], capture_output=True, text=True)
    if check and proc.returncode != 0:
        raise RuntimeError(f"gh {' '.join(args)} 失败:\n{proc.stderr.strip()}")
    return proc


def ensure_labels(repo, cfg):
    # 用 REST API 而不是 gh label（老版本 gh 没有 label 子命令）
    proc = gh(["api", f"repos/{repo}/labels?per_page=100", "--paginate", "--jq", ".[].name"])
    existing = set(proc.stdout.splitlines())

    for domain in cfg["domains"]:
        name = domain["label"]
        if name in existing:
            print(f"标签已存在: {name}")
            continue
        proc = gh([
            "api", "-X", "POST", f"repos/{repo}/labels",
            "-f", f"name={name}",
            "-f", f"color={domain.get('color', 'EDEDED')}",
            "-f", f"description=故障域: {domain['name']}",
        ], check=False)
        if proc.returncode == 0:
            print(f"已创建标签: {name}")
        elif "already_exists" in (proc.stderr or ""):
            print(f"标签已存在: {name}")
        else:
            raise RuntimeError(f"创建标签 {name} 失败:\n{proc.stderr.strip()}")


def fetch_issues(repo, state):
    proc = gh([
        "issue", "list", "-R", repo, "--state", state, "--limit", "1000",
        "--json", "number,title,body,createdAt,state,assignees,labels",
    ])
    return json.loads(proc.stdout)


def main():
    ap = argparse.ArgumentParser(description="按故障域批量打标 + assign（默认 dry-run）")
    ap.add_argument("--repo", default=DEFAULT_REPO)
    ap.add_argument("--state", default="open", choices=["open", "closed", "all"])
    ap.add_argument("--include-assigned", action="store_true",
                    help="已有 assignee 的也处理（默认跳过）")
    ap.add_argument("--apply", action="store_true", help="实际写入")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--sleep", type=float, default=1.0)
    ap.add_argument("--out", help="预览写入 TSV")
    ap.add_argument("--setup-labels", action="store_true")
    args = ap.parse_args()

    cfg = load_config()
    if args.setup_labels:
        ensure_labels(args.repo, cfg)
        return

    issues = fetch_issues(args.repo, args.state)
    issues.sort(key=lambda i: i["number"], reverse=True)

    rows, skipped_assigned, skipped_meta = [], 0, 0
    for issue in issues:
        if not args.include_assigned and issue.get("assignees"):
            skipped_assigned += 1
            continue
        result = classify(issue, cfg)
        if result["skip"]:
            skipped_meta += 1
            continue
        rows.append(result)
        if args.limit and len(rows) >= args.limit:
            break

    # 统计
    by_owner, by_domain = {}, {}
    for r in rows:
        by_owner[r["owner"]] = by_owner.get(r["owner"], 0) + 1
        by_domain[r["domain_name"]] = by_domain.get(r["domain_name"], 0) + 1

    print(f"仓库 {args.repo} | state={args.state} | 候选 {len(rows)} 条 | "
          f"跳过：已有责任人 {skipped_assigned}，meta {skipped_meta}")
    print("按负责人：" + "，".join(f"{k} {v}" for k, v in sorted(by_owner.items())))
    print("按故障域：" + "，".join(f"{k} {v}" for k, v in sorted(by_domain.items(), key=lambda kv: -kv[1])))
    print()
    print(f"{'#':>5}  {'故障域':<16} {'得分':>5} {'负责人':<18} 标题")
    for r in rows:
        print(f"{r['number']:>5}  {r['domain_name']:<16} {r['score']:>5} "
              f"{r['owner']:<18} {r['title'][:48]}")

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write("number\tstate\tcreatedAt\tdomain\tscore\tlabel\towner\tcurrentAssignees\ttitle\n")
            for r in rows:
                issue = next(i for i in issues if i["number"] == r["number"])
                assigned = " ".join(a["login"] for a in issue.get("assignees", []))
                f.write(f"{r['number']}\t{issue['state']}\t{issue['createdAt'][:10]}\t"
                        f"{r['domain']}\t{r['score']}\t{r['label']}\t{r['owner']}\t"
                        f"{assigned}\t{r['title'].replace(chr(9), ' ')}\n")
        print(f"\n预览已写入 {args.out}")

    if not args.apply:
        print("\n[dry-run] 未改动 GitHub。确认无误后加 --apply 执行。")
        return

    ok, fail = 0, []
    for idx, r in enumerate(rows, 1):
        proc = gh([
            "issue", "edit", str(r["number"]), "-R", args.repo,
            "--add-label", r["label"],
            "--add-assignee", r["owner"],
        ], check=False)
        if proc.returncode == 0:
            ok += 1
        else:
            fail.append((r["number"], proc.stderr.strip().splitlines()[-1] if proc.stderr else "unknown"))
        print(f"[{idx}/{len(rows)}] #{r['number']} -> {r['domain_name']} / {r['owner']}"
              f"{' OK' if proc.returncode == 0 else ' FAIL'}")
        if idx < len(rows):
            time.sleep(args.sleep)

    print(f"\n完成：成功 {ok}，失败 {len(fail)}")
    for number, err in fail:
        print(f"  #{number}: {err}")
    sys.exit(1 if fail else 0)


if __name__ == "__main__":
    main()