#!/usr/bin/env python3
"""Unit tests for deployment_wiring.py and active repo discovery (fixture-based)."""
import re
from pathlib import Path

import yaml

from deployment_wiring import DeploymentIndex, _max_runners_inactive
from discover_new_repos import collect_active_candidates


SH_SCRIPT = Path(__file__).with_name("check_cache_from_logs.sh")


def test_shell_never_emits_infra_cross_without_complete_resolution():
    text = SH_SCRIPT.read_text(encoding="utf-8")
    lines = text.splitlines()
    bad = []
    for i, line in enumerate(lines):
        if 'elif [ "$infra_found" = "found" ]' in line and 'infra_complete' not in line:
            following = "\n".join(lines[i:i + 3])
            if re.search(r'\w+_mark="❌"', following):
                bad.append(line)
        if 'elif [ -n "$agg_counter_buildkit" ]' in line and 'infra_complete' not in line:
            bad.append("unguarded counter branch: " + line)
    assert not bad, f"unconditional ❌ branches remain: {bad}"


def _write(root: Path, rel: str, obj_or_text):
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(obj_or_text, str):
        p.write_text(obj_or_text, encoding="utf-8")
    else:
        p.write_text(yaml.safe_dump(obj_or_text, sort_keys=False), encoding="utf-8")
    return p


def _fixture(root: Path):
    # Application referencing legacy good tier, not shell/retired projects.
    _write(root, "argocd/clusters/c1/apps.yaml", {
        "apiVersion": "argoproj.io/v1alpha1",
        "kind": "Application",
        "metadata": {"name": "legacy-good"},
        "spec": {
            "source": {"path": "projects/acme/good/linux-aarch64-a2-1"},
            "destination": {"name": "c1", "namespace": "good"},
        },
    })
    # Shared job-template family profile (extends chain) + template file.
    _write(root, "manifests/runner-onboarding/repo-chart/files/values-parent.yaml", {
        "runner": {"family": "fam-a", "defaults": {"zero": {"cpu": 4, "memoryGi": 8}}},
    })
    _write(root, "manifests/runner-onboarding/repo-chart/files/values-child.yaml", {
        "extends": "parent",
        "runner": {"defaults": {"zero": {"cpu": 8, "memoryGi": 16}}},
    })
    _write(
        root,
        "manifests/runner-onboarding/job-template-chart/files/podtemplate-fam-a-npu.yaml",
        """apiVersion: v1
kind: PodTemplate
spec:
  containers:
    - name: $job
      args: ["git-cdn-service-RAW-SOURCE-MUST-NOT-BE-GREPPED"]
      env:
        - name: HTTP_PROXY
          value: http://squid-cache.squid.svc.cluster.local:3128
""",
    )
    _write(
        root,
        "manifests/runner-onboarding/job-template-chart/files/podtemplate-fam-a-zero.yaml",
        """apiVersion: v1
kind: PodTemplate
spec:
  containers:
    - name: $job
      lifecycle:
        postStart:
          exec:
            command: ["buildkit-acquire", "--dispatcher", "http://buildkitd-dispatcher.buildkitd:8080"]
""",
    )
    # Fed ConfigMap on disk referenced by releaseName.
    _write(root, "manifests/arc-fedsched/prod-cp-a2/pod-templates/fed-cm-1.yaml", {
        "apiVersion": "v1",
        "kind": "ConfigMap",
        "metadata": {"name": "fed-cm-1", "namespace": "arc-fedsched-a2"},
        "data": {"default.yaml": "spec:\n  containers:\n    - name: $job\n      args: ['git-cdn-service']\n"},
    })
    # Retired tier's ConfigMap contains buildkit, but maxRunners:0 must exclude it.
    _write(root, "manifests/arc-fedsched/prod-cp-a2/pod-templates/retired-cm.yaml", {
        "apiVersion": "v1",
        "kind": "ConfigMap",
        "metadata": {"name": "retired-cm", "namespace": "arc-fedsched-a2"},
        "data": {"default.yaml": "spec:\n  containers:\n    - name: $job\n      args: ['buildkit-acquire']\n"},
    })
    _write(root, "argocd/runner-values/c1--acme--good.yaml", {
        "org": "acme",
        "repo": "good",
        "namespace": "arc-fedsched-a2",
        "labelPrefix": "a2",
        "baseProfile": "child",
        "githubConfigUrl": "https://github.com/acme/good",
        "tiers": {
            "npu": {"npu": 2, "releaseName": "npu", "scaleSetLabels": ["linux-aarch64-a2-2"]},
            "zero": {"npu": 0, "releaseName": "zero", "scaleSetLabels": ["linux-aarch64-a2-0"]},
        },
    })
    _write(root, "argocd/runner-values/fed--acme--fedrepo.yaml", {
        "org": "acme",
        "repo": "fedrepo",
        "namespace": "arc-fedsched-a2",
        "labelPrefix": "a2",
        "jobTemplate": False,
        "configMapNameFromRelease": True,
        "githubConfigUrl": "https://github.com/acme/fedrepo",
        "tiers": {
            "fed-cm-1": {"npu": 1, "releaseName": "fed-cm-1"},
            "retired-cm": {"npu": 1, "releaseName": "retired-cm", "scaleSetValues": {"maxRunners": 0}},
        },
    })
    # Org-only pool must not be discovered as a repository.
    _write(root, "argocd/runner-values/org--ascend-gha-runners--org.yaml", {
        "org": "ascend-gha-runners",
        "repo": "org",
        "namespace": "arc-fedsched-a2",
        "githubConfigUrl": "https://github.com/ascend-gha-runners/",
        "tiers": {"org": {"npu": 2, "releaseName": "org-rs"}},
    })

    # Legacy good values + referenced PodTemplate ConfigMap with Squid only.
    _write(root, "projects/acme/good/linux-aarch64-a2-1/values.yaml", {
        "gha-runner-scale-set": {
            "githubConfigUrl": "https://github.com/acme/good",
            "maxRunners": 10,
            "template": {"spec": {"volumes": [
                {"name": "pod-templates", "configMap": {"name": "legacy-good-cm"}}
            ]}},
        },
    })
    _write(root, "projects/acme/good/config/legacy-good-cm.yaml", {
        "apiVersion": "v1",
        "kind": "ConfigMap",
        "metadata": {"name": "legacy-good-cm", "namespace": "good"},
        "data": {"default.yaml": "spec:\n  containers:\n    - name: $job\n      env:\n        - name: HTTP_PROXY\n          value: http://squid-cache.squid.svc.cluster.local:3128\n"},
    })
    # One-off Job with buildkit-acquire in a config dir must not produce buildkit ✅.
    _write(root, "projects/acme/good/config/install-docker-cli.yaml", {
        "apiVersion": "batch/v1",
        "kind": "Job",
        "metadata": {"name": "install"},
        "spec": {"template": {"spec": {"containers": [{"name": "x", "command": ["buildkit-acquire"]}]}}},
    })

    # Empty shell project dir (no values.yaml) and unreferenced values dir.
    (root / "projects/acme/shell").mkdir(parents=True)
    _write(root, "projects/acme/unreferenced/r1/values.yaml", {
        "gha-runner-scale-set": {"githubConfigUrl": "https://github.com/acme/unreferenced"},
    })

    # other/ is explicitly in scope and uses directory fallback when URL absent.
    _write(root, "argocd/clusters/c1/other-app.yaml", {
        "kind": "Application",
        "metadata": {"name": "other-buildkite"},
        "spec": {"source": {"path": "other/acme/otherrepo/tier"}, "destination": {"name": "c1"}},
    })
    _write(root, "other/acme/otherrepo/tier/values.yaml", {
        "agent-stack-k8s": {"config": {"pod-spec-patch": {"containers": [{"name": "c"}]}}},
    })
    # Cross-project decoy: same CM name in other namespace has BuildKit/git-cdn.
    # Legacy values.yaml omits top-level namespace; Application destination sets it.
    decoys = [
        ("app-clean", "other/acme/clean/tier-a", "clean-ns", "clean-ns",
         "spec:\n  containers:\n    - name: $job\n      env:\n        - name: HTTP_PROXY\n          value: http://squid-cache.squid.svc.cluster.local:3128\n"),
        ("app-decoy", None, "other-ns", "other-ns",
         "spec:\n  containers:\n    - name: $job\n      args: ['buildkit-acquire git-cdn-service']\n"),
        ("app-missing", "projects/acme/missing/tier-b", "missing-ns", "another-ns",
         "spec:\n  containers:\n    - name: $job\n      args: ['buildkit-acquire']\n"),
    ]
    for app_name, rel, ns, cm_ns, body in decoys:
        if rel is not None:
            _write(root, f"argocd/clusters/c1/{app_name}.yaml", {
                "kind": "Application",
                "metadata": {"name": app_name},
                "spec": {
                    "source": {"path": rel, "helm": {"releaseName": app_name}},
                    "destination": {"name": "c1", "namespace": ns},
                },
            })
        _write(root, f"projects/_cms/{cm_ns}/cm.yaml", {
            "apiVersion": "v1", "kind": "ConfigMap",
            "metadata": {"name": "shared-cm-name", "namespace": cm_ns},
            "data": {"default.yaml": body},
        })
    _write(root, "other/acme/clean/tier-a/values.yaml", {
        "gha-runner-scale-set": {
            "githubConfigUrl": "https://github.com/acme/clean",
            "template": {"spec": {"volumes": [
                {"name": "pod-templates", "configMap": {"name": "shared-cm-name"}}
            ]}},
        },
    })
    _write(root, "projects/acme/missing/tier-b/values.yaml", {
        "gha-runner-scale-set": {
            "githubConfigUrl": "https://github.com/acme/missing",
            "template": {"spec": {"volumes": [
                {"name": "pod-templates", "configMap": {"name": "shared-cm-name"}}
            ]}},
        },
    })

    # Active tier whose ConfigMap cannot be resolved -> complete=False.
    _write(root, "argocd/runner-values/c1--acme--partial.yaml", {
        "org": "acme",
        "repo": "partial",
        "namespace": "arc-fedsched-a2",
        "jobTemplate": False,
        "githubConfigUrl": "https://github.com/acme/partial",
        "tiers": {"missing": {"npu": 1, "releaseName": "missing-cm"}},
    })


def _fake_job_render(self, path, data):
    if data.get("repo") != "good":
        return {}
    # Simulated helm-rendered PodTemplates: branch with git-cdn was NOT selected.
    return {
        "a2-npu": ("helm-rendered/npu", "spec:\n  containers:\n    - name: $job\n      env:\n        - name: HTTP_PROXY\n          value: http://squid-cache.squid.svc.cluster.local:3128\n"),
        "a2-zero": ("helm-rendered/zero", "spec:\n  containers:\n    - name: $job\n      args: ['buildkit-acquire']\n"),
    }


def test_wiring_resolves_shared_chart_fed_cm_legacy_and_other(tmp_path, monkeypatch):
    _fixture(tmp_path)
    monkeypatch.setattr(DeploymentIndex, "_render_runner_job_templates", _fake_job_render)
    idx = DeploymentIndex(tmp_path)

    good = idx.scan_repo("acme/good")
    assert good["found"] == "found" and good["complete"] is True
    # Shared npu template gives Squid; shared zero template gives BuildKit;
    # retired-cm and one-off Job must not alter good/fedrepo buildkit.
    assert good["wired"] == {"buildkit": True, "squid": True, "gitcdn": False}  # raw template git-cdn ignored

    fed = idx.scan_repo("acme/fedrepo")
    assert fed["active_tiers"] == 1  # maxRunners:0 tier excluded
    assert fed["complete"] is True
    assert fed["wired"] == {"buildkit": False, "squid": False, "gitcdn": True}

    other = idx.scan_repo("acme/otherrepo")
    assert other["active_tiers"] == 1 and other["complete"] is True

    clean = idx.scan_repo("acme/clean")
    assert clean["found"] == "found" and clean["complete"] is True
    assert clean["wired"] == {"buildkit": False, "squid": True, "gitcdn": False}

    missing = idx.scan_repo("acme/missing")
    assert missing["complete"] is False and missing["found"] == "unknown"

    partial = idx.scan_repo("acme/partial")
    assert partial["found"] == "unknown" and partial["complete"] is False

    assert idx.scan_repo("acme/shell")["found"] == "notfound"
    assert idx.scan_repo("acme/unreferenced")["found"] == "notfound"


def test_helm_render_failure_leaves_tiers_unresolved_and_no_raw_grep(tmp_path, monkeypatch):
    _fixture(tmp_path)
    monkeypatch.setattr(DeploymentIndex, "_render_runner_job_templates", lambda self, p, d: None)
    idx = DeploymentIndex(tmp_path)
    good = idx.scan_repo("acme/good")
    # 2 runner-values tiers unresolved + 1 legacy tier resolved; never use raw template wiring.
    assert (good["active_tiers"], good["resolved_tiers"]) == (3, 1)
    assert good["complete"] is False
    assert good["wired"]["buildkit"] is False and good["wired"]["gitcdn"] is False


def test_render_runner_job_templates_invokes_helm_values(tmp_path, monkeypatch):
    import subprocess as sp
    from deployment_wiring import JOB_TEMPLATE_CHART, REPO_CHART

    _fixture(tmp_path)
    idx = DeploymentIndex.__new__(DeploymentIndex)
    idx.root = tmp_path
    idx._helm_cmd = ["fake-helm"]
    idx._helm_checked = True
    idx.job_render_cache = {}

    child_app = {
        "kind": "Application",
        "spec": {"sources": [{
            "path": JOB_TEMPLATE_CHART,
            "helm": {"releaseName": "rel-1", "values": "profiles: {rendered: true}\n"},
        }]},
    }
    rendered_cm = {
        "kind": "ConfigMap",
        "metadata": {"name": "a2-npu", "namespace": "ns"},
        "data": {"default.yaml": "spec:\n  containers:\n    - name: $job\n      env:\n        - name: HTTP_PROXY\n          value: http://squid-cache.squid.svc.cluster.local:3128\n"},
    }

    def fake_run(cmd, **kw):
        assert cmd[0:2] == ["fake-helm", "template"]
        assert str(tmp_path / REPO_CHART) in cmd or str(tmp_path / JOB_TEMPLATE_CHART) in cmd
        if str(tmp_path / JOB_TEMPLATE_CHART) in cmd:
            vfile = Path(cmd[cmd.index("-f") + 1])
            assert vfile.read_text() == "profiles: {rendered: true}\n"
            out = yaml.safe_dump(rendered_cm)
        else:
            out = yaml.safe_dump(child_app)
        return sp.CompletedProcess(cmd, 0, stdout=out, stderr="")

    monkeypatch.setattr("deployment_wiring.subprocess.run", fake_run)
    got = idx._render_runner_job_templates(tmp_path / "argocd/runner-values/c1--acme--good.yaml", {})
    assert got is not None and "a2-npu" in got
    assert "squid-cache" in got["a2-npu"][1]
    assert "git-cdn" not in got["a2-npu"][1]


def test_discovery_restores_missing_repos_txt_line(tmp_path, monkeypatch):
    import discover_new_repos as d
    import repo_table

    deploy = tmp_path / "deploy"
    _fixture(deploy)
    work = tmp_path / "docs-repo"
    (work / "docs").mkdir(parents=True)
    (work / "scripts/ci-audit").mkdir(parents=True)
    skeleton = (
        "# T\n\n" + repo_table.TABLE_START + "\n"
        + "| Repo | CCache | uv | BuildKit | Squid | git-cdn | runs-on |\n"
        + "|---|---|---|---|---|---|---|\n" + repo_table.TABLE_END + "\n"
    )
    md = repo_table.replace_table(
        skeleton, ["acme/good"], {"acme/good": ["-"] * repo_table.CELL_COUNT},
    )
    (work / "docs/Repo.md").write_text(md, encoding="utf-8")
    # repos.txt deliberately lacks the acme/good| line
    (work / "scripts/ci-audit/repos.txt").write_text(
        "# org/repo|workflow-file.yml|" + "|".join(d + "_default" for d in repo_table.CACHE_DIMS) + "\n",
        encoding="utf-8",
    )
    monkeypatch.chdir(work)
    monkeypatch.setenv("DEPLOYMENT_DIR", str(deploy))
    monkeypatch.setattr(d, "TOKEN", "")
    monkeypatch.delenv("GITHUB_OUTPUT", raising=False)
    d.main()
    txt = (work / "scripts/ci-audit/repos.txt").read_text(encoding="utf-8")
    assert any(ln.startswith("acme/good|") for ln in txt.splitlines())


def test_profile_max_runners_merge_precedence():
    assert _max_runners_inactive({"npu": 1}, profile_max=0) is True
    assert _max_runners_inactive({"scaleSetValues": {"maxRunners": 5}}, profile_max=0) is False
    assert _max_runners_inactive({"scaleSetValues": {"maxRunners": 0}}, profile_max=10) is True


def test_discovery_keeps_404_active_repo_and_skips_rawchart_and_profile_zero(tmp_path, monkeypatch, capsys):
    import discover_new_repos as d
    import repo_table

    deploy = tmp_path / "deploy"
    rv = deploy / "argocd/runner-values"
    rv.mkdir(parents=True)
    (rv / "private.yaml").write_text(
        "org: acme\nrepo: private\nnamespace: ns\ngithubConfigUrl: https://github.com/acme/private\n"
        "tiers:\n  t: {npu: 2, releaseName: rs-private}\n", encoding="utf-8")
    (rv / "retired.yaml").write_text(
        "org: acme\nrepo: retiredonly\nnamespace: ns\nbaseProfile: retired-prof\ngithubConfigUrl: https://github.com/acme/retiredonly\n"
        "tiers:\n  t: {npu: 2, releaseName: rs-retired}\n", encoding="utf-8")
    (rv / "raw.yaml").write_text(
        "org: acme\nrepo: rawbk\nrawChart: true\nnamespace: ns\ngithubConfigUrl: https://github.com/acme/rawbk\n"
        "tiers:\n  t: {npu: 0}\n", encoding="utf-8")
    prof_dir = deploy / "manifests/runner-onboarding/repo-chart/files"
    prof_dir.mkdir(parents=True)
    (prof_dir / "values-retired-prof.yaml").write_text(
        "gha-runner-scale-set:\n  maxRunners: 0\n", encoding="utf-8")

    work = tmp_path / "docs-repo"
    (work / "docs").mkdir(parents=True)
    (work / "scripts/ci-audit").mkdir(parents=True)
    skeleton = (
        "# T\n\n" + repo_table.TABLE_START + "\n"
        + "| Repo | CCache | uv | BuildKit | Squid | git-cdn | runs-on |\n"
        + "|---|---|---|---|---|---|---|\n" + repo_table.TABLE_END + "\n"
    )
    (work / "docs/Repo.md").write_text(
        repo_table.replace_table(skeleton, [], {}), encoding="utf-8")
    (work / "scripts/ci-audit/repos.txt").write_text(
        "# org/repo|workflow-file.yml|" + "|".join(x + "_default" for x in repo_table.CACHE_DIMS) + "\n",
        encoding="utf-8")

    monkeypatch.chdir(work)
    monkeypatch.setenv("DEPLOYMENT_DIR", str(deploy))
    monkeypatch.setattr(d, "TOKEN", "fake-token-without-repo-visibility")
    monkeypatch.setattr(d, "_canonical", lambda cand: None)  # simulate /repos 404 for all
    monkeypatch.delenv("GITHUB_OUTPUT", raising=False)

    d.main()  # first run adds active config candidate despite 404
    out1 = (work / "docs/Repo.md").read_text(encoding="utf-8")
    order1, _ = repo_table.parse(out1)
    assert order1 == ["acme/private"]
    assert "WARN" in capsys.readouterr().err

    d.main()  # second run must NOT prune the manually added / 404 repo
    order2, _ = repo_table.parse((work / "docs/Repo.md").read_text(encoding="utf-8"))
    assert order2 == ["acme/private"]


def test_discovery_sources_and_activity_rules(tmp_path):
    _fixture(tmp_path)
    cands = collect_active_candidates(tmp_path)
    keys = set(cands)
    assert "acme/good" in keys
    assert "acme/fedrepo" in keys
    assert "acme/otherrepo" in keys  # other/ in scope + dir fallback
    assert "acme/clean" in keys
    assert "acme/unreferenced" not in keys
    assert "acme/shell" not in keys
    assert not any(k.endswith("/org") or k == "ascend-gha-runners/org" for k in keys)


def _static_fixture(root: Path):
    from deployment_wiring import JOB_TEMPLATE_CHART
    _write(root, "argocd/runner-values/c1--acme--skipcfg.yaml", {
        "org": "acme",
        "repo": "skipcfg",
        "namespace": "skipcfg-ns",
        "labelPrefix": "lp",
        "skipConfig": True,
        "configPath": "projects/acme/skipcfg/config-c1",
        "githubConfigUrl": "https://github.com/acme/skipcfg",
        "tiers": {"0": {"npu": 0}},
    })
    _write(root, "argocd/clusters/c1/acme-skipcfg-static.yaml", {
        "apiVersion": "argoproj.io/v1alpha1",
        "kind": "Application",
        "metadata": {"name": "acme-skipcfg-config-c1"},
        "spec": {
            "destination": {"name": "c1", "namespace": "skipcfg-ns"},
            "sources": [
                {"path": "projects/acme/skipcfg/config-c1"},
                {
                    "path": JOB_TEMPLATE_CHART,
                    "helm": {
                        "releaseName": "acme-skipcfg-config-c1",
                        # Raw values intentionally contain buildkit string ONLY in unrendered comment/source;
                        # rendered CM below omits it for the cross-check test.
                        "values": 'namespace: skipcfg-ns\nlabelPrefix: lp\ntiers:\n  "0": {npu: 0}\n',
                    },
                },
            ],
        },
    })


def test_skipconfig_static_application_fallback_resolves_exact_tier(tmp_path, monkeypatch):
    from deployment_wiring import JOB_TEMPLATE_CHART
    _static_fixture(tmp_path)
    monkeypatch.setattr(DeploymentIndex, "_render_runner_job_templates", lambda self, p, d: {})
    rendered_cm = {
        "apiVersion": "v1",
        "kind": "ConfigMap",
        "metadata": {"name": "lp-0", "namespace": "skipcfg-ns"},
        "data": {"default.yaml": "spec:\n  containers:\n    - name: $job\n      command: ['buildkit-acquire']\n"},
    }
    calls = []

    def fake_render_chart(self, chart_rel, release_name, values_text):
        calls.append((chart_rel, release_name, values_text))
        assert chart_rel == JOB_TEMPLATE_CHART
        return [rendered_cm]

    monkeypatch.setattr(DeploymentIndex, "_render_chart_values", fake_render_chart)
    idx = DeploymentIndex(tmp_path)
    st = idx.scan_repo("acme/skipcfg")
    assert st["complete"] is True and (st["active_tiers"], st["resolved_tiers"]) == (1, 1)
    assert st["wired"]["buildkit"] is True
    assert "静态App" in st["evidence"]["buildkit"]
    assert len(calls) == 1  # cached per static source


def test_skipconfig_static_application_rejects_wrong_namespace_or_tier(tmp_path, monkeypatch):
    _static_fixture(tmp_path)
    # Move the only static Application to another namespace AND a non-matching tier key.
    bad_app = {
        "kind": "Application",
        "spec": {
            "destination": {"name": "c1", "namespace": "OTHER-ns"},
            "sources": [
                {"path": "manifests/runner-onboarding/job-template-chart",
                 "helm": {"releaseName": "bad", "values": 'tiers:\n  "99": {npu: 0}\n'}},
            ],
        },
    }
    _write(tmp_path, "argocd/clusters/c1/acme-skipcfg-static.yaml", bad_app)
    monkeypatch.setattr(DeploymentIndex, "_render_runner_job_templates", lambda self, p, d: {})
    monkeypatch.setattr(
        DeploymentIndex,
        "_render_chart_values",
        lambda self, c, r, v: [{
            "kind": "ConfigMap",
            "metadata": {"name": "lp-0"},
            "data": {"default.yaml": "spec:\n  containers:\n    - args: ['buildkit-acquire']\n"},
        }],
    )
    idx = DeploymentIndex(tmp_path)
    st = idx.scan_repo("acme/skipcfg")
    assert st["complete"] is False and st["resolved_tiers"] == 0
    assert st["wired"]["buildkit"] is False


def test_skipconfig_static_application_helm_failure_stays_unresolved(tmp_path, monkeypatch):
    _static_fixture(tmp_path)
    monkeypatch.setattr(DeploymentIndex, "_render_runner_job_templates", lambda self, p, d: None)
    monkeypatch.setattr(DeploymentIndex, "_render_chart_values", lambda self, c, r, v: None)
    idx = DeploymentIndex(tmp_path)
    st = idx.scan_repo("acme/skipcfg")
    assert st["complete"] is False and st["resolved_tiers"] == 0
    assert st["wired"]["buildkit"] is False
