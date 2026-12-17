#!/usr/bin/env python3
"""按故障域给 issue 分类，并计算负责人（用于自动打标 + assign）。

用法:
    # 本地调试：对一份 issue 列表 JSON 分类（gh issue list --json ... 的产物）
    python3 classify_issue.py --issues issues.json --format table
    python3 classify_issue.py --issues issues.json --format json

    # 打印各故障域得分，便于调规则
    python3 classify_issue.py --issues issues.json --explain --limit 5

    # GitHub Actions：直接读 issue 事件
    python3 classify_issue.py --event "$GITHUB_EVENT_PATH" --format github >> "$GITHUB_OUTPUT"

规则:
    - 标题命中 skip_title_regex（周报指标 / 自助解决 / 兜底打标验证）→ 不分配。
    - 标题含「问题汇总」→ 周期汇总域，按星期轮转。
    - 其余按正文关键词加权打分；最高分低于 min_score 或与第二名差距小于
      min_margin 时归为「未分类/其他」，仍按星期轮转，但打 domain:unknown 标签，
      留给人工复核。
    - 没有固定负责人的故障域按 issue 创建时间（UTC+8）星期几轮转：
      周一至周三 KadenZhang3321，周四至周五 Longwt123，周六周日按周一处理。

负责人与阈值配置在 owners.json，本文件只放分类规则。
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CONFIG = os.path.join(HERE, "owners.json")

# (故障域 key, [(正则, 权重), ...])
# 权重：3 以上 = 该领域专有信号；1-2 = 弱信号。同一正则重复出现最多计 4 次。
RULES = [
    ("deps-cache-code", [
        (r"git-cdn", 6), (r"git cdn", 6), (r"gitcode", 4), (r"checkout", 5),
        (r"submodule", 4), (r"子模块", 4), (r"squid", 5), (r"nginx-pypi", 5),
        (r"pypi", 4), (r"(?<![a-z0-9])pip(?![a-z0-9])", 3), (r"(?<![a-z0-9])uv(?![a-z0-9])", 2), (r"wheel", 4),
        (r"yum", 3), (r"crates", 4), (r"rsproxy", 4), (r"repo\.huawei", 4),
        (r"包索引", 5), (r"依赖缓存", 5), (r"模型缓存", 5), (r"缓存", 2),
        (r"数据集", 3), (r"modelscope", 3), (r"codeart", 3), (r"索引页", 4),
        (r"哈希校验", 4), (r"安装依赖", 4), (r"依赖冲突", 4), (r"依赖", 2),
        (r"下载失败", 3), (r"拉取失败", 2), (r"no module named", 6),
        (r"modulenotfounderror", 6), (r"找不到头文件", 4), (r"包安装", 4),
        (r"安装失败", 4), (r"set up job", 4), (r"编译", 1), (r"nginx", 4),
        (r"缓存模型", 5), (r"找不到权重", 5), (r"依赖下载", 4), (r"clone", 2),
    ]),
    ("image-build", [
        (r"buildkit", 6), (r"buildctl", 6), (r"镜像构建", 5), (r"构建镜像", 5),
        (r"镜像拉取", 5), (r"imagepull", 5), (r"errpull", 4), (r"(?<![a-z0-9])swr(?![a-z0-9])", 4),
        (r"镜像仓", 4), (r"镜像上传", 4), (r"x509", 4), (r"证书过期", 4),
        (r"构建缓存", 5), (r"parent snapshot", 5), (r"bisheng", 3),
        (r"docker", 3), (r"harbor", 3), (r"quay", 3), (r"ghcr", 3),
        (r"镜像", 2), (r"构建", 2), (r"(?<![a-z0-9])413(?![a-z0-9])", 2), (r"上传失败", 2),
    ]),
    ("scheduling", [
        (r"排队", 5), (r"pending", 4), (r"queued", 5),
        (r"waiting for a runner", 6), (r"等待超时", 4), (r"调度失败", 5),
        (r"failedscheduling", 5), (r"outofcpu", 5), (r"扩容", 4), (r"缩容", 4),
        (r"karpenter", 4), (r"drift", 3), (r"抢占", 4), (r"fifo", 5),
        (r"停派", 5), (r"放行", 3), (r"找不到资源", 4), (r"资源不足", 4),
        (r"leaderworkerset", 4), (r"卡数", 4), (r"亲和", 3), (r"affinity", 3),
        (r"资源预留", 4), (r"调度", 3), (r"驱逐", 3), (r"资源池", 3),
        (r"共池", 4), (r"不够", 1),
    ]),
    ("container-init", [
        (r"initialize containers", 6), (r"初始化容器", 6),
        (r"containercreating", 6), (r"poststart", 6), (r"failedmount", 5),
        (r"novolume", 6), (r"no volumes", 6), (r"podinitializing", 4),
        (r"eacces", 4), (r"hostpath", 4), (r"container hook", 6),
        (r"启动即死", 5), (r"init container", 5),
        (r"automountserviceaccounttoken", 4), (r"exit code 137", 4), (r"workflow pod.*初始化", 6),
        (r"pod.*初始化", 4), (r"初始化.*失败", 4), (r"挂载", 3), (r"拉起", 3),
    ]),
    ("npu-driver", [
        (r"npu-smi", 6), (r"dcmi", 6), (r"hccl", 6), (r"掉卡", 6),
        (r"aicore", 6), (r"transdata", 6), (r"507014", 5), (r"507035", 5),
        (r"507001", 5), (r"驱动", 4), (r"固件", 4), (r"(?<![a-z0-9])hdk(?![a-z0-9])", 4),
        (r"hccn", 5), (r"roce", 4), (r"显存", 4), (r"device plugin", 4),
        (r"/dev/shm", 5), (r"(?<![a-z0-9])npu(?![a-z0-9])", 3), (r"卡死", 3), (r"通信超时", 5),
        (r"拓扑", 4), (r"device is used", 5), (r"算子", 3), (r"mooncake", 3),
        (r"driver version", 5), (r"驱动版本", 5), (r"console log level", 4),
        (r"pin_memory", 3), (r"host out of memory", 2),
    ]),
    ("control-plane", [
        (r"listener", 7), (r"apiserver", 6), (r"webhook", 6),
        (r"fedsched", 7), (r"联邦", 5), (r"liqo", 5), (r"karmada", 5),
        (r"ephemeralrunner", 5), (r"假死", 5), (r"断连", 4), (r"停摆", 4),
        (r"dispatcher", 5), (r"broker", 4), (r"scale set", 4),
        (r"scale-set", 4), (r"(?<![a-z0-9])arc(?![a-z0-9])", 3), (r"arc-", 3), (r"时钟", 4),
        (r"注册到仓库", 5), (r"kubeconfig", 4), (r"最低版本", 4), (r"arc版本", 6), (r"归因", 3),
        (r"归档歧义", 5),
    ]),
    ("storage", [
        (r"共享盘", 6), (r"(?<![a-z0-9])nfs(?![a-z0-9])", 6), (r"(?<![a-z0-9])pvc(?![a-z0-9])", 5), (r"(?<![a-z0-9])sfs(?![a-z0-9])", 5),
        (r"enolck", 6), (r"filebaton", 6), (r"lockd", 5), (r"(?<![a-z0-9])nlm(?![a-z0-9])", 5),
        (r"ephemeral-storage", 5), (r"临时存储", 5), (r"磁盘", 4),
        (r"空间不足", 4), (r"锁文件", 5), (r"配额", 4), (r"可写层", 4),
        (r"disk quota", 4),
    ]),
    ("network", [
        (r"带宽", 6), (r"白名单", 6), (r"出口", 5), (r"(?<![a-z0-9])obs(?![a-z0-9])", 4),
        (r"(?<![a-z0-9])dns(?![a-z0-9])", 4), (r"代理", 3), (r"(?<![a-z0-9])504(?![a-z0-9])", 4), (r"(?<![a-z0-9])429(?![a-z0-9])", 4),
        (r"(?<![a-z0-9])401(?![a-z0-9])", 3), (r"断流", 5), (r"限速", 4), (r"(?<![a-z0-9])cdn(?![a-z0-9])", 3),
        (r"read timeout", 4), (r"网络", 3), (r"超时", 2), (r"访问.*失败", 3),
    ]),
]

SKIP_REASON = "标题命中 skip 规则（周报指标 / 自助解决 / 验证单），不分配"


def load_config(path=DEFAULT_CONFIG):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def domain_by_key(cfg, key):
    for d in cfg["domains"]:
        if d["key"] == key:
            return d
    raise KeyError(f"owners.json 缺少故障域: {key}")


def weekday_owner(created_at, cfg):
    """按 issue 创建时间（UTC+8）星期几取负责人；缺失时间按当天算。"""
    offset = cfg.get("timezone_offset_hours", 8)
    try:
        dt = datetime.fromisoformat(created_at.replace("Z", "+00:00"))
    except (ValueError, AttributeError):
        dt = datetime.now(timezone.utc)
    local = dt.astimezone(timezone.utc) + timedelta(hours=offset)
    return cfg["weekday_owners"][str(local.weekday())]


def score_domains(text):
    text = text.lower()
    scores = {}
    for key, rules in RULES:
        total = 0
        for pattern, weight in rules:
            hits = len(re.findall(pattern, text))
            if hits:
                total += weight * min(hits, 4)
        scores[key] = total
    return scores


def classify(issue, cfg):
    """返回 {domain, label, owner, score, margin, low_confidence, skip}。"""
    title = issue.get("title") or ""
    body = issue.get("body") or ""
    number = issue.get("number")
    created_at = issue.get("createdAt") or ""

    for pattern in cfg["skip_title_regex"]:
        if re.search(pattern, title):
            return {
                "number": number, "title": title, "skip": True,
                "reason": SKIP_REASON, "domain": None, "label": None,
                "owner": None, "score": 0, "margin": 0,
                "low_confidence": False,
            }

    if "问题汇总" in title:
        domain = domain_by_key(cfg, "summary")
        owner = domain.get("owner") or weekday_owner(created_at, cfg)
        return {
            "number": number, "title": title, "skip": False,
            "reason": "周期汇总单", "domain": domain["key"],
            "domain_name": domain["name"], "label": domain["label"],
            "owner": owner, "score": 999, "margin": 999,
            "low_confidence": False,
        }

    # 标题是人工写的摘要，信号比正文可靠：标题能明确判域就直接用标题；
    # 标题看不出（如「XX 的 PR 出现问题」）再用「标题×2 + 正文」兜底。
    title_scores = score_domains(title)
    ranked_title = sorted(title_scores.items(), key=lambda kv: kv[1], reverse=True)
    title_top, title_score = ranked_title[0]
    title_margin = title_score - ranked_title[1][1]

    if (title_score >= cfg.get("min_score_title", cfg["min_score"])
            and title_margin >= cfg.get("min_margin_title", 2)):
        scores = title_scores
        source = "标题"
        threshold = cfg.get("min_score_title", cfg["min_score"])
        min_margin = cfg.get("min_margin_title", cfg["min_margin"])
    else:
        body_scores = score_domains(body)
        scores = {k: title_scores[k] * 2 + body_scores[k] for k in title_scores}
        source = "标题×2+正文"
        threshold = cfg["min_score"]
        min_margin = cfg["min_margin"]

    ranked = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
    top_key, top_score = ranked[0]
    second_score = ranked[1][1]
    margin = top_score - second_score

    low = top_score < threshold or margin < min_margin
    if low:
        domain = domain_by_key(cfg, "unknown")
        reason = f"低置信（{source}: {top_key}={top_score}, margin={margin}）"
    else:
        domain = domain_by_key(cfg, top_key)
        reason = f"关键词命中（{source}: {top_key}={top_score}, margin={margin}）"

    owner = domain.get("owner") or weekday_owner(created_at, cfg)
    return {
        "number": number, "title": title, "skip": False, "reason": reason,
        "domain": domain["key"], "domain_name": domain["name"],
        "label": domain["label"], "owner": owner, "score": top_score,
        "margin": margin, "low_confidence": low,
    }


def format_table(results):
    print(f"{'#':>5}  {'故障域':<16} {'得分':>5} {'负责人':<18} 标题")
    for r in results:
        if r["skip"]:
            print(f"{r['number']:>5}  {'[跳过]':<16} {'':>5} {'':<18} {r['title'][:50]}")
            continue
        print(f"{r['number']:>5}  {r['domain_name']:<16} {r['score']:>5} "
              f"{r['owner']:<18} {r['title'][:50]}")


def main():
    ap = argparse.ArgumentParser(description="按故障域分类 issue 并计算负责人")
    src = ap.add_mutually_exclusive_group()
    src.add_argument("--issues", help="issue 列表 JSON 文件（gh issue list --json 的产物）")
    src.add_argument("--event", help="GitHub issue 事件 JSON（默认读 GITHUB_EVENT_PATH）")
    ap.add_argument("--config", default=DEFAULT_CONFIG, help="owners.json 路径")
    ap.add_argument("--format", default="table", choices=["table", "json", "github"],
                    help="输出格式：table / json / github（写 $GITHUB_OUTPUT）")
    ap.add_argument("--explain", action="store_true", help="打印各故障域得分")
    ap.add_argument("--limit", type=int, default=0, help="只处理前 N 条（调试用）")
    args = ap.parse_args()

    cfg = load_config(args.config)

    if args.event or (not args.issues and os.environ.get("GITHUB_EVENT_PATH")):
        path = args.event or os.environ["GITHUB_EVENT_PATH"]
        with open(path, encoding="utf-8") as f:
            event = json.load(f)
        issues = [event["issue"]]
    else:
        with open(args.issues, encoding="utf-8") as f:
            issues = json.load(f)

    if args.limit:
        issues = issues[:args.limit]

    results = [classify(i, cfg) for i in issues]

    if args.explain:
        for issue in issues:
            s = score_domains(f"{issue.get('title','')} {issue.get('body','')}")
            top = sorted(s.items(), key=lambda kv: kv[1], reverse=True)[:4]
            print(f"#{issue.get('number')} {issue.get('title','')[:60]}")
            print("    " + ", ".join(f"{k}={v}" for k, v in top))
        return

    if args.format == "json":
        print(json.dumps(results, ensure_ascii=False, indent=1))
    elif args.format == "github":
        r = results[0]
        print(f"skip={'true' if r['skip'] else 'false'}")
        if not r["skip"]:
            print(f"label={r['label']}")
            print(f"owner={r['owner']}")
            print(f"domain={r['domain']}")
    else:
        format_table(results)


if __name__ == "__main__":
    main()