#!/usr/bin/env python3
"""Resolve active runner tiers in ascend-ci-deployment and detect cache wiring.

Why not `grep -r projects/<org>/<repo>` or raw Helm template files?
- job-template-chart files contain conditional branches (`if scriptStyle ...`); only
  `helm template` output has evaluated PodTemplates for each tier's exact profile/values;
- `skipConfig: true` local tiers use static multi-source job-template-chart Applications
  under argocd/, matched by exact namespace + tier key / configPath;
- Karmada tiers reference ConfigMaps under manifests/arc-fedsched/prod-cp-*/pod-templates;
- legacy projects/other values point at ConfigMaps in their Application destination namespace;
- retired tiers (`maxRunners: 0`) and one-shot `kind: Job` manifests are not runner wiring.

Requires PyYAML and the `helm` CLI (both preinstalled / installed by the audit workflow).
When Helm rendering fails, templates are left unresolved (`complete=false` -> `-`),
never grepped from unrendered source files.
"""
from __future__ import annotations

import argparse
import copy
import json
import os
import re
import shlex
import shutil
import subprocess
import tempfile
from pathlib import Path

import yaml

BUILDKIT_PATTERN = re.compile(r"buildkit-acquire|docker buildx create|BUILDKITD_ADDR")
SQUID_PATTERN = re.compile(r"squid-cache\.squid\.svc\.cluster\.local|squid-ca-cert")
GITCDN_PATTERN = re.compile(r"git-cdn-service")

RUNNER_VALUES_DIR = "argocd/runner-values"
REPO_CHART = "manifests/runner-onboarding/repo-chart"
JOB_TEMPLATE_CHART = "manifests/runner-onboarding/job-template-chart"


def _load_yaml(path: Path | str):
    try:
        return yaml.safe_load(Path(path).read_text(encoding="utf-8", errors="ignore"))
    except Exception:
        return None


def _load_docs(path: Path | str):
    try:
        return list(yaml.safe_load_all(Path(path).read_text(encoding="utf-8", errors="ignore")))
    except Exception:
        return []


def _github_repo(url: str | None) -> tuple[str | None, str | None]:
    """Return (owner/repo or None, owner): two-segment URL vs org-only URL."""
    if not url:
        return None, None
    m = re.search(r"github\.com/([^/\s#?]+)(?:/([^/\s#?]+))?", url.strip())
    if not m:
        return None, None
    owner, name = m.group(1), (m.group(2) or "").rstrip("/")
    if not name:
        return None, owner
    if name.endswith(".git"):
        name = name[:-4]
    return f"{owner}/{name}", owner


def _legacy_app_index(root: Path) -> dict[str, list[dict]]:
    """Map exact legacy values directory -> referencing Application destinations.

    `spec.destination.namespace` is the authoritative namespace of the deployed
    PodTemplate ConfigMap; `values.yaml` itself usually has no top-level namespace.
    """
    apps: dict[str, list[dict]] = {}
    argocd = root / "argocd"
    for p in argocd.rglob("*.yaml") if argocd.is_dir() else []:
        for doc in _load_docs(p):
            if not isinstance(doc, dict) or doc.get("kind") != "Application":
                continue
            spec = doc.get("spec") or {}
            dest = spec.get("destination") or {}
            namespace = str(dest.get("namespace") or "")
            cluster = str(dest.get("name") or "")
            sources = ([spec.get("source")] if spec.get("source") else []) + (spec.get("sources") or [])
            for src in sources:
                if not isinstance(src, dict) or not src.get("path"):
                    continue
                rel = str(src["path"]).rstrip("/")
                if not (rel.startswith("projects/") or rel.startswith("other/")):
                    continue
                helm = src.get("helm") or {}
                info = {
                    "namespace": namespace,
                    "cluster": cluster,
                    "release_name": str(helm.get("releaseName") or ""),
                    "app_name": str((doc.get("metadata") or {}).get("name") or ""),
                }
                bucket = apps.setdefault(rel, [])
                if info not in bucket:
                    bucket.append(info)
    return apps


def _is_zero_num(value) -> bool:
    return value == 0 or str(value) == "0"


def _max_runners_inactive(mapping: dict, profile_max=None) -> bool:
    """Effective maxRunners == 0: tier scaleSetValues override, then profile, then field."""
    if not isinstance(mapping, dict):
        return False
    ssv = mapping.get("scaleSetValues")
    if isinstance(ssv, dict) and "maxRunners" in ssv:
        return _is_zero_num(ssv.get("maxRunners"))
    g = mapping.get("gha-runner-scale-set")
    if isinstance(g, dict) and "maxRunners" in g:
        return _is_zero_num(g.get("maxRunners"))
    if "maxRunners" in mapping:
        return _is_zero_num(mapping.get("maxRunners"))
    return _is_zero_num(profile_max) if profile_max is not None else False


def load_profile_max_runners(root: Path | str, profile_name: str, cache: dict) -> object:
    """Resolve merged profile `gha-runner-scale-set.maxRunners` along `extends`."""
    if not profile_name:
        return None
    if profile_name in cache:
        return cache[profile_name]
    p = Path(root) / "manifests/runner-onboarding/repo-chart/files" / f"values-{profile_name}.yaml"
    data = _load_yaml(p) or {}
    if not isinstance(data, dict):
        data = {}
    val = load_profile_max_runners(root, str(data["extends"]), cache) if data.get("extends") else None
    g = data.get("gha-runner-scale-set")
    if isinstance(g, dict) and "maxRunners" in g:
        val = g.get("maxRunners")
    cache[profile_name] = val
    return val


def _strings(obj, skip_keys=("data",)) -> str:
    """Serialize spec-like YAML strings without ConfigMap data/secret payloads."""
    out: list[str] = []

    def walk(x, in_data=False):
        if isinstance(x, dict):
            for k, v in x.items():
                walk(v, in_data or k in skip_keys)
        elif isinstance(x, list):
            for item in x:
                walk(item, in_data)
        elif x is not None and not in_data and not isinstance(x, (dict, list)):
            out.append(str(x))

    walk(obj)
    return "\n".join(out)


def _configmap_pod_text(doc: dict) -> str:
    if not isinstance(doc, dict) or doc.get("kind") != "ConfigMap":
        return ""
    data = doc.get("data") or {}
    texts = []
    for key, val in data.items():
        if not isinstance(val, str):
            continue
        # PodTemplate YAML is embedded in ConfigMap data; also keep the raw
        # value so Helm-templated placeholders never hide plain config text.
        try:
            parsed = yaml.safe_load(val)
        except Exception:
            parsed = None
        texts.append(_strings(parsed) if parsed is not None else val)
    return "\n".join(texts)


class DeploymentIndex:
    def __init__(self, root: str | Path, patterns: dict[str, str] | None = None):
        self.root = Path(root)
        self.patterns = (
            {k: re.compile(v) for k, v in patterns.items()}
            if patterns
            else {"buildkit": BUILDKIT_PATTERN, "squid": SQUID_PATTERN, "gitcdn": GITCDN_PATTERN}
        )
        self.legacy_apps = _legacy_app_index(self.root)
        self.cm_by_ns_name: dict[tuple[str, str], list[tuple[str, str]]] = {}
        self._helm_cmd: list[str] | None = None
        self._helm_checked = False
        self.job_render_cache: dict[str, dict[str, tuple[str, str]] | None] = {}
        self.static_job_render_cache: dict[str, dict[str, tuple[str, str]] | None] = {}
        self.profile_max_cache: dict[str, object] = {}
        self._results: dict[str, dict] = {}
        self._index_configmaps()
        self._static_job_sources = self._collect_static_job_sources()
        self._build_repo_results()

    def _collect_static_job_sources(self) -> list[dict]:
        """Collect static ArgoCD Applications that render job-template-chart directly.

        Used for `skipConfig: true` local tiers whose config/job-template Application
        lives as a static multi-source Application under argocd/ (not generated by
        repo-chart). Only matched by exact destination namespace + configPath/tier key.
        """
        entries: list[dict] = []
        argocd = self.root / "argocd"
        if not argocd.is_dir():
            return entries
        for p in sorted(argocd.rglob("*.yaml")) + sorted(argocd.rglob("*.yml")):
            for doc in _load_docs(p):
                if not isinstance(doc, dict) or doc.get("kind") != "Application":
                    continue
                spec = doc.get("spec") or {}
                namespace = str((spec.get("destination") or {}).get("namespace") or "")
                if not namespace:
                    continue
                sources = ([spec.get("source")] if spec.get("source") else []) + (spec.get("sources") or [])
                other_paths = {str(s.get("path")).rstrip("/") for s in sources if isinstance(s, dict) and s.get("path")}
                for src in sources:
                    if not isinstance(src, dict) or src.get("path") != JOB_TEMPLATE_CHART:
                        continue
                    helm = src.get("helm") or {}
                    raw_values = helm.get("values")
                    if isinstance(raw_values, dict):
                        values_text = yaml.safe_dump(raw_values, sort_keys=False)
                    else:
                        values_text = str(raw_values or "")
                    try:
                        parsed = yaml.safe_load(values_text) or {}
                    except Exception:
                        parsed = {}
                    if not isinstance(parsed, dict):
                        parsed = {}
                    tiers_obj = parsed.get("tiers") or {}
                    tier_keys = {str(k) for k in tiers_obj} if isinstance(tiers_obj, dict) else set()
                    values_ns = str(parsed.get("namespace") or namespace)
                    rel_name = str(helm.get("releaseName") or (doc.get("metadata") or {}).get("name") or "job-templates")
                    entries.append({
                        "key": f"{p}:{src.get('path')}:{rel_name}:{namespace}",
                        "namespace": namespace,
                        "values_namespace": values_ns,
                        "release_name": rel_name,
                        "values_text": values_text,
                        "tier_keys": tier_keys,
                        "config_paths": other_paths - {JOB_TEMPLATE_CHART},
                    })
        return entries

    def _render_chart_values(self, chart_rel: str, release_name: str, values_text: str):
        """Render one chart with given inline values text; return parsed docs or None."""
        helm = self._helm()
        if not helm:
            return None
        tmp_name = None
        try:
            with tempfile.NamedTemporaryFile("w", suffix=".yaml", delete=False) as tf:
                tf.write(values_text)
                tmp_name = tf.name
            safe_rel = re.sub(r"[^a-zA-Z0-9.-]", "-", release_name).strip("-") or "job-templates"
            proc = subprocess.run(
                helm + ["template", safe_rel, str(self.root / chart_rel), "-f", tmp_name],
                capture_output=True, text=True, timeout=120,
            )
        except (OSError, subprocess.SubprocessError):
            return None
        finally:
            if tmp_name and os.path.exists(tmp_name):
                os.unlink(tmp_name)
        if proc.returncode != 0:
            return None
        try:
            return list(yaml.safe_load_all(proc.stdout))
        except Exception:
            return None

    def _render_static_job_source(self, entry: dict) -> dict[str, tuple[str, str]] | None:
        key = entry["key"]
        if key in self.static_job_render_cache:
            return self.static_job_render_cache[key]
        rendered: dict[str, tuple[str, str]] = {}
        docs = self._render_chart_values(JOB_TEMPLATE_CHART, entry["release_name"], entry["values_text"])
        if docs is None:
            self.static_job_render_cache[key] = None
            return None
        for cm in docs:
            if not isinstance(cm, dict) or cm.get("kind") != "ConfigMap":
                continue
            cm_ns = str((cm.get("metadata") or {}).get("namespace") or "")
            if cm_ns and cm_ns != entry["namespace"]:
                continue
            name = str((cm.get("metadata") or {}).get("name") or "")
            text = _configmap_pod_text(cm)
            if name and text.strip():
                rendered[name] = (f"helm渲染静态App ConfigMap {name} ({entry['namespace']})", text)
        self.static_job_render_cache[key] = rendered
        return rendered

    def _lookup_static_job_template(self, data: dict, tier_key: str, cm_label: str, namespace: str):
        """Fallback for tiers whose job-template-chart is deployed by a static Application.

        Requires exact namespace, (tier key present in static values OR configPath in the
        same multi-source Application), and exact ConfigMap name in Helm output.
        """
        if not namespace or not cm_label:
            return None
        config_path = str(data.get("configPath") or "").rstrip("/")
        for entry in self._static_job_sources:
            if entry["namespace"] != namespace:
                continue
            if tier_key not in entry["tier_keys"] and (not config_path or config_path not in entry["config_paths"]):
                continue
            rendered = self._render_static_job_source(entry)
            if rendered and cm_label in rendered:
                return rendered[cm_label]
        return None

    def _index_configmaps(self):
        candidates = set()
        for sub in ("projects", "other", "manifests"):
            base = self.root / sub
            if base.is_dir():
                for p in base.rglob("*.yaml"):
                    s = str(p)
                    if "/job-template-chart/files/" in s:
                        continue
                    try:
                        head = p.read_text(encoding="utf-8", errors="ignore")
                    except OSError:
                        continue
                    if "kind: ConfigMap" in head and "default.yaml" in head:
                        candidates.add(p)
        for p in sorted(candidates):
            rel = str(p.relative_to(self.root))
            for doc in _load_docs(p):
                if not isinstance(doc, dict) or doc.get("kind") != "ConfigMap":
                    continue
                meta = doc.get("metadata") or {}
                name = str(meta.get("name") or "")
                if not name:
                    continue
                ns = str(meta.get("namespace") or "")
                text = _configmap_pod_text(doc)
                if not text.strip():
                    continue
                item = (rel, text)
                if ns:
                    self.cm_by_ns_name.setdefault((ns, name), []).append(item)

    def _helm(self) -> list[str] | None:
        """Return a working helm command prefix (direct binary or mise fallback)."""
        if self._helm_checked:
            return self._helm_cmd
        self._helm_checked = True
        candidates = []
        if os.environ.get("HELM_BIN"):
            candidates.append(shlex.split(os.environ["HELM_BIN"]))
        candidates.append(["helm"])
        if shutil.which("mise"):
            candidates.append(["mise", "x", "helm@3.19.0", "--", "helm"])
        for cmd in candidates:
            try:
                p = subprocess.run(cmd + ["version", "--short"], capture_output=True, text=True, timeout=30)
            except (OSError, subprocess.SubprocessError):
                continue
            if p.returncode == 0:
                self._helm_cmd = cmd
                return cmd
        self._helm_cmd = None
        return None

    def _render_runner_job_templates(self, path: Path, data: dict) -> dict[str, tuple[str, str]] | None:
        """Render job-template-chart exactly as repo-chart's generated Application specifies.

        Step 1 renders repo-chart so Helm itself computes profiles/defaults/extends and
        the child job-template-chart Helm values. Step 2 renders job-template-chart
        with those exact values. Returns {ConfigMap metadata.name: (label, clean_text)}.
        """
        cache_key = str(path)
        if cache_key in self.job_render_cache:
            return self.job_render_cache[cache_key]
        helm = self._helm()
        if not helm:
            self.job_render_cache[cache_key] = None
            return None
        try:
            r1 = subprocess.run(
                helm + ["template", "wiring-scan", str(self.root / REPO_CHART), "-f", str(path)],
                capture_output=True, text=True, timeout=120,
            )
        except (OSError, subprocess.SubprocessError):
            r1 = None
        if r1 is None or r1.returncode != 0:
            self.job_render_cache[cache_key] = None
            return None

        jobs_values = []
        try:
            docs = list(yaml.safe_load_all(r1.stdout))
        except Exception:
            docs = []
        for doc in docs:
            if not isinstance(doc, dict) or doc.get("kind") != "Application":
                continue
            sources = ((doc.get("spec") or {}).get("sources") or [])
            for src in sources:
                if isinstance(src, dict) and src.get("path") == JOB_TEMPLATE_CHART:
                    h = src.get("helm") or {}
                    vals = h.get("values") or ""
                    if isinstance(vals, dict):
                        vals = yaml.safe_dump(vals, sort_keys=False)
                    jobs_values.append((str(h.get("releaseName") or "job-templates"), str(vals)))

        rendered: dict[str, tuple[str, str]] = {}
        for rel_name, values_text in jobs_values:
            docs2 = self._render_chart_values(JOB_TEMPLATE_CHART, rel_name, values_text)
            if docs2 is None:
                self.job_render_cache[cache_key] = None
                return None
            for cm in docs2:
                if not isinstance(cm, dict) or cm.get("kind") != "ConfigMap":
                    continue
                name = str((cm.get("metadata") or {}).get("name") or "")
                text = _configmap_pod_text(cm)
                if name and text.strip():
                    # Never mix rendered text with source comments / unevaluated branches.
                    rendered[name] = (f"helm渲染ConfigMap {name} ({path.name})", text)
        self.job_render_cache[cache_key] = rendered
        return rendered
    def _lookup_cm(self, name: str, namespace: str):
        """Resolve ConfigMap strictly in the Application's destination namespace.

        Never fall back to global metadata.name matches: same-named PodTemplate
        ConfigMaps in other namespaces belong to other projects/pools.
        """
        if not namespace or not name:
            return []
        seen, out = set(), []
        for rel, text in self.cm_by_ns_name.get((namespace, name), []):
            if rel not in seen:
                seen.add(rel)
                out.append((rel, text))
        return out

    def _tier_repo(self, data: dict, tier: dict) -> tuple[str | None, str | None]:
        url = tier.get("githubConfigUrl") or data.get("githubConfigUrl")
        repo, owner = _github_repo(url)
        if repo:
            return repo, owner
        if url and owner:
            # Explicit organization-level pool: not a repository pool.
            return None, owner
        org = str(tier.get("org") or data.get("org") or "")
        name = str(tier.get("repo") or data.get("repo") or "")
        if org and name and name != "org":
            return f"{org}/{name}", org
        return None, owner

    def _build_repo_results(self):
        patterns = self.patterns
        stats: dict[str, dict] = {}

        def entry(t_repo: str):
            key = t_repo.lower()
            if key not in stats:
                stats[key] = {
                    "active_tiers": 0,
                    "resolved_tiers": 0,
                    "wired": {k: False for k in patterns},
                    "evidence": {k: "" for k in patterns},
                }
            return stats[key]

        def record(st: dict, sources: list[tuple[str, str]], resolved: bool):
            if resolved:
                st["resolved_tiers"] += 1
            for rel, text in sources:
                for dim, pat in patterns.items():
                    if st["wired"][dim]:
                        continue
                    m = pat.search(text)
                    if m:
                        st["wired"][dim] = True
                        snippet = m.group(0)
                        for line in text.splitlines():
                            if pat.search(line) and not line.strip().startswith("#"):
                                snippet = line.strip()[:140]
                                break
                        st["evidence"][dim] = f"部署侧已接线({rel}): {snippet}"

        # 1) ApplicationSet runner-values (federated and direct).
        rv_dir = self.root / RUNNER_VALUES_DIR
        for path in sorted(rv_dir.glob("*.y*ml")) if rv_dir.is_dir() else []:
            data = _load_yaml(path)
            if not isinstance(data, dict) or data.get("rawChart"):
                continue
            tiers = data.get("tiers")
            if not isinstance(tiers, dict):
                continue
            label_prefix = str(data.get("labelPrefix") or "")
            job_template = data.get("jobTemplate", True)
            rendered_job_cms = (
                self._render_runner_job_templates(path, data)
                if job_template is not False else None
            )
            config_map_from_release = bool(data.get("configMapNameFromRelease"))
            for key, tier in tiers.items():
                profile_max = load_profile_max_runners(
                    self.root,
                    str(tier.get("baseProfile") or data.get("baseProfile") or data.get("clusterLabel") or "")
                    if isinstance(tier, dict) else "",
                    self.profile_max_cache,
                )
                if not isinstance(tier, dict) or _max_runners_inactive(tier, profile_max):
                    continue
                t_repo, _owner = self._tier_repo(data, tier)
                if not t_repo:
                    continue
                st = entry(t_repo)
                st["active_tiers"] += 1
                cm_label = str(tier.get("configMapName") or (f"{label_prefix}-{key}" if label_prefix else key))
                cm_name = str(tier.get("releaseName") or cm_label) if config_map_from_release else cm_label
                sources: list[tuple[str, str]] = []
                resolved = False

                if job_template is not False:
                    # Use only Helm-rendered job PodTemplates; never grep raw Helm files.
                    if rendered_job_cms is not None and cm_label in rendered_job_cms:
                        sources.append(rendered_job_cms[cm_label])
                        resolved = True
                    else:
                        # skipConfig: true local tiers deploy job-template-chart via a static App.
                        static_hit = self._lookup_static_job_template(
                            data, str(key), cm_label, str(data.get("namespace") or "")
                        )
                        if static_hit is not None:
                            sources.append(static_hit)
                            resolved = True
                else:
                    cm_sources = self._lookup_cm(cm_name, str(data.get("namespace") or ""))
                    sources.extend(cm_sources)
                    resolved = bool(cm_sources)
                    if not resolved and cm_label and cm_label != cm_name:
                        cm_sources = self._lookup_cm(cm_label, str(data.get("namespace") or ""))
                        if cm_sources:
                            sources.extend(cm_sources)
                            resolved = True

                # scaleSetValues is parsed YAML data (no Helm branches); include runner
                # pod wiring evidence only when the tier's job template resolved.
                if resolved:
                    ssv = tier.get("scaleSetValues")
                    if isinstance(ssv, dict):
                        sources.append((f"argocd/runner-values/{path.name}#scaleSetValues", _strings(ssv)))
                record(st, sources, resolved)

        # 2) Legacy projects/ and other/ values.yaml (must be referenced by an Application).
        for sub in ("projects", "other"):
            base = self.root / sub
            if not base.is_dir():
                continue
            for vpath in sorted(base.rglob("values.yaml")):
                rel_dir = str(vpath.parent.relative_to(self.root))
                app_refs = self.legacy_apps.get(rel_dir, [])
                if "sh-001" in rel_dir or not app_refs:
                    continue
                data = _load_yaml(vpath)
                if not isinstance(data, dict) or _max_runners_inactive(data):
                    continue
                g = data.get("gha-runner-scale-set") or data
                if not isinstance(g, dict):
                    continue
                t_repo, _owner = _github_repo(g.get("githubConfigUrl"))
                if not t_repo:
                    parts = rel_dir.split("/")
                    if len(parts) >= 3:
                        t_repo = f"{parts[1]}/{parts[2]}"
                st = entry(t_repo)
                st["active_tiers"] += 1
                sources = [(rel_dir + "/values.yaml", _strings(g))]
                volumes = ((g.get("template") or {}).get("spec") or {}).get("volumes") or []
                cm_names = [
                    str((v.get("configMap") or {}).get("name"))
                    for v in volumes
                    if isinstance(v, dict) and v.get("name") == "pod-templates" and (v.get("configMap") or {}).get("name")
                ]
                if not cm_names:
                    cm_names.append(vpath.parent.name)
                found_cm = []
                namespaces = sorted({ref["namespace"] for ref in app_refs if ref.get("namespace")})
                for cm_name in cm_names:
                    for app_ns in namespaces:
                        found_cm.extend(self._lookup_cm(cm_name, app_ns))
                # De-duplicate CM evidence files across namespace lookups.
                seen_cm, unique_cm = set(), []
                for rel, text in found_cm:
                    if rel not in seen_cm:
                        seen_cm.add(rel)
                        unique_cm.append((rel, text))
                sources.extend(unique_cm)
                found_cm = unique_cm
                pod_spec_patch = (((g.get("agent-stack-k8s") or {}).get("config") or {}).get("pod-spec-patch"))
                resolved = bool(found_cm or pod_spec_patch)
                record(st, sources, resolved)

        for key, st in stats.items():
            active, resolved = st["active_tiers"], st["resolved_tiers"]
            st["found"] = "notfound" if active == 0 else ("found" if resolved else "unknown")
            st["complete"] = active > 0 and resolved == active
            self._results[key] = st

    def scan_repo(self, repo: str) -> dict:
        hit = self._results.get(repo.lower())
        if hit is not None:
            return copy.deepcopy(hit)
        return {
            "found": "notfound",
            "active_tiers": 0,
            "resolved_tiers": 0,
            "complete": False,
            "wired": {"buildkit": False, "squid": False, "gitcdn": False},
            "evidence": {"buildkit": "", "squid": "", "gitcdn": ""},
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deployment-dir", required=True)
    parser.add_argument("--output-dir", help="Write one <safe_repo>.json per input repo")
    parser.add_argument("repos", nargs="*", help="org/repo list (or read --repos-file)")
    parser.add_argument("--repos-file")
    parser.add_argument("--buildkit-pattern")
    parser.add_argument("--squid-pattern")
    parser.add_argument("--gitcdn-pattern")
    args = parser.parse_args()

    repos = list(args.repos)
    if args.repos_file:
        for line in Path(args.repos_file).read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                repos.append(line.split("|")[0].strip())
    custom = None
    if args.buildkit_pattern and args.squid_pattern and args.gitcdn_pattern:
        custom = {
            "buildkit": args.buildkit_pattern,
            "squid": args.squid_pattern,
            "gitcdn": args.gitcdn_pattern,
        }
    idx = DeploymentIndex(args.deployment_dir, patterns=custom)
    if args.output_dir:
        os.makedirs(args.output_dir, exist_ok=True)
    for repo in dict.fromkeys(r for r in repos if r):
        result = idx.scan_repo(repo)
        if args.output_dir:
            safe = repo.replace("/", "_")
            Path(args.output_dir, safe + ".json").write_text(
                json.dumps(result, ensure_ascii=False), encoding="utf-8"
            )
        else:
            print(json.dumps({"repo": repo, **result}, ensure_ascii=False))


if __name__ == "__main__":
    main()
