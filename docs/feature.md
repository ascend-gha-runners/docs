# Platform Features

## Cache Service

To speed up package downloads and reduce external bandwidth pressure, we deploy an in-cluster nginx cache service for common package registries. **Reachability and upstream configuration are cluster-specific**: most member clusters run `cache-service.nginx-pypi-cache`, but `ci-guiyang-003` explicitly disables nginx-pypi-cache (`path: manifests/empty-placeholder`), and gy-006 uses the separate `manifests/nginx-pypi-cache-test` chart rather than the global `nginx-pypi-cache-new` chart (with a different PyPI fallback chain). Confirm the service exists in your target cluster before relying on it.

**Service address (where enabled):** `cache-service.nginx-pypi-cache.svc.cluster.local`

> Most pod templates already inject `HTTP_PROXY`/`HTTPS_PROXY` and CA trust settings (see Squid below). Registry-specific cache URLs below are an explicit alternative and are plain **HTTP** inside the cluster.

---

### PyPI Cache (Port 80)

- Main index path `/pypi/simple`: primary upstream is `repo.huaweicloud.com`; only an upstream **404** falls back to `pypi.org` / `files.pythonhosted.org` (ordinary cache MISSes are served from the Huawei Cloud mirror, not spilled to the official site).
- PyTorch CPU wheels are served under `/whl/cpu` (`download.pytorch.org`). Other package index pages under `/whl/<index>/<package>/` return a synthetic empty HTTP 200 page so pip/uv quickly falls back to the main index—do not use `/whl` as a general-purpose PyPI index.
- On gy-006, the `-test` chart has a different fallback chain (USTC → NJU → `pypi.org`).

**Configure in your workflow:**

```yaml
- name: Configure pip cache
  run: |
    pip config set global.index-url http://cache-service.nginx-pypi-cache.svc.cluster.local/pypi/simple
    pip config set global.trusted-host cache-service.nginx-pypi-cache.svc.cluster.local
```

**Or via environment variable:**

```yaml
env:
  PIP_INDEX_URL: http://cache-service.nginx-pypi-cache.svc.cluster.local/pypi/simple
  PIP_TRUSTED_HOST: cache-service.nginx-pypi-cache.svc.cluster.local
```

**PyTorch CPU wheels:**

```yaml
- name: Install PyTorch via cache
  run: |
    pip install torch --index-url http://cache-service.nginx-pypi-cache.svc.cluster.local/whl/cpu
```

---

### APT Cache (Port 8081)

Port 8081 is **plain HTTP** and proxies to `repo.huaweicloud.com` (preserving the repository URI path), not directly to `ports.ubuntu.com` or `archive.ubuntu.com`.

Ubuntu sources may be either legacy `/etc/apt/sources.list` or deb822 `/etc/apt/sources.list.d/ubuntu.sources` (Ubuntu 24.04+). Because the cache listener is HTTP-only, rewrite **both scheme and host**—replacing only the hostname in an `https://` line would produce an invalid `https://...:8081` URL:

```yaml
- name: Configure apt cache
  run: |
    set -e
    files=""
    [ -f /etc/apt/sources.list ] && files="/etc/apt/sources.list"
    for f in /etc/apt/sources.list.d/ubuntu.sources /etc/apt/sources.list.d/*.sources; do
      [ -f "$f" ] && files="$files $f"
    done
    for f in $files; do
      sed -Ei 's@https?://(ports\.ubuntu\.com|archive\.ubuntu\.com)/@http://cache-service.nginx-pypi-cache.svc.cluster.local:8081/@g' "$f"
    done
```

---

### Rust / rustup Cache (Port 8082)

Proxies `mirrors.huaweicloud.com/rustup` for Rust toolchain downloads.

```yaml
- name: Configure rustup cache
  env:
    RUSTUP_DIST_SERVER: http://cache-service.nginx-pypi-cache.svc.cluster.local:8082/rustup
    RUSTUP_UPDATE_ROOT: http://cache-service.nginx-pypi-cache.svc.cluster.local:8082/rustup/rustup
  run: |
    curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
```

---

### YUM / DNF Cache (Port 8083)

Maps `/openeuler` requests to `repo.huaweicloud.com/openeuler` for openEuler RPM packages.

```yaml
- name: Configure yum cache
  run: |
    sed -i 's|https://repo.openeuler.org|http://cache-service.nginx-pypi-cache.svc.cluster.local:8083|g' /etc/yum.repos.d/*.repo
```

---

### crates.io Cache (Port 8085)

Proxies the crates.io sparse index. Index fallback is **rsproxy.cn → USTC (`mirrors.ustc.edu.cn`) → official `index.crates.io`**; crate file downloads use USTC → Aliyun → NJU → official static CDN so responses are cacheable bytes (rather than rsproxy's non-cached 307 redirects).

```yaml
- name: Configure cargo cache
  run: |
    mkdir -p "$HOME/.cargo"
    cat > "$HOME/.cargo/config.toml" <<'EOF'
    [source.crates-io]
    replace-with = "cluster-cache"

    [source.cluster-cache]
    registry = "sparse+http://cache-service.nginx-pypi-cache.svc.cluster.local:8085/index/"
    EOF
```

---

### Squid Proxy (Port 3128)

General-purpose forward proxy and cache (`http://squid-cache.squid.svc.cluster.local:3128`; Service port 3128 forwards to target port 3129).

- **Already injected for most jobs**: many GHA Job PodTemplates and Buildkite `pod-spec-patch` configs already set `HTTP_PROXY`/`HTTPS_PROXY` (both cases), `NO_PROXY` and CA environment variables (`SSL_CERT_FILE`, `CURL_CA_BUNDLE`, `REQUESTS_CA_BUNDLE`, etc.) and mount the Squid CA bundle. Check your job's existing env before setting `http_proxy` manually. Squid is not universal: gy-006 explicitly disables the global ApplicationSet's `squid-rpardini` chart, and pools can override proxy settings.
- **SSL bump and certificates**: HTTPS through Squid is intercepted (SSL bump). If you manually point a tool at Squid without the cluster CA bundle, certificate verification fails—point the tool's CA settings at the mounted Squid CA / combined bundle (or use the template's `*_CERT_*` variables).
- **`NO_PROXY` bypass**: preserve the template's `NO_PROXY`/`no_proxy` list (loopback, pod/cluster CIDRs, `.svc`, internal object storage and cluster endpoints) when appending domains; bypassed hosts connect directly and will not populate Squid cache.
- **git-cdn `insteadOf`分流**: GitHub/gitcode clone traffic is often rewritten by git `url.<...>.insteadOf` to `git-cdn-service.git-cdn...` / `git-cdn-service.git-cdn-gitcode...` (and not fetched through Squid's external HTTP path). A `git clone` succeeding via git-cdn is therefore not evidence that Squid cached it.

---

### BuildKit Cache

Shared BuildKit daemons run in namespace `buildkitd` with **PVC-backed server-side layer cache** mounted at `/home/user/.local/share/buildkit` (persisted across builds, garbage-collected by buildkitd). Their Kubernetes Service names carry a `-service` suffix derived from the deployment `appName`, for example `buildkitd-arm64-service.buildkitd` or `buildkitd-amd64-service.buildkitd` (`buildkitd-service.buildkitd` on gy-006). BuildKit state is **not** kept only as a `buildcache` / `buildkit-cache` tag in your image registry; registry `cache-from`/`cache-to` tags are an optional separate mechanism.

Do **not** hardcode a direct ClusterIP endpoint in production workflows. On wired buildkit CPU pools (specific `*-cpu-4-buildkit*` scale sets, e.g. gy-005 and gy-006), the pod postStart hook mounts Vault-injected credentials and runs:

1. `buildkit-acquire --dispatcher http://buildkitd-dispatcher.buildkitd:8080` to obtain a leased worker endpoint;
2. `docker buildx create --name buildkitd --driver remote --use <leased-endpoint>`.

Consequently, a job running on a wired buildkit pool can invoke `docker buildx build` directly with the `buildkitd` remote builder. Do not overwrite the builder with `setup-buildx-action`/`setup-qemu-action` or assume local `dockerd` exists on those pools; non-buildkit pools do not get this wiring automatically. BuildKit daemons also reach SWR rather than Docker Hub reliably, so base images in `FROM` should be pulled from SWR.

---

### runs-on/cache (S3/OBS-backed)

`runs-on/cache@v5` (and `restore`/`save` sub-actions) is **not** backed by GitHub-hosted cache on self-hosted runners; it requires an S3-compatible backend (OBS in our deployment) via `RUNS_ON_S3_BUCKET_*` settings and credentials.

These complete settings are **not** platform-wide defaults: only specific templates (for example, the hk-001 `container-job-pod-template-cpu-8` template) define the full `RUNS_ON_S3_BUCKET_*` set, and several pools set an empty `obsCacheSecret` or omit OBS injection. Confirm with the infrastructure team or inspect your target scale set's pod template before using these actions; without the bucket/secret wiring they cannot access the shared OBS cache.

---

### Summary

| Cache Type | Port | Backend / upstream behavior | Availability & client notes |
| :--- | :---: | :--- | :--- |
| PyPI | 80 | `/pypi/simple` → Huawei Cloud mirror; 404 → `pypi.org` | Where nginx-pypi-cache is enabled (`ci-guiyang-003` disabled; gy-006 `-test` chain differs); pip / uv |
| PyTorch `/whl/cpu` | 80 | `download.pytorch.org` CPU wheels | `/whl` non-torch index pages return synthetic empty 200 |
| APT | 8081 | `repo.huaweicloud.com` (HTTP only) | Rewrite scheme + host for `.list` and `.sources` |
| Rust / rustup | 8082 | `mirrors.huaweicloud.com/rustup` | rustup env vars |
| YUM / DNF | 8083 | `repo.huaweicloud.com/openeuler` | dnf / yum repo rewrite |
| crates.io | 8085 | Index: rsproxy → USTC → official | cargo sparse index; download multi-mirror chain |
| Squid proxy | 3128 (target 3129) | General outbound HTTP(S), SSL bump | Mostly pre-injected; trust Squid CA, respect `NO_PROXY`; gy-006 global chart disabled |
| git-cdn | 8000 (service) | Transparent git `insteadOf` rewrite | Common for GitHub/gitcode clones; distinct from Squid |
| BuildKit | 1234 | Server PVC layer cache (`-service` Services) | Wired buildkit CPU pools use `buildkit-acquire` lease + `buildkitd` remote builder |
| runs-on/cache | — | S3/OBS bucket | Pool-specific `RUNS_ON_S3_BUCKET_*` / OBS secret required |
