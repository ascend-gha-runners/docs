# Cluster & Runner Map

Auto-generated from CI deployment configuration and `scripts/cluster-map/cluster-inventory.yaml`.

<!-- CLUSTER_MAP_START -->
<div class="cluster-stats">
  <div class="stat-card">
    <span class="stat-num">13</span>
    <span class="stat-label">Clusters</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">129</span>
    <span class="stat-label">NPU Nodes</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">984</span>
    <span class="stat-label">Physical NPU Cards</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">1456</span>
    <span class="stat-label">NPU Scheduling Units</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">13</span>
    <span class="stat-label">Models</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">50</span>
    <span class="stat-label">Projects</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">5</span>
    <span class="stat-label">Org Scopes</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">853</span>
    <span class="stat-label">Runners</span>
  </div>
</div>
## 1. Clusters & hardware

<p class="cluster-legend">Each cluster lists its NPU machine models. <code>Cards/node</code> is physical NPU cards (A3 = 8 cards / 16 scheduling units (dies), 310P3 = 4 physical cards / 8 allocatable units); <code>Units/node</code> is Kubernetes allocatable scheduling units. Inventory snapshot: <code>scripts/cluster-map/cluster-inventory.yaml</code>.</p>

<div class="cluster-toolbar">
<input type="search" id="inventory-filter" class="cluster-filter" placeholder="Filter clusters / models (space-separated)" aria-label="Filter clusters">
<select id="inventory-model" class="cluster-npu-filter" aria-label="Filter by model">
  <option value="">All models</option>
  <option value="910B1">910B1 · 1</option>
  <option value="910B2">910B2 · 1</option>
  <option value="910B3">910B3 · 3</option>
  <option value="910B4">910B4 · 3</option>
  <option value="910B4-1">910B4-1 · 1</option>
  <option value="910C 800I">910C 800I · 4</option>
  <option value="910C 800T">910C 800T · 2</option>
  <option value="910C 800T-A3">910C 800T-A3 · 1</option>
  <option value="310P3">310P3 · 2</option>
  <option value="950PR">950PR · 1</option>
  <option value="950PR (amd64)">950PR (amd64) · 1</option>
  <option value="950PR (arm64)">950PR (arm64) · 1</option>
  <option value="950DT">950DT · 2</option>
</select>
<span class="cluster-hint" id="inventory-hint" data-total="13 clusters · 984 physical cards">13 clusters · 984 physical cards</span>
</div>
<div class="inventory-grid" id="inventory-grid">
<div class="cluster-card inventory-card" data-name="cn12-001" data-aliases="ascend-cn12-001-cluster">
  <div class="cluster-card-header">
    <span class="cluster-name">cn12-001</span>
    <span class="cluster-meta">1 model · 12 nodes · 96 physical cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Units/node</th><th>Physical cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910C 800I" data-search="Atlas 800I A3 (910C, 560T) 910C 800I arm64 Ascend910 module-a3-16 ascend-snt9c">
          <td><span class="model-name">Atlas 800I A3 (910C, 560T)</span></td>
          <td>arm64</td>
          <td>12</td>
          <td>8</td>
          <td>16</td>
          <td><strong>96</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: ascend-cn12-001-cluster</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="gy-001" data-aliases="ascend-infra-guiyang-cluster-001">
  <div class="cluster-card-header">
    <span class="cluster-name">gy-001</span>
    <span class="cluster-meta">3 models · 11 nodes · 76 physical cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Units/node</th><th>Physical cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="310P3" data-search="Ascend 310P3 310P3 arm64 310P3 ascend-310">
          <td><span class="model-name">Ascend 310P3</span></td>
          <td>arm64</td>
          <td>1</td>
          <td>4</td>
          <td>8</td>
          <td><strong>4</strong></td>
        </tr>
        <tr class="model-row" data-model="910B1" data-search="Ascend 910B1 910B1 arm64 910B1 module-910b-8 ascend-1980">
          <td><span class="model-name">Ascend 910B1</span></td>
          <td>arm64</td>
          <td>4</td>
          <td>6</td>
          <td>6</td>
          <td><strong>24</strong></td>
        </tr>
        <tr class="model-row" data-model="910B4" data-search="Ascend 910B4 910B4 arm64 910B4 module-910b-8 ascend-1980">
          <td><span class="model-name">Ascend 910B4</span></td>
          <td>arm64</td>
          <td>6</td>
          <td>8</td>
          <td>8</td>
          <td><strong>48</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: ascend-infra-guiyang-cluster-001</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="ascend-hk-001" data-aliases="ascend-hk-001-cluster">
  <div class="cluster-card-header">
    <span class="cluster-name">ascend-hk-001</span>
    <span class="cluster-meta">1 model · 13 nodes · 104 physical cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Units/node</th><th>Physical cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910B3" data-search="Ascend 910B3 910B3 arm64 910B3 module-910b-8 ascend-1980">
          <td><span class="model-name">Ascend 910B3</span></td>
          <td>arm64</td>
          <td>13</td>
          <td>8</td>
          <td>8</td>
          <td><strong>104</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: ascend-hk-001-cluster</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="wlcb-001" data-aliases="ascend-infra-wlcb-cluster-001">
  <div class="cluster-card-header">
    <span class="cluster-name">wlcb-001</span>
    <span class="cluster-meta">1 model · 8 nodes · 64 physical cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Units/node</th><th>Physical cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910B3" data-search="Ascend 910B3 910B3 arm64 910B3 module-910b-8 ascend-1980">
          <td><span class="model-name">Ascend 910B3</span></td>
          <td>arm64</td>
          <td>8</td>
          <td>8</td>
          <td>8</td>
          <td><strong>64</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: ascend-infra-wlcb-cluster-001</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="wlcb-002" data-aliases="ascend-infra-wlcb-cluster-002">
  <div class="cluster-card-header">
    <span class="cluster-name">wlcb-002</span>
    <span class="cluster-meta">1 model · 8 nodes · 64 physical cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Units/node</th><th>Physical cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="950DT" data-search="Ascend 950DT 950DT arm64 Ascend950DT">
          <td><span class="model-name">Ascend 950DT</span></td>
          <td>arm64</td>
          <td>8</td>
          <td>8</td>
          <td>8</td>
          <td><strong>64</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: ascend-infra-wlcb-cluster-002</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="openmerlin-guiyang-003" data-aliases="openmerlin-guiyang-003-cluster">
  <div class="cluster-card-header">
    <span class="cluster-name">openmerlin-guiyang-003</span>
    <span class="cluster-meta">1 model · 9 nodes · 36 physical cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Units/node</th><th>Physical cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="310P3" data-search="Ascend 310P3 310P3 arm64 310P3 ascend-310">
          <td><span class="model-name">Ascend 310P3</span></td>
          <td>arm64</td>
          <td>9</td>
          <td>4</td>
          <td>8</td>
          <td><strong>36</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: openmerlin-guiyang-003-cluster</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="openmerlin-guiyang-004" data-aliases="openmerlin-guiyang-004-cluster">
  <div class="cluster-card-header">
    <span class="cluster-name">openmerlin-guiyang-004</span>
    <span class="cluster-meta">1 model · 14 nodes · 112 physical cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Units/node</th><th>Physical cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910C 800T" data-search="Atlas 800T A3 (910C, 752T) 910C 800T arm64 Ascend910 module-a3-16 ascend-snt9c">
          <td><span class="model-name">Atlas 800T A3 (910C, 752T)</span></td>
          <td>arm64</td>
          <td>14</td>
          <td>8</td>
          <td>16</td>
          <td><strong>112</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: openmerlin-guiyang-004-cluster</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="openmerlin-guiyang-005" data-aliases="openmerlin-guiyang-005-cluster">
  <div class="cluster-card-header">
    <span class="cluster-name">openmerlin-guiyang-005</span>
    <span class="cluster-meta">1 model · 9 nodes · 72 physical cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Units/node</th><th>Physical cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910C 800T" data-search="Atlas 800T A3 (910C, 752T) 910C 800T arm64 Ascend910 module-a3-16 ascend-snt9c">
          <td><span class="model-name">Atlas 800T A3 (910C, 752T)</span></td>
          <td>arm64</td>
          <td>9</td>
          <td>8</td>
          <td>16</td>
          <td><strong>72</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: openmerlin-guiyang-005-cluster</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="openmerlin-guiyang-006" data-aliases="openmerlin-guiyang-006-cluster">
  <div class="cluster-card-header">
    <span class="cluster-name">openmerlin-guiyang-006</span>
    <span class="cluster-meta">1 model · 1 nodes · 8 physical cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Units/node</th><th>Physical cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910B4" data-search="Ascend 910B4 910B4 arm64 910B4 ascend-1980">
          <td><span class="model-name">Ascend 910B4</span></td>
          <td>arm64</td>
          <td>1</td>
          <td>8</td>
          <td>8</td>
          <td><strong>8</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: openmerlin-guiyang-006-cluster</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="aiframework" data-aliases="ascend-aiframework">
  <div class="cluster-card-header">
    <span class="cluster-name">aiframework</span>
    <span class="cluster-meta">1 model · 7 nodes · 56 physical cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Units/node</th><th>Physical cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910C 800I" data-search="Atlas 800I A3 (910C, 560T) 910C 800I arm64 Ascend910 module-a3-16 ascend-snt9c">
          <td><span class="model-name">Atlas 800I A3 (910C, 560T)</span></td>
          <td>arm64</td>
          <td>7</td>
          <td>8</td>
          <td>16</td>
          <td><strong>56</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: ascend-aiframework</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="mind-third-ci" data-aliases="ascend-mind-third-ci">
  <div class="cluster-card-header">
    <span class="cluster-name">mind-third-ci</span>
    <span class="cluster-meta">1 model · 9 nodes · 72 physical cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Units/node</th><th>Physical cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910C 800I" data-search="Atlas 800I A3 (910C, 560T) 910C 800I arm64 Ascend910 module-a3-16 ascend-snt9c">
          <td><span class="model-name">Atlas 800I A3 (910C, 560T)</span></td>
          <td>arm64</td>
          <td>9</td>
          <td>8</td>
          <td>16</td>
          <td><strong>72</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: ascend-mind-third-ci</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="sh-002" data-aliases="openmerlin-sh-002-cluster">
  <div class="cluster-card-header">
    <span class="cluster-name">sh-002</span>
    <span class="cluster-meta">1 model · 7 nodes · 56 physical cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Units/node</th><th>Physical cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="950PR" data-search="Ascend 950PR 950PR amd64 Ascend950PR">
          <td><span class="model-name">Ascend 950PR</span></td>
          <td>amd64</td>
          <td>7</td>
          <td>8</td>
          <td>8</td>
          <td><strong>56</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: openmerlin-sh-002-cluster</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="karc" data-aliases="suzhou-lab-shanghai1-cluster in-cluster">
  <div class="cluster-card-header">
    <span class="cluster-name">karc</span>
    <span class="cluster-meta">9 models · 21 nodes · 168 physical cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Units/node</th><th>Physical cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910B2" data-search="Ascend 910B2 910B2 arm64 910B2 Atlas-800T-A2 module-910b-8">
          <td><span class="model-name">Ascend 910B2</span></td>
          <td>arm64</td>
          <td>4</td>
          <td>8</td>
          <td>8</td>
          <td><strong>32</strong></td>
        </tr>
        <tr class="model-row" data-model="910B3" data-search="Ascend 910B3 910B3 arm64 910B3 Atlas-800T-A2 module-910b-8">
          <td><span class="model-name">Ascend 910B3</span></td>
          <td>arm64</td>
          <td>4</td>
          <td>8</td>
          <td>8</td>
          <td><strong>32</strong></td>
        </tr>
        <tr class="model-row" data-model="910B4" data-search="Ascend 910B4 910B4 arm64 910B4 Atlas-800T-A2 module-910b-8">
          <td><span class="model-name">Ascend 910B4</span></td>
          <td>arm64</td>
          <td>4</td>
          <td>8</td>
          <td>8</td>
          <td><strong>32</strong></td>
        </tr>
        <tr class="model-row" data-model="910B4-1" data-search="Ascend 910B4-1 910B4-1 arm64 910B4-1 Atlas-800T-A2 module-910b-8">
          <td><span class="model-name">Ascend 910B4-1</span></td>
          <td>arm64</td>
          <td>2</td>
          <td>8</td>
          <td>8</td>
          <td><strong>16</strong></td>
        </tr>
        <tr class="model-row" data-model="910C 800I" data-search="Atlas 800I A3 (910C) 910C 800I arm64 Ascend910 Atlas-800T-A3 module-a3-16 Ascend910A3-20">
          <td><span class="model-name">Atlas 800I A3 (910C)</span></td>
          <td>arm64</td>
          <td>1</td>
          <td>8</td>
          <td>16</td>
          <td><strong>8</strong></td>
        </tr>
        <tr class="model-row" data-model="910C 800T-A3" data-search="Atlas 800T-A3 (910C) 910C 800T-A3 arm64 Ascend910 Atlas-800T-A3 module-a3-16 Ascend910A3-24">
          <td><span class="model-name">Atlas 800T-A3 (910C)</span></td>
          <td>arm64</td>
          <td>2</td>
          <td>8</td>
          <td>16</td>
          <td><strong>16</strong></td>
        </tr>
        <tr class="model-row" data-model="950DT" data-search="Ascend 950DT 950DT arm64 Ascend950DT TS200-2280H-V2">
          <td><span class="model-name">Ascend 950DT</span></td>
          <td>arm64</td>
          <td>2</td>
          <td>8</td>
          <td>8</td>
          <td><strong>16</strong></td>
        </tr>
        <tr class="model-row" data-model="950PR (amd64)" data-search="Ascend 950PR (amd64) 950PR (amd64) amd64 Ascend950PR TS200-2280H-V2">
          <td><span class="model-name">Ascend 950PR (amd64)</span></td>
          <td>amd64</td>
          <td>1</td>
          <td>8</td>
          <td>8</td>
          <td><strong>8</strong></td>
        </tr>
        <tr class="model-row" data-model="950PR (arm64)" data-search="Ascend 950PR (arm64) 950PR (arm64) arm64 Ascend950PR TS200-2280H-V2">
          <td><span class="model-name">Ascend 950PR (arm64)</span></td>
          <td>arm64</td>
          <td>1</td>
          <td>8</td>
          <td>8</td>
          <td><strong>8</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: suzhou-lab-shanghai1-cluster, in-cluster</div>
  </div>
</div>
</div>
<div class="cluster-empty" id="inventory-empty" hidden><p>No matching clusters or models.</p></div>

## 2. Runners — Karmada federated & direct pools

<p class="cluster-legend">Each row lists scale sets from <code>argocd/runner-values/</code> GHA scale sets (both Karmada federated and direct clusters; rawChart Buildkite tiers and legacy <code>projects/</code>/<code>other/</code> pools are not listed). Federated targets come from the federation config; direct targets come from the runner-values cluster and NPU labels. The highlighted label is the shortest <code>scaleSetLabels</code> entry; every row's data-labels carries its full <code>scaleSetLabels</code> set. Organization-level pools (githubConfigUrl points to an owner, not owner/repo) are listed as <code>org:&lt;owner&gt;</code> and are not linked as GitHub repositories.</p>

<div class="cluster-toolbar">
<input type="search" id="runner-filter" class="cluster-filter" placeholder="Filter projects / labels / clusters / models (space-separated)" aria-label="Filter runners">
<select id="runner-model" class="cluster-npu-filter" aria-label="Filter by target model">
  <option value="">All target models</option>
  <option value="910B1">910B1 · 111</option>
  <option value="910B2">910B2 · 52</option>
  <option value="910B3">910B3 · 251</option>
  <option value="910B4">910B4 · 73</option>
  <option value="910B4-1">910B4-1 · 20</option>
  <option value="910C 800I">910C 800I · 231</option>
  <option value="910C 800T">910C 800T · 134</option>
  <option value="910C 800T-A3">910C 800T-A3 · 30</option>
  <option value="950PR">950PR · 50</option>
  <option value="950DT">950DT · 54</option>
  <option value="CPU">CPU (no NPU) · 127</option>
</select>
<span class="cluster-hint" id="runner-hint" data-total="55 projects · 853 runners">55 projects · 853 runners</span>
</div>
<div class="runner-map" id="runner-map">

  <div class="project-row" data-name="Ascend/Ascend-CI">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">Ascend/Ascend-CI</span>
        <span class="project-count">2 groups · 8 runners</span>
      </button>
      <a class="project-link" href="https://github.com/Ascend/Ascend-CI" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-amd64-a5-1" data-labels="linux-amd64-a5-1|linux-amd64-a5-2|linux-amd64-a5-4|linux-amd64-a5-8|sh-002" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5-{1,2,4,8} linux-amd64-a5-{1,2,4,8}-ascend-ci 1/2/4/8 × npu direct ascend linux-amd64-a5-1 linux-amd64-a5-1-ascend-ci linux-amd64-a5-2 linux-amd64-a5-2-ascend-ci linux-amd64-a5-4 linux-amd64-a5-4-ascend-ci linux-amd64-a5-8 linux-amd64-a5-8-ascend-ci sh-002 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 950PR Ascend 950PR" title="cards: 1/2/4/8 × npu; direct; namespace: ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-a5-{1,2,4,8}-ascend-ci</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-{1,2,4,8} 1/2/4/8 × ascend-1980 direct ascend linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>ascend</code></div>
    </div>
  </div>

  <div class="project-row" data-name="Ascend/DeepEP">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">Ascend/DeepEP</span>
        <span class="project-count">1 group · 4 runners</span>
      </button>
      <a class="project-link" href="https://github.com/Ascend/DeepEP" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-amd64-a5-1" data-labels="linux-amd64-a5-1|linux-amd64-a5-2|linux-amd64-a5-4|linux-amd64-a5-8|sh-002" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5-{1,2,4,8} linux-amd64-a5-{1,2,4,8} 1/2/4/8 × npu direct ascend-deepep linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 950PR Ascend 950PR" title="cards: 1/2/4/8 × npu; direct; namespace: ascend-deepep">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>ascend-deepep</code></div>
    </div>
  </div>

  <div class="project-row" data-name="Ascend/cann-container-image">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">Ascend/cann-container-image</span>
        <span class="project-count">4 runners</span>
      </button>
      <a class="project-link" href="https://github.com/Ascend/cann-container-image" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-amd64-cpu-4" data-labels="gy-005|linux-amd64-cpu-4" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-amd64-cpu-4 linux-amd64-cpu-4-gy005 cpu direct ascend-cann-container-image gy-005 linux-amd64-cpu-4 linux-amd64-cpu-4-gy005 linux-amd64-cpu-4 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: ascend-cann-container-image">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-4-gy005</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-4" data-labels="cn12-001|linux-amd64-cpu-4" data-clusters="cn12-001" data-models="CPU" data-search="linux-amd64-cpu-4 linux-amd64-cpu-4-cn12-001 cpu direct ascend-cann-container-image cn12-001 linux-amd64-cpu-4 linux-amd64-cpu-4-cn12-001 linux-amd64-cpu-4 cn12-001 CPU" title="cards: cpu; direct; namespace: ascend-cann-container-image">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-4-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-cpu-4" data-labels="gy-005|linux-aarch64-cpu-4" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-aarch64-cpu-4 linux-aarch64-cpu-4-gy005 cpu direct ascend-cann-container-image gy-005 linux-aarch64-cpu-4 linux-aarch64-cpu-4-gy005 linux-aarch64-cpu-4 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: ascend-cann-container-image">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-cpu-4-gy005</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-cpu-4" data-labels="cn12-001|linux-aarch64-cpu-4" data-clusters="cn12-001" data-models="CPU" data-search="linux-aarch64-cpu-4 linux-aarch64-cpu-4-cn12-001 cpu direct ascend-cann-container-image cn12-001 linux-aarch64-cpu-4 linux-aarch64-cpu-4-cn12-001 linux-aarch64-cpu-4 cn12-001 CPU" title="cards: cpu; direct; namespace: ascend-cann-container-image">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-cpu-4-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>ascend-cann-container-image</code></div>
    </div>
  </div>

  <div class="project-row" data-name="Ascend/docs">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">Ascend/docs</span>
        <span class="project-count">3 groups · 14 runners</span>
      </button>
      <a class="project-link" href="https://github.com/Ascend/docs" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-16|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2-{1,2,4,8,16} linux-aarch64-a2-{1,2,4,8,16} 1/2/4/8/16 × ascend-1980 direct ascend-docs linux-aarch64-a2-1 linux-aarch64-a2-16 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-16 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8/16 × ascend-1980; direct; namespace: ascend-docs">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-1" data-labels="linux-aarch64-a3-1|linux-aarch64-a3-16|linux-aarch64-a3-2|linux-aarch64-a3-4|linux-aarch64-a3-8" data-clusters="cn12-001" data-models="910C 800I" data-search="linux-aarch64-a3-{1,2,4,8,16} linux-aarch64-a3-{1,2,4,8,16} 1/2/4/8/16 × ascend-1980 direct ascend-docs linux-aarch64-a3-1 linux-aarch64-a3-16 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-1 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-16 cn12-001 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 1/2/4/8/16 × ascend-1980; direct; namespace: ascend-docs">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-{1,2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-ascend-docs-fed-2" data-labels="linux-aarch64-a3-800i-ascend-docs-fed-16|linux-aarch64-a3-800i-ascend-docs-fed-2|linux-aarch64-a3-800i-ascend-docs-fed-4|linux-aarch64-a3-800i-ascend-docs-fed-8|linux-aarch64-a3-800i-ascend-docs-feds-16|linux-aarch64-a3-800i-ascend-docs-feds-2|linux-aarch64-a3-800i-ascend-docs-feds-4|linux-aarch64-a3-800i-ascend-docs-feds-8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-ascend-docs-fed-{2,4,8,16} linux-aarch64-a3-800i-ascend-docs-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-ascend-docs-fed-16 linux-aarch64-a3-800i-ascend-docs-fed-2 linux-aarch64-a3-800i-ascend-docs-fed-4 linux-aarch64-a3-800i-ascend-docs-fed-8 linux-aarch64-a3-800i-ascend-docs-feds-16 linux-aarch64-a3-800i-ascend-docs-feds-2 linux-aarch64-a3-800i-ascend-docs-feds-4 linux-aarch64-a3-800i-ascend-docs-feds-8 linux-aarch64-a3-800i-ascend-docs-fed-2 linux-aarch64-a3-800i-ascend-docs-fed-4 linux-aarch64-a3-800i-ascend-docs-fed-8 linux-aarch64-a3-800i-ascend-docs-fed-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-ascend-docs-fed-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-ascend-docs-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>ascend-docs</code></div>
    </div>
  </div>

  <div class="project-row" data-name="Ascend/pytorch">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">Ascend/pytorch</span>
        <span class="project-count">5 groups · 13 runners</span>
      </button>
      <a class="project-link" href="https://github.com/Ascend/pytorch" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-cpu-24" data-labels="linux-aarch64-cpu-24" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-aarch64-cpu-24 linux-aarch64-cpu-24 cpu direct ascend-pytorch linux-aarch64-cpu-24 linux-aarch64-cpu-24 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: ascend-pytorch">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-cpu-24</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-a5-2" data-labels="linux-amd64-a5-2|linux-amd64-a5-4|linux-amd64-a5-8|sh-002" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5-{2,4,8} linux-amd64-a5-{2,4,8} 2/4/8 × npu direct ascend-pytorch linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 950PR Ascend 950PR" title="cards: 2/4/8 × npu; direct; namespace: ascend-pytorch">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-{2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="cn12-001|linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-16-cn12-001|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-2-cn12-001|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-4-cn12-001|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-8-cn12-001|linux-aarch64-a3-800i-pytorch-fed-16|linux-aarch64-a3-800i-pytorch-fed-2|linux-aarch64-a3-800i-pytorch-fed-4|linux-aarch64-a3-800i-pytorch-fed-8|linux-aarch64-a3-800i-pytorch-feds-16|linux-aarch64-a3-800i-pytorch-feds-2|linux-aarch64-a3-800i-pytorch-feds-4|linux-aarch64-a3-800i-pytorch-feds-8" data-clusters="aiframework cn12-001 mind-third-ci karc" data-models="910C 800I|910C 800T-A3" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-pytorch-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n cn12-001 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-pytorch-fed-16 linux-aarch64-a3-800i-pytorch-fed-2 linux-aarch64-a3-800i-pytorch-fed-4 linux-aarch64-a3-800i-pytorch-fed-8 linux-aarch64-a3-800i-pytorch-feds-16 linux-aarch64-a3-800i-pytorch-feds-2 linux-aarch64-a3-800i-pytorch-feds-4 linux-aarch64-a3-800i-pytorch-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci karc 910C 800I 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800I A3 (910C, 560T) Atlas 800T-A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-pytorch-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 8 cards); Atlas 800T-A3 (910C) (2 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-pytorch-test-feds-16" data-labels="linux-aarch64-a3-800i-pytorch-test-feds-16" data-clusters="aiframework cn12-001 mind-third-ci karc" data-models="910C 800I|910C 800T-A3" data-search="linux-aarch64-a3-800i-pytorch-test-feds-16 linux-aarch64-a3-800i-pytorch-test-feds-16 16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-pytorch-test-feds-16 linux-aarch64-a3-800i-pytorch-test-feds-16 aiframework cn12-001 mind-third-ci karc 910C 800I 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800I A3 (910C, 560T) Atlas 800T-A3 (910C)" title="cards: 16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-pytorch-test-feds-16</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 8 cards); Atlas 800T-A3 (910C) (2 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-pytorch-karc-fed-2" data-labels="karc|linux-aarch64-a3-800i-pytorch-karc-fed-16|linux-aarch64-a3-800i-pytorch-karc-fed-2|linux-aarch64-a3-800i-pytorch-karc-fed-4|linux-aarch64-a3-800i-pytorch-karc-fed-8|linux-aarch64-a3-800i-pytorch-karc-feds-16|linux-aarch64-a3-800i-pytorch-karc-feds-2|linux-aarch64-a3-800i-pytorch-karc-feds-4|linux-aarch64-a3-800i-pytorch-karc-feds-8" data-clusters="karc" data-models="910C 800I|910C 800T-A3" data-search="linux-aarch64-a3-800i-pytorch-karc-fed-{2,4,8,16} linux-aarch64-a3-800i-pytorch-karc-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n karc linux-aarch64-a3-800i-pytorch-karc-fed-16 linux-aarch64-a3-800i-pytorch-karc-fed-2 linux-aarch64-a3-800i-pytorch-karc-fed-4 linux-aarch64-a3-800i-pytorch-karc-fed-8 linux-aarch64-a3-800i-pytorch-karc-feds-16 linux-aarch64-a3-800i-pytorch-karc-feds-2 linux-aarch64-a3-800i-pytorch-karc-feds-4 linux-aarch64-a3-800i-pytorch-karc-feds-8 linux-aarch64-a3-800i-pytorch-karc-fed-2 linux-aarch64-a3-800i-pytorch-karc-fed-4 linux-aarch64-a3-800i-pytorch-karc-fed-8 linux-aarch64-a3-800i-pytorch-karc-fed-16 karc 910C 800I 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800T-A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-pytorch-karc-fed-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-pytorch-karc-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 8 cards); Atlas 800T-A3 (910C) (2 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a3-n</code></div>
    </div>
  </div>

  <div class="project-row" data-name="Ascend/ray-ascend">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">Ascend/ray-ascend</span>
        <span class="project-count">1 runner</span>
      </button>
      <a class="project-link" href="https://github.com/Ascend/ray-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a3-2" data-labels="linux-aarch64-a3-2" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3-2 linux-aarch64-a3-2 2 × ascend-1980 direct ascend linux-aarch64-a3-2 linux-aarch64-a3-2 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2 × ascend-1980; direct; namespace: ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>ascend</code></div>
    </div>
  </div>

  <div class="project-row" data-name="Ascend/sglang">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">Ascend/sglang</span>
        <span class="project-count">7 groups · 24 runners</span>
      </button>
      <a class="project-link" href="https://github.com/Ascend/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a3-0" data-labels="linux-aarch64-a3-0|linux-aarch64-a3-0-" data-clusters="cn12-001" data-models="CPU" data-search="linux-aarch64-a3-0 linux-aarch64-a3-0-cn12-001 on-demand direct ascend linux-aarch64-a3-0 linux-aarch64-a3-0- linux-aarch64-a3-0-cn12-001 linux-aarch64-a3-0 cn12-001 CPU" title="cards: on-demand; direct; namespace: ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-0</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-0-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-2" data-labels="gy-004|linux-amd64-cpu-2|linux-amd64-cpu-4|linux-amd64-cpu-8" data-clusters="openmerlin-guiyang-004" data-models="CPU" data-search="linux-amd64-cpu-{2,4,8} linux-amd64-cpu-{2,4,8} cpu direct ascend gy-004 linux-amd64-cpu-2 linux-amd64-cpu-4 linux-amd64-cpu-8 linux-amd64-cpu-2 linux-amd64-cpu-4 linux-amd64-cpu-8 openmerlin-guiyang-004 CPU" title="cards: cpu; direct; namespace: ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-{2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: CPU-only"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-a5-1" data-labels="linux-amd64-a5-1|linux-amd64-a5-2|linux-amd64-a5-4|linux-amd64-a5-8|sh-002" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5-{1,2,4,8} linux-amd64-a5-{1,2,4,8} 1/2/4/8 × npu direct ascend linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 950PR Ascend 950PR" title="cards: 1/2/4/8 × npu; direct; namespace: ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2" data-labels="linux-aarch64-a3-16|linux-aarch64-a3-16-|linux-aarch64-a3-2|linux-aarch64-a3-2-|linux-aarch64-a3-4|linux-aarch64-a3-4-|linux-aarch64-a3-8|linux-aarch64-a3-8-|linux-aarch64-a3-ascend-sglang-fed-16|linux-aarch64-a3-ascend-sglang-fed-2|linux-aarch64-a3-ascend-sglang-fed-4|linux-aarch64-a3-ascend-sglang-fed-8" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="linux-aarch64-a3-{2,4,8,16} linux-aarch64-a3-ascend-sglang-fed-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-16 linux-aarch64-a3-16- linux-aarch64-a3-2 linux-aarch64-a3-2- linux-aarch64-a3-4 linux-aarch64-a3-4- linux-aarch64-a3-8 linux-aarch64-a3-8- linux-aarch64-a3-ascend-sglang-fed-16 linux-aarch64-a3-ascend-sglang-fed-2 linux-aarch64-a3-ascend-sglang-fed-4 linux-aarch64-a3-ascend-sglang-fed-8 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-16 aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-ascend-sglang-fed-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-1" data-labels="linux-aarch64-a2b3-1|linux-aarch64-a2b3-2|linux-aarch64-a2b3-4|linux-aarch64-a2b3-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2b3-{1,2,4,8} linux-aarch64-a2b3-{1,2,4,8} 1/2/4/8 × ascend-1980 direct ascend linux-aarch64-a2b3-1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-8 linux-aarch64-a2b3-1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-8 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-ascend-sglang-fed-16|linux-aarch64-a3-800i-ascend-sglang-fed-2|linux-aarch64-a3-800i-ascend-sglang-fed-4|linux-aarch64-a3-800i-ascend-sglang-fed-8|linux-aarch64-a3-800i-ascend-sglang-feds-16|linux-aarch64-a3-800i-ascend-sglang-feds-2|linux-aarch64-a3-800i-ascend-sglang-feds-4|linux-aarch64-a3-800i-ascend-sglang-feds-8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-ascend-sglang-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-ascend-sglang-fed-16 linux-aarch64-a3-800i-ascend-sglang-fed-2 linux-aarch64-a3-800i-ascend-sglang-fed-4 linux-aarch64-a3-800i-ascend-sglang-fed-8 linux-aarch64-a3-800i-ascend-sglang-feds-16 linux-aarch64-a3-800i-ascend-sglang-feds-2 linux-aarch64-a3-800i-ascend-sglang-feds-4 linux-aarch64-a3-800i-ascend-sglang-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-ascend-sglang-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-2" data-labels="linux-aarch64-a3-800t-16|linux-aarch64-a3-800t-2|linux-aarch64-a3-800t-4|linux-aarch64-a3-800t-8|linux-aarch64-a3-800t-ascend-sglang-fed-16|linux-aarch64-a3-800t-ascend-sglang-fed-2|linux-aarch64-a3-800t-ascend-sglang-fed-4|linux-aarch64-a3-800t-ascend-sglang-fed-8|linux-aarch64-a3-800t-ascend-sglang-feds-16|linux-aarch64-a3-800t-ascend-sglang-feds-2|linux-aarch64-a3-800t-ascend-sglang-feds-4|linux-aarch64-a3-800t-ascend-sglang-feds-8" data-clusters="openmerlin-guiyang-004 openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3-800t-{2,4,8,16} linux-aarch64-a3-800t-ascend-sglang-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-ascend-sglang-fed-16 linux-aarch64-a3-800t-ascend-sglang-fed-2 linux-aarch64-a3-800t-ascend-sglang-fed-4 linux-aarch64-a3-800t-ascend-sglang-fed-8 linux-aarch64-a3-800t-ascend-sglang-feds-16 linux-aarch64-a3-800t-ascend-sglang-feds-2 linux-aarch64-a3-800t-ascend-sglang-feds-4 linux-aarch64-a3-800t-ascend-sglang-feds-8 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-16 openmerlin-guiyang-004 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800t-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-ascend-sglang-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>ascend</code></div>
    </div>
  </div>

  <div class="project-row" data-name="GanDing/Rlinf">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">GanDing/Rlinf</span>
        <span class="project-count">3 groups · 6 runners</span>
      </button>
      <a class="project-link" href="https://github.com/GanDing/Rlinf" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-amd64-cpu-4" data-labels="linux-amd64-cpu-4" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-amd64-cpu-4 linux-amd64-cpu-4 cpu direct ganding-rlinf linux-amd64-cpu-4 linux-amd64-cpu-4 ascend-hk-001 CPU" title="cards: cpu; direct; namespace: ganding-rlinf">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-4</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-0" data-labels="linux-aarch64-a2-0" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-aarch64-a2-0 linux-aarch64-a2-0 on-demand direct ganding-rlinf linux-aarch64-a2-0 linux-aarch64-a2-0 ascend-hk-001 CPU" title="cards: on-demand; direct; namespace: ganding-rlinf">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-{1,2,4,8} 1/2/4/8 × ascend-1980 direct ganding-rlinf linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: ganding-rlinf">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>ganding-rlinf</code></div>
    </div>
  </div>

  <div class="project-row" data-name="TecJesh/triton-ascend">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">TecJesh/triton-ascend</span>
        <span class="project-count">1 group · 2 runners</span>
      </button>
      <a class="project-link" href="https://github.com/TecJesh/triton-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a3-2-" data-labels="cn12-001|linux-aarch64-a3-2-|linux-aarch64-a3-4-" data-clusters="cn12-001" data-models="910C 800I" data-search="linux-aarch64-a3-{2,4} linux-aarch64-a3-{2,4} 2/4 × ascend-1980 direct tecjesh-triton-ascend cn12-001 linux-aarch64-a3-2 linux-aarch64-a3-2- linux-aarch64-a3-4 linux-aarch64-a3-4- linux-aarch64-a3-2 linux-aarch64-a3-4 cn12-001 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4 × ascend-1980; direct; namespace: tecjesh-triton-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-{2,4}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>tecjesh-triton-ascend</code></div>
    </div>
  </div>

  <div class="project-row" data-name="UsernameFull/transformers-ci">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">UsernameFull/transformers-ci</span>
        <span class="project-count">1 group · 4 runners</span>
      </button>
      <a class="project-link" href="https://github.com/UsernameFull/transformers-ci" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-{1,2,4,8} 1/2/4/8 × ascend-1980 direct usernamefull-transformers-ci linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: usernamefull-transformers-ci">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>usernamefull-transformers-ci</code></div>
    </div>
  </div>

  <div class="project-row" data-name="XPU-Forces/mojo_opset">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">XPU-Forces/mojo_opset</span>
        <span class="project-count">3 groups · 9 runners</span>
      </button>
      <a class="project-link" href="https://github.com/XPU-Forces/mojo_opset" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2b3-1" data-labels="hk-001|linux-aarch64-a2-mojo-fed-1|linux-aarch64-a2-mojo-fed-2|linux-aarch64-a2-mojo-fed-4|linux-aarch64-a2-mojo-fed-8|linux-aarch64-a2b3-1|linux-aarch64-a2b3-1-hk-001|linux-aarch64-a2b3-2|linux-aarch64-a2b3-2-hk-001|linux-aarch64-a2b3-4|linux-aarch64-a2b3-4-hk-001|linux-aarch64-a2b3-8|linux-aarch64-a2b3-8-hk-001" data-clusters="ascend-hk-001 wlcb-001" data-models="910B3" data-search="linux-aarch64-a2b3-{1,2,4,8} linux-aarch64-a2-mojo-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 hk-001 linux-aarch64-a2-mojo-fed-1 linux-aarch64-a2-mojo-fed-2 linux-aarch64-a2-mojo-fed-4 linux-aarch64-a2-mojo-fed-8 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-hk-001 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-hk-001 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-hk-001 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-hk-001 linux-aarch64-a2b3-1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-8 ascend-hk-001 wlcb-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-mojo-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="cn12-001|linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-16-cn12-001|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-2-cn12-001|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-4-cn12-001|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-8-cn12-001|linux-aarch64-a3-800i-mojo-fed-16|linux-aarch64-a3-800i-mojo-fed-2|linux-aarch64-a3-800i-mojo-fed-4|linux-aarch64-a3-800i-mojo-fed-8|linux-aarch64-a3-800i-mojo-feds-16|linux-aarch64-a3-800i-mojo-feds-2|linux-aarch64-a3-800i-mojo-feds-4|linux-aarch64-a3-800i-mojo-feds-8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-mojo-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n cn12-001 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-mojo-fed-16 linux-aarch64-a3-800i-mojo-fed-2 linux-aarch64-a3-800i-mojo-fed-4 linux-aarch64-a3-800i-mojo-fed-8 linux-aarch64-a3-800i-mojo-feds-16 linux-aarch64-a3-800i-mojo-feds-2 linux-aarch64-a3-800i-mojo-feds-4 linux-aarch64-a3-800i-mojo-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-mojo-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-mojo-test-feds-16" data-labels="linux-aarch64-a3-800i-mojo-test-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-mojo-test-feds-16 linux-aarch64-a3-800i-mojo-test-feds-16 16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-mojo-test-feds-16 linux-aarch64-a3-800i-mojo-test-feds-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-mojo-test-feds-16</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a3-n</code></div>
    </div>
  </div>

  <div class="project-row" data-name="alibaba/ROLL">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">alibaba/ROLL</span>
        <span class="project-count">2 groups · 5 runners</span>
      </button>
      <a class="project-link" href="https://github.com/alibaba/ROLL" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="cn12-001|linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-16-cn12-001|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-2-cn12-001|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-4-cn12-001|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-8-cn12-001|linux-aarch64-a3-800i-roll-fed-16|linux-aarch64-a3-800i-roll-fed-2|linux-aarch64-a3-800i-roll-fed-4|linux-aarch64-a3-800i-roll-fed-8|linux-aarch64-a3-800i-roll-feds-16|linux-aarch64-a3-800i-roll-feds-2|linux-aarch64-a3-800i-roll-feds-4|linux-aarch64-a3-800i-roll-feds-8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-roll-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n cn12-001 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-roll-fed-16 linux-aarch64-a3-800i-roll-fed-2 linux-aarch64-a3-800i-roll-fed-4 linux-aarch64-a3-800i-roll-fed-8 linux-aarch64-a3-800i-roll-feds-16 linux-aarch64-a3-800i-roll-feds-2 linux-aarch64-a3-800i-roll-feds-4 linux-aarch64-a3-800i-roll-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-roll-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-roll-test-feds-16" data-labels="linux-aarch64-a3-800i-roll-test-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-roll-test-feds-16 linux-aarch64-a3-800i-roll-test-feds-16 16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-roll-test-feds-16 linux-aarch64-a3-800i-roll-test-feds-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-roll-test-feds-16</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a3-n</code></div>
    </div>
  </div>

  <div class="project-row" data-name="areal-project/AReaL">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">areal-project/AReaL</span>
        <span class="project-count">2 groups · 5 runners</span>
      </button>
      <a class="project-link" href="https://github.com/areal-project/AReaL" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-areal-fed-16|linux-aarch64-a3-800i-areal-fed-2|linux-aarch64-a3-800i-areal-fed-4|linux-aarch64-a3-800i-areal-fed-8|linux-aarch64-a3-800i-areal-feds-16|linux-aarch64-a3-800i-areal-feds-2|linux-aarch64-a3-800i-areal-feds-4|linux-aarch64-a3-800i-areal-feds-8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-areal-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-areal-fed-16 linux-aarch64-a3-800i-areal-fed-2 linux-aarch64-a3-800i-areal-fed-4 linux-aarch64-a3-800i-areal-fed-8 linux-aarch64-a3-800i-areal-feds-16 linux-aarch64-a3-800i-areal-feds-2 linux-aarch64-a3-800i-areal-feds-4 linux-aarch64-a3-800i-areal-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-areal-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-areal-test-feds-16" data-labels="linux-aarch64-a3-800i-areal-test-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-areal-test-feds-16 linux-aarch64-a3-800i-areal-test-feds-16 16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-areal-test-feds-16 linux-aarch64-a3-800i-areal-test-feds-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-areal-test-feds-16</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a3-n</code></div>
    </div>
  </div>

  <div class="project-row" data-name="ascend-gha-runners/add-node-check">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">ascend-gha-runners/add-node-check</span>
        <span class="project-count">1 runner</span>
      </button>
      <a class="project-link" href="https://github.com/ascend-gha-runners/add-node-check" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-arm64-npu-2" data-labels="linux-arm64-npu-2" data-clusters="openmerlin-guiyang-006" data-models="910B4" data-search="linux-arm64-npu-2 linux-arm64-npu-2 2 × ascend-1980 direct ascend-gha-runners linux-arm64-npu-2 linux-arm64-npu-2 openmerlin-guiyang-006 910B4 Ascend 910B4" title="cards: 2 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-arm64-npu-2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-006: Ascend 910B4 (1 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-006</span><span class="target-models">910B4</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>ascend-gha-runners</code></div>
    </div>
  </div>

  <div class="project-row" data-name="ascend-gha-runners/pytorch">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">ascend-gha-runners/pytorch</span>
        <span class="project-count">1 runner</span>
      </button>
      <a class="project-link" href="https://github.com/ascend-gha-runners/pytorch" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-cpu-test-7" data-labels="linux-aarch64-cpu-test-7" data-clusters="aiframework" data-models="CPU" data-search="linux-aarch64-cpu-test-7 linux-aarch64-cpu-test-7 cpu direct ascend-gha-runners linux-aarch64-cpu-test-7 linux-aarch64-cpu-test-7 aiframework CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-cpu-test-7</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: CPU-only"><span class="target-cluster">aiframework</span><span class="target-models">CPU</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>ascend-gha-runners</code></div>
    </div>
  </div>

  <div class="project-row" data-name="ascend-gha-runners/sgl-kernel-npu">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">ascend-gha-runners/sgl-kernel-npu</span>
        <span class="project-count">4 groups · 10 runners</span>
      </button>
      <a class="project-link" href="https://github.com/ascend-gha-runners/sgl-kernel-npu" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="a3-752t" data-labels="a3-752t|linux-aarch64-a3-16|linux-aarch64-a3-2|linux-aarch64-a3-4|linux-aarch64-a3-8" data-clusters="openmerlin-guiyang-004" data-models="910C 800T" data-search="a3-752t linux-aarch64-a3-{2,4,8,16} 2/4/8/16 × ascend-1980 direct ascend-gha-runners a3-752t linux-aarch64-a3-16 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 a3-752t a3-752t a3-752t a3-752t openmerlin-guiyang-004 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">a3-752t</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-0" data-labels="linux-aarch64-a2-0" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-aarch64-a2-0 linux-aarch64-a2-0 on-demand direct ascend-gha-runners linux-aarch64-a2-0 linux-aarch64-a2-0 ascend-hk-001 CPU" title="cards: on-demand; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-16-label" data-labels="cn12-001|linux-aarch64-a3-16-label" data-clusters="cn12-001" data-models="910C 800I" data-search="linux-aarch64-a3-16-label linux-aarch64-a3-16-cn12-001 16 × ascend-1980 direct ascend-gha-runners cn12-001 linux-aarch64-a3-16-cn12-001 linux-aarch64-a3-16-label linux-aarch64-a3-16-label cn12-001 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 16 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-16-label</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-16-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-{1,2,4,8} 1/2/4/8 × ascend-1980 direct ascend-gha-runners linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>ascend-gha-runners</code></div>
    </div>
  </div>

  <div class="project-row" data-name="ascend-gha-runners/sync-tools">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">ascend-gha-runners/sync-tools</span>
        <span class="project-count">5 groups · 8 runners</span>
      </button>
      <a class="project-link" href="https://github.com/ascend-gha-runners/sync-tools" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-amd64-vllm-a2" data-labels="linux-amd64-vllm-a2" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-amd64-vllm-a2 linux-amd64-vllm-a2 cpu direct ascend-gha-runners linux-amd64-vllm-a2 linux-amd64-vllm-a2 ascend-hk-001 CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-vllm-a2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-vllm-a3" data-labels="linux-amd64-vllm-a3" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-amd64-vllm-a3 linux-amd64-vllm-a3 cpu direct ascend-gha-runners linux-amd64-vllm-a3 linux-amd64-vllm-a3 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-vllm-a3</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-sglang-a2" data-labels="linux-amd64-sglang-a2" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-amd64-sglang-a2 linux-amd64-sglang-a2 cpu direct ascend-gha-runners linux-amd64-sglang-a2 linux-amd64-sglang-a2 ascend-hk-001 CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-sglang-a2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-sync-hk001" data-labels="linux-aarch64-sync-hk001" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-aarch64-sync-hk001 linux-aarch64-sync-hk001 cpu direct ascend-gha-runners linux-aarch64-sync-hk001 linux-aarch64-sync-hk001 ascend-hk-001 CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-sync-hk001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-1" data-labels="linux-aarch64-a2b3-1|linux-aarch64-a2b3-2|linux-aarch64-a2b3-4|linux-aarch64-a2b3-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2b3-{1,2,4,8} linux-aarch64-a2b3-{1,2,4,8} 1/2/4/8 × ascend-1980 direct ascend-gha-runners linux-aarch64-a2b3-1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-8 linux-aarch64-a2b3-1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-8 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>ascend-gha-runners</code></div>
    </div>
  </div>

  <div class="project-row" data-name="ascend-gha-runners/vllm-ascend">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">ascend-gha-runners/vllm-ascend</span>
        <span class="project-count">14 groups · 27 runners</span>
      </button>
      <a class="project-link" href="https://github.com/ascend-gha-runners/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-amd64-a5-2" data-labels="linux-amd64-a5-2|linux-amd64-a5-4|linux-amd64-a5-8|sh-002" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5-{2,4,8} linux-amd64-a5-{2,4,8} 2/4/8 × npu direct ascend-gha-runners linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 950PR Ascend 950PR" title="cards: 2/4/8 × npu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-{2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-test-0" data-labels="linux-aarch64-a3-test-0" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-aarch64-a3-test-0 linux-aarch64-a3-test-0 on-demand direct ascend-gha-runners linux-aarch64-a3-test-0 linux-aarch64-a3-test-0 openmerlin-guiyang-005 CPU" title="cards: on-demand; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-test-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-arm64-cpu-test-24" data-labels="linux-arm64-cpu-test-24" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-arm64-cpu-test-24 linux-arm64-cpu-test-24 cpu direct ascend-gha-runners linux-arm64-cpu-test-24 linux-arm64-cpu-test-24 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-arm64-cpu-test-24</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-2-hk-001" data-labels="linux-aarch64-a2-2-hk-001" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2-2-hk-001 linux-aarch64-a2-2-hk-001 2 × ascend-1980 direct ascend-gha-runners-hk-001 linux-aarch64-a2-2-hk-001 linux-aarch64-a2-2-hk-001 ascend-hk-001 910B3 Ascend 910B3" title="cards: 2 × ascend-1980; direct; namespace: ascend-gha-runners-hk-001">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-2-hk-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-test-0" data-labels="linux-aarch64-a2b3-test-0" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-aarch64-a2b3-test-0 linux-aarch64-a2b3-test-0 on-demand direct ascend-gha-runners linux-aarch64-a2b3-test-0 linux-aarch64-a2b3-test-0 ascend-hk-001 CPU" title="cards: on-demand; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-test-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-test-24-hk" data-labels="linux-amd64-cpu-test-24-hk" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-amd64-cpu-test-24-hk linux-amd64-cpu-test-24-hk cpu direct ascend-gha-runners linux-amd64-cpu-test-24-hk linux-amd64-cpu-test-24-hk ascend-hk-001 CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-test-24-hk</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-test-0-label" data-labels="linux-aarch64-a3-test-0-label" data-clusters="openmerlin-guiyang-006" data-models="CPU" data-search="linux-aarch64-a3-test-0-label linux-aarch64-a3-test-0-gy006 on-demand direct ascend-gha-runners linux-aarch64-a3-test-0-gy006 linux-aarch64-a3-test-0-label linux-aarch64-a3-test-0-label openmerlin-guiyang-006 CPU" title="cards: on-demand; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-test-0-label</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-test-0-gy006</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-006: CPU-only"><span class="target-cluster">openmerlin-guiyang-006</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-test-0-label" data-labels="cn12-001|linux-aarch64-a3-test-0-label" data-clusters="cn12-001" data-models="CPU" data-search="linux-aarch64-a3-test-0-label linux-aarch64-a3-test-0-cn12-001 on-demand direct ascend-gha-runners-gy005 cn12-001 linux-aarch64-a3-test-0-cn12-001 linux-aarch64-a3-test-0-label linux-aarch64-a3-test-0-label cn12-001 CPU" title="cards: on-demand; direct; namespace: ascend-gha-runners-gy005">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-test-0-label</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-test-0-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-test-8-hk" data-labels="linux-amd64-cpu-test-16-hk|linux-amd64-cpu-test-8-hk" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-amd64-cpu-test-{8,16}-hk linux-amd64-cpu-test-{8,16}-hk cpu direct ascend-gha-runners linux-amd64-cpu-test-16-hk linux-amd64-cpu-test-8-hk linux-amd64-cpu-test-8-hk linux-amd64-cpu-test-16-hk ascend-hk-001 CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-test-{8,16}-hk</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-cpu-2-gitcdn-test" data-labels="linux-aarch64-cpu-2-gitcdn-test" data-clusters="openmerlin-guiyang-006" data-models="910B4" data-search="linux-aarch64-cpu-2-gitcdn-test linux-aarch64-cpu-2-gitcdn-test-gy006 2 × ascend-1980 direct ascend-gha-runners linux-aarch64-cpu-2-gitcdn-test linux-aarch64-cpu-2-gitcdn-test-gy006 linux-aarch64-cpu-2-gitcdn-test openmerlin-guiyang-006 910B4 Ascend 910B4" title="cards: 2 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-cpu-2-gitcdn-test</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-cpu-2-gitcdn-test-gy006</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-006: Ascend 910B4 (1 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-006</span><span class="target-models">910B4</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-test-2" data-labels="linux-aarch64-a3-test-16|linux-aarch64-a3-test-2|linux-aarch64-a3-test-4|linux-aarch64-a3-test-8" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3-test-{2,4,8,16} linux-aarch64-a3-test-{2,4,8,16} 2/4/8/16 × ascend-1980 direct ascend-gha-runners linux-aarch64-a3-test-16 linux-aarch64-a3-test-2 linux-aarch64-a3-test-4 linux-aarch64-a3-test-8 linux-aarch64-a3-test-2 linux-aarch64-a3-test-4 linux-aarch64-a3-test-8 linux-aarch64-a3-test-16 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-test-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-test-1" data-labels="linux-aarch64-a2b3-test-1|linux-aarch64-a2b3-test-2|linux-aarch64-a2b3-test-4|linux-aarch64-a2b3-test-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2b3-test-{1,2,4,8} linux-aarch64-a2b3-test-{1,2,4,8} 1/2/4/8 × ascend-1980 direct ascend-gha-runners linux-aarch64-a2b3-test-1 linux-aarch64-a2b3-test-2 linux-aarch64-a2b3-test-4 linux-aarch64-a2b3-test-8 linux-aarch64-a2b3-test-1 linux-aarch64-a2b3-test-2 linux-aarch64-a2b3-test-4 linux-aarch64-a2b3-test-8 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-test-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-test-2-label" data-labels="linux-aarch64-a3-test-2-label|linux-aarch64-a3-test-4-label" data-clusters="openmerlin-guiyang-006" data-models="910B4" data-search="linux-aarch64-a3-test-{2,4}-label linux-aarch64-a3-test-{2,4}-gy006 2/4 × ascend-1980 direct ascend-gha-runners linux-aarch64-a3-test-2-gy006 linux-aarch64-a3-test-2-label linux-aarch64-a3-test-4-gy006 linux-aarch64-a3-test-4-label linux-aarch64-a3-test-2-label linux-aarch64-a3-test-4-label openmerlin-guiyang-006 910B4 Ascend 910B4" title="cards: 2/4 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-test-{2,4}-label</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-test-{2,4}-gy006</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-006: Ascend 910B4 (1 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-006</span><span class="target-models">910B4</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-test-2-label" data-labels="cn12-001|linux-aarch64-a3-test-16-label|linux-aarch64-a3-test-2-label|linux-aarch64-a3-test-4-label|linux-aarch64-a3-test-8-label" data-clusters="cn12-001" data-models="910C 800I" data-search="linux-aarch64-a3-test-{2,4,8,16}-label linux-aarch64-a3-test-{2,4,8,16}-cn12-001 2/4/8/16 × ascend-1980 direct ascend-gha-runners-gy005 cn12-001 linux-aarch64-a3-test-16-cn12-001 linux-aarch64-a3-test-16-label linux-aarch64-a3-test-2-cn12-001 linux-aarch64-a3-test-2-label linux-aarch64-a3-test-4-cn12-001 linux-aarch64-a3-test-4-label linux-aarch64-a3-test-8-cn12-001 linux-aarch64-a3-test-8-label linux-aarch64-a3-test-2-label linux-aarch64-a3-test-4-label linux-aarch64-a3-test-8-label linux-aarch64-a3-test-16-label cn12-001 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; direct; namespace: ascend-gha-runners-gy005">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-test-{2,4,8,16}-label</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-test-{2,4,8,16}-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>ascend-gha-runners</code></div>
    </div>
  </div>

  <div class="project-row" data-name="cosdt/vllm-ascend-integration-ci">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">cosdt/vllm-ascend-integration-ci</span>
        <span class="project-count">1 runner</span>
      </button>
      <a class="project-link" href="https://github.com/cosdt/vllm-ascend-integration-ci" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="nv-linux-aarch64-a3-0" data-labels="nv-linux-aarch64-a3-0" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="nv-linux-aarch64-a3-0 nv-linux-aarch64-a3-0 on-demand direct vllm-project nv-linux-aarch64-a3-0 nv-linux-aarch64-a3-0 openmerlin-guiyang-005 CPU" title="cards: on-demand; direct; namespace: vllm-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">nv-linux-aarch64-a3-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>vllm-project</code></div>
    </div>
  </div>

  <div class="project-row" data-name="fla-org/flash-linear-attention">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">fla-org/flash-linear-attention</span>
        <span class="project-count">3 groups · 12 runners</span>
      </button>
      <a class="project-link" href="https://github.com/fla-org/flash-linear-attention" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-amd64-a5-1" data-labels="linux-aarch64-a5-1|linux-aarch64-a5-2|linux-aarch64-a5-4|linux-aarch64-a5-8|linux-amd64-a5-1|linux-amd64-a5-2|linux-amd64-a5-4|linux-amd64-a5-8|linux-amd64-a5-fla-fed-1|linux-amd64-a5-fla-fed-2|linux-amd64-a5-fla-fed-4|linux-amd64-a5-fla-fed-8" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5-{1,2,4,8} linux-amd64-a5-fla-fed-{1,2,4,8} 1/2/4/8 × npu fed · a5 arc-fedsched-a5 linux-aarch64-a5-1 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 linux-amd64-a5-fla-fed-1 linux-amd64-a5-fla-fed-2 linux-amd64-a5-fla-fed-4 linux-amd64-a5-fla-fed-8 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 950PR Ascend 950PR" title="cards: 1/2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-a5-fla-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8|linux-aarch64-a2-fla-fed-1|linux-aarch64-a2-fla-fed-2|linux-aarch64-a2-fla-fed-4|linux-aarch64-a2-fla-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001" data-models="910B1|910B3|910B4" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-fla-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-fla-fed-1 linux-aarch64-a2-fla-fed-2 linux-aarch64-a2-fla-fed-4 linux-aarch64-a2-fla-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 910B1 910B3 910B4 Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-fla-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a5-1" data-labels="linux-aarch64-a5-1|linux-aarch64-a5-2|linux-aarch64-a5-4|linux-aarch64-a5-8|linux-aarch64-a5-fed-1|linux-aarch64-a5-fed-2|linux-aarch64-a5-fed-4|linux-aarch64-a5-fed-8" data-clusters="wlcb-002" data-models="950DT" data-search="linux-aarch64-a5-{1,2,4,8} linux-aarch64-a5-fed-{1,2,4,8} 1/2/4/8 × npu fed · a5 arc-fedsched-a5 linux-aarch64-a5-1 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 linux-aarch64-a5-fed-1 linux-aarch64-a5-fed-2 linux-aarch64-a5-fed-4 linux-aarch64-a5-fed-8 linux-aarch64-a5-1 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 wlcb-002 950DT Ascend 950DT" title="cards: 1/2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a5-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a5</code></div>
    </div>
  </div>

  <div class="project-row" data-name="gaoyuanyuanqiqi/TorchTurbo">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">gaoyuanyuanqiqi/TorchTurbo</span>
        <span class="project-count">1 group · 4 runners</span>
      </button>
      <a class="project-link" href="https://github.com/gaoyuanyuanqiqi/TorchTurbo" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="cn12-001|linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-8" data-clusters="cn12-001" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-{2,4,8,16}-cn12-001 2/4/8/16 × ascend-1980 direct gaoyuanyuanqiqi-torchturbo cn12-001 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 cn12-001 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; direct; namespace: gaoyuanyuanqiqi-torchturbo">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>gaoyuanyuanqiqi-torchturbo</code></div>
    </div>
  </div>

  <div class="project-row" data-name="hiyouga/LlamaFactory">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">hiyouga/LlamaFactory</span>
        <span class="project-count">1 group · 4 runners</span>
      </button>
      <a class="project-link" href="https://github.com/hiyouga/LlamaFactory" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8|linux-aarch64-a2-llamafactory-fed-1|linux-aarch64-a2-llamafactory-fed-2|linux-aarch64-a2-llamafactory-fed-4|linux-aarch64-a2-llamafactory-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001" data-models="910B1|910B3|910B4" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-llamafactory-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-llamafactory-fed-1 linux-aarch64-a2-llamafactory-fed-2 linux-aarch64-a2-llamafactory-fed-4 linux-aarch64-a2-llamafactory-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 910B1 910B3 910B4 Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-llamafactory-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a2</code></div>
    </div>
  </div>

  <div class="project-row" data-name="huangxiaojun15/sgl-kernel-npu">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">huangxiaojun15/sgl-kernel-npu</span>
        <span class="project-count">2 runners</span>
      </button>
      <a class="project-link" href="https://github.com/huangxiaojun15/sgl-kernel-npu" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="gy006" data-labels="gy006|linux-amd64-cpu-4" data-clusters="openmerlin-guiyang-006" data-models="CPU" data-search="gy006 linux-amd64-cpu-4-buildkit-gy006-test cpu direct huangxiaojun15-sgl-kernel-npu gy006 linux-amd64-cpu-4 linux-amd64-cpu-4-buildkit-gy006-test gy006 openmerlin-guiyang-006 CPU" title="cards: cpu; direct; namespace: huangxiaojun15-sgl-kernel-npu">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">gy006</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-4-buildkit-gy006-test</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-006: CPU-only"><span class="target-cluster">openmerlin-guiyang-006</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="gy006" data-labels="gy006|linux-aarch64-cpu-4" data-clusters="openmerlin-guiyang-006" data-models="CPU" data-search="gy006 linux-aarch64-cpu-4-buildkit-gy006-test cpu direct huangxiaojun15-sgl-kernel-npu gy006 linux-aarch64-cpu-4 linux-aarch64-cpu-4-buildkit-gy006-test gy006 openmerlin-guiyang-006 CPU" title="cards: cpu; direct; namespace: huangxiaojun15-sgl-kernel-npu">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">gy006</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-cpu-4-buildkit-gy006-test</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-006: CPU-only"><span class="target-cluster">openmerlin-guiyang-006</span><span class="target-models">CPU</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>huangxiaojun15-sgl-kernel-npu</code></div>
    </div>
  </div>

  <div class="project-row" data-name="inclusionAI/TorchTurbo">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">inclusionAI/TorchTurbo</span>
        <span class="project-count">1 group · 4 runners</span>
      </button>
      <a class="project-link" href="https://github.com/inclusionAI/TorchTurbo" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-torchturbo-feds-16|linux-aarch64-a3-800i-torchturbo-feds-2|linux-aarch64-a3-800i-torchturbo-feds-4|linux-aarch64-a3-800i-torchturbo-feds-8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-torchturbo-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-torchturbo-feds-16 linux-aarch64-a3-800i-torchturbo-feds-2 linux-aarch64-a3-800i-torchturbo-feds-4 linux-aarch64-a3-800i-torchturbo-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-torchturbo-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a3-n</code></div>
    </div>
  </div>

  <div class="project-row" data-name="khalil2ji3mp6/sglang-pri">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">khalil2ji3mp6/sglang-pri</span>
        <span class="project-count">6 groups · 20 runners</span>
      </button>
      <a class="project-link" href="https://github.com/khalil2ji3mp6/sglang-pri" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-cpu-2" data-labels="hk-001|linux-aarch64-cpu-2" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-aarch64-cpu-2 linux-aarch64-cpu-2 cpu direct khalil2ji3mp6-sglang-pri hk-001 linux-aarch64-cpu-2 linux-aarch64-cpu-2 ascend-hk-001 CPU" title="cards: cpu; direct; namespace: khalil2ji3mp6-sglang-pri">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-cpu-2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-2" data-labels="hk-001|linux-amd64-cpu-2|linux-amd64-cpu-4|linux-amd64-cpu-8" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-amd64-cpu-{2,4,8} linux-amd64-cpu-{2,4,8} cpu direct khalil2ji3mp6-sglang-pri hk-001 linux-amd64-cpu-2 linux-amd64-cpu-4 linux-amd64-cpu-8 linux-amd64-cpu-2 linux-amd64-cpu-4 linux-amd64-cpu-8 ascend-hk-001 CPU" title="cards: cpu; direct; namespace: khalil2ji3mp6-sglang-pri">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-{2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-a5-1" data-labels="linux-amd64-a5-1|linux-amd64-a5-2|linux-amd64-a5-4|linux-amd64-a5-8|linux-amd64-a5-sglang-pri-fed-1|linux-amd64-a5-sglang-pri-fed-2|linux-amd64-a5-sglang-pri-fed-4|linux-amd64-a5-sglang-pri-fed-8" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5-{1,2,4,8} linux-amd64-a5-sglang-pri-fed-{1,2,4,8} 1/2/4/8 × npu fed · a5 arc-fedsched-a5 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 linux-amd64-a5-sglang-pri-fed-1 linux-amd64-a5-sglang-pri-fed-2 linux-amd64-a5-sglang-pri-fed-4 linux-amd64-a5-sglang-pri-fed-8 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 950PR Ascend 950PR" title="cards: 1/2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-a5-sglang-pri-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2" data-labels="linux-aarch64-a3-16|linux-aarch64-a3-2|linux-aarch64-a3-4|linux-aarch64-a3-8|linux-aarch64-a3-sglang-pri-fed-16|linux-aarch64-a3-sglang-pri-fed-2|linux-aarch64-a3-sglang-pri-fed-4|linux-aarch64-a3-sglang-pri-fed-8" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="linux-aarch64-a3-{2,4,8,16} linux-aarch64-a3-sglang-pri-fed-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-16 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-sglang-pri-fed-16 linux-aarch64-a3-sglang-pri-fed-2 linux-aarch64-a3-sglang-pri-fed-4 linux-aarch64-a3-sglang-pri-fed-8 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-16 aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-sglang-pri-fed-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-sglang-pri-feds-16|linux-aarch64-a3-800i-sglang-pri-feds-2|linux-aarch64-a3-800i-sglang-pri-feds-4|linux-aarch64-a3-800i-sglang-pri-feds-8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-sglang-pri-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-sglang-pri-feds-16 linux-aarch64-a3-800i-sglang-pri-feds-2 linux-aarch64-a3-800i-sglang-pri-feds-4 linux-aarch64-a3-800i-sglang-pri-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-sglang-pri-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-2" data-labels="linux-aarch64-a3-800t-16|linux-aarch64-a3-800t-2|linux-aarch64-a3-800t-4|linux-aarch64-a3-800t-8|linux-aarch64-a3-800t-sglang-pri-feds-16|linux-aarch64-a3-800t-sglang-pri-feds-2|linux-aarch64-a3-800t-sglang-pri-feds-4|linux-aarch64-a3-800t-sglang-pri-feds-8" data-clusters="openmerlin-guiyang-004 openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3-800t-{2,4,8,16} linux-aarch64-a3-800t-sglang-pri-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-sglang-pri-feds-16 linux-aarch64-a3-800t-sglang-pri-feds-2 linux-aarch64-a3-800t-sglang-pri-feds-4 linux-aarch64-a3-800t-sglang-pri-feds-8 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-16 openmerlin-guiyang-004 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800t-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-sglang-pri-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a3-n</code></div>
    </div>
  </div>

  <div class="project-row" data-name="lan3jin/ascend-ci-smoke">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">lan3jin/ascend-ci-smoke</span>
        <span class="project-count">1 group · 4 runners</span>
      </button>
      <a class="project-link" href="https://github.com/lan3jin/ascend-ci-smoke" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8|linux-aarch64-a2-smoke-fed-1|linux-aarch64-a2-smoke-fed-2|linux-aarch64-a2-smoke-fed-4|linux-aarch64-a2-smoke-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001" data-models="910B1|910B3|910B4" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-smoke-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-smoke-fed-1 linux-aarch64-a2-smoke-fed-2 linux-aarch64-a2-smoke-fed-4 linux-aarch64-a2-smoke-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 910B1 910B3 910B4 Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-smoke-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a2</code></div>
    </div>
  </div>

  <div class="project-row" data-name="mock-vllm/ai-review-service">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">mock-vllm/ai-review-service</span>
        <span class="project-count">1 group · 3 runners</span>
      </button>
      <a class="project-link" href="https://github.com/mock-vllm/ai-review-service" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-amd64-cpu-1-hk" data-labels="hk-001|linux-amd64-cpu-1-hk|linux-amd64-cpu-2-hk|linux-amd64-cpu-4-hk" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-amd64-cpu-{1,2,4}-hk linux-amd64-cpu-{1,2,4}-hk cpu direct mock-vllm-ai-review-service hk-001 linux-amd64-cpu-1-hk linux-amd64-cpu-2-hk linux-amd64-cpu-4-hk linux-amd64-cpu-1-hk linux-amd64-cpu-2-hk linux-amd64-cpu-4-hk ascend-hk-001 CPU" title="cards: cpu; direct; namespace: mock-vllm-ai-review-service">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-{1,2,4}-hk</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>mock-vllm-ai-review-service</code></div>
    </div>
  </div>

  <div class="project-row" data-name="modelscope/ms-swift">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">modelscope/ms-swift</span>
        <span class="project-count">1 group · 4 runners</span>
      </button>
      <a class="project-link" href="https://github.com/modelscope/ms-swift" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8|linux-aarch64-a2-swift-fed-1|linux-aarch64-a2-swift-fed-2|linux-aarch64-a2-swift-fed-4|linux-aarch64-a2-swift-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001" data-models="910B1|910B3|910B4" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-swift-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-swift-fed-1 linux-aarch64-a2-swift-fed-2 linux-aarch64-a2-swift-fed-4 linux-aarch64-a2-swift-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 910B1 910B3 910B4 Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-swift-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a2</code></div>
    </div>
  </div>

  <div class="project-row" data-name="mooncake-ai-test/mooncake">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">mooncake-ai-test/mooncake</span>
        <span class="project-count">6 groups · 16 runners</span>
      </button>
      <a class="project-link" href="https://github.com/mooncake-ai-test/mooncake" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a3-0" data-labels="gy-004|linux-aarch64-a3-0" data-clusters="openmerlin-guiyang-004" data-models="CPU" data-search="linux-aarch64-a3-0 linux-aarch64-a3-0-gy004 on-demand direct mooncake-ai-test-mooncake gy-004 linux-aarch64-a3-0 linux-aarch64-a3-0-gy004 linux-aarch64-a3-0 openmerlin-guiyang-004 CPU" title="cards: on-demand; direct; namespace: mooncake-ai-test-mooncake">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-0</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-0-gy004</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: CPU-only"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-a5-2-" data-labels="linux-amd64-a5-2-|linux-amd64-a5-4-|linux-amd64-a5-8-|linux-amd64-a5-mooncake-fed-2|linux-amd64-a5-mooncake-fed-4|linux-amd64-a5-mooncake-fed-8" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5-{2,4,8} linux-amd64-a5-mooncake-fed-{2,4,8} 2/4/8 × npu fed · a5 arc-fedsched-a5 linux-amd64-a5-2- linux-amd64-a5-4- linux-amd64-a5-8- linux-amd64-a5-mooncake-fed-2 linux-amd64-a5-mooncake-fed-4 linux-amd64-a5-mooncake-fed-8 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 950PR Ascend 950PR" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-{2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-a5-mooncake-fed-{2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-2-" data-labels="linux-aarch64-a2-2-|linux-aarch64-a2-4-|linux-aarch64-a2-8-|linux-aarch64-a2-mooncake-fed-2|linux-aarch64-a2-mooncake-fed-4|linux-aarch64-a2-mooncake-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001" data-models="910B1|910B3|910B4" data-search="linux-aarch64-a2-{2,4,8} linux-aarch64-a2-mooncake-fed-{2,4,8} 2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-2- linux-aarch64-a2-4- linux-aarch64-a2-8- linux-aarch64-a2-mooncake-fed-2 linux-aarch64-a2-mooncake-fed-4 linux-aarch64-a2-mooncake-fed-8 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 910B1 910B3 910B4 Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-mooncake-fed-{2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2" data-labels="gy-004|linux-aarch64-a3-16|linux-aarch64-a3-2|linux-aarch64-a3-4|linux-aarch64-a3-8" data-clusters="openmerlin-guiyang-004" data-models="910C 800T" data-search="linux-aarch64-a3-{2,4,8,16} linux-aarch64-a3-{2,4,8,16}-gy004 2/4/8/16 × ascend-1980 direct mooncake-ai-test-mooncake gy-004 linux-aarch64-a3-16 linux-aarch64-a3-16-gy004 linux-aarch64-a3-2 linux-aarch64-a3-2-gy004 linux-aarch64-a3-4 linux-aarch64-a3-4-gy004 linux-aarch64-a3-8 linux-aarch64-a3-8-gy004 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-16 openmerlin-guiyang-004 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; direct; namespace: mooncake-ai-test-mooncake">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4,8,16}-gy004</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2-" data-labels="linux-aarch64-a3-800i-16-|linux-aarch64-a3-800i-2-|linux-aarch64-a3-800i-4-|linux-aarch64-a3-800i-8-|linux-aarch64-a3-800i-mooncake-fed-16|linux-aarch64-a3-800i-mooncake-fed-2|linux-aarch64-a3-800i-mooncake-fed-4|linux-aarch64-a3-800i-mooncake-fed-8|linux-aarch64-a3-800i-mooncake-feds-16|linux-aarch64-a3-800i-mooncake-feds-2|linux-aarch64-a3-800i-mooncake-feds-4|linux-aarch64-a3-800i-mooncake-feds-8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-mooncake-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16- linux-aarch64-a3-800i-2- linux-aarch64-a3-800i-4- linux-aarch64-a3-800i-8- linux-aarch64-a3-800i-mooncake-fed-16 linux-aarch64-a3-800i-mooncake-fed-2 linux-aarch64-a3-800i-mooncake-fed-4 linux-aarch64-a3-800i-mooncake-fed-8 linux-aarch64-a3-800i-mooncake-feds-16 linux-aarch64-a3-800i-mooncake-feds-2 linux-aarch64-a3-800i-mooncake-feds-4 linux-aarch64-a3-800i-mooncake-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-mooncake-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-mooncake-test-feds-16" data-labels="linux-aarch64-a3-800i-mooncake-test-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-mooncake-test-feds-16 linux-aarch64-a3-800i-mooncake-test-feds-16 16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-mooncake-test-feds-16 linux-aarch64-a3-800i-mooncake-test-feds-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-mooncake-test-feds-16</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>mooncake-ai-test-mooncake</code></div>
    </div>
  </div>

  <div class="project-row" data-name="nv-action/vllm-benchmarks">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">nv-action/vllm-benchmarks</span>
        <span class="project-count">82 groups · 256 runners</span>
      </button>
      <a class="project-link" href="https://github.com/nv-action/vllm-benchmarks" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="gy006" data-labels="gy006|linux-amd64-cpu-4" data-clusters="openmerlin-guiyang-006" data-models="CPU" data-search="gy006 linux-amd64-cpu-4-gy006 cpu direct nv-action gy006 linux-amd64-cpu-4 linux-amd64-cpu-4-gy006 gy006 openmerlin-guiyang-006 CPU" title="cards: cpu; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">gy006</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-4-gy006</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-006: CPU-only"><span class="target-cluster">openmerlin-guiyang-006</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="gy006" data-labels="gy006|linux-aarch64-cpu-4|linux-arm64-cpu-4" data-clusters="openmerlin-guiyang-006" data-models="CPU" data-search="gy006 linux-aarch64-cpu-4-gy006 cpu direct nv-action gy006 linux-aarch64-cpu-4 linux-aarch64-cpu-4-gy006 linux-arm64-cpu-4 gy006 openmerlin-guiyang-006 CPU" title="cards: cpu; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">gy006</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-cpu-4-gy006</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-006: CPU-only"><span class="target-cluster">openmerlin-guiyang-006</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="sh-001" data-labels="linux-a5-0|linux-a5-wlcb-0|linux-aarch64-a5-0|linux-aarch64-a5-wlcb002-0|linux-aarch64-nightly-a5-0|sh-001|wlcb002" data-clusters="wlcb-002" data-models="CPU" data-search="sh-001 linux-aarch64-a5-wlcb002-0 on-demand direct nv-action linux-a5-0 linux-a5-wlcb-0 linux-aarch64-a5-0 linux-aarch64-a5-wlcb002-0 linux-aarch64-nightly-a5-0 sh-001 wlcb002 sh-001 wlcb-002 CPU" title="cards: on-demand; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">sh-001</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-wlcb002-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: CPU-only"><span class="target-cluster">wlcb-002</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="sh-001" data-labels="linux-aarch64-nightly-a5-2|linux-aarch64-nightly-a5-4|linux-aarch64-nightly-a5-8|linux-aarch64-nightly-a5-benchmarks-fed-2|linux-aarch64-nightly-a5-benchmarks-fed-4|linux-aarch64-nightly-a5-benchmarks-fed-8|sh-001" data-clusters="wlcb-002" data-models="950DT" data-search="sh-001 linux-aarch64-nightly-a5-benchmarks-fed-{2,4,8} 2/4/8 × npu fed · a5 arc-fedsched-a5 linux-aarch64-nightly-a5-2 linux-aarch64-nightly-a5-4 linux-aarch64-nightly-a5-8 linux-aarch64-nightly-a5-benchmarks-fed-2 linux-aarch64-nightly-a5-benchmarks-fed-4 linux-aarch64-nightly-a5-benchmarks-fed-8 sh-001 sh-001 sh-001 sh-001 wlcb-002 950DT Ascend 950DT" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">sh-001</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-nightly-a5-benchmarks-fed-{2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=1" data-labels="linux-a5-2|linux-a5-2-vllm-bench-p1|linux-a5-4|linux-a5-4-vllm-bench-p1|linux-a5-8|linux-a5-8-vllm-bench-p1|linux-aarch64-a5-2|linux-aarch64-a5-4|linux-aarch64-a5-8|prior=1" data-clusters="wlcb-002" data-models="950DT" data-search="prior=1 linux-a5-{2,4,8}-vllm-bench-p1 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p1 linux-a5-4 linux-a5-4-vllm-bench-p1 linux-a5-8 linux-a5-8-vllm-bench-p1 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=1 prior=1 prior=1 prior=1 wlcb-002 950DT Ascend 950DT" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=1</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-1-vllm-bench-p1|linux-aarch64-a2-2|linux-aarch64-a2-2-vllm-bench-p1|linux-aarch64-a2-4|linux-aarch64-a2-4-vllm-bench-p1|linux-aarch64-a2-8|linux-aarch64-a2-8-vllm-bench-p1|prior=1" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B2|910B3" data-search="prior=1 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p1 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p1 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p1 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p1 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p1 prior=1 prior=1 prior=1 prior=1 prior=1 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B2 910B3 Ascend 910B1 Ascend 910B2 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=1</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: Ascend 910B2 (4 nodes × 8 cards); Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B2, 910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=1" data-labels="linux-aarch64-a3-2|linux-aarch64-a3-2-vllm-bench-p1|linux-aarch64-a3-4|linux-aarch64-a3-4-vllm-bench-p1|prior=1" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=1 linux-aarch64-a3-{2,4}-vllm-bench-p1 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p1 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p1 prior=1 prior=1 prior=1 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=1</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=1" data-labels="linux-aarch64-a2b3-1|linux-aarch64-a2b3-1-vllm-bench-p1|linux-aarch64-a2b3-2|linux-aarch64-a2b3-2-vllm-bench-p1|linux-aarch64-a2b3-4|linux-aarch64-a2b3-4-vllm-bench-p1|linux-aarch64-a2b3-8|linux-aarch64-a2b3-8-vllm-bench-p1|prior=1" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3" data-search="prior=1 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p1 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p1 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p1 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p1 prior=1 prior=1 prior=1 prior=1 prior=1 ascend-hk-001 wlcb-001 karc 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=1</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=1" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-16-vllm-bench-p1|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-2-vllm-bench-p1|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-4-vllm-bench-p1|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-8-vllm-bench-p1|prior=1" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=1 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p1 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p1 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p1 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p1 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p1 prior=1 prior=1 prior=1 prior=1 prior=1 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=1</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=1" data-labels="linux-aarch64-a3-800t-16|linux-aarch64-a3-800t-16-vllm-bench-p1|linux-aarch64-a3-800t-2|linux-aarch64-a3-800t-2-vllm-bench-p1|linux-aarch64-a3-800t-4|linux-aarch64-a3-800t-4-vllm-bench-p1|linux-aarch64-a3-800t-8|linux-aarch64-a3-800t-8-vllm-bench-p1|prior=1" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=1 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p1 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p1 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p1 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p1 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p1 prior=1 prior=1 prior=1 prior=1 prior=1 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=1</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=2" data-labels="linux-a5-2|linux-a5-2-vllm-bench-p2|linux-a5-4|linux-a5-4-vllm-bench-p2|linux-a5-8|linux-a5-8-vllm-bench-p2|linux-aarch64-a5-2|linux-aarch64-a5-4|linux-aarch64-a5-8|prior=2" data-clusters="wlcb-002" data-models="950DT" data-search="prior=2 linux-a5-{2,4,8}-vllm-bench-p2 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p2 linux-a5-4 linux-a5-4-vllm-bench-p2 linux-a5-8 linux-a5-8-vllm-bench-p2 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=2 prior=2 prior=2 prior=2 wlcb-002 950DT Ascend 950DT" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=2" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-1-vllm-bench-p2|linux-aarch64-a2-2|linux-aarch64-a2-2-vllm-bench-p2|linux-aarch64-a2-4|linux-aarch64-a2-4-vllm-bench-p2|linux-aarch64-a2-8|linux-aarch64-a2-8-vllm-bench-p2|prior=2" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B2|910B3" data-search="prior=2 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p2 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p2 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p2 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p2 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p2 prior=2 prior=2 prior=2 prior=2 prior=2 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B2 910B3 Ascend 910B1 Ascend 910B2 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: Ascend 910B2 (4 nodes × 8 cards); Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B2, 910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=2" data-labels="linux-aarch64-a3-2|linux-aarch64-a3-2-vllm-bench-p2|linux-aarch64-a3-4|linux-aarch64-a3-4-vllm-bench-p2|prior=2" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=2 linux-aarch64-a3-{2,4}-vllm-bench-p2 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p2 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p2 prior=2 prior=2 prior=2 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=2" data-labels="linux-aarch64-a2b3-1|linux-aarch64-a2b3-1-vllm-bench-p2|linux-aarch64-a2b3-2|linux-aarch64-a2b3-2-vllm-bench-p2|linux-aarch64-a2b3-4|linux-aarch64-a2b3-4-vllm-bench-p2|linux-aarch64-a2b3-8|linux-aarch64-a2b3-8-vllm-bench-p2|prior=2" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3" data-search="prior=2 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p2 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p2 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p2 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p2 prior=2 prior=2 prior=2 prior=2 prior=2 ascend-hk-001 wlcb-001 karc 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=2" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-16-vllm-bench-p2|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-2-vllm-bench-p2|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-4-vllm-bench-p2|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-8-vllm-bench-p2|prior=2" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=2 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p2 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p2 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p2 prior=2 prior=2 prior=2 prior=2 prior=2 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=2" data-labels="linux-aarch64-a3-800t-16|linux-aarch64-a3-800t-16-vllm-bench-p2|linux-aarch64-a3-800t-2|linux-aarch64-a3-800t-2-vllm-bench-p2|linux-aarch64-a3-800t-4|linux-aarch64-a3-800t-4-vllm-bench-p2|linux-aarch64-a3-800t-8|linux-aarch64-a3-800t-8-vllm-bench-p2|prior=2" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=2 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p2 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p2 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p2 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p2 prior=2 prior=2 prior=2 prior=2 prior=2 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=3" data-labels="linux-a5-2|linux-a5-2-vllm-bench-p3|linux-a5-4|linux-a5-4-vllm-bench-p3|linux-a5-8|linux-a5-8-vllm-bench-p3|linux-aarch64-a5-2|linux-aarch64-a5-4|linux-aarch64-a5-8|prior=3" data-clusters="wlcb-002" data-models="950DT" data-search="prior=3 linux-a5-{2,4,8}-vllm-bench-p3 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p3 linux-a5-4 linux-a5-4-vllm-bench-p3 linux-a5-8 linux-a5-8-vllm-bench-p3 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=3 prior=3 prior=3 prior=3 wlcb-002 950DT Ascend 950DT" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=3</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p3</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=3" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-1-vllm-bench-p3|linux-aarch64-a2-2|linux-aarch64-a2-2-vllm-bench-p3|linux-aarch64-a2-4|linux-aarch64-a2-4-vllm-bench-p3|linux-aarch64-a2-8|linux-aarch64-a2-8-vllm-bench-p3|prior=3" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B2|910B3" data-search="prior=3 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p3 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p3 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p3 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p3 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p3 prior=3 prior=3 prior=3 prior=3 prior=3 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B2 910B3 Ascend 910B1 Ascend 910B2 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=3</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p3</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: Ascend 910B2 (4 nodes × 8 cards); Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B2, 910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=3" data-labels="linux-aarch64-a3-2|linux-aarch64-a3-2-vllm-bench-p3|linux-aarch64-a3-4|linux-aarch64-a3-4-vllm-bench-p3|prior=3" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=3 linux-aarch64-a3-{2,4}-vllm-bench-p3 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p3 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p3 prior=3 prior=3 prior=3 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=3</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p3</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=3" data-labels="linux-aarch64-a2b3-1|linux-aarch64-a2b3-1-vllm-bench-p3|linux-aarch64-a2b3-2|linux-aarch64-a2b3-2-vllm-bench-p3|linux-aarch64-a2b3-4|linux-aarch64-a2b3-4-vllm-bench-p3|linux-aarch64-a2b3-8|linux-aarch64-a2b3-8-vllm-bench-p3|prior=3" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3" data-search="prior=3 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p3 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p3 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p3 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p3 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p3 prior=3 prior=3 prior=3 prior=3 prior=3 ascend-hk-001 wlcb-001 karc 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=3</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p3</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=3" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-16-vllm-bench-p3|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-2-vllm-bench-p3|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-4-vllm-bench-p3|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-8-vllm-bench-p3|prior=3" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=3 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p3 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p3 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p3 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p3 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p3 prior=3 prior=3 prior=3 prior=3 prior=3 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=3</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p3</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=3" data-labels="linux-aarch64-a3-800t-16|linux-aarch64-a3-800t-16-vllm-bench-p3|linux-aarch64-a3-800t-2|linux-aarch64-a3-800t-2-vllm-bench-p3|linux-aarch64-a3-800t-4|linux-aarch64-a3-800t-4-vllm-bench-p3|linux-aarch64-a3-800t-8|linux-aarch64-a3-800t-8-vllm-bench-p3|prior=3" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=3 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p3 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p3 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p3 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p3 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p3 prior=3 prior=3 prior=3 prior=3 prior=3 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=3</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p3</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=4" data-labels="linux-a5-2|linux-a5-2-vllm-bench-p4|linux-a5-4|linux-a5-4-vllm-bench-p4|linux-a5-8|linux-a5-8-vllm-bench-p4|linux-aarch64-a5-2|linux-aarch64-a5-4|linux-aarch64-a5-8|prior=4" data-clusters="wlcb-002" data-models="950DT" data-search="prior=4 linux-a5-{2,4,8}-vllm-bench-p4 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p4 linux-a5-4 linux-a5-4-vllm-bench-p4 linux-a5-8 linux-a5-8-vllm-bench-p4 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=4 prior=4 prior=4 prior=4 wlcb-002 950DT Ascend 950DT" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p4</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=4" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-1-vllm-bench-p4|linux-aarch64-a2-2|linux-aarch64-a2-2-vllm-bench-p4|linux-aarch64-a2-4|linux-aarch64-a2-4-vllm-bench-p4|linux-aarch64-a2-8|linux-aarch64-a2-8-vllm-bench-p4|prior=4" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B2|910B3" data-search="prior=4 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p4 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p4 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p4 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p4 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p4 prior=4 prior=4 prior=4 prior=4 prior=4 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B2 910B3 Ascend 910B1 Ascend 910B2 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p4</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: Ascend 910B2 (4 nodes × 8 cards); Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B2, 910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=4" data-labels="linux-aarch64-a3-2|linux-aarch64-a3-2-vllm-bench-p4|linux-aarch64-a3-4|linux-aarch64-a3-4-vllm-bench-p4|prior=4" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=4 linux-aarch64-a3-{2,4}-vllm-bench-p4 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p4 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p4 prior=4 prior=4 prior=4 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p4</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=4" data-labels="linux-aarch64-a2b3-1|linux-aarch64-a2b3-1-vllm-bench-p4|linux-aarch64-a2b3-2|linux-aarch64-a2b3-2-vllm-bench-p4|linux-aarch64-a2b3-4|linux-aarch64-a2b3-4-vllm-bench-p4|linux-aarch64-a2b3-8|linux-aarch64-a2b3-8-vllm-bench-p4|prior=4" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3" data-search="prior=4 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p4 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p4 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p4 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p4 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p4 prior=4 prior=4 prior=4 prior=4 prior=4 ascend-hk-001 wlcb-001 karc 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p4</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=4" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-16-vllm-bench-p4|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-2-vllm-bench-p4|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-4-vllm-bench-p4|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-8-vllm-bench-p4|prior=4" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=4 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p4 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p4 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p4 prior=4 prior=4 prior=4 prior=4 prior=4 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p4</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=4" data-labels="linux-aarch64-a3-800t-16|linux-aarch64-a3-800t-16-vllm-bench-p4|linux-aarch64-a3-800t-2|linux-aarch64-a3-800t-2-vllm-bench-p4|linux-aarch64-a3-800t-4|linux-aarch64-a3-800t-4-vllm-bench-p4|linux-aarch64-a3-800t-8|linux-aarch64-a3-800t-8-vllm-bench-p4|prior=4" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=4 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p4 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p4 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p4 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p4 prior=4 prior=4 prior=4 prior=4 prior=4 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p4</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=5" data-labels="linux-a5-2|linux-a5-2-vllm-bench-p5|linux-a5-4|linux-a5-4-vllm-bench-p5|linux-a5-8|linux-a5-8-vllm-bench-p5|linux-aarch64-a5-2|linux-aarch64-a5-4|linux-aarch64-a5-8|prior=5" data-clusters="wlcb-002" data-models="950DT" data-search="prior=5 linux-a5-{2,4,8}-vllm-bench-p5 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p5 linux-a5-4 linux-a5-4-vllm-bench-p5 linux-a5-8 linux-a5-8-vllm-bench-p5 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=5 prior=5 prior=5 prior=5 wlcb-002 950DT Ascend 950DT" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=5</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p5</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=5" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-1-vllm-bench-p5|linux-aarch64-a2-2|linux-aarch64-a2-2-vllm-bench-p5|linux-aarch64-a2-4|linux-aarch64-a2-4-vllm-bench-p5|linux-aarch64-a2-8|linux-aarch64-a2-8-vllm-bench-p5|prior=5" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B2|910B3" data-search="prior=5 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p5 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p5 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p5 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p5 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p5 prior=5 prior=5 prior=5 prior=5 prior=5 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B2 910B3 Ascend 910B1 Ascend 910B2 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=5</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p5</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: Ascend 910B2 (4 nodes × 8 cards); Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B2, 910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=5" data-labels="linux-aarch64-a3-2|linux-aarch64-a3-2-vllm-bench-p5|linux-aarch64-a3-4|linux-aarch64-a3-4-vllm-bench-p5|prior=5" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=5 linux-aarch64-a3-{2,4}-vllm-bench-p5 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p5 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p5 prior=5 prior=5 prior=5 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=5</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p5</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=5" data-labels="linux-aarch64-a2b3-1|linux-aarch64-a2b3-1-vllm-bench-p5|linux-aarch64-a2b3-2|linux-aarch64-a2b3-2-vllm-bench-p5|linux-aarch64-a2b3-4|linux-aarch64-a2b3-4-vllm-bench-p5|linux-aarch64-a2b3-8|linux-aarch64-a2b3-8-vllm-bench-p5|prior=5" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3" data-search="prior=5 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p5 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p5 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p5 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p5 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p5 prior=5 prior=5 prior=5 prior=5 prior=5 ascend-hk-001 wlcb-001 karc 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=5</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p5</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=5" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-16-vllm-bench-p5|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-2-vllm-bench-p5|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-4-vllm-bench-p5|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-8-vllm-bench-p5|prior=5" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=5 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p5 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p5 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p5 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p5 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p5 prior=5 prior=5 prior=5 prior=5 prior=5 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=5</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p5</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=5" data-labels="linux-aarch64-a3-800t-16|linux-aarch64-a3-800t-16-vllm-bench-p5|linux-aarch64-a3-800t-2|linux-aarch64-a3-800t-2-vllm-bench-p5|linux-aarch64-a3-800t-4|linux-aarch64-a3-800t-4-vllm-bench-p5|linux-aarch64-a3-800t-8|linux-aarch64-a3-800t-8-vllm-bench-p5|prior=5" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=5 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p5 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p5 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p5 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p5 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p5 prior=5 prior=5 prior=5 prior=5 prior=5 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=5</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p5</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=6" data-labels="linux-a5-2|linux-a5-2-vllm-bench-p6|linux-a5-4|linux-a5-4-vllm-bench-p6|linux-a5-8|linux-a5-8-vllm-bench-p6|linux-aarch64-a5-2|linux-aarch64-a5-4|linux-aarch64-a5-8|prior=6" data-clusters="wlcb-002" data-models="950DT" data-search="prior=6 linux-a5-{2,4,8}-vllm-bench-p6 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p6 linux-a5-4 linux-a5-4-vllm-bench-p6 linux-a5-8 linux-a5-8-vllm-bench-p6 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=6 prior=6 prior=6 prior=6 wlcb-002 950DT Ascend 950DT" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=6</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p6</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=6" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-1-vllm-bench-p6|linux-aarch64-a2-2|linux-aarch64-a2-2-vllm-bench-p6|linux-aarch64-a2-4|linux-aarch64-a2-4-vllm-bench-p6|linux-aarch64-a2-8|linux-aarch64-a2-8-vllm-bench-p6|prior=6" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B2|910B3" data-search="prior=6 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p6 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p6 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p6 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p6 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p6 prior=6 prior=6 prior=6 prior=6 prior=6 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B2 910B3 Ascend 910B1 Ascend 910B2 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=6</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p6</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: Ascend 910B2 (4 nodes × 8 cards); Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B2, 910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=6" data-labels="linux-aarch64-a3-2|linux-aarch64-a3-2-vllm-bench-p6|linux-aarch64-a3-4|linux-aarch64-a3-4-vllm-bench-p6|prior=6" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=6 linux-aarch64-a3-{2,4}-vllm-bench-p6 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p6 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p6 prior=6 prior=6 prior=6 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=6</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p6</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=6" data-labels="linux-aarch64-a2b3-1|linux-aarch64-a2b3-1-vllm-bench-p6|linux-aarch64-a2b3-2|linux-aarch64-a2b3-2-vllm-bench-p6|linux-aarch64-a2b3-4|linux-aarch64-a2b3-4-vllm-bench-p6|linux-aarch64-a2b3-8|linux-aarch64-a2b3-8-vllm-bench-p6|prior=6" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3" data-search="prior=6 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p6 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p6 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p6 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p6 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p6 prior=6 prior=6 prior=6 prior=6 prior=6 ascend-hk-001 wlcb-001 karc 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=6</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p6</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=6" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-16-vllm-bench-p6|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-2-vllm-bench-p6|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-4-vllm-bench-p6|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-8-vllm-bench-p6|prior=6" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=6 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p6 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p6 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p6 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p6 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p6 prior=6 prior=6 prior=6 prior=6 prior=6 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=6</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p6</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=6" data-labels="linux-aarch64-a3-800t-16|linux-aarch64-a3-800t-16-vllm-bench-p6|linux-aarch64-a3-800t-2|linux-aarch64-a3-800t-2-vllm-bench-p6|linux-aarch64-a3-800t-4|linux-aarch64-a3-800t-4-vllm-bench-p6|linux-aarch64-a3-800t-8|linux-aarch64-a3-800t-8-vllm-bench-p6|prior=6" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=6 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p6 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p6 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p6 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p6 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p6 prior=6 prior=6 prior=6 prior=6 prior=6 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=6</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p6</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=7" data-labels="linux-a5-2|linux-a5-2-vllm-bench-p7|linux-a5-4|linux-a5-4-vllm-bench-p7|linux-a5-8|linux-a5-8-vllm-bench-p7|linux-aarch64-a5-2|linux-aarch64-a5-4|linux-aarch64-a5-8|prior=7" data-clusters="wlcb-002" data-models="950DT" data-search="prior=7 linux-a5-{2,4,8}-vllm-bench-p7 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p7 linux-a5-4 linux-a5-4-vllm-bench-p7 linux-a5-8 linux-a5-8-vllm-bench-p7 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=7 prior=7 prior=7 prior=7 wlcb-002 950DT Ascend 950DT" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=7</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p7</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=7" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-1-vllm-bench-p7|linux-aarch64-a2-2|linux-aarch64-a2-2-vllm-bench-p7|linux-aarch64-a2-4|linux-aarch64-a2-4-vllm-bench-p7|linux-aarch64-a2-8|linux-aarch64-a2-8-vllm-bench-p7|prior=7" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B2|910B3" data-search="prior=7 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p7 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p7 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p7 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p7 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p7 prior=7 prior=7 prior=7 prior=7 prior=7 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B2 910B3 Ascend 910B1 Ascend 910B2 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=7</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p7</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: Ascend 910B2 (4 nodes × 8 cards); Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B2, 910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=7" data-labels="linux-aarch64-a3-2|linux-aarch64-a3-2-vllm-bench-p7|linux-aarch64-a3-4|linux-aarch64-a3-4-vllm-bench-p7|prior=7" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=7 linux-aarch64-a3-{2,4}-vllm-bench-p7 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p7 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p7 prior=7 prior=7 prior=7 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=7</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p7</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=7" data-labels="linux-aarch64-a2b3-1|linux-aarch64-a2b3-1-vllm-bench-p7|linux-aarch64-a2b3-2|linux-aarch64-a2b3-2-vllm-bench-p7|linux-aarch64-a2b3-4|linux-aarch64-a2b3-4-vllm-bench-p7|linux-aarch64-a2b3-8|linux-aarch64-a2b3-8-vllm-bench-p7|prior=7" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3" data-search="prior=7 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p7 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p7 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p7 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p7 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p7 prior=7 prior=7 prior=7 prior=7 prior=7 ascend-hk-001 wlcb-001 karc 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=7</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p7</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=7" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-16-vllm-bench-p7|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-2-vllm-bench-p7|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-4-vllm-bench-p7|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-8-vllm-bench-p7|prior=7" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=7 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p7 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p7 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p7 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p7 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p7 prior=7 prior=7 prior=7 prior=7 prior=7 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=7</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p7</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=7" data-labels="linux-aarch64-a3-800t-16|linux-aarch64-a3-800t-16-vllm-bench-p7|linux-aarch64-a3-800t-2|linux-aarch64-a3-800t-2-vllm-bench-p7|linux-aarch64-a3-800t-4|linux-aarch64-a3-800t-4-vllm-bench-p7|linux-aarch64-a3-800t-8|linux-aarch64-a3-800t-8-vllm-bench-p7|prior=7" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=7 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p7 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p7 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p7 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p7 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p7 prior=7 prior=7 prior=7 prior=7 prior=7 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=7</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p7</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=8" data-labels="linux-a5-2|linux-a5-2-vllm-bench-p8|linux-a5-4|linux-a5-4-vllm-bench-p8|linux-a5-8|linux-a5-8-vllm-bench-p8|linux-aarch64-a5-2|linux-aarch64-a5-4|linux-aarch64-a5-8|prior=8" data-clusters="wlcb-002" data-models="950DT" data-search="prior=8 linux-a5-{2,4,8}-vllm-bench-p8 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p8 linux-a5-4 linux-a5-4-vllm-bench-p8 linux-a5-8 linux-a5-8-vllm-bench-p8 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=8 prior=8 prior=8 prior=8 wlcb-002 950DT Ascend 950DT" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=8</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p8</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=8" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-1-vllm-bench-p8|linux-aarch64-a2-2|linux-aarch64-a2-2-vllm-bench-p8|linux-aarch64-a2-4|linux-aarch64-a2-4-vllm-bench-p8|linux-aarch64-a2-8|linux-aarch64-a2-8-vllm-bench-p8|prior=8" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B2|910B3" data-search="prior=8 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p8 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p8 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p8 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p8 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p8 prior=8 prior=8 prior=8 prior=8 prior=8 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B2 910B3 Ascend 910B1 Ascend 910B2 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=8</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p8</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: Ascend 910B2 (4 nodes × 8 cards); Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B2, 910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=8" data-labels="linux-aarch64-a3-2|linux-aarch64-a3-2-vllm-bench-p8|linux-aarch64-a3-4|linux-aarch64-a3-4-vllm-bench-p8|prior=8" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=8 linux-aarch64-a3-{2,4}-vllm-bench-p8 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p8 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p8 prior=8 prior=8 prior=8 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=8</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p8</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=8" data-labels="linux-aarch64-a2b3-1|linux-aarch64-a2b3-1-vllm-bench-p8|linux-aarch64-a2b3-2|linux-aarch64-a2b3-2-vllm-bench-p8|linux-aarch64-a2b3-4|linux-aarch64-a2b3-4-vllm-bench-p8|linux-aarch64-a2b3-8|linux-aarch64-a2b3-8-vllm-bench-p8|prior=8" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3" data-search="prior=8 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p8 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p8 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p8 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p8 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p8 prior=8 prior=8 prior=8 prior=8 prior=8 ascend-hk-001 wlcb-001 karc 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=8</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p8</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=8" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-16-vllm-bench-p8|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-2-vllm-bench-p8|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-4-vllm-bench-p8|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-8-vllm-bench-p8|prior=8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=8 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p8 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p8 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p8 prior=8 prior=8 prior=8 prior=8 prior=8 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=8</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p8</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=8" data-labels="linux-aarch64-a3-800t-16|linux-aarch64-a3-800t-16-vllm-bench-p8|linux-aarch64-a3-800t-2|linux-aarch64-a3-800t-2-vllm-bench-p8|linux-aarch64-a3-800t-4|linux-aarch64-a3-800t-4-vllm-bench-p8|linux-aarch64-a3-800t-8|linux-aarch64-a3-800t-8-vllm-bench-p8|prior=8" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=8 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p8 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p8 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p8 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p8 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p8 prior=8 prior=8 prior=8 prior=8 prior=8 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=8</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p8</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=9" data-labels="linux-a5-2|linux-a5-2-vllm-bench-p9|linux-a5-4|linux-a5-4-vllm-bench-p9|linux-a5-8|linux-a5-8-vllm-bench-p9|linux-aarch64-a5-2|linux-aarch64-a5-4|linux-aarch64-a5-8|prior=9" data-clusters="wlcb-002" data-models="950DT" data-search="prior=9 linux-a5-{2,4,8}-vllm-bench-p9 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p9 linux-a5-4 linux-a5-4-vllm-bench-p9 linux-a5-8 linux-a5-8-vllm-bench-p9 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=9 prior=9 prior=9 prior=9 wlcb-002 950DT Ascend 950DT" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=9</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p9</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=9" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-1-vllm-bench-p9|linux-aarch64-a2-2|linux-aarch64-a2-2-vllm-bench-p9|linux-aarch64-a2-4|linux-aarch64-a2-4-vllm-bench-p9|linux-aarch64-a2-8|linux-aarch64-a2-8-vllm-bench-p9|prior=9" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B2|910B3" data-search="prior=9 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p9 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p9 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p9 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p9 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p9 prior=9 prior=9 prior=9 prior=9 prior=9 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B2 910B3 Ascend 910B1 Ascend 910B2 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=9</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p9</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: Ascend 910B2 (4 nodes × 8 cards); Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B2, 910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=9" data-labels="linux-aarch64-a3-2|linux-aarch64-a3-2-vllm-bench-p9|linux-aarch64-a3-4|linux-aarch64-a3-4-vllm-bench-p9|prior=9" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=9 linux-aarch64-a3-{2,4}-vllm-bench-p9 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p9 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p9 prior=9 prior=9 prior=9 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=9</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p9</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=9" data-labels="linux-aarch64-a2b3-1|linux-aarch64-a2b3-1-vllm-bench-p9|linux-aarch64-a2b3-2|linux-aarch64-a2b3-2-vllm-bench-p9|linux-aarch64-a2b3-4|linux-aarch64-a2b3-4-vllm-bench-p9|linux-aarch64-a2b3-8|linux-aarch64-a2b3-8-vllm-bench-p9|prior=9" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3" data-search="prior=9 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p9 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p9 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p9 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p9 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p9 prior=9 prior=9 prior=9 prior=9 prior=9 ascend-hk-001 wlcb-001 karc 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=9</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p9</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=9" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-16-vllm-bench-p9|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-2-vllm-bench-p9|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-4-vllm-bench-p9|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-8-vllm-bench-p9|prior=9" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=9 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p9 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p9 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p9 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p9 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p9 prior=9 prior=9 prior=9 prior=9 prior=9 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=9</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p9</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=9" data-labels="linux-aarch64-a3-800t-16|linux-aarch64-a3-800t-16-vllm-bench-p9|linux-aarch64-a3-800t-2|linux-aarch64-a3-800t-2-vllm-bench-p9|linux-aarch64-a3-800t-4|linux-aarch64-a3-800t-4-vllm-bench-p9|linux-aarch64-a3-800t-8|linux-aarch64-a3-800t-8-vllm-bench-p9|prior=9" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=9 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p9 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p9 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p9 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p9 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p9 prior=9 prior=9 prior=9 prior=9 prior=9 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=9</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p9</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=10" data-labels="linux-a5-2|linux-a5-2-vllm-bench-p10|linux-a5-4|linux-a5-4-vllm-bench-p10|linux-a5-8|linux-a5-8-vllm-bench-p10|linux-aarch64-a5-2|linux-aarch64-a5-4|linux-aarch64-a5-8|prior=10" data-clusters="wlcb-002" data-models="950DT" data-search="prior=10 linux-a5-{2,4,8}-vllm-bench-p10 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p10 linux-a5-4 linux-a5-4-vllm-bench-p10 linux-a5-8 linux-a5-8-vllm-bench-p10 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=10 prior=10 prior=10 prior=10 wlcb-002 950DT Ascend 950DT" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=10</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p10</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=10" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-1-vllm-bench-p10|linux-aarch64-a2-2|linux-aarch64-a2-2-vllm-bench-p10|linux-aarch64-a2-4|linux-aarch64-a2-4-vllm-bench-p10|linux-aarch64-a2-8|linux-aarch64-a2-8-vllm-bench-p10|prior=10" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B2|910B3" data-search="prior=10 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p10 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p10 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p10 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p10 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p10 prior=10 prior=10 prior=10 prior=10 prior=10 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B2 910B3 Ascend 910B1 Ascend 910B2 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=10</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p10</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: Ascend 910B2 (4 nodes × 8 cards); Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B2, 910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=10" data-labels="linux-aarch64-a3-2|linux-aarch64-a3-2-vllm-bench-p10|linux-aarch64-a3-4|linux-aarch64-a3-4-vllm-bench-p10|prior=10" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=10 linux-aarch64-a3-{2,4}-vllm-bench-p10 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p10 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p10 prior=10 prior=10 prior=10 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=10</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p10</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=10" data-labels="linux-aarch64-a2b3-1|linux-aarch64-a2b3-1-vllm-bench-p10|linux-aarch64-a2b3-2|linux-aarch64-a2b3-2-vllm-bench-p10|linux-aarch64-a2b3-4|linux-aarch64-a2b3-4-vllm-bench-p10|linux-aarch64-a2b3-8|linux-aarch64-a2b3-8-vllm-bench-p10|prior=10" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3" data-search="prior=10 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p10 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p10 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p10 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p10 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p10 prior=10 prior=10 prior=10 prior=10 prior=10 ascend-hk-001 wlcb-001 karc 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=10</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p10</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=10" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-16-vllm-bench-p10|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-2-vllm-bench-p10|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-4-vllm-bench-p10|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-8-vllm-bench-p10|prior=10" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=10 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p10 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p10 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p10 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p10 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p10 prior=10 prior=10 prior=10 prior=10 prior=10 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=10</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p10</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="prior=10" data-labels="linux-aarch64-a3-800t-16|linux-aarch64-a3-800t-16-vllm-bench-p10|linux-aarch64-a3-800t-2|linux-aarch64-a3-800t-2-vllm-bench-p10|linux-aarch64-a3-800t-4|linux-aarch64-a3-800t-4-vllm-bench-p10|linux-aarch64-a3-800t-8|linux-aarch64-a3-800t-8-vllm-bench-p10|prior=10" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=10 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p10 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p10 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p10 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p10 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p10 prior=10 prior=10 prior=10 prior=10 prior=10 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=10</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p10</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-4" data-labels="gy-005|linux-amd64-cpu-4" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-amd64-cpu-4 linux-amd64-cpu-4-gy005 cpu direct nv-action gy-005 linux-amd64-cpu-4 linux-amd64-cpu-4-gy005 linux-amd64-cpu-4 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-4-gy005</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-4" data-labels="cn12-001|linux-amd64-cpu-4" data-clusters="cn12-001" data-models="CPU" data-search="linux-amd64-cpu-4 linux-amd64-cpu-4-cn12-001 cpu direct nv-action cn12-001 linux-amd64-cpu-4 linux-amd64-cpu-4-cn12-001 linux-amd64-cpu-4 cn12-001 CPU" title="cards: cpu; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-4-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-arm64-cpu-4" data-labels="gy-005|linux-aarch64-cpu-4|linux-arm64-cpu-4" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-arm64-cpu-4 linux-aarch64-cpu-4-gy005 cpu direct nv-action gy-005 linux-aarch64-cpu-4 linux-aarch64-cpu-4-gy005 linux-arm64-cpu-4 linux-arm64-cpu-4 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-arm64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-cpu-4-gy005</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-arm64-cpu-4" data-labels="cn12-001|linux-aarch64-cpu-4|linux-arm64-cpu-4" data-clusters="cn12-001" data-models="CPU" data-search="linux-arm64-cpu-4 linux-aarch64-cpu-4-cn12-001 cpu direct nv-action cn12-001 linux-aarch64-cpu-4 linux-aarch64-cpu-4-cn12-001 linux-arm64-cpu-4 linux-arm64-cpu-4 cn12-001 CPU" title="cards: cpu; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-arm64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-cpu-4-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-0" data-labels="linux-aarch64-a2b3-0" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-aarch64-a2b3-0 linux-aarch64-a2b3-0 on-demand direct nv-action linux-aarch64-a2b3-0 linux-aarch64-a2b3-0 ascend-hk-001 CPU" title="cards: on-demand; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-arm64-cpu-32-hk" data-labels="linux-arm64-cpu-32-hk" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-arm64-cpu-32-hk linux-arm64-cpu-32-hk cpu direct nv-action linux-arm64-cpu-32-hk linux-arm64-cpu-32-hk ascend-hk-001 CPU" title="cards: cpu; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-arm64-cpu-32-hk</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-arm64-cpu-8" data-labels="linux-aarch64-cpu-16|linux-aarch64-cpu-8|linux-arm64-cpu-16|linux-arm64-cpu-8" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-arm64-cpu-{8,16} linux-arm64-cpu-{8,16} cpu direct nv-action linux-aarch64-cpu-16 linux-aarch64-cpu-8 linux-arm64-cpu-16 linux-arm64-cpu-8 linux-arm64-cpu-8 linux-arm64-cpu-16 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-arm64-cpu-{8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-1" data-labels="linux-aarch64-a3-800i-1" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-1 linux-aarch64-a3-800i-1 1 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-1 linux-aarch64-a3-800i-1 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 1 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-0" data-labels="gy-005|linux-aarch64-a3-800t-0" data-clusters="cn12-001" data-models="CPU" data-search="linux-aarch64-a3-800t-0 linux-aarch64-a3-800t-0 on-demand direct nv-action gy-005 linux-aarch64-a3-800t-0 linux-aarch64-a3-800t-0 cn12-001 CPU" title="cards: on-demand; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800t-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-8" data-labels="linux-aarch64-a3-16|linux-aarch64-a3-8" data-clusters="cn12-001" data-models="910C 800I" data-search="linux-aarch64-a3-{8,16} linux-aarch64-a3-{8,16} 8/16 × ascend-1980 direct nv-action linux-aarch64-a3-16 linux-aarch64-a3-8 linux-aarch64-a3-8 linux-aarch64-a3-16 cn12-001 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 8/16 × ascend-1980; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-{8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-v-half" data-labels="linux-aarch64-a2b3-v-half" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2b3-v-half linux-aarch64-a2b3-v-half 1 × ascend-1980 direct nv-action linux-aarch64-a2b3-v-half linux-aarch64-a2b3-v-half ascend-hk-001 910B3 Ascend 910B3" title="cards: 1 × ascend-1980; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-v-half</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-910b-1" data-labels="linux-aarch64-910b-1|linux-aarch64-910b-2|linux-aarch64-910b-4|linux-aarch64-910b-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-910b-{1,2,4,8} linux-aarch64-910b-{1,2,4,8} 1/2/4/8 × ascend-1980 direct nv-action linux-aarch64-910b-1 linux-aarch64-910b-2 linux-aarch64-910b-4 linux-aarch64-910b-8 linux-aarch64-910b-1 linux-aarch64-910b-2 linux-aarch64-910b-4 linux-aarch64-910b-8 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-910b-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b1-1" data-labels="linux-aarch64-a2b1-1|linux-aarch64-a2b1-2|linux-aarch64-a2b1-4|linux-aarch64-a2b1-8" data-clusters="gy-001" data-models="910B1" data-search="linux-aarch64-a2b1-{1,2,4,8} linux-aarch64-a2b1-{1,2,4,8} 1/2/4/8 × ascend-1980 direct nv-action linux-aarch64-a2b1-1 linux-aarch64-a2b1-2 linux-aarch64-a2b1-4 linux-aarch64-a2b1-8 linux-aarch64-a2b1-1 linux-aarch64-a2b1-2 linux-aarch64-a2b1-4 linux-aarch64-a2b1-8 gy-001 910B1 Ascend 910B1" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b1-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-v-quarter" data-labels="linux-aarch64-a2b3-v-quarter" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2b3-v-quarter linux-aarch64-a2b3-v-quarter 1 × ascend-1980 direct nv-action linux-aarch64-a2b3-v-quarter linux-aarch64-a2b3-v-quarter ascend-hk-001 910B3 Ascend 910B3" title="cards: 1 × ascend-1980; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-v-quarter</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1-hk-001" data-labels="linux-aarch64-a2-1-hk-001|linux-aarch64-a2-2-hk-001|linux-aarch64-a2-4-hk-001|linux-aarch64-a2-8-hk-001" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2-{1,2,4,8}-hk-001 linux-aarch64-a2-{1,2,4,8}-hk-001 1/2/4/8 × ascend-1980 direct nv-action linux-aarch64-a2-1-hk-001 linux-aarch64-a2-2-hk-001 linux-aarch64-a2-4-hk-001 linux-aarch64-a2-8-hk-001 linux-aarch64-a2-1-hk-001 linux-aarch64-a2-2-hk-001 linux-aarch64-a2-4-hk-001 linux-aarch64-a2-8-hk-001 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}-hk-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b4-1-hk-001" data-labels="linux-aarch64-a2b4-1-hk-001|linux-aarch64-a2b4-2-hk-001|linux-aarch64-a2b4-4-hk-001|linux-aarch64-a2b4-8-hk-001" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2b4-{1,2,4,8}-hk-001 linux-aarch64-a2b4-{1,2,4,8}-hk-001 1/2/4/8 × ascend-1980 direct nv-action linux-aarch64-a2b4-1-hk-001 linux-aarch64-a2b4-2-hk-001 linux-aarch64-a2b4-4-hk-001 linux-aarch64-a2b4-8-hk-001 linux-aarch64-a2b4-1-hk-001 linux-aarch64-a2b4-2-hk-001 linux-aarch64-a2b4-4-hk-001 linux-aarch64-a2b4-8-hk-001 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b4-{1,2,4,8}-hk-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-nightly-a2b3-1" data-labels="linux-aarch64-nightly-a2b3-1|linux-aarch64-nightly-a2b3-2|linux-aarch64-nightly-a2b3-4|linux-aarch64-nightly-a2b3-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-nightly-a2b3-{1,2,4,8} linux-aarch64-nightly-a2b3-{1,2,4,8} 1/2/4/8 × ascend-1980 direct nv-action linux-aarch64-nightly-a2b3-1 linux-aarch64-nightly-a2b3-2 linux-aarch64-nightly-a2b3-4 linux-aarch64-nightly-a2b3-8 linux-aarch64-nightly-a2b3-1 linux-aarch64-nightly-a2b3-2 linux-aarch64-nightly-a2b3-4 linux-aarch64-nightly-a2b3-8 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-nightly-a2b3-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-cpu-1" data-labels="linux-amd64-cpu-1-hk|linux-amd64-cpu-16|linux-amd64-cpu-16-hk|linux-amd64-cpu-2-hk|linux-amd64-cpu-32-hk|linux-amd64-cpu-4-hk|linux-amd64-cpu-8-hk|linux-cpu-1|linux-cpu-16|linux-cpu-2|linux-cpu-4|linux-cpu-8" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-cpu-1 / linux-cpu-2 / linux-cpu-4 / linux-cpu-8 / linux-cpu-16 / linux-amd64-cpu-32-hk linux-amd64-cpu-{1,2,4,8,16,32}-hk cpu direct nv-action linux-amd64-cpu-1-hk linux-amd64-cpu-16 linux-amd64-cpu-16-hk linux-amd64-cpu-2-hk linux-amd64-cpu-32-hk linux-amd64-cpu-4-hk linux-amd64-cpu-8-hk linux-cpu-1 linux-cpu-16 linux-cpu-2 linux-cpu-4 linux-cpu-8 linux-cpu-1 linux-cpu-2 linux-cpu-4 linux-cpu-8 linux-cpu-16 linux-amd64-cpu-32-hk ascend-hk-001 CPU" title="cards: cpu; direct; namespace: nv-action">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-cpu-1 / linux-cpu-2 / linux-cpu-4 / linux-cpu-8 / linux-cpu-16 / linux-amd64-cpu-32-hk</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-{1,2,4,8,16,32}-hk</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a3-n</code></div>
    </div>
  </div>

  <div class="project-row" data-name="org:ascend-gha-runners">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">org:ascend-gha-runners</span>
        <span class="project-count">30 groups · 36 runners</span>
      </button>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="wlcb" data-labels="linux-aarch64-a2-0|linux-aarch64-a2-0-wlcb001|wlcb|wlcb-001" data-clusters="wlcb-001" data-models="CPU" data-search="wlcb linux-aarch64-a2-0-wlcb001 on-demand direct ascend-gha-runners linux-aarch64-a2-0 linux-aarch64-a2-0-wlcb001 wlcb wlcb-001 wlcb wlcb-001 CPU" title="cards: on-demand; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">wlcb</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-0-wlcb001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-001: CPU-only"><span class="target-cluster">wlcb-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="wlcb" data-labels="linux-aarch64-a2|linux-aarch64-a2-1|linux-aarch64-a2-1-wlcb001|wlcb|wlcb-001" data-clusters="ascend-hk-001" data-models="910B3" data-search="wlcb linux-aarch64-a2-1-wlcb001 1 × ascend-1980 direct ascend-gha-runners-hk-001 linux-aarch64-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-wlcb001 wlcb wlcb-001 wlcb ascend-hk-001 910B3 Ascend 910B3" title="cards: 1 × ascend-1980; direct; namespace: ascend-gha-runners-hk-001">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">wlcb</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-1-wlcb001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="sh-001" data-labels="linux-aarch64-a5|linux-aarch64-a5-2|linux-aarch64-a5-2-sh001|linux-aarch64-a5-org-fed-2|sh-001|wlcb002" data-clusters="wlcb-002" data-models="950DT" data-search="sh-001 linux-aarch64-a5-org-fed-2 2 × npu fed · a5 arc-fedsched-a5 linux-aarch64-a5 linux-aarch64-a5-2 linux-aarch64-a5-2-sh001 linux-aarch64-a5-org-fed-2 sh-001 wlcb002 sh-001 wlcb-002 950DT Ascend 950DT" title="cards: 2 × npu; fed · a5; namespace: arc-fedsched-a5">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">sh-001</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-org-fed-2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
    <div class="runner-row" data-label="sh-001" data-labels="linux-aarch64-a5-0|linux-aarch64-a5-0-sh001|linux-aarch64-a5-0-wlcb002|linux-aarch64-a5-wlcb002-0|sh-001|wlcb002" data-clusters="wlcb-002" data-models="CPU" data-search="sh-001 linux-aarch64-a5-wlcb002-0 on-demand direct ascend-gha-runners linux-aarch64-a5-0 linux-aarch64-a5-0-sh001 linux-aarch64-a5-0-wlcb002 linux-aarch64-a5-wlcb002-0 sh-001 wlcb002 sh-001 wlcb-002 CPU" title="cards: on-demand; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">sh-001</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-wlcb002-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: CPU-only"><span class="target-cluster">wlcb-002</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="sz-lab" data-labels="linux-aarch64-a2|linux-aarch64-a2-1|linux-aarch64-a2-1-sz-lab|sz-lab" data-clusters="ascend-hk-001" data-models="910B3" data-search="sz-lab linux-aarch64-a2-1-sz-lab 1 × ascend-1980 direct ascend-gha-runners-hk-001 linux-aarch64-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-sz-lab sz-lab sz-lab ascend-hk-001 910B3 Ascend 910B3" title="cards: 1 × ascend-1980; direct; namespace: ascend-gha-runners-hk-001">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">sz-lab</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-1-sz-lab</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-a5" data-labels="linux-amd64-a5|linux-amd64-a5-2|linux-amd64-a5-2-sh002|sh-002" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5 linux-amd64-a5-2-sh002 2 × npu direct ascend-gha-runners linux-amd64-a5 linux-amd64-a5-2 linux-amd64-a5-2-sh002 sh-002 linux-amd64-a5 sh-002 950PR Ascend 950PR" title="cards: 2 × npu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-a5-2-sh002</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2" data-labels="gy-001|linux-aarch64-a2|linux-aarch64-a2-1|linux-aarch64-a2-1-gy001" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2 linux-aarch64-a2-1-gy001 1 × ascend-1980 direct ascend-gha-runners-hk-001 gy-001 linux-aarch64-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-gy001 linux-aarch64-a2 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1 × ascend-1980; direct; namespace: ascend-gha-runners-hk-001">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-1-gy001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3" data-labels="gy-004|linux-aarch64-a3|linux-aarch64-a3-2|linux-aarch64-a3-2-gy004" data-clusters="openmerlin-guiyang-004" data-models="910C 800T" data-search="linux-aarch64-a3 linux-aarch64-a3-2-gy004 2 × ascend-1980 direct ascend-gha-runners gy-004 linux-aarch64-a3 linux-aarch64-a3-2 linux-aarch64-a3-2-gy004 linux-aarch64-a3 openmerlin-guiyang-004 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-2-gy004</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3" data-labels="gy-005|linux-aarch64-a3|linux-aarch64-a3-2|linux-aarch64-a3-2-gy005" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3 linux-aarch64-a3-2-gy005 2 × ascend-1980 direct ascend-gha-runners gy-005 linux-aarch64-a3 linux-aarch64-a3-2 linux-aarch64-a3-2-gy005 linux-aarch64-a3 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-2-gy005</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3" data-labels="aiframework|linux-aarch64-a3|linux-aarch64-a3-2|linux-aarch64-a3-2-aiframe" data-clusters="aiframework" data-models="910C 800I" data-search="linux-aarch64-a3 linux-aarch64-a3-2-aiframe 2 × ascend-1980 direct ascend-gha-runners aiframework linux-aarch64-a3 linux-aarch64-a3-2 linux-aarch64-a3-2-aiframe linux-aarch64-a3 aiframework 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-2-aiframe</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3" data-labels="cn12-001|linux-aarch64-a3|linux-aarch64-a3-2|linux-aarch64-a3-2-cn12-001" data-clusters="cn12-001" data-models="910C 800I" data-search="linux-aarch64-a3 linux-aarch64-a3-2-cn12-001 2 × ascend-1980 direct ascend-gha-runners cn12-001 linux-aarch64-a3 linux-aarch64-a3-2 linux-aarch64-a3-2-cn12-001 linux-aarch64-a3 cn12-001 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-2-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3" data-labels="linux-aarch64-a3|linux-aarch64-a3-2|linux-aarch64-a3-2-mind-third|mind-third-ci" data-clusters="mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3 linux-aarch64-a3-2-mind-third 2 × ascend-1980 direct ascend-gha-runners linux-aarch64-a3 linux-aarch64-a3-2 linux-aarch64-a3-2-mind-third mind-third-ci linux-aarch64-a3 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-2-mind-third</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-a5-0" data-labels="linux-amd64-a5-0|linux-amd64-a5-0-sh002|sh-002" data-clusters="sh-002" data-models="CPU" data-search="linux-amd64-a5-0 linux-amd64-a5-0-sh002 on-demand direct ascend-gha-runners linux-amd64-a5-0 linux-amd64-a5-0-sh002 sh-002 linux-amd64-a5-0 sh-002 CPU" title="cards: on-demand; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-0</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-a5-0-sh002</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: CPU-only"><span class="target-cluster">sh-002</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-1" data-labels="linux-amd64-cpu-1" data-clusters="openmerlin-guiyang-006" data-models="CPU" data-search="linux-amd64-cpu-1 linux-amd64-cpu-1 cpu direct ascend-gha-runners linux-amd64-cpu-1 linux-amd64-cpu-1 openmerlin-guiyang-006 CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-006: CPU-only"><span class="target-cluster">openmerlin-guiyang-006</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-2" data-labels="gy-001|linux-amd64-cpu-2|linux-amd64-cpu-2-gy001" data-clusters="gy-001" data-models="CPU" data-search="linux-amd64-cpu-2 linux-amd64-cpu-2-gy001 cpu direct ascend-gha-runners gy-001 linux-amd64-cpu-2 linux-amd64-cpu-2-gy001 linux-amd64-cpu-2 gy-001 CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-2-gy001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="gy-001: CPU-only"><span class="target-cluster">gy-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-2" data-labels="gy-006|linux-amd64-cpu-2|linux-amd64-cpu-2-gy006" data-clusters="openmerlin-guiyang-006" data-models="CPU" data-search="linux-amd64-cpu-2 linux-amd64-cpu-2-gy006 cpu direct ascend-gha-runners gy-006 linux-amd64-cpu-2 linux-amd64-cpu-2-gy006 linux-amd64-cpu-2 openmerlin-guiyang-006 CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-2-gy006</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-006: CPU-only"><span class="target-cluster">openmerlin-guiyang-006</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-2" data-labels="hk-001|linux-amd64-cpu-2|linux-amd64-cpu-2-hk001" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-amd64-cpu-2 linux-amd64-cpu-2-hk001 cpu direct ascend-gha-runners-hk-001 hk-001 linux-amd64-cpu-2 linux-amd64-cpu-2-hk001 linux-amd64-cpu-2 ascend-hk-001 CPU" title="cards: cpu; direct; namespace: ascend-gha-runners-hk-001">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-2-hk001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-2" data-labels="aiframework|linux-amd64-cpu-2|linux-amd64-cpu-2-aiframe" data-clusters="aiframework" data-models="CPU" data-search="linux-amd64-cpu-2 linux-amd64-cpu-2-aiframe cpu direct ascend-gha-runners aiframework linux-amd64-cpu-2 linux-amd64-cpu-2-aiframe linux-amd64-cpu-2 aiframework CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-2-aiframe</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: CPU-only"><span class="target-cluster">aiframework</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-2" data-labels="linux-amd64-cpu-2|linux-amd64-cpu-2-mind-third|mind-third-ci" data-clusters="mind-third-ci" data-models="CPU" data-search="linux-amd64-cpu-2 linux-amd64-cpu-2-mind-third cpu direct ascend-gha-runners linux-amd64-cpu-2 linux-amd64-cpu-2-mind-third mind-third-ci linux-amd64-cpu-2 mind-third-ci CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-2-mind-third</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="mind-third-ci: CPU-only"><span class="target-cluster">mind-third-ci</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-4" data-labels="gy-004|linux-amd64-cpu-4|linux-amd64-cpu-4-gy004" data-clusters="openmerlin-guiyang-004" data-models="CPU" data-search="linux-amd64-cpu-4 linux-amd64-cpu-4-gy004 cpu direct ascend-gha-runners gy-004 linux-amd64-cpu-4 linux-amd64-cpu-4-gy004 linux-amd64-cpu-4 openmerlin-guiyang-004 CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-4-gy004</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: CPU-only"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-4" data-labels="cn12-001|linux-amd64-cpu-4|linux-amd64-cpu-4-cn12-001" data-clusters="cn12-001" data-models="CPU" data-search="linux-amd64-cpu-4 linux-amd64-cpu-4-cn12-001 cpu direct ascend-gha-runners cn12-001 linux-amd64-cpu-4 linux-amd64-cpu-4-cn12-001 linux-amd64-cpu-4 cn12-001 CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-4-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-8" data-labels="gy-005|linux-amd64-cpu-8|linux-amd64-cpu-8-gy005" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-amd64-cpu-8 linux-amd64-cpu-8-gy005 cpu direct ascend-gha-runners gy-005 linux-amd64-cpu-8 linux-amd64-cpu-8-gy005 linux-amd64-cpu-8 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-8</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-8-gy005</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-arm64-npu-1" data-labels="linux-arm64-npu-1" data-clusters="openmerlin-guiyang-006" data-models="910B4" data-search="linux-arm64-npu-1 linux-arm64-npu-1 1 × ascend-1980 direct ascend-gha-runners linux-arm64-npu-1 linux-arm64-npu-1 openmerlin-guiyang-006 910B4 Ascend 910B4" title="cards: 1 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-arm64-npu-1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-006: Ascend 910B4 (1 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-006</span><span class="target-models">910B4</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-verl-a3" data-labels="linux-amd64-verl-a3" data-clusters="mind-third-ci" data-models="CPU" data-search="linux-amd64-verl-a3 linux-amd64-verl-a3 cpu direct ascend-gha-runners linux-amd64-verl-a3 linux-amd64-verl-a3 mind-third-ci CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-verl-a3</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="mind-third-ci: CPU-only"><span class="target-cluster">mind-third-ci</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-arm64-npu-1-test" data-labels="linux-arm64-npu-1-test" data-clusters="openmerlin-guiyang-006" data-models="910B4" data-search="linux-arm64-npu-1-test linux-arm64-npu-1-test 1 × ascend-1980 direct ascend-gha-runners linux-arm64-npu-1-test linux-arm64-npu-1-test openmerlin-guiyang-006 910B4 Ascend 910B4" title="cards: 1 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-arm64-npu-1-test</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-006: Ascend 910B4 (1 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-006</span><span class="target-models">910B4</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-test-0-label" data-labels="cn12-001|linux-aarch64-a3-test-0-label" data-clusters="cn12-001" data-models="CPU" data-search="linux-aarch64-a3-test-0-label linux-aarch64-a3-0-sgl on-demand direct ascend-gha-runners cn12-001 linux-aarch64-a3-0-sgl linux-aarch64-a3-test-0-label linux-aarch64-a3-test-0-label cn12-001 CPU" title="cards: on-demand; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-test-0-label</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-0-sgl</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-a5-0-sh002-sglang" data-labels="linux-amd64-a5-0-sh002-sglang|sh-002" data-clusters="sh-002" data-models="CPU" data-search="linux-amd64-a5-0-sh002-sglang linux-amd64-a5-0-sh002-sglang on-demand direct ascend-gha-runners linux-amd64-a5-0-sh002-sglang sh-002 linux-amd64-a5-0-sh002-sglang sh-002 CPU" title="cards: on-demand; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-0-sh002-sglang</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: CPU-only"><span class="target-cluster">sh-002</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-4-karpenter-test" data-labels="gy-006|linux-amd64-cpu-4-karpenter-test|linux-amd64-cpu-4-karpenter-test-gy006" data-clusters="openmerlin-guiyang-006" data-models="CPU" data-search="linux-amd64-cpu-4-karpenter-test linux-amd64-cpu-4-karpenter-test-gy006 cpu direct ascend-gha-runners gy-006 linux-amd64-cpu-4-karpenter-test linux-amd64-cpu-4-karpenter-test-gy006 linux-amd64-cpu-4-karpenter-test openmerlin-guiyang-006 CPU" title="cards: cpu; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-4-karpenter-test</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-4-karpenter-test-gy006</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-006: CPU-only"><span class="target-cluster">openmerlin-guiyang-006</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-test-2-label" data-labels="cn12-001|linux-aarch64-a3-test-16-label|linux-aarch64-a3-test-2-label|linux-aarch64-a3-test-4-label|linux-aarch64-a3-test-8-label" data-clusters="cn12-001" data-models="910C 800I" data-search="linux-aarch64-a3-test-{2,4,8,16}-label linux-aarch64-a3-{2,4,8,16}-sgl 2/4/8/16 × ascend-1980 direct ascend-gha-runners cn12-001 linux-aarch64-a3-16-sgl linux-aarch64-a3-2-sgl linux-aarch64-a3-4-sgl linux-aarch64-a3-8-sgl linux-aarch64-a3-test-16-label linux-aarch64-a3-test-2-label linux-aarch64-a3-test-4-label linux-aarch64-a3-test-8-label linux-aarch64-a3-test-2-label linux-aarch64-a3-test-4-label linux-aarch64-a3-test-8-label linux-aarch64-a3-test-16-label cn12-001 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-test-{2,4,8,16}-label</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4,8,16}-sgl</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2" data-labels="gy-006|linux-aarch64-a2|linux-aarch64-a2-1|linux-aarch64-a2-1-gy006|linux-aarch64-a2-2|linux-aarch64-a2-2-gy006|linux-aarch64-a2-4|linux-aarch64-a2-4-gy006|linux-aarch64-a2-8|linux-aarch64-a2-8-gy006" data-clusters="openmerlin-guiyang-006" data-models="910B4" data-search="linux-aarch64-a2 / linux-aarch64-a2-2 / linux-aarch64-a2-4 / linux-aarch64-a2-8 linux-aarch64-a2-{1,2,4,8}-gy006 1/2/4/8 × ascend-1980 direct ascend-gha-runners gy-006 linux-aarch64-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-gy006 linux-aarch64-a2-2 linux-aarch64-a2-2-gy006 linux-aarch64-a2-4 linux-aarch64-a2-4-gy006 linux-aarch64-a2-8 linux-aarch64-a2-8-gy006 linux-aarch64-a2 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 openmerlin-guiyang-006 910B4 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: ascend-gha-runners">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2 / linux-aarch64-a2-2 / linux-aarch64-a2-4 / linux-aarch64-a2-8</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-gy006</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-006: Ascend 910B4 (1 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-006</span><span class="target-models">910B4</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>ascend-gha-runners</code></div>
    </div>
  </div>

  <div class="project-row" data-name="org:cosdt">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">org:cosdt</span>
        <span class="project-count">2 groups · 3 runners</span>
      </button>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2-0" data-labels="linux-aarch64-a2-0" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-aarch64-a2-0 linux-aarch64-a2-0 on-demand direct cosdt linux-aarch64-a2-0 linux-aarch64-a2-0 ascend-hk-001 CPU" title="cards: on-demand; direct; namespace: cosdt">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2-{1,2} linux-aarch64-a2-{1,2} 1/2 × ascend-1980 direct cosdt linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-1 linux-aarch64-a2-2 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2 × ascend-1980; direct; namespace: cosdt">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>cosdt</code></div>
    </div>
  </div>

  <div class="project-row" data-name="org:cosdt-ci-test">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">org:cosdt-ci-test</span>
        <span class="project-count">2 groups · 8 runners</span>
      </button>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8" data-clusters="gy-001" data-models="910B1|910B4" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-{1,2,4,8} 1/2/4/8 × ascend-1980 direct cosdt-ci-test linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 gy-001 910B1 910B4 Ascend 910B1 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: cosdt-ci-test">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="cn12-001|linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-8" data-clusters="cn12-001" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-{2,4,8,16}-cn12-001 2/4/8/16 × ascend-1980 direct cosdt-ci-test cn12-001 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 cn12-001 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; direct; namespace: cosdt-ci-test">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>cosdt-ci-test</code></div>
    </div>
  </div>

  <div class="project-row" data-name="org:opensourceways">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">org:opensourceways</span>
        <span class="project-count">3 groups · 6 runners</span>
      </button>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="gy006" data-labels="gy006|linux-amd64-cpu-4" data-clusters="openmerlin-guiyang-006" data-models="CPU" data-search="gy006 linux-amd64-cpu-4-buildkit-gy006 cpu direct opensourceways gy006 linux-amd64-cpu-4 linux-amd64-cpu-4-buildkit-gy006 gy006 openmerlin-guiyang-006 CPU" title="cards: cpu; direct; namespace: opensourceways">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">gy006</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-4-buildkit-gy006</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-006: CPU-only"><span class="target-cluster">openmerlin-guiyang-006</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="gy006" data-labels="gy006|linux-aarch64-cpu-4" data-clusters="openmerlin-guiyang-006" data-models="CPU" data-search="gy006 linux-aarch64-cpu-4-buildkit-gy006 cpu direct opensourceways gy006 linux-aarch64-cpu-4 linux-aarch64-cpu-4-buildkit-gy006 gy006 openmerlin-guiyang-006 CPU" title="cards: cpu; direct; namespace: opensourceways">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">gy006</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-cpu-4-buildkit-gy006</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-006: CPU-only"><span class="target-cluster">openmerlin-guiyang-006</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8" data-clusters="gy-001" data-models="910B1|910B4" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-{1,2,4,8} 1/2/4/8 × ascend-1980 direct opensourceways linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 gy-001 910B1 910B4 Ascend 910B1 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: opensourceways">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>opensourceways</code></div>
    </div>
  </div>

  <div class="project-row" data-name="org:vllm-ascend">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">org:vllm-ascend</span>
        <span class="project-count">4 runners</span>
      </button>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-amd64-cpu-4" data-labels="gy-005|linux-amd64-cpu-4" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-amd64-cpu-4 linux-amd64-cpu-4-gy005 cpu direct vllm-ascend gy-005 linux-amd64-cpu-4 linux-amd64-cpu-4-gy005 linux-amd64-cpu-4 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-4-gy005</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-4" data-labels="cn12-001|linux-amd64-cpu-4" data-clusters="cn12-001" data-models="CPU" data-search="linux-amd64-cpu-4 linux-amd64-cpu-4-cn12-001 cpu direct vllm-ascend cn12-001 linux-amd64-cpu-4 linux-amd64-cpu-4-cn12-001 linux-amd64-cpu-4 cn12-001 CPU" title="cards: cpu; direct; namespace: vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-4-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-cpu-4" data-labels="gy-005|linux-aarch64-cpu-4" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-aarch64-cpu-4 linux-aarch64-cpu-4-gy005 cpu direct vllm-ascend gy-005 linux-aarch64-cpu-4 linux-aarch64-cpu-4-gy005 linux-aarch64-cpu-4 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-cpu-4-gy005</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-cpu-4" data-labels="cn12-001|linux-aarch64-cpu-4" data-clusters="cn12-001" data-models="CPU" data-search="linux-aarch64-cpu-4 linux-aarch64-cpu-4-cn12-001 cpu direct vllm-ascend cn12-001 linux-aarch64-cpu-4 linux-aarch64-cpu-4-cn12-001 linux-aarch64-cpu-4 cn12-001 CPU" title="cards: cpu; direct; namespace: vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-cpu-4-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>vllm-ascend</code></div>
    </div>
  </div>

  <div class="project-row" data-name="pt-ecosystem/flash-linear-attention-dev">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">pt-ecosystem/flash-linear-attention-dev</span>
        <span class="project-count">1 group · 4 runners</span>
      </button>
      <a class="project-link" href="https://github.com/pt-ecosystem/flash-linear-attention-dev" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-{1,2,4,8} 1/2/4/8 × ascend-1980 direct pt-ecosystem-flash-linear-attention-dev linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: pt-ecosystem-flash-linear-attention-dev">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>pt-ecosystem-flash-linear-attention-dev</code></div>
    </div>
  </div>

  <div class="project-row" data-name="sgl-project/sgl-kernel-npu">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">sgl-project/sgl-kernel-npu</span>
        <span class="project-count">8 groups · 23 runners</span>
      </button>
      <a class="project-link" href="https://github.com/sgl-project/sgl-kernel-npu" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2-0" data-labels="linux-aarch64-a2-0" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-aarch64-a2-0 linux-aarch64-a2-0 on-demand direct sgl-kernel-npu linux-aarch64-a2-0 linux-aarch64-a2-0 ascend-hk-001 CPU" title="cards: on-demand; direct; namespace: sgl-kernel-npu">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-a5-1" data-labels="linux-amd64-a5-1|linux-amd64-a5-2|linux-amd64-a5-4|linux-amd64-a5-8|sh-002" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5-{1,2,4,8} linux-amd64-a5-{1,2,4,8} 1/2/4/8 × npu direct sgl-kernel-npu linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 950PR Ascend 950PR" title="cards: 1/2/4/8 × npu; direct; namespace: sgl-kernel-npu">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-a5-1-tilelang" data-labels="linux-amd64-a5-1-tilelang|sh-002" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5-1-tilelang linux-amd64-a5-1-tilelang-sh-002 1 × npu direct sgl-kernel-npu linux-amd64-a5-1-tilelang linux-amd64-a5-1-tilelang-sh-002 sh-002 linux-amd64-a5-1-tilelang sh-002 950PR Ascend 950PR" title="cards: 1 × npu; direct; namespace: sgl-kernel-npu">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-1-tilelang</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-a5-1-tilelang-sh-002</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-{1,2,4,8} 1/2/4/8 × ascend-1980 direct sgl-kernel-npu linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: sgl-kernel-npu">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2" data-labels="linux-aarch64-a3-16|linux-aarch64-a3-16-|linux-aarch64-a3-2|linux-aarch64-a3-2-|linux-aarch64-a3-4|linux-aarch64-a3-4-|linux-aarch64-a3-8|linux-aarch64-a3-8-|linux-aarch64-a3-sgl-kernel-fed-16|linux-aarch64-a3-sgl-kernel-fed-2|linux-aarch64-a3-sgl-kernel-fed-4|linux-aarch64-a3-sgl-kernel-fed-8" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="linux-aarch64-a3-{2,4,8,16} linux-aarch64-a3-sgl-kernel-fed-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-16 linux-aarch64-a3-16- linux-aarch64-a3-2 linux-aarch64-a3-2- linux-aarch64-a3-4 linux-aarch64-a3-4- linux-aarch64-a3-8 linux-aarch64-a3-8- linux-aarch64-a3-sgl-kernel-fed-16 linux-aarch64-a3-sgl-kernel-fed-2 linux-aarch64-a3-sgl-kernel-fed-4 linux-aarch64-a3-sgl-kernel-fed-8 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-16 aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-sgl-kernel-fed-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-sgl-kernel-fed-16|linux-aarch64-a3-800i-sgl-kernel-fed-2|linux-aarch64-a3-800i-sgl-kernel-fed-4|linux-aarch64-a3-800i-sgl-kernel-fed-8|linux-aarch64-a3-800i-sgl-kernel-feds-16|linux-aarch64-a3-800i-sgl-kernel-feds-2|linux-aarch64-a3-800i-sgl-kernel-feds-4|linux-aarch64-a3-800i-sgl-kernel-feds-8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-sgl-kernel-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-sgl-kernel-fed-16 linux-aarch64-a3-800i-sgl-kernel-fed-2 linux-aarch64-a3-800i-sgl-kernel-fed-4 linux-aarch64-a3-800i-sgl-kernel-fed-8 linux-aarch64-a3-800i-sgl-kernel-feds-16 linux-aarch64-a3-800i-sgl-kernel-feds-2 linux-aarch64-a3-800i-sgl-kernel-feds-4 linux-aarch64-a3-800i-sgl-kernel-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-sgl-kernel-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-2" data-labels="linux-aarch64-a3-800t-16|linux-aarch64-a3-800t-2|linux-aarch64-a3-800t-4|linux-aarch64-a3-800t-8|linux-aarch64-a3-800t-sgl-kernel-fed-16|linux-aarch64-a3-800t-sgl-kernel-fed-2|linux-aarch64-a3-800t-sgl-kernel-fed-4|linux-aarch64-a3-800t-sgl-kernel-fed-8|linux-aarch64-a3-800t-sgl-kernel-feds-16|linux-aarch64-a3-800t-sgl-kernel-feds-2|linux-aarch64-a3-800t-sgl-kernel-feds-4|linux-aarch64-a3-800t-sgl-kernel-feds-8" data-clusters="openmerlin-guiyang-004" data-models="910C 800T" data-search="linux-aarch64-a3-800t-{2,4,8,16} linux-aarch64-a3-800t-sgl-kernel-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-sgl-kernel-fed-16 linux-aarch64-a3-800t-sgl-kernel-fed-2 linux-aarch64-a3-800t-sgl-kernel-fed-4 linux-aarch64-a3-800t-sgl-kernel-fed-8 linux-aarch64-a3-800t-sgl-kernel-feds-16 linux-aarch64-a3-800t-sgl-kernel-feds-2 linux-aarch64-a3-800t-sgl-kernel-feds-4 linux-aarch64-a3-800t-sgl-kernel-feds-8 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-16 openmerlin-guiyang-004 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800t-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-sgl-kernel-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-sgl-kernel-test-feds-16" data-labels="linux-aarch64-a3-800i-sgl-kernel-test-feds-16" data-clusters="openmerlin-guiyang-004 openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3-800i-sgl-kernel-test-feds-16 linux-aarch64-a3-800i-sgl-kernel-test-feds-16 16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-sgl-kernel-test-feds-16 linux-aarch64-a3-800i-sgl-kernel-test-feds-16 openmerlin-guiyang-004 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-sgl-kernel-test-feds-16</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a3-n</code></div>
    </div>
  </div>

  <div class="project-row" data-name="sgl-project/sglang">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">sgl-project/sglang</span>
        <span class="project-count">11 groups · 34 runners</span>
      </button>
      <a class="project-link" href="https://github.com/sgl-project/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="gy004" data-labels="gy004|linux-amd64-cpu-test-8" data-clusters="openmerlin-guiyang-004" data-models="CPU" data-search="gy004 linux-amd64-cpu-test-8 cpu direct sgl-project gy004 linux-amd64-cpu-test-8 gy004 openmerlin-guiyang-004 CPU" title="cards: cpu; direct; namespace: sgl-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">gy004</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-test-8</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: CPU-only"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="a3-752t" data-labels="a3-752t|linux-aarch64-a3-16|linux-aarch64-a3-2|linux-aarch64-a3-4|linux-aarch64-a3-8" data-clusters="openmerlin-guiyang-004" data-models="910C 800T" data-search="a3-752t linux-aarch64-a3-{2,4,8,16} 2/4/8/16 × ascend-1980 direct sgl-project a3-752t linux-aarch64-a3-16 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 a3-752t a3-752t a3-752t a3-752t openmerlin-guiyang-004 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; direct; namespace: sgl-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">a3-752t</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-test-16-" data-labels="linux-aarch64-a3-test-16-" data-clusters="cn12-001" data-models="910C 800I" data-search="linux-aarch64-a3-test-16 linux-aarch64-a3-test-16-cn12-001 16 × ascend-1980 direct sgl-project-sglang linux-aarch64-a3-test-16- linux-aarch64-a3-test-16-cn12-001 linux-aarch64-a3-test-16 cn12-001 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 16 × ascend-1980; direct; namespace: sgl-project-sglang">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-test-16</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-test-16-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-a5-1" data-labels="linux-amd64-a5-1|linux-amd64-a5-2|linux-amd64-a5-4|linux-amd64-a5-8|sh-002" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5-{1,2,4,8} linux-amd64-a5-{1,2,4,8} 1/2/4/8 × npu direct sgl-project linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 950PR Ascend 950PR" title="cards: 1/2/4/8 × npu; direct; namespace: sgl-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-{1,2,4,8} 1/2/4/8 × ascend-1980 direct sgl-project linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: sgl-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2-" data-labels="linux-aarch64-a3-16-|linux-aarch64-a3-2-|linux-aarch64-a3-4-|linux-aarch64-a3-8-|linux-aarch64-a3-sglang-fed-16|linux-aarch64-a3-sglang-fed-2|linux-aarch64-a3-sglang-fed-4|linux-aarch64-a3-sglang-fed-8" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="linux-aarch64-a3-{2,4,8,16} linux-aarch64-a3-sglang-fed-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-16- linux-aarch64-a3-2- linux-aarch64-a3-4- linux-aarch64-a3-8- linux-aarch64-a3-sglang-fed-16 linux-aarch64-a3-sglang-fed-2 linux-aarch64-a3-sglang-fed-4 linux-aarch64-a3-sglang-fed-8 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-16 aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-sglang-fed-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-test-16" data-labels="cn12-001|linux-aarch64-a3-800t-test-16" data-clusters="cn12-001" data-models="910C 800I" data-search="linux-aarch64-a3-800t-test-16 linux-aarch64-a3-800t-test-16-cn12-001 16 × ascend-1980 direct sgl-project-sglang cn12-001 linux-aarch64-a3-800t-test-16 linux-aarch64-a3-800t-test-16-cn12-001 linux-aarch64-a3-800t-test-16 cn12-001 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 16 × ascend-1980; direct; namespace: sgl-project-sglang">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800t-test-16</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-test-16-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-sglang-fed-16|linux-aarch64-a3-800i-sglang-fed-2|linux-aarch64-a3-800i-sglang-fed-4|linux-aarch64-a3-800i-sglang-fed-8|linux-aarch64-a3-800i-sglang-feds-16|linux-aarch64-a3-800i-sglang-feds-2|linux-aarch64-a3-800i-sglang-feds-4|linux-aarch64-a3-800i-sglang-feds-8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-sglang-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-sglang-fed-16 linux-aarch64-a3-800i-sglang-fed-2 linux-aarch64-a3-800i-sglang-fed-4 linux-aarch64-a3-800i-sglang-fed-8 linux-aarch64-a3-800i-sglang-feds-16 linux-aarch64-a3-800i-sglang-feds-2 linux-aarch64-a3-800i-sglang-feds-4 linux-aarch64-a3-800i-sglang-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-sglang-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-2" data-labels="linux-aarch64-a3-800t-16|linux-aarch64-a3-800t-2|linux-aarch64-a3-800t-4|linux-aarch64-a3-800t-8|linux-aarch64-a3-800t-sglang-fed-16|linux-aarch64-a3-800t-sglang-fed-2|linux-aarch64-a3-800t-sglang-fed-4|linux-aarch64-a3-800t-sglang-fed-8|linux-aarch64-a3-800t-sglang-feds-16|linux-aarch64-a3-800t-sglang-feds-2|linux-aarch64-a3-800t-sglang-feds-4|linux-aarch64-a3-800t-sglang-feds-8" data-clusters="openmerlin-guiyang-004 openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3-800t-{2,4,8,16} linux-aarch64-a3-800t-sglang-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-sglang-fed-16 linux-aarch64-a3-800t-sglang-fed-2 linux-aarch64-a3-800t-sglang-fed-4 linux-aarch64-a3-800t-sglang-fed-8 linux-aarch64-a3-800t-sglang-feds-16 linux-aarch64-a3-800t-sglang-feds-2 linux-aarch64-a3-800t-sglang-feds-4 linux-aarch64-a3-800t-sglang-feds-8 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-16 openmerlin-guiyang-004 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800t-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-sglang-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="a3-752t" data-labels="a3-752t|gy-004|linux-aarch64-a3-0|linux-amd64-cpu-2|linux-amd64-cpu-4" data-clusters="openmerlin-guiyang-004" data-models="CPU" data-search="a3-752t / linux-amd64-cpu-2 / linux-amd64-cpu-4 linux-amd64-cpu-{2,4,8} cpu direct sgl-project a3-752t gy-004 linux-aarch64-a3-0 linux-amd64-cpu-2 linux-amd64-cpu-4 linux-amd64-cpu-8 linux-amd64-cpu-2 linux-amd64-cpu-4 a3-752t openmerlin-guiyang-004 CPU" title="cards: cpu; direct; namespace: sgl-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">a3-752t / linux-amd64-cpu-2 / linux-amd64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-{2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: CPU-only"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-sglang-karc-fed-2" data-labels="karc|linux-aarch64-a3-800i-sglang-karc-fed-16|linux-aarch64-a3-800i-sglang-karc-fed-2|linux-aarch64-a3-800i-sglang-karc-fed-4|linux-aarch64-a3-800i-sglang-karc-fed-8|linux-aarch64-a3-800i-sglang-karc-feds-16|linux-aarch64-a3-800i-sglang-karc-feds-2|linux-aarch64-a3-800i-sglang-karc-feds-4|linux-aarch64-a3-800i-sglang-karc-feds-8" data-clusters="karc" data-models="910C 800I|910C 800T-A3" data-search="linux-aarch64-a3-800i-sglang-karc-fed-{2,4,8,16} linux-aarch64-a3-800i-sglang-karc-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n karc linux-aarch64-a3-800i-sglang-karc-fed-16 linux-aarch64-a3-800i-sglang-karc-fed-2 linux-aarch64-a3-800i-sglang-karc-fed-4 linux-aarch64-a3-800i-sglang-karc-fed-8 linux-aarch64-a3-800i-sglang-karc-feds-16 linux-aarch64-a3-800i-sglang-karc-feds-2 linux-aarch64-a3-800i-sglang-karc-feds-4 linux-aarch64-a3-800i-sglang-karc-feds-8 linux-aarch64-a3-800i-sglang-karc-fed-2 linux-aarch64-a3-800i-sglang-karc-fed-4 linux-aarch64-a3-800i-sglang-karc-fed-8 linux-aarch64-a3-800i-sglang-karc-fed-16 karc 910C 800I 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800T-A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-sglang-karc-fed-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-sglang-karc-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 8 cards); Atlas 800T-A3 (910C) (2 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>sgl-project</code></div>
    </div>
  </div>

  <div class="project-row" data-name="sgl-project/sglang-omni">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">sgl-project/sglang-omni</span>
        <span class="project-count">1 group · 4 runners</span>
      </button>
      <a class="project-link" href="https://github.com/sgl-project/sglang-omni" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8|linux-aarch64-a2-sglang-omni-fed-1|linux-aarch64-a2-sglang-omni-fed-2|linux-aarch64-a2-sglang-omni-fed-4|linux-aarch64-a2-sglang-omni-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001" data-models="910B1|910B3|910B4" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-sglang-omni-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-sglang-omni-fed-1 linux-aarch64-a2-sglang-omni-fed-2 linux-aarch64-a2-sglang-omni-fed-4 linux-aarch64-a2-sglang-omni-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 910B1 910B3 910B4 Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-sglang-omni-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a2</code></div>
    </div>
  </div>

  <div class="project-row" data-name="tile-ai/tilelang">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">tile-ai/tilelang</span>
        <span class="project-count">1 group · 4 runners</span>
      </button>
      <a class="project-link" href="https://github.com/tile-ai/tilelang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-amd64-a5-1" data-labels="linux-amd64-a5-1|linux-amd64-a5-2|linux-amd64-a5-4|linux-amd64-a5-8|sh-002" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5-{1,2,4,8} linux-amd64-a5-{1,2,4,8}-sh-002 1/2/4/8 × npu direct tile-ai-tilelang linux-amd64-a5-1 linux-amd64-a5-1-sh-002 linux-amd64-a5-2 linux-amd64-a5-2-sh-002 linux-amd64-a5-4 linux-amd64-a5-4-sh-002 linux-amd64-a5-8 linux-amd64-a5-8-sh-002 sh-002 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 950PR Ascend 950PR" title="cards: 1/2/4/8 × npu; direct; namespace: tile-ai-tilelang">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-a5-{1,2,4,8}-sh-002</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>tile-ai-tilelang</code></div>
    </div>
  </div>

  <div class="project-row" data-name="tile-ai/tilelang-mlir-ascend">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">tile-ai/tilelang-mlir-ascend</span>
        <span class="project-count">3 groups · 9 runners</span>
      </button>
      <a class="project-link" href="https://github.com/tile-ai/tilelang-mlir-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-amd64-a5-1" data-labels="linux-amd64-a5-1|linux-amd64-a5-2|linux-amd64-a5-4|linux-amd64-a5-8|sh-002" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5-{1,2,4,8} linux-amd64-a5-{1,2,4,8}-sh-002 1/2/4/8 × npu direct tile-ai-tilelang-mlir-ascend linux-amd64-a5-1 linux-amd64-a5-1-sh-002 linux-amd64-a5-2 linux-amd64-a5-2-sh-002 linux-amd64-a5-4 linux-amd64-a5-4-sh-002 linux-amd64-a5-8 linux-amd64-a5-8-sh-002 sh-002 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 950PR Ascend 950PR" title="cards: 1/2/4/8 × npu; direct; namespace: tile-ai-tilelang-mlir-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-a5-{1,2,4,8}-sh-002</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="cn12-001|linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-16-cn12-001|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-2-cn12-001|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-4-cn12-001|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-8-cn12-001|linux-aarch64-a3-800i-tilelang-fed-16|linux-aarch64-a3-800i-tilelang-fed-2|linux-aarch64-a3-800i-tilelang-fed-4|linux-aarch64-a3-800i-tilelang-fed-8|linux-aarch64-a3-800i-tilelang-feds-16|linux-aarch64-a3-800i-tilelang-feds-2|linux-aarch64-a3-800i-tilelang-feds-4|linux-aarch64-a3-800i-tilelang-feds-8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-tilelang-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n cn12-001 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-tilelang-fed-16 linux-aarch64-a3-800i-tilelang-fed-2 linux-aarch64-a3-800i-tilelang-fed-4 linux-aarch64-a3-800i-tilelang-fed-8 linux-aarch64-a3-800i-tilelang-feds-16 linux-aarch64-a3-800i-tilelang-feds-2 linux-aarch64-a3-800i-tilelang-feds-4 linux-aarch64-a3-800i-tilelang-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-tilelang-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-tilelang-test-feds-16" data-labels="linux-aarch64-a3-800i-tilelang-test-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-tilelang-test-feds-16 linux-aarch64-a3-800i-tilelang-test-feds-16 16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-tilelang-test-feds-16 linux-aarch64-a3-800i-tilelang-test-feds-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-tilelang-test-feds-16</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a3-n</code></div>
    </div>
  </div>

  <div class="project-row" data-name="triton-lang/triton-ascend">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">triton-lang/triton-ascend</span>
        <span class="project-count">12 groups · 30 runners</span>
      </button>
      <a class="project-link" href="https://github.com/triton-lang/triton-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-amd64-cpu-4" data-labels="gy-005|linux-amd64-cpu-4" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-amd64-cpu-4 linux-amd64-cpu-4-gy005 cpu direct triton-ascend gy-005 linux-amd64-cpu-4 linux-amd64-cpu-4-gy005 linux-amd64-cpu-4 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: triton-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-4-gy005</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-4" data-labels="cn12-001|linux-amd64-cpu-4" data-clusters="cn12-001" data-models="CPU" data-search="linux-amd64-cpu-4 linux-amd64-cpu-4-buildkit-cn12-001 cpu direct triton-ascend cn12-001 linux-amd64-cpu-4 linux-amd64-cpu-4-buildkit-cn12-001 linux-amd64-cpu-4 cn12-001 CPU" title="cards: cpu; direct; namespace: triton-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-4-buildkit-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-cpu-4" data-labels="gy-005|linux-aarch64-cpu-4" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-aarch64-cpu-4 linux-aarch64-cpu-4-gy005 cpu direct triton-ascend gy-005 linux-aarch64-cpu-4 linux-aarch64-cpu-4-gy005 linux-aarch64-cpu-4 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: triton-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-cpu-4-gy005</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-cpu-4" data-labels="cn12-001|linux-aarch64-cpu-4" data-clusters="cn12-001" data-models="CPU" data-search="linux-aarch64-cpu-4 linux-aarch64-cpu-4-buildkit-cn12-001 cpu direct triton-ascend cn12-001 linux-aarch64-cpu-4 linux-aarch64-cpu-4-buildkit-cn12-001 linux-aarch64-cpu-4 cn12-001 CPU" title="cards: cpu; direct; namespace: triton-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-cpu-4-buildkit-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-a5-2" data-labels="linux-amd64-a5-2|linux-amd64-a5-4|linux-amd64-a5-8|sh-002" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5-{2,4,8} linux-amd64-a5-{2,4,8} 2/4/8 × npu direct triton-ascend linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 950PR Ascend 950PR" title="cards: 2/4/8 × npu; direct; namespace: triton-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-{2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-8" data-labels="linux-amd64-cpu-16|linux-amd64-cpu-8" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-amd64-cpu-{8,16} linux-amd64-cpu-{8,16} cpu direct triton-ascend linux-amd64-cpu-16 linux-amd64-cpu-8 linux-amd64-cpu-8 linux-amd64-cpu-16 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: triton-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-{8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b1-1" data-labels="linux-aarch64-a2-triton-fed-1|linux-aarch64-a2-triton-fed-2|linux-aarch64-a2-triton-fed-4|linux-aarch64-a2-triton-fed-8|linux-aarch64-a2b1-1|linux-aarch64-a2b1-2|linux-aarch64-a2b1-4|linux-aarch64-a2b1-8" data-clusters="gy-001" data-models="910B1" data-search="linux-aarch64-a2b1-{1,2,4,8} linux-aarch64-a2-triton-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-triton-fed-1 linux-aarch64-a2-triton-fed-2 linux-aarch64-a2-triton-fed-4 linux-aarch64-a2-triton-fed-8 linux-aarch64-a2b1-1 linux-aarch64-a2b1-2 linux-aarch64-a2b1-4 linux-aarch64-a2b1-8 linux-aarch64-a2b1-1 linux-aarch64-a2b1-2 linux-aarch64-a2b1-4 linux-aarch64-a2b1-8 gy-001 910B1 Ascend 910B1" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b1-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-triton-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-cpu-1" data-labels="linux-aarch64-cpu-1|linux-aarch64-cpu-16|linux-aarch64-cpu-2|linux-aarch64-cpu-8" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-aarch64-cpu-{1,2,8,16} linux-aarch64-cpu-{1,2,8,16} cpu direct triton-ascend linux-aarch64-cpu-1 linux-aarch64-cpu-16 linux-aarch64-cpu-2 linux-aarch64-cpu-8 linux-aarch64-cpu-1 linux-aarch64-cpu-2 linux-aarch64-cpu-8 linux-aarch64-cpu-16 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: triton-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-cpu-{1,2,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-2-hk" data-labels="linux-amd64-cpu-16-hk|linux-amd64-cpu-2-hk|linux-amd64-cpu-4-hk|linux-amd64-cpu-8-hk" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-amd64-cpu-{2,4,8,16}-hk linux-amd64-cpu-{2,4,8,16}-hk cpu direct triton-ascend linux-amd64-cpu-16-hk linux-amd64-cpu-2-hk linux-amd64-cpu-4-hk linux-amd64-cpu-8-hk linux-amd64-cpu-2-hk linux-amd64-cpu-4-hk linux-amd64-cpu-8-hk linux-amd64-cpu-16-hk ascend-hk-001 CPU" title="cards: cpu; direct; namespace: triton-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-{2,4,8,16}-hk</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="cn12-001|linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-16-cn12-001|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-2-cn12-001|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-4-cn12-001|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-8-cn12-001|linux-aarch64-a3-800i-triton-fed-16|linux-aarch64-a3-800i-triton-fed-2|linux-aarch64-a3-800i-triton-fed-4|linux-aarch64-a3-800i-triton-fed-8|linux-aarch64-a3-800i-triton-feds-16|linux-aarch64-a3-800i-triton-feds-2|linux-aarch64-a3-800i-triton-feds-4|linux-aarch64-a3-800i-triton-feds-8" data-clusters="aiframework cn12-001 mind-third-ci karc" data-models="910C 800I|910C 800T-A3" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-triton-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n cn12-001 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-triton-fed-16 linux-aarch64-a3-800i-triton-fed-2 linux-aarch64-a3-800i-triton-fed-4 linux-aarch64-a3-800i-triton-fed-8 linux-aarch64-a3-800i-triton-feds-16 linux-aarch64-a3-800i-triton-feds-2 linux-aarch64-a3-800i-triton-feds-4 linux-aarch64-a3-800i-triton-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci karc 910C 800I 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800I A3 (910C, 560T) Atlas 800T-A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-triton-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 8 cards); Atlas 800T-A3 (910C) (2 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-triton-test-feds-16" data-labels="linux-aarch64-a3-800i-triton-test-feds-16" data-clusters="aiframework cn12-001 mind-third-ci karc" data-models="910C 800I|910C 800T-A3" data-search="linux-aarch64-a3-800i-triton-test-feds-16 linux-aarch64-a3-800i-triton-test-feds-16 16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-triton-test-feds-16 linux-aarch64-a3-800i-triton-test-feds-16 aiframework cn12-001 mind-third-ci karc 910C 800I 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800I A3 (910C, 560T) Atlas 800T-A3 (910C)" title="cards: 16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-triton-test-feds-16</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 8 cards); Atlas 800T-A3 (910C) (2 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-triton-karc-fed-2" data-labels="karc|linux-aarch64-a3-800i-triton-karc-fed-16|linux-aarch64-a3-800i-triton-karc-fed-2|linux-aarch64-a3-800i-triton-karc-fed-4|linux-aarch64-a3-800i-triton-karc-fed-8|linux-aarch64-a3-800i-triton-karc-feds-16|linux-aarch64-a3-800i-triton-karc-feds-2|linux-aarch64-a3-800i-triton-karc-feds-4|linux-aarch64-a3-800i-triton-karc-feds-8" data-clusters="karc" data-models="910C 800I|910C 800T-A3" data-search="linux-aarch64-a3-800i-triton-karc-fed-{2,4,8,16} linux-aarch64-a3-800i-triton-karc-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n karc linux-aarch64-a3-800i-triton-karc-fed-16 linux-aarch64-a3-800i-triton-karc-fed-2 linux-aarch64-a3-800i-triton-karc-fed-4 linux-aarch64-a3-800i-triton-karc-fed-8 linux-aarch64-a3-800i-triton-karc-feds-16 linux-aarch64-a3-800i-triton-karc-feds-2 linux-aarch64-a3-800i-triton-karc-feds-4 linux-aarch64-a3-800i-triton-karc-feds-8 linux-aarch64-a3-800i-triton-karc-fed-2 linux-aarch64-a3-800i-triton-karc-fed-4 linux-aarch64-a3-800i-triton-karc-fed-8 linux-aarch64-a3-800i-triton-karc-fed-16 karc 910C 800I 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800T-A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-triton-karc-fed-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-triton-karc-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 8 cards); Atlas 800T-A3 (910C) (2 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>triton-ascend</code></div>
    </div>
  </div>

  <div class="project-row" data-name="verl-project/rl-insight">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">verl-project/rl-insight</span>
        <span class="project-count">1 group · 4 runners</span>
      </button>
      <a class="project-link" href="https://github.com/verl-project/rl-insight" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-rl-insight-feds-16|linux-aarch64-a3-800i-rl-insight-feds-2|linux-aarch64-a3-800i-rl-insight-feds-4|linux-aarch64-a3-800i-rl-insight-feds-8" data-clusters="aiframework cn12-001 mind-third-ci karc" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-rl-insight-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-rl-insight-feds-16 linux-aarch64-a3-800i-rl-insight-feds-2 linux-aarch64-a3-800i-rl-insight-feds-4 linux-aarch64-a3-800i-rl-insight-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci karc 910C 800I Atlas 800I A3 (910C) Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-rl-insight-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a3-n</code></div>
    </div>
  </div>

  <div class="project-row" data-name="verl-project/uni-agent">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">verl-project/uni-agent</span>
        <span class="project-count">2 groups · 5 runners</span>
      </button>
      <a class="project-link" href="https://github.com/verl-project/uni-agent" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2-0" data-labels="linux-aarch64-a2-0" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-aarch64-a2-0 linux-aarch64-a2-0 on-demand direct verl-project-uni-agent linux-aarch64-a2-0 linux-aarch64-a2-0 ascend-hk-001 CPU" title="cards: on-demand; direct; namespace: verl-project-uni-agent">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8|linux-aarch64-a2-uni-agent-fed-1|linux-aarch64-a2-uni-agent-fed-2|linux-aarch64-a2-uni-agent-fed-4|linux-aarch64-a2-uni-agent-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001" data-models="910B1|910B3|910B4" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-uni-agent-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-uni-agent-fed-1 linux-aarch64-a2-uni-agent-fed-2 linux-aarch64-a2-uni-agent-fed-4 linux-aarch64-a2-uni-agent-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 910B1 910B3 910B4 Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-uni-agent-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a2</code></div>
    </div>
  </div>

  <div class="project-row" data-name="verl-project/verl">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">verl-project/verl</span>
        <span class="project-count">9 groups · 24 runners</span>
      </button>
      <a class="project-link" href="https://github.com/verl-project/verl" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2-test-8" data-labels="linux-aarch64-a2-test-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2-test-8 linux-aarch64-a2-test-8 8 × ascend-1980 direct volcengine linux-aarch64-a2-test-8 linux-aarch64-a2-test-8 ascend-hk-001 910B3 Ascend 910B3" title="cards: 8 × ascend-1980; direct; namespace: volcengine">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-test-8</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-0" data-labels="linux-aarch64-a3-800i-0|mind-third-ci" data-clusters="cn12-001" data-models="CPU" data-search="linux-aarch64-a3-800i-0 linux-aarch64-a3-800i-0-cn12-001 on-demand direct verl-project-liqo linux-aarch64-a3-800i-0 linux-aarch64-a3-800i-0-cn12-001 mind-third-ci linux-aarch64-a3-800i-0 cn12-001 CPU" title="cards: on-demand; direct; namespace: verl-project-liqo">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-0</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-0-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-{1,2,4,8} 1/2/4/8 × ascend-1980 direct volcengine linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: volcengine">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2" data-labels="linux-aarch64-a3-16|linux-aarch64-a3-2|linux-aarch64-a3-4|linux-aarch64-a3-8|linux-aarch64-a3-verl-feds-16|linux-aarch64-a3-verl-feds-2|linux-aarch64-a3-verl-feds-4|linux-aarch64-a3-verl-feds-8" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005 karc" data-models="910C 800I|910C 800T|910C 800T-A3" data-search="linux-aarch64-a3-{2,4,8,16} linux-aarch64-a3-verl-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-16 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-verl-feds-16 linux-aarch64-a3-verl-feds-2 linux-aarch64-a3-verl-feds-4 linux-aarch64-a3-verl-feds-8 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-16 aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005 karc 910C 800I 910C 800T 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T) Atlas 800T-A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-verl-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 8 cards); Atlas 800T-A3 (910C) (2 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-test-16" data-labels="cn12-001|linux-aarch64-a3-800i-test-16" data-clusters="cn12-001" data-models="910C 800I" data-search="linux-aarch64-a3-800i-test-16 linux-aarch64-a3-800i-test-16-cn12-001 16 × ascend-1980 direct verl-project-liqo cn12-001 linux-aarch64-a3-800i-test-16 linux-aarch64-a3-800i-test-16-cn12-001 linux-aarch64-a3-800i-test-16 cn12-001 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 16 × ascend-1980; direct; namespace: verl-project-liqo">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-test-16</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-test-16-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="cn12-001|linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-16-cn12-001|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-2-cn12-001|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-4-cn12-001|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-8-cn12-001|linux-aarch64-a3-800i-verl-fed-16|linux-aarch64-a3-800i-verl-fed-2|linux-aarch64-a3-800i-verl-fed-4|linux-aarch64-a3-800i-verl-fed-8|linux-aarch64-a3-800i-verl-feds-16|linux-aarch64-a3-800i-verl-feds-2|linux-aarch64-a3-800i-verl-feds-4|linux-aarch64-a3-800i-verl-feds-8" data-clusters="aiframework cn12-001 mind-third-ci karc" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-verl-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n cn12-001 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-verl-fed-16 linux-aarch64-a3-800i-verl-fed-2 linux-aarch64-a3-800i-verl-fed-4 linux-aarch64-a3-800i-verl-fed-8 linux-aarch64-a3-800i-verl-feds-16 linux-aarch64-a3-800i-verl-feds-2 linux-aarch64-a3-800i-verl-feds-4 linux-aarch64-a3-800i-verl-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci karc 910C 800I Atlas 800I A3 (910C) Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-verl-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-16-memclean" data-labels="cn12-001|linux-aarch64-a3-800i-16-memclean" data-clusters="cn12-001" data-models="910C 800I" data-search="linux-aarch64-a3-800i-16-memclean linux-aarch64-a3-800i-16-memclean-cn12-001 16 × ascend-1980 direct verl-project-liqo cn12-001 linux-aarch64-a3-800i-16-memclean linux-aarch64-a3-800i-16-memclean-cn12-001 linux-aarch64-a3-800i-16-memclean cn12-001 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 16 × ascend-1980; direct; namespace: verl-project-liqo">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-16-memclean</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-16-memclean-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-verl-fed-1" data-labels="linux-aarch64-a2-verl-fed-1|linux-aarch64-a2-verl-fed-2|linux-aarch64-a2-verl-fed-4|linux-aarch64-a2-verl-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001" data-models="910B1|910B3|910B4" data-search="linux-aarch64-a2-verl-fed-{1,2,4,8} linux-aarch64-a2-verl-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-verl-fed-1 linux-aarch64-a2-verl-fed-2 linux-aarch64-a2-verl-fed-4 linux-aarch64-a2-verl-fed-8 linux-aarch64-a2-verl-fed-1 linux-aarch64-a2-verl-fed-2 linux-aarch64-a2-verl-fed-4 linux-aarch64-a2-verl-fed-8 ascend-hk-001 wlcb-001 gy-001 910B1 910B3 910B4 Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-verl-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-verl-karc-feds-2" data-labels="karc|linux-aarch64-a3-800i-verl-karc-feds-16|linux-aarch64-a3-800i-verl-karc-feds-2|linux-aarch64-a3-800i-verl-karc-feds-4|linux-aarch64-a3-800i-verl-karc-feds-8" data-clusters="karc" data-models="910C 800I" data-search="linux-aarch64-a3-800i-verl-karc-feds-{2,4,8,16} linux-aarch64-a3-800i-verl-karc-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n karc linux-aarch64-a3-800i-verl-karc-feds-16 linux-aarch64-a3-800i-verl-karc-feds-2 linux-aarch64-a3-800i-verl-karc-feds-4 linux-aarch64-a3-800i-verl-karc-feds-8 linux-aarch64-a3-800i-verl-karc-feds-2 linux-aarch64-a3-800i-verl-karc-feds-4 linux-aarch64-a3-800i-verl-karc-feds-8 linux-aarch64-a3-800i-verl-karc-feds-16 karc 910C 800I Atlas 800I A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-verl-karc-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a3-n</code></div>
    </div>
  </div>

  <div class="project-row" data-name="verl-project/verl-SpeCo">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">verl-project/verl-SpeCo</span>
        <span class="project-count">4 groups · 16 runners</span>
      </button>
      <a class="project-link" href="https://github.com/verl-project/verl-SpeCo" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8|linux-aarch64-a2-verl-speco-fed-1|linux-aarch64-a2-verl-speco-fed-2|linux-aarch64-a2-verl-speco-fed-4|linux-aarch64-a2-verl-speco-fed-8" data-clusters="ascend-hk-001 wlcb-001" data-models="910B3" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-verl-speco-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-verl-speco-fed-1 linux-aarch64-a2-verl-speco-fed-2 linux-aarch64-a2-verl-speco-fed-4 linux-aarch64-a2-verl-speco-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-verl-speco-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-1" data-labels="linux-aarch64-a2b3-1|linux-aarch64-a2b3-2|linux-aarch64-a2b3-4|linux-aarch64-a2b3-8|linux-aarch64-a2b3-verl-speco-fed-1|linux-aarch64-a2b3-verl-speco-fed-2|linux-aarch64-a2b3-verl-speco-fed-4|linux-aarch64-a2b3-verl-speco-fed-8" data-clusters="ascend-hk-001 wlcb-001" data-models="910B3" data-search="linux-aarch64-a2b3-{1,2,4,8} linux-aarch64-a2b3-verl-speco-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-8 linux-aarch64-a2b3-verl-speco-fed-1 linux-aarch64-a2b3-verl-speco-fed-2 linux-aarch64-a2b3-verl-speco-fed-4 linux-aarch64-a2b3-verl-speco-fed-8 linux-aarch64-a2b3-1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-8 ascend-hk-001 wlcb-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-verl-speco-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b1b2b3-1" data-labels="linux-aarch64-a2b1b2b3-1|linux-aarch64-a2b1b2b3-2|linux-aarch64-a2b1b2b3-4|linux-aarch64-a2b1b2b3-8|linux-aarch64-a2b1b2b3-verl-speco-fed-1|linux-aarch64-a2b1b2b3-verl-speco-fed-2|linux-aarch64-a2b1b2b3-verl-speco-fed-4|linux-aarch64-a2b1b2b3-verl-speco-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B2|910B3" data-search="linux-aarch64-a2b1b2b3-{1,2,4,8} linux-aarch64-a2b1b2b3-verl-speco-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b1b2b3-1 linux-aarch64-a2b1b2b3-2 linux-aarch64-a2b1b2b3-4 linux-aarch64-a2b1b2b3-8 linux-aarch64-a2b1b2b3-verl-speco-fed-1 linux-aarch64-a2b1b2b3-verl-speco-fed-2 linux-aarch64-a2b1b2b3-verl-speco-fed-4 linux-aarch64-a2b1b2b3-verl-speco-fed-8 linux-aarch64-a2b1b2b3-1 linux-aarch64-a2b1b2b3-2 linux-aarch64-a2b1b2b3-4 linux-aarch64-a2b1b2b3-8 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B2 910B3 Ascend 910B1 Ascend 910B2 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b1b2b3-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: Ascend 910B2 (4 nodes × 8 cards); Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B2, 910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-verl-speco-karc-fed-1" data-labels="karc|linux-aarch64-a2b3-verl-speco-karc-fed-1|linux-aarch64-a2b3-verl-speco-karc-fed-2|linux-aarch64-a2b3-verl-speco-karc-fed-4|linux-aarch64-a2b3-verl-speco-karc-fed-8" data-clusters="karc" data-models="910B3" data-search="linux-aarch64-a2b3-verl-speco-karc-fed-{1,2,4,8} linux-aarch64-a2b3-verl-speco-karc-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 karc linux-aarch64-a2b3-verl-speco-karc-fed-1 linux-aarch64-a2b3-verl-speco-karc-fed-2 linux-aarch64-a2b3-verl-speco-karc-fed-4 linux-aarch64-a2b3-verl-speco-karc-fed-8 linux-aarch64-a2b3-verl-speco-karc-fed-1 linux-aarch64-a2b3-verl-speco-karc-fed-2 linux-aarch64-a2b3-verl-speco-karc-fed-4 linux-aarch64-a2b3-verl-speco-karc-fed-8 karc 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-verl-speco-karc-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="karc: Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B3</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a2</code></div>
    </div>
  </div>

  <div class="project-row" data-name="verl-project/verl-ascend-recipe">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">verl-project/verl-ascend-recipe</span>
        <span class="project-count">1 group · 4 runners</span>
      </button>
      <a class="project-link" href="https://github.com/verl-project/verl-ascend-recipe" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-8|linux-aarch64-a3-verl-recipe-fed-16|linux-aarch64-a3-verl-recipe-fed-2|linux-aarch64-a3-verl-recipe-fed-4|linux-aarch64-a3-verl-recipe-fed-8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-verl-recipe-fed-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-verl-recipe-fed-16 linux-aarch64-a3-verl-recipe-fed-2 linux-aarch64-a3-verl-recipe-fed-4 linux-aarch64-a3-verl-recipe-fed-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-verl-recipe-fed-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a3-n</code></div>
    </div>
  </div>

  <div class="project-row" data-name="verl-project/verl-omni">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">verl-project/verl-omni</span>
        <span class="project-count">4 groups · 13 runners</span>
      </button>
      <a class="project-link" href="https://github.com/verl-project/verl-omni" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8|linux-aarch64-a2-omni-fed-1|linux-aarch64-a2-omni-fed-2|linux-aarch64-a2-omni-fed-4|linux-aarch64-a2-omni-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B2|910B3|910B4|910B4-1" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-omni-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-omni-fed-1 linux-aarch64-a2-omni-fed-2 linux-aarch64-a2-omni-fed-4 linux-aarch64-a2-omni-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B2 910B3 910B4 910B4-1 Ascend 910B1 Ascend 910B2 Ascend 910B3 Ascend 910B4 Ascend 910B4-1" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-omni-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span><span class="runner-target" title="karc: Ascend 910B2 (4 nodes × 8 cards); Ascend 910B3 (4 nodes × 8 cards); Ascend 910B4 (4 nodes × 8 cards); Ascend 910B4-1 (2 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B2, 910B3, 910B4, 910B4-1</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b4-1" data-labels="linux-aarch64-a2b4-1|linux-aarch64-a2b4-2|linux-aarch64-a2b4-4|linux-aarch64-a2b4-8|linux-aarch64-a2b4-omni-fed-1|linux-aarch64-a2b4-omni-fed-2|linux-aarch64-a2b4-omni-fed-4|linux-aarch64-a2b4-omni-fed-8" data-clusters="gy-001 karc" data-models="910B4|910B4-1" data-search="linux-aarch64-a2b4-{1,2,4,8} linux-aarch64-a2b4-omni-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b4-1 linux-aarch64-a2b4-2 linux-aarch64-a2b4-4 linux-aarch64-a2b4-8 linux-aarch64-a2b4-omni-fed-1 linux-aarch64-a2b4-omni-fed-2 linux-aarch64-a2b4-omni-fed-4 linux-aarch64-a2b4-omni-fed-8 linux-aarch64-a2b4-1 linux-aarch64-a2b4-2 linux-aarch64-a2b4-4 linux-aarch64-a2b4-8 gy-001 karc 910B4 910B4-1 Ascend 910B4 Ascend 910B4-1" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b4-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b4-omni-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="gy-001: Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B4</span></span><span class="runner-target" title="karc: Ascend 910B4 (4 nodes × 8 cards); Ascend 910B4-1 (2 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B4, 910B4-1</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-omni-0" data-labels="linux-aarch64-a3-800i-omni-0|mind-third-ci" data-clusters="cn12-001" data-models="CPU" data-search="linux-aarch64-a3-800i-omni-0 linux-aarch64-a3-800i-omni-0-cn12-001 on-demand direct verl-project-liqo linux-aarch64-a3-800i-omni-0 linux-aarch64-a3-800i-omni-0-cn12-001 mind-third-ci linux-aarch64-a3-800i-omni-0 cn12-001 CPU" title="cards: on-demand; direct; namespace: verl-project-liqo">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-omni-0</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-omni-0-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b4-omni-karc-fed-1" data-labels="karc|linux-aarch64-a2b4-omni-karc-fed-1|linux-aarch64-a2b4-omni-karc-fed-2|linux-aarch64-a2b4-omni-karc-fed-4|linux-aarch64-a2b4-omni-karc-fed-8" data-clusters="karc" data-models="910B4|910B4-1" data-search="linux-aarch64-a2b4-omni-karc-fed-{1,2,4,8} linux-aarch64-a2b4-omni-karc-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 karc linux-aarch64-a2b4-omni-karc-fed-1 linux-aarch64-a2b4-omni-karc-fed-2 linux-aarch64-a2b4-omni-karc-fed-4 linux-aarch64-a2b4-omni-karc-fed-8 linux-aarch64-a2b4-omni-karc-fed-1 linux-aarch64-a2b4-omni-karc-fed-2 linux-aarch64-a2b4-omni-karc-fed-4 linux-aarch64-a2b4-omni-karc-fed-8 karc 910B4 910B4-1 Ascend 910B4 Ascend 910B4-1" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b4-omni-karc-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="karc: Ascend 910B4 (4 nodes × 8 cards); Ascend 910B4-1 (2 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B4, 910B4-1</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a2</code></div>
    </div>
  </div>

  <div class="project-row" data-name="verl-project/verl-rsi">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">verl-project/verl-rsi</span>
        <span class="project-count">1 runner</span>
      </button>
      <a class="project-link" href="https://github.com/verl-project/verl-rsi" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-amd64-a5-0" data-labels="linux-amd64-a5-0|sh-002" data-clusters="sh-002" data-models="CPU" data-search="linux-amd64-a5-0 linux-amd64-a5-0 on-demand direct verl-project-verl-rsi linux-amd64-a5-0 sh-002 linux-amd64-a5-0 sh-002 CPU" title="cards: on-demand; direct; namespace: verl-project-verl-rsi">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: CPU-only"><span class="target-cluster">sh-002</span><span class="target-models">CPU</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>verl-project-verl-rsi</code></div>
    </div>
  </div>

  <div class="project-row" data-name="vllm-ascend-ci-dev/vllm-ascend">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">vllm-ascend-ci-dev/vllm-ascend</span>
        <span class="project-count">3 runners</span>
      </button>
      <a class="project-link" href="https://github.com/vllm-ascend-ci-dev/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="gy005" data-labels="gy005|linux-aarch64-a3-2" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="gy005 linux-aarch64-a3-2 2 × ascend-1980 direct vllm-ascend-ci-dev-vllm-ascend gy005 linux-aarch64-a3-2 gy005 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2 × ascend-1980; direct; namespace: vllm-ascend-ci-dev-vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">gy005</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="sh-001" data-labels="linux-aarch64-a5-2|linux-aarch64-a5-ci-dev-fed-2|sh-001" data-clusters="wlcb-002" data-models="950DT" data-search="sh-001 linux-aarch64-a5-ci-dev-fed-2 2 × npu fed · a5 arc-fedsched-a5 linux-aarch64-a5-2 linux-aarch64-a5-ci-dev-fed-2 sh-001 sh-001 wlcb-002 950DT Ascend 950DT" title="cards: 2 × npu; fed · a5; namespace: arc-fedsched-a5">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">sh-001</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-ci-dev-fed-2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-2" data-labels="linux-aarch64-a2-2" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2-2 linux-aarch64-a2-2 2 × ascend-1980 direct vllm-ascend-ci-dev-vllm-ascend linux-aarch64-a2-2 linux-aarch64-a2-2 ascend-hk-001 910B3 Ascend 910B3" title="cards: 2 × ascend-1980; direct; namespace: vllm-ascend-ci-dev-vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>vllm-ascend-ci-dev-vllm-ascend</code></div>
    </div>
  </div>

  <div class="project-row" data-name="vllm-ascend/main2main-automator">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">vllm-ascend/main2main-automator</span>
        <span class="project-count">1 runner</span>
      </button>
      <a class="project-link" href="https://github.com/vllm-ascend/main2main-automator" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2b3-8" data-labels="linux-aarch64-a2b3-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2b3-8 linux-aarch64-a2b3-8 8 × ascend-1980 direct vllm-ascend-main2main-automator linux-aarch64-a2b3-8 linux-aarch64-a2b3-8 ascend-hk-001 910B3 Ascend 910B3" title="cards: 8 × ascend-1980; direct; namespace: vllm-ascend-main2main-automator">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-8</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>vllm-ascend-main2main-automator</code></div>
    </div>
  </div>

  <div class="project-row" data-name="vllm-ascend/vllm-ascend-kimi-k3">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">vllm-ascend/vllm-ascend-kimi-k3</span>
        <span class="project-count">3 groups · 5 runners</span>
      </button>
      <a class="project-link" href="https://github.com/vllm-ascend/vllm-ascend-kimi-k3" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2b3-1" data-labels="linux-aarch64-a2b3-1" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2b3-1 linux-aarch64-a2b3-1 1 × ascend-1980 direct vllm-ascend-vllm-ascend-kimi-k3 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1 × ascend-1980; direct; namespace: vllm-ascend-vllm-ascend-kimi-k3">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2" data-labels="linux-aarch64-a3-2|linux-aarch64-a3-4" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3-{2,4} linux-aarch64-a3-{2,4} 2/4 × ascend-1980 direct vllm-ascend-vllm-ascend-kimi-k3 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-2 linux-aarch64-a3-4 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; direct; namespace: vllm-ascend-vllm-ascend-kimi-k3">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-{2,4}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-2-hk" data-labels="linux-amd64-cpu-2-hk|linux-amd64-cpu-8-hk" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-amd64-cpu-{2,8}-hk linux-amd64-cpu-{2,8}-hk cpu direct vllm-ascend-vllm-ascend-kimi-k3 linux-amd64-cpu-2-hk linux-amd64-cpu-8-hk linux-amd64-cpu-2-hk linux-amd64-cpu-8-hk ascend-hk-001 CPU" title="cards: cpu; direct; namespace: vllm-ascend-vllm-ascend-kimi-k3">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-{2,8}-hk</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>vllm-ascend-vllm-ascend-kimi-k3</code></div>
    </div>
  </div>

  <div class="project-row" data-name="vllm-ascend/vllm-ascend-recipes">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">vllm-ascend/vllm-ascend-recipes</span>
        <span class="project-count">5 groups · 13 runners</span>
      </button>
      <a class="project-link" href="https://github.com/vllm-ascend/vllm-ascend-recipes" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="sh-001" data-labels="linux-aarch64-a5-0|linux-aarch64-a5-wlcb002-0|sh-001|wlcb002" data-clusters="wlcb-002" data-models="CPU" data-search="sh-001 linux-aarch64-a5-wlcb002-0 on-demand direct vllm-ascend-vllm-ascend-recipes linux-aarch64-a5-0 linux-aarch64-a5-wlcb002-0 sh-001 wlcb002 sh-001 wlcb-002 CPU" title="cards: on-demand; direct; namespace: vllm-ascend-vllm-ascend-recipes">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">sh-001</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-wlcb002-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: CPU-only"><span class="target-cluster">wlcb-002</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="sh-001" data-labels="linux-aarch64-a5-2|linux-aarch64-a5-4|linux-aarch64-a5-8|linux-aarch64-a5-recipes-fed-2|linux-aarch64-a5-recipes-fed-4|linux-aarch64-a5-recipes-fed-8|sh-001" data-clusters="wlcb-002" data-models="950DT" data-search="sh-001 linux-aarch64-a5-recipes-fed-{2,4,8} 2/4/8 × npu fed · a5 arc-fedsched-a5 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 linux-aarch64-a5-recipes-fed-2 linux-aarch64-a5-recipes-fed-4 linux-aarch64-a5-recipes-fed-8 sh-001 sh-001 sh-001 sh-001 wlcb-002 950DT Ascend 950DT" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">sh-001</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-recipes-fed-{2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b4-0" data-labels="linux-aarch64-a2b4-0" data-clusters="gy-001" data-models="CPU" data-search="linux-aarch64-a2b4-0 linux-aarch64-a2b4-0 on-demand direct vllm-ascend-vllm-ascend-recipes linux-aarch64-a2b4-0 linux-aarch64-a2b4-0 gy-001 CPU" title="cards: on-demand; direct; namespace: vllm-ascend-vllm-ascend-recipes">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b4-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="gy-001: CPU-only"><span class="target-cluster">gy-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b4-1" data-labels="linux-aarch64-a2b4-1|linux-aarch64-a2b4-2|linux-aarch64-a2b4-4|linux-aarch64-a2b4-8|linux-aarch64-a2b4-recipes-fed-1|linux-aarch64-a2b4-recipes-fed-2|linux-aarch64-a2b4-recipes-fed-4|linux-aarch64-a2b4-recipes-fed-8" data-clusters="gy-001" data-models="910B4" data-search="linux-aarch64-a2b4-{1,2,4,8} linux-aarch64-a2b4-recipes-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b4-1 linux-aarch64-a2b4-2 linux-aarch64-a2b4-4 linux-aarch64-a2b4-8 linux-aarch64-a2b4-recipes-fed-1 linux-aarch64-a2b4-recipes-fed-2 linux-aarch64-a2b4-recipes-fed-4 linux-aarch64-a2b4-recipes-fed-8 linux-aarch64-a2b4-1 linux-aarch64-a2b4-2 linux-aarch64-a2b4-4 linux-aarch64-a2b4-8 gy-001 910B4 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b4-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b4-recipes-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="gy-001: Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B4</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="cn12-001|linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-16-cn12-001|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-2-cn12-001|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-4-cn12-001|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-8-cn12-001|linux-aarch64-a3-800i-recipes-fed-16|linux-aarch64-a3-800i-recipes-fed-2|linux-aarch64-a3-800i-recipes-fed-4|linux-aarch64-a3-800i-recipes-fed-8|linux-aarch64-a3-800i-recipes-feds-16|linux-aarch64-a3-800i-recipes-feds-2|linux-aarch64-a3-800i-recipes-feds-4|linux-aarch64-a3-800i-recipes-feds-8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-recipes-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n cn12-001 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-recipes-fed-16 linux-aarch64-a3-800i-recipes-fed-2 linux-aarch64-a3-800i-recipes-fed-4 linux-aarch64-a3-800i-recipes-fed-8 linux-aarch64-a3-800i-recipes-feds-16 linux-aarch64-a3-800i-recipes-feds-2 linux-aarch64-a3-800i-recipes-feds-4 linux-aarch64-a3-800i-recipes-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-recipes-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a2</code></div>
    </div>
  </div>

  <div class="project-row" data-name="vllm-project/vllm-ascend">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">vllm-project/vllm-ascend</span>
        <span class="project-count">40 groups · 117 runners</span>
      </button>
      <a class="project-link" href="https://github.com/vllm-project/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="wlcb002" data-labels="linux-a5-0|linux-a5-wlcb-0|linux-aarch64-a5-0|linux-aarch64-a5-wlcb002-0|wlcb002" data-clusters="wlcb-002" data-models="CPU" data-search="wlcb002 linux-aarch64-a5-wlcb002-0 on-demand direct vllm-project linux-a5-0 linux-a5-wlcb-0 linux-aarch64-a5-0 linux-aarch64-a5-wlcb002-0 wlcb002 wlcb002 wlcb-002 CPU" title="cards: on-demand; direct; namespace: vllm-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">wlcb002</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-wlcb002-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: CPU-only"><span class="target-cluster">wlcb-002</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="wlcb002" data-labels="linux-a5-wlcb-1|linux-a5-wlcb-2|linux-a5-wlcb-4|linux-a5-wlcb-8|linux-aarch64-a5-wlcb002-1|linux-aarch64-a5-wlcb002-2|linux-aarch64-a5-wlcb002-4|linux-aarch64-a5-wlcb002-8|wlcb002" data-clusters="wlcb-002" data-models="950DT" data-search="wlcb002 linux-aarch64-a5-wlcb002-{1,2,4,8} 1/2/4/8 × npu direct vllm-project linux-a5-wlcb-1 linux-a5-wlcb-2 linux-a5-wlcb-4 linux-a5-wlcb-8 linux-aarch64-a5-wlcb002-1 linux-aarch64-a5-wlcb002-2 linux-aarch64-a5-wlcb002-4 linux-aarch64-a5-wlcb002-8 wlcb002 wlcb002 wlcb002 wlcb002 wlcb002 wlcb-002 950DT Ascend 950DT" title="cards: 1/2/4/8 × npu; direct; namespace: vllm-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">wlcb002</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-wlcb002-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-4" data-labels="gy-005|linux-amd64-cpu-4" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-amd64-cpu-4 linux-amd64-cpu-4-gy005 cpu direct vllm-project gy-005 linux-amd64-cpu-4 linux-amd64-cpu-4-gy005 linux-amd64-cpu-4 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: vllm-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-4-gy005</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-amd64-cpu-4" data-labels="cn12-001|linux-amd64-cpu-4" data-clusters="cn12-001" data-models="CPU" data-search="linux-amd64-cpu-4 linux-amd64-cpu-4-cn12-001 cpu direct vllm-project-vllm-ascend cn12-001 linux-amd64-cpu-4 linux-amd64-cpu-4-cn12-001 linux-amd64-cpu-4 cn12-001 CPU" title="cards: cpu; direct; namespace: vllm-project-vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-4-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-arm64-cpu-4" data-labels="gy-005|linux-aarch64-cpu-4|linux-arm64-cpu-4" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-arm64-cpu-4 linux-aarch64-cpu-4-gy005 cpu direct vllm-project gy-005 linux-aarch64-cpu-4 linux-aarch64-cpu-4-gy005 linux-arm64-cpu-4 linux-arm64-cpu-4 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: vllm-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-arm64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-cpu-4-gy005</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-arm64-cpu-4" data-labels="cn12-001|linux-aarch64-cpu-4|linux-arm64-cpu-4" data-clusters="cn12-001" data-models="CPU" data-search="linux-arm64-cpu-4 linux-aarch64-cpu-4-cn12-001 cpu direct vllm-project-vllm-ascend cn12-001 linux-aarch64-cpu-4 linux-aarch64-cpu-4-cn12-001 linux-arm64-cpu-4 linux-arm64-cpu-4 cn12-001 CPU" title="cards: cpu; direct; namespace: vllm-project-vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-arm64-cpu-4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-cpu-4-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-a5-1" data-labels="linux-a5-1|linux-a5-2|linux-a5-4|linux-a5-8|linux-aarch64-a5-1|linux-aarch64-a5-2|linux-aarch64-a5-4|linux-aarch64-a5-8|linux-aarch64-a5-vllm-ascend-fed-1|linux-aarch64-a5-vllm-ascend-fed-2|linux-aarch64-a5-vllm-ascend-fed-4|linux-aarch64-a5-vllm-ascend-fed-8" data-clusters="wlcb-002" data-models="950DT" data-search="linux-a5-{1,2,4,8} linux-aarch64-a5-vllm-ascend-fed-{1,2,4,8} 1/2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-1 linux-a5-2 linux-a5-4 linux-a5-8 linux-aarch64-a5-1 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 linux-aarch64-a5-vllm-ascend-fed-1 linux-aarch64-a5-vllm-ascend-fed-2 linux-aarch64-a5-vllm-ascend-fed-4 linux-aarch64-a5-vllm-ascend-fed-8 linux-a5-1 linux-a5-2 linux-a5-4 linux-a5-8 wlcb-002 950DT Ascend 950DT" title="cards: 1/2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-a5-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-vllm-ascend-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-1" data-labels="cn12-001|linux-aarch64-a3-1" data-clusters="cn12-001" data-models="910C 800I" data-search="linux-aarch64-a3-1 linux-aarch64-a3-1 1 × ascend-1980 direct vllm-project-vllm-ascend cn12-001 linux-aarch64-a3-1 linux-aarch64-a3-1 cn12-001 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 1 × ascend-1980; direct; namespace: vllm-project-vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-0" data-labels="linux-aarch64-a2b3-0" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-aarch64-a2b3-0 linux-aarch64-a2b3-0 on-demand direct vllm-project linux-aarch64-a2b3-0 linux-aarch64-a2b3-0 ascend-hk-001 CPU" title="cards: on-demand; direct; namespace: vllm-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-arm64-cpu-32-hk" data-labels="linux-arm64-cpu-32-hk" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-arm64-cpu-32-hk linux-arm64-cpu-32-hk cpu direct vllm-project linux-arm64-cpu-32-hk linux-arm64-cpu-32-hk ascend-hk-001 CPU" title="cards: cpu; direct; namespace: vllm-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-arm64-cpu-32-hk</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-arm64-cpu-8" data-labels="linux-aarch64-cpu-16|linux-aarch64-cpu-8|linux-arm64-cpu-16|linux-arm64-cpu-8" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-arm64-cpu-{8,16} linux-arm64-cpu-{8,16} cpu direct vllm-project linux-aarch64-cpu-16 linux-aarch64-cpu-8 linux-arm64-cpu-16 linux-arm64-cpu-8 linux-arm64-cpu-8 linux-arm64-cpu-16 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: vllm-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-arm64-cpu-{8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-0" data-labels="gy-005|linux-aarch64-a3-800t-0" data-clusters="cn12-001" data-models="CPU" data-search="linux-aarch64-a3-800t-0 linux-aarch64-a3-800t-0 on-demand direct vllm-project-vllm-ascend gy-005 linux-aarch64-a3-800t-0 linux-aarch64-a3-800t-0 cn12-001 CPU" title="cards: on-demand; direct; namespace: vllm-project-vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800t-0</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1" data-labels="linux-aarch64-a2-1|linux-aarch64-a2-2|linux-aarch64-a2-4|linux-aarch64-a2-8|linux-aarch64-a2b1b3-1-hk-001|linux-aarch64-a2b1b3-2-hk-001|linux-aarch64-a2b1b3-4-hk-001|linux-aarch64-a2b1b3-8-hk-001|linux-aarch64-a2b1b3-fed-1|linux-aarch64-a2b1b3-fed-2|linux-aarch64-a2b1b3-fed-4|linux-aarch64-a2b1b3-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B2|910B3" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2b1b3-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2b1b3-1-hk-001 linux-aarch64-a2b1b3-2-hk-001 linux-aarch64-a2b1b3-4-hk-001 linux-aarch64-a2b1b3-8-hk-001 linux-aarch64-a2b1b3-fed-1 linux-aarch64-a2b1b3-fed-2 linux-aarch64-a2b1b3-fed-4 linux-aarch64-a2b1b3-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B2 910B3 Ascend 910B1 Ascend 910B2 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b1b3-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: Ascend 910B2 (4 nodes × 8 cards); Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B2, 910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2" data-labels="linux-aarch64-a3-16|linux-aarch64-a3-2|linux-aarch64-a3-4|linux-aarch64-a3-8|linux-aarch64-a3-vllm-ascend-fed-16|linux-aarch64-a3-vllm-ascend-fed-2|linux-aarch64-a3-vllm-ascend-fed-4|linux-aarch64-a3-vllm-ascend-fed-8" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="linux-aarch64-a3-{2,4,8,16} linux-aarch64-a3-vllm-ascend-fed-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-16 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-vllm-ascend-fed-16 linux-aarch64-a3-vllm-ascend-fed-2 linux-aarch64-a3-vllm-ascend-fed-4 linux-aarch64-a3-vllm-ascend-fed-8 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-16 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-vllm-ascend-fed-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-910b-1" data-labels="linux-aarch64-910b-1|linux-aarch64-910b-2|linux-aarch64-910b-4|linux-aarch64-910b-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-910b-{1,2,4,8} linux-aarch64-910b-{1,2,4,8} 1/2/4/8 × ascend-1980 direct vllm-project-vllm-ascend linux-aarch64-910b-1 linux-aarch64-910b-2 linux-aarch64-910b-4 linux-aarch64-910b-8 linux-aarch64-910b-1 linux-aarch64-910b-2 linux-aarch64-910b-4 linux-aarch64-910b-8 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: vllm-project-vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-910b-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b1-1" data-labels="linux-aarch64-a2b1-1|linux-aarch64-a2b1-2|linux-aarch64-a2b1-4|linux-aarch64-a2b1-8" data-clusters="gy-001" data-models="910B1" data-search="linux-aarch64-a2b1-{1,2,4,8} linux-aarch64-a2b1-{1,2,4,8} 1/2/4/8 × ascend-1980 direct vllm-project linux-aarch64-a2b1-1 linux-aarch64-a2b1-2 linux-aarch64-a2b1-4 linux-aarch64-a2b1-8 linux-aarch64-a2b1-1 linux-aarch64-a2b1-2 linux-aarch64-a2b1-4 linux-aarch64-a2b1-8 gy-001 910B1 Ascend 910B1" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: vllm-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b1-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-1" data-labels="linux-aarch64-a2b3-1|linux-aarch64-a2b3-2|linux-aarch64-a2b3-4|linux-aarch64-a2b3-8|linux-aarch64-a2b3-fed-1|linux-aarch64-a2b3-fed-2|linux-aarch64-a2b3-fed-4|linux-aarch64-a2b3-fed-8" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3" data-search="linux-aarch64-a2b3-{1,2,4,8} linux-aarch64-a2b3-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-8 linux-aarch64-a2b3-fed-1 linux-aarch64-a2b3-fed-2 linux-aarch64-a2b3-fed-4 linux-aarch64-a2b3-fed-8 linux-aarch64-a2b3-1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-8 ascend-hk-001 wlcb-001 karc 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-test-0" data-labels="gy-005|linux-aarch64-a3-800t-test-0" data-clusters="cn12-001" data-models="CPU" data-search="linux-aarch64-a3-800t-test-0 linux-aarch64-a3-800t-test-0-cn12-001 on-demand direct vllm-project-vllm-ascend gy-005 linux-aarch64-a3-800t-test-0 linux-aarch64-a3-800t-test-0-cn12-001 linux-aarch64-a3-800t-test-0 cn12-001 CPU" title="cards: on-demand; direct; namespace: vllm-project-vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800t-test-0</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-test-0-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: CPU-only"><span class="target-cluster">cn12-001</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-loop-2" data-labels="gy-005|linux-aarch64-a3-loop-16|linux-aarch64-a3-loop-2" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3-loop-{2,16} linux-aarch64-a3-loop-{2,16} 2/16 × ascend-1980 direct vllm-project gy-005 linux-aarch64-a3-loop-16 linux-aarch64-a3-loop-2 linux-aarch64-a3-loop-2 linux-aarch64-a3-loop-16 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/16 × ascend-1980; direct; namespace: vllm-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-loop-{2,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-loop-1" data-labels="hk-001|linux-aarch64-a2b3-loop-1|linux-aarch64-a2b3-loop-8" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2b3-loop-{1,8} linux-aarch64-a2b3-loop-{1,8} 1/8 × ascend-1980 direct vllm-project hk-001 linux-aarch64-a2b3-loop-1 linux-aarch64-a2b3-loop-8 linux-aarch64-a2b3-loop-1 linux-aarch64-a2b3-loop-8 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/8 × ascend-1980; direct; namespace: vllm-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-loop-{1,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-test-16" data-labels="cn12-001|linux-aarch64-a3-800i-test-16" data-clusters="cn12-001" data-models="910C 800I" data-search="linux-aarch64-a3-800i-test-16 linux-aarch64-a3-800i-test-16-cn12-001 16 × ascend-1980 direct vllm-project-vllm-ascend cn12-001 linux-aarch64-a3-800i-test-16 linux-aarch64-a3-800i-test-16-cn12-001 linux-aarch64-a3-800i-test-16 cn12-001 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 16 × ascend-1980; direct; namespace: vllm-project-vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-test-16</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-test-16-cn12-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-fed-1" data-labels="linux-aarch64-a2-fed-1|linux-aarch64-a2-fed-2|linux-aarch64-a2-fed-4|linux-aarch64-a2-fed-8" data-clusters="ascend-hk-001 karc wlcb-001 gy-001" data-models="910B1|910B3|910B4|910B4-1" data-search="linux-aarch64-a2-fed-{1,2,4,8} linux-aarch64-a2-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-fed-1 linux-aarch64-a2-fed-2 linux-aarch64-a2-fed-4 linux-aarch64-a2-fed-8 linux-aarch64-a2-fed-1 linux-aarch64-a2-fed-2 linux-aarch64-a2-fed-4 linux-aarch64-a2-fed-8 ascend-hk-001 karc wlcb-001 gy-001 910B1 910B3 910B4 910B4-1 Ascend 910B1 Ascend 910B3 Ascend 910B4 Ascend 910B4-1" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: Ascend 910B3 (4 nodes × 8 cards); Ascend 910B4 (4 nodes × 8 cards); Ascend 910B4-1 (2 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B3, 910B4, 910B4-1</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-test-16-gy005" data-labels="linux-aarch64-a3-test-16-gy005" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3-test-16-gy005 linux-aarch64-a3-test-16-gy005 16 × ascend-1980 direct vllm-project linux-aarch64-a3-test-16-gy005 linux-aarch64-a3-test-16-gy005 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 16 × ascend-1980; direct; namespace: vllm-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-test-16-gy005</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a5-fed-1" data-labels="linux-aarch64-a5-950dt-fed-1|linux-aarch64-a5-950dt-fed-2|linux-aarch64-a5-950dt-fed-4|linux-aarch64-a5-950dt-fed-8|linux-aarch64-a5-fed-1|linux-aarch64-a5-fed-2|linux-aarch64-a5-fed-4|linux-aarch64-a5-fed-8|linux-aarch64-a5-vllm-ascend-950dt-fed-1|linux-aarch64-a5-vllm-ascend-950dt-fed-2|linux-aarch64-a5-vllm-ascend-950dt-fed-4|linux-aarch64-a5-vllm-ascend-950dt-fed-8" data-clusters="wlcb-002" data-models="950DT" data-search="linux-aarch64-a5-fed-{1,2,4,8} linux-aarch64-a5-vllm-ascend-950dt-fed-{1,2,4,8} 1/2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-aarch64-a5-950dt-fed-1 linux-aarch64-a5-950dt-fed-2 linux-aarch64-a5-950dt-fed-4 linux-aarch64-a5-950dt-fed-8 linux-aarch64-a5-fed-1 linux-aarch64-a5-fed-2 linux-aarch64-a5-fed-4 linux-aarch64-a5-fed-8 linux-aarch64-a5-vllm-ascend-950dt-fed-1 linux-aarch64-a5-vllm-ascend-950dt-fed-2 linux-aarch64-a5-vllm-ascend-950dt-fed-4 linux-aarch64-a5-vllm-ascend-950dt-fed-8 linux-aarch64-a5-fed-1 linux-aarch64-a5-fed-2 linux-aarch64-a5-fed-4 linux-aarch64-a5-fed-8 wlcb-002 950DT Ascend 950DT" title="cards: 1/2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a5-fed-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-vllm-ascend-950dt-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: Ascend 950DT (8 nodes × 8 cards)"><span class="target-cluster">wlcb-002</span><span class="target-models">950DT</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b1-fed-1" data-labels="linux-aarch64-a2b1-fed-1|linux-aarch64-a2b1-fed-2|linux-aarch64-a2b1-fed-4|linux-aarch64-a2b1-fed-8" data-clusters="gy-001" data-models="910B1" data-search="linux-aarch64-a2b1-fed-{1,2,4,8} linux-aarch64-a2b1-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b1-fed-1 linux-aarch64-a2b1-fed-2 linux-aarch64-a2b1-fed-4 linux-aarch64-a2b1-fed-8 linux-aarch64-a2b1-fed-1 linux-aarch64-a2b1-fed-2 linux-aarch64-a2b1-fed-4 linux-aarch64-a2b1-fed-8 gy-001 910B1 Ascend 910B1" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b1-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 6 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b4-fed-1" data-labels="linux-aarch64-a2b4-fed-1|linux-aarch64-a2b4-fed-2|linux-aarch64-a2b4-fed-4|linux-aarch64-a2b4-fed-8" data-clusters="gy-001 karc" data-models="910B4|910B4-1" data-search="linux-aarch64-a2b4-fed-{1,2,4,8} linux-aarch64-a2b4-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b4-fed-1 linux-aarch64-a2b4-fed-2 linux-aarch64-a2b4-fed-4 linux-aarch64-a2b4-fed-8 linux-aarch64-a2b4-fed-1 linux-aarch64-a2b4-fed-2 linux-aarch64-a2b4-fed-4 linux-aarch64-a2b4-fed-8 gy-001 karc 910B4 910B4-1 Ascend 910B4 Ascend 910B4-1" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b4-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="gy-001: Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B4</span></span><span class="runner-target" title="karc: Ascend 910B4 (4 nodes × 8 cards); Ascend 910B4-1 (2 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B4, 910B4-1</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2" data-labels="linux-aarch64-a3-800i-16|linux-aarch64-a3-800i-2|linux-aarch64-a3-800i-4|linux-aarch64-a3-800i-8|linux-aarch64-a3-800i-fed-16|linux-aarch64-a3-800i-fed-2|linux-aarch64-a3-800i-fed-4|linux-aarch64-a3-800i-fed-8|linux-aarch64-a3-800i-feds-16|linux-aarch64-a3-800i-feds-2|linux-aarch64-a3-800i-feds-4|linux-aarch64-a3-800i-feds-8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-fed-16 linux-aarch64-a3-800i-fed-2 linux-aarch64-a3-800i-fed-4 linux-aarch64-a3-800i-fed-8 linux-aarch64-a3-800i-feds-16 linux-aarch64-a3-800i-feds-2 linux-aarch64-a3-800i-feds-4 linux-aarch64-a3-800i-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-2" data-labels="linux-aarch64-a3-800t-16|linux-aarch64-a3-800t-2|linux-aarch64-a3-800t-4|linux-aarch64-a3-800t-8" data-clusters="cn12-001" data-models="910C 800I" data-search="linux-aarch64-a3-800t-{2,4,8,16} linux-aarch64-a3-800t-{2,4,8,16} 2/4/8/16 × ascend-1980 direct vllm-project-vllm-ascend linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-16 cn12-001 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; direct; namespace: vllm-project-vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800t-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1-hk-001" data-labels="linux-aarch64-a2-1-hk-001|linux-aarch64-a2-2-hk-001|linux-aarch64-a2-4-hk-001|linux-aarch64-a2-8-hk-001" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2-{1,2,4,8}-hk-001 linux-aarch64-a2-{1,2,4,8}-hk-001 1/2/4/8 × ascend-1980 direct vllm-project-vllm-ascend linux-aarch64-a2-1-hk-001 linux-aarch64-a2-2-hk-001 linux-aarch64-a2-4-hk-001 linux-aarch64-a2-8-hk-001 linux-aarch64-a2-1-hk-001 linux-aarch64-a2-2-hk-001 linux-aarch64-a2-4-hk-001 linux-aarch64-a2-8-hk-001 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: vllm-project-vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}-hk-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b1b3-test-8-hk-001" data-labels="linux-aarch64-a2b1b3-test-8-hk-001" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2b1b3-test-8-hk-001 linux-aarch64-a2b1b3-test-8-hk-001 8 × ascend-1980 direct vllm-project-vllm-ascend linux-aarch64-a2b1b3-test-8-hk-001 linux-aarch64-a2b1b3-test-8-hk-001 ascend-hk-001 910B3 Ascend 910B3" title="cards: 8 × ascend-1980; direct; namespace: vllm-project-vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b1b3-test-8-hk-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b1-1-hk-001" data-labels="linux-aarch64-a2b1-1-hk-001|linux-aarch64-a2b1-2-hk-001|linux-aarch64-a2b1-4-hk-001|linux-aarch64-a2b1-8-hk-001" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2b1-{1,2,4,8}-hk-001 linux-aarch64-a2b1-{1,2,4,8}-hk-001 1/2/4/8 × ascend-1980 direct vllm-project-vllm-ascend linux-aarch64-a2b1-1-hk-001 linux-aarch64-a2b1-2-hk-001 linux-aarch64-a2b1-4-hk-001 linux-aarch64-a2b1-8-hk-001 linux-aarch64-a2b1-1-hk-001 linux-aarch64-a2b1-2-hk-001 linux-aarch64-a2b1-4-hk-001 linux-aarch64-a2b1-8-hk-001 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: vllm-project-vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b1-{1,2,4,8}-hk-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b4-1-hk-001" data-labels="linux-aarch64-a2b4-1-hk-001|linux-aarch64-a2b4-2-hk-001|linux-aarch64-a2b4-4-hk-001|linux-aarch64-a2b4-8-hk-001" data-clusters="ascend-hk-001" data-models="910B3" data-search="linux-aarch64-a2b4-{1,2,4,8}-hk-001 linux-aarch64-a2b4-{1,2,4,8}-hk-001 1/2/4/8 × ascend-1980 direct vllm-project-vllm-ascend linux-aarch64-a2b4-1-hk-001 linux-aarch64-a2b4-2-hk-001 linux-aarch64-a2b4-4-hk-001 linux-aarch64-a2b4-8-hk-001 linux-aarch64-a2b4-1-hk-001 linux-aarch64-a2b4-2-hk-001 linux-aarch64-a2b4-4-hk-001 linux-aarch64-a2b4-8-hk-001 ascend-hk-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; direct; namespace: vllm-project-vllm-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b4-{1,2,4,8}-hk-001</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-karc-fed-1" data-labels="karc|linux-aarch64-a2b3-karc-fed-1|linux-aarch64-a2b3-karc-fed-2|linux-aarch64-a2b3-karc-fed-4|linux-aarch64-a2b3-karc-fed-8" data-clusters="karc" data-models="910B3" data-search="linux-aarch64-a2b3-karc-fed-{1,2,4,8} linux-aarch64-a2b3-karc-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 karc linux-aarch64-a2b3-karc-fed-1 linux-aarch64-a2b3-karc-fed-2 linux-aarch64-a2b3-karc-fed-4 linux-aarch64-a2b3-karc-fed-8 linux-aarch64-a2b3-karc-fed-1 linux-aarch64-a2b3-karc-fed-2 linux-aarch64-a2b3-karc-fed-4 linux-aarch64-a2b3-karc-fed-8 karc 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-karc-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="karc: Ascend 910B3 (4 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-high-2" data-labels="linux-aarch64-a3-800i-fed-high-16|linux-aarch64-a3-800i-fed-high-2|linux-aarch64-a3-800i-fed-high-4|linux-aarch64-a3-800i-fed-high-8|linux-aarch64-a3-800i-feds-high-16|linux-aarch64-a3-800i-feds-high-2|linux-aarch64-a3-800i-feds-high-4|linux-aarch64-a3-800i-feds-high-8|linux-aarch64-a3-800i-high-16|linux-aarch64-a3-800i-high-2|linux-aarch64-a3-800i-high-4|linux-aarch64-a3-800i-high-8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-high-{2,4,8,16} linux-aarch64-a3-800i-feds-high-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-fed-high-16 linux-aarch64-a3-800i-fed-high-2 linux-aarch64-a3-800i-fed-high-4 linux-aarch64-a3-800i-fed-high-8 linux-aarch64-a3-800i-feds-high-16 linux-aarch64-a3-800i-feds-high-2 linux-aarch64-a3-800i-feds-high-4 linux-aarch64-a3-800i-feds-high-8 linux-aarch64-a3-800i-high-16 linux-aarch64-a3-800i-high-2 linux-aarch64-a3-800i-high-4 linux-aarch64-a3-800i-high-8 linux-aarch64-a3-800i-high-2 linux-aarch64-a3-800i-high-4 linux-aarch64-a3-800i-high-8 linux-aarch64-a3-800i-high-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-high-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-feds-high-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-nightly-fed-1" data-labels="linux-aarch64-a2b3-nightly-fed-1|linux-aarch64-a2b3-nightly-fed-2|linux-aarch64-a2b3-nightly-fed-4|linux-aarch64-a2b3-nightly-fed-8" data-clusters="ascend-hk-001 wlcb-001" data-models="910B3" data-search="linux-aarch64-a2b3-nightly-fed-{1,2,4,8} linux-aarch64-a2b3-nightly-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-nightly-fed-1 linux-aarch64-a2b3-nightly-fed-2 linux-aarch64-a2b3-nightly-fed-4 linux-aarch64-a2b3-nightly-fed-8 linux-aarch64-a2b3-nightly-fed-1 linux-aarch64-a2b3-nightly-fed-2 linux-aarch64-a2b3-nightly-fed-4 linux-aarch64-a2b3-nightly-fed-8 ascend-hk-001 wlcb-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-nightly-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-nightly-2" data-labels="linux-aarch64-a3-800i-fed-nightly-16|linux-aarch64-a3-800i-fed-nightly-2|linux-aarch64-a3-800i-fed-nightly-4|linux-aarch64-a3-800i-fed-nightly-8|linux-aarch64-a3-800i-feds-nightly-16|linux-aarch64-a3-800i-feds-nightly-2|linux-aarch64-a3-800i-feds-nightly-4|linux-aarch64-a3-800i-feds-nightly-8|linux-aarch64-a3-800i-nightly-16|linux-aarch64-a3-800i-nightly-2|linux-aarch64-a3-800i-nightly-4|linux-aarch64-a3-800i-nightly-8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-nightly-{2,4,8,16} linux-aarch64-a3-800i-feds-nightly-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-fed-nightly-16 linux-aarch64-a3-800i-fed-nightly-2 linux-aarch64-a3-800i-fed-nightly-4 linux-aarch64-a3-800i-fed-nightly-8 linux-aarch64-a3-800i-feds-nightly-16 linux-aarch64-a3-800i-feds-nightly-2 linux-aarch64-a3-800i-feds-nightly-4 linux-aarch64-a3-800i-feds-nightly-8 linux-aarch64-a3-800i-nightly-16 linux-aarch64-a3-800i-nightly-2 linux-aarch64-a3-800i-nightly-4 linux-aarch64-a3-800i-nightly-8 linux-aarch64-a3-800i-nightly-2 linux-aarch64-a3-800i-nightly-4 linux-aarch64-a3-800i-nightly-8 linux-aarch64-a3-800i-nightly-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-nightly-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-feds-nightly-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 8 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 8 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 8 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-nightly-2" data-labels="linux-aarch64-a3-800t-fed-nightly-16|linux-aarch64-a3-800t-fed-nightly-2|linux-aarch64-a3-800t-fed-nightly-4|linux-aarch64-a3-800t-fed-nightly-8|linux-aarch64-a3-800t-feds-nightly-16|linux-aarch64-a3-800t-feds-nightly-2|linux-aarch64-a3-800t-feds-nightly-4|linux-aarch64-a3-800t-feds-nightly-8|linux-aarch64-a3-800t-nightly-16|linux-aarch64-a3-800t-nightly-2|linux-aarch64-a3-800t-nightly-4|linux-aarch64-a3-800t-nightly-8" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3-800t-nightly-{2,4,8,16} linux-aarch64-a3-800t-feds-nightly-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-fed-nightly-16 linux-aarch64-a3-800t-fed-nightly-2 linux-aarch64-a3-800t-fed-nightly-4 linux-aarch64-a3-800t-fed-nightly-8 linux-aarch64-a3-800t-feds-nightly-16 linux-aarch64-a3-800t-feds-nightly-2 linux-aarch64-a3-800t-feds-nightly-4 linux-aarch64-a3-800t-feds-nightly-8 linux-aarch64-a3-800t-nightly-16 linux-aarch64-a3-800t-nightly-2 linux-aarch64-a3-800t-nightly-4 linux-aarch64-a3-800t-nightly-8 linux-aarch64-a3-800t-nightly-2 linux-aarch64-a3-800t-nightly-4 linux-aarch64-a3-800t-nightly-8 linux-aarch64-a3-800t-nightly-16 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800t-nightly-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-feds-nightly-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-karc-fed-2" data-labels="karc|linux-aarch64-a3-800i-karc-fed-16|linux-aarch64-a3-800i-karc-fed-2|linux-aarch64-a3-800i-karc-fed-4|linux-aarch64-a3-800i-karc-fed-8|linux-aarch64-a3-800i-karc-feds-16|linux-aarch64-a3-800i-karc-feds-2|linux-aarch64-a3-800i-karc-feds-4|linux-aarch64-a3-800i-karc-feds-8" data-clusters="karc" data-models="910C 800I|910C 800T-A3" data-search="linux-aarch64-a3-800i-karc-fed-{2,4,8,16} linux-aarch64-a3-800i-karc-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n karc linux-aarch64-a3-800i-karc-fed-16 linux-aarch64-a3-800i-karc-fed-2 linux-aarch64-a3-800i-karc-fed-4 linux-aarch64-a3-800i-karc-fed-8 linux-aarch64-a3-800i-karc-feds-16 linux-aarch64-a3-800i-karc-feds-2 linux-aarch64-a3-800i-karc-feds-4 linux-aarch64-a3-800i-karc-feds-8 linux-aarch64-a3-800i-karc-fed-2 linux-aarch64-a3-800i-karc-fed-4 linux-aarch64-a3-800i-karc-fed-8 linux-aarch64-a3-800i-karc-fed-16 karc 910C 800I 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800T-A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-karc-fed-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-karc-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 8 cards); Atlas 800T-A3 (910C) (2 nodes × 8 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-vllm-ascend-fed-2" data-labels="linux-aarch64-a3-800t-vllm-ascend-fed-16|linux-aarch64-a3-800t-vllm-ascend-fed-2|linux-aarch64-a3-800t-vllm-ascend-fed-4|linux-aarch64-a3-800t-vllm-ascend-fed-8|linux-aarch64-a3-800t-vllm-ascend-feds-16|linux-aarch64-a3-800t-vllm-ascend-feds-2|linux-aarch64-a3-800t-vllm-ascend-feds-4|linux-aarch64-a3-800t-vllm-ascend-feds-8" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3-800t-vllm-ascend-fed-{2,4,8,16} linux-aarch64-a3-800t-vllm-ascend-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-vllm-ascend-fed-16 linux-aarch64-a3-800t-vllm-ascend-fed-2 linux-aarch64-a3-800t-vllm-ascend-fed-4 linux-aarch64-a3-800t-vllm-ascend-fed-8 linux-aarch64-a3-800t-vllm-ascend-feds-16 linux-aarch64-a3-800t-vllm-ascend-feds-2 linux-aarch64-a3-800t-vllm-ascend-feds-4 linux-aarch64-a3-800t-vllm-ascend-feds-8 linux-aarch64-a3-800t-vllm-ascend-fed-2 linux-aarch64-a3-800t-vllm-ascend-fed-4 linux-aarch64-a3-800t-vllm-ascend-fed-8 linux-aarch64-a3-800t-vllm-ascend-fed-16 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800t-vllm-ascend-fed-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-vllm-ascend-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 8 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-cpu-1" data-labels="linux-amd64-cpu-1-hk|linux-amd64-cpu-16|linux-amd64-cpu-16-hk|linux-amd64-cpu-2-hk|linux-amd64-cpu-32-hk|linux-amd64-cpu-4-hk|linux-amd64-cpu-8-hk|linux-cpu-1|linux-cpu-16|linux-cpu-2|linux-cpu-4|linux-cpu-8" data-clusters="ascend-hk-001" data-models="CPU" data-search="linux-cpu-1 / linux-cpu-2 / linux-cpu-4 / linux-cpu-8 / linux-cpu-16 / linux-amd64-cpu-32-hk linux-amd64-cpu-{1,2,4,8,16,32}-hk cpu direct vllm-project linux-amd64-cpu-1-hk linux-amd64-cpu-16 linux-amd64-cpu-16-hk linux-amd64-cpu-2-hk linux-amd64-cpu-32-hk linux-amd64-cpu-4-hk linux-amd64-cpu-8-hk linux-cpu-1 linux-cpu-16 linux-cpu-2 linux-cpu-4 linux-cpu-8 linux-cpu-1 linux-cpu-2 linux-cpu-4 linux-cpu-8 linux-cpu-16 linux-amd64-cpu-32-hk ascend-hk-001 CPU" title="cards: cpu; direct; namespace: vllm-project">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-cpu-1 / linux-cpu-2 / linux-cpu-4 / linux-cpu-8 / linux-cpu-16 / linux-amd64-cpu-32-hk</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-cpu-{1,2,4,8,16,32}-hk</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: CPU-only"><span class="target-cluster">ascend-hk-001</span><span class="target-models">CPU</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>arc-fedsched-a2</code></div>
    </div>
  </div>

  <div class="project-row" data-name="xuedinge233/triton-ascend">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">xuedinge233/triton-ascend</span>
        <span class="project-count">2 groups · 6 runners</span>
      </button>
      <a class="project-link" href="https://github.com/xuedinge233/triton-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-amd64-cpu-8" data-labels="linux-amd64-cpu-16|linux-amd64-cpu-8" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-amd64-cpu-{8,16} linux-amd64-cpu-{8,16} cpu direct xuedinge233-triton-ascend linux-amd64-cpu-16 linux-amd64-cpu-8 linux-amd64-cpu-8 linux-amd64-cpu-16 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: xuedinge233-triton-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-cpu-{8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-cpu-1" data-labels="linux-aarch64-cpu-1|linux-aarch64-cpu-16|linux-aarch64-cpu-2|linux-aarch64-cpu-8" data-clusters="openmerlin-guiyang-005" data-models="CPU" data-search="linux-aarch64-cpu-{1,2,8,16} linux-aarch64-cpu-{1,2,8,16} cpu direct xuedinge233-triton-ascend linux-aarch64-cpu-1 linux-aarch64-cpu-16 linux-aarch64-cpu-2 linux-aarch64-cpu-8 linux-aarch64-cpu-1 linux-aarch64-cpu-2 linux-aarch64-cpu-8 linux-aarch64-cpu-16 openmerlin-guiyang-005 CPU" title="cards: cpu; direct; namespace: xuedinge233-triton-ascend">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-cpu-{1,2,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: CPU-only"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">CPU</span></span></div>
    </div>
      <div class="project-ns">project namespace: <code>xuedinge233-triton-ascend</code></div>
    </div>
  </div>

</div>
<div class="cluster-empty" id="runner-empty" hidden><p>No matching runners.</p></div>
<!-- CLUSTER_MAP_END -->
