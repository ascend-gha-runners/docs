#!/usr/bin/env python3
"""Unit tests for cluster map / problem labels / cluster resource generators."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gcm = _load("gcm", HERE / "generate_cluster_map.py")
ucr = _load("ucr", REPO_ROOT / "scripts/cluster-resources/update_cluster_resources.py")


def test_model_matches_ignores_auxiliary_selector_keys():
    model = {"labels": {"node.kubernetes.io/npu.chip.name": "Ascend910"}}
    assert gcm._model_matches(model, {
        "node.kubernetes.io/npu.chip.name": ["Ascend910"],
        "pool": ["exclusive"],
        "workerselector": ["dls-worker-node"],
    })
    assert not gcm._model_matches(model, {"node.kubernetes.io/npu.chip.name": ["910B3"]})


def test_default_release_name_and_profile_model_on_direct_pool(tmp_path, monkeypatch):
    rv = tmp_path / "argocd/runner-values"
    rv.mkdir(parents=True)
    (rv / "gy001--nv-action--vllm-benchmarks.yaml").write_text(
        'org: nv-action\nrepo: vllm-benchmarks\nnamespace: nv-action\n'
        'cluster: gy-001\nclusterLabel: gy001\nlabelPrefix: linux-aarch64-a2b1\n'
        'baseProfile: prof-a2b1\ngithubConfigUrl: https://github.com/nv-action/vllm-benchmarks\n'
        'tiers:\n  "1": {npu: 1, omitScaleSetLabels: true}\n', encoding="utf-8")
    pdir = tmp_path / "manifests/runner-onboarding/repo-chart/files"
    pdir.mkdir(parents=True)
    (pdir / "values-prof-a2b1.yaml").write_text(
        "runner:\n  npuResourceModel: ascend-1980\n  npuResourceName: huawei.com/ascend-1980\n", encoding="utf-8")
    monkeypatch.setattr(gcm, "DEPLOYMENT_DIR", str(tmp_path))
    gcm._PROFILE_RUNNER_CACHE.clear()
    gcm._PROFILE_MAX_CACHE.clear()
    cluster = {"name": "gy-001", "models": [
        {"name": "310P", "short": "310P3", "nodes": 1, "cards_per_node": 4, "labels": {"node.kubernetes.io/npu.chip.name": "310P3"}},
        {"name": "910B1", "short": "910B1", "nodes": 4, "cards_per_node": 6, "labels": {"node.kubernetes.io/npu.chip.name": "910B1"}},
        {"name": "910B4", "short": "910B4", "nodes": 6, "cards_per_node": 8, "labels": {"node.kubernetes.io/npu.chip.name": "910B4"}},
    ]}
    projects = gcm.scan_projects({"gy-001": cluster}, {"gy-001": "gy-001"}, {}, {})
    rs = projects["nv-action/vllm-benchmarks"]
    assert len(rs) == 1
    r = rs[0]
    assert r["runner_dir"] == "linux-aarch64-a2b1-1"
    assert r["scale_labels"] == ["linux-aarch64-a2b1-1"]
    assert r["npu_model"] == "ascend-1980"  # merged profile npuResourceModel fallback
    assert gcm._machine_bucket(r) != "cpu"
    assert [m["short"] for m in r["targets"][0]["models"]] == ["910B1"]
    groups = gcm._group_runners(rs)
    assert groups[0]["labels_attr"] == "linux-aarch64-a2b1-1"
    assert groups[0]["first_label"] == "linux-aarch64-a2b1-1"


def test_cluster_zero_max_honors_profile_and_tier_override():
    assert gcm._is_zero_max({"npu": 1}, profile_max=0) is True
    assert gcm._is_zero_max({"npu": 1, "scaleSetValues": {"maxRunners": 4}}, profile_max=0) is False


def test_machine_bucket_never_calls_npu_tier_cpu():
    assert gcm._machine_bucket({"npu_count": "2", "npu_model": "-", "runner_dir": "a3-test-2"}) != "cpu"


def test_mini_yaml_unquotes_block_and_flow_keys_consistently():
    parsed = gcm.mini_yaml_load(
        'tiers:\n  "0": {npu: 0}\ntierExtraLabels:\n  "0": ["linux-a5-0"]\n'
    )
    assert list(parsed["tiers"]) == ["0"]
    assert list(parsed["tierExtraLabels"]) == ["0"]
    assert gcm._effective_scale_labels({"labelPrefix": "p"}, "0", parsed["tiers"]["0"]) == ["p-0"]


def test_effective_scale_labels_matches_repo_chart_formula():
    data = {
        "labelPrefix": "linux-aarch64-a5-wlcb002",
        "clusterLabel": "wlcb002",
        "sharedLabelPrefix": "linux-aarch64-a5",
        "extraLabelPrefixes": ["linux-a5", "linux-a5-wlcb"],
        "extraLabels": ["sh-001"],
        "tierExtraLabels": {"0": ["linux-aarch64-nightly-a5-0"]},
    }
    got = gcm._effective_scale_labels(data, "0", {"npu": 0})
    assert got == [
        "linux-aarch64-a5-wlcb002-0",
        "linux-aarch64-a5-0",
        "linux-a5-0",
        "linux-a5-wlcb-0",
        "wlcb002",
        "sh-001",
        "linux-aarch64-nightly-a5-0",
    ]
    assert gcm._effective_scale_labels(data, "0", {"scaleSetLabels": ["custom"]} ) == ["custom"]
    assert gcm._effective_scale_labels(data, "0", {"omitScaleSetLabels": True}) == []


def test_group_labels_and_org_rendering(tmp_path):
    runners = [{
        "runner_dir": "linux-aarch64-a3-2-sh-002",
        "labels": ["linux-aarch64-a3-2", "linux-aarch64-a3"],
        "scale_labels": ["linux-aarch64-a3-2", "sh-002", "linux-aarch64-a3"],
        "npu_count": "2",
        "npu_model": "Ascend910",
        "repo_full": "acme/proj",
        "namespace": "ns",
        "project_ns": "ns",
        "federated": False,
        "is_org_pool": False,
        "targets": [{"cluster": "sh-002", "models": [{"short": "910C 800I", "name": "A3", "nodes": 1, "cards_per_node": 8}], "cpu": False}],
    }]
    groups = gcm._group_runners(runners)
    assert set(groups[0]["labels_attr"].split("|")) == {
        "linux-aarch64-a3-2", "sh-002", "linux-aarch64-a3"
    }
    md = gcm.render_cluster_md({
        "acme/proj": runners,
        "org:acme": [{**runners[0], "is_org_pool": True, "repo_full": ""}],
    }, [])
    assert 'href="https://github.com/org:acme"' not in md
    assert 'project-name-text">org:acme</span>' in md
    assert 'data-label="linux-aarch64-a3"' in md  # shortest scaleSetLabel
    legacy = gcm.render_legacy_cluster_md({
        "acme/proj": runners,
        "org:acme": [{**runners[0], "is_org_pool": True, "repo_full": ""}],
    }, [])
    assert '<span class="stat-num">2</span>\n    <span class="stat-label">Projects</span>' in legacy

    import importlib.util as iu
    spec = iu.spec_from_file_location("upl", REPO_ROOT / "scripts/problem-labels/update_problem_labels.py")
    upl = iu.module_from_spec(spec)
    spec.loader.exec_module(upl)
    p = tmp_path / "Cluster.md"
    p.write_text(md, encoding="utf-8")
    repos, label_clusters = upl.load_label_map(str(p))
    assert repos["org:acme"] == ["linux-aarch64-a3", "linux-aarch64-a3-2", "sh-002"]
    assert label_clusters["sh-002"] == ["sh-002"]
    assert upl.DEFAULT_CLUSTER_MD.endswith("Cluster-runner-map.md")


def test_problem_label_tools_default_to_runner_map_and_refuse_empty(tmp_path):
    upl = _load("upl", REPO_ROOT / "scripts/problem-labels/update_problem_labels.py")
    exp = _load("exp", REPO_ROOT / "scripts/export-problem-issues/export_problems.py")
    assert exp.DEFAULT_CLUSTER_MD.endswith("Cluster-runner-map.md")
    runner_map = """
<div class="project-row"><span class="project-name-text">acme/proj</span>
<div class="runner-row" data-label="linux-aarch64-a3-2" data-labels="linux-aarch64-a3-2|gy-004" data-clusters="gy-004"></div>
</div>
"""
    src = tmp_path / "Cluster-runner-map.md"
    src.write_text(runner_map, encoding="utf-8")
    assert exp.load_label_map(str(src)) == upl.load_label_map(str(src))
    assert exp.load_label_map(str(src))[1] == {
        "linux-aarch64-a3-2": ["gy-004"], "gy-004": ["gy-004"]
    }
    legacy = tmp_path / "legacy.md"
    legacy.write_text('<div class="cluster-card" data-name="old"></div>', encoding="utf-8")
    out = tmp_path / "labels.json"
    out.write_text("sentinel", encoding="utf-8")
    try:
        exp.update_label_map(str(legacy), str(out))
    except SystemExit:
        pass
    else:
        raise AssertionError("empty legacy input must refuse to overwrite label map")
    assert out.read_text(encoding="utf-8") == "sentinel"


def _mini_inventory():
    return {
        "clusters": {
            "c1": {
                "910B3": {"machines": 2, "cards": 16},
                "Ascend910": {
                    "machines": 1,
                    "cards": 16,
                    "breakdown": [{"variant": "800I", "label": "800I", "machines": 1, "cards": 16}],
                },
                "310P3": {"machines": 1, "cards": 8},
            }
        }
    }


def test_cluster_resources_org_and_units():
    feds = {
        "a2-1980": {
            "name": "a2-1980",
            "members": [{"name": "c1"}],
            "scaleSets": [{"name": "rs-fed", "namespace": "arc-fedsched-a2"}],
        }
    }
    runner_values = [(Path("a.yaml"), {
        "namespace": "arc-fedsched-a2",
        "org": "acme",
        "repo": "repo",
        "githubConfigUrl": "https://github.com/acme/repo",
        "tiers": {"t": {"releaseName": "rs-fed", "scaleSetLabels": ["lab-fed"]}},
    }), (Path("b.yaml"), {
        "namespace": "arc-fedsched-a2",
        "org": "ascend-gha-runners",
        "repo": "org",
        "githubConfigUrl": "https://github.com/ascend-gha-runners/",
        "tiers": {"o": {"releaseName": "rs-fed", "scaleSetLabels": ["lab-org"]}},
    })]
    repos, used, orgs = ucr.build_mapping(Path("/nonexistent"), _mini_inventory(), feds, runner_values)
    assert set(repos) == {"acme/repo"}
    assert set(orgs) == {"ascend-gha-runners"}
    assert orgs["ascend-gha-runners"]["labels"] == ["lab-org"]

    ov = ucr.build_overview(_mini_inventory(), used)
    # 16 910B3 units = 16 physical cards, 16 sched units, 0 dies;
    # 16 Ascend910 units = 8 physical cards, 16 sched units, 16 dies;
    # 8 310P3 units = 4 physical cards, 8 sched units, die unconfirmed (not counted).
    assert ov["total_physical_cards"] == 28
    assert ov["total_scheduling_units"] == 40
    assert ov["total_dies"] == 16
