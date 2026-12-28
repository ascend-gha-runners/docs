# Cluster & Runner Map

Auto-generated from CI deployment configuration and `scripts/cluster-map/cluster-inventory.yaml`.

<!-- CLUSTER_MAP_START -->
<div class="cluster-stats">
  <div class="stat-card">
    <span class="stat-num">14</span>
    <span class="stat-label">Clusters</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">132</span>
    <span class="stat-label">NPU Nodes</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">1488</span>
    <span class="stat-label">NPU Cards</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">13</span>
    <span class="stat-label">Models</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">0</span>
    <span class="stat-label">Projects</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">0</span>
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
  <option value="910C 800I">910C 800I · 3</option>
  <option value="910C 800T">910C 800T · 2</option>
  <option value="910C 800T-A3">910C 800T-A3 · 1</option>
  <option value="310P3">310P3 · 2</option>
  <option value="950PR">950PR · 2</option>
  <option value="950PR (amd64)">950PR (amd64) · 1</option>
  <option value="950PR (arm64)">950PR (arm64) · 1</option>
  <option value="950DT">950DT · 3</option>
</select>
<span class="cluster-hint" id="inventory-hint" data-total="14 clusters · 1488 cards">14 clusters · 1488 cards</span>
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
<div class="cluster-card inventory-card" data-name="sh-001" data-aliases="openmerlin-sh-001-cluster">
  <div class="cluster-card-header">
    <span class="cluster-name">sh-001</span>
    <span class="cluster-meta">2 models · 3 nodes · 24 cards</span>
  </div>
  <div class="cluster-body">
    <table class="inventory-table">
      <thead><tr><th>Model</th><th>Arch</th><th>Nodes</th><th>Cards/node</th><th>Cards</th></tr></thead>
      <tbody>
        <tr class="model-row" data-model="950DT" data-search="Ascend 950DT 950DT arm64 Ascend950DT">
          <td><span class="model-name">Ascend 950DT</span></td>
          <td>arm64</td>
          <td>2</td>
          <td>8</td>
          <td><strong>16</strong></td>
        </tr>
        <tr class="model-row" data-model="950PR" data-search="Ascend 950PR 950PR arm64 Ascend950PR">
          <td><span class="model-name">Ascend 950PR</span></td>
          <td>arm64</td>
          <td>1</td>
          <td>8</td>
          <td><strong>8</strong></td>
        </tr>
      </tbody>
    </table>
    <div class="cluster-aliases">alias: openmerlin-sh-001-cluster</div>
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
    <span class="cluster-meta">8 models · 21 nodes · 192 cards</span>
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
        <tr class="model-row" data-model="910C 800T-A3" data-search="Atlas 800T-A3 (910C) 910C 800T-A3 arm64 Ascend910 Atlas-800T-A3 module-a3-16">
          <td><span class="model-name">Atlas 800T-A3 (910C)</span></td>
          <td>arm64</td>
          <td>3</td>
          <td>16</td>
          <td><strong>48</strong></td>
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
</select>
<span class="cluster-hint" id="runner-hint" data-total="0 projects · 0 runners">0 projects · 0 runners</span>
</div>
<div class="runner-map" id="runner-map">

</div>
<div class="cluster-empty" id="runner-empty" hidden><p>No matching runners.</p></div>
<!-- CLUSTER_MAP_END -->
