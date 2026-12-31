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
    <span class="stat-num">1464</span>
    <span class="stat-label">NPU Cards</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">13</span>
    <span class="stat-label">Models</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">29</span>
    <span class="stat-label">Projects</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">504</span>
    <span class="stat-label">Runners</span>
  </div>
</div>
## 1. Clusters & hardware

<p class="cluster-legend">Each cluster lists its NPU machine models: node count, cards per node and total cards. Inventory snapshot: <code>scripts/cluster-map/cluster-inventory.yaml</code>.</p>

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
<span class="cluster-hint" id="inventory-hint" data-total="13 clusters · 1464 cards">13 clusters · 1464 cards</span>
</div>
<div class="inventory-grid" id="inventory-grid">
<div class="cluster-card inventory-card" data-name="cn12-001" data-aliases="ascend-cn12-001-cluster">
  <div class="cluster-card-header">
    <span class="cluster-name">cn12-001</span>
    <span class="cluster-meta">1 model · 12 nodes · 192 cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910C 800I" data-search="Atlas 800I A3 (910C, 560T) 910C 800I arm64 Ascend910 module-a3-16 ascend-snt9c">
          <td><span class="model-name">Atlas 800I A3 (910C, 560T)</span></td>
          <td>arm64</td>
          <td>12</td>
          <td>16</td>
          <td><strong>192</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: ascend-cn12-001-cluster</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="gy-001" data-aliases="ascend-infra-guiyang-cluster-001">
  <div class="cluster-card-header">
    <span class="cluster-name">gy-001</span>
    <span class="cluster-meta">3 models · 11 nodes · 88 cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="310P3" data-search="Ascend 310P3 310P3 arm64 310P3 ascend-310">
          <td><span class="model-name">Ascend 310P3</span></td>
          <td>arm64</td>
          <td>1</td>
          <td>8</td>
          <td><strong>8</strong></td>
        </tr>
        <tr class="model-row" data-model="910B1" data-search="Ascend 910B1 910B1 arm64 910B1 module-910b-8 ascend-1980">
          <td><span class="model-name">Ascend 910B1</span></td>
          <td>arm64</td>
          <td>4</td>
          <td>8</td>
          <td><strong>32</strong></td>
        </tr>
        <tr class="model-row" data-model="910B4" data-search="Ascend 910B4 910B4 arm64 910B4 module-910b-8 ascend-1980">
          <td><span class="model-name">Ascend 910B4</span></td>
          <td>arm64</td>
          <td>6</td>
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
    <span class="cluster-meta">1 model · 13 nodes · 104 cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910B3" data-search="Ascend 910B3 910B3 arm64 910B3 module-910b-8 ascend-1980">
          <td><span class="model-name">Ascend 910B3</span></td>
          <td>arm64</td>
          <td>13</td>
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
    <span class="cluster-meta">1 model · 8 nodes · 64 cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910B3" data-search="Ascend 910B3 910B3 arm64 910B3 module-910b-8 ascend-1980">
          <td><span class="model-name">Ascend 910B3</span></td>
          <td>arm64</td>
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
    <span class="cluster-meta">1 model · 8 nodes · 64 cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="950DT" data-search="Ascend 950DT 950DT arm64 Ascend950DT">
          <td><span class="model-name">Ascend 950DT</span></td>
          <td>arm64</td>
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
    <span class="cluster-meta">1 model · 9 nodes · 72 cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="310P3" data-search="Ascend 310P3 310P3 arm64 310P3 ascend-310">
          <td><span class="model-name">Ascend 310P3</span></td>
          <td>arm64</td>
          <td>9</td>
          <td>8</td>
          <td><strong>72</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: openmerlin-guiyang-003-cluster</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="openmerlin-guiyang-004" data-aliases="openmerlin-guiyang-004-cluster">
  <div class="cluster-card-header">
    <span class="cluster-name">openmerlin-guiyang-004</span>
    <span class="cluster-meta">1 model · 14 nodes · 224 cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910C 800T" data-search="Atlas 800T A3 (910C, 752T) 910C 800T arm64 Ascend910 module-a3-16 ascend-snt9c">
          <td><span class="model-name">Atlas 800T A3 (910C, 752T)</span></td>
          <td>arm64</td>
          <td>14</td>
          <td>16</td>
          <td><strong>224</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: openmerlin-guiyang-004-cluster</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="openmerlin-guiyang-005" data-aliases="openmerlin-guiyang-005-cluster">
  <div class="cluster-card-header">
    <span class="cluster-name">openmerlin-guiyang-005</span>
    <span class="cluster-meta">1 model · 9 nodes · 144 cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910C 800T" data-search="Atlas 800T A3 (910C, 752T) 910C 800T arm64 Ascend910 module-a3-16 ascend-snt9c">
          <td><span class="model-name">Atlas 800T A3 (910C, 752T)</span></td>
          <td>arm64</td>
          <td>9</td>
          <td>16</td>
          <td><strong>144</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: openmerlin-guiyang-005-cluster</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="openmerlin-guiyang-006" data-aliases="openmerlin-guiyang-006-cluster">
  <div class="cluster-card-header">
    <span class="cluster-name">openmerlin-guiyang-006</span>
    <span class="cluster-meta">1 model · 1 nodes · 8 cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910B4" data-search="Ascend 910B4 910B4 arm64 910B4 ascend-1980">
          <td><span class="model-name">Ascend 910B4</span></td>
          <td>arm64</td>
          <td>1</td>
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
    <span class="cluster-meta">1 model · 7 nodes · 112 cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910C 800I" data-search="Atlas 800I A3 (910C, 560T) 910C 800I arm64 Ascend910 module-a3-16 ascend-snt9c">
          <td><span class="model-name">Atlas 800I A3 (910C, 560T)</span></td>
          <td>arm64</td>
          <td>7</td>
          <td>16</td>
          <td><strong>112</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: ascend-aiframework</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="mind-third-ci" data-aliases="ascend-mind-third-ci">
  <div class="cluster-card-header">
    <span class="cluster-name">mind-third-ci</span>
    <span class="cluster-meta">1 model · 9 nodes · 144 cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910C 800I" data-search="Atlas 800I A3 (910C, 560T) 910C 800I arm64 Ascend910 module-a3-16 ascend-snt9c">
          <td><span class="model-name">Atlas 800I A3 (910C, 560T)</span></td>
          <td>arm64</td>
          <td>9</td>
          <td>16</td>
          <td><strong>144</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: ascend-mind-third-ci</div>
  </div>
</div>
<div class="cluster-card inventory-card" data-name="sh-002" data-aliases="openmerlin-sh-002-cluster">
  <div class="cluster-card-header">
    <span class="cluster-name">sh-002</span>
    <span class="cluster-meta">1 model · 7 nodes · 56 cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="950PR" data-search="Ascend 950PR 950PR amd64 Ascend950PR">
          <td><span class="model-name">Ascend 950PR</span></td>
          <td>amd64</td>
          <td>7</td>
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
    <span class="cluster-meta">9 models · 21 nodes · 192 cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="910B2" data-search="Ascend 910B2 910B2 arm64 910B2 Atlas-800T-A2 module-910b-8">
          <td><span class="model-name">Ascend 910B2</span></td>
          <td>arm64</td>
          <td>4</td>
          <td>8</td>
          <td><strong>32</strong></td>
        </tr>
        <tr class="model-row" data-model="910B3" data-search="Ascend 910B3 910B3 arm64 910B3 Atlas-800T-A2 module-910b-8">
          <td><span class="model-name">Ascend 910B3</span></td>
          <td>arm64</td>
          <td>4</td>
          <td>8</td>
          <td><strong>32</strong></td>
        </tr>
        <tr class="model-row" data-model="910B4" data-search="Ascend 910B4 910B4 arm64 910B4 Atlas-800T-A2 module-910b-8">
          <td><span class="model-name">Ascend 910B4</span></td>
          <td>arm64</td>
          <td>4</td>
          <td>8</td>
          <td><strong>32</strong></td>
        </tr>
        <tr class="model-row" data-model="910B4-1" data-search="Ascend 910B4-1 910B4-1 arm64 910B4-1 Atlas-800T-A2 module-910b-8">
          <td><span class="model-name">Ascend 910B4-1</span></td>
          <td>arm64</td>
          <td>2</td>
          <td>8</td>
          <td><strong>16</strong></td>
        </tr>
        <tr class="model-row" data-model="910C 800I" data-search="Atlas 800I A3 (910C) 910C 800I arm64 Ascend910 Atlas-800T-A3 module-a3-16 Ascend910A3-20">
          <td><span class="model-name">Atlas 800I A3 (910C)</span></td>
          <td>arm64</td>
          <td>1</td>
          <td>16</td>
          <td><strong>16</strong></td>
        </tr>
        <tr class="model-row" data-model="910C 800T-A3" data-search="Atlas 800T-A3 (910C) 910C 800T-A3 arm64 Ascend910 Atlas-800T-A3 module-a3-16 Ascend910A3-24">
          <td><span class="model-name">Atlas 800T-A3 (910C)</span></td>
          <td>arm64</td>
          <td>2</td>
          <td>16</td>
          <td><strong>32</strong></td>
        </tr>
        <tr class="model-row" data-model="950DT" data-search="Ascend 950DT 950DT arm64 Ascend950DT TS200-2280H-V2">
          <td><span class="model-name">Ascend 950DT</span></td>
          <td>arm64</td>
          <td>2</td>
          <td>8</td>
          <td><strong>16</strong></td>
        </tr>
        <tr class="model-row" data-model="950PR (amd64)" data-search="Ascend 950PR (amd64) 950PR (amd64) amd64 Ascend950PR TS200-2280H-V2">
          <td><span class="model-name">Ascend 950PR (amd64)</span></td>
          <td>amd64</td>
          <td>1</td>
          <td>8</td>
          <td><strong>8</strong></td>
        </tr>
        <tr class="model-row" data-model="950PR (arm64)" data-search="Ascend 950PR (arm64) 950PR (arm64) arm64 Ascend950PR TS200-2280H-V2">
          <td><span class="model-name">Ascend 950PR (arm64)</span></td>
          <td>arm64</td>
          <td>1</td>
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

## 2. Karmada runners — schedulable clusters & models

<p class="cluster-legend">Each project expands to its Karmada federated runner scale sets. Targets are resolved from the federation config (members / member selectors / scale-set selectors / fair-share pool). The highlighted label is the shortest registered <code>runs-on</code> alias; the scale set name is shown beside it when different. Legacy single-cluster runners are retired and no longer listed.</p>

<div class="cluster-toolbar">
<input type="search" id="runner-filter" class="cluster-filter" placeholder="Filter projects / labels / clusters / models (space-separated)" aria-label="Filter runners">
<select id="runner-model" class="cluster-npu-filter" aria-label="Filter by target model">
  <option value="">All target models</option>
  <option value="910B1">910B1 · 95</option>
  <option value="910B3">910B3 · 147</option>
  <option value="910B4">910B4 · 51</option>
  <option value="910C 800I">910C 800I · 192</option>
  <option value="910C 800T">910C 800T · 109</option>
  <option value="910C 800T-A3">910C 800T-A3 · 30</option>
  <option value="950PR">950PR · 11</option>
</select>
<span class="cluster-hint" id="runner-hint" data-total="29 projects · 504 runners">29 projects · 504 runners</span>
</div>
<div class="runner-map" id="runner-map">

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
    <div class="runner-row" data-label="linux-aarch64-a3-800i-roll-feds-2" data-labels="linux-aarch64-a3-800i-roll-feds-2|linux-aarch64-a3-800i-roll-feds-4|linux-aarch64-a3-800i-roll-feds-8|linux-aarch64-a3-800i-roll-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-roll-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-roll-fed-16 linux-aarch64-a3-800i-roll-fed-2 linux-aarch64-a3-800i-roll-fed-4 linux-aarch64-a3-800i-roll-fed-8 linux-aarch64-a3-800i-roll-feds-16 linux-aarch64-a3-800i-roll-feds-2 linux-aarch64-a3-800i-roll-feds-4 linux-aarch64-a3-800i-roll-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-roll-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-roll-test-feds-16" data-labels="linux-aarch64-a3-800i-roll-test-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-roll-test-feds-16 linux-aarch64-a3-800i-roll-test-feds-16 16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-roll-test-feds-16 linux-aarch64-a3-800i-roll-test-feds-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-roll-test-feds-16</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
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
    <div class="runner-row" data-label="linux-aarch64-a3-800i-areal-feds-2" data-labels="linux-aarch64-a3-800i-areal-feds-2|linux-aarch64-a3-800i-areal-feds-4|linux-aarch64-a3-800i-areal-feds-8|linux-aarch64-a3-800i-areal-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-areal-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-areal-fed-16 linux-aarch64-a3-800i-areal-fed-2 linux-aarch64-a3-800i-areal-fed-4 linux-aarch64-a3-800i-areal-fed-8 linux-aarch64-a3-800i-areal-feds-16 linux-aarch64-a3-800i-areal-feds-2 linux-aarch64-a3-800i-areal-feds-4 linux-aarch64-a3-800i-areal-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-areal-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-areal-test-feds-16" data-labels="linux-aarch64-a3-800i-areal-test-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-areal-test-feds-16 linux-aarch64-a3-800i-areal-test-feds-16 16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-areal-test-feds-16 linux-aarch64-a3-800i-areal-test-feds-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-areal-test-feds-16</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    </div>
  </div>

  <div class="project-row" data-name="ascend-gha-runners/org">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">ascend-gha-runners/org</span>
        <span class="project-count">1 runner</span>
      </button>
      <a class="project-link" href="https://github.com/ascend-gha-runners/org" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a5-org-fed-2" data-labels="linux-aarch64-a5-org-fed-2" data-clusters="wlcb-002" data-models="?" data-search="sh-001 linux-aarch64-a5-org-fed-2 2 × npu fed · a5 arc-fedsched-a5 linux-aarch64-a5 linux-aarch64-a5-2 linux-aarch64-a5-2-sh001 linux-aarch64-a5-org-fed-2 sh-001 wlcb002 sh-001 wlcb-002 ?" title="cards: 2 × npu; fed · a5; namespace: arc-fedsched-a5">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">sh-001</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-org-fed-2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    </div>
  </div>

  <div class="project-row" data-name="Ascend/docs">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">Ascend/docs</span>
        <span class="project-count">1 group · 4 runners</span>
      </button>
      <a class="project-link" href="https://github.com/Ascend/docs" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-ascend-docs-feds-2" data-labels="linux-aarch64-a3-800i-ascend-docs-feds-2|linux-aarch64-a3-800i-ascend-docs-feds-4|linux-aarch64-a3-800i-ascend-docs-feds-8|linux-aarch64-a3-800i-ascend-docs-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-ascend-docs-fed-{2,4,8,16} linux-aarch64-a3-800i-ascend-docs-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-ascend-docs-fed-16 linux-aarch64-a3-800i-ascend-docs-fed-2 linux-aarch64-a3-800i-ascend-docs-fed-4 linux-aarch64-a3-800i-ascend-docs-fed-8 linux-aarch64-a3-800i-ascend-docs-feds-16 linux-aarch64-a3-800i-ascend-docs-feds-2 linux-aarch64-a3-800i-ascend-docs-feds-4 linux-aarch64-a3-800i-ascend-docs-feds-8 linux-aarch64-a3-800i-ascend-docs-fed-2 linux-aarch64-a3-800i-ascend-docs-fed-4 linux-aarch64-a3-800i-ascend-docs-fed-8 linux-aarch64-a3-800i-ascend-docs-fed-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-ascend-docs-fed-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-ascend-docs-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    </div>
  </div>

  <div class="project-row" data-name="Ascend/pytorch">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">Ascend/pytorch</span>
        <span class="project-count">3 groups · 9 runners</span>
      </button>
      <a class="project-link" href="https://github.com/Ascend/pytorch" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-pytorch-feds-2" data-labels="linux-aarch64-a3-800i-pytorch-feds-2|linux-aarch64-a3-800i-pytorch-feds-4|linux-aarch64-a3-800i-pytorch-feds-8|linux-aarch64-a3-800i-pytorch-feds-16" data-clusters="aiframework cn12-001 mind-third-ci karc" data-models="910C 800I|910C 800T-A3" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-pytorch-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-pytorch-fed-16 linux-aarch64-a3-800i-pytorch-fed-2 linux-aarch64-a3-800i-pytorch-fed-4 linux-aarch64-a3-800i-pytorch-fed-8 linux-aarch64-a3-800i-pytorch-feds-16 linux-aarch64-a3-800i-pytorch-feds-2 linux-aarch64-a3-800i-pytorch-feds-4 linux-aarch64-a3-800i-pytorch-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci karc 910C 800I 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800I A3 (910C, 560T) Atlas 800T-A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-pytorch-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 16 cards); Atlas 800T-A3 (910C) (2 nodes × 16 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-pytorch-test-feds-16" data-labels="linux-aarch64-a3-800i-pytorch-test-feds-16" data-clusters="aiframework cn12-001 mind-third-ci karc" data-models="910C 800I|910C 800T-A3" data-search="linux-aarch64-a3-800i-pytorch-test-feds-16 linux-aarch64-a3-800i-pytorch-test-feds-16 16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-pytorch-test-feds-16 linux-aarch64-a3-800i-pytorch-test-feds-16 aiframework cn12-001 mind-third-ci karc 910C 800I 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800I A3 (910C, 560T) Atlas 800T-A3 (910C)" title="cards: 16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-pytorch-test-feds-16</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 16 cards); Atlas 800T-A3 (910C) (2 nodes × 16 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-pytorch-karc-feds-2" data-labels="linux-aarch64-a3-800i-pytorch-karc-feds-2|linux-aarch64-a3-800i-pytorch-karc-feds-4|linux-aarch64-a3-800i-pytorch-karc-feds-8|linux-aarch64-a3-800i-pytorch-karc-feds-16" data-clusters="karc" data-models="910C 800I|910C 800T-A3" data-search="linux-aarch64-a3-800i-pytorch-karc-fed-{2,4,8,16} linux-aarch64-a3-800i-pytorch-karc-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-pytorch-karc-fed-16 linux-aarch64-a3-800i-pytorch-karc-fed-2 linux-aarch64-a3-800i-pytorch-karc-fed-4 linux-aarch64-a3-800i-pytorch-karc-fed-8 linux-aarch64-a3-800i-pytorch-karc-feds-16 linux-aarch64-a3-800i-pytorch-karc-feds-2 linux-aarch64-a3-800i-pytorch-karc-feds-4 linux-aarch64-a3-800i-pytorch-karc-feds-8 linux-aarch64-a3-800i-pytorch-karc-fed-2 linux-aarch64-a3-800i-pytorch-karc-fed-4 linux-aarch64-a3-800i-pytorch-karc-fed-8 linux-aarch64-a3-800i-pytorch-karc-fed-16 karc 910C 800I 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800T-A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-pytorch-karc-fed-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-pytorch-karc-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 16 cards); Atlas 800T-A3 (910C) (2 nodes × 16 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
    </div>
  </div>

  <div class="project-row" data-name="Ascend/sglang">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">Ascend/sglang</span>
        <span class="project-count">3 groups · 12 runners</span>
      </button>
      <a class="project-link" href="https://github.com/Ascend/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a3-ascend-sglang-fed-2" data-labels="linux-aarch64-a3-ascend-sglang-fed-2|linux-aarch64-a3-ascend-sglang-fed-4|linux-aarch64-a3-ascend-sglang-fed-8|linux-aarch64-a3-ascend-sglang-fed-16" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="linux-aarch64-a3-{2,4,8,16} linux-aarch64-a3-ascend-sglang-fed-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-16 linux-aarch64-a3-16- linux-aarch64-a3-2 linux-aarch64-a3-2- linux-aarch64-a3-4 linux-aarch64-a3-4- linux-aarch64-a3-8 linux-aarch64-a3-8- linux-aarch64-a3-ascend-sglang-fed-16 linux-aarch64-a3-ascend-sglang-fed-2 linux-aarch64-a3-ascend-sglang-fed-4 linux-aarch64-a3-ascend-sglang-fed-8 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-16 aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-ascend-sglang-fed-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-ascend-sglang-feds-2" data-labels="linux-aarch64-a3-800i-ascend-sglang-feds-2|linux-aarch64-a3-800i-ascend-sglang-feds-4|linux-aarch64-a3-800i-ascend-sglang-feds-8|linux-aarch64-a3-800i-ascend-sglang-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-ascend-sglang-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-ascend-sglang-fed-16 linux-aarch64-a3-800i-ascend-sglang-fed-2 linux-aarch64-a3-800i-ascend-sglang-fed-4 linux-aarch64-a3-800i-ascend-sglang-fed-8 linux-aarch64-a3-800i-ascend-sglang-feds-16 linux-aarch64-a3-800i-ascend-sglang-feds-2 linux-aarch64-a3-800i-ascend-sglang-feds-4 linux-aarch64-a3-800i-ascend-sglang-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-ascend-sglang-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-ascend-sglang-feds-2" data-labels="linux-aarch64-a3-800t-ascend-sglang-feds-2|linux-aarch64-a3-800t-ascend-sglang-feds-4|linux-aarch64-a3-800t-ascend-sglang-feds-8|linux-aarch64-a3-800t-ascend-sglang-feds-16" data-clusters="openmerlin-guiyang-004 openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3-800t-{2,4,8,16} linux-aarch64-a3-800t-ascend-sglang-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-ascend-sglang-fed-16 linux-aarch64-a3-800t-ascend-sglang-fed-2 linux-aarch64-a3-800t-ascend-sglang-fed-4 linux-aarch64-a3-800t-ascend-sglang-fed-8 linux-aarch64-a3-800t-ascend-sglang-feds-16 linux-aarch64-a3-800t-ascend-sglang-feds-2 linux-aarch64-a3-800t-ascend-sglang-feds-4 linux-aarch64-a3-800t-ascend-sglang-feds-8 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-16 openmerlin-guiyang-004 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800t-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-ascend-sglang-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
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
    <div class="runner-row" data-label="linux-amd64-a5-fla-fed-1" data-labels="linux-amd64-a5-fla-fed-1|linux-amd64-a5-fla-fed-2|linux-amd64-a5-fla-fed-4|linux-amd64-a5-fla-fed-8" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5-{1,2,4,8} linux-amd64-a5-fla-fed-{1,2,4,8} 1/2/4/8 × npu fed · a5 arc-fedsched-a5 linux-aarch64-a5-1 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 linux-amd64-a5-fla-fed-1 linux-amd64-a5-fla-fed-2 linux-amd64-a5-fla-fed-4 linux-amd64-a5-fla-fed-8 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 950PR Ascend 950PR" title="cards: 1/2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-a5-fla-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-fla-fed-1" data-labels="linux-aarch64-a2-fla-fed-1|linux-aarch64-a2-fla-fed-2|linux-aarch64-a2-fla-fed-4|linux-aarch64-a2-fla-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001" data-models="910B1|910B3|910B4" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-fla-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-fla-fed-1 linux-aarch64-a2-fla-fed-2 linux-aarch64-a2-fla-fed-4 linux-aarch64-a2-fla-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 910B1 910B3 910B4 Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-fla-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a5-fed-1" data-labels="linux-aarch64-a5-fed-1|linux-aarch64-a5-fed-2|linux-aarch64-a5-fed-4|linux-aarch64-a5-fed-8" data-clusters="wlcb-002" data-models="?" data-search="linux-aarch64-a5-{1,2,4,8} linux-aarch64-a5-fed-{1,2,4,8} 1/2/4/8 × npu fed · a5 arc-fedsched-a5 linux-aarch64-a5-1 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 linux-aarch64-a5-fed-1 linux-aarch64-a5-fed-2 linux-aarch64-a5-fed-4 linux-aarch64-a5-fed-8 linux-aarch64-a5-1 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 wlcb-002 ?" title="cards: 1/2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a5-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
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
    <div class="runner-row" data-label="linux-aarch64-a2-llamafactory-fed-1" data-labels="linux-aarch64-a2-llamafactory-fed-1|linux-aarch64-a2-llamafactory-fed-2|linux-aarch64-a2-llamafactory-fed-4|linux-aarch64-a2-llamafactory-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001" data-models="910B1|910B3|910B4" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-llamafactory-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-llamafactory-fed-1 linux-aarch64-a2-llamafactory-fed-2 linux-aarch64-a2-llamafactory-fed-4 linux-aarch64-a2-llamafactory-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 910B1 910B3 910B4 Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-llamafactory-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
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
    <div class="runner-row" data-label="linux-aarch64-a3-800i-torchturbo-feds-2" data-labels="linux-aarch64-a3-800i-torchturbo-feds-2|linux-aarch64-a3-800i-torchturbo-feds-4|linux-aarch64-a3-800i-torchturbo-feds-8|linux-aarch64-a3-800i-torchturbo-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-torchturbo-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-torchturbo-feds-16 linux-aarch64-a3-800i-torchturbo-feds-2 linux-aarch64-a3-800i-torchturbo-feds-4 linux-aarch64-a3-800i-torchturbo-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-torchturbo-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    </div>
  </div>

  <div class="project-row" data-name="khalil2ji3mp6/sglang-pri">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">khalil2ji3mp6/sglang-pri</span>
        <span class="project-count">4 groups · 16 runners</span>
      </button>
      <a class="project-link" href="https://github.com/khalil2ji3mp6/sglang-pri" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-amd64-a5-sglang-pri-fed-1" data-labels="linux-amd64-a5-sglang-pri-fed-1|linux-amd64-a5-sglang-pri-fed-2|linux-amd64-a5-sglang-pri-fed-4|linux-amd64-a5-sglang-pri-fed-8" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5-{1,2,4,8} linux-amd64-a5-sglang-pri-fed-{1,2,4,8} 1/2/4/8 × npu fed · a5 arc-fedsched-a5 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 linux-amd64-a5-sglang-pri-fed-1 linux-amd64-a5-sglang-pri-fed-2 linux-amd64-a5-sglang-pri-fed-4 linux-amd64-a5-sglang-pri-fed-8 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 950PR Ascend 950PR" title="cards: 1/2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-a5-sglang-pri-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-sglang-pri-fed-2" data-labels="linux-aarch64-a3-sglang-pri-fed-2|linux-aarch64-a3-sglang-pri-fed-4|linux-aarch64-a3-sglang-pri-fed-8|linux-aarch64-a3-sglang-pri-fed-16" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="linux-aarch64-a3-{2,4,8,16} linux-aarch64-a3-sglang-pri-fed-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-16 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-sglang-pri-fed-16 linux-aarch64-a3-sglang-pri-fed-2 linux-aarch64-a3-sglang-pri-fed-4 linux-aarch64-a3-sglang-pri-fed-8 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-16 aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-sglang-pri-fed-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-sglang-pri-feds-2" data-labels="linux-aarch64-a3-800i-sglang-pri-feds-2|linux-aarch64-a3-800i-sglang-pri-feds-4|linux-aarch64-a3-800i-sglang-pri-feds-8|linux-aarch64-a3-800i-sglang-pri-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-sglang-pri-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-sglang-pri-feds-16 linux-aarch64-a3-800i-sglang-pri-feds-2 linux-aarch64-a3-800i-sglang-pri-feds-4 linux-aarch64-a3-800i-sglang-pri-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-sglang-pri-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-sglang-pri-feds-2" data-labels="linux-aarch64-a3-800t-sglang-pri-feds-2|linux-aarch64-a3-800t-sglang-pri-feds-4|linux-aarch64-a3-800t-sglang-pri-feds-8|linux-aarch64-a3-800t-sglang-pri-feds-16" data-clusters="openmerlin-guiyang-004 openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3-800t-{2,4,8,16} linux-aarch64-a3-800t-sglang-pri-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-sglang-pri-feds-16 linux-aarch64-a3-800t-sglang-pri-feds-2 linux-aarch64-a3-800t-sglang-pri-feds-4 linux-aarch64-a3-800t-sglang-pri-feds-8 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-16 openmerlin-guiyang-004 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800t-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-sglang-pri-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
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
    <div class="runner-row" data-label="linux-aarch64-a2-smoke-fed-1" data-labels="linux-aarch64-a2-smoke-fed-1|linux-aarch64-a2-smoke-fed-2|linux-aarch64-a2-smoke-fed-4|linux-aarch64-a2-smoke-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001" data-models="910B1|910B3|910B4" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-smoke-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-smoke-fed-1 linux-aarch64-a2-smoke-fed-2 linux-aarch64-a2-smoke-fed-4 linux-aarch64-a2-smoke-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 910B1 910B3 910B4 Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-smoke-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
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
    <div class="runner-row" data-label="linux-aarch64-a2-swift-fed-1" data-labels="linux-aarch64-a2-swift-fed-1|linux-aarch64-a2-swift-fed-2|linux-aarch64-a2-swift-fed-4|linux-aarch64-a2-swift-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001" data-models="910B1|910B3|910B4" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-swift-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-swift-fed-1 linux-aarch64-a2-swift-fed-2 linux-aarch64-a2-swift-fed-4 linux-aarch64-a2-swift-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 910B1 910B3 910B4 Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-swift-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
    </div>
  </div>

  <div class="project-row" data-name="mooncake-ai-test/mooncake">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">mooncake-ai-test/mooncake</span>
        <span class="project-count">4 groups · 11 runners</span>
      </button>
      <a class="project-link" href="https://github.com/mooncake-ai-test/mooncake" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-amd64-a5-mooncake-fed-2" data-labels="linux-amd64-a5-mooncake-fed-2|linux-amd64-a5-mooncake-fed-4|linux-amd64-a5-mooncake-fed-8" data-clusters="sh-002" data-models="950PR" data-search="linux-amd64-a5-{2,4,8} linux-amd64-a5-mooncake-fed-{2,4,8} 2/4/8 × npu fed · a5 arc-fedsched-a5 linux-amd64-a5-2- linux-amd64-a5-4- linux-amd64-a5-8- linux-amd64-a5-mooncake-fed-2 linux-amd64-a5-mooncake-fed-4 linux-amd64-a5-mooncake-fed-8 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-8 sh-002 950PR Ascend 950PR" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-amd64-a5-{2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-amd64-a5-mooncake-fed-{2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="sh-002: Ascend 950PR (7 nodes × 8 cards)"><span class="target-cluster">sh-002</span><span class="target-models">950PR</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-mooncake-fed-2" data-labels="linux-aarch64-a2-mooncake-fed-2|linux-aarch64-a2-mooncake-fed-4|linux-aarch64-a2-mooncake-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001" data-models="910B1|910B3|910B4" data-search="linux-aarch64-a2-{2,4,8} linux-aarch64-a2-mooncake-fed-{2,4,8} 2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-2- linux-aarch64-a2-4- linux-aarch64-a2-8- linux-aarch64-a2-mooncake-fed-2 linux-aarch64-a2-mooncake-fed-4 linux-aarch64-a2-mooncake-fed-8 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 910B1 910B3 910B4 Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-mooncake-fed-{2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-mooncake-feds-2" data-labels="linux-aarch64-a3-800i-mooncake-feds-2|linux-aarch64-a3-800i-mooncake-feds-4|linux-aarch64-a3-800i-mooncake-feds-8|linux-aarch64-a3-800i-mooncake-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-mooncake-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16- linux-aarch64-a3-800i-2- linux-aarch64-a3-800i-4- linux-aarch64-a3-800i-8- linux-aarch64-a3-800i-mooncake-fed-16 linux-aarch64-a3-800i-mooncake-fed-2 linux-aarch64-a3-800i-mooncake-fed-4 linux-aarch64-a3-800i-mooncake-fed-8 linux-aarch64-a3-800i-mooncake-feds-16 linux-aarch64-a3-800i-mooncake-feds-2 linux-aarch64-a3-800i-mooncake-feds-4 linux-aarch64-a3-800i-mooncake-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-mooncake-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-mooncake-test-feds-16" data-labels="linux-aarch64-a3-800i-mooncake-test-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-mooncake-test-feds-16 linux-aarch64-a3-800i-mooncake-test-feds-16 16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-mooncake-test-feds-16 linux-aarch64-a3-800i-mooncake-test-feds-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-mooncake-test-feds-16</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    </div>
  </div>

  <div class="project-row" data-name="nv-action/vllm-benchmarks">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">nv-action/vllm-benchmarks</span>
        <span class="project-count">63 groups · 217 runners</span>
      </button>
      <a class="project-link" href="https://github.com/nv-action/vllm-benchmarks" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a5-benchmarks-fed-2" data-labels="linux-aarch64-a5-benchmarks-fed-2|linux-aarch64-a5-benchmarks-fed-4|linux-aarch64-a5-benchmarks-fed-8" data-clusters="wlcb-002" data-models="?" data-search="sh-001 linux-aarch64-a5-benchmarks-fed-{2,4,8} 2/4/8 × npu fed · a5 arc-fedsched-a5 linux-a5-2 linux-a5-4 linux-a5-8 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 linux-aarch64-a5-benchmarks-fed-2 linux-aarch64-a5-benchmarks-fed-4 linux-aarch64-a5-benchmarks-fed-8 sh-001 sh-001 sh-001 sh-001 wlcb-002 ?" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">sh-001</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-benchmarks-fed-{2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-nightly-a5-benchmarks-fed-2" data-labels="linux-aarch64-nightly-a5-benchmarks-fed-2|linux-aarch64-nightly-a5-benchmarks-fed-4|linux-aarch64-nightly-a5-benchmarks-fed-8" data-clusters="wlcb-002" data-models="?" data-search="sh-001 linux-aarch64-nightly-a5-benchmarks-fed-{2,4,8} 2/4/8 × npu fed · a5 arc-fedsched-a5 linux-aarch64-nightly-a5-2 linux-aarch64-nightly-a5-4 linux-aarch64-nightly-a5-8 linux-aarch64-nightly-a5-benchmarks-fed-2 linux-aarch64-nightly-a5-benchmarks-fed-4 linux-aarch64-nightly-a5-benchmarks-fed-8 sh-001 sh-001 sh-001 sh-001 wlcb-002 ?" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">sh-001</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-nightly-a5-benchmarks-fed-{2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-a5-2-vllm-bench-p1" data-labels="linux-a5-2-vllm-bench-p1|linux-a5-4-vllm-bench-p1|linux-a5-8-vllm-bench-p1" data-clusters="wlcb-002" data-models="?" data-search="prior=1 linux-a5-{2,4,8}-vllm-bench-p1 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p1 linux-a5-4 linux-a5-4-vllm-bench-p1 linux-a5-8 linux-a5-8-vllm-bench-p1 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=1 prior=1 prior=1 prior=1 wlcb-002 ?" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=1</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1-vllm-bench-p1" data-labels="linux-aarch64-a2-1-vllm-bench-p1|linux-aarch64-a2-2-vllm-bench-p1|linux-aarch64-a2-4-vllm-bench-p1|linux-aarch64-a2-8-vllm-bench-p1" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B3|?" data-search="prior=1 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p1 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p1 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p1 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p1 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p1 prior=1 prior=1 prior=1 prior=1 prior=1 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B3 ? Ascend 910B1 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=1</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2-vllm-bench-p1" data-labels="linux-aarch64-a3-2-vllm-bench-p1|linux-aarch64-a3-4-vllm-bench-p1" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=1 linux-aarch64-a3-{2,4}-vllm-bench-p1 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p1 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p1 prior=1 prior=1 prior=1 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=1</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-1-vllm-bench-p1" data-labels="linux-aarch64-a2b3-1-vllm-bench-p1|linux-aarch64-a2b3-2-vllm-bench-p1|linux-aarch64-a2b3-4-vllm-bench-p1|linux-aarch64-a2b3-8-vllm-bench-p1" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3|?" data-search="prior=1 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p1 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p1 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p1 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p1 prior=1 prior=1 prior=1 prior=1 prior=1 ascend-hk-001 wlcb-001 karc 910B3 ? Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=1</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2-vllm-bench-p1" data-labels="linux-aarch64-a3-800i-2-vllm-bench-p1|linux-aarch64-a3-800i-4-vllm-bench-p1|linux-aarch64-a3-800i-8-vllm-bench-p1|linux-aarch64-a3-800i-16-vllm-bench-p1" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=1 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p1 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p1 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p1 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p1 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p1 prior=1 prior=1 prior=1 prior=1 prior=1 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=1</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-2-vllm-bench-p1" data-labels="linux-aarch64-a3-800t-2-vllm-bench-p1|linux-aarch64-a3-800t-4-vllm-bench-p1|linux-aarch64-a3-800t-8-vllm-bench-p1|linux-aarch64-a3-800t-16-vllm-bench-p1" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=1 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p1 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p1 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p1 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p1 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p1 prior=1 prior=1 prior=1 prior=1 prior=1 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=1</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-a5-2-vllm-bench-p2" data-labels="linux-a5-2-vllm-bench-p2|linux-a5-4-vllm-bench-p2|linux-a5-8-vllm-bench-p2" data-clusters="wlcb-002" data-models="?" data-search="prior=2 linux-a5-{2,4,8}-vllm-bench-p2 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p2 linux-a5-4 linux-a5-4-vllm-bench-p2 linux-a5-8 linux-a5-8-vllm-bench-p2 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=2 prior=2 prior=2 prior=2 wlcb-002 ?" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1-vllm-bench-p2" data-labels="linux-aarch64-a2-1-vllm-bench-p2|linux-aarch64-a2-2-vllm-bench-p2|linux-aarch64-a2-4-vllm-bench-p2|linux-aarch64-a2-8-vllm-bench-p2" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B3|?" data-search="prior=2 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p2 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p2 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p2 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p2 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p2 prior=2 prior=2 prior=2 prior=2 prior=2 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B3 ? Ascend 910B1 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2-vllm-bench-p2" data-labels="linux-aarch64-a3-2-vllm-bench-p2|linux-aarch64-a3-4-vllm-bench-p2" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=2 linux-aarch64-a3-{2,4}-vllm-bench-p2 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p2 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p2 prior=2 prior=2 prior=2 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-1-vllm-bench-p2" data-labels="linux-aarch64-a2b3-1-vllm-bench-p2|linux-aarch64-a2b3-2-vllm-bench-p2|linux-aarch64-a2b3-4-vllm-bench-p2|linux-aarch64-a2b3-8-vllm-bench-p2" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3|?" data-search="prior=2 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p2 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p2 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p2 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p2 prior=2 prior=2 prior=2 prior=2 prior=2 ascend-hk-001 wlcb-001 karc 910B3 ? Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2-vllm-bench-p2" data-labels="linux-aarch64-a3-800i-2-vllm-bench-p2|linux-aarch64-a3-800i-4-vllm-bench-p2|linux-aarch64-a3-800i-8-vllm-bench-p2|linux-aarch64-a3-800i-16-vllm-bench-p2" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=2 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p2 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p2 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p2 prior=2 prior=2 prior=2 prior=2 prior=2 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-2-vllm-bench-p2" data-labels="linux-aarch64-a3-800t-2-vllm-bench-p2|linux-aarch64-a3-800t-4-vllm-bench-p2|linux-aarch64-a3-800t-8-vllm-bench-p2|linux-aarch64-a3-800t-16-vllm-bench-p2" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=2 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p2 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p2 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p2 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p2 prior=2 prior=2 prior=2 prior=2 prior=2 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=2</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-a5-2-vllm-bench-p3" data-labels="linux-a5-2-vllm-bench-p3|linux-a5-4-vllm-bench-p3|linux-a5-8-vllm-bench-p3" data-clusters="wlcb-002" data-models="?" data-search="prior=3 linux-a5-{2,4,8}-vllm-bench-p3 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p3 linux-a5-4 linux-a5-4-vllm-bench-p3 linux-a5-8 linux-a5-8-vllm-bench-p3 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=3 prior=3 prior=3 prior=3 wlcb-002 ?" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=3</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p3</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1-vllm-bench-p3" data-labels="linux-aarch64-a2-1-vllm-bench-p3|linux-aarch64-a2-2-vllm-bench-p3|linux-aarch64-a2-4-vllm-bench-p3|linux-aarch64-a2-8-vllm-bench-p3" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B3|?" data-search="prior=3 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p3 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p3 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p3 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p3 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p3 prior=3 prior=3 prior=3 prior=3 prior=3 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B3 ? Ascend 910B1 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=3</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p3</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2-vllm-bench-p3" data-labels="linux-aarch64-a3-2-vllm-bench-p3|linux-aarch64-a3-4-vllm-bench-p3" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=3 linux-aarch64-a3-{2,4}-vllm-bench-p3 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p3 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p3 prior=3 prior=3 prior=3 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=3</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p3</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-1-vllm-bench-p3" data-labels="linux-aarch64-a2b3-1-vllm-bench-p3|linux-aarch64-a2b3-2-vllm-bench-p3|linux-aarch64-a2b3-4-vllm-bench-p3|linux-aarch64-a2b3-8-vllm-bench-p3" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3|?" data-search="prior=3 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p3 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p3 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p3 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p3 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p3 prior=3 prior=3 prior=3 prior=3 prior=3 ascend-hk-001 wlcb-001 karc 910B3 ? Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=3</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p3</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2-vllm-bench-p3" data-labels="linux-aarch64-a3-800i-2-vllm-bench-p3|linux-aarch64-a3-800i-4-vllm-bench-p3|linux-aarch64-a3-800i-8-vllm-bench-p3|linux-aarch64-a3-800i-16-vllm-bench-p3" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=3 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p3 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p3 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p3 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p3 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p3 prior=3 prior=3 prior=3 prior=3 prior=3 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=3</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p3</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-2-vllm-bench-p3" data-labels="linux-aarch64-a3-800t-2-vllm-bench-p3|linux-aarch64-a3-800t-4-vllm-bench-p3|linux-aarch64-a3-800t-8-vllm-bench-p3|linux-aarch64-a3-800t-16-vllm-bench-p3" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=3 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p3 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p3 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p3 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p3 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p3 prior=3 prior=3 prior=3 prior=3 prior=3 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=3</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p3</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-a5-2-vllm-bench-p4" data-labels="linux-a5-2-vllm-bench-p4|linux-a5-4-vllm-bench-p4|linux-a5-8-vllm-bench-p4" data-clusters="wlcb-002" data-models="?" data-search="prior=4 linux-a5-{2,4,8}-vllm-bench-p4 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p4 linux-a5-4 linux-a5-4-vllm-bench-p4 linux-a5-8 linux-a5-8-vllm-bench-p4 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=4 prior=4 prior=4 prior=4 wlcb-002 ?" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p4</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1-vllm-bench-p4" data-labels="linux-aarch64-a2-1-vllm-bench-p4|linux-aarch64-a2-2-vllm-bench-p4|linux-aarch64-a2-4-vllm-bench-p4|linux-aarch64-a2-8-vllm-bench-p4" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B3|?" data-search="prior=4 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p4 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p4 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p4 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p4 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p4 prior=4 prior=4 prior=4 prior=4 prior=4 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B3 ? Ascend 910B1 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p4</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2-vllm-bench-p4" data-labels="linux-aarch64-a3-2-vllm-bench-p4|linux-aarch64-a3-4-vllm-bench-p4" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=4 linux-aarch64-a3-{2,4}-vllm-bench-p4 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p4 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p4 prior=4 prior=4 prior=4 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p4</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-1-vllm-bench-p4" data-labels="linux-aarch64-a2b3-1-vllm-bench-p4|linux-aarch64-a2b3-2-vllm-bench-p4|linux-aarch64-a2b3-4-vllm-bench-p4|linux-aarch64-a2b3-8-vllm-bench-p4" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3|?" data-search="prior=4 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p4 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p4 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p4 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p4 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p4 prior=4 prior=4 prior=4 prior=4 prior=4 ascend-hk-001 wlcb-001 karc 910B3 ? Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p4</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2-vllm-bench-p4" data-labels="linux-aarch64-a3-800i-2-vllm-bench-p4|linux-aarch64-a3-800i-4-vllm-bench-p4|linux-aarch64-a3-800i-8-vllm-bench-p4|linux-aarch64-a3-800i-16-vllm-bench-p4" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=4 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p4 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p4 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p4 prior=4 prior=4 prior=4 prior=4 prior=4 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p4</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-2-vllm-bench-p4" data-labels="linux-aarch64-a3-800t-2-vllm-bench-p4|linux-aarch64-a3-800t-4-vllm-bench-p4|linux-aarch64-a3-800t-8-vllm-bench-p4|linux-aarch64-a3-800t-16-vllm-bench-p4" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=4 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p4 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p4 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p4 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p4 prior=4 prior=4 prior=4 prior=4 prior=4 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=4</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p4</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-a5-2-vllm-bench-p5" data-labels="linux-a5-2-vllm-bench-p5|linux-a5-4-vllm-bench-p5|linux-a5-8-vllm-bench-p5" data-clusters="wlcb-002" data-models="?" data-search="prior=5 linux-a5-{2,4,8}-vllm-bench-p5 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p5 linux-a5-4 linux-a5-4-vllm-bench-p5 linux-a5-8 linux-a5-8-vllm-bench-p5 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=5 prior=5 prior=5 prior=5 wlcb-002 ?" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=5</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p5</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1-vllm-bench-p5" data-labels="linux-aarch64-a2-1-vllm-bench-p5|linux-aarch64-a2-2-vllm-bench-p5|linux-aarch64-a2-4-vllm-bench-p5|linux-aarch64-a2-8-vllm-bench-p5" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B3|?" data-search="prior=5 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p5 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p5 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p5 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p5 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p5 prior=5 prior=5 prior=5 prior=5 prior=5 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B3 ? Ascend 910B1 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=5</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p5</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2-vllm-bench-p5" data-labels="linux-aarch64-a3-2-vllm-bench-p5|linux-aarch64-a3-4-vllm-bench-p5" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=5 linux-aarch64-a3-{2,4}-vllm-bench-p5 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p5 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p5 prior=5 prior=5 prior=5 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=5</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p5</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-1-vllm-bench-p5" data-labels="linux-aarch64-a2b3-1-vllm-bench-p5|linux-aarch64-a2b3-2-vllm-bench-p5|linux-aarch64-a2b3-4-vllm-bench-p5|linux-aarch64-a2b3-8-vllm-bench-p5" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3|?" data-search="prior=5 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p5 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p5 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p5 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p5 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p5 prior=5 prior=5 prior=5 prior=5 prior=5 ascend-hk-001 wlcb-001 karc 910B3 ? Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=5</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p5</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2-vllm-bench-p5" data-labels="linux-aarch64-a3-800i-2-vllm-bench-p5|linux-aarch64-a3-800i-4-vllm-bench-p5|linux-aarch64-a3-800i-8-vllm-bench-p5|linux-aarch64-a3-800i-16-vllm-bench-p5" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=5 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p5 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p5 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p5 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p5 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p5 prior=5 prior=5 prior=5 prior=5 prior=5 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=5</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p5</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-2-vllm-bench-p5" data-labels="linux-aarch64-a3-800t-2-vllm-bench-p5|linux-aarch64-a3-800t-4-vllm-bench-p5|linux-aarch64-a3-800t-8-vllm-bench-p5|linux-aarch64-a3-800t-16-vllm-bench-p5" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=5 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p5 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p5 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p5 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p5 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p5 prior=5 prior=5 prior=5 prior=5 prior=5 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=5</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p5</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-a5-2-vllm-bench-p6" data-labels="linux-a5-2-vllm-bench-p6|linux-a5-4-vllm-bench-p6|linux-a5-8-vllm-bench-p6" data-clusters="wlcb-002" data-models="?" data-search="prior=6 linux-a5-{2,4,8}-vllm-bench-p6 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p6 linux-a5-4 linux-a5-4-vllm-bench-p6 linux-a5-8 linux-a5-8-vllm-bench-p6 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=6 prior=6 prior=6 prior=6 wlcb-002 ?" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=6</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p6</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1-vllm-bench-p6" data-labels="linux-aarch64-a2-1-vllm-bench-p6|linux-aarch64-a2-2-vllm-bench-p6|linux-aarch64-a2-4-vllm-bench-p6|linux-aarch64-a2-8-vllm-bench-p6" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B3|?" data-search="prior=6 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p6 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p6 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p6 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p6 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p6 prior=6 prior=6 prior=6 prior=6 prior=6 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B3 ? Ascend 910B1 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=6</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p6</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2-vllm-bench-p6" data-labels="linux-aarch64-a3-2-vllm-bench-p6|linux-aarch64-a3-4-vllm-bench-p6" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=6 linux-aarch64-a3-{2,4}-vllm-bench-p6 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p6 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p6 prior=6 prior=6 prior=6 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=6</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p6</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-1-vllm-bench-p6" data-labels="linux-aarch64-a2b3-1-vllm-bench-p6|linux-aarch64-a2b3-2-vllm-bench-p6|linux-aarch64-a2b3-4-vllm-bench-p6|linux-aarch64-a2b3-8-vllm-bench-p6" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3|?" data-search="prior=6 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p6 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p6 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p6 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p6 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p6 prior=6 prior=6 prior=6 prior=6 prior=6 ascend-hk-001 wlcb-001 karc 910B3 ? Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=6</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p6</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2-vllm-bench-p6" data-labels="linux-aarch64-a3-800i-2-vllm-bench-p6|linux-aarch64-a3-800i-4-vllm-bench-p6|linux-aarch64-a3-800i-8-vllm-bench-p6|linux-aarch64-a3-800i-16-vllm-bench-p6" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=6 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p6 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p6 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p6 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p6 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p6 prior=6 prior=6 prior=6 prior=6 prior=6 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=6</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p6</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-2-vllm-bench-p6" data-labels="linux-aarch64-a3-800t-2-vllm-bench-p6|linux-aarch64-a3-800t-4-vllm-bench-p6|linux-aarch64-a3-800t-8-vllm-bench-p6|linux-aarch64-a3-800t-16-vllm-bench-p6" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=6 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p6 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p6 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p6 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p6 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p6 prior=6 prior=6 prior=6 prior=6 prior=6 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=6</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p6</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-a5-2-vllm-bench-p7" data-labels="linux-a5-2-vllm-bench-p7|linux-a5-4-vllm-bench-p7|linux-a5-8-vllm-bench-p7" data-clusters="wlcb-002" data-models="?" data-search="prior=7 linux-a5-{2,4,8}-vllm-bench-p7 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p7 linux-a5-4 linux-a5-4-vllm-bench-p7 linux-a5-8 linux-a5-8-vllm-bench-p7 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=7 prior=7 prior=7 prior=7 wlcb-002 ?" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=7</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p7</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1-vllm-bench-p7" data-labels="linux-aarch64-a2-1-vllm-bench-p7|linux-aarch64-a2-2-vllm-bench-p7|linux-aarch64-a2-4-vllm-bench-p7|linux-aarch64-a2-8-vllm-bench-p7" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B3|?" data-search="prior=7 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p7 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p7 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p7 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p7 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p7 prior=7 prior=7 prior=7 prior=7 prior=7 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B3 ? Ascend 910B1 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=7</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p7</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2-vllm-bench-p7" data-labels="linux-aarch64-a3-2-vllm-bench-p7|linux-aarch64-a3-4-vllm-bench-p7" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=7 linux-aarch64-a3-{2,4}-vllm-bench-p7 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p7 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p7 prior=7 prior=7 prior=7 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=7</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p7</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-1-vllm-bench-p7" data-labels="linux-aarch64-a2b3-1-vllm-bench-p7|linux-aarch64-a2b3-2-vllm-bench-p7|linux-aarch64-a2b3-4-vllm-bench-p7|linux-aarch64-a2b3-8-vllm-bench-p7" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3|?" data-search="prior=7 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p7 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p7 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p7 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p7 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p7 prior=7 prior=7 prior=7 prior=7 prior=7 ascend-hk-001 wlcb-001 karc 910B3 ? Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=7</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p7</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2-vllm-bench-p7" data-labels="linux-aarch64-a3-800i-2-vllm-bench-p7|linux-aarch64-a3-800i-4-vllm-bench-p7|linux-aarch64-a3-800i-8-vllm-bench-p7|linux-aarch64-a3-800i-16-vllm-bench-p7" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=7 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p7 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p7 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p7 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p7 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p7 prior=7 prior=7 prior=7 prior=7 prior=7 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=7</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p7</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-2-vllm-bench-p7" data-labels="linux-aarch64-a3-800t-2-vllm-bench-p7|linux-aarch64-a3-800t-4-vllm-bench-p7|linux-aarch64-a3-800t-8-vllm-bench-p7|linux-aarch64-a3-800t-16-vllm-bench-p7" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=7 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p7 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p7 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p7 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p7 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p7 prior=7 prior=7 prior=7 prior=7 prior=7 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=7</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p7</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-a5-2-vllm-bench-p8" data-labels="linux-a5-2-vllm-bench-p8|linux-a5-4-vllm-bench-p8|linux-a5-8-vllm-bench-p8" data-clusters="wlcb-002" data-models="?" data-search="prior=8 linux-a5-{2,4,8}-vllm-bench-p8 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p8 linux-a5-4 linux-a5-4-vllm-bench-p8 linux-a5-8 linux-a5-8-vllm-bench-p8 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=8 prior=8 prior=8 prior=8 wlcb-002 ?" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=8</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p8</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1-vllm-bench-p8" data-labels="linux-aarch64-a2-1-vllm-bench-p8|linux-aarch64-a2-2-vllm-bench-p8|linux-aarch64-a2-4-vllm-bench-p8|linux-aarch64-a2-8-vllm-bench-p8" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B3|?" data-search="prior=8 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p8 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p8 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p8 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p8 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p8 prior=8 prior=8 prior=8 prior=8 prior=8 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B3 ? Ascend 910B1 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=8</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p8</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2-vllm-bench-p8" data-labels="linux-aarch64-a3-2-vllm-bench-p8|linux-aarch64-a3-4-vllm-bench-p8" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=8 linux-aarch64-a3-{2,4}-vllm-bench-p8 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p8 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p8 prior=8 prior=8 prior=8 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=8</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p8</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-1-vllm-bench-p8" data-labels="linux-aarch64-a2b3-1-vllm-bench-p8|linux-aarch64-a2b3-2-vllm-bench-p8|linux-aarch64-a2b3-4-vllm-bench-p8|linux-aarch64-a2b3-8-vllm-bench-p8" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3|?" data-search="prior=8 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p8 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p8 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p8 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p8 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p8 prior=8 prior=8 prior=8 prior=8 prior=8 ascend-hk-001 wlcb-001 karc 910B3 ? Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=8</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p8</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2-vllm-bench-p8" data-labels="linux-aarch64-a3-800i-2-vllm-bench-p8|linux-aarch64-a3-800i-4-vllm-bench-p8|linux-aarch64-a3-800i-8-vllm-bench-p8|linux-aarch64-a3-800i-16-vllm-bench-p8" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=8 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p8 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p8 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p8 prior=8 prior=8 prior=8 prior=8 prior=8 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=8</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p8</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-2-vllm-bench-p8" data-labels="linux-aarch64-a3-800t-2-vllm-bench-p8|linux-aarch64-a3-800t-4-vllm-bench-p8|linux-aarch64-a3-800t-8-vllm-bench-p8|linux-aarch64-a3-800t-16-vllm-bench-p8" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=8 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p8 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p8 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p8 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p8 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p8 prior=8 prior=8 prior=8 prior=8 prior=8 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=8</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p8</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-a5-2-vllm-bench-p9" data-labels="linux-a5-2-vllm-bench-p9|linux-a5-4-vllm-bench-p9|linux-a5-8-vllm-bench-p9" data-clusters="wlcb-002" data-models="?" data-search="prior=9 linux-a5-{2,4,8}-vllm-bench-p9 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p9 linux-a5-4 linux-a5-4-vllm-bench-p9 linux-a5-8 linux-a5-8-vllm-bench-p9 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=9 prior=9 prior=9 prior=9 wlcb-002 ?" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=9</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p9</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1-vllm-bench-p9" data-labels="linux-aarch64-a2-1-vllm-bench-p9|linux-aarch64-a2-2-vllm-bench-p9|linux-aarch64-a2-4-vllm-bench-p9|linux-aarch64-a2-8-vllm-bench-p9" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B3|?" data-search="prior=9 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p9 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p9 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p9 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p9 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p9 prior=9 prior=9 prior=9 prior=9 prior=9 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B3 ? Ascend 910B1 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=9</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p9</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2-vllm-bench-p9" data-labels="linux-aarch64-a3-2-vllm-bench-p9|linux-aarch64-a3-4-vllm-bench-p9" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=9 linux-aarch64-a3-{2,4}-vllm-bench-p9 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p9 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p9 prior=9 prior=9 prior=9 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=9</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p9</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-1-vllm-bench-p9" data-labels="linux-aarch64-a2b3-1-vllm-bench-p9|linux-aarch64-a2b3-2-vllm-bench-p9|linux-aarch64-a2b3-4-vllm-bench-p9|linux-aarch64-a2b3-8-vllm-bench-p9" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3|?" data-search="prior=9 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p9 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p9 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p9 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p9 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p9 prior=9 prior=9 prior=9 prior=9 prior=9 ascend-hk-001 wlcb-001 karc 910B3 ? Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=9</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p9</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2-vllm-bench-p9" data-labels="linux-aarch64-a3-800i-2-vllm-bench-p9|linux-aarch64-a3-800i-4-vllm-bench-p9|linux-aarch64-a3-800i-8-vllm-bench-p9|linux-aarch64-a3-800i-16-vllm-bench-p9" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=9 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p9 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p9 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p9 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p9 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p9 prior=9 prior=9 prior=9 prior=9 prior=9 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=9</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p9</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-2-vllm-bench-p9" data-labels="linux-aarch64-a3-800t-2-vllm-bench-p9|linux-aarch64-a3-800t-4-vllm-bench-p9|linux-aarch64-a3-800t-8-vllm-bench-p9|linux-aarch64-a3-800t-16-vllm-bench-p9" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=9 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p9 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p9 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p9 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p9 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p9 prior=9 prior=9 prior=9 prior=9 prior=9 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=9</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p9</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-a5-2-vllm-bench-p10" data-labels="linux-a5-2-vllm-bench-p10|linux-a5-4-vllm-bench-p10|linux-a5-8-vllm-bench-p10" data-clusters="wlcb-002" data-models="?" data-search="prior=10 linux-a5-{2,4,8}-vllm-bench-p10 2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-2 linux-a5-2-vllm-bench-p10 linux-a5-4 linux-a5-4-vllm-bench-p10 linux-a5-8 linux-a5-8-vllm-bench-p10 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 prior=10 prior=10 prior=10 prior=10 wlcb-002 ?" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=10</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-a5-{2,4,8}-vllm-bench-p10</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-1-vllm-bench-p10" data-labels="linux-aarch64-a2-1-vllm-bench-p10|linux-aarch64-a2-2-vllm-bench-p10|linux-aarch64-a2-4-vllm-bench-p10|linux-aarch64-a2-8-vllm-bench-p10" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B3|?" data-search="prior=10 linux-aarch64-a2-{1,2,4,8}-vllm-bench-p10 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-vllm-bench-p10 linux-aarch64-a2-2 linux-aarch64-a2-2-vllm-bench-p10 linux-aarch64-a2-4 linux-aarch64-a2-4-vllm-bench-p10 linux-aarch64-a2-8 linux-aarch64-a2-8-vllm-bench-p10 prior=10 prior=10 prior=10 prior=10 prior=10 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B3 ? Ascend 910B1 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=10</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-{1,2,4,8}-vllm-bench-p10</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-2-vllm-bench-p10" data-labels="linux-aarch64-a3-2-vllm-bench-p10|linux-aarch64-a3-4-vllm-bench-p10" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="prior=10 linux-aarch64-a3-{2,4}-vllm-bench-p10 2/4 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-2 linux-aarch64-a3-2-vllm-bench-p10 linux-aarch64-a3-4 linux-aarch64-a3-4-vllm-bench-p10 prior=10 prior=10 prior=10 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=10</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-{2,4}-vllm-bench-p10</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-1-vllm-bench-p10" data-labels="linux-aarch64-a2b3-1-vllm-bench-p10|linux-aarch64-a2b3-2-vllm-bench-p10|linux-aarch64-a2b3-4-vllm-bench-p10|linux-aarch64-a2b3-8-vllm-bench-p10" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3|?" data-search="prior=10 linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p10 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-vllm-bench-p10 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-vllm-bench-p10 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-vllm-bench-p10 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-vllm-bench-p10 prior=10 prior=10 prior=10 prior=10 prior=10 ascend-hk-001 wlcb-001 karc 910B3 ? Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=10</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-{1,2,4,8}-vllm-bench-p10</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-2-vllm-bench-p10" data-labels="linux-aarch64-a3-800i-2-vllm-bench-p10|linux-aarch64-a3-800i-4-vllm-bench-p10|linux-aarch64-a3-800i-8-vllm-bench-p10|linux-aarch64-a3-800i-16-vllm-bench-p10" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="prior=10 linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p10 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-vllm-bench-p10 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-vllm-bench-p10 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-vllm-bench-p10 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-vllm-bench-p10 prior=10 prior=10 prior=10 prior=10 prior=10 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=10</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-{2,4,8,16}-vllm-bench-p10</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-2-vllm-bench-p10" data-labels="linux-aarch64-a3-800t-2-vllm-bench-p10|linux-aarch64-a3-800t-4-vllm-bench-p10|linux-aarch64-a3-800t-8-vllm-bench-p10|linux-aarch64-a3-800t-16-vllm-bench-p10" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="prior=10 linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p10 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16-vllm-bench-p10 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2-vllm-bench-p10 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4-vllm-bench-p10 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8-vllm-bench-p10 prior=10 prior=10 prior=10 prior=10 prior=10 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">prior=10</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-{2,4,8,16}-vllm-bench-p10</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-1" data-labels="linux-aarch64-a3-800i-1" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-1 linux-aarch64-a3-800i-1 1 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-1 linux-aarch64-a3-800i-1 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 1 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-1</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    </div>
  </div>

  <div class="project-row" data-name="sgl-project/sgl-kernel-npu">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">sgl-project/sgl-kernel-npu</span>
        <span class="project-count">4 groups · 13 runners</span>
      </button>
      <a class="project-link" href="https://github.com/sgl-project/sgl-kernel-npu" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a3-sgl-kernel-fed-2" data-labels="linux-aarch64-a3-sgl-kernel-fed-2|linux-aarch64-a3-sgl-kernel-fed-4|linux-aarch64-a3-sgl-kernel-fed-8|linux-aarch64-a3-sgl-kernel-fed-16" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="linux-aarch64-a3-{2,4,8,16} linux-aarch64-a3-sgl-kernel-fed-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-16 linux-aarch64-a3-16- linux-aarch64-a3-2 linux-aarch64-a3-2- linux-aarch64-a3-4 linux-aarch64-a3-4- linux-aarch64-a3-8 linux-aarch64-a3-8- linux-aarch64-a3-sgl-kernel-fed-16 linux-aarch64-a3-sgl-kernel-fed-2 linux-aarch64-a3-sgl-kernel-fed-4 linux-aarch64-a3-sgl-kernel-fed-8 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-16 aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-sgl-kernel-fed-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-sgl-kernel-feds-2" data-labels="linux-aarch64-a3-800i-sgl-kernel-feds-2|linux-aarch64-a3-800i-sgl-kernel-feds-4|linux-aarch64-a3-800i-sgl-kernel-feds-8|linux-aarch64-a3-800i-sgl-kernel-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-sgl-kernel-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-sgl-kernel-fed-16 linux-aarch64-a3-800i-sgl-kernel-fed-2 linux-aarch64-a3-800i-sgl-kernel-fed-4 linux-aarch64-a3-800i-sgl-kernel-fed-8 linux-aarch64-a3-800i-sgl-kernel-feds-16 linux-aarch64-a3-800i-sgl-kernel-feds-2 linux-aarch64-a3-800i-sgl-kernel-feds-4 linux-aarch64-a3-800i-sgl-kernel-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-sgl-kernel-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-sgl-kernel-feds-2" data-labels="linux-aarch64-a3-800t-sgl-kernel-feds-2|linux-aarch64-a3-800t-sgl-kernel-feds-4|linux-aarch64-a3-800t-sgl-kernel-feds-8|linux-aarch64-a3-800t-sgl-kernel-feds-16" data-clusters="openmerlin-guiyang-004" data-models="910C 800T" data-search="linux-aarch64-a3-800t-{2,4,8,16} linux-aarch64-a3-800t-sgl-kernel-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-sgl-kernel-fed-16 linux-aarch64-a3-800t-sgl-kernel-fed-2 linux-aarch64-a3-800t-sgl-kernel-fed-4 linux-aarch64-a3-800t-sgl-kernel-fed-8 linux-aarch64-a3-800t-sgl-kernel-feds-16 linux-aarch64-a3-800t-sgl-kernel-feds-2 linux-aarch64-a3-800t-sgl-kernel-feds-4 linux-aarch64-a3-800t-sgl-kernel-feds-8 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-16 openmerlin-guiyang-004 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800t-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-sgl-kernel-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-sgl-kernel-test-feds-16" data-labels="linux-aarch64-a3-800i-sgl-kernel-test-feds-16" data-clusters="openmerlin-guiyang-004 openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3-800i-sgl-kernel-test-feds-16 linux-aarch64-a3-800i-sgl-kernel-test-feds-16 16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-sgl-kernel-test-feds-16 linux-aarch64-a3-800i-sgl-kernel-test-feds-16 openmerlin-guiyang-004 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-sgl-kernel-test-feds-16</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    </div>
  </div>

  <div class="project-row" data-name="sgl-project/sglang">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">sgl-project/sglang</span>
        <span class="project-count">4 groups · 16 runners</span>
      </button>
      <a class="project-link" href="https://github.com/sgl-project/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a3-sglang-fed-2" data-labels="linux-aarch64-a3-sglang-fed-2|linux-aarch64-a3-sglang-fed-4|linux-aarch64-a3-sglang-fed-8|linux-aarch64-a3-sglang-fed-16" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="linux-aarch64-a3-{2,4,8,16} linux-aarch64-a3-sglang-fed-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-16- linux-aarch64-a3-2- linux-aarch64-a3-4- linux-aarch64-a3-8- linux-aarch64-a3-sglang-fed-16 linux-aarch64-a3-sglang-fed-2 linux-aarch64-a3-sglang-fed-4 linux-aarch64-a3-sglang-fed-8 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-16 aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-sglang-fed-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-sglang-feds-2" data-labels="linux-aarch64-a3-800i-sglang-feds-2|linux-aarch64-a3-800i-sglang-feds-4|linux-aarch64-a3-800i-sglang-feds-8|linux-aarch64-a3-800i-sglang-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-sglang-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-sglang-fed-16 linux-aarch64-a3-800i-sglang-fed-2 linux-aarch64-a3-800i-sglang-fed-4 linux-aarch64-a3-800i-sglang-fed-8 linux-aarch64-a3-800i-sglang-feds-16 linux-aarch64-a3-800i-sglang-feds-2 linux-aarch64-a3-800i-sglang-feds-4 linux-aarch64-a3-800i-sglang-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-sglang-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-sglang-feds-2" data-labels="linux-aarch64-a3-800t-sglang-feds-2|linux-aarch64-a3-800t-sglang-feds-4|linux-aarch64-a3-800t-sglang-feds-8|linux-aarch64-a3-800t-sglang-feds-16" data-clusters="openmerlin-guiyang-004 openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3-800t-{2,4,8,16} linux-aarch64-a3-800t-sglang-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-sglang-fed-16 linux-aarch64-a3-800t-sglang-fed-2 linux-aarch64-a3-800t-sglang-fed-4 linux-aarch64-a3-800t-sglang-fed-8 linux-aarch64-a3-800t-sglang-feds-16 linux-aarch64-a3-800t-sglang-feds-2 linux-aarch64-a3-800t-sglang-feds-4 linux-aarch64-a3-800t-sglang-feds-8 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-16 openmerlin-guiyang-004 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800t-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-sglang-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-sglang-karc-feds-2" data-labels="linux-aarch64-a3-800i-sglang-karc-feds-2|linux-aarch64-a3-800i-sglang-karc-feds-4|linux-aarch64-a3-800i-sglang-karc-feds-8|linux-aarch64-a3-800i-sglang-karc-feds-16" data-clusters="karc" data-models="910C 800I|910C 800T-A3" data-search="linux-aarch64-a3-800i-sglang-karc-fed-{2,4,8,16} linux-aarch64-a3-800i-sglang-karc-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-sglang-karc-fed-16 linux-aarch64-a3-800i-sglang-karc-fed-2 linux-aarch64-a3-800i-sglang-karc-fed-4 linux-aarch64-a3-800i-sglang-karc-fed-8 linux-aarch64-a3-800i-sglang-karc-feds-16 linux-aarch64-a3-800i-sglang-karc-feds-2 linux-aarch64-a3-800i-sglang-karc-feds-4 linux-aarch64-a3-800i-sglang-karc-feds-8 linux-aarch64-a3-800i-sglang-karc-fed-2 linux-aarch64-a3-800i-sglang-karc-fed-4 linux-aarch64-a3-800i-sglang-karc-fed-8 linux-aarch64-a3-800i-sglang-karc-fed-16 karc 910C 800I 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800T-A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-sglang-karc-fed-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-sglang-karc-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 16 cards); Atlas 800T-A3 (910C) (2 nodes × 16 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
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
    <div class="runner-row" data-label="linux-aarch64-a2-sglang-omni-fed-1" data-labels="linux-aarch64-a2-sglang-omni-fed-1|linux-aarch64-a2-sglang-omni-fed-2|linux-aarch64-a2-sglang-omni-fed-4|linux-aarch64-a2-sglang-omni-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001" data-models="910B1|910B3|910B4" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-sglang-omni-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-sglang-omni-fed-1 linux-aarch64-a2-sglang-omni-fed-2 linux-aarch64-a2-sglang-omni-fed-4 linux-aarch64-a2-sglang-omni-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 910B1 910B3 910B4 Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-sglang-omni-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
    </div>
  </div>

  <div class="project-row" data-name="tile-ai/tilelang-mlir-ascend">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">tile-ai/tilelang-mlir-ascend</span>
        <span class="project-count">2 groups · 5 runners</span>
      </button>
      <a class="project-link" href="https://github.com/tile-ai/tilelang-mlir-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-tilelang-feds-2" data-labels="linux-aarch64-a3-800i-tilelang-feds-2|linux-aarch64-a3-800i-tilelang-feds-4|linux-aarch64-a3-800i-tilelang-feds-8|linux-aarch64-a3-800i-tilelang-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-tilelang-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-tilelang-fed-16 linux-aarch64-a3-800i-tilelang-fed-2 linux-aarch64-a3-800i-tilelang-fed-4 linux-aarch64-a3-800i-tilelang-fed-8 linux-aarch64-a3-800i-tilelang-feds-16 linux-aarch64-a3-800i-tilelang-feds-2 linux-aarch64-a3-800i-tilelang-feds-4 linux-aarch64-a3-800i-tilelang-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-tilelang-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-tilelang-test-feds-16" data-labels="linux-aarch64-a3-800i-tilelang-test-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-tilelang-test-feds-16 linux-aarch64-a3-800i-tilelang-test-feds-16 16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-tilelang-test-feds-16 linux-aarch64-a3-800i-tilelang-test-feds-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-tilelang-test-feds-16</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    </div>
  </div>

  <div class="project-row" data-name="triton-lang/triton-ascend">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">triton-lang/triton-ascend</span>
        <span class="project-count">4 groups · 13 runners</span>
      </button>
      <a class="project-link" href="https://github.com/triton-lang/triton-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2-triton-fed-1" data-labels="linux-aarch64-a2-triton-fed-1|linux-aarch64-a2-triton-fed-2|linux-aarch64-a2-triton-fed-4|linux-aarch64-a2-triton-fed-8" data-clusters="gy-001" data-models="910B1" data-search="linux-aarch64-a2b1-{1,2,4,8} linux-aarch64-a2-triton-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-triton-fed-1 linux-aarch64-a2-triton-fed-2 linux-aarch64-a2-triton-fed-4 linux-aarch64-a2-triton-fed-8 linux-aarch64-a2b1-1 linux-aarch64-a2b1-2 linux-aarch64-a2b1-4 linux-aarch64-a2b1-8 linux-aarch64-a2b1-1 linux-aarch64-a2b1-2 linux-aarch64-a2b1-4 linux-aarch64-a2b1-8 gy-001 910B1 Ascend 910B1" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b1-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-triton-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-triton-feds-2" data-labels="linux-aarch64-a3-800i-triton-feds-2|linux-aarch64-a3-800i-triton-feds-4|linux-aarch64-a3-800i-triton-feds-8|linux-aarch64-a3-800i-triton-feds-16" data-clusters="aiframework cn12-001 mind-third-ci karc" data-models="910C 800I|910C 800T-A3" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-triton-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-triton-fed-16 linux-aarch64-a3-800i-triton-fed-2 linux-aarch64-a3-800i-triton-fed-4 linux-aarch64-a3-800i-triton-fed-8 linux-aarch64-a3-800i-triton-feds-16 linux-aarch64-a3-800i-triton-feds-2 linux-aarch64-a3-800i-triton-feds-4 linux-aarch64-a3-800i-triton-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci karc 910C 800I 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800I A3 (910C, 560T) Atlas 800T-A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-triton-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 16 cards); Atlas 800T-A3 (910C) (2 nodes × 16 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-triton-test-feds-16" data-labels="linux-aarch64-a3-800i-triton-test-feds-16" data-clusters="aiframework cn12-001 mind-third-ci karc" data-models="910C 800I|910C 800T-A3" data-search="linux-aarch64-a3-800i-triton-test-feds-16 linux-aarch64-a3-800i-triton-test-feds-16 16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-triton-test-feds-16 linux-aarch64-a3-800i-triton-test-feds-16 aiframework cn12-001 mind-third-ci karc 910C 800I 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800I A3 (910C, 560T) Atlas 800T-A3 (910C)" title="cards: 16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-triton-test-feds-16</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 16 cards); Atlas 800T-A3 (910C) (2 nodes × 16 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-triton-karc-feds-2" data-labels="linux-aarch64-a3-800i-triton-karc-feds-2|linux-aarch64-a3-800i-triton-karc-feds-4|linux-aarch64-a3-800i-triton-karc-feds-8|linux-aarch64-a3-800i-triton-karc-feds-16" data-clusters="karc" data-models="910C 800I|910C 800T-A3" data-search="linux-aarch64-a3-800i-triton-karc-fed-{2,4,8,16} linux-aarch64-a3-800i-triton-karc-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-triton-karc-fed-16 linux-aarch64-a3-800i-triton-karc-fed-2 linux-aarch64-a3-800i-triton-karc-fed-4 linux-aarch64-a3-800i-triton-karc-fed-8 linux-aarch64-a3-800i-triton-karc-feds-16 linux-aarch64-a3-800i-triton-karc-feds-2 linux-aarch64-a3-800i-triton-karc-feds-4 linux-aarch64-a3-800i-triton-karc-feds-8 linux-aarch64-a3-800i-triton-karc-fed-2 linux-aarch64-a3-800i-triton-karc-fed-4 linux-aarch64-a3-800i-triton-karc-fed-8 linux-aarch64-a3-800i-triton-karc-fed-16 karc 910C 800I 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800T-A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-triton-karc-fed-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-triton-karc-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 16 cards); Atlas 800T-A3 (910C) (2 nodes × 16 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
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
    <div class="runner-row" data-label="linux-aarch64-a3-800i-rl-insight-feds-2" data-labels="linux-aarch64-a3-800i-rl-insight-feds-2|linux-aarch64-a3-800i-rl-insight-feds-4|linux-aarch64-a3-800i-rl-insight-feds-8|linux-aarch64-a3-800i-rl-insight-feds-16" data-clusters="aiframework cn12-001 mind-third-ci karc" data-models="910C 800I|?" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-rl-insight-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-rl-insight-feds-16 linux-aarch64-a3-800i-rl-insight-feds-2 linux-aarch64-a3-800i-rl-insight-feds-4 linux-aarch64-a3-800i-rl-insight-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci karc 910C 800I ? Atlas 800I A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-rl-insight-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: model not in inventory"><span class="target-cluster">aiframework</span><span class="target-models">?</span></span><span class="runner-target" title="cn12-001: model not in inventory"><span class="target-cluster">cn12-001</span><span class="target-models">?</span></span><span class="runner-target" title="mind-third-ci: model not in inventory"><span class="target-cluster">mind-third-ci</span><span class="target-models">?</span></span><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 16 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I</span></span></div>
    </div>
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
    <div class="runner-row" data-label="linux-aarch64-a3-verl-recipe-fed-2" data-labels="linux-aarch64-a3-verl-recipe-fed-2|linux-aarch64-a3-verl-recipe-fed-4|linux-aarch64-a3-verl-recipe-fed-8|linux-aarch64-a3-verl-recipe-fed-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-verl-recipe-fed-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-verl-recipe-fed-16 linux-aarch64-a3-verl-recipe-fed-2 linux-aarch64-a3-verl-recipe-fed-4 linux-aarch64-a3-verl-recipe-fed-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-verl-recipe-fed-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    </div>
  </div>

  <div class="project-row" data-name="vllm-ascend-ci-dev/vllm-ascend">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">vllm-ascend-ci-dev/vllm-ascend</span>
        <span class="project-count">1 runner</span>
      </button>
      <a class="project-link" href="https://github.com/vllm-ascend-ci-dev/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a5-ci-dev-fed-2" data-labels="linux-aarch64-a5-ci-dev-fed-2" data-clusters="wlcb-002" data-models="?" data-search="sh-001 linux-aarch64-a5-ci-dev-fed-2 2 × npu fed · a5 arc-fedsched-a5 linux-aarch64-a5-2 linux-aarch64-a5-ci-dev-fed-2 sh-001 sh-001 wlcb-002 ?" title="cards: 2 × npu; fed · a5; namespace: arc-fedsched-a5">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">sh-001</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-ci-dev-fed-2</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    </div>
  </div>

  <div class="project-row" data-name="vllm-ascend/vllm-ascend-recipes">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">vllm-ascend/vllm-ascend-recipes</span>
        <span class="project-count">3 groups · 11 runners</span>
      </button>
      <a class="project-link" href="https://github.com/vllm-ascend/vllm-ascend-recipes" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a5-recipes-fed-2" data-labels="linux-aarch64-a5-recipes-fed-2|linux-aarch64-a5-recipes-fed-4|linux-aarch64-a5-recipes-fed-8" data-clusters="wlcb-002" data-models="?" data-search="sh-001 linux-aarch64-a5-recipes-fed-{2,4,8} 2/4/8 × npu fed · a5 arc-fedsched-a5 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 linux-aarch64-a5-recipes-fed-2 linux-aarch64-a5-recipes-fed-4 linux-aarch64-a5-recipes-fed-8 sh-001 sh-001 sh-001 sh-001 wlcb-002 ?" title="cards: 2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">sh-001</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-recipes-fed-{2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b4-recipes-fed-1" data-labels="linux-aarch64-a2b4-recipes-fed-1|linux-aarch64-a2b4-recipes-fed-2|linux-aarch64-a2b4-recipes-fed-4|linux-aarch64-a2b4-recipes-fed-8" data-clusters="gy-001" data-models="910B4" data-search="linux-aarch64-a2b4-{1,2,4,8} linux-aarch64-a2b4-recipes-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b4-1 linux-aarch64-a2b4-2 linux-aarch64-a2b4-4 linux-aarch64-a2b4-8 linux-aarch64-a2b4-recipes-fed-1 linux-aarch64-a2b4-recipes-fed-2 linux-aarch64-a2b4-recipes-fed-4 linux-aarch64-a2b4-recipes-fed-8 linux-aarch64-a2b4-1 linux-aarch64-a2b4-2 linux-aarch64-a2b4-4 linux-aarch64-a2b4-8 gy-001 910B4 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b4-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b4-recipes-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="gy-001: Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B4</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-recipes-feds-2" data-labels="linux-aarch64-a3-800i-recipes-feds-2|linux-aarch64-a3-800i-recipes-feds-4|linux-aarch64-a3-800i-recipes-feds-8|linux-aarch64-a3-800i-recipes-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-recipes-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-recipes-fed-16 linux-aarch64-a3-800i-recipes-fed-2 linux-aarch64-a3-800i-recipes-fed-4 linux-aarch64-a3-800i-recipes-fed-8 linux-aarch64-a3-800i-recipes-feds-16 linux-aarch64-a3-800i-recipes-feds-2 linux-aarch64-a3-800i-recipes-feds-4 linux-aarch64-a3-800i-recipes-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-recipes-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    </div>
  </div>

  <div class="project-row" data-name="vllm-project/vllm-ascend">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">vllm-project/vllm-ascend</span>
        <span class="project-count">17 groups · 68 runners</span>
      </button>
      <a class="project-link" href="https://github.com/vllm-project/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a5-vllm-ascend-fed-1" data-labels="linux-aarch64-a5-vllm-ascend-fed-1|linux-aarch64-a5-vllm-ascend-fed-2|linux-aarch64-a5-vllm-ascend-fed-4|linux-aarch64-a5-vllm-ascend-fed-8" data-clusters="wlcb-002" data-models="?" data-search="linux-a5-{1,2,4,8} linux-aarch64-a5-vllm-ascend-fed-{1,2,4,8} 1/2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-a5-1 linux-a5-2 linux-a5-4 linux-a5-8 linux-aarch64-a5-1 linux-aarch64-a5-2 linux-aarch64-a5-4 linux-aarch64-a5-8 linux-aarch64-a5-vllm-ascend-fed-1 linux-aarch64-a5-vllm-ascend-fed-2 linux-aarch64-a5-vllm-ascend-fed-4 linux-aarch64-a5-vllm-ascend-fed-8 linux-a5-1 linux-a5-2 linux-a5-4 linux-a5-8 wlcb-002 ?" title="cards: 1/2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-a5-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-vllm-ascend-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b1b3-fed-1" data-labels="linux-aarch64-a2b1b3-fed-1|linux-aarch64-a2b1b3-fed-2|linux-aarch64-a2b1b3-fed-4|linux-aarch64-a2b1b3-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B3|?" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2b1b3-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2b1b3-1-hk-001 linux-aarch64-a2b1b3-2-hk-001 linux-aarch64-a2b1b3-4-hk-001 linux-aarch64-a2b1b3-8-hk-001 linux-aarch64-a2b1b3-fed-1 linux-aarch64-a2b1b3-fed-2 linux-aarch64-a2b1b3-fed-4 linux-aarch64-a2b1b3-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B3 ? Ascend 910B1 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b1b3-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-vllm-ascend-fed-2" data-labels="linux-aarch64-a3-vllm-ascend-fed-2|linux-aarch64-a3-vllm-ascend-fed-4|linux-aarch64-a3-vllm-ascend-fed-8|linux-aarch64-a3-vllm-ascend-fed-16" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-005" data-models="910C 800I|910C 800T" data-search="linux-aarch64-a3-{2,4,8,16} linux-aarch64-a3-vllm-ascend-fed-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-16 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-vllm-ascend-fed-16 linux-aarch64-a3-vllm-ascend-fed-2 linux-aarch64-a3-vllm-ascend-fed-4 linux-aarch64-a3-vllm-ascend-fed-8 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-16 aiframework cn12-001 mind-third-ci openmerlin-guiyang-005 910C 800I 910C 800T Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-vllm-ascend-fed-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-fed-1" data-labels="linux-aarch64-a2b3-fed-1|linux-aarch64-a2b3-fed-2|linux-aarch64-a2b3-fed-4|linux-aarch64-a2b3-fed-8" data-clusters="ascend-hk-001 wlcb-001 karc" data-models="910B3|?" data-search="linux-aarch64-a2b3-{1,2,4,8} linux-aarch64-a2b3-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-8 linux-aarch64-a2b3-fed-1 linux-aarch64-a2b3-fed-2 linux-aarch64-a2b3-fed-4 linux-aarch64-a2b3-fed-8 linux-aarch64-a2b3-1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-8 ascend-hk-001 wlcb-001 karc 910B3 ? Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-fed-1" data-labels="linux-aarch64-a2-fed-1|linux-aarch64-a2-fed-2|linux-aarch64-a2-fed-4|linux-aarch64-a2-fed-8" data-clusters="ascend-hk-001 karc wlcb-001 gy-001" data-models="910B1|910B3|910B4|?" data-search="linux-aarch64-a2-fed-{1,2,4,8} linux-aarch64-a2-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-fed-1 linux-aarch64-a2-fed-2 linux-aarch64-a2-fed-4 linux-aarch64-a2-fed-8 linux-aarch64-a2-fed-1 linux-aarch64-a2-fed-2 linux-aarch64-a2-fed-4 linux-aarch64-a2-fed-8 ascend-hk-001 karc wlcb-001 gy-001 910B1 910B3 910B4 ? Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a5-vllm-ascend-950dt-fed-1" data-labels="linux-aarch64-a5-vllm-ascend-950dt-fed-1|linux-aarch64-a5-vllm-ascend-950dt-fed-2|linux-aarch64-a5-vllm-ascend-950dt-fed-4|linux-aarch64-a5-vllm-ascend-950dt-fed-8" data-clusters="wlcb-002" data-models="?" data-search="linux-aarch64-a5-fed-{1,2,4,8} linux-aarch64-a5-vllm-ascend-950dt-fed-{1,2,4,8} 1/2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-aarch64-a5-950dt-fed-1 linux-aarch64-a5-950dt-fed-2 linux-aarch64-a5-950dt-fed-4 linux-aarch64-a5-950dt-fed-8 linux-aarch64-a5-fed-1 linux-aarch64-a5-fed-2 linux-aarch64-a5-fed-4 linux-aarch64-a5-fed-8 linux-aarch64-a5-vllm-ascend-950dt-fed-1 linux-aarch64-a5-vllm-ascend-950dt-fed-2 linux-aarch64-a5-vllm-ascend-950dt-fed-4 linux-aarch64-a5-vllm-ascend-950dt-fed-8 linux-aarch64-a5-fed-1 linux-aarch64-a5-fed-2 linux-aarch64-a5-fed-4 linux-aarch64-a5-fed-8 wlcb-002 ?" title="cards: 1/2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a5-fed-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-vllm-ascend-950dt-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a5-vllm-ascend-950pr-fed-1" data-labels="linux-aarch64-a5-vllm-ascend-950pr-fed-1|linux-aarch64-a5-vllm-ascend-950pr-fed-2|linux-aarch64-a5-vllm-ascend-950pr-fed-4|linux-aarch64-a5-vllm-ascend-950pr-fed-8" data-clusters="wlcb-002" data-models="?" data-search="linux-aarch64-a5-fed-{1,2,4,8} linux-aarch64-a5-vllm-ascend-950pr-fed-{1,2,4,8} 1/2/4/8 × npu fed · a5 arc-fedsched-a5-vllm linux-aarch64-a5-950pr-fed-1 linux-aarch64-a5-950pr-fed-2 linux-aarch64-a5-950pr-fed-4 linux-aarch64-a5-950pr-fed-8 linux-aarch64-a5-fed-1 linux-aarch64-a5-fed-2 linux-aarch64-a5-fed-4 linux-aarch64-a5-fed-8 linux-aarch64-a5-vllm-ascend-950pr-fed-1 linux-aarch64-a5-vllm-ascend-950pr-fed-2 linux-aarch64-a5-vllm-ascend-950pr-fed-4 linux-aarch64-a5-vllm-ascend-950pr-fed-8 linux-aarch64-a5-fed-1 linux-aarch64-a5-fed-2 linux-aarch64-a5-fed-4 linux-aarch64-a5-fed-8 wlcb-002 ?" title="cards: 1/2/4/8 × npu; fed · a5; namespace: arc-fedsched-a5-vllm">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a5-fed-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a5-vllm-ascend-950pr-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="wlcb-002: model not in inventory"><span class="target-cluster">wlcb-002</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b1-fed-1" data-labels="linux-aarch64-a2b1-fed-1|linux-aarch64-a2b1-fed-2|linux-aarch64-a2b1-fed-4|linux-aarch64-a2b1-fed-8" data-clusters="gy-001" data-models="910B1" data-search="linux-aarch64-a2b1-fed-{1,2,4,8} linux-aarch64-a2b1-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b1-fed-1 linux-aarch64-a2b1-fed-2 linux-aarch64-a2b1-fed-4 linux-aarch64-a2b1-fed-8 linux-aarch64-a2b1-fed-1 linux-aarch64-a2b1-fed-2 linux-aarch64-a2b1-fed-4 linux-aarch64-a2b1-fed-8 gy-001 910B1 Ascend 910B1" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b1-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b4-fed-1" data-labels="linux-aarch64-a2b4-fed-1|linux-aarch64-a2b4-fed-2|linux-aarch64-a2b4-fed-4|linux-aarch64-a2b4-fed-8" data-clusters="gy-001 karc" data-models="910B4|?" data-search="linux-aarch64-a2b4-fed-{1,2,4,8} linux-aarch64-a2b4-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b4-fed-1 linux-aarch64-a2b4-fed-2 linux-aarch64-a2b4-fed-4 linux-aarch64-a2b4-fed-8 linux-aarch64-a2b4-fed-1 linux-aarch64-a2b4-fed-2 linux-aarch64-a2b4-fed-4 linux-aarch64-a2b4-fed-8 gy-001 karc 910B4 ? Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b4-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="gy-001: Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B4</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-feds-2" data-labels="linux-aarch64-a3-800i-feds-2|linux-aarch64-a3-800i-feds-4|linux-aarch64-a3-800i-feds-8|linux-aarch64-a3-800i-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-fed-16 linux-aarch64-a3-800i-fed-2 linux-aarch64-a3-800i-fed-4 linux-aarch64-a3-800i-fed-8 linux-aarch64-a3-800i-feds-16 linux-aarch64-a3-800i-feds-2 linux-aarch64-a3-800i-feds-4 linux-aarch64-a3-800i-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-karc-fed-1" data-labels="linux-aarch64-a2b3-karc-fed-1|linux-aarch64-a2b3-karc-fed-2|linux-aarch64-a2b3-karc-fed-4|linux-aarch64-a2b3-karc-fed-8" data-clusters="karc" data-models="?" data-search="linux-aarch64-a2b3-karc-fed-{1,2,4,8} linux-aarch64-a2b3-karc-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-karc-fed-1 linux-aarch64-a2b3-karc-fed-2 linux-aarch64-a2b3-karc-fed-4 linux-aarch64-a2b3-karc-fed-8 linux-aarch64-a2b3-karc-fed-1 linux-aarch64-a2b3-karc-fed-2 linux-aarch64-a2b3-karc-fed-4 linux-aarch64-a2b3-karc-fed-8 karc ?" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-karc-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-feds-high-2" data-labels="linux-aarch64-a3-800i-feds-high-2|linux-aarch64-a3-800i-feds-high-4|linux-aarch64-a3-800i-feds-high-8|linux-aarch64-a3-800i-feds-high-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-high-{2,4,8,16} linux-aarch64-a3-800i-feds-high-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-fed-high-16 linux-aarch64-a3-800i-fed-high-2 linux-aarch64-a3-800i-fed-high-4 linux-aarch64-a3-800i-fed-high-8 linux-aarch64-a3-800i-feds-high-16 linux-aarch64-a3-800i-feds-high-2 linux-aarch64-a3-800i-feds-high-4 linux-aarch64-a3-800i-feds-high-8 linux-aarch64-a3-800i-high-16 linux-aarch64-a3-800i-high-2 linux-aarch64-a3-800i-high-4 linux-aarch64-a3-800i-high-8 linux-aarch64-a3-800i-high-2 linux-aarch64-a3-800i-high-4 linux-aarch64-a3-800i-high-8 linux-aarch64-a3-800i-high-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-high-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-feds-high-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-nightly-fed-1" data-labels="linux-aarch64-a2b3-nightly-fed-1|linux-aarch64-a2b3-nightly-fed-2|linux-aarch64-a2b3-nightly-fed-4|linux-aarch64-a2b3-nightly-fed-8" data-clusters="ascend-hk-001 wlcb-001" data-models="910B3" data-search="linux-aarch64-a2b3-nightly-fed-{1,2,4,8} linux-aarch64-a2b3-nightly-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-nightly-fed-1 linux-aarch64-a2b3-nightly-fed-2 linux-aarch64-a2b3-nightly-fed-4 linux-aarch64-a2b3-nightly-fed-8 linux-aarch64-a2b3-nightly-fed-1 linux-aarch64-a2b3-nightly-fed-2 linux-aarch64-a2b3-nightly-fed-4 linux-aarch64-a2b3-nightly-fed-8 ascend-hk-001 wlcb-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-nightly-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-feds-nightly-2" data-labels="linux-aarch64-a3-800i-feds-nightly-2|linux-aarch64-a3-800i-feds-nightly-4|linux-aarch64-a3-800i-feds-nightly-8|linux-aarch64-a3-800i-feds-nightly-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-nightly-{2,4,8,16} linux-aarch64-a3-800i-feds-nightly-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-fed-nightly-16 linux-aarch64-a3-800i-fed-nightly-2 linux-aarch64-a3-800i-fed-nightly-4 linux-aarch64-a3-800i-fed-nightly-8 linux-aarch64-a3-800i-feds-nightly-16 linux-aarch64-a3-800i-feds-nightly-2 linux-aarch64-a3-800i-feds-nightly-4 linux-aarch64-a3-800i-feds-nightly-8 linux-aarch64-a3-800i-nightly-16 linux-aarch64-a3-800i-nightly-2 linux-aarch64-a3-800i-nightly-4 linux-aarch64-a3-800i-nightly-8 linux-aarch64-a3-800i-nightly-2 linux-aarch64-a3-800i-nightly-4 linux-aarch64-a3-800i-nightly-8 linux-aarch64-a3-800i-nightly-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-nightly-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-feds-nightly-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-feds-nightly-2" data-labels="linux-aarch64-a3-800t-feds-nightly-2|linux-aarch64-a3-800t-feds-nightly-4|linux-aarch64-a3-800t-feds-nightly-8|linux-aarch64-a3-800t-feds-nightly-16" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3-800t-nightly-{2,4,8,16} linux-aarch64-a3-800t-feds-nightly-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-fed-nightly-16 linux-aarch64-a3-800t-fed-nightly-2 linux-aarch64-a3-800t-fed-nightly-4 linux-aarch64-a3-800t-fed-nightly-8 linux-aarch64-a3-800t-feds-nightly-16 linux-aarch64-a3-800t-feds-nightly-2 linux-aarch64-a3-800t-feds-nightly-4 linux-aarch64-a3-800t-feds-nightly-8 linux-aarch64-a3-800t-nightly-16 linux-aarch64-a3-800t-nightly-2 linux-aarch64-a3-800t-nightly-4 linux-aarch64-a3-800t-nightly-8 linux-aarch64-a3-800t-nightly-2 linux-aarch64-a3-800t-nightly-4 linux-aarch64-a3-800t-nightly-8 linux-aarch64-a3-800t-nightly-16 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800t-nightly-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-feds-nightly-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-karc-feds-2" data-labels="linux-aarch64-a3-800i-karc-feds-2|linux-aarch64-a3-800i-karc-feds-4|linux-aarch64-a3-800i-karc-feds-8|linux-aarch64-a3-800i-karc-feds-16" data-clusters="karc" data-models="910C 800I|910C 800T-A3" data-search="linux-aarch64-a3-800i-karc-fed-{2,4,8,16} linux-aarch64-a3-800i-karc-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-karc-fed-16 linux-aarch64-a3-800i-karc-fed-2 linux-aarch64-a3-800i-karc-fed-4 linux-aarch64-a3-800i-karc-fed-8 linux-aarch64-a3-800i-karc-feds-16 linux-aarch64-a3-800i-karc-feds-2 linux-aarch64-a3-800i-karc-feds-4 linux-aarch64-a3-800i-karc-feds-8 linux-aarch64-a3-800i-karc-fed-2 linux-aarch64-a3-800i-karc-fed-4 linux-aarch64-a3-800i-karc-fed-8 linux-aarch64-a3-800i-karc-fed-16 karc 910C 800I 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800T-A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-karc-fed-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-karc-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 16 cards); Atlas 800T-A3 (910C) (2 nodes × 16 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800t-vllm-ascend-feds-2" data-labels="linux-aarch64-a3-800t-vllm-ascend-feds-2|linux-aarch64-a3-800t-vllm-ascend-feds-4|linux-aarch64-a3-800t-vllm-ascend-feds-8|linux-aarch64-a3-800t-vllm-ascend-feds-16" data-clusters="openmerlin-guiyang-005" data-models="910C 800T" data-search="linux-aarch64-a3-800t-vllm-ascend-fed-{2,4,8,16} linux-aarch64-a3-800t-vllm-ascend-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800t-vllm-ascend-fed-16 linux-aarch64-a3-800t-vllm-ascend-fed-2 linux-aarch64-a3-800t-vllm-ascend-fed-4 linux-aarch64-a3-800t-vllm-ascend-fed-8 linux-aarch64-a3-800t-vllm-ascend-feds-16 linux-aarch64-a3-800t-vllm-ascend-feds-2 linux-aarch64-a3-800t-vllm-ascend-feds-4 linux-aarch64-a3-800t-vllm-ascend-feds-8 linux-aarch64-a3-800t-vllm-ascend-fed-2 linux-aarch64-a3-800t-vllm-ascend-fed-4 linux-aarch64-a3-800t-vllm-ascend-fed-8 linux-aarch64-a3-800t-vllm-ascend-fed-16 openmerlin-guiyang-005 910C 800T Atlas 800T A3 (910C, 752T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800t-vllm-ascend-fed-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800t-vllm-ascend-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span></div>
    </div>
    </div>
  </div>

  <div class="project-row" data-name="verl-project/uni-agent">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">verl-project/uni-agent</span>
        <span class="project-count">1 group · 4 runners</span>
      </button>
      <a class="project-link" href="https://github.com/verl-project/uni-agent" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2-uni-agent-fed-1" data-labels="linux-aarch64-a2-uni-agent-fed-1|linux-aarch64-a2-uni-agent-fed-2|linux-aarch64-a2-uni-agent-fed-4|linux-aarch64-a2-uni-agent-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001" data-models="910B1|910B3|910B4" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-uni-agent-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-uni-agent-fed-1 linux-aarch64-a2-uni-agent-fed-2 linux-aarch64-a2-uni-agent-fed-4 linux-aarch64-a2-uni-agent-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 910B1 910B3 910B4 Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-uni-agent-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
    </div>
  </div>

  <div class="project-row" data-name="verl-project/verl">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">verl-project/verl</span>
        <span class="project-count">4 groups · 16 runners</span>
      </button>
      <a class="project-link" href="https://github.com/verl-project/verl" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a3-verl-feds-2" data-labels="linux-aarch64-a3-verl-feds-2|linux-aarch64-a3-verl-feds-4|linux-aarch64-a3-verl-feds-8|linux-aarch64-a3-verl-feds-16" data-clusters="aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005 karc" data-models="910C 800I|910C 800T|910C 800T-A3" data-search="linux-aarch64-a3-{2,4,8,16} linux-aarch64-a3-verl-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-16 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-verl-feds-16 linux-aarch64-a3-verl-feds-2 linux-aarch64-a3-verl-feds-4 linux-aarch64-a3-verl-feds-8 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-16 aiframework cn12-001 mind-third-ci openmerlin-guiyang-004 openmerlin-guiyang-005 karc 910C 800I 910C 800T 910C 800T-A3 Atlas 800I A3 (910C) Atlas 800I A3 (910C, 560T) Atlas 800T A3 (910C, 752T) Atlas 800T-A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-verl-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="openmerlin-guiyang-004: Atlas 800T A3 (910C, 752T) (14 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-004</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="openmerlin-guiyang-005: Atlas 800T A3 (910C, 752T) (9 nodes × 16 cards)"><span class="target-cluster">openmerlin-guiyang-005</span><span class="target-models">910C 800T</span></span><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 16 cards); Atlas 800T-A3 (910C) (2 nodes × 16 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I, 910C 800T-A3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-verl-feds-2" data-labels="linux-aarch64-a3-800i-verl-feds-2|linux-aarch64-a3-800i-verl-feds-4|linux-aarch64-a3-800i-verl-feds-8|linux-aarch64-a3-800i-verl-feds-16" data-clusters="aiframework cn12-001 mind-third-ci karc" data-models="910C 800I|?" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-verl-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-verl-fed-16 linux-aarch64-a3-800i-verl-fed-2 linux-aarch64-a3-800i-verl-fed-4 linux-aarch64-a3-800i-verl-fed-8 linux-aarch64-a3-800i-verl-feds-16 linux-aarch64-a3-800i-verl-feds-2 linux-aarch64-a3-800i-verl-feds-4 linux-aarch64-a3-800i-verl-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci karc 910C 800I ? Atlas 800I A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-verl-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: model not in inventory"><span class="target-cluster">aiframework</span><span class="target-models">?</span></span><span class="runner-target" title="cn12-001: model not in inventory"><span class="target-cluster">cn12-001</span><span class="target-models">?</span></span><span class="runner-target" title="mind-third-ci: model not in inventory"><span class="target-cluster">mind-third-ci</span><span class="target-models">?</span></span><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 16 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2-verl-fed-1" data-labels="linux-aarch64-a2-verl-fed-1|linux-aarch64-a2-verl-fed-2|linux-aarch64-a2-verl-fed-4|linux-aarch64-a2-verl-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001" data-models="910B1|910B3|910B4" data-search="linux-aarch64-a2-verl-fed-{1,2,4,8} linux-aarch64-a2-verl-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-verl-fed-1 linux-aarch64-a2-verl-fed-2 linux-aarch64-a2-verl-fed-4 linux-aarch64-a2-verl-fed-8 linux-aarch64-a2-verl-fed-1 linux-aarch64-a2-verl-fed-2 linux-aarch64-a2-verl-fed-4 linux-aarch64-a2-verl-fed-8 ascend-hk-001 wlcb-001 gy-001 910B1 910B3 910B4 Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-verl-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-verl-karc-feds-2" data-labels="linux-aarch64-a3-800i-verl-karc-feds-2|linux-aarch64-a3-800i-verl-karc-feds-4|linux-aarch64-a3-800i-verl-karc-feds-8|linux-aarch64-a3-800i-verl-karc-feds-16" data-clusters="karc" data-models="910C 800I" data-search="linux-aarch64-a3-800i-verl-karc-feds-{2,4,8,16} linux-aarch64-a3-800i-verl-karc-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-verl-karc-feds-16 linux-aarch64-a3-800i-verl-karc-feds-2 linux-aarch64-a3-800i-verl-karc-feds-4 linux-aarch64-a3-800i-verl-karc-feds-8 linux-aarch64-a3-800i-verl-karc-feds-2 linux-aarch64-a3-800i-verl-karc-feds-4 linux-aarch64-a3-800i-verl-karc-feds-8 linux-aarch64-a3-800i-verl-karc-feds-16 karc 910C 800I Atlas 800I A3 (910C)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-verl-karc-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="karc: Atlas 800I A3 (910C) (1 nodes × 16 cards)"><span class="target-cluster">karc</span><span class="target-models">910C 800I</span></span></div>
    </div>
    </div>
  </div>

  <div class="project-row" data-name="verl-project/verl-omni">
    <div class="project-line">
      <button type="button" class="project-head" aria-expanded="false">
        <span class="project-toggle"></span>
        <span class="project-name-text">verl-project/verl-omni</span>
        <span class="project-count">3 groups · 12 runners</span>
      </button>
      <a class="project-link" href="https://github.com/verl-project/verl-omni" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
    </div>
    <div class="machine-list" hidden>
    <div class="runner-row" data-label="linux-aarch64-a2-omni-fed-1" data-labels="linux-aarch64-a2-omni-fed-1|linux-aarch64-a2-omni-fed-2|linux-aarch64-a2-omni-fed-4|linux-aarch64-a2-omni-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B3|910B4|?" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-omni-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-omni-fed-1 linux-aarch64-a2-omni-fed-2 linux-aarch64-a2-omni-fed-4 linux-aarch64-a2-omni-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B3 910B4 ? Ascend 910B1 Ascend 910B3 Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-omni-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards); Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1, 910B4</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b4-omni-fed-1" data-labels="linux-aarch64-a2b4-omni-fed-1|linux-aarch64-a2b4-omni-fed-2|linux-aarch64-a2b4-omni-fed-4|linux-aarch64-a2b4-omni-fed-8" data-clusters="gy-001 karc" data-models="910B4|?" data-search="linux-aarch64-a2b4-{1,2,4,8} linux-aarch64-a2b4-omni-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b4-1 linux-aarch64-a2b4-2 linux-aarch64-a2b4-4 linux-aarch64-a2b4-8 linux-aarch64-a2b4-omni-fed-1 linux-aarch64-a2b4-omni-fed-2 linux-aarch64-a2b4-omni-fed-4 linux-aarch64-a2b4-omni-fed-8 linux-aarch64-a2b4-1 linux-aarch64-a2b4-2 linux-aarch64-a2b4-4 linux-aarch64-a2b4-8 gy-001 karc 910B4 ? Ascend 910B4" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b4-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b4-omni-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="gy-001: Ascend 910B4 (6 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B4</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b4-omni-karc-fed-1" data-labels="linux-aarch64-a2b4-omni-karc-fed-1|linux-aarch64-a2b4-omni-karc-fed-2|linux-aarch64-a2b4-omni-karc-fed-4|linux-aarch64-a2b4-omni-karc-fed-8" data-clusters="karc" data-models="?" data-search="linux-aarch64-a2b4-omni-karc-fed-{1,2,4,8} linux-aarch64-a2b4-omni-karc-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b4-omni-karc-fed-1 linux-aarch64-a2b4-omni-karc-fed-2 linux-aarch64-a2b4-omni-karc-fed-4 linux-aarch64-a2b4-omni-karc-fed-8 linux-aarch64-a2b4-omni-karc-fed-1 linux-aarch64-a2b4-omni-karc-fed-2 linux-aarch64-a2b4-omni-karc-fed-4 linux-aarch64-a2b4-omni-karc-fed-8 karc ?" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b4-omni-karc-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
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
    <div class="runner-row" data-label="linux-aarch64-a2-verl-speco-fed-1" data-labels="linux-aarch64-a2-verl-speco-fed-1|linux-aarch64-a2-verl-speco-fed-2|linux-aarch64-a2-verl-speco-fed-4|linux-aarch64-a2-verl-speco-fed-8" data-clusters="ascend-hk-001 wlcb-001" data-models="910B3" data-search="linux-aarch64-a2-{1,2,4,8} linux-aarch64-a2-verl-speco-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-verl-speco-fed-1 linux-aarch64-a2-verl-speco-fed-2 linux-aarch64-a2-verl-speco-fed-4 linux-aarch64-a2-verl-speco-fed-8 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-8 ascend-hk-001 wlcb-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-verl-speco-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-verl-speco-fed-1" data-labels="linux-aarch64-a2b3-verl-speco-fed-1|linux-aarch64-a2b3-verl-speco-fed-2|linux-aarch64-a2b3-verl-speco-fed-4|linux-aarch64-a2b3-verl-speco-fed-8" data-clusters="ascend-hk-001 wlcb-001" data-models="910B3" data-search="linux-aarch64-a2b3-{1,2,4,8} linux-aarch64-a2b3-verl-speco-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-8 linux-aarch64-a2b3-verl-speco-fed-1 linux-aarch64-a2b3-verl-speco-fed-2 linux-aarch64-a2b3-verl-speco-fed-4 linux-aarch64-a2b3-verl-speco-fed-8 linux-aarch64-a2b3-1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-8 ascend-hk-001 wlcb-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b3-verl-speco-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b1b2b3-verl-speco-fed-1" data-labels="linux-aarch64-a2b1b2b3-verl-speco-fed-1|linux-aarch64-a2b1b2b3-verl-speco-fed-2|linux-aarch64-a2b1b2b3-verl-speco-fed-4|linux-aarch64-a2b1b2b3-verl-speco-fed-8" data-clusters="ascend-hk-001 wlcb-001 gy-001 karc" data-models="910B1|910B3|?" data-search="linux-aarch64-a2b1b2b3-{1,2,4,8} linux-aarch64-a2b1b2b3-verl-speco-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b1b2b3-1 linux-aarch64-a2b1b2b3-2 linux-aarch64-a2b1b2b3-4 linux-aarch64-a2b1b2b3-8 linux-aarch64-a2b1b2b3-verl-speco-fed-1 linux-aarch64-a2b1b2b3-verl-speco-fed-2 linux-aarch64-a2b1b2b3-verl-speco-fed-4 linux-aarch64-a2b1b2b3-verl-speco-fed-8 linux-aarch64-a2b1b2b3-1 linux-aarch64-a2b1b2b3-2 linux-aarch64-a2b1b2b3-4 linux-aarch64-a2b1b2b3-8 ascend-hk-001 wlcb-001 gy-001 karc 910B1 910B3 ? Ascend 910B1 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b1b2b3-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="gy-001: Ascend 910B1 (4 nodes × 8 cards)"><span class="target-cluster">gy-001</span><span class="target-models">910B1</span></span><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a2b3-verl-speco-karc-fed-1" data-labels="linux-aarch64-a2b3-verl-speco-karc-fed-1|linux-aarch64-a2b3-verl-speco-karc-fed-2|linux-aarch64-a2b3-verl-speco-karc-fed-4|linux-aarch64-a2b3-verl-speco-karc-fed-8" data-clusters="karc" data-models="?" data-search="linux-aarch64-a2b3-verl-speco-karc-fed-{1,2,4,8} linux-aarch64-a2b3-verl-speco-karc-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2b3-verl-speco-karc-fed-1 linux-aarch64-a2b3-verl-speco-karc-fed-2 linux-aarch64-a2b3-verl-speco-karc-fed-4 linux-aarch64-a2b3-verl-speco-karc-fed-8 linux-aarch64-a2b3-verl-speco-karc-fed-1 linux-aarch64-a2b3-verl-speco-karc-fed-2 linux-aarch64-a2b3-verl-speco-karc-fed-4 linux-aarch64-a2b3-verl-speco-karc-fed-8 karc ?" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-verl-speco-karc-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="karc: model not in inventory"><span class="target-cluster">karc</span><span class="target-models">?</span></span></div>
    </div>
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
    <div class="runner-row" data-label="linux-aarch64-a2-mojo-fed-1" data-labels="linux-aarch64-a2-mojo-fed-1|linux-aarch64-a2-mojo-fed-2|linux-aarch64-a2-mojo-fed-4|linux-aarch64-a2-mojo-fed-8" data-clusters="ascend-hk-001 wlcb-001" data-models="910B3" data-search="linux-aarch64-a2b3-{1,2,4,8} linux-aarch64-a2-mojo-fed-{1,2,4,8} 1/2/4/8 × ascend-1980 fed · a2-1980 arc-fedsched-a2 linux-aarch64-a2-mojo-fed-1 linux-aarch64-a2-mojo-fed-2 linux-aarch64-a2-mojo-fed-4 linux-aarch64-a2-mojo-fed-8 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-hk-001 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-hk-001 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-hk-001 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-hk-001 linux-aarch64-a2b3-1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-8 ascend-hk-001 wlcb-001 910B3 Ascend 910B3" title="cards: 1/2/4/8 × ascend-1980; fed · a2-1980; namespace: arc-fedsched-a2">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a2b3-{1,2,4,8}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a2-mojo-fed-{1,2,4,8}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="ascend-hk-001: Ascend 910B3 (13 nodes × 8 cards)"><span class="target-cluster">ascend-hk-001</span><span class="target-models">910B3</span></span><span class="runner-target" title="wlcb-001: Ascend 910B3 (8 nodes × 8 cards)"><span class="target-cluster">wlcb-001</span><span class="target-models">910B3</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-mojo-feds-2" data-labels="linux-aarch64-a3-800i-mojo-feds-2|linux-aarch64-a3-800i-mojo-feds-4|linux-aarch64-a3-800i-mojo-feds-8|linux-aarch64-a3-800i-mojo-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-{2,4,8,16} linux-aarch64-a3-800i-mojo-feds-{2,4,8,16} 2/4/8/16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-mojo-fed-16 linux-aarch64-a3-800i-mojo-fed-2 linux-aarch64-a3-800i-mojo-fed-4 linux-aarch64-a3-800i-mojo-fed-8 linux-aarch64-a3-800i-mojo-feds-16 linux-aarch64-a3-800i-mojo-feds-2 linux-aarch64-a3-800i-mojo-feds-4 linux-aarch64-a3-800i-mojo-feds-8 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 2/4/8/16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-{2,4,8,16}</span>
        <span class="runner-dir" title="runner scale set">scale set: linux-aarch64-a3-800i-mojo-feds-{2,4,8,16}</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    <div class="runner-row" data-label="linux-aarch64-a3-800i-mojo-test-feds-16" data-labels="linux-aarch64-a3-800i-mojo-test-feds-16" data-clusters="aiframework cn12-001 mind-third-ci" data-models="910C 800I" data-search="linux-aarch64-a3-800i-mojo-test-feds-16 linux-aarch64-a3-800i-mojo-test-feds-16 16 × ascend-1980 fed · a3-n arc-fedsched-a3-n linux-aarch64-a3-800i-mojo-test-feds-16 linux-aarch64-a3-800i-mojo-test-feds-16 aiframework cn12-001 mind-third-ci 910C 800I Atlas 800I A3 (910C, 560T)" title="cards: 16 × ascend-1980; fed · a3-n; namespace: arc-fedsched-a3-n">
      <div class="runner-head">
        <span class="runner-label" title="shortest registered runs-on alias">linux-aarch64-a3-800i-mojo-test-feds-16</span>
      </div>
      <div class="runner-targets"><span class="runner-target" title="aiframework: Atlas 800I A3 (910C, 560T) (7 nodes × 16 cards)"><span class="target-cluster">aiframework</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="cn12-001: Atlas 800I A3 (910C, 560T) (12 nodes × 16 cards)"><span class="target-cluster">cn12-001</span><span class="target-models">910C 800I</span></span><span class="runner-target" title="mind-third-ci: Atlas 800I A3 (910C, 560T) (9 nodes × 16 cards)"><span class="target-cluster">mind-third-ci</span><span class="target-models">910C 800I</span></span></div>
    </div>
    </div>
  </div>

</div>
<div class="cluster-empty" id="runner-empty" hidden><p>No matching runners.</p></div>
<!-- CLUSTER_MAP_END -->
