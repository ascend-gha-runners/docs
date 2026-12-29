#!/usr/bin/env python3
"""Refresh the physical NPU inventory snapshot from Karmada member clusters.

Runs kubectl against member clusters through the Karmada control-plane proxy.
Requires a kubeconfig for the Karmada CP (path via --kubeconfig or
KARMADA_CP_KUBECONFIG) and kubectl on PATH (or --kubectl).

Writes scripts/cluster-resources/inventory.json with per-cluster machine/card
counts. Liqo virtual nodes and control-plane nodes are excluded.
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile
from collections import defaultdict
from datetime import datetime, timedelta, timezone

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: pip install pyyaml")

CST = timezone(timedelta(hours=8))

CLUSTER_ORDER = [
    "ascend-hk-001",
    "wlcb-001",
    "gy-001",
    "openmerlin-guiyang-006",
    "karc",
    "cn12-001",
    "aiframework",
    "mind-third-ci",
    "openmerlin-guiyang-004",
    "openmerlin-guiyang-005",
    "sh-002",
    "wlcb-002",
    "openmerlin-guiyang-003",
]
RETIRED_CLUSTERS = {"sh-001"}
CLUSTER_ARCH = {
    "sh-002": "amd64",
    "wlcb-002": "arm64",
}


def run_kubectl(kubectl, kubeconfig, args, timeout=45):
    env = dict(os.environ)
    env["KUBECONFIG"] = kubeconfig
    env.pop("HTTPS_PROXY", None)
    env.pop("HTTP_PROXY", None)
    env.pop("https_proxy", None)
    env.pop("http_proxy", None)
    cmd = [kubectl, "--kubeconfig", kubeconfig, "--request-timeout=20s"] + args
    return subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        env=env,
    )


def kubeconfig_single(doc, name, server, user_ref):
    cluster = dict(doc["clusters"][0]["cluster"])
    cluster["server"] = server
    users = {u.get("name"): u for u in doc.get("users", [])}
    user = dict(users.get(user_ref, doc.get("users", [{}])[0]).get("user", {}))
    return {
        "apiVersion": "v1",
        "kind": "Config",
        "clusters": [{"name": name, "cluster": cluster}],
        "contexts": [{"name": name, "context": {"cluster": name, "user": "karmada"}}],
        "current-context": name,
        "users": [{"name": "karmada", "user": user}],
    }


def node_cards(allocatable):
    for key in (
        "huawei.com/ascend-1980",
        "huawei.com/npu",
        "huawei.com/ascend-310",
        "huawei.com/Ascend910",
    ):
        try:
            value = int(allocatable.get(key) or 0)
        except (TypeError, ValueError):
            value = 0
        if value > 0:
            return value
    return 0


def scan_cluster(kubectl, kubeconfig):
    proc = run_kubectl(kubectl, kubeconfig, ["get", "nodes", "-o", "json"])
    if proc.returncode != 0:
        msg = (proc.stderr or proc.stdout or "").strip().splitlines()
        raise RuntimeError(msg[-1][:200] if msg else f"kubectl exited {proc.returncode}")
    counts = defaultdict(lambda: {"machines": 0, "cards": 0})
    for node in json.loads(proc.stdout).get("items", []):
        meta = node.get("metadata", {}) or {}
        labels = meta.get("labels", {}) or {}
        if (
            labels.get("liqo.io/type")
            or labels.get("virtual-kubelet.io/provider-cluster-id")
            or labels.get("node-role.kubernetes.io/control-plane") is not None
            or labels.get("node-role.kubernetes.io/master") is not None
        ):
            continue
        status = node.get("status", {}) or {}
        cards = node_cards(status.get("allocatable") or {})
        chip = labels.get("node.kubernetes.io/npu.chip.name")
        if not chip and cards == 0:
            continue
        chip = chip or labels.get("accelerator/huawei-npu") or "unknown"
        counts[chip]["machines"] += 1
        counts[chip]["cards"] += cards
    return {chip: counts[chip] for chip in sorted(counts)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--kubeconfig",
        default=os.environ.get("KARMADA_CP_KUBECONFIG", ""),
        help="Karmada control-plane kubeconfig (or set KARMADA_CP_KUBECONFIG)",
    )
    parser.add_argument("--kubectl", default="kubectl")
    parser.add_argument(
        "--output",
        default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "inventory.json"),
    )
    args = parser.parse_args()
    if not args.kubeconfig or not os.path.exists(args.kubeconfig):
        sys.exit("Karmada CP kubeconfig not found; pass --kubeconfig or set KARMADA_CP_KUBECONFIG")

    with open(args.kubeconfig, encoding="utf-8") as fh:
        cp_doc = yaml.safe_load(fh)
    cp_cluster = cp_doc["clusters"][0]["cluster"]
    cp_server = cp_cluster["server"].rstrip("/")
    cp_user_name = cp_doc.get("current-context")
    ctxs = {c.get("name"): c.get("context", {}) for c in cp_doc.get("contexts", [])}
    user_ref = (ctxs.get(cp_user_name) or {}).get("user") or cp_doc["users"][0]["name"]

    members = {}
    with tempfile.TemporaryDirectory(prefix="karmada-proxy-") as tmpdir:
        proc = run_kubectl(args.kubectl, args.kubeconfig, ["get", "clusters", "-o", "json"])
        if proc.returncode != 0:
            msg = (proc.stderr or proc.stdout or "").strip().splitlines()
            sys.exit("failed to list Karmada clusters: " + (msg[-1] if msg else str(proc.returncode)))
        for item in json.loads(proc.stdout).get("items", []):
            name = (item.get("metadata") or {}).get("name")
            if name and name not in RETIRED_CLUSTERS:
                members[name] = item

        clusters = {}
        names = [n for n in CLUSTER_ORDER if n in members] + sorted(n for n in members if n not in CLUSTER_ORDER)
        for name in names:
            proxy_server = f"{cp_server}/apis/cluster.karmada.io/v1alpha1/clusters/{name}/proxy"
            doc = kubeconfig_single(cp_doc, name + "-proxy", proxy_server, user_ref)
            path = os.path.join(tmpdir, name + ".yaml")
            with open(path, "w", encoding="utf-8") as fh:
                yaml.safe_dump(doc, fh)
            try:
                counts = scan_cluster(args.kubectl, path)
            except Exception as exc:
                print(f"WARN {name}: {exc}", file=sys.stderr)
                continue
            if counts:
                clusters[name] = counts
                summary = ", ".join(
                    f"{chip} {v['machines']}x{v['cards']}" for chip, v in counts.items()
                )
                print(f"{name}: {summary}")

    if not clusters:
        sys.exit("no cluster inventory collected; refusing to overwrite snapshot")

    existing = {}
    if os.path.exists(args.output):
        try:
            with open(args.output, encoding="utf-8") as fh:
                existing = json.load(fh)
        except Exception:
            existing = {}
    for cluster, chips in clusters.items():
        old_chips = (existing.get("clusters") or {}).get(cluster) or {}
        for chip, rec in chips.items():
            bd = (old_chips.get(chip) or {}).get("breakdown")
            if not bd:
                continue
            if sum(int(p.get("machines") or 0) for p in bd) == rec["machines"] and \
                    sum(int(p.get("cards") or 0) for p in bd) == rec["cards"]:
                rec["breakdown"] = bd

    out = {
        "generated_at": datetime.now(CST).strftime("%Y-%m-%d"),
        "cluster_arch": {c: a for c, a in CLUSTER_ARCH.items() if c in clusters},
        "clusters": clusters,
    }
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    with open(args.output, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print(f"written: {args.output}")


if __name__ == "__main__":
    main()
