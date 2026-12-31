# Cluster Resources Split by Model

本页汇总各集群当前的昇腾 NPU 物理资源，以及仓库的 Karmada 联邦 runner 标签会路由到哪些集群和芯片。A3 按 560T（800I）/ 752T（800T）分列，并在资源单元格标注节点架构；物理盘点时间见资源总览。

## 资源总览

<!-- CLUSTER_RESOURCES_START -->
<div class="cluster-stats resource-stats">
  <div class="stat-card">
    <span class="stat-num">13</span>
    <span class="stat-label">物理集群</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">129</span>
    <span class="stat-label">物理机器</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">984</span>
    <span class="stat-label">NPU 物理卡</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">1456</span>
    <span class="stat-label">NPU 调度单元</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">864</span>
    <span class="stat-label">NPU die（A3）</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">28</span>
    <span class="stat-label">联邦仓库</span>
  </div>
</div>
<p class="cluster-legend">生成时间：<code>2026-12-31 16:03 CST</code> · 物理盘点：<code>2026-12-29</code> · 单元格格式：<code>机器台数 / 物理卡数</code>，仅 A3 910C 另标 <code>(die 数)</code>；物理卡 = allocatable ÷ 每卡调度单元数（A3、310P3 为 2，A2/A5 为 1），调度单元 = K8s allocatable（A3 16/台、310P3 8/台、A2/A5 8/台）；NPU die 卡片只汇总已确认 2 die/卡的 A3 910C（310P3 die 未确认，不计入）；A3 按 a3-800i（560T）/ a3-800t（752T）分列；单元格内 [amd64] / [arm64] 表示集群节点架构；灰色表示未参与 Karmada 联邦或未被联邦选择器命中，仓库查询不会路由到这些资源。组织级共享池按 org 计入 JSON 的 orgs 字段，不计入上方联邦仓库数。</p>
<div class="resource-table-wrap">
<table class="resource-table" data-resource-overview>
  <thead>
    <tr>
      <th rowspan="2" class="resource-cluster-col">集群</th>
      <th colspan="4" class="resource-group-col">A2</th>
      <th colspan="2" class="resource-group-col">A3</th>
      <th colspan="2" class="resource-group-col">A5</th>
      <th colspan="1" class="resource-group-col resource-group-inactive">310P</th>
      <th rowspan="2" class="resource-total-col">合计</th>
    </tr>
    <tr>
      <th class="resource-subcol"><span class="resource-subkey">a2b1</span><span class="resource-subhead">910B1</span></th>
      <th class="resource-subcol"><span class="resource-subkey">a2b2</span><span class="resource-subhead">910B2</span></th>
      <th class="resource-subcol"><span class="resource-subkey">a2b3</span><span class="resource-subhead">910B3</span></th>
      <th class="resource-subcol"><span class="resource-subkey">a2b4</span><span class="resource-subhead">910B4 / B4-1</span></th>
      <th class="resource-subcol"><span class="resource-subkey">a3-800i</span><span class="resource-subhead">560T</span></th>
      <th class="resource-subcol"><span class="resource-subkey">a3-800t</span><span class="resource-subhead">752T</span></th>
      <th class="resource-subcol"><span class="resource-subkey">a5-950pr</span><span class="resource-subhead">950PR</span></th>
      <th class="resource-subcol"><span class="resource-subkey">a5-950dt</span><span class="resource-subhead">950DT</span></th>
      <th class="resource-subcol resource-subcol-inactive"><span class="resource-subkey">310p3</span><span class="resource-subhead">310P3</span></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td class="resource-cluster-cell"><span class="resource-cluster-name">aiframework</span><span class="resource-cluster-region">华北三</span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td><span class="resource-cell" title="aiframework · a3-800i: 7 台 / 56 卡 / 112 die"><strong>7</strong> / 56<span class="resource-die">(112 die)</span></span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-total-cell"><strong>7</strong> / 56<span class="resource-die">(112 die)</span></td>
    </tr>
    <tr>
      <td class="resource-cluster-cell"><span class="resource-cluster-name">ascend-hk-001</span><span class="resource-cluster-region">香港</span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td><span class="resource-cell" title="ascend-hk-001 · a2b3: 13 台 / 104 卡"><strong>13</strong> / 104</span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-total-cell"><strong>13</strong> / 104</td>
    </tr>
    <tr>
      <td class="resource-cluster-cell"><span class="resource-cluster-name">cn12-001</span><span class="resource-cluster-region">华北三</span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td><span class="resource-cell" title="cn12-001 · a3-800i: 12 台 / 96 卡 / 192 die"><strong>12</strong> / 96<span class="resource-die">(192 die)</span></span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-total-cell"><strong>12</strong> / 96<span class="resource-die">(192 die)</span></td>
    </tr>
    <tr>
      <td class="resource-cluster-cell"><span class="resource-cluster-name">gy-001</span><span class="resource-cluster-region">贵阳</span></td>
      <td><span class="resource-cell" title="gy-001 · a2b1: 4 台 / 24 卡"><strong>4</strong> / 24</span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td><span class="resource-cell" title="gy-001 · a2b4: 6 台 / 48 卡"><strong>6</strong> / 48</span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-inactive"><span class="resource-cell" title="gy-001 · 310p3: 1 台 / 4 卡"><strong>1</strong> / 4</span></td>
      <td class="resource-total-cell"><strong>11</strong> / 76</td>
    </tr>
    <tr>
      <td class="resource-cluster-cell"><span class="resource-cluster-name">karc</span><span class="resource-cluster-region">苏州（线下）</span></td>
      <td class="resource-cell-empty">–</td>
      <td><span class="resource-cell" title="karc · a2b2: 4 台 / 32 卡"><strong>4</strong> / 32</span></td>
      <td><span class="resource-cell" title="karc · a2b3: 4 台 / 32 卡"><strong>4</strong> / 32</span></td>
      <td><span class="resource-cell" title="karc · a2b4: 6 台 / 48 卡"><strong>6</strong> / 48</span></td>
      <td><span class="resource-cell" title="karc · a3-800i: 1 台 / 8 卡 / 16 die"><strong>1</strong> / 8<span class="resource-die">(16 die)</span></span></td>
      <td><span class="resource-cell" title="karc · a3-800t: 2 台 / 16 卡 / 32 die"><strong>2</strong> / 16<span class="resource-die">(32 die)</span></span></td>
      <td class="resource-cell-inactive"><span class="resource-cell" title="karc · a5-950pr: 2 台 / 16 卡"><strong>2</strong> / 16</span></td>
      <td class="resource-cell-inactive"><span class="resource-cell" title="karc · a5-950dt: 2 台 / 16 卡"><strong>2</strong> / 16</span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-total-cell"><strong>21</strong> / 168<span class="resource-die">(48 die)</span></td>
    </tr>
    <tr>
      <td class="resource-cluster-cell"><span class="resource-cluster-name">mind-third-ci</span><span class="resource-cluster-region">华北三</span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td><span class="resource-cell" title="mind-third-ci · a3-800i: 9 台 / 72 卡 / 144 die"><strong>9</strong> / 72<span class="resource-die">(144 die)</span></span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-total-cell"><strong>9</strong> / 72<span class="resource-die">(144 die)</span></td>
    </tr>
    <tr class="resource-row-inactive">
      <td class="resource-cluster-cell"><span class="resource-cluster-name">openmerlin-guiyang-003</span><span class="resource-cluster-region">贵阳</span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-inactive"><span class="resource-cell" title="openmerlin-guiyang-003 · 310p3: 9 台 / 36 卡"><strong>9</strong> / 36</span></td>
      <td class="resource-total-cell"><strong>9</strong> / 36</td>
    </tr>
    <tr>
      <td class="resource-cluster-cell"><span class="resource-cluster-name">openmerlin-guiyang-004</span><span class="resource-cluster-region">贵阳</span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td><span class="resource-cell" title="openmerlin-guiyang-004 · a3-800t: 14 台 / 112 卡 / 224 die"><strong>14</strong> / 112<span class="resource-die">(224 die)</span></span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-total-cell"><strong>14</strong> / 112<span class="resource-die">(224 die)</span></td>
    </tr>
    <tr>
      <td class="resource-cluster-cell"><span class="resource-cluster-name">openmerlin-guiyang-005</span><span class="resource-cluster-region">贵阳</span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td><span class="resource-cell" title="openmerlin-guiyang-005 · a3-800t: 9 台 / 72 卡 / 144 die"><strong>9</strong> / 72<span class="resource-die">(144 die)</span></span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-total-cell"><strong>9</strong> / 72<span class="resource-die">(144 die)</span></td>
    </tr>
    <tr class="resource-row-inactive">
      <td class="resource-cluster-cell"><span class="resource-cluster-name">openmerlin-guiyang-006</span><span class="resource-cluster-region">贵阳</span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-inactive"><span class="resource-cell" title="openmerlin-guiyang-006 · a2b4: 1 台 / 8 卡"><strong>1</strong> / 8</span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-total-cell"><strong>1</strong> / 8</td>
    </tr>
    <tr>
      <td class="resource-cluster-cell"><span class="resource-cluster-name">sh-002</span><span class="resource-cluster-region">上海</span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td><span class="resource-cell" title="sh-002 · a5-950pr: 7 台 / 56 卡"><strong>7</strong> / 56<span class="resource-cell-arch">[amd64]</span></span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-total-cell"><strong>7</strong> / 56</td>
    </tr>
    <tr>
      <td class="resource-cluster-cell"><span class="resource-cluster-name">wlcb-001</span><span class="resource-cluster-region">乌兰察布</span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td><span class="resource-cell" title="wlcb-001 · a2b3: 8 台 / 64 卡"><strong>8</strong> / 64</span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-total-cell"><strong>8</strong> / 64</td>
    </tr>
    <tr>
      <td class="resource-cluster-cell"><span class="resource-cluster-name">wlcb-002</span><span class="resource-cluster-region">乌兰察布</span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-cell-empty">–</td>
      <td><span class="resource-cell" title="wlcb-002 · a5-950dt: 8 台 / 64 卡"><strong>8</strong> / 64<span class="resource-cell-arch">[arm64]</span></span></td>
      <td class="resource-cell-empty">–</td>
      <td class="resource-total-cell"><strong>8</strong> / 64</td>
    </tr>
    <tr class="resource-total-row" data-sort-pin="last">
      <td class="resource-cluster-cell">合计</td>
      <td><strong>4</strong> / 24</td>
      <td><strong>4</strong> / 32</td>
      <td><strong>25</strong> / 200</td>
      <td><strong>13</strong> / 104</td>
      <td><strong>29</strong> / 232<span class="resource-die">(464 die)</span></td>
      <td><strong>25</strong> / 200<span class="resource-die">(400 die)</span></td>
      <td><strong>9</strong> / 72</td>
      <td><strong>10</strong> / 80</td>
      <td><strong>10</strong> / 40</td>
      <td class="resource-total-cell"><strong>129</strong> / 984<span class="resource-die">(864 die)</span></td>
    </tr>
  </tbody>
</table>
</div>
<!-- CLUSTER_RESOURCES_END -->

说明：

- 统计口径：物理卡为板卡数量，die 为调度单元（如 `huawei.com/ascend-1980`、`huawei.com/ascend-310`）。A3 910C 每台 8 张物理卡 / 16 die，A2、A5 每台 8 张物理卡，310P3（Atlas 300I DUO）每台 4 张物理卡（die 数未确认，不展示）。
- 含全部物理资源（13 个集群、129 台、984 张物理卡、1376 die）；灰色表示未参与 Karmada 联邦或未被联邦选择器命中（如 `openmerlin-guiyang-003`、`openmerlin-guiyang-006`、310P、`karc` 的 910B2 与 950 卡），仓库查询不会路由到这些资源。
- 集群名下方标注所在地域；资源单元格内标注集群架构（`[amd64]`、`[arm64]`，如 `sh-002`、`wlcb-002`）；A3 按 `a3-800i`（560T）与 `a3-800t`（752T）分列，karc 的 A3 为 1 台 800I + 2 台 800T（共 3 台 / 24 张物理卡 / 48 die）。Liqo 虚拟节点和控制面节点已排除。

## 仓库 → 集群 / 资源查询

<p class="cluster-legend">输入 GitHub 仓库（支持部分匹配，如 <code>vllm</code>、<code>verl</code> 或完整 <code>org/repo</code>），查看该仓库的 Karmada 联邦 runner 标签对应的资源池、目标集群以及集群当前可用的机器台数 / 物理卡数（多 die 芯片另附 die 数）。</p>

<div class="cluster-toolbar">
<input type="search" id="resource-repo-input" class="cluster-filter" list="resource-repo-list" placeholder="输入仓库名，如 vllm 或 verl" aria-label="按仓库查询资源">
<datalist id="resource-repo-list"></datalist>
<button type="button" id="resource-repo-clear" class="resource-clear">清除</button>
<span id="resource-repo-hint" class="cluster-hint">加载中…</span>
</div>
<div class="resource-repo-chips" id="resource-repo-chips"></div>
<div id="resource-repo-results"></div>

> 查询结果按「资源池」聚合：同一仓库、同一芯片集合、同一联邦成员集合的 runner 合并为一行。`a2b1b3` 等混合标签表示同一资源池可接收多种 A2 芯片；目标集群显示的是该集群内满足芯片选择器的物理机器台数、物理卡数（多 die 芯片另附 die 数），不是独占配额。每个 runner 的 `scaleSetLabels` 只把首个名称记为主标签，其余兼容名称（如 `karc`、`cn12-001`）单独标为「别名」。灰色芯片表示选择器包含但当前成员集群没有该芯片节点（如 `verl` 的 `a2` 中 `910B4-1`），不会计入目标集群资源。
