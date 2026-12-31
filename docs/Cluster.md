# Cluster & Project Map

Auto-generated from CI deployment configuration: each card lists the projects whose runner labels can be scheduled on that cluster.

See [Cluster & Runner Map](Cluster-runner-map.md) for the hardware inventory and per-project runner-target view.

<!-- CLUSTER_MAP_START -->
<p class="cluster-legend">Each card is one target cluster: click a project to show the runner labels whose jobs can be scheduled there (<code>runner label</code> · <code>N × NPU model</code>). <code>· cpu</code> = CPU-only · <code>· on-demand</code> = elastic pool.</p>
<div class="cluster-stats">
  <div class="stat-card">
    <span class="stat-num">12</span>
    <span class="stat-label">Clusters</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">55</span>
    <span class="stat-label">Projects</span>
  </div>
  <div class="stat-card">
    <span class="stat-num">1638</span>
    <span class="stat-label">Labels</span>
  </div>
</div>
<div class="cluster-toolbar">
<input type="search" id="cluster-filter" class="cluster-filter" placeholder="Filter by keywords (space-separated)" aria-label="Filter clusters">
<select id="cluster-npu" class="cluster-npu-filter" aria-label="Filter by hardware">
<option value="">All hardware</option>
  <option value="ascend-1980">ascend-1980 · 1407</option>
  <option value="npu">npu · 104</option>
  <option value="cpu">CPU (no NPU) · 98</option>
  <option value="on-demand">on-demand · 29</option>
</select>
<span class="cluster-hint">12 clusters · 1638 labels</span>
</div>
<div class="cluster-grid" id="cluster-grid">

<div class="cluster-card" data-name="cn12-001">
  <div class="cluster-card-header">
    <span class="cluster-name">cn12-001</span>
    <span class="cluster-meta">28 projects · 228 labels</span>
  </div>
  <div class="cluster-body">
    <div class="project-row" data-search="Ascend/cann-container-image Ascend/cann-container-image linux-amd64-cpu-4-cn12-001 linux-amd64-cpu-4 linux-aarch64-cpu-4-cn12-001 linux-aarch64-cpu-4">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/cann-container-image</span>
          <span class="project-count">2 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/cann-container-image" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-cn12-001" data-npu="cpu" title="runs-on: linux-amd64-cpu-4; scale set: linux-amd64-cpu-4-cn12-001"><span class="machine-label">linux-amd64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-4-cn12-001" data-npu="cpu" title="runs-on: linux-aarch64-cpu-4; scale set: linux-aarch64-cpu-4-cn12-001"><span class="machine-label">linux-aarch64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="Ascend/docs Ascend/docs linux-aarch64-a3-1 linux-aarch64-a3-1 linux-aarch64-a3-2 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-4 linux-aarch64-a3-8 linux-aarch64-a3-8 linux-aarch64-a3-16 linux-aarch64-a3-16 linux-aarch64-a3-800i-ascend-docs-feds-2 linux-aarch64-a3-800i-ascend-docs-feds-2 linux-aarch64-a3-800i-ascend-docs-fed-2 linux-aarch64-a3-800i-ascend-docs-feds-4 linux-aarch64-a3-800i-ascend-docs-feds-4 linux-aarch64-a3-800i-ascend-docs-fed-4 linux-aarch64-a3-800i-ascend-docs-feds-8 linux-aarch64-a3-800i-ascend-docs-feds-8 linux-aarch64-a3-800i-ascend-docs-fed-8 linux-aarch64-a3-800i-ascend-docs-feds-16 linux-aarch64-a3-800i-ascend-docs-feds-16 linux-aarch64-a3-800i-ascend-docs-fed-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/docs</span>
          <span class="project-count">9 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/docs" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-1; scale set: linux-aarch64-a3-1"><span class="machine-label">linux-aarch64-a3-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2; scale set: linux-aarch64-a3-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4; scale set: linux-aarch64-a3-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-8; scale set: linux-aarch64-a3-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-16; scale set: linux-aarch64-a3-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-docs-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-docs-feds-2 + linux-aarch64-a3-800i-ascend-docs-fed-2; scale set: linux-aarch64-a3-800i-ascend-docs-feds-2"><span class="machine-label">linux-aarch64-a3-800i-ascend-docs-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-docs-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-docs-feds-4 + linux-aarch64-a3-800i-ascend-docs-fed-4; scale set: linux-aarch64-a3-800i-ascend-docs-feds-4"><span class="machine-label">linux-aarch64-a3-800i-ascend-docs-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-docs-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-docs-feds-8 + linux-aarch64-a3-800i-ascend-docs-fed-8; scale set: linux-aarch64-a3-800i-ascend-docs-feds-8"><span class="machine-label">linux-aarch64-a3-800i-ascend-docs-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-docs-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-docs-feds-16 + linux-aarch64-a3-800i-ascend-docs-fed-16; scale set: linux-aarch64-a3-800i-ascend-docs-feds-16"><span class="machine-label">linux-aarch64-a3-800i-ascend-docs-fed-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="Ascend/pytorch Ascend/pytorch linux-aarch64-a3-800i-pytorch-feds-2 linux-aarch64-a3-800i-pytorch-feds-2 linux-aarch64-a3-800i-pytorch-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-pytorch-feds-4 linux-aarch64-a3-800i-pytorch-feds-4 linux-aarch64-a3-800i-pytorch-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-pytorch-feds-8 linux-aarch64-a3-800i-pytorch-feds-8 linux-aarch64-a3-800i-pytorch-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-pytorch-feds-16 linux-aarch64-a3-800i-pytorch-feds-16 linux-aarch64-a3-800i-pytorch-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-pytorch-test-feds-16 linux-aarch64-a3-800i-pytorch-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/pytorch</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/pytorch" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-feds-2 + linux-aarch64-a3-800i-pytorch-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-pytorch-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-feds-4 + linux-aarch64-a3-800i-pytorch-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-pytorch-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-feds-8 + linux-aarch64-a3-800i-pytorch-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-pytorch-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-feds-16 + linux-aarch64-a3-800i-pytorch-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-pytorch-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-test-feds-16; scale set: linux-aarch64-a3-800i-pytorch-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-pytorch-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="Ascend/sglang Ascend/sglang linux-aarch64-a3-0-cn12-001 linux-aarch64-a3-0 linux-aarch64-a3-0- linux-aarch64-a3-ascend-sglang-fed-2 linux-aarch64-a3-ascend-sglang-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-2- linux-aarch64-a3-ascend-sglang-fed-4 linux-aarch64-a3-ascend-sglang-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-4- linux-aarch64-a3-ascend-sglang-fed-8 linux-aarch64-a3-ascend-sglang-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-8- linux-aarch64-a3-ascend-sglang-fed-16 linux-aarch64-a3-ascend-sglang-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-16- linux-aarch64-a3-800i-ascend-sglang-feds-2 linux-aarch64-a3-800i-ascend-sglang-feds-2 linux-aarch64-a3-800i-ascend-sglang-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-ascend-sglang-feds-4 linux-aarch64-a3-800i-ascend-sglang-feds-4 linux-aarch64-a3-800i-ascend-sglang-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-ascend-sglang-feds-8 linux-aarch64-a3-800i-ascend-sglang-feds-8 linux-aarch64-a3-800i-ascend-sglang-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-ascend-sglang-feds-16 linux-aarch64-a3-800i-ascend-sglang-feds-16 linux-aarch64-a3-800i-ascend-sglang-fed-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/sglang</span>
          <span class="project-count">9 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a3-0-cn12-001" data-npu="on-demand" title="runs-on: linux-aarch64-a3-0 + linux-aarch64-a3-0-; scale set: linux-aarch64-a3-0-cn12-001"><span class="machine-label">linux-aarch64-a3-0</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-2 + linux-aarch64-a3-2 + linux-aarch64-a3-2-; scale set: linux-aarch64-a3-ascend-sglang-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-4 + linux-aarch64-a3-4 + linux-aarch64-a3-4-; scale set: linux-aarch64-a3-ascend-sglang-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-8 + linux-aarch64-a3-8 + linux-aarch64-a3-8-; scale set: linux-aarch64-a3-ascend-sglang-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-16 + linux-aarch64-a3-16 + linux-aarch64-a3-16-; scale set: linux-aarch64-a3-ascend-sglang-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-sglang-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-sglang-feds-2 + linux-aarch64-a3-800i-ascend-sglang-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-ascend-sglang-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-sglang-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-sglang-feds-4 + linux-aarch64-a3-800i-ascend-sglang-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-ascend-sglang-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-sglang-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-sglang-feds-8 + linux-aarch64-a3-800i-ascend-sglang-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-ascend-sglang-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-sglang-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-sglang-feds-16 + linux-aarch64-a3-800i-ascend-sglang-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-ascend-sglang-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="TecJesh/triton-ascend TecJesh/triton-ascend linux-aarch64-a3-2 linux-aarch64-a3-2- linux-aarch64-a3-4 linux-aarch64-a3-4-">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">TecJesh/triton-ascend</span>
          <span class="project-count">2 labels</span>
        </button>
        <a class="project-link" href="https://github.com/TecJesh/triton-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-; scale set: linux-aarch64-a3-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-; scale set: linux-aarch64-a3-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="XPU-Forces/mojo_opset XPU-Forces/mojo_opset linux-aarch64-a3-800i-mojo-feds-2 linux-aarch64-a3-800i-mojo-feds-2 linux-aarch64-a3-800i-mojo-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-mojo-feds-4 linux-aarch64-a3-800i-mojo-feds-4 linux-aarch64-a3-800i-mojo-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-mojo-feds-8 linux-aarch64-a3-800i-mojo-feds-8 linux-aarch64-a3-800i-mojo-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-mojo-feds-16 linux-aarch64-a3-800i-mojo-feds-16 linux-aarch64-a3-800i-mojo-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-mojo-test-feds-16 linux-aarch64-a3-800i-mojo-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">XPU-Forces/mojo_opset</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/XPU-Forces/mojo_opset" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-mojo-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mojo-feds-2 + linux-aarch64-a3-800i-mojo-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-mojo-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mojo-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mojo-feds-4 + linux-aarch64-a3-800i-mojo-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-mojo-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mojo-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mojo-feds-8 + linux-aarch64-a3-800i-mojo-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-mojo-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mojo-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mojo-feds-16 + linux-aarch64-a3-800i-mojo-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-mojo-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mojo-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mojo-test-feds-16; scale set: linux-aarch64-a3-800i-mojo-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-mojo-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="alibaba/ROLL alibaba/ROLL linux-aarch64-a3-800i-roll-feds-2 linux-aarch64-a3-800i-roll-feds-2 linux-aarch64-a3-800i-roll-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-roll-feds-4 linux-aarch64-a3-800i-roll-feds-4 linux-aarch64-a3-800i-roll-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-roll-feds-8 linux-aarch64-a3-800i-roll-feds-8 linux-aarch64-a3-800i-roll-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-roll-feds-16 linux-aarch64-a3-800i-roll-feds-16 linux-aarch64-a3-800i-roll-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-roll-test-feds-16 linux-aarch64-a3-800i-roll-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">alibaba/ROLL</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/alibaba/ROLL" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-roll-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-roll-feds-2 + linux-aarch64-a3-800i-roll-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-roll-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-roll-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-roll-feds-4 + linux-aarch64-a3-800i-roll-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-roll-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-roll-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-roll-feds-8 + linux-aarch64-a3-800i-roll-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-roll-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-roll-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-roll-feds-16 + linux-aarch64-a3-800i-roll-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-roll-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-roll-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-roll-test-feds-16; scale set: linux-aarch64-a3-800i-roll-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-roll-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="areal-project/AReaL areal-project/AReaL linux-aarch64-a3-800i-areal-feds-2 linux-aarch64-a3-800i-areal-feds-2 linux-aarch64-a3-800i-areal-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-areal-feds-4 linux-aarch64-a3-800i-areal-feds-4 linux-aarch64-a3-800i-areal-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-areal-feds-8 linux-aarch64-a3-800i-areal-feds-8 linux-aarch64-a3-800i-areal-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-areal-feds-16 linux-aarch64-a3-800i-areal-feds-16 linux-aarch64-a3-800i-areal-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-areal-test-feds-16 linux-aarch64-a3-800i-areal-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">areal-project/AReaL</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/areal-project/AReaL" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-areal-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-areal-feds-2 + linux-aarch64-a3-800i-areal-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-areal-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-areal-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-areal-feds-4 + linux-aarch64-a3-800i-areal-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-areal-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-areal-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-areal-feds-8 + linux-aarch64-a3-800i-areal-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-areal-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-areal-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-areal-feds-16 + linux-aarch64-a3-800i-areal-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-areal-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-areal-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-areal-test-feds-16; scale set: linux-aarch64-a3-800i-areal-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-areal-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="ascend-gha-runners/sgl-kernel-npu ascend-gha-runners/sgl-kernel-npu linux-aarch64-a3-16-cn12-001 linux-aarch64-a3-16-label">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">ascend-gha-runners/sgl-kernel-npu</span>
          <span class="project-count">1 label</span>
        </button>
        <a class="project-link" href="https://github.com/ascend-gha-runners/sgl-kernel-npu" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-16-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-16-label; scale set: linux-aarch64-a3-16-cn12-001"><span class="machine-label">linux-aarch64-a3-16-label</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="ascend-gha-runners/vllm-ascend ascend-gha-runners/vllm-ascend linux-aarch64-a3-test-0-cn12-001 linux-aarch64-a3-test-0-label linux-aarch64-a3-test-2-cn12-001 linux-aarch64-a3-test-2-label linux-aarch64-a3-test-4-cn12-001 linux-aarch64-a3-test-4-label linux-aarch64-a3-test-8-cn12-001 linux-aarch64-a3-test-8-label linux-aarch64-a3-test-16-cn12-001 linux-aarch64-a3-test-16-label">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">ascend-gha-runners/vllm-ascend</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/ascend-gha-runners/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a3-test-0-cn12-001" data-npu="on-demand" title="runs-on: linux-aarch64-a3-test-0-label; scale set: linux-aarch64-a3-test-0-cn12-001"><span class="machine-label">linux-aarch64-a3-test-0-label</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a3-test-2-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-test-2-label; scale set: linux-aarch64-a3-test-2-cn12-001"><span class="machine-label">linux-aarch64-a3-test-2-label</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-test-4-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-test-4-label; scale set: linux-aarch64-a3-test-4-cn12-001"><span class="machine-label">linux-aarch64-a3-test-4-label</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-test-8-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-test-8-label; scale set: linux-aarch64-a3-test-8-cn12-001"><span class="machine-label">linux-aarch64-a3-test-8-label</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-test-16-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-test-16-label; scale set: linux-aarch64-a3-test-16-cn12-001"><span class="machine-label">linux-aarch64-a3-test-16-label</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="gaoyuanyuanqiqi/TorchTurbo gaoyuanyuanqiqi/TorchTurbo linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">gaoyuanyuanqiqi/TorchTurbo</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/gaoyuanyuanqiqi/TorchTurbo" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-2-cn12-001"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-4-cn12-001"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-8-cn12-001"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-16-cn12-001"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="inclusionAI/TorchTurbo inclusionAI/TorchTurbo linux-aarch64-a3-800i-torchturbo-feds-2 linux-aarch64-a3-800i-torchturbo-feds-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-torchturbo-feds-4 linux-aarch64-a3-800i-torchturbo-feds-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-torchturbo-feds-8 linux-aarch64-a3-800i-torchturbo-feds-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-torchturbo-feds-16 linux-aarch64-a3-800i-torchturbo-feds-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">inclusionAI/TorchTurbo</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/inclusionAI/TorchTurbo" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-torchturbo-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-torchturbo-feds-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-torchturbo-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-torchturbo-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-torchturbo-feds-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-torchturbo-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-torchturbo-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-torchturbo-feds-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-torchturbo-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-torchturbo-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-torchturbo-feds-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-torchturbo-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="khalil2ji3mp6/sglang-pri khalil2ji3mp6/sglang-pri linux-aarch64-a3-sglang-pri-fed-2 linux-aarch64-a3-sglang-pri-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-sglang-pri-fed-4 linux-aarch64-a3-sglang-pri-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-sglang-pri-fed-8 linux-aarch64-a3-sglang-pri-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-sglang-pri-fed-16 linux-aarch64-a3-sglang-pri-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-800i-sglang-pri-feds-2 linux-aarch64-a3-800i-sglang-pri-feds-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-sglang-pri-feds-4 linux-aarch64-a3-800i-sglang-pri-feds-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-sglang-pri-feds-8 linux-aarch64-a3-800i-sglang-pri-feds-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-sglang-pri-feds-16 linux-aarch64-a3-800i-sglang-pri-feds-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">khalil2ji3mp6/sglang-pri</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/khalil2ji3mp6/sglang-pri" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-2 + linux-aarch64-a3-2; scale set: linux-aarch64-a3-sglang-pri-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-4 + linux-aarch64-a3-4; scale set: linux-aarch64-a3-sglang-pri-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-8 + linux-aarch64-a3-8; scale set: linux-aarch64-a3-sglang-pri-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-16 + linux-aarch64-a3-16; scale set: linux-aarch64-a3-sglang-pri-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-pri-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-pri-feds-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-sglang-pri-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-pri-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-pri-feds-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-sglang-pri-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-pri-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-pri-feds-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-sglang-pri-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-pri-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-pri-feds-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-sglang-pri-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="mooncake-ai-test/mooncake mooncake-ai-test/mooncake linux-aarch64-a3-800i-mooncake-feds-2 linux-aarch64-a3-800i-mooncake-feds-2 linux-aarch64-a3-800i-mooncake-fed-2 linux-aarch64-a3-800i-2- linux-aarch64-a3-800i-mooncake-feds-4 linux-aarch64-a3-800i-mooncake-feds-4 linux-aarch64-a3-800i-mooncake-fed-4 linux-aarch64-a3-800i-4- linux-aarch64-a3-800i-mooncake-feds-8 linux-aarch64-a3-800i-mooncake-feds-8 linux-aarch64-a3-800i-mooncake-fed-8 linux-aarch64-a3-800i-8- linux-aarch64-a3-800i-mooncake-feds-16 linux-aarch64-a3-800i-mooncake-feds-16 linux-aarch64-a3-800i-mooncake-fed-16 linux-aarch64-a3-800i-16- linux-aarch64-a3-800i-mooncake-test-feds-16 linux-aarch64-a3-800i-mooncake-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">mooncake-ai-test/mooncake</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/mooncake-ai-test/mooncake" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-mooncake-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mooncake-feds-2 + linux-aarch64-a3-800i-mooncake-fed-2 + linux-aarch64-a3-800i-2-; scale set: linux-aarch64-a3-800i-mooncake-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mooncake-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mooncake-feds-4 + linux-aarch64-a3-800i-mooncake-fed-4 + linux-aarch64-a3-800i-4-; scale set: linux-aarch64-a3-800i-mooncake-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mooncake-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mooncake-feds-8 + linux-aarch64-a3-800i-mooncake-fed-8 + linux-aarch64-a3-800i-8-; scale set: linux-aarch64-a3-800i-mooncake-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mooncake-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mooncake-feds-16 + linux-aarch64-a3-800i-mooncake-fed-16 + linux-aarch64-a3-800i-16-; scale set: linux-aarch64-a3-800i-mooncake-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mooncake-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mooncake-test-feds-16; scale set: linux-aarch64-a3-800i-mooncake-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-mooncake-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="nv-action/vllm-benchmarks nv-action/vllm-benchmarks linux-aarch64-a3-8 linux-aarch64-a3-8 linux-aarch64-a3-16 linux-aarch64-a3-16 linux-aarch64-a3-800i-1 linux-aarch64-a3-800i-1 linux-aarch64-a3-800t-0 linux-aarch64-a3-800t-0 linux-amd64-cpu-4-cn12-001 linux-amd64-cpu-4 linux-aarch64-cpu-4-cn12-001 linux-arm64-cpu-4 linux-aarch64-cpu-4 linux-aarch64-a3-2-vllm-bench-p1 linux-aarch64-a3-2-vllm-bench-p1 linux-aarch64-a3-2 prior=1 linux-aarch64-a3-2-vllm-bench-p2 linux-aarch64-a3-2-vllm-bench-p2 linux-aarch64-a3-2 prior=2 linux-aarch64-a3-2-vllm-bench-p3 linux-aarch64-a3-2-vllm-bench-p3 linux-aarch64-a3-2 prior=3 linux-aarch64-a3-2-vllm-bench-p4 linux-aarch64-a3-2-vllm-bench-p4 linux-aarch64-a3-2 prior=4 linux-aarch64-a3-2-vllm-bench-p5 linux-aarch64-a3-2-vllm-bench-p5 linux-aarch64-a3-2 prior=5 linux-aarch64-a3-2-vllm-bench-p6 linux-aarch64-a3-2-vllm-bench-p6 linux-aarch64-a3-2 prior=6 linux-aarch64-a3-2-vllm-bench-p7 linux-aarch64-a3-2-vllm-bench-p7 linux-aarch64-a3-2 prior=7 linux-aarch64-a3-2-vllm-bench-p8 linux-aarch64-a3-2-vllm-bench-p8 linux-aarch64-a3-2 prior=8 linux-aarch64-a3-2-vllm-bench-p9 linux-aarch64-a3-2-vllm-bench-p9 linux-aarch64-a3-2 prior=9 linux-aarch64-a3-4-vllm-bench-p1 linux-aarch64-a3-4-vllm-bench-p1 linux-aarch64-a3-4 prior=1 linux-aarch64-a3-4-vllm-bench-p2 linux-aarch64-a3-4-vllm-bench-p2 linux-aarch64-a3-4 prior=2 linux-aarch64-a3-4-vllm-bench-p3 linux-aarch64-a3-4-vllm-bench-p3 linux-aarch64-a3-4 prior=3 linux-aarch64-a3-4-vllm-bench-p4 linux-aarch64-a3-4-vllm-bench-p4 linux-aarch64-a3-4 prior=4 linux-aarch64-a3-4-vllm-bench-p5 linux-aarch64-a3-4-vllm-bench-p5 linux-aarch64-a3-4 prior=5 linux-aarch64-a3-4-vllm-bench-p6 linux-aarch64-a3-4-vllm-bench-p6 linux-aarch64-a3-4 prior=6 linux-aarch64-a3-4-vllm-bench-p7 linux-aarch64-a3-4-vllm-bench-p7 linux-aarch64-a3-4 prior=7 linux-aarch64-a3-4-vllm-bench-p8 linux-aarch64-a3-4-vllm-bench-p8 linux-aarch64-a3-4 prior=8 linux-aarch64-a3-4-vllm-bench-p9 linux-aarch64-a3-4-vllm-bench-p9 linux-aarch64-a3-4 prior=9 linux-aarch64-a3-2-vllm-bench-p10 linux-aarch64-a3-2-vllm-bench-p10 linux-aarch64-a3-2 prior=10 linux-aarch64-a3-4-vllm-bench-p10 linux-aarch64-a3-4-vllm-bench-p10 linux-aarch64-a3-4 prior=10 linux-aarch64-a3-800i-2-vllm-bench-p1 linux-aarch64-a3-800i-2-vllm-bench-p1 linux-aarch64-a3-800i-2 prior=1 linux-aarch64-a3-800i-2-vllm-bench-p2 linux-aarch64-a3-800i-2-vllm-bench-p2 linux-aarch64-a3-800i-2 prior=2 linux-aarch64-a3-800i-2-vllm-bench-p3 linux-aarch64-a3-800i-2-vllm-bench-p3 linux-aarch64-a3-800i-2 prior=3 linux-aarch64-a3-800i-2-vllm-bench-p4 linux-aarch64-a3-800i-2-vllm-bench-p4 linux-aarch64-a3-800i-2 prior=4 linux-aarch64-a3-800i-2-vllm-bench-p5 linux-aarch64-a3-800i-2-vllm-bench-p5 linux-aarch64-a3-800i-2 prior=5 linux-aarch64-a3-800i-2-vllm-bench-p6 linux-aarch64-a3-800i-2-vllm-bench-p6 linux-aarch64-a3-800i-2 prior=6 linux-aarch64-a3-800i-2-vllm-bench-p7 linux-aarch64-a3-800i-2-vllm-bench-p7 linux-aarch64-a3-800i-2 prior=7 linux-aarch64-a3-800i-2-vllm-bench-p8 linux-aarch64-a3-800i-2-vllm-bench-p8 linux-aarch64-a3-800i-2 prior=8 linux-aarch64-a3-800i-2-vllm-bench-p9 linux-aarch64-a3-800i-2-vllm-bench-p9 linux-aarch64-a3-800i-2 prior=9 linux-aarch64-a3-800i-4-vllm-bench-p1 linux-aarch64-a3-800i-4-vllm-bench-p1 linux-aarch64-a3-800i-4 prior=1 linux-aarch64-a3-800i-4-vllm-bench-p2 linux-aarch64-a3-800i-4-vllm-bench-p2 linux-aarch64-a3-800i-4 prior=2 linux-aarch64-a3-800i-4-vllm-bench-p3 linux-aarch64-a3-800i-4-vllm-bench-p3 linux-aarch64-a3-800i-4 prior=3 linux-aarch64-a3-800i-4-vllm-bench-p4 linux-aarch64-a3-800i-4-vllm-bench-p4 linux-aarch64-a3-800i-4 prior=4 linux-aarch64-a3-800i-4-vllm-bench-p5 linux-aarch64-a3-800i-4-vllm-bench-p5 linux-aarch64-a3-800i-4 prior=5 linux-aarch64-a3-800i-4-vllm-bench-p6 linux-aarch64-a3-800i-4-vllm-bench-p6 linux-aarch64-a3-800i-4 prior=6 linux-aarch64-a3-800i-4-vllm-bench-p7 linux-aarch64-a3-800i-4-vllm-bench-p7 linux-aarch64-a3-800i-4 prior=7 linux-aarch64-a3-800i-4-vllm-bench-p8 linux-aarch64-a3-800i-4-vllm-bench-p8 linux-aarch64-a3-800i-4 prior=8 linux-aarch64-a3-800i-4-vllm-bench-p9 linux-aarch64-a3-800i-4-vllm-bench-p9 linux-aarch64-a3-800i-4 prior=9 linux-aarch64-a3-800i-8-vllm-bench-p1 linux-aarch64-a3-800i-8-vllm-bench-p1 linux-aarch64-a3-800i-8 prior=1 linux-aarch64-a3-800i-8-vllm-bench-p2 linux-aarch64-a3-800i-8-vllm-bench-p2 linux-aarch64-a3-800i-8 prior=2 linux-aarch64-a3-800i-8-vllm-bench-p3 linux-aarch64-a3-800i-8-vllm-bench-p3 linux-aarch64-a3-800i-8 prior=3 linux-aarch64-a3-800i-8-vllm-bench-p4 linux-aarch64-a3-800i-8-vllm-bench-p4 linux-aarch64-a3-800i-8 prior=4 linux-aarch64-a3-800i-8-vllm-bench-p5 linux-aarch64-a3-800i-8-vllm-bench-p5 linux-aarch64-a3-800i-8 prior=5 linux-aarch64-a3-800i-8-vllm-bench-p6 linux-aarch64-a3-800i-8-vllm-bench-p6 linux-aarch64-a3-800i-8 prior=6 linux-aarch64-a3-800i-8-vllm-bench-p7 linux-aarch64-a3-800i-8-vllm-bench-p7 linux-aarch64-a3-800i-8 prior=7 linux-aarch64-a3-800i-8-vllm-bench-p8 linux-aarch64-a3-800i-8-vllm-bench-p8 linux-aarch64-a3-800i-8 prior=8 linux-aarch64-a3-800i-8-vllm-bench-p9 linux-aarch64-a3-800i-8-vllm-bench-p9 linux-aarch64-a3-800i-8 prior=9 linux-aarch64-a3-800i-16-vllm-bench-p1 linux-aarch64-a3-800i-16-vllm-bench-p1 linux-aarch64-a3-800i-16 prior=1 linux-aarch64-a3-800i-16-vllm-bench-p2 linux-aarch64-a3-800i-16-vllm-bench-p2 linux-aarch64-a3-800i-16 prior=2 linux-aarch64-a3-800i-16-vllm-bench-p3 linux-aarch64-a3-800i-16-vllm-bench-p3 linux-aarch64-a3-800i-16 prior=3 linux-aarch64-a3-800i-16-vllm-bench-p4 linux-aarch64-a3-800i-16-vllm-bench-p4 linux-aarch64-a3-800i-16 prior=4 linux-aarch64-a3-800i-16-vllm-bench-p5 linux-aarch64-a3-800i-16-vllm-bench-p5 linux-aarch64-a3-800i-16 prior=5 linux-aarch64-a3-800i-16-vllm-bench-p6 linux-aarch64-a3-800i-16-vllm-bench-p6 linux-aarch64-a3-800i-16 prior=6 linux-aarch64-a3-800i-16-vllm-bench-p7 linux-aarch64-a3-800i-16-vllm-bench-p7 linux-aarch64-a3-800i-16 prior=7 linux-aarch64-a3-800i-16-vllm-bench-p8 linux-aarch64-a3-800i-16-vllm-bench-p8 linux-aarch64-a3-800i-16 prior=8 linux-aarch64-a3-800i-16-vllm-bench-p9 linux-aarch64-a3-800i-16-vllm-bench-p9 linux-aarch64-a3-800i-16 prior=9 linux-aarch64-a3-800i-2-vllm-bench-p10 linux-aarch64-a3-800i-2-vllm-bench-p10 linux-aarch64-a3-800i-2 prior=10 linux-aarch64-a3-800i-4-vllm-bench-p10 linux-aarch64-a3-800i-4-vllm-bench-p10 linux-aarch64-a3-800i-4 prior=10 linux-aarch64-a3-800i-8-vllm-bench-p10 linux-aarch64-a3-800i-8-vllm-bench-p10 linux-aarch64-a3-800i-8 prior=10 linux-aarch64-a3-800i-16-vllm-bench-p10 linux-aarch64-a3-800i-16-vllm-bench-p10 linux-aarch64-a3-800i-16 prior=10">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">nv-action/vllm-benchmarks</span>
          <span class="project-count">66 labels</span>
        </button>
        <a class="project-link" href="https://github.com/nv-action/vllm-benchmarks" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-8; scale set: linux-aarch64-a3-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-16; scale set: linux-aarch64-a3-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-1; scale set: linux-aarch64-a3-800i-1"><span class="machine-label">linux-aarch64-a3-800i-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a3-800t-0" data-npu="on-demand" title="runs-on: linux-aarch64-a3-800t-0; scale set: linux-aarch64-a3-800t-0"><span class="machine-label">linux-aarch64-a3-800t-0</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-cn12-001" data-npu="cpu" title="runs-on: linux-amd64-cpu-4; scale set: linux-amd64-cpu-4-cn12-001"><span class="machine-label">linux-amd64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-4-cn12-001" data-npu="cpu" title="runs-on: linux-arm64-cpu-4 + linux-aarch64-cpu-4; scale set: linux-aarch64-cpu-4-cn12-001"><span class="machine-label">linux-arm64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p1 + linux-aarch64-a3-2 + prior=1; scale set: linux-aarch64-a3-2-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p2 + linux-aarch64-a3-2 + prior=2; scale set: linux-aarch64-a3-2-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p3 + linux-aarch64-a3-2 + prior=3; scale set: linux-aarch64-a3-2-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p4 + linux-aarch64-a3-2 + prior=4; scale set: linux-aarch64-a3-2-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p5 + linux-aarch64-a3-2 + prior=5; scale set: linux-aarch64-a3-2-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p6 + linux-aarch64-a3-2 + prior=6; scale set: linux-aarch64-a3-2-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p7 + linux-aarch64-a3-2 + prior=7; scale set: linux-aarch64-a3-2-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p8 + linux-aarch64-a3-2 + prior=8; scale set: linux-aarch64-a3-2-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p9 + linux-aarch64-a3-2 + prior=9; scale set: linux-aarch64-a3-2-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p1 + linux-aarch64-a3-4 + prior=1; scale set: linux-aarch64-a3-4-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p2 + linux-aarch64-a3-4 + prior=2; scale set: linux-aarch64-a3-4-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p3 + linux-aarch64-a3-4 + prior=3; scale set: linux-aarch64-a3-4-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p4 + linux-aarch64-a3-4 + prior=4; scale set: linux-aarch64-a3-4-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p5 + linux-aarch64-a3-4 + prior=5; scale set: linux-aarch64-a3-4-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p6 + linux-aarch64-a3-4 + prior=6; scale set: linux-aarch64-a3-4-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p7 + linux-aarch64-a3-4 + prior=7; scale set: linux-aarch64-a3-4-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p8 + linux-aarch64-a3-4 + prior=8; scale set: linux-aarch64-a3-4-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p9 + linux-aarch64-a3-4 + prior=9; scale set: linux-aarch64-a3-4-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p10 + linux-aarch64-a3-2 + prior=10; scale set: linux-aarch64-a3-2-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p10 + linux-aarch64-a3-4 + prior=10; scale set: linux-aarch64-a3-4-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p1 + linux-aarch64-a3-800i-2 + prior=1; scale set: linux-aarch64-a3-800i-2-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p2 + linux-aarch64-a3-800i-2 + prior=2; scale set: linux-aarch64-a3-800i-2-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p3 + linux-aarch64-a3-800i-2 + prior=3; scale set: linux-aarch64-a3-800i-2-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p4 + linux-aarch64-a3-800i-2 + prior=4; scale set: linux-aarch64-a3-800i-2-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p5 + linux-aarch64-a3-800i-2 + prior=5; scale set: linux-aarch64-a3-800i-2-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p6 + linux-aarch64-a3-800i-2 + prior=6; scale set: linux-aarch64-a3-800i-2-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p7 + linux-aarch64-a3-800i-2 + prior=7; scale set: linux-aarch64-a3-800i-2-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p8 + linux-aarch64-a3-800i-2 + prior=8; scale set: linux-aarch64-a3-800i-2-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p9 + linux-aarch64-a3-800i-2 + prior=9; scale set: linux-aarch64-a3-800i-2-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p1 + linux-aarch64-a3-800i-4 + prior=1; scale set: linux-aarch64-a3-800i-4-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p2 + linux-aarch64-a3-800i-4 + prior=2; scale set: linux-aarch64-a3-800i-4-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p3 + linux-aarch64-a3-800i-4 + prior=3; scale set: linux-aarch64-a3-800i-4-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p4 + linux-aarch64-a3-800i-4 + prior=4; scale set: linux-aarch64-a3-800i-4-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p5 + linux-aarch64-a3-800i-4 + prior=5; scale set: linux-aarch64-a3-800i-4-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p6 + linux-aarch64-a3-800i-4 + prior=6; scale set: linux-aarch64-a3-800i-4-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p7 + linux-aarch64-a3-800i-4 + prior=7; scale set: linux-aarch64-a3-800i-4-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p8 + linux-aarch64-a3-800i-4 + prior=8; scale set: linux-aarch64-a3-800i-4-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p9 + linux-aarch64-a3-800i-4 + prior=9; scale set: linux-aarch64-a3-800i-4-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p1 + linux-aarch64-a3-800i-8 + prior=1; scale set: linux-aarch64-a3-800i-8-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p2 + linux-aarch64-a3-800i-8 + prior=2; scale set: linux-aarch64-a3-800i-8-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p3 + linux-aarch64-a3-800i-8 + prior=3; scale set: linux-aarch64-a3-800i-8-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p4 + linux-aarch64-a3-800i-8 + prior=4; scale set: linux-aarch64-a3-800i-8-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p5 + linux-aarch64-a3-800i-8 + prior=5; scale set: linux-aarch64-a3-800i-8-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p6 + linux-aarch64-a3-800i-8 + prior=6; scale set: linux-aarch64-a3-800i-8-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p7 + linux-aarch64-a3-800i-8 + prior=7; scale set: linux-aarch64-a3-800i-8-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p8 + linux-aarch64-a3-800i-8 + prior=8; scale set: linux-aarch64-a3-800i-8-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p9 + linux-aarch64-a3-800i-8 + prior=9; scale set: linux-aarch64-a3-800i-8-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p1 + linux-aarch64-a3-800i-16 + prior=1; scale set: linux-aarch64-a3-800i-16-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p2 + linux-aarch64-a3-800i-16 + prior=2; scale set: linux-aarch64-a3-800i-16-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p3 + linux-aarch64-a3-800i-16 + prior=3; scale set: linux-aarch64-a3-800i-16-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p4 + linux-aarch64-a3-800i-16 + prior=4; scale set: linux-aarch64-a3-800i-16-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p5 + linux-aarch64-a3-800i-16 + prior=5; scale set: linux-aarch64-a3-800i-16-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p6 + linux-aarch64-a3-800i-16 + prior=6; scale set: linux-aarch64-a3-800i-16-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p7 + linux-aarch64-a3-800i-16 + prior=7; scale set: linux-aarch64-a3-800i-16-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p8 + linux-aarch64-a3-800i-16 + prior=8; scale set: linux-aarch64-a3-800i-16-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p9 + linux-aarch64-a3-800i-16 + prior=9; scale set: linux-aarch64-a3-800i-16-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p10 + linux-aarch64-a3-800i-2 + prior=10; scale set: linux-aarch64-a3-800i-2-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p10 + linux-aarch64-a3-800i-4 + prior=10; scale set: linux-aarch64-a3-800i-4-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p10 + linux-aarch64-a3-800i-8 + prior=10; scale set: linux-aarch64-a3-800i-8-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p10 + linux-aarch64-a3-800i-16 + prior=10; scale set: linux-aarch64-a3-800i-16-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:ascend-gha-runners org:ascend-gha-runners linux-aarch64-a3-0-sgl linux-aarch64-a3-test-0-label linux-aarch64-a3-2-sgl linux-aarch64-a3-test-2-label linux-aarch64-a3-4-sgl linux-aarch64-a3-test-4-label linux-aarch64-a3-8-sgl linux-aarch64-a3-test-8-label linux-aarch64-a3-16-sgl linux-aarch64-a3-test-16-label linux-amd64-cpu-4-cn12-001 linux-amd64-cpu-4 linux-amd64-cpu-4-cn12-001 linux-aarch64-a3-2-cn12-001 linux-aarch64-a3 linux-aarch64-a3-2 linux-aarch64-a3-2-cn12-001">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:ascend-gha-runners</span>
          <span class="project-count">7 labels</span>
        </button>
        <a class="project-link" href="https://github.com/org:ascend-gha-runners" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a3-0-sgl" data-npu="on-demand" title="runs-on: linux-aarch64-a3-test-0-label; scale set: linux-aarch64-a3-0-sgl"><span class="machine-label">linux-aarch64-a3-test-0-label</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-sgl" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-test-2-label; scale set: linux-aarch64-a3-2-sgl"><span class="machine-label">linux-aarch64-a3-test-2-label</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-sgl" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-test-4-label; scale set: linux-aarch64-a3-4-sgl"><span class="machine-label">linux-aarch64-a3-test-4-label</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-8-sgl" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-test-8-label; scale set: linux-aarch64-a3-8-sgl"><span class="machine-label">linux-aarch64-a3-test-8-label</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-16-sgl" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-test-16-label; scale set: linux-aarch64-a3-16-sgl"><span class="machine-label">linux-aarch64-a3-test-16-label</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-cn12-001" data-npu="cpu" title="runs-on: linux-amd64-cpu-4 + linux-amd64-cpu-4-cn12-001; scale set: linux-amd64-cpu-4-cn12-001"><span class="machine-label">linux-amd64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3 + linux-aarch64-a3-2 + linux-aarch64-a3-2-cn12-001; scale set: linux-aarch64-a3-2-cn12-001"><span class="machine-label">linux-aarch64-a3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:cosdt-ci-test org:cosdt-ci-test linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:cosdt-ci-test</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/org:cosdt-ci-test" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-2-cn12-001"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-4-cn12-001"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-8-cn12-001"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-16-cn12-001"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:vllm-ascend org:vllm-ascend linux-amd64-cpu-4-cn12-001 linux-amd64-cpu-4 linux-aarch64-cpu-4-cn12-001 linux-aarch64-cpu-4">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:vllm-ascend</span>
          <span class="project-count">2 labels</span>
        </button>
        <a class="project-link" href="https://github.com/org:vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-cn12-001" data-npu="cpu" title="runs-on: linux-amd64-cpu-4; scale set: linux-amd64-cpu-4-cn12-001"><span class="machine-label">linux-amd64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-4-cn12-001" data-npu="cpu" title="runs-on: linux-aarch64-cpu-4; scale set: linux-aarch64-cpu-4-cn12-001"><span class="machine-label">linux-aarch64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sgl-kernel-npu sgl-project/sgl-kernel-npu linux-aarch64-a3-sgl-kernel-fed-2 linux-aarch64-a3-sgl-kernel-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-2- linux-aarch64-a3-sgl-kernel-fed-4 linux-aarch64-a3-sgl-kernel-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-4- linux-aarch64-a3-sgl-kernel-fed-8 linux-aarch64-a3-sgl-kernel-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-8- linux-aarch64-a3-sgl-kernel-fed-16 linux-aarch64-a3-sgl-kernel-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-16- linux-aarch64-a3-800i-sgl-kernel-feds-2 linux-aarch64-a3-800i-sgl-kernel-feds-2 linux-aarch64-a3-800i-sgl-kernel-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-sgl-kernel-feds-4 linux-aarch64-a3-800i-sgl-kernel-feds-4 linux-aarch64-a3-800i-sgl-kernel-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-sgl-kernel-feds-8 linux-aarch64-a3-800i-sgl-kernel-feds-8 linux-aarch64-a3-800i-sgl-kernel-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-sgl-kernel-feds-16 linux-aarch64-a3-800i-sgl-kernel-feds-16 linux-aarch64-a3-800i-sgl-kernel-fed-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sgl-kernel-npu</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sgl-kernel-npu" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-2 + linux-aarch64-a3-2 + linux-aarch64-a3-2-; scale set: linux-aarch64-a3-sgl-kernel-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-4 + linux-aarch64-a3-4 + linux-aarch64-a3-4-; scale set: linux-aarch64-a3-sgl-kernel-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-8 + linux-aarch64-a3-8 + linux-aarch64-a3-8-; scale set: linux-aarch64-a3-sgl-kernel-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-16 + linux-aarch64-a3-16 + linux-aarch64-a3-16-; scale set: linux-aarch64-a3-sgl-kernel-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sgl-kernel-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sgl-kernel-feds-2 + linux-aarch64-a3-800i-sgl-kernel-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-sgl-kernel-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sgl-kernel-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sgl-kernel-feds-4 + linux-aarch64-a3-800i-sgl-kernel-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-sgl-kernel-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sgl-kernel-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sgl-kernel-feds-8 + linux-aarch64-a3-800i-sgl-kernel-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-sgl-kernel-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sgl-kernel-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sgl-kernel-feds-16 + linux-aarch64-a3-800i-sgl-kernel-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-sgl-kernel-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sglang sgl-project/sglang linux-aarch64-a3-sglang-fed-2 linux-aarch64-a3-sglang-fed-2 linux-aarch64-a3-2- linux-aarch64-a3-sglang-fed-4 linux-aarch64-a3-sglang-fed-4 linux-aarch64-a3-4- linux-aarch64-a3-sglang-fed-8 linux-aarch64-a3-sglang-fed-8 linux-aarch64-a3-8- linux-aarch64-a3-sglang-fed-16 linux-aarch64-a3-sglang-fed-16 linux-aarch64-a3-16- linux-aarch64-a3-test-16-cn12-001 linux-aarch64-a3-test-16- linux-aarch64-a3-800i-sglang-feds-2 linux-aarch64-a3-800i-sglang-feds-2 linux-aarch64-a3-800i-sglang-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-sglang-feds-4 linux-aarch64-a3-800i-sglang-feds-4 linux-aarch64-a3-800i-sglang-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-sglang-feds-8 linux-aarch64-a3-800i-sglang-feds-8 linux-aarch64-a3-800i-sglang-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-sglang-feds-16 linux-aarch64-a3-800i-sglang-feds-16 linux-aarch64-a3-800i-sglang-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800t-test-16-cn12-001 linux-aarch64-a3-800t-test-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sglang</span>
          <span class="project-count">10 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-2 + linux-aarch64-a3-2-; scale set: linux-aarch64-a3-sglang-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-4 + linux-aarch64-a3-4-; scale set: linux-aarch64-a3-sglang-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-8 + linux-aarch64-a3-8-; scale set: linux-aarch64-a3-sglang-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-16 + linux-aarch64-a3-16-; scale set: linux-aarch64-a3-sglang-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-test-16-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-test-16-; scale set: linux-aarch64-a3-test-16-cn12-001"><span class="machine-label">linux-aarch64-a3-test-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-feds-2 + linux-aarch64-a3-800i-sglang-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-sglang-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-feds-4 + linux-aarch64-a3-800i-sglang-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-sglang-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-feds-8 + linux-aarch64-a3-800i-sglang-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-sglang-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-feds-16 + linux-aarch64-a3-800i-sglang-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-sglang-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-test-16-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-test-16; scale set: linux-aarch64-a3-800t-test-16-cn12-001"><span class="machine-label">linux-aarch64-a3-800t-test-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="tile-ai/tilelang-mlir-ascend tile-ai/tilelang-mlir-ascend linux-aarch64-a3-800i-tilelang-feds-2 linux-aarch64-a3-800i-tilelang-feds-2 linux-aarch64-a3-800i-tilelang-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-tilelang-feds-4 linux-aarch64-a3-800i-tilelang-feds-4 linux-aarch64-a3-800i-tilelang-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-tilelang-feds-8 linux-aarch64-a3-800i-tilelang-feds-8 linux-aarch64-a3-800i-tilelang-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-tilelang-feds-16 linux-aarch64-a3-800i-tilelang-feds-16 linux-aarch64-a3-800i-tilelang-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-tilelang-test-feds-16 linux-aarch64-a3-800i-tilelang-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">tile-ai/tilelang-mlir-ascend</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/tile-ai/tilelang-mlir-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-tilelang-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-tilelang-feds-2 + linux-aarch64-a3-800i-tilelang-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-tilelang-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-tilelang-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-tilelang-feds-4 + linux-aarch64-a3-800i-tilelang-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-tilelang-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-tilelang-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-tilelang-feds-8 + linux-aarch64-a3-800i-tilelang-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-tilelang-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-tilelang-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-tilelang-feds-16 + linux-aarch64-a3-800i-tilelang-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-tilelang-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-tilelang-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-tilelang-test-feds-16; scale set: linux-aarch64-a3-800i-tilelang-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-tilelang-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="triton-lang/triton-ascend triton-lang/triton-ascend linux-aarch64-a3-800i-triton-feds-2 linux-aarch64-a3-800i-triton-feds-2 linux-aarch64-a3-800i-triton-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-triton-feds-4 linux-aarch64-a3-800i-triton-feds-4 linux-aarch64-a3-800i-triton-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-triton-feds-8 linux-aarch64-a3-800i-triton-feds-8 linux-aarch64-a3-800i-triton-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-amd64-cpu-4-buildkit-cn12-001 linux-amd64-cpu-4 linux-aarch64-a3-800i-triton-feds-16 linux-aarch64-a3-800i-triton-feds-16 linux-aarch64-a3-800i-triton-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-cpu-4-buildkit-cn12-001 linux-aarch64-cpu-4 linux-aarch64-a3-800i-triton-test-feds-16 linux-aarch64-a3-800i-triton-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">triton-lang/triton-ascend</span>
          <span class="project-count">7 labels</span>
        </button>
        <a class="project-link" href="https://github.com/triton-lang/triton-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-feds-2 + linux-aarch64-a3-800i-triton-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-triton-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-feds-4 + linux-aarch64-a3-800i-triton-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-triton-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-feds-8 + linux-aarch64-a3-800i-triton-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-triton-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-buildkit-cn12-001" data-npu="cpu" title="runs-on: linux-amd64-cpu-4; scale set: linux-amd64-cpu-4-buildkit-cn12-001"><span class="machine-label">linux-amd64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-feds-16 + linux-aarch64-a3-800i-triton-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-triton-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-4-buildkit-cn12-001" data-npu="cpu" title="runs-on: linux-aarch64-cpu-4; scale set: linux-aarch64-cpu-4-buildkit-cn12-001"><span class="machine-label">linux-aarch64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-test-feds-16; scale set: linux-aarch64-a3-800i-triton-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-triton-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/rl-insight verl-project/rl-insight linux-aarch64-a3-800i-rl-insight-feds-2 linux-aarch64-a3-800i-rl-insight-feds-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-rl-insight-feds-4 linux-aarch64-a3-800i-rl-insight-feds-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-rl-insight-feds-8 linux-aarch64-a3-800i-rl-insight-feds-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-rl-insight-feds-16 linux-aarch64-a3-800i-rl-insight-feds-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/rl-insight</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/rl-insight" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-rl-insight-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-rl-insight-feds-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-rl-insight-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-rl-insight-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-rl-insight-feds-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-rl-insight-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-rl-insight-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-rl-insight-feds-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-rl-insight-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-rl-insight-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-rl-insight-feds-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-rl-insight-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl verl-project/verl linux-aarch64-a3-verl-feds-2 linux-aarch64-a3-verl-feds-2 linux-aarch64-a3-2 linux-aarch64-a3-verl-feds-4 linux-aarch64-a3-verl-feds-4 linux-aarch64-a3-4 linux-aarch64-a3-verl-feds-8 linux-aarch64-a3-verl-feds-8 linux-aarch64-a3-8 linux-aarch64-a3-verl-feds-16 linux-aarch64-a3-verl-feds-16 linux-aarch64-a3-16 linux-aarch64-a3-800i-0-cn12-001 linux-aarch64-a3-800i-0 linux-aarch64-a3-800i-verl-feds-2 linux-aarch64-a3-800i-verl-feds-2 linux-aarch64-a3-800i-verl-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-verl-feds-4 linux-aarch64-a3-800i-verl-feds-4 linux-aarch64-a3-800i-verl-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-verl-feds-8 linux-aarch64-a3-800i-verl-feds-8 linux-aarch64-a3-800i-verl-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-verl-feds-16 linux-aarch64-a3-800i-verl-feds-16 linux-aarch64-a3-800i-verl-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-test-16-cn12-001 linux-aarch64-a3-800i-test-16 linux-aarch64-a3-800i-16-memclean-cn12-001 linux-aarch64-a3-800i-16-memclean">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl</span>
          <span class="project-count">11 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-2 + linux-aarch64-a3-2; scale set: linux-aarch64-a3-verl-feds-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-4 + linux-aarch64-a3-4; scale set: linux-aarch64-a3-verl-feds-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-8 + linux-aarch64-a3-8; scale set: linux-aarch64-a3-verl-feds-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-16 + linux-aarch64-a3-16; scale set: linux-aarch64-a3-verl-feds-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a3-800i-0-cn12-001" data-npu="on-demand" title="runs-on: linux-aarch64-a3-800i-0; scale set: linux-aarch64-a3-800i-0-cn12-001"><span class="machine-label">linux-aarch64-a3-800i-0</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-feds-2 + linux-aarch64-a3-800i-verl-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-verl-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-feds-4 + linux-aarch64-a3-800i-verl-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-verl-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-feds-8 + linux-aarch64-a3-800i-verl-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-verl-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-feds-16 + linux-aarch64-a3-800i-verl-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-verl-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-test-16-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-test-16; scale set: linux-aarch64-a3-800i-test-16-cn12-001"><span class="machine-label">linux-aarch64-a3-800i-test-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-memclean-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-memclean; scale set: linux-aarch64-a3-800i-16-memclean-cn12-001"><span class="machine-label">linux-aarch64-a3-800i-16-memclean</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl-ascend-recipe verl-project/verl-ascend-recipe linux-aarch64-a3-verl-recipe-fed-2 linux-aarch64-a3-verl-recipe-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-verl-recipe-fed-4 linux-aarch64-a3-verl-recipe-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-verl-recipe-fed-8 linux-aarch64-a3-verl-recipe-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-verl-recipe-fed-16 linux-aarch64-a3-verl-recipe-fed-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl-ascend-recipe</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl-ascend-recipe" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-verl-recipe-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-recipe-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-verl-recipe-fed-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-recipe-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-recipe-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-verl-recipe-fed-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-recipe-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-recipe-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-verl-recipe-fed-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-recipe-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-recipe-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-verl-recipe-fed-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl-omni verl-project/verl-omni linux-aarch64-a3-800i-omni-0-cn12-001 linux-aarch64-a3-800i-omni-0">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl-omni</span>
          <span class="project-count">1 label</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl-omni" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a3-800i-omni-0-cn12-001" data-npu="on-demand" title="runs-on: linux-aarch64-a3-800i-omni-0; scale set: linux-aarch64-a3-800i-omni-0-cn12-001"><span class="machine-label">linux-aarch64-a3-800i-omni-0</span><span class="machine-npu"> · on-demand</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-ascend/vllm-ascend-recipes vllm-ascend/vllm-ascend-recipes linux-aarch64-a3-800i-recipes-feds-2 linux-aarch64-a3-800i-recipes-feds-2 linux-aarch64-a3-800i-recipes-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-recipes-feds-4 linux-aarch64-a3-800i-recipes-feds-4 linux-aarch64-a3-800i-recipes-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-recipes-feds-8 linux-aarch64-a3-800i-recipes-feds-8 linux-aarch64-a3-800i-recipes-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-recipes-feds-16 linux-aarch64-a3-800i-recipes-feds-16 linux-aarch64-a3-800i-recipes-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-ascend/vllm-ascend-recipes</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-ascend/vllm-ascend-recipes" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-recipes-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-recipes-feds-2 + linux-aarch64-a3-800i-recipes-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-recipes-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-recipes-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-recipes-feds-4 + linux-aarch64-a3-800i-recipes-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-recipes-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-recipes-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-recipes-feds-8 + linux-aarch64-a3-800i-recipes-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-recipes-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-recipes-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-recipes-feds-16 + linux-aarch64-a3-800i-recipes-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-recipes-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-project/vllm-ascend vllm-project/vllm-ascend linux-aarch64-a3-1 linux-aarch64-a3-1 linux-aarch64-a3-800t-0 linux-aarch64-a3-800t-0 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-16 linux-aarch64-a3-800t-16 linux-amd64-cpu-4-cn12-001 linux-amd64-cpu-4 linux-aarch64-a3-800i-feds-2 linux-aarch64-a3-800i-feds-2 linux-aarch64-a3-800i-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-feds-4 linux-aarch64-a3-800i-feds-4 linux-aarch64-a3-800i-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-feds-8 linux-aarch64-a3-800i-feds-8 linux-aarch64-a3-800i-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-cpu-4-cn12-001 linux-arm64-cpu-4 linux-aarch64-cpu-4 linux-aarch64-a3-800i-feds-16 linux-aarch64-a3-800i-feds-16 linux-aarch64-a3-800i-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-feds-high-2 linux-aarch64-a3-800i-feds-high-2 linux-aarch64-a3-800i-fed-high-2 linux-aarch64-a3-800i-high-2 linux-aarch64-a3-800i-feds-high-4 linux-aarch64-a3-800i-feds-high-4 linux-aarch64-a3-800i-fed-high-4 linux-aarch64-a3-800i-high-4 linux-aarch64-a3-800i-feds-high-8 linux-aarch64-a3-800i-feds-high-8 linux-aarch64-a3-800i-fed-high-8 linux-aarch64-a3-800i-high-8 linux-aarch64-a3-800i-feds-high-16 linux-aarch64-a3-800i-feds-high-16 linux-aarch64-a3-800i-fed-high-16 linux-aarch64-a3-800i-high-16 linux-aarch64-a3-vllm-ascend-fed-2 linux-aarch64-a3-vllm-ascend-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-vllm-ascend-fed-4 linux-aarch64-a3-vllm-ascend-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-vllm-ascend-fed-8 linux-aarch64-a3-vllm-ascend-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-vllm-ascend-fed-16 linux-aarch64-a3-vllm-ascend-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-800i-feds-nightly-2 linux-aarch64-a3-800i-feds-nightly-2 linux-aarch64-a3-800i-fed-nightly-2 linux-aarch64-a3-800i-nightly-2 linux-aarch64-a3-800i-feds-nightly-4 linux-aarch64-a3-800i-feds-nightly-4 linux-aarch64-a3-800i-fed-nightly-4 linux-aarch64-a3-800i-nightly-4 linux-aarch64-a3-800i-feds-nightly-8 linux-aarch64-a3-800i-feds-nightly-8 linux-aarch64-a3-800i-fed-nightly-8 linux-aarch64-a3-800i-nightly-8 linux-aarch64-a3-800i-feds-nightly-16 linux-aarch64-a3-800i-feds-nightly-16 linux-aarch64-a3-800i-fed-nightly-16 linux-aarch64-a3-800i-nightly-16 linux-aarch64-a3-800t-test-0-cn12-001 linux-aarch64-a3-800t-test-0 linux-aarch64-a3-800i-test-16-cn12-001 linux-aarch64-a3-800i-test-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-project/vllm-ascend</span>
          <span class="project-count">26 labels</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-project/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-1; scale set: linux-aarch64-a3-1"><span class="machine-label">linux-aarch64-a3-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a3-800t-0" data-npu="on-demand" title="runs-on: linux-aarch64-a3-800t-0; scale set: linux-aarch64-a3-800t-0"><span class="machine-label">linux-aarch64-a3-800t-0</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-2; scale set: linux-aarch64-a3-800t-2"><span class="machine-label">linux-aarch64-a3-800t-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-4; scale set: linux-aarch64-a3-800t-4"><span class="machine-label">linux-aarch64-a3-800t-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-8; scale set: linux-aarch64-a3-800t-8"><span class="machine-label">linux-aarch64-a3-800t-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-16; scale set: linux-aarch64-a3-800t-16"><span class="machine-label">linux-aarch64-a3-800t-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-cn12-001" data-npu="cpu" title="runs-on: linux-amd64-cpu-4; scale set: linux-amd64-cpu-4-cn12-001"><span class="machine-label">linux-amd64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-2 + linux-aarch64-a3-800i-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-4 + linux-aarch64-a3-800i-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-8 + linux-aarch64-a3-800i-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-4-cn12-001" data-npu="cpu" title="runs-on: linux-arm64-cpu-4 + linux-aarch64-cpu-4; scale set: linux-aarch64-cpu-4-cn12-001"><span class="machine-label">linux-arm64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-16 + linux-aarch64-a3-800i-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-high-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-high-2 + linux-aarch64-a3-800i-fed-high-2 + linux-aarch64-a3-800i-high-2; scale set: linux-aarch64-a3-800i-feds-high-2"><span class="machine-label">linux-aarch64-a3-800i-high-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-high-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-high-4 + linux-aarch64-a3-800i-fed-high-4 + linux-aarch64-a3-800i-high-4; scale set: linux-aarch64-a3-800i-feds-high-4"><span class="machine-label">linux-aarch64-a3-800i-high-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-high-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-high-8 + linux-aarch64-a3-800i-fed-high-8 + linux-aarch64-a3-800i-high-8; scale set: linux-aarch64-a3-800i-feds-high-8"><span class="machine-label">linux-aarch64-a3-800i-high-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-high-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-high-16 + linux-aarch64-a3-800i-fed-high-16 + linux-aarch64-a3-800i-high-16; scale set: linux-aarch64-a3-800i-feds-high-16"><span class="machine-label">linux-aarch64-a3-800i-high-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-vllm-ascend-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-vllm-ascend-fed-2 + linux-aarch64-a3-2; scale set: linux-aarch64-a3-vllm-ascend-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-vllm-ascend-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-vllm-ascend-fed-4 + linux-aarch64-a3-4; scale set: linux-aarch64-a3-vllm-ascend-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-vllm-ascend-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-vllm-ascend-fed-8 + linux-aarch64-a3-8; scale set: linux-aarch64-a3-vllm-ascend-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-vllm-ascend-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-vllm-ascend-fed-16 + linux-aarch64-a3-16; scale set: linux-aarch64-a3-vllm-ascend-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-nightly-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-nightly-2 + linux-aarch64-a3-800i-fed-nightly-2 + linux-aarch64-a3-800i-nightly-2; scale set: linux-aarch64-a3-800i-feds-nightly-2"><span class="machine-label">linux-aarch64-a3-800i-nightly-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-nightly-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-nightly-4 + linux-aarch64-a3-800i-fed-nightly-4 + linux-aarch64-a3-800i-nightly-4; scale set: linux-aarch64-a3-800i-feds-nightly-4"><span class="machine-label">linux-aarch64-a3-800i-nightly-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-nightly-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-nightly-8 + linux-aarch64-a3-800i-fed-nightly-8 + linux-aarch64-a3-800i-nightly-8; scale set: linux-aarch64-a3-800i-feds-nightly-8"><span class="machine-label">linux-aarch64-a3-800i-nightly-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-nightly-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-nightly-16 + linux-aarch64-a3-800i-fed-nightly-16 + linux-aarch64-a3-800i-nightly-16; scale set: linux-aarch64-a3-800i-feds-nightly-16"><span class="machine-label">linux-aarch64-a3-800i-nightly-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a3-800t-test-0-cn12-001" data-npu="on-demand" title="runs-on: linux-aarch64-a3-800t-test-0; scale set: linux-aarch64-a3-800t-test-0-cn12-001"><span class="machine-label">linux-aarch64-a3-800t-test-0</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-test-16-cn12-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-test-16; scale set: linux-aarch64-a3-800i-test-16-cn12-001"><span class="machine-label">linux-aarch64-a3-800i-test-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
  </div>
</div>

<div class="cluster-card" data-name="gy-001">
  <div class="cluster-card-header">
    <span class="cluster-name">gy-001</span>
    <span class="cluster-meta">17 projects · 125 labels</span>
  </div>
  <div class="cluster-body">
    <div class="project-row" data-search="fla-org/flash-linear-attention fla-org/flash-linear-attention linux-aarch64-a2-fla-fed-1 linux-aarch64-a2-fla-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-fla-fed-2 linux-aarch64-a2-fla-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-fla-fed-4 linux-aarch64-a2-fla-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-fla-fed-8 linux-aarch64-a2-fla-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">fla-org/flash-linear-attention</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/fla-org/flash-linear-attention" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-fla-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fla-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-fla-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fla-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fla-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-fla-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fla-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fla-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-fla-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fla-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fla-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-fla-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="hiyouga/LlamaFactory hiyouga/LlamaFactory linux-aarch64-a2-llamafactory-fed-1 linux-aarch64-a2-llamafactory-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-llamafactory-fed-2 linux-aarch64-a2-llamafactory-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-llamafactory-fed-4 linux-aarch64-a2-llamafactory-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-llamafactory-fed-8 linux-aarch64-a2-llamafactory-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">hiyouga/LlamaFactory</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/hiyouga/LlamaFactory" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-llamafactory-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-llamafactory-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-llamafactory-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-llamafactory-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-llamafactory-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-llamafactory-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-llamafactory-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-llamafactory-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-llamafactory-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-llamafactory-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-llamafactory-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-llamafactory-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="lan3jin/ascend-ci-smoke lan3jin/ascend-ci-smoke linux-aarch64-a2-smoke-fed-1 linux-aarch64-a2-smoke-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-smoke-fed-2 linux-aarch64-a2-smoke-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-smoke-fed-4 linux-aarch64-a2-smoke-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-smoke-fed-8 linux-aarch64-a2-smoke-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">lan3jin/ascend-ci-smoke</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/lan3jin/ascend-ci-smoke" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-smoke-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-smoke-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-smoke-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-smoke-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-smoke-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-smoke-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-smoke-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-smoke-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-smoke-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-smoke-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-smoke-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-smoke-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="modelscope/ms-swift modelscope/ms-swift linux-aarch64-a2-swift-fed-1 linux-aarch64-a2-swift-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-swift-fed-2 linux-aarch64-a2-swift-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-swift-fed-4 linux-aarch64-a2-swift-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-swift-fed-8 linux-aarch64-a2-swift-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">modelscope/ms-swift</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/modelscope/ms-swift" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-swift-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-swift-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-swift-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-swift-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-swift-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-swift-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-swift-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-swift-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-swift-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-swift-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-swift-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-swift-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="mooncake-ai-test/mooncake mooncake-ai-test/mooncake linux-aarch64-a2-mooncake-fed-2 linux-aarch64-a2-mooncake-fed-2 linux-aarch64-a2-2- linux-aarch64-a2-mooncake-fed-4 linux-aarch64-a2-mooncake-fed-4 linux-aarch64-a2-4- linux-aarch64-a2-mooncake-fed-8 linux-aarch64-a2-mooncake-fed-8 linux-aarch64-a2-8-">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">mooncake-ai-test/mooncake</span>
          <span class="project-count">3 labels</span>
        </button>
        <a class="project-link" href="https://github.com/mooncake-ai-test/mooncake" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-mooncake-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-mooncake-fed-2 + linux-aarch64-a2-2-; scale set: linux-aarch64-a2-mooncake-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-mooncake-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-mooncake-fed-4 + linux-aarch64-a2-4-; scale set: linux-aarch64-a2-mooncake-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-mooncake-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-mooncake-fed-8 + linux-aarch64-a2-8-; scale set: linux-aarch64-a2-mooncake-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="nv-action/vllm-benchmarks nv-action/vllm-benchmarks linux-aarch64-a2b1-1 linux-aarch64-a2b1-1 linux-aarch64-a2b1-2 linux-aarch64-a2b1-2 linux-aarch64-a2b1-4 linux-aarch64-a2b1-4 linux-aarch64-a2b1-8 linux-aarch64-a2b1-8 linux-aarch64-a2-1-vllm-bench-p1 linux-aarch64-a2-1-vllm-bench-p1 linux-aarch64-a2-1 prior=1 linux-aarch64-a2-1-vllm-bench-p2 linux-aarch64-a2-1-vllm-bench-p2 linux-aarch64-a2-1 prior=2 linux-aarch64-a2-1-vllm-bench-p3 linux-aarch64-a2-1-vllm-bench-p3 linux-aarch64-a2-1 prior=3 linux-aarch64-a2-1-vllm-bench-p4 linux-aarch64-a2-1-vllm-bench-p4 linux-aarch64-a2-1 prior=4 linux-aarch64-a2-1-vllm-bench-p5 linux-aarch64-a2-1-vllm-bench-p5 linux-aarch64-a2-1 prior=5 linux-aarch64-a2-1-vllm-bench-p6 linux-aarch64-a2-1-vllm-bench-p6 linux-aarch64-a2-1 prior=6 linux-aarch64-a2-1-vllm-bench-p7 linux-aarch64-a2-1-vllm-bench-p7 linux-aarch64-a2-1 prior=7 linux-aarch64-a2-1-vllm-bench-p8 linux-aarch64-a2-1-vllm-bench-p8 linux-aarch64-a2-1 prior=8 linux-aarch64-a2-1-vllm-bench-p9 linux-aarch64-a2-1-vllm-bench-p9 linux-aarch64-a2-1 prior=9 linux-aarch64-a2-2-vllm-bench-p1 linux-aarch64-a2-2-vllm-bench-p1 linux-aarch64-a2-2 prior=1 linux-aarch64-a2-2-vllm-bench-p2 linux-aarch64-a2-2-vllm-bench-p2 linux-aarch64-a2-2 prior=2 linux-aarch64-a2-2-vllm-bench-p3 linux-aarch64-a2-2-vllm-bench-p3 linux-aarch64-a2-2 prior=3 linux-aarch64-a2-2-vllm-bench-p4 linux-aarch64-a2-2-vllm-bench-p4 linux-aarch64-a2-2 prior=4 linux-aarch64-a2-2-vllm-bench-p5 linux-aarch64-a2-2-vllm-bench-p5 linux-aarch64-a2-2 prior=5 linux-aarch64-a2-2-vllm-bench-p6 linux-aarch64-a2-2-vllm-bench-p6 linux-aarch64-a2-2 prior=6 linux-aarch64-a2-2-vllm-bench-p7 linux-aarch64-a2-2-vllm-bench-p7 linux-aarch64-a2-2 prior=7 linux-aarch64-a2-2-vllm-bench-p8 linux-aarch64-a2-2-vllm-bench-p8 linux-aarch64-a2-2 prior=8 linux-aarch64-a2-2-vllm-bench-p9 linux-aarch64-a2-2-vllm-bench-p9 linux-aarch64-a2-2 prior=9 linux-aarch64-a2-4-vllm-bench-p1 linux-aarch64-a2-4-vllm-bench-p1 linux-aarch64-a2-4 prior=1 linux-aarch64-a2-4-vllm-bench-p2 linux-aarch64-a2-4-vllm-bench-p2 linux-aarch64-a2-4 prior=2 linux-aarch64-a2-4-vllm-bench-p3 linux-aarch64-a2-4-vllm-bench-p3 linux-aarch64-a2-4 prior=3 linux-aarch64-a2-4-vllm-bench-p4 linux-aarch64-a2-4-vllm-bench-p4 linux-aarch64-a2-4 prior=4 linux-aarch64-a2-4-vllm-bench-p5 linux-aarch64-a2-4-vllm-bench-p5 linux-aarch64-a2-4 prior=5 linux-aarch64-a2-4-vllm-bench-p6 linux-aarch64-a2-4-vllm-bench-p6 linux-aarch64-a2-4 prior=6 linux-aarch64-a2-4-vllm-bench-p7 linux-aarch64-a2-4-vllm-bench-p7 linux-aarch64-a2-4 prior=7 linux-aarch64-a2-4-vllm-bench-p8 linux-aarch64-a2-4-vllm-bench-p8 linux-aarch64-a2-4 prior=8 linux-aarch64-a2-4-vllm-bench-p9 linux-aarch64-a2-4-vllm-bench-p9 linux-aarch64-a2-4 prior=9 linux-aarch64-a2-8-vllm-bench-p1 linux-aarch64-a2-8-vllm-bench-p1 linux-aarch64-a2-8 prior=1 linux-aarch64-a2-8-vllm-bench-p2 linux-aarch64-a2-8-vllm-bench-p2 linux-aarch64-a2-8 prior=2 linux-aarch64-a2-8-vllm-bench-p3 linux-aarch64-a2-8-vllm-bench-p3 linux-aarch64-a2-8 prior=3 linux-aarch64-a2-8-vllm-bench-p4 linux-aarch64-a2-8-vllm-bench-p4 linux-aarch64-a2-8 prior=4 linux-aarch64-a2-8-vllm-bench-p5 linux-aarch64-a2-8-vllm-bench-p5 linux-aarch64-a2-8 prior=5 linux-aarch64-a2-8-vllm-bench-p6 linux-aarch64-a2-8-vllm-bench-p6 linux-aarch64-a2-8 prior=6 linux-aarch64-a2-8-vllm-bench-p7 linux-aarch64-a2-8-vllm-bench-p7 linux-aarch64-a2-8 prior=7 linux-aarch64-a2-8-vllm-bench-p8 linux-aarch64-a2-8-vllm-bench-p8 linux-aarch64-a2-8 prior=8 linux-aarch64-a2-8-vllm-bench-p9 linux-aarch64-a2-8-vllm-bench-p9 linux-aarch64-a2-8 prior=9 linux-aarch64-a2-1-vllm-bench-p10 linux-aarch64-a2-1-vllm-bench-p10 linux-aarch64-a2-1 prior=10 linux-aarch64-a2-2-vllm-bench-p10 linux-aarch64-a2-2-vllm-bench-p10 linux-aarch64-a2-2 prior=10 linux-aarch64-a2-4-vllm-bench-p10 linux-aarch64-a2-4-vllm-bench-p10 linux-aarch64-a2-4 prior=10 linux-aarch64-a2-8-vllm-bench-p10 linux-aarch64-a2-8-vllm-bench-p10 linux-aarch64-a2-8 prior=10">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">nv-action/vllm-benchmarks</span>
          <span class="project-count">44 labels</span>
        </button>
        <a class="project-link" href="https://github.com/nv-action/vllm-benchmarks" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2b1-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1-1; scale set: linux-aarch64-a2b1-1"><span class="machine-label">linux-aarch64-a2b1-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1-2; scale set: linux-aarch64-a2b1-2"><span class="machine-label">linux-aarch64-a2b1-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1-4; scale set: linux-aarch64-a2b1-4"><span class="machine-label">linux-aarch64-a2b1-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1-8; scale set: linux-aarch64-a2b1-8"><span class="machine-label">linux-aarch64-a2b1-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p1 + linux-aarch64-a2-1 + prior=1; scale set: linux-aarch64-a2-1-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p2 + linux-aarch64-a2-1 + prior=2; scale set: linux-aarch64-a2-1-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p3 + linux-aarch64-a2-1 + prior=3; scale set: linux-aarch64-a2-1-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p4 + linux-aarch64-a2-1 + prior=4; scale set: linux-aarch64-a2-1-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p5 + linux-aarch64-a2-1 + prior=5; scale set: linux-aarch64-a2-1-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p6 + linux-aarch64-a2-1 + prior=6; scale set: linux-aarch64-a2-1-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p7 + linux-aarch64-a2-1 + prior=7; scale set: linux-aarch64-a2-1-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p8 + linux-aarch64-a2-1 + prior=8; scale set: linux-aarch64-a2-1-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p9 + linux-aarch64-a2-1 + prior=9; scale set: linux-aarch64-a2-1-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p1 + linux-aarch64-a2-2 + prior=1; scale set: linux-aarch64-a2-2-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p2 + linux-aarch64-a2-2 + prior=2; scale set: linux-aarch64-a2-2-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p3 + linux-aarch64-a2-2 + prior=3; scale set: linux-aarch64-a2-2-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p4 + linux-aarch64-a2-2 + prior=4; scale set: linux-aarch64-a2-2-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p5 + linux-aarch64-a2-2 + prior=5; scale set: linux-aarch64-a2-2-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p6 + linux-aarch64-a2-2 + prior=6; scale set: linux-aarch64-a2-2-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p7 + linux-aarch64-a2-2 + prior=7; scale set: linux-aarch64-a2-2-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p8 + linux-aarch64-a2-2 + prior=8; scale set: linux-aarch64-a2-2-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p9 + linux-aarch64-a2-2 + prior=9; scale set: linux-aarch64-a2-2-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p1 + linux-aarch64-a2-4 + prior=1; scale set: linux-aarch64-a2-4-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p2 + linux-aarch64-a2-4 + prior=2; scale set: linux-aarch64-a2-4-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p3 + linux-aarch64-a2-4 + prior=3; scale set: linux-aarch64-a2-4-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p4 + linux-aarch64-a2-4 + prior=4; scale set: linux-aarch64-a2-4-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p5 + linux-aarch64-a2-4 + prior=5; scale set: linux-aarch64-a2-4-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p6 + linux-aarch64-a2-4 + prior=6; scale set: linux-aarch64-a2-4-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p7 + linux-aarch64-a2-4 + prior=7; scale set: linux-aarch64-a2-4-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p8 + linux-aarch64-a2-4 + prior=8; scale set: linux-aarch64-a2-4-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p9 + linux-aarch64-a2-4 + prior=9; scale set: linux-aarch64-a2-4-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p1 + linux-aarch64-a2-8 + prior=1; scale set: linux-aarch64-a2-8-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p2 + linux-aarch64-a2-8 + prior=2; scale set: linux-aarch64-a2-8-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p3 + linux-aarch64-a2-8 + prior=3; scale set: linux-aarch64-a2-8-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p4 + linux-aarch64-a2-8 + prior=4; scale set: linux-aarch64-a2-8-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p5 + linux-aarch64-a2-8 + prior=5; scale set: linux-aarch64-a2-8-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p6 + linux-aarch64-a2-8 + prior=6; scale set: linux-aarch64-a2-8-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p7 + linux-aarch64-a2-8 + prior=7; scale set: linux-aarch64-a2-8-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p8 + linux-aarch64-a2-8 + prior=8; scale set: linux-aarch64-a2-8-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p9 + linux-aarch64-a2-8 + prior=9; scale set: linux-aarch64-a2-8-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p10 + linux-aarch64-a2-1 + prior=10; scale set: linux-aarch64-a2-1-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p10 + linux-aarch64-a2-2 + prior=10; scale set: linux-aarch64-a2-2-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p10 + linux-aarch64-a2-4 + prior=10; scale set: linux-aarch64-a2-4-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p10 + linux-aarch64-a2-8 + prior=10; scale set: linux-aarch64-a2-8-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:ascend-gha-runners org:ascend-gha-runners linux-amd64-cpu-2-gy001 linux-amd64-cpu-2 linux-amd64-cpu-2-gy001">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:ascend-gha-runners</span>
          <span class="project-count">1 label</span>
        </button>
        <a class="project-link" href="https://github.com/org:ascend-gha-runners" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-2-gy001" data-npu="cpu" title="runs-on: linux-amd64-cpu-2 + linux-amd64-cpu-2-gy001; scale set: linux-amd64-cpu-2-gy001"><span class="machine-label">linux-amd64-cpu-2</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:cosdt-ci-test org:cosdt-ci-test linux-aarch64-a2-1 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:cosdt-ci-test</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/org:cosdt-ci-test" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1; scale set: linux-aarch64-a2-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2; scale set: linux-aarch64-a2-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4; scale set: linux-aarch64-a2-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8; scale set: linux-aarch64-a2-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:opensourceways org:opensourceways linux-aarch64-a2-1 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:opensourceways</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/org:opensourceways" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1; scale set: linux-aarch64-a2-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2; scale set: linux-aarch64-a2-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4; scale set: linux-aarch64-a2-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8; scale set: linux-aarch64-a2-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sglang-omni sgl-project/sglang-omni linux-aarch64-a2-sglang-omni-fed-1 linux-aarch64-a2-sglang-omni-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-sglang-omni-fed-2 linux-aarch64-a2-sglang-omni-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-sglang-omni-fed-4 linux-aarch64-a2-sglang-omni-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-sglang-omni-fed-8 linux-aarch64-a2-sglang-omni-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sglang-omni</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sglang-omni" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-sglang-omni-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-sglang-omni-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-sglang-omni-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-sglang-omni-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-sglang-omni-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-sglang-omni-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-sglang-omni-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-sglang-omni-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-sglang-omni-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-sglang-omni-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-sglang-omni-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-sglang-omni-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="triton-lang/triton-ascend triton-lang/triton-ascend linux-aarch64-a2-triton-fed-1 linux-aarch64-a2-triton-fed-1 linux-aarch64-a2b1-1 linux-aarch64-a2-triton-fed-2 linux-aarch64-a2-triton-fed-2 linux-aarch64-a2b1-2 linux-aarch64-a2-triton-fed-4 linux-aarch64-a2-triton-fed-4 linux-aarch64-a2b1-4 linux-aarch64-a2-triton-fed-8 linux-aarch64-a2-triton-fed-8 linux-aarch64-a2b1-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">triton-lang/triton-ascend</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/triton-lang/triton-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-triton-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-triton-fed-1 + linux-aarch64-a2b1-1; scale set: linux-aarch64-a2-triton-fed-1"><span class="machine-label">linux-aarch64-a2b1-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-triton-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-triton-fed-2 + linux-aarch64-a2b1-2; scale set: linux-aarch64-a2-triton-fed-2"><span class="machine-label">linux-aarch64-a2b1-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-triton-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-triton-fed-4 + linux-aarch64-a2b1-4; scale set: linux-aarch64-a2-triton-fed-4"><span class="machine-label">linux-aarch64-a2b1-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-triton-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-triton-fed-8 + linux-aarch64-a2b1-8; scale set: linux-aarch64-a2-triton-fed-8"><span class="machine-label">linux-aarch64-a2b1-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/uni-agent verl-project/uni-agent linux-aarch64-a2-uni-agent-fed-1 linux-aarch64-a2-uni-agent-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-uni-agent-fed-2 linux-aarch64-a2-uni-agent-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-uni-agent-fed-4 linux-aarch64-a2-uni-agent-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-uni-agent-fed-8 linux-aarch64-a2-uni-agent-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/uni-agent</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/uni-agent" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-uni-agent-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-uni-agent-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-uni-agent-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-uni-agent-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-uni-agent-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-uni-agent-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-uni-agent-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-uni-agent-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-uni-agent-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-uni-agent-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-uni-agent-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-uni-agent-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl verl-project/verl linux-aarch64-a2-verl-fed-1 linux-aarch64-a2-verl-fed-1 linux-aarch64-a2-verl-fed-2 linux-aarch64-a2-verl-fed-2 linux-aarch64-a2-verl-fed-4 linux-aarch64-a2-verl-fed-4 linux-aarch64-a2-verl-fed-8 linux-aarch64-a2-verl-fed-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-verl-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-fed-1; scale set: linux-aarch64-a2-verl-fed-1"><span class="machine-label">linux-aarch64-a2-verl-fed-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-verl-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-fed-2; scale set: linux-aarch64-a2-verl-fed-2"><span class="machine-label">linux-aarch64-a2-verl-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-verl-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-fed-4; scale set: linux-aarch64-a2-verl-fed-4"><span class="machine-label">linux-aarch64-a2-verl-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-verl-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-fed-8; scale set: linux-aarch64-a2-verl-fed-8"><span class="machine-label">linux-aarch64-a2-verl-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl-SpeCo verl-project/verl-SpeCo linux-aarch64-a2b1b2b3-verl-speco-fed-1 linux-aarch64-a2b1b2b3-verl-speco-fed-1 linux-aarch64-a2b1b2b3-1 linux-aarch64-a2b1b2b3-verl-speco-fed-2 linux-aarch64-a2b1b2b3-verl-speco-fed-2 linux-aarch64-a2b1b2b3-2 linux-aarch64-a2b1b2b3-verl-speco-fed-4 linux-aarch64-a2b1b2b3-verl-speco-fed-4 linux-aarch64-a2b1b2b3-4 linux-aarch64-a2b1b2b3-verl-speco-fed-8 linux-aarch64-a2b1b2b3-verl-speco-fed-8 linux-aarch64-a2b1b2b3-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl-SpeCo</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl-SpeCo" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2b1b2b3-verl-speco-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b2b3-verl-speco-fed-1 + linux-aarch64-a2b1b2b3-1; scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-1"><span class="machine-label">linux-aarch64-a2b1b2b3-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b2b3-verl-speco-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b2b3-verl-speco-fed-2 + linux-aarch64-a2b1b2b3-2; scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-2"><span class="machine-label">linux-aarch64-a2b1b2b3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b2b3-verl-speco-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b2b3-verl-speco-fed-4 + linux-aarch64-a2b1b2b3-4; scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-4"><span class="machine-label">linux-aarch64-a2b1b2b3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b2b3-verl-speco-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b2b3-verl-speco-fed-8 + linux-aarch64-a2b1b2b3-8; scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-8"><span class="machine-label">linux-aarch64-a2b1b2b3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl-omni verl-project/verl-omni linux-aarch64-a2-omni-fed-1 linux-aarch64-a2-omni-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-omni-fed-2 linux-aarch64-a2-omni-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-omni-fed-4 linux-aarch64-a2-omni-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-omni-fed-8 linux-aarch64-a2-omni-fed-8 linux-aarch64-a2-8 linux-aarch64-a2b4-omni-fed-1 linux-aarch64-a2b4-omni-fed-1 linux-aarch64-a2b4-1 linux-aarch64-a2b4-omni-fed-2 linux-aarch64-a2b4-omni-fed-2 linux-aarch64-a2b4-2 linux-aarch64-a2b4-omni-fed-4 linux-aarch64-a2b4-omni-fed-4 linux-aarch64-a2b4-4 linux-aarch64-a2b4-omni-fed-8 linux-aarch64-a2b4-omni-fed-8 linux-aarch64-a2b4-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl-omni</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl-omni" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-omni-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-omni-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-omni-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-omni-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-omni-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-omni-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-omni-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-omni-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-omni-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-omni-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-omni-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-omni-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-omni-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-omni-fed-1 + linux-aarch64-a2b4-1; scale set: linux-aarch64-a2b4-omni-fed-1"><span class="machine-label">linux-aarch64-a2b4-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-omni-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-omni-fed-2 + linux-aarch64-a2b4-2; scale set: linux-aarch64-a2b4-omni-fed-2"><span class="machine-label">linux-aarch64-a2b4-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-omni-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-omni-fed-4 + linux-aarch64-a2b4-4; scale set: linux-aarch64-a2b4-omni-fed-4"><span class="machine-label">linux-aarch64-a2b4-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-omni-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-omni-fed-8 + linux-aarch64-a2b4-8; scale set: linux-aarch64-a2b4-omni-fed-8"><span class="machine-label">linux-aarch64-a2b4-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-ascend/vllm-ascend-recipes vllm-ascend/vllm-ascend-recipes linux-aarch64-a2b4-0 linux-aarch64-a2b4-0 linux-aarch64-a2b4-recipes-fed-1 linux-aarch64-a2b4-recipes-fed-1 linux-aarch64-a2b4-1 linux-aarch64-a2b4-recipes-fed-2 linux-aarch64-a2b4-recipes-fed-2 linux-aarch64-a2b4-2 linux-aarch64-a2b4-recipes-fed-4 linux-aarch64-a2b4-recipes-fed-4 linux-aarch64-a2b4-4 linux-aarch64-a2b4-recipes-fed-8 linux-aarch64-a2b4-recipes-fed-8 linux-aarch64-a2b4-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-ascend/vllm-ascend-recipes</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-ascend/vllm-ascend-recipes" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a2b4-0" data-npu="on-demand" title="runs-on: linux-aarch64-a2b4-0; scale set: linux-aarch64-a2b4-0"><span class="machine-label">linux-aarch64-a2b4-0</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-recipes-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-recipes-fed-1 + linux-aarch64-a2b4-1; scale set: linux-aarch64-a2b4-recipes-fed-1"><span class="machine-label">linux-aarch64-a2b4-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-recipes-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-recipes-fed-2 + linux-aarch64-a2b4-2; scale set: linux-aarch64-a2b4-recipes-fed-2"><span class="machine-label">linux-aarch64-a2b4-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-recipes-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-recipes-fed-4 + linux-aarch64-a2b4-4; scale set: linux-aarch64-a2b4-recipes-fed-4"><span class="machine-label">linux-aarch64-a2b4-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-recipes-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-recipes-fed-8 + linux-aarch64-a2b4-8; scale set: linux-aarch64-a2b4-recipes-fed-8"><span class="machine-label">linux-aarch64-a2b4-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-project/vllm-ascend vllm-project/vllm-ascend linux-aarch64-a2b1-1 linux-aarch64-a2b1-1 linux-aarch64-a2b1-2 linux-aarch64-a2b1-2 linux-aarch64-a2b1-4 linux-aarch64-a2b1-4 linux-aarch64-a2b1-8 linux-aarch64-a2b1-8 linux-aarch64-a2-fed-1 linux-aarch64-a2-fed-1 linux-aarch64-a2-fed-2 linux-aarch64-a2-fed-2 linux-aarch64-a2-fed-4 linux-aarch64-a2-fed-4 linux-aarch64-a2-fed-8 linux-aarch64-a2-fed-8 linux-aarch64-a2b1-fed-1 linux-aarch64-a2b1-fed-1 linux-aarch64-a2b1-fed-2 linux-aarch64-a2b1-fed-2 linux-aarch64-a2b1-fed-4 linux-aarch64-a2b1-fed-4 linux-aarch64-a2b1-fed-8 linux-aarch64-a2b1-fed-8 linux-aarch64-a2b4-fed-1 linux-aarch64-a2b4-fed-1 linux-aarch64-a2b4-fed-2 linux-aarch64-a2b4-fed-2 linux-aarch64-a2b4-fed-4 linux-aarch64-a2b4-fed-4 linux-aarch64-a2b4-fed-8 linux-aarch64-a2b4-fed-8 linux-aarch64-a2b1b3-fed-1 linux-aarch64-a2b1b3-fed-1 linux-aarch64-a2b1b3-1-hk-001 linux-aarch64-a2-1 linux-aarch64-a2b1b3-fed-2 linux-aarch64-a2b1b3-fed-2 linux-aarch64-a2b1b3-2-hk-001 linux-aarch64-a2-2 linux-aarch64-a2b1b3-fed-4 linux-aarch64-a2b1b3-fed-4 linux-aarch64-a2b1b3-4-hk-001 linux-aarch64-a2-4 linux-aarch64-a2b1b3-fed-8 linux-aarch64-a2b1b3-fed-8 linux-aarch64-a2b1b3-8-hk-001 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-project/vllm-ascend</span>
          <span class="project-count">20 labels</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-project/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2b1-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1-1; scale set: linux-aarch64-a2b1-1"><span class="machine-label">linux-aarch64-a2b1-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1-2; scale set: linux-aarch64-a2b1-2"><span class="machine-label">linux-aarch64-a2b1-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1-4; scale set: linux-aarch64-a2b1-4"><span class="machine-label">linux-aarch64-a2b1-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1-8; scale set: linux-aarch64-a2b1-8"><span class="machine-label">linux-aarch64-a2b1-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fed-1; scale set: linux-aarch64-a2-fed-1"><span class="machine-label">linux-aarch64-a2-fed-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fed-2; scale set: linux-aarch64-a2-fed-2"><span class="machine-label">linux-aarch64-a2-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fed-4; scale set: linux-aarch64-a2-fed-4"><span class="machine-label">linux-aarch64-a2-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fed-8; scale set: linux-aarch64-a2-fed-8"><span class="machine-label">linux-aarch64-a2-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1-fed-1; scale set: linux-aarch64-a2b1-fed-1"><span class="machine-label">linux-aarch64-a2b1-fed-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1-fed-2; scale set: linux-aarch64-a2b1-fed-2"><span class="machine-label">linux-aarch64-a2b1-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1-fed-4; scale set: linux-aarch64-a2b1-fed-4"><span class="machine-label">linux-aarch64-a2b1-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1-fed-8; scale set: linux-aarch64-a2b1-fed-8"><span class="machine-label">linux-aarch64-a2b1-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-fed-1; scale set: linux-aarch64-a2b4-fed-1"><span class="machine-label">linux-aarch64-a2b4-fed-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-fed-2; scale set: linux-aarch64-a2b4-fed-2"><span class="machine-label">linux-aarch64-a2b4-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-fed-4; scale set: linux-aarch64-a2b4-fed-4"><span class="machine-label">linux-aarch64-a2b4-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-fed-8; scale set: linux-aarch64-a2b4-fed-8"><span class="machine-label">linux-aarch64-a2b4-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b3-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b3-fed-1 + linux-aarch64-a2b1b3-1-hk-001 + linux-aarch64-a2-1; scale set: linux-aarch64-a2b1b3-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b3-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b3-fed-2 + linux-aarch64-a2b1b3-2-hk-001 + linux-aarch64-a2-2; scale set: linux-aarch64-a2b1b3-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b3-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b3-fed-4 + linux-aarch64-a2b1b3-4-hk-001 + linux-aarch64-a2-4; scale set: linux-aarch64-a2b1b3-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b3-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b3-fed-8 + linux-aarch64-a2b1b3-8-hk-001 + linux-aarch64-a2-8; scale set: linux-aarch64-a2b1b3-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
  </div>
</div>

<div class="cluster-card" data-name="ascend-hk-001">
  <div class="cluster-card-header">
    <span class="cluster-name">ascend-hk-001</span>
    <span class="cluster-meta">32 projects · 286 labels</span>
  </div>
  <div class="cluster-body">
    <div class="project-row" data-search="Ascend/Ascend-CI Ascend/Ascend-CI linux-aarch64-a2-1 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/Ascend-CI</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/Ascend-CI" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1; scale set: linux-aarch64-a2-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2; scale set: linux-aarch64-a2-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4; scale set: linux-aarch64-a2-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8; scale set: linux-aarch64-a2-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="Ascend/docs Ascend/docs linux-aarch64-a2-1 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-8 linux-aarch64-a2-16 linux-aarch64-a2-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/docs</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/docs" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1; scale set: linux-aarch64-a2-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2; scale set: linux-aarch64-a2-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4; scale set: linux-aarch64-a2-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8; scale set: linux-aarch64-a2-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-16; scale set: linux-aarch64-a2-16"><span class="machine-label">linux-aarch64-a2-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="Ascend/sglang Ascend/sglang linux-aarch64-a2b3-1 linux-aarch64-a2b3-1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/sglang</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2b3-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1; scale set: linux-aarch64-a2b3-1"><span class="machine-label">linux-aarch64-a2b3-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2; scale set: linux-aarch64-a2b3-2"><span class="machine-label">linux-aarch64-a2b3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4; scale set: linux-aarch64-a2b3-4"><span class="machine-label">linux-aarch64-a2b3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8; scale set: linux-aarch64-a2b3-8"><span class="machine-label">linux-aarch64-a2b3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="GanDing/Rlinf GanDing/Rlinf linux-amd64-cpu-4 linux-amd64-cpu-4 linux-aarch64-a2-0 linux-aarch64-a2-0 linux-aarch64-a2-1 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">GanDing/Rlinf</span>
          <span class="project-count">6 labels</span>
        </button>
        <a class="project-link" href="https://github.com/GanDing/Rlinf" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4" data-npu="cpu" title="runs-on: linux-amd64-cpu-4; scale set: linux-amd64-cpu-4"><span class="machine-label">linux-amd64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a2-0" data-npu="on-demand" title="runs-on: linux-aarch64-a2-0; scale set: linux-aarch64-a2-0"><span class="machine-label">linux-aarch64-a2-0</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1; scale set: linux-aarch64-a2-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2; scale set: linux-aarch64-a2-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4; scale set: linux-aarch64-a2-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8; scale set: linux-aarch64-a2-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="UsernameFull/transformers-ci UsernameFull/transformers-ci linux-aarch64-a2-1 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">UsernameFull/transformers-ci</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/UsernameFull/transformers-ci" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1; scale set: linux-aarch64-a2-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2; scale set: linux-aarch64-a2-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4; scale set: linux-aarch64-a2-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8; scale set: linux-aarch64-a2-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="XPU-Forces/mojo_opset XPU-Forces/mojo_opset linux-aarch64-a2-mojo-fed-1 linux-aarch64-a2-mojo-fed-1 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-hk-001 linux-aarch64-a2-mojo-fed-2 linux-aarch64-a2-mojo-fed-2 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-hk-001 linux-aarch64-a2-mojo-fed-4 linux-aarch64-a2-mojo-fed-4 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-hk-001 linux-aarch64-a2-mojo-fed-8 linux-aarch64-a2-mojo-fed-8 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-hk-001">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">XPU-Forces/mojo_opset</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/XPU-Forces/mojo_opset" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-mojo-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-mojo-fed-1 + linux-aarch64-a2b3-1 + linux-aarch64-a2b3-1-hk-001; scale set: linux-aarch64-a2-mojo-fed-1"><span class="machine-label">linux-aarch64-a2b3-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-mojo-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-mojo-fed-2 + linux-aarch64-a2b3-2 + linux-aarch64-a2b3-2-hk-001; scale set: linux-aarch64-a2-mojo-fed-2"><span class="machine-label">linux-aarch64-a2b3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-mojo-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-mojo-fed-4 + linux-aarch64-a2b3-4 + linux-aarch64-a2b3-4-hk-001; scale set: linux-aarch64-a2-mojo-fed-4"><span class="machine-label">linux-aarch64-a2b3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-mojo-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-mojo-fed-8 + linux-aarch64-a2b3-8 + linux-aarch64-a2b3-8-hk-001; scale set: linux-aarch64-a2-mojo-fed-8"><span class="machine-label">linux-aarch64-a2b3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="ascend-gha-runners/sgl-kernel-npu ascend-gha-runners/sgl-kernel-npu linux-aarch64-a2-0 linux-aarch64-a2-0 linux-aarch64-a2-1 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">ascend-gha-runners/sgl-kernel-npu</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/ascend-gha-runners/sgl-kernel-npu" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a2-0" data-npu="on-demand" title="runs-on: linux-aarch64-a2-0; scale set: linux-aarch64-a2-0"><span class="machine-label">linux-aarch64-a2-0</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1; scale set: linux-aarch64-a2-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2; scale set: linux-aarch64-a2-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4; scale set: linux-aarch64-a2-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8; scale set: linux-aarch64-a2-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="ascend-gha-runners/sync-tools ascend-gha-runners/sync-tools linux-amd64-vllm-a2 linux-amd64-vllm-a2 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8 linux-amd64-sglang-a2 linux-amd64-sglang-a2 linux-aarch64-sync-hk001 linux-aarch64-sync-hk001">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">ascend-gha-runners/sync-tools</span>
          <span class="project-count">7 labels</span>
        </button>
        <a class="project-link" href="https://github.com/ascend-gha-runners/sync-tools" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-vllm-a2" data-npu="cpu" title="runs-on: linux-amd64-vllm-a2; scale set: linux-amd64-vllm-a2"><span class="machine-label">linux-amd64-vllm-a2</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1; scale set: linux-aarch64-a2b3-1"><span class="machine-label">linux-aarch64-a2b3-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2; scale set: linux-aarch64-a2b3-2"><span class="machine-label">linux-aarch64-a2b3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4; scale set: linux-aarch64-a2b3-4"><span class="machine-label">linux-aarch64-a2b3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8; scale set: linux-aarch64-a2b3-8"><span class="machine-label">linux-aarch64-a2b3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-sglang-a2" data-npu="cpu" title="runs-on: linux-amd64-sglang-a2; scale set: linux-amd64-sglang-a2"><span class="machine-label">linux-amd64-sglang-a2</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-sync-hk001" data-npu="cpu" title="runs-on: linux-aarch64-sync-hk001; scale set: linux-aarch64-sync-hk001"><span class="machine-label">linux-aarch64-sync-hk001</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="ascend-gha-runners/vllm-ascend ascend-gha-runners/vllm-ascend linux-aarch64-a2-2-hk-001 linux-aarch64-a2-2-hk-001 linux-aarch64-a2b3-test-0 linux-aarch64-a2b3-test-0 linux-aarch64-a2b3-test-1 linux-aarch64-a2b3-test-1 linux-aarch64-a2b3-test-2 linux-aarch64-a2b3-test-2 linux-aarch64-a2b3-test-4 linux-aarch64-a2b3-test-4 linux-aarch64-a2b3-test-8 linux-aarch64-a2b3-test-8 linux-amd64-cpu-test-8-hk linux-amd64-cpu-test-8-hk linux-amd64-cpu-test-16-hk linux-amd64-cpu-test-16-hk linux-amd64-cpu-test-24-hk linux-amd64-cpu-test-24-hk">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">ascend-gha-runners/vllm-ascend</span>
          <span class="project-count">9 labels</span>
        </button>
        <a class="project-link" href="https://github.com/ascend-gha-runners/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-2-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-hk-001; scale set: linux-aarch64-a2-2-hk-001"><span class="machine-label">linux-aarch64-a2-2-hk-001</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a2b3-test-0" data-npu="on-demand" title="runs-on: linux-aarch64-a2b3-test-0; scale set: linux-aarch64-a2b3-test-0"><span class="machine-label">linux-aarch64-a2b3-test-0</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-test-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-test-1; scale set: linux-aarch64-a2b3-test-1"><span class="machine-label">linux-aarch64-a2b3-test-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-test-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-test-2; scale set: linux-aarch64-a2b3-test-2"><span class="machine-label">linux-aarch64-a2b3-test-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-test-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-test-4; scale set: linux-aarch64-a2b3-test-4"><span class="machine-label">linux-aarch64-a2b3-test-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-test-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-test-8; scale set: linux-aarch64-a2b3-test-8"><span class="machine-label">linux-aarch64-a2b3-test-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-test-8-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-test-8-hk; scale set: linux-amd64-cpu-test-8-hk"><span class="machine-label">linux-amd64-cpu-test-8-hk</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-test-16-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-test-16-hk; scale set: linux-amd64-cpu-test-16-hk"><span class="machine-label">linux-amd64-cpu-test-16-hk</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-test-24-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-test-24-hk; scale set: linux-amd64-cpu-test-24-hk"><span class="machine-label">linux-amd64-cpu-test-24-hk</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="fla-org/flash-linear-attention fla-org/flash-linear-attention linux-aarch64-a2-fla-fed-1 linux-aarch64-a2-fla-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-fla-fed-2 linux-aarch64-a2-fla-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-fla-fed-4 linux-aarch64-a2-fla-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-fla-fed-8 linux-aarch64-a2-fla-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">fla-org/flash-linear-attention</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/fla-org/flash-linear-attention" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-fla-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fla-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-fla-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fla-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fla-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-fla-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fla-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fla-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-fla-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fla-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fla-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-fla-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="hiyouga/LlamaFactory hiyouga/LlamaFactory linux-aarch64-a2-llamafactory-fed-1 linux-aarch64-a2-llamafactory-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-llamafactory-fed-2 linux-aarch64-a2-llamafactory-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-llamafactory-fed-4 linux-aarch64-a2-llamafactory-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-llamafactory-fed-8 linux-aarch64-a2-llamafactory-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">hiyouga/LlamaFactory</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/hiyouga/LlamaFactory" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-llamafactory-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-llamafactory-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-llamafactory-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-llamafactory-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-llamafactory-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-llamafactory-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-llamafactory-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-llamafactory-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-llamafactory-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-llamafactory-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-llamafactory-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-llamafactory-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="khalil2ji3mp6/sglang-pri khalil2ji3mp6/sglang-pri linux-amd64-cpu-2 linux-amd64-cpu-2 linux-amd64-cpu-4 linux-amd64-cpu-4 linux-amd64-cpu-8 linux-amd64-cpu-8 linux-aarch64-cpu-2 linux-aarch64-cpu-2">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">khalil2ji3mp6/sglang-pri</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/khalil2ji3mp6/sglang-pri" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-2" data-npu="cpu" title="runs-on: linux-amd64-cpu-2; scale set: linux-amd64-cpu-2"><span class="machine-label">linux-amd64-cpu-2</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4" data-npu="cpu" title="runs-on: linux-amd64-cpu-4; scale set: linux-amd64-cpu-4"><span class="machine-label">linux-amd64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-8" data-npu="cpu" title="runs-on: linux-amd64-cpu-8; scale set: linux-amd64-cpu-8"><span class="machine-label">linux-amd64-cpu-8</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-2" data-npu="cpu" title="runs-on: linux-aarch64-cpu-2; scale set: linux-aarch64-cpu-2"><span class="machine-label">linux-aarch64-cpu-2</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="lan3jin/ascend-ci-smoke lan3jin/ascend-ci-smoke linux-aarch64-a2-smoke-fed-1 linux-aarch64-a2-smoke-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-smoke-fed-2 linux-aarch64-a2-smoke-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-smoke-fed-4 linux-aarch64-a2-smoke-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-smoke-fed-8 linux-aarch64-a2-smoke-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">lan3jin/ascend-ci-smoke</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/lan3jin/ascend-ci-smoke" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-smoke-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-smoke-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-smoke-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-smoke-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-smoke-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-smoke-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-smoke-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-smoke-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-smoke-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-smoke-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-smoke-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-smoke-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="mock-vllm/ai-review-service mock-vllm/ai-review-service linux-amd64-cpu-1-hk linux-amd64-cpu-1-hk linux-amd64-cpu-2-hk linux-amd64-cpu-2-hk linux-amd64-cpu-4-hk linux-amd64-cpu-4-hk">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">mock-vllm/ai-review-service</span>
          <span class="project-count">3 labels</span>
        </button>
        <a class="project-link" href="https://github.com/mock-vllm/ai-review-service" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-1-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-1-hk; scale set: linux-amd64-cpu-1-hk"><span class="machine-label">linux-amd64-cpu-1-hk</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-2-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-2-hk; scale set: linux-amd64-cpu-2-hk"><span class="machine-label">linux-amd64-cpu-2-hk</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-4-hk; scale set: linux-amd64-cpu-4-hk"><span class="machine-label">linux-amd64-cpu-4-hk</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="modelscope/ms-swift modelscope/ms-swift linux-aarch64-a2-swift-fed-1 linux-aarch64-a2-swift-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-swift-fed-2 linux-aarch64-a2-swift-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-swift-fed-4 linux-aarch64-a2-swift-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-swift-fed-8 linux-aarch64-a2-swift-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">modelscope/ms-swift</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/modelscope/ms-swift" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-swift-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-swift-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-swift-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-swift-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-swift-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-swift-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-swift-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-swift-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-swift-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-swift-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-swift-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-swift-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="mooncake-ai-test/mooncake mooncake-ai-test/mooncake linux-aarch64-a2-mooncake-fed-2 linux-aarch64-a2-mooncake-fed-2 linux-aarch64-a2-2- linux-aarch64-a2-mooncake-fed-4 linux-aarch64-a2-mooncake-fed-4 linux-aarch64-a2-4- linux-aarch64-a2-mooncake-fed-8 linux-aarch64-a2-mooncake-fed-8 linux-aarch64-a2-8-">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">mooncake-ai-test/mooncake</span>
          <span class="project-count">3 labels</span>
        </button>
        <a class="project-link" href="https://github.com/mooncake-ai-test/mooncake" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-mooncake-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-mooncake-fed-2 + linux-aarch64-a2-2-; scale set: linux-aarch64-a2-mooncake-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-mooncake-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-mooncake-fed-4 + linux-aarch64-a2-4-; scale set: linux-aarch64-a2-mooncake-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-mooncake-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-mooncake-fed-8 + linux-aarch64-a2-8-; scale set: linux-aarch64-a2-mooncake-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="nv-action/vllm-benchmarks nv-action/vllm-benchmarks linux-aarch64-910b-1 linux-aarch64-910b-1 linux-aarch64-910b-2 linux-aarch64-910b-2 linux-aarch64-910b-4 linux-aarch64-910b-4 linux-aarch64-910b-8 linux-aarch64-910b-8 linux-aarch64-a2b3-0 linux-aarch64-a2b3-0 linux-amd64-cpu-1-hk linux-amd64-cpu-1-hk linux-cpu-1 linux-amd64-cpu-2-hk linux-amd64-cpu-2-hk linux-cpu-2 linux-amd64-cpu-4-hk linux-amd64-cpu-4-hk linux-cpu-4 linux-amd64-cpu-8-hk linux-amd64-cpu-8-hk linux-cpu-8 linux-amd64-cpu-16-hk linux-amd64-cpu-16-hk linux-amd64-cpu-16 linux-cpu-16 linux-amd64-cpu-32-hk linux-amd64-cpu-32-hk linux-arm64-cpu-32-hk linux-arm64-cpu-32-hk linux-aarch64-a2-1-hk-001 linux-aarch64-a2-1-hk-001 linux-aarch64-a2-2-hk-001 linux-aarch64-a2-2-hk-001 linux-aarch64-a2-4-hk-001 linux-aarch64-a2-4-hk-001 linux-aarch64-a2-8-hk-001 linux-aarch64-a2-8-hk-001 linux-aarch64-a2b3-v-half linux-aarch64-a2b3-v-half linux-aarch64-a2b4-1-hk-001 linux-aarch64-a2b4-1-hk-001 linux-aarch64-a2b4-2-hk-001 linux-aarch64-a2b4-2-hk-001 linux-aarch64-a2b4-4-hk-001 linux-aarch64-a2b4-4-hk-001 linux-aarch64-a2b4-8-hk-001 linux-aarch64-a2b4-8-hk-001 linux-aarch64-a2b3-v-quarter linux-aarch64-a2b3-v-quarter linux-aarch64-nightly-a2b3-1 linux-aarch64-nightly-a2b3-1 linux-aarch64-nightly-a2b3-2 linux-aarch64-nightly-a2b3-2 linux-aarch64-nightly-a2b3-4 linux-aarch64-nightly-a2b3-4 linux-aarch64-nightly-a2b3-8 linux-aarch64-nightly-a2b3-8 linux-aarch64-a2-1-vllm-bench-p1 linux-aarch64-a2-1-vllm-bench-p1 linux-aarch64-a2-1 prior=1 linux-aarch64-a2-1-vllm-bench-p2 linux-aarch64-a2-1-vllm-bench-p2 linux-aarch64-a2-1 prior=2 linux-aarch64-a2-1-vllm-bench-p3 linux-aarch64-a2-1-vllm-bench-p3 linux-aarch64-a2-1 prior=3 linux-aarch64-a2-1-vllm-bench-p4 linux-aarch64-a2-1-vllm-bench-p4 linux-aarch64-a2-1 prior=4 linux-aarch64-a2-1-vllm-bench-p5 linux-aarch64-a2-1-vllm-bench-p5 linux-aarch64-a2-1 prior=5 linux-aarch64-a2-1-vllm-bench-p6 linux-aarch64-a2-1-vllm-bench-p6 linux-aarch64-a2-1 prior=6 linux-aarch64-a2-1-vllm-bench-p7 linux-aarch64-a2-1-vllm-bench-p7 linux-aarch64-a2-1 prior=7 linux-aarch64-a2-1-vllm-bench-p8 linux-aarch64-a2-1-vllm-bench-p8 linux-aarch64-a2-1 prior=8 linux-aarch64-a2-1-vllm-bench-p9 linux-aarch64-a2-1-vllm-bench-p9 linux-aarch64-a2-1 prior=9 linux-aarch64-a2-2-vllm-bench-p1 linux-aarch64-a2-2-vllm-bench-p1 linux-aarch64-a2-2 prior=1 linux-aarch64-a2-2-vllm-bench-p2 linux-aarch64-a2-2-vllm-bench-p2 linux-aarch64-a2-2 prior=2 linux-aarch64-a2-2-vllm-bench-p3 linux-aarch64-a2-2-vllm-bench-p3 linux-aarch64-a2-2 prior=3 linux-aarch64-a2-2-vllm-bench-p4 linux-aarch64-a2-2-vllm-bench-p4 linux-aarch64-a2-2 prior=4 linux-aarch64-a2-2-vllm-bench-p5 linux-aarch64-a2-2-vllm-bench-p5 linux-aarch64-a2-2 prior=5 linux-aarch64-a2-2-vllm-bench-p6 linux-aarch64-a2-2-vllm-bench-p6 linux-aarch64-a2-2 prior=6 linux-aarch64-a2-2-vllm-bench-p7 linux-aarch64-a2-2-vllm-bench-p7 linux-aarch64-a2-2 prior=7 linux-aarch64-a2-2-vllm-bench-p8 linux-aarch64-a2-2-vllm-bench-p8 linux-aarch64-a2-2 prior=8 linux-aarch64-a2-2-vllm-bench-p9 linux-aarch64-a2-2-vllm-bench-p9 linux-aarch64-a2-2 prior=9 linux-aarch64-a2-4-vllm-bench-p1 linux-aarch64-a2-4-vllm-bench-p1 linux-aarch64-a2-4 prior=1 linux-aarch64-a2-4-vllm-bench-p2 linux-aarch64-a2-4-vllm-bench-p2 linux-aarch64-a2-4 prior=2 linux-aarch64-a2-4-vllm-bench-p3 linux-aarch64-a2-4-vllm-bench-p3 linux-aarch64-a2-4 prior=3 linux-aarch64-a2-4-vllm-bench-p4 linux-aarch64-a2-4-vllm-bench-p4 linux-aarch64-a2-4 prior=4 linux-aarch64-a2-4-vllm-bench-p5 linux-aarch64-a2-4-vllm-bench-p5 linux-aarch64-a2-4 prior=5 linux-aarch64-a2-4-vllm-bench-p6 linux-aarch64-a2-4-vllm-bench-p6 linux-aarch64-a2-4 prior=6 linux-aarch64-a2-4-vllm-bench-p7 linux-aarch64-a2-4-vllm-bench-p7 linux-aarch64-a2-4 prior=7 linux-aarch64-a2-4-vllm-bench-p8 linux-aarch64-a2-4-vllm-bench-p8 linux-aarch64-a2-4 prior=8 linux-aarch64-a2-4-vllm-bench-p9 linux-aarch64-a2-4-vllm-bench-p9 linux-aarch64-a2-4 prior=9 linux-aarch64-a2-8-vllm-bench-p1 linux-aarch64-a2-8-vllm-bench-p1 linux-aarch64-a2-8 prior=1 linux-aarch64-a2-8-vllm-bench-p2 linux-aarch64-a2-8-vllm-bench-p2 linux-aarch64-a2-8 prior=2 linux-aarch64-a2-8-vllm-bench-p3 linux-aarch64-a2-8-vllm-bench-p3 linux-aarch64-a2-8 prior=3 linux-aarch64-a2-8-vllm-bench-p4 linux-aarch64-a2-8-vllm-bench-p4 linux-aarch64-a2-8 prior=4 linux-aarch64-a2-8-vllm-bench-p5 linux-aarch64-a2-8-vllm-bench-p5 linux-aarch64-a2-8 prior=5 linux-aarch64-a2-8-vllm-bench-p6 linux-aarch64-a2-8-vllm-bench-p6 linux-aarch64-a2-8 prior=6 linux-aarch64-a2-8-vllm-bench-p7 linux-aarch64-a2-8-vllm-bench-p7 linux-aarch64-a2-8 prior=7 linux-aarch64-a2-8-vllm-bench-p8 linux-aarch64-a2-8-vllm-bench-p8 linux-aarch64-a2-8 prior=8 linux-aarch64-a2-8-vllm-bench-p9 linux-aarch64-a2-8-vllm-bench-p9 linux-aarch64-a2-8 prior=9 linux-aarch64-a2-1-vllm-bench-p10 linux-aarch64-a2-1-vllm-bench-p10 linux-aarch64-a2-1 prior=10 linux-aarch64-a2-2-vllm-bench-p10 linux-aarch64-a2-2-vllm-bench-p10 linux-aarch64-a2-2 prior=10 linux-aarch64-a2-4-vllm-bench-p10 linux-aarch64-a2-4-vllm-bench-p10 linux-aarch64-a2-4 prior=10 linux-aarch64-a2-8-vllm-bench-p10 linux-aarch64-a2-8-vllm-bench-p10 linux-aarch64-a2-8 prior=10 linux-aarch64-a2b3-1-vllm-bench-p1 linux-aarch64-a2b3-1-vllm-bench-p1 linux-aarch64-a2b3-1 prior=1 linux-aarch64-a2b3-1-vllm-bench-p2 linux-aarch64-a2b3-1-vllm-bench-p2 linux-aarch64-a2b3-1 prior=2 linux-aarch64-a2b3-1-vllm-bench-p3 linux-aarch64-a2b3-1-vllm-bench-p3 linux-aarch64-a2b3-1 prior=3 linux-aarch64-a2b3-1-vllm-bench-p4 linux-aarch64-a2b3-1-vllm-bench-p4 linux-aarch64-a2b3-1 prior=4 linux-aarch64-a2b3-1-vllm-bench-p5 linux-aarch64-a2b3-1-vllm-bench-p5 linux-aarch64-a2b3-1 prior=5 linux-aarch64-a2b3-1-vllm-bench-p6 linux-aarch64-a2b3-1-vllm-bench-p6 linux-aarch64-a2b3-1 prior=6 linux-aarch64-a2b3-1-vllm-bench-p7 linux-aarch64-a2b3-1-vllm-bench-p7 linux-aarch64-a2b3-1 prior=7 linux-aarch64-a2b3-1-vllm-bench-p8 linux-aarch64-a2b3-1-vllm-bench-p8 linux-aarch64-a2b3-1 prior=8 linux-aarch64-a2b3-1-vllm-bench-p9 linux-aarch64-a2b3-1-vllm-bench-p9 linux-aarch64-a2b3-1 prior=9 linux-aarch64-a2b3-2-vllm-bench-p1 linux-aarch64-a2b3-2-vllm-bench-p1 linux-aarch64-a2b3-2 prior=1 linux-aarch64-a2b3-2-vllm-bench-p2 linux-aarch64-a2b3-2-vllm-bench-p2 linux-aarch64-a2b3-2 prior=2 linux-aarch64-a2b3-2-vllm-bench-p3 linux-aarch64-a2b3-2-vllm-bench-p3 linux-aarch64-a2b3-2 prior=3 linux-aarch64-a2b3-2-vllm-bench-p4 linux-aarch64-a2b3-2-vllm-bench-p4 linux-aarch64-a2b3-2 prior=4 linux-aarch64-a2b3-2-vllm-bench-p5 linux-aarch64-a2b3-2-vllm-bench-p5 linux-aarch64-a2b3-2 prior=5 linux-aarch64-a2b3-2-vllm-bench-p6 linux-aarch64-a2b3-2-vllm-bench-p6 linux-aarch64-a2b3-2 prior=6 linux-aarch64-a2b3-2-vllm-bench-p7 linux-aarch64-a2b3-2-vllm-bench-p7 linux-aarch64-a2b3-2 prior=7 linux-aarch64-a2b3-2-vllm-bench-p8 linux-aarch64-a2b3-2-vllm-bench-p8 linux-aarch64-a2b3-2 prior=8 linux-aarch64-a2b3-2-vllm-bench-p9 linux-aarch64-a2b3-2-vllm-bench-p9 linux-aarch64-a2b3-2 prior=9 linux-aarch64-a2b3-4-vllm-bench-p1 linux-aarch64-a2b3-4-vllm-bench-p1 linux-aarch64-a2b3-4 prior=1 linux-aarch64-a2b3-4-vllm-bench-p2 linux-aarch64-a2b3-4-vllm-bench-p2 linux-aarch64-a2b3-4 prior=2 linux-aarch64-a2b3-4-vllm-bench-p3 linux-aarch64-a2b3-4-vllm-bench-p3 linux-aarch64-a2b3-4 prior=3 linux-aarch64-a2b3-4-vllm-bench-p4 linux-aarch64-a2b3-4-vllm-bench-p4 linux-aarch64-a2b3-4 prior=4 linux-aarch64-a2b3-4-vllm-bench-p5 linux-aarch64-a2b3-4-vllm-bench-p5 linux-aarch64-a2b3-4 prior=5 linux-aarch64-a2b3-4-vllm-bench-p6 linux-aarch64-a2b3-4-vllm-bench-p6 linux-aarch64-a2b3-4 prior=6 linux-aarch64-a2b3-4-vllm-bench-p7 linux-aarch64-a2b3-4-vllm-bench-p7 linux-aarch64-a2b3-4 prior=7 linux-aarch64-a2b3-4-vllm-bench-p8 linux-aarch64-a2b3-4-vllm-bench-p8 linux-aarch64-a2b3-4 prior=8 linux-aarch64-a2b3-4-vllm-bench-p9 linux-aarch64-a2b3-4-vllm-bench-p9 linux-aarch64-a2b3-4 prior=9 linux-aarch64-a2b3-8-vllm-bench-p1 linux-aarch64-a2b3-8-vllm-bench-p1 linux-aarch64-a2b3-8 prior=1 linux-aarch64-a2b3-8-vllm-bench-p2 linux-aarch64-a2b3-8-vllm-bench-p2 linux-aarch64-a2b3-8 prior=2 linux-aarch64-a2b3-8-vllm-bench-p3 linux-aarch64-a2b3-8-vllm-bench-p3 linux-aarch64-a2b3-8 prior=3 linux-aarch64-a2b3-8-vllm-bench-p4 linux-aarch64-a2b3-8-vllm-bench-p4 linux-aarch64-a2b3-8 prior=4 linux-aarch64-a2b3-8-vllm-bench-p5 linux-aarch64-a2b3-8-vllm-bench-p5 linux-aarch64-a2b3-8 prior=5 linux-aarch64-a2b3-8-vllm-bench-p6 linux-aarch64-a2b3-8-vllm-bench-p6 linux-aarch64-a2b3-8 prior=6 linux-aarch64-a2b3-8-vllm-bench-p7 linux-aarch64-a2b3-8-vllm-bench-p7 linux-aarch64-a2b3-8 prior=7 linux-aarch64-a2b3-8-vllm-bench-p8 linux-aarch64-a2b3-8-vllm-bench-p8 linux-aarch64-a2b3-8 prior=8 linux-aarch64-a2b3-8-vllm-bench-p9 linux-aarch64-a2b3-8-vllm-bench-p9 linux-aarch64-a2b3-8 prior=9 linux-aarch64-a2b3-1-vllm-bench-p10 linux-aarch64-a2b3-1-vllm-bench-p10 linux-aarch64-a2b3-1 prior=10 linux-aarch64-a2b3-2-vllm-bench-p10 linux-aarch64-a2b3-2-vllm-bench-p10 linux-aarch64-a2b3-2 prior=10 linux-aarch64-a2b3-4-vllm-bench-p10 linux-aarch64-a2b3-4-vllm-bench-p10 linux-aarch64-a2b3-4 prior=10 linux-aarch64-a2b3-8-vllm-bench-p10 linux-aarch64-a2b3-8-vllm-bench-p10 linux-aarch64-a2b3-8 prior=10">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">nv-action/vllm-benchmarks</span>
          <span class="project-count">106 labels</span>
        </button>
        <a class="project-link" href="https://github.com/nv-action/vllm-benchmarks" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-910b-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-910b-1; scale set: linux-aarch64-910b-1"><span class="machine-label">linux-aarch64-910b-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-910b-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-910b-2; scale set: linux-aarch64-910b-2"><span class="machine-label">linux-aarch64-910b-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-910b-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-910b-4; scale set: linux-aarch64-910b-4"><span class="machine-label">linux-aarch64-910b-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-910b-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-910b-8; scale set: linux-aarch64-910b-8"><span class="machine-label">linux-aarch64-910b-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a2b3-0" data-npu="on-demand" title="runs-on: linux-aarch64-a2b3-0; scale set: linux-aarch64-a2b3-0"><span class="machine-label">linux-aarch64-a2b3-0</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-1-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-1-hk + linux-cpu-1; scale set: linux-amd64-cpu-1-hk"><span class="machine-label">linux-cpu-1</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-2-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-2-hk + linux-cpu-2; scale set: linux-amd64-cpu-2-hk"><span class="machine-label">linux-cpu-2</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-4-hk + linux-cpu-4; scale set: linux-amd64-cpu-4-hk"><span class="machine-label">linux-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-8-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-8-hk + linux-cpu-8; scale set: linux-amd64-cpu-8-hk"><span class="machine-label">linux-cpu-8</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-16-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-16-hk + linux-amd64-cpu-16 + linux-cpu-16; scale set: linux-amd64-cpu-16-hk"><span class="machine-label">linux-cpu-16</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-32-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-32-hk; scale set: linux-amd64-cpu-32-hk"><span class="machine-label">linux-amd64-cpu-32-hk</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-arm64-cpu-32-hk" data-npu="cpu" title="runs-on: linux-arm64-cpu-32-hk; scale set: linux-arm64-cpu-32-hk"><span class="machine-label">linux-arm64-cpu-32-hk</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-hk-001; scale set: linux-aarch64-a2-1-hk-001"><span class="machine-label">linux-aarch64-a2-1-hk-001</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-hk-001; scale set: linux-aarch64-a2-2-hk-001"><span class="machine-label">linux-aarch64-a2-2-hk-001</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-hk-001; scale set: linux-aarch64-a2-4-hk-001"><span class="machine-label">linux-aarch64-a2-4-hk-001</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-hk-001; scale set: linux-aarch64-a2-8-hk-001"><span class="machine-label">linux-aarch64-a2-8-hk-001</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-v-half" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-v-half; scale set: linux-aarch64-a2b3-v-half"><span class="machine-label">linux-aarch64-a2b3-v-half</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-1-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-1-hk-001; scale set: linux-aarch64-a2b4-1-hk-001"><span class="machine-label">linux-aarch64-a2b4-1-hk-001</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-2-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-2-hk-001; scale set: linux-aarch64-a2b4-2-hk-001"><span class="machine-label">linux-aarch64-a2b4-2-hk-001</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-4-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-4-hk-001; scale set: linux-aarch64-a2b4-4-hk-001"><span class="machine-label">linux-aarch64-a2b4-4-hk-001</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-8-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-8-hk-001; scale set: linux-aarch64-a2b4-8-hk-001"><span class="machine-label">linux-aarch64-a2b4-8-hk-001</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-v-quarter" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-v-quarter; scale set: linux-aarch64-a2b3-v-quarter"><span class="machine-label">linux-aarch64-a2b3-v-quarter</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-nightly-a2b3-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-nightly-a2b3-1; scale set: linux-aarch64-nightly-a2b3-1"><span class="machine-label">linux-aarch64-nightly-a2b3-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-nightly-a2b3-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-nightly-a2b3-2; scale set: linux-aarch64-nightly-a2b3-2"><span class="machine-label">linux-aarch64-nightly-a2b3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-nightly-a2b3-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-nightly-a2b3-4; scale set: linux-aarch64-nightly-a2b3-4"><span class="machine-label">linux-aarch64-nightly-a2b3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-nightly-a2b3-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-nightly-a2b3-8; scale set: linux-aarch64-nightly-a2b3-8"><span class="machine-label">linux-aarch64-nightly-a2b3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p1 + linux-aarch64-a2-1 + prior=1; scale set: linux-aarch64-a2-1-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p2 + linux-aarch64-a2-1 + prior=2; scale set: linux-aarch64-a2-1-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p3 + linux-aarch64-a2-1 + prior=3; scale set: linux-aarch64-a2-1-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p4 + linux-aarch64-a2-1 + prior=4; scale set: linux-aarch64-a2-1-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p5 + linux-aarch64-a2-1 + prior=5; scale set: linux-aarch64-a2-1-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p6 + linux-aarch64-a2-1 + prior=6; scale set: linux-aarch64-a2-1-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p7 + linux-aarch64-a2-1 + prior=7; scale set: linux-aarch64-a2-1-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p8 + linux-aarch64-a2-1 + prior=8; scale set: linux-aarch64-a2-1-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p9 + linux-aarch64-a2-1 + prior=9; scale set: linux-aarch64-a2-1-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p1 + linux-aarch64-a2-2 + prior=1; scale set: linux-aarch64-a2-2-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p2 + linux-aarch64-a2-2 + prior=2; scale set: linux-aarch64-a2-2-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p3 + linux-aarch64-a2-2 + prior=3; scale set: linux-aarch64-a2-2-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p4 + linux-aarch64-a2-2 + prior=4; scale set: linux-aarch64-a2-2-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p5 + linux-aarch64-a2-2 + prior=5; scale set: linux-aarch64-a2-2-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p6 + linux-aarch64-a2-2 + prior=6; scale set: linux-aarch64-a2-2-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p7 + linux-aarch64-a2-2 + prior=7; scale set: linux-aarch64-a2-2-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p8 + linux-aarch64-a2-2 + prior=8; scale set: linux-aarch64-a2-2-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p9 + linux-aarch64-a2-2 + prior=9; scale set: linux-aarch64-a2-2-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p1 + linux-aarch64-a2-4 + prior=1; scale set: linux-aarch64-a2-4-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p2 + linux-aarch64-a2-4 + prior=2; scale set: linux-aarch64-a2-4-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p3 + linux-aarch64-a2-4 + prior=3; scale set: linux-aarch64-a2-4-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p4 + linux-aarch64-a2-4 + prior=4; scale set: linux-aarch64-a2-4-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p5 + linux-aarch64-a2-4 + prior=5; scale set: linux-aarch64-a2-4-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p6 + linux-aarch64-a2-4 + prior=6; scale set: linux-aarch64-a2-4-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p7 + linux-aarch64-a2-4 + prior=7; scale set: linux-aarch64-a2-4-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p8 + linux-aarch64-a2-4 + prior=8; scale set: linux-aarch64-a2-4-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p9 + linux-aarch64-a2-4 + prior=9; scale set: linux-aarch64-a2-4-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p1 + linux-aarch64-a2-8 + prior=1; scale set: linux-aarch64-a2-8-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p2 + linux-aarch64-a2-8 + prior=2; scale set: linux-aarch64-a2-8-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p3 + linux-aarch64-a2-8 + prior=3; scale set: linux-aarch64-a2-8-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p4 + linux-aarch64-a2-8 + prior=4; scale set: linux-aarch64-a2-8-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p5 + linux-aarch64-a2-8 + prior=5; scale set: linux-aarch64-a2-8-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p6 + linux-aarch64-a2-8 + prior=6; scale set: linux-aarch64-a2-8-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p7 + linux-aarch64-a2-8 + prior=7; scale set: linux-aarch64-a2-8-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p8 + linux-aarch64-a2-8 + prior=8; scale set: linux-aarch64-a2-8-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p9 + linux-aarch64-a2-8 + prior=9; scale set: linux-aarch64-a2-8-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p10 + linux-aarch64-a2-1 + prior=10; scale set: linux-aarch64-a2-1-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p10 + linux-aarch64-a2-2 + prior=10; scale set: linux-aarch64-a2-2-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p10 + linux-aarch64-a2-4 + prior=10; scale set: linux-aarch64-a2-4-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p10 + linux-aarch64-a2-8 + prior=10; scale set: linux-aarch64-a2-8-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p1 + linux-aarch64-a2b3-1 + prior=1; scale set: linux-aarch64-a2b3-1-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p2 + linux-aarch64-a2b3-1 + prior=2; scale set: linux-aarch64-a2b3-1-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p3 + linux-aarch64-a2b3-1 + prior=3; scale set: linux-aarch64-a2b3-1-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p4 + linux-aarch64-a2b3-1 + prior=4; scale set: linux-aarch64-a2b3-1-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p5 + linux-aarch64-a2b3-1 + prior=5; scale set: linux-aarch64-a2b3-1-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p6 + linux-aarch64-a2b3-1 + prior=6; scale set: linux-aarch64-a2b3-1-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p7 + linux-aarch64-a2b3-1 + prior=7; scale set: linux-aarch64-a2b3-1-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p8 + linux-aarch64-a2b3-1 + prior=8; scale set: linux-aarch64-a2b3-1-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p9 + linux-aarch64-a2b3-1 + prior=9; scale set: linux-aarch64-a2b3-1-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p1 + linux-aarch64-a2b3-2 + prior=1; scale set: linux-aarch64-a2b3-2-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p2 + linux-aarch64-a2b3-2 + prior=2; scale set: linux-aarch64-a2b3-2-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p3 + linux-aarch64-a2b3-2 + prior=3; scale set: linux-aarch64-a2b3-2-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p4 + linux-aarch64-a2b3-2 + prior=4; scale set: linux-aarch64-a2b3-2-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p5 + linux-aarch64-a2b3-2 + prior=5; scale set: linux-aarch64-a2b3-2-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p6 + linux-aarch64-a2b3-2 + prior=6; scale set: linux-aarch64-a2b3-2-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p7 + linux-aarch64-a2b3-2 + prior=7; scale set: linux-aarch64-a2b3-2-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p8 + linux-aarch64-a2b3-2 + prior=8; scale set: linux-aarch64-a2b3-2-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p9 + linux-aarch64-a2b3-2 + prior=9; scale set: linux-aarch64-a2b3-2-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p1 + linux-aarch64-a2b3-4 + prior=1; scale set: linux-aarch64-a2b3-4-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p2 + linux-aarch64-a2b3-4 + prior=2; scale set: linux-aarch64-a2b3-4-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p3 + linux-aarch64-a2b3-4 + prior=3; scale set: linux-aarch64-a2b3-4-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p4 + linux-aarch64-a2b3-4 + prior=4; scale set: linux-aarch64-a2b3-4-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p5 + linux-aarch64-a2b3-4 + prior=5; scale set: linux-aarch64-a2b3-4-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p6 + linux-aarch64-a2b3-4 + prior=6; scale set: linux-aarch64-a2b3-4-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p7 + linux-aarch64-a2b3-4 + prior=7; scale set: linux-aarch64-a2b3-4-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p8 + linux-aarch64-a2b3-4 + prior=8; scale set: linux-aarch64-a2b3-4-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p9 + linux-aarch64-a2b3-4 + prior=9; scale set: linux-aarch64-a2b3-4-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p1 + linux-aarch64-a2b3-8 + prior=1; scale set: linux-aarch64-a2b3-8-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p2 + linux-aarch64-a2b3-8 + prior=2; scale set: linux-aarch64-a2b3-8-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p3 + linux-aarch64-a2b3-8 + prior=3; scale set: linux-aarch64-a2b3-8-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p4 + linux-aarch64-a2b3-8 + prior=4; scale set: linux-aarch64-a2b3-8-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p5 + linux-aarch64-a2b3-8 + prior=5; scale set: linux-aarch64-a2b3-8-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p6 + linux-aarch64-a2b3-8 + prior=6; scale set: linux-aarch64-a2b3-8-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p7 + linux-aarch64-a2b3-8 + prior=7; scale set: linux-aarch64-a2b3-8-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p8 + linux-aarch64-a2b3-8 + prior=8; scale set: linux-aarch64-a2b3-8-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p9 + linux-aarch64-a2b3-8 + prior=9; scale set: linux-aarch64-a2b3-8-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p10 + linux-aarch64-a2b3-1 + prior=10; scale set: linux-aarch64-a2b3-1-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p10 + linux-aarch64-a2b3-2 + prior=10; scale set: linux-aarch64-a2b3-2-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p10 + linux-aarch64-a2b3-4 + prior=10; scale set: linux-aarch64-a2b3-4-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p10 + linux-aarch64-a2b3-8 + prior=10; scale set: linux-aarch64-a2b3-8-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:ascend-gha-runners org:ascend-gha-runners linux-amd64-cpu-2-hk001 linux-amd64-cpu-2 linux-amd64-cpu-2-hk001 linux-aarch64-a2-1-gy001 linux-aarch64-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-gy001 linux-aarch64-a2-1-sz-lab linux-aarch64-a2 linux-aarch64-a2-1 sz-lab linux-aarch64-a2-1-sz-lab linux-aarch64-a2-1-wlcb001 linux-aarch64-a2 linux-aarch64-a2-1 wlcb linux-aarch64-a2-1-wlcb001">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:ascend-gha-runners</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/org:ascend-gha-runners" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-2-hk001" data-npu="cpu" title="runs-on: linux-amd64-cpu-2 + linux-amd64-cpu-2-hk001; scale set: linux-amd64-cpu-2-hk001"><span class="machine-label">linux-amd64-cpu-2</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-gy001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2 + linux-aarch64-a2-1 + linux-aarch64-a2-1-gy001; scale set: linux-aarch64-a2-1-gy001"><span class="machine-label">linux-aarch64-a2</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-sz-lab" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2 + linux-aarch64-a2-1 + sz-lab + linux-aarch64-a2-1-sz-lab; scale set: linux-aarch64-a2-1-sz-lab"><span class="machine-label">sz-lab</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-wlcb001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2 + linux-aarch64-a2-1 + wlcb + linux-aarch64-a2-1-wlcb001; scale set: linux-aarch64-a2-1-wlcb001"><span class="machine-label">wlcb</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:cosdt org:cosdt linux-aarch64-a2-0 linux-aarch64-a2-0 linux-aarch64-a2-1 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-2">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:cosdt</span>
          <span class="project-count">3 labels</span>
        </button>
        <a class="project-link" href="https://github.com/org:cosdt" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a2-0" data-npu="on-demand" title="runs-on: linux-aarch64-a2-0; scale set: linux-aarch64-a2-0"><span class="machine-label">linux-aarch64-a2-0</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1; scale set: linux-aarch64-a2-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2; scale set: linux-aarch64-a2-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="pt-ecosystem/flash-linear-attention-dev pt-ecosystem/flash-linear-attention-dev linux-aarch64-a2-1 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">pt-ecosystem/flash-linear-attention-dev</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/pt-ecosystem/flash-linear-attention-dev" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1; scale set: linux-aarch64-a2-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2; scale set: linux-aarch64-a2-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4; scale set: linux-aarch64-a2-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8; scale set: linux-aarch64-a2-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sgl-kernel-npu sgl-project/sgl-kernel-npu linux-aarch64-a2-0 linux-aarch64-a2-0 linux-aarch64-a2-1 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sgl-kernel-npu</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sgl-kernel-npu" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a2-0" data-npu="on-demand" title="runs-on: linux-aarch64-a2-0; scale set: linux-aarch64-a2-0"><span class="machine-label">linux-aarch64-a2-0</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1; scale set: linux-aarch64-a2-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2; scale set: linux-aarch64-a2-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4; scale set: linux-aarch64-a2-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8; scale set: linux-aarch64-a2-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sglang sgl-project/sglang linux-aarch64-a2-1 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sglang</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1; scale set: linux-aarch64-a2-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2; scale set: linux-aarch64-a2-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4; scale set: linux-aarch64-a2-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8; scale set: linux-aarch64-a2-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sglang-omni sgl-project/sglang-omni linux-aarch64-a2-sglang-omni-fed-1 linux-aarch64-a2-sglang-omni-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-sglang-omni-fed-2 linux-aarch64-a2-sglang-omni-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-sglang-omni-fed-4 linux-aarch64-a2-sglang-omni-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-sglang-omni-fed-8 linux-aarch64-a2-sglang-omni-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sglang-omni</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sglang-omni" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-sglang-omni-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-sglang-omni-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-sglang-omni-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-sglang-omni-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-sglang-omni-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-sglang-omni-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-sglang-omni-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-sglang-omni-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-sglang-omni-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-sglang-omni-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-sglang-omni-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-sglang-omni-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="triton-lang/triton-ascend triton-lang/triton-ascend linux-amd64-cpu-2-hk linux-amd64-cpu-2-hk linux-amd64-cpu-4-hk linux-amd64-cpu-4-hk linux-amd64-cpu-8-hk linux-amd64-cpu-8-hk linux-amd64-cpu-16-hk linux-amd64-cpu-16-hk">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">triton-lang/triton-ascend</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/triton-lang/triton-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-2-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-2-hk; scale set: linux-amd64-cpu-2-hk"><span class="machine-label">linux-amd64-cpu-2-hk</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-4-hk; scale set: linux-amd64-cpu-4-hk"><span class="machine-label">linux-amd64-cpu-4-hk</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-8-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-8-hk; scale set: linux-amd64-cpu-8-hk"><span class="machine-label">linux-amd64-cpu-8-hk</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-16-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-16-hk; scale set: linux-amd64-cpu-16-hk"><span class="machine-label">linux-amd64-cpu-16-hk</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/uni-agent verl-project/uni-agent linux-aarch64-a2-0 linux-aarch64-a2-0 linux-aarch64-a2-uni-agent-fed-1 linux-aarch64-a2-uni-agent-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-uni-agent-fed-2 linux-aarch64-a2-uni-agent-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-uni-agent-fed-4 linux-aarch64-a2-uni-agent-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-uni-agent-fed-8 linux-aarch64-a2-uni-agent-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/uni-agent</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/uni-agent" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a2-0" data-npu="on-demand" title="runs-on: linux-aarch64-a2-0; scale set: linux-aarch64-a2-0"><span class="machine-label">linux-aarch64-a2-0</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a2-uni-agent-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-uni-agent-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-uni-agent-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-uni-agent-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-uni-agent-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-uni-agent-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-uni-agent-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-uni-agent-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-uni-agent-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-uni-agent-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-uni-agent-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-uni-agent-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl verl-project/verl linux-aarch64-a2-1 linux-aarch64-a2-1 linux-aarch64-a2-2 linux-aarch64-a2-2 linux-aarch64-a2-4 linux-aarch64-a2-4 linux-aarch64-a2-8 linux-aarch64-a2-8 linux-aarch64-a2-test-8 linux-aarch64-a2-test-8 linux-aarch64-a2-verl-fed-1 linux-aarch64-a2-verl-fed-1 linux-aarch64-a2-verl-fed-2 linux-aarch64-a2-verl-fed-2 linux-aarch64-a2-verl-fed-4 linux-aarch64-a2-verl-fed-4 linux-aarch64-a2-verl-fed-8 linux-aarch64-a2-verl-fed-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl</span>
          <span class="project-count">9 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1; scale set: linux-aarch64-a2-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2; scale set: linux-aarch64-a2-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4; scale set: linux-aarch64-a2-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8; scale set: linux-aarch64-a2-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-test-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-test-8; scale set: linux-aarch64-a2-test-8"><span class="machine-label">linux-aarch64-a2-test-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-verl-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-fed-1; scale set: linux-aarch64-a2-verl-fed-1"><span class="machine-label">linux-aarch64-a2-verl-fed-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-verl-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-fed-2; scale set: linux-aarch64-a2-verl-fed-2"><span class="machine-label">linux-aarch64-a2-verl-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-verl-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-fed-4; scale set: linux-aarch64-a2-verl-fed-4"><span class="machine-label">linux-aarch64-a2-verl-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-verl-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-fed-8; scale set: linux-aarch64-a2-verl-fed-8"><span class="machine-label">linux-aarch64-a2-verl-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl-SpeCo verl-project/verl-SpeCo linux-aarch64-a2-verl-speco-fed-1 linux-aarch64-a2-verl-speco-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-verl-speco-fed-2 linux-aarch64-a2-verl-speco-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-verl-speco-fed-4 linux-aarch64-a2-verl-speco-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-verl-speco-fed-8 linux-aarch64-a2-verl-speco-fed-8 linux-aarch64-a2-8 linux-aarch64-a2b3-verl-speco-fed-1 linux-aarch64-a2b3-verl-speco-fed-1 linux-aarch64-a2b3-1 linux-aarch64-a2b3-verl-speco-fed-2 linux-aarch64-a2b3-verl-speco-fed-2 linux-aarch64-a2b3-2 linux-aarch64-a2b3-verl-speco-fed-4 linux-aarch64-a2b3-verl-speco-fed-4 linux-aarch64-a2b3-4 linux-aarch64-a2b3-verl-speco-fed-8 linux-aarch64-a2b3-verl-speco-fed-8 linux-aarch64-a2b3-8 linux-aarch64-a2b1b2b3-verl-speco-fed-1 linux-aarch64-a2b1b2b3-verl-speco-fed-1 linux-aarch64-a2b1b2b3-1 linux-aarch64-a2b1b2b3-verl-speco-fed-2 linux-aarch64-a2b1b2b3-verl-speco-fed-2 linux-aarch64-a2b1b2b3-2 linux-aarch64-a2b1b2b3-verl-speco-fed-4 linux-aarch64-a2b1b2b3-verl-speco-fed-4 linux-aarch64-a2b1b2b3-4 linux-aarch64-a2b1b2b3-verl-speco-fed-8 linux-aarch64-a2b1b2b3-verl-speco-fed-8 linux-aarch64-a2b1b2b3-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl-SpeCo</span>
          <span class="project-count">12 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl-SpeCo" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-verl-speco-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-speco-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-verl-speco-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-verl-speco-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-speco-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-verl-speco-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-verl-speco-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-speco-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-verl-speco-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-verl-speco-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-speco-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-verl-speco-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-verl-speco-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-verl-speco-fed-1 + linux-aarch64-a2b3-1; scale set: linux-aarch64-a2b3-verl-speco-fed-1"><span class="machine-label">linux-aarch64-a2b3-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-verl-speco-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-verl-speco-fed-2 + linux-aarch64-a2b3-2; scale set: linux-aarch64-a2b3-verl-speco-fed-2"><span class="machine-label">linux-aarch64-a2b3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-verl-speco-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-verl-speco-fed-4 + linux-aarch64-a2b3-4; scale set: linux-aarch64-a2b3-verl-speco-fed-4"><span class="machine-label">linux-aarch64-a2b3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-verl-speco-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-verl-speco-fed-8 + linux-aarch64-a2b3-8; scale set: linux-aarch64-a2b3-verl-speco-fed-8"><span class="machine-label">linux-aarch64-a2b3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b2b3-verl-speco-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b2b3-verl-speco-fed-1 + linux-aarch64-a2b1b2b3-1; scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-1"><span class="machine-label">linux-aarch64-a2b1b2b3-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b2b3-verl-speco-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b2b3-verl-speco-fed-2 + linux-aarch64-a2b1b2b3-2; scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-2"><span class="machine-label">linux-aarch64-a2b1b2b3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b2b3-verl-speco-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b2b3-verl-speco-fed-4 + linux-aarch64-a2b1b2b3-4; scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-4"><span class="machine-label">linux-aarch64-a2b1b2b3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b2b3-verl-speco-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b2b3-verl-speco-fed-8 + linux-aarch64-a2b1b2b3-8; scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-8"><span class="machine-label">linux-aarch64-a2b1b2b3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl-omni verl-project/verl-omni linux-aarch64-a2-omni-fed-1 linux-aarch64-a2-omni-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-omni-fed-2 linux-aarch64-a2-omni-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-omni-fed-4 linux-aarch64-a2-omni-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-omni-fed-8 linux-aarch64-a2-omni-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl-omni</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl-omni" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-omni-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-omni-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-omni-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-omni-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-omni-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-omni-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-omni-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-omni-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-omni-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-omni-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-omni-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-omni-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-ascend-ci-dev/vllm-ascend vllm-ascend-ci-dev/vllm-ascend linux-aarch64-a2-2 linux-aarch64-a2-2">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-ascend-ci-dev/vllm-ascend</span>
          <span class="project-count">1 label</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-ascend-ci-dev/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2; scale set: linux-aarch64-a2-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-ascend/main2main-automator vllm-ascend/main2main-automator linux-aarch64-a2b3-8 linux-aarch64-a2b3-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-ascend/main2main-automator</span>
          <span class="project-count">1 label</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-ascend/main2main-automator" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2b3-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8; scale set: linux-aarch64-a2b3-8"><span class="machine-label">linux-aarch64-a2b3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-ascend/vllm-ascend-kimi-k3 vllm-ascend/vllm-ascend-kimi-k3 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1 linux-amd64-cpu-2-hk linux-amd64-cpu-2-hk linux-amd64-cpu-8-hk linux-amd64-cpu-8-hk">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-ascend/vllm-ascend-kimi-k3</span>
          <span class="project-count">3 labels</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-ascend/vllm-ascend-kimi-k3" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2b3-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1; scale set: linux-aarch64-a2b3-1"><span class="machine-label">linux-aarch64-a2b3-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-2-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-2-hk; scale set: linux-amd64-cpu-2-hk"><span class="machine-label">linux-amd64-cpu-2-hk</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-8-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-8-hk; scale set: linux-amd64-cpu-8-hk"><span class="machine-label">linux-amd64-cpu-8-hk</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-project/vllm-ascend vllm-project/vllm-ascend linux-aarch64-910b-1 linux-aarch64-910b-1 linux-aarch64-910b-2 linux-aarch64-910b-2 linux-aarch64-910b-4 linux-aarch64-910b-4 linux-aarch64-910b-8 linux-aarch64-910b-8 linux-aarch64-a2b3-0 linux-aarch64-a2b3-0 linux-amd64-cpu-1-hk linux-amd64-cpu-1-hk linux-cpu-1 linux-amd64-cpu-2-hk linux-amd64-cpu-2-hk linux-cpu-2 linux-amd64-cpu-4-hk linux-amd64-cpu-4-hk linux-cpu-4 linux-amd64-cpu-8-hk linux-amd64-cpu-8-hk linux-cpu-8 linux-amd64-cpu-16-hk linux-amd64-cpu-16-hk linux-amd64-cpu-16 linux-cpu-16 linux-amd64-cpu-32-hk linux-amd64-cpu-32-hk linux-arm64-cpu-32-hk linux-arm64-cpu-32-hk linux-aarch64-a2-fed-1 linux-aarch64-a2-fed-1 linux-aarch64-a2-fed-2 linux-aarch64-a2-fed-2 linux-aarch64-a2-fed-4 linux-aarch64-a2-fed-4 linux-aarch64-a2-fed-8 linux-aarch64-a2-fed-8 linux-aarch64-a2b3-fed-1 linux-aarch64-a2b3-fed-1 linux-aarch64-a2b3-1 linux-aarch64-a2b3-fed-2 linux-aarch64-a2b3-fed-2 linux-aarch64-a2b3-2 linux-aarch64-a2b3-fed-4 linux-aarch64-a2b3-fed-4 linux-aarch64-a2b3-4 linux-aarch64-a2b3-fed-8 linux-aarch64-a2b3-fed-8 linux-aarch64-a2b3-8 linux-aarch64-a2-1-hk-001 linux-aarch64-a2-1-hk-001 linux-aarch64-a2-2-hk-001 linux-aarch64-a2-2-hk-001 linux-aarch64-a2-4-hk-001 linux-aarch64-a2-4-hk-001 linux-aarch64-a2-8-hk-001 linux-aarch64-a2-8-hk-001 linux-aarch64-a2b3-loop-1 linux-aarch64-a2b3-loop-1 linux-aarch64-a2b3-loop-8 linux-aarch64-a2b3-loop-8 linux-aarch64-a2b1b3-fed-1 linux-aarch64-a2b1b3-fed-1 linux-aarch64-a2b1b3-1-hk-001 linux-aarch64-a2-1 linux-aarch64-a2b1b3-fed-2 linux-aarch64-a2b1b3-fed-2 linux-aarch64-a2b1b3-2-hk-001 linux-aarch64-a2-2 linux-aarch64-a2b1b3-fed-4 linux-aarch64-a2b1b3-fed-4 linux-aarch64-a2b1b3-4-hk-001 linux-aarch64-a2-4 linux-aarch64-a2b1b3-fed-8 linux-aarch64-a2b1b3-fed-8 linux-aarch64-a2b1b3-8-hk-001 linux-aarch64-a2-8 linux-aarch64-a2b1-1-hk-001 linux-aarch64-a2b1-1-hk-001 linux-aarch64-a2b1-2-hk-001 linux-aarch64-a2b1-2-hk-001 linux-aarch64-a2b1-4-hk-001 linux-aarch64-a2b1-4-hk-001 linux-aarch64-a2b1-8-hk-001 linux-aarch64-a2b1-8-hk-001 linux-aarch64-a2b4-1-hk-001 linux-aarch64-a2b4-1-hk-001 linux-aarch64-a2b4-2-hk-001 linux-aarch64-a2b4-2-hk-001 linux-aarch64-a2b4-4-hk-001 linux-aarch64-a2b4-4-hk-001 linux-aarch64-a2b4-8-hk-001 linux-aarch64-a2b4-8-hk-001 linux-aarch64-a2b3-nightly-fed-1 linux-aarch64-a2b3-nightly-fed-1 linux-aarch64-a2b3-nightly-fed-2 linux-aarch64-a2b3-nightly-fed-2 linux-aarch64-a2b3-nightly-fed-4 linux-aarch64-a2b3-nightly-fed-4 linux-aarch64-a2b3-nightly-fed-8 linux-aarch64-a2b3-nightly-fed-8 linux-aarch64-a2b1b3-test-8-hk-001 linux-aarch64-a2b1b3-test-8-hk-001">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-project/vllm-ascend</span>
          <span class="project-count">43 labels</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-project/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-910b-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-910b-1; scale set: linux-aarch64-910b-1"><span class="machine-label">linux-aarch64-910b-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-910b-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-910b-2; scale set: linux-aarch64-910b-2"><span class="machine-label">linux-aarch64-910b-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-910b-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-910b-4; scale set: linux-aarch64-910b-4"><span class="machine-label">linux-aarch64-910b-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-910b-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-910b-8; scale set: linux-aarch64-910b-8"><span class="machine-label">linux-aarch64-910b-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a2b3-0" data-npu="on-demand" title="runs-on: linux-aarch64-a2b3-0; scale set: linux-aarch64-a2b3-0"><span class="machine-label">linux-aarch64-a2b3-0</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-1-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-1-hk + linux-cpu-1; scale set: linux-amd64-cpu-1-hk"><span class="machine-label">linux-cpu-1</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-2-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-2-hk + linux-cpu-2; scale set: linux-amd64-cpu-2-hk"><span class="machine-label">linux-cpu-2</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-4-hk + linux-cpu-4; scale set: linux-amd64-cpu-4-hk"><span class="machine-label">linux-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-8-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-8-hk + linux-cpu-8; scale set: linux-amd64-cpu-8-hk"><span class="machine-label">linux-cpu-8</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-16-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-16-hk + linux-amd64-cpu-16 + linux-cpu-16; scale set: linux-amd64-cpu-16-hk"><span class="machine-label">linux-cpu-16</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-32-hk" data-npu="cpu" title="runs-on: linux-amd64-cpu-32-hk; scale set: linux-amd64-cpu-32-hk"><span class="machine-label">linux-amd64-cpu-32-hk</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-arm64-cpu-32-hk" data-npu="cpu" title="runs-on: linux-arm64-cpu-32-hk; scale set: linux-arm64-cpu-32-hk"><span class="machine-label">linux-arm64-cpu-32-hk</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fed-1; scale set: linux-aarch64-a2-fed-1"><span class="machine-label">linux-aarch64-a2-fed-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fed-2; scale set: linux-aarch64-a2-fed-2"><span class="machine-label">linux-aarch64-a2-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fed-4; scale set: linux-aarch64-a2-fed-4"><span class="machine-label">linux-aarch64-a2-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fed-8; scale set: linux-aarch64-a2-fed-8"><span class="machine-label">linux-aarch64-a2-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-fed-1 + linux-aarch64-a2b3-1; scale set: linux-aarch64-a2b3-fed-1"><span class="machine-label">linux-aarch64-a2b3-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-fed-2 + linux-aarch64-a2b3-2; scale set: linux-aarch64-a2b3-fed-2"><span class="machine-label">linux-aarch64-a2b3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-fed-4 + linux-aarch64-a2b3-4; scale set: linux-aarch64-a2b3-fed-4"><span class="machine-label">linux-aarch64-a2b3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-fed-8 + linux-aarch64-a2b3-8; scale set: linux-aarch64-a2b3-fed-8"><span class="machine-label">linux-aarch64-a2b3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-hk-001; scale set: linux-aarch64-a2-1-hk-001"><span class="machine-label">linux-aarch64-a2-1-hk-001</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-hk-001; scale set: linux-aarch64-a2-2-hk-001"><span class="machine-label">linux-aarch64-a2-2-hk-001</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-hk-001; scale set: linux-aarch64-a2-4-hk-001"><span class="machine-label">linux-aarch64-a2-4-hk-001</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-hk-001; scale set: linux-aarch64-a2-8-hk-001"><span class="machine-label">linux-aarch64-a2-8-hk-001</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-loop-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-loop-1; scale set: linux-aarch64-a2b3-loop-1"><span class="machine-label">linux-aarch64-a2b3-loop-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-loop-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-loop-8; scale set: linux-aarch64-a2b3-loop-8"><span class="machine-label">linux-aarch64-a2b3-loop-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b3-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b3-fed-1 + linux-aarch64-a2b1b3-1-hk-001 + linux-aarch64-a2-1; scale set: linux-aarch64-a2b1b3-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b3-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b3-fed-2 + linux-aarch64-a2b1b3-2-hk-001 + linux-aarch64-a2-2; scale set: linux-aarch64-a2b1b3-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b3-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b3-fed-4 + linux-aarch64-a2b1b3-4-hk-001 + linux-aarch64-a2-4; scale set: linux-aarch64-a2b1b3-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b3-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b3-fed-8 + linux-aarch64-a2b1b3-8-hk-001 + linux-aarch64-a2-8; scale set: linux-aarch64-a2b1b3-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1-1-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1-1-hk-001; scale set: linux-aarch64-a2b1-1-hk-001"><span class="machine-label">linux-aarch64-a2b1-1-hk-001</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1-2-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1-2-hk-001; scale set: linux-aarch64-a2b1-2-hk-001"><span class="machine-label">linux-aarch64-a2b1-2-hk-001</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1-4-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1-4-hk-001; scale set: linux-aarch64-a2b1-4-hk-001"><span class="machine-label">linux-aarch64-a2b1-4-hk-001</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1-8-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1-8-hk-001; scale set: linux-aarch64-a2b1-8-hk-001"><span class="machine-label">linux-aarch64-a2b1-8-hk-001</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-1-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-1-hk-001; scale set: linux-aarch64-a2b4-1-hk-001"><span class="machine-label">linux-aarch64-a2b4-1-hk-001</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-2-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-2-hk-001; scale set: linux-aarch64-a2b4-2-hk-001"><span class="machine-label">linux-aarch64-a2b4-2-hk-001</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-4-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-4-hk-001; scale set: linux-aarch64-a2b4-4-hk-001"><span class="machine-label">linux-aarch64-a2b4-4-hk-001</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-8-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-8-hk-001; scale set: linux-aarch64-a2b4-8-hk-001"><span class="machine-label">linux-aarch64-a2b4-8-hk-001</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-nightly-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-nightly-fed-1; scale set: linux-aarch64-a2b3-nightly-fed-1"><span class="machine-label">linux-aarch64-a2b3-nightly-fed-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-nightly-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-nightly-fed-2; scale set: linux-aarch64-a2b3-nightly-fed-2"><span class="machine-label">linux-aarch64-a2b3-nightly-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-nightly-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-nightly-fed-4; scale set: linux-aarch64-a2b3-nightly-fed-4"><span class="machine-label">linux-aarch64-a2b3-nightly-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-nightly-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-nightly-fed-8; scale set: linux-aarch64-a2b3-nightly-fed-8"><span class="machine-label">linux-aarch64-a2b3-nightly-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b3-test-8-hk-001" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b3-test-8-hk-001; scale set: linux-aarch64-a2b1b3-test-8-hk-001"><span class="machine-label">linux-aarch64-a2b1b3-test-8-hk-001</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
  </div>
</div>

<div class="cluster-card" data-name="openmerlin-guiyang-004">
  <div class="cluster-card-header">
    <span class="cluster-name">openmerlin-guiyang-004</span>
    <span class="cluster-meta">8 projects · 59 labels</span>
  </div>
  <div class="cluster-body">
    <div class="project-row" data-search="Ascend/sglang Ascend/sglang linux-amd64-cpu-2 linux-amd64-cpu-2 linux-amd64-cpu-4 linux-amd64-cpu-4 linux-amd64-cpu-8 linux-amd64-cpu-8 linux-aarch64-a3-ascend-sglang-fed-2 linux-aarch64-a3-ascend-sglang-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-2- linux-aarch64-a3-ascend-sglang-fed-4 linux-aarch64-a3-ascend-sglang-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-4- linux-aarch64-a3-ascend-sglang-fed-8 linux-aarch64-a3-ascend-sglang-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-8- linux-aarch64-a3-ascend-sglang-fed-16 linux-aarch64-a3-ascend-sglang-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-16- linux-aarch64-a3-800t-ascend-sglang-feds-2 linux-aarch64-a3-800t-ascend-sglang-feds-2 linux-aarch64-a3-800t-ascend-sglang-fed-2 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-ascend-sglang-feds-4 linux-aarch64-a3-800t-ascend-sglang-feds-4 linux-aarch64-a3-800t-ascend-sglang-fed-4 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-ascend-sglang-feds-8 linux-aarch64-a3-800t-ascend-sglang-feds-8 linux-aarch64-a3-800t-ascend-sglang-fed-8 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-ascend-sglang-feds-16 linux-aarch64-a3-800t-ascend-sglang-feds-16 linux-aarch64-a3-800t-ascend-sglang-fed-16 linux-aarch64-a3-800t-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/sglang</span>
          <span class="project-count">11 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-2" data-npu="cpu" title="runs-on: linux-amd64-cpu-2; scale set: linux-amd64-cpu-2"><span class="machine-label">linux-amd64-cpu-2</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4" data-npu="cpu" title="runs-on: linux-amd64-cpu-4; scale set: linux-amd64-cpu-4"><span class="machine-label">linux-amd64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-8" data-npu="cpu" title="runs-on: linux-amd64-cpu-8; scale set: linux-amd64-cpu-8"><span class="machine-label">linux-amd64-cpu-8</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-2 + linux-aarch64-a3-2 + linux-aarch64-a3-2-; scale set: linux-aarch64-a3-ascend-sglang-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-4 + linux-aarch64-a3-4 + linux-aarch64-a3-4-; scale set: linux-aarch64-a3-ascend-sglang-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-8 + linux-aarch64-a3-8 + linux-aarch64-a3-8-; scale set: linux-aarch64-a3-ascend-sglang-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-16 + linux-aarch64-a3-16 + linux-aarch64-a3-16-; scale set: linux-aarch64-a3-ascend-sglang-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-ascend-sglang-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-ascend-sglang-feds-2 + linux-aarch64-a3-800t-ascend-sglang-fed-2 + linux-aarch64-a3-800t-2; scale set: linux-aarch64-a3-800t-ascend-sglang-feds-2"><span class="machine-label">linux-aarch64-a3-800t-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-ascend-sglang-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-ascend-sglang-feds-4 + linux-aarch64-a3-800t-ascend-sglang-fed-4 + linux-aarch64-a3-800t-4; scale set: linux-aarch64-a3-800t-ascend-sglang-feds-4"><span class="machine-label">linux-aarch64-a3-800t-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-ascend-sglang-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-ascend-sglang-feds-8 + linux-aarch64-a3-800t-ascend-sglang-fed-8 + linux-aarch64-a3-800t-8; scale set: linux-aarch64-a3-800t-ascend-sglang-feds-8"><span class="machine-label">linux-aarch64-a3-800t-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-ascend-sglang-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-ascend-sglang-feds-16 + linux-aarch64-a3-800t-ascend-sglang-fed-16 + linux-aarch64-a3-800t-16; scale set: linux-aarch64-a3-800t-ascend-sglang-feds-16"><span class="machine-label">linux-aarch64-a3-800t-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="ascend-gha-runners/sgl-kernel-npu ascend-gha-runners/sgl-kernel-npu linux-aarch64-a3-2 linux-aarch64-a3-2 a3-752t linux-aarch64-a3-4 linux-aarch64-a3-4 a3-752t linux-aarch64-a3-8 linux-aarch64-a3-8 a3-752t linux-aarch64-a3-16 linux-aarch64-a3-16 a3-752t">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">ascend-gha-runners/sgl-kernel-npu</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/ascend-gha-runners/sgl-kernel-npu" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2 + a3-752t; scale set: linux-aarch64-a3-2"><span class="machine-label">a3-752t</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4 + a3-752t; scale set: linux-aarch64-a3-4"><span class="machine-label">a3-752t</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-8 + a3-752t; scale set: linux-aarch64-a3-8"><span class="machine-label">a3-752t</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-16 + a3-752t; scale set: linux-aarch64-a3-16"><span class="machine-label">a3-752t</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="khalil2ji3mp6/sglang-pri khalil2ji3mp6/sglang-pri linux-aarch64-a3-sglang-pri-fed-2 linux-aarch64-a3-sglang-pri-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-sglang-pri-fed-4 linux-aarch64-a3-sglang-pri-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-sglang-pri-fed-8 linux-aarch64-a3-sglang-pri-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-sglang-pri-fed-16 linux-aarch64-a3-sglang-pri-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-800t-sglang-pri-feds-2 linux-aarch64-a3-800t-sglang-pri-feds-2 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-sglang-pri-feds-4 linux-aarch64-a3-800t-sglang-pri-feds-4 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-sglang-pri-feds-8 linux-aarch64-a3-800t-sglang-pri-feds-8 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-sglang-pri-feds-16 linux-aarch64-a3-800t-sglang-pri-feds-16 linux-aarch64-a3-800t-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">khalil2ji3mp6/sglang-pri</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/khalil2ji3mp6/sglang-pri" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-2 + linux-aarch64-a3-2; scale set: linux-aarch64-a3-sglang-pri-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-4 + linux-aarch64-a3-4; scale set: linux-aarch64-a3-sglang-pri-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-8 + linux-aarch64-a3-8; scale set: linux-aarch64-a3-sglang-pri-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-16 + linux-aarch64-a3-16; scale set: linux-aarch64-a3-sglang-pri-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sglang-pri-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sglang-pri-feds-2 + linux-aarch64-a3-800t-2; scale set: linux-aarch64-a3-800t-sglang-pri-feds-2"><span class="machine-label">linux-aarch64-a3-800t-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sglang-pri-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sglang-pri-feds-4 + linux-aarch64-a3-800t-4; scale set: linux-aarch64-a3-800t-sglang-pri-feds-4"><span class="machine-label">linux-aarch64-a3-800t-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sglang-pri-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sglang-pri-feds-8 + linux-aarch64-a3-800t-8; scale set: linux-aarch64-a3-800t-sglang-pri-feds-8"><span class="machine-label">linux-aarch64-a3-800t-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sglang-pri-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sglang-pri-feds-16 + linux-aarch64-a3-800t-16; scale set: linux-aarch64-a3-800t-sglang-pri-feds-16"><span class="machine-label">linux-aarch64-a3-800t-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="mooncake-ai-test/mooncake mooncake-ai-test/mooncake linux-aarch64-a3-0-gy004 linux-aarch64-a3-0 linux-aarch64-a3-2-gy004 linux-aarch64-a3-2 linux-aarch64-a3-4-gy004 linux-aarch64-a3-4 linux-aarch64-a3-8-gy004 linux-aarch64-a3-8 linux-aarch64-a3-16-gy004 linux-aarch64-a3-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">mooncake-ai-test/mooncake</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/mooncake-ai-test/mooncake" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a3-0-gy004" data-npu="on-demand" title="runs-on: linux-aarch64-a3-0; scale set: linux-aarch64-a3-0-gy004"><span class="machine-label">linux-aarch64-a3-0</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-gy004" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2; scale set: linux-aarch64-a3-2-gy004"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-gy004" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4; scale set: linux-aarch64-a3-4-gy004"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-8-gy004" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-8; scale set: linux-aarch64-a3-8-gy004"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-16-gy004" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-16; scale set: linux-aarch64-a3-16-gy004"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:ascend-gha-runners org:ascend-gha-runners linux-amd64-cpu-4-gy004 linux-amd64-cpu-4 linux-amd64-cpu-4-gy004 linux-aarch64-a3-2-gy004 linux-aarch64-a3 linux-aarch64-a3-2 linux-aarch64-a3-2-gy004">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:ascend-gha-runners</span>
          <span class="project-count">2 labels</span>
        </button>
        <a class="project-link" href="https://github.com/org:ascend-gha-runners" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-gy004" data-npu="cpu" title="runs-on: linux-amd64-cpu-4 + linux-amd64-cpu-4-gy004; scale set: linux-amd64-cpu-4-gy004"><span class="machine-label">linux-amd64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-gy004" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3 + linux-aarch64-a3-2 + linux-aarch64-a3-2-gy004; scale set: linux-aarch64-a3-2-gy004"><span class="machine-label">linux-aarch64-a3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sgl-kernel-npu sgl-project/sgl-kernel-npu linux-aarch64-a3-sgl-kernel-fed-2 linux-aarch64-a3-sgl-kernel-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-2- linux-aarch64-a3-sgl-kernel-fed-4 linux-aarch64-a3-sgl-kernel-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-4- linux-aarch64-a3-sgl-kernel-fed-8 linux-aarch64-a3-sgl-kernel-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-8- linux-aarch64-a3-sgl-kernel-fed-16 linux-aarch64-a3-sgl-kernel-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-16- linux-aarch64-a3-800t-sgl-kernel-feds-2 linux-aarch64-a3-800t-sgl-kernel-feds-2 linux-aarch64-a3-800t-sgl-kernel-fed-2 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-sgl-kernel-feds-4 linux-aarch64-a3-800t-sgl-kernel-feds-4 linux-aarch64-a3-800t-sgl-kernel-fed-4 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-sgl-kernel-feds-8 linux-aarch64-a3-800t-sgl-kernel-feds-8 linux-aarch64-a3-800t-sgl-kernel-fed-8 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-sgl-kernel-feds-16 linux-aarch64-a3-800t-sgl-kernel-feds-16 linux-aarch64-a3-800t-sgl-kernel-fed-16 linux-aarch64-a3-800t-16 linux-aarch64-a3-800i-sgl-kernel-test-feds-16 linux-aarch64-a3-800i-sgl-kernel-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sgl-kernel-npu</span>
          <span class="project-count">9 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sgl-kernel-npu" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-2 + linux-aarch64-a3-2 + linux-aarch64-a3-2-; scale set: linux-aarch64-a3-sgl-kernel-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-4 + linux-aarch64-a3-4 + linux-aarch64-a3-4-; scale set: linux-aarch64-a3-sgl-kernel-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-8 + linux-aarch64-a3-8 + linux-aarch64-a3-8-; scale set: linux-aarch64-a3-sgl-kernel-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-16 + linux-aarch64-a3-16 + linux-aarch64-a3-16-; scale set: linux-aarch64-a3-sgl-kernel-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sgl-kernel-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sgl-kernel-feds-2 + linux-aarch64-a3-800t-sgl-kernel-fed-2 + linux-aarch64-a3-800t-2; scale set: linux-aarch64-a3-800t-sgl-kernel-feds-2"><span class="machine-label">linux-aarch64-a3-800t-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sgl-kernel-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sgl-kernel-feds-4 + linux-aarch64-a3-800t-sgl-kernel-fed-4 + linux-aarch64-a3-800t-4; scale set: linux-aarch64-a3-800t-sgl-kernel-feds-4"><span class="machine-label">linux-aarch64-a3-800t-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sgl-kernel-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sgl-kernel-feds-8 + linux-aarch64-a3-800t-sgl-kernel-fed-8 + linux-aarch64-a3-800t-8; scale set: linux-aarch64-a3-800t-sgl-kernel-feds-8"><span class="machine-label">linux-aarch64-a3-800t-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sgl-kernel-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sgl-kernel-feds-16 + linux-aarch64-a3-800t-sgl-kernel-fed-16 + linux-aarch64-a3-800t-16; scale set: linux-aarch64-a3-800t-sgl-kernel-feds-16"><span class="machine-label">linux-aarch64-a3-800t-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sgl-kernel-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sgl-kernel-test-feds-16; scale set: linux-aarch64-a3-800i-sgl-kernel-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-sgl-kernel-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sglang sgl-project/sglang linux-amd64-cpu-2 linux-amd64-cpu-2 linux-amd64-cpu-4 linux-amd64-cpu-4 linux-amd64-cpu-8 linux-aarch64-a3-0 a3-752t linux-aarch64-a3-2 linux-aarch64-a3-2 a3-752t linux-aarch64-a3-4 linux-aarch64-a3-4 a3-752t linux-aarch64-a3-8 linux-aarch64-a3-8 a3-752t linux-aarch64-a3-16 linux-aarch64-a3-16 a3-752t linux-amd64-cpu-test-8 linux-amd64-cpu-test-8 gy004 linux-aarch64-a3-sglang-fed-2 linux-aarch64-a3-sglang-fed-2 linux-aarch64-a3-2- linux-aarch64-a3-sglang-fed-4 linux-aarch64-a3-sglang-fed-4 linux-aarch64-a3-4- linux-aarch64-a3-sglang-fed-8 linux-aarch64-a3-sglang-fed-8 linux-aarch64-a3-8- linux-aarch64-a3-sglang-fed-16 linux-aarch64-a3-sglang-fed-16 linux-aarch64-a3-16- linux-aarch64-a3-800t-sglang-feds-2 linux-aarch64-a3-800t-sglang-feds-2 linux-aarch64-a3-800t-sglang-fed-2 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-sglang-feds-4 linux-aarch64-a3-800t-sglang-feds-4 linux-aarch64-a3-800t-sglang-fed-4 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-sglang-feds-8 linux-aarch64-a3-800t-sglang-feds-8 linux-aarch64-a3-800t-sglang-fed-8 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-sglang-feds-16 linux-aarch64-a3-800t-sglang-feds-16 linux-aarch64-a3-800t-sglang-fed-16 linux-aarch64-a3-800t-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sglang</span>
          <span class="project-count">16 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-2" data-npu="cpu" title="runs-on: linux-amd64-cpu-2; scale set: linux-amd64-cpu-2"><span class="machine-label">linux-amd64-cpu-2</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4" data-npu="cpu" title="runs-on: linux-amd64-cpu-4; scale set: linux-amd64-cpu-4"><span class="machine-label">linux-amd64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-8" data-npu="cpu" title="runs-on: linux-aarch64-a3-0 + a3-752t; scale set: linux-amd64-cpu-8"><span class="machine-label">a3-752t</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2 + a3-752t; scale set: linux-aarch64-a3-2"><span class="machine-label">a3-752t</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4 + a3-752t; scale set: linux-aarch64-a3-4"><span class="machine-label">a3-752t</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-8 + a3-752t; scale set: linux-aarch64-a3-8"><span class="machine-label">a3-752t</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-16 + a3-752t; scale set: linux-aarch64-a3-16"><span class="machine-label">a3-752t</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-test-8" data-npu="cpu" title="runs-on: linux-amd64-cpu-test-8 + gy004; scale set: linux-amd64-cpu-test-8"><span class="machine-label">gy004</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-2 + linux-aarch64-a3-2-; scale set: linux-aarch64-a3-sglang-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-4 + linux-aarch64-a3-4-; scale set: linux-aarch64-a3-sglang-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-8 + linux-aarch64-a3-8-; scale set: linux-aarch64-a3-sglang-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-16 + linux-aarch64-a3-16-; scale set: linux-aarch64-a3-sglang-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sglang-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sglang-feds-2 + linux-aarch64-a3-800t-sglang-fed-2 + linux-aarch64-a3-800t-2; scale set: linux-aarch64-a3-800t-sglang-feds-2"><span class="machine-label">linux-aarch64-a3-800t-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sglang-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sglang-feds-4 + linux-aarch64-a3-800t-sglang-fed-4 + linux-aarch64-a3-800t-4; scale set: linux-aarch64-a3-800t-sglang-feds-4"><span class="machine-label">linux-aarch64-a3-800t-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sglang-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sglang-feds-8 + linux-aarch64-a3-800t-sglang-fed-8 + linux-aarch64-a3-800t-8; scale set: linux-aarch64-a3-800t-sglang-feds-8"><span class="machine-label">linux-aarch64-a3-800t-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sglang-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sglang-feds-16 + linux-aarch64-a3-800t-sglang-fed-16 + linux-aarch64-a3-800t-16; scale set: linux-aarch64-a3-800t-sglang-feds-16"><span class="machine-label">linux-aarch64-a3-800t-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl verl-project/verl linux-aarch64-a3-verl-feds-2 linux-aarch64-a3-verl-feds-2 linux-aarch64-a3-2 linux-aarch64-a3-verl-feds-4 linux-aarch64-a3-verl-feds-4 linux-aarch64-a3-4 linux-aarch64-a3-verl-feds-8 linux-aarch64-a3-verl-feds-8 linux-aarch64-a3-8 linux-aarch64-a3-verl-feds-16 linux-aarch64-a3-verl-feds-16 linux-aarch64-a3-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-2 + linux-aarch64-a3-2; scale set: linux-aarch64-a3-verl-feds-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-4 + linux-aarch64-a3-4; scale set: linux-aarch64-a3-verl-feds-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-8 + linux-aarch64-a3-8; scale set: linux-aarch64-a3-verl-feds-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-16 + linux-aarch64-a3-16; scale set: linux-aarch64-a3-verl-feds-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
  </div>
</div>

<div class="cluster-card" data-name="openmerlin-guiyang-005">
  <div class="cluster-card-header">
    <span class="cluster-name">openmerlin-guiyang-005</span>
    <span class="cluster-meta">19 projects · 149 labels</span>
  </div>
  <div class="cluster-body">
    <div class="project-row" data-search="Ascend/cann-container-image Ascend/cann-container-image linux-amd64-cpu-4-gy005 linux-amd64-cpu-4 linux-aarch64-cpu-4-gy005 linux-aarch64-cpu-4">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/cann-container-image</span>
          <span class="project-count">2 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/cann-container-image" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-gy005" data-npu="cpu" title="runs-on: linux-amd64-cpu-4; scale set: linux-amd64-cpu-4-gy005"><span class="machine-label">linux-amd64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-4-gy005" data-npu="cpu" title="runs-on: linux-aarch64-cpu-4; scale set: linux-aarch64-cpu-4-gy005"><span class="machine-label">linux-aarch64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="Ascend/pytorch Ascend/pytorch linux-aarch64-cpu-24 linux-aarch64-cpu-24">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/pytorch</span>
          <span class="project-count">1 label</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/pytorch" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-24" data-npu="cpu" title="runs-on: linux-aarch64-cpu-24; scale set: linux-aarch64-cpu-24"><span class="machine-label">linux-aarch64-cpu-24</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="Ascend/ray-ascend Ascend/ray-ascend linux-aarch64-a3-2 linux-aarch64-a3-2">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/ray-ascend</span>
          <span class="project-count">1 label</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/ray-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2; scale set: linux-aarch64-a3-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="Ascend/sglang Ascend/sglang linux-aarch64-a3-ascend-sglang-fed-2 linux-aarch64-a3-ascend-sglang-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-2- linux-aarch64-a3-ascend-sglang-fed-4 linux-aarch64-a3-ascend-sglang-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-4- linux-aarch64-a3-ascend-sglang-fed-8 linux-aarch64-a3-ascend-sglang-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-8- linux-aarch64-a3-ascend-sglang-fed-16 linux-aarch64-a3-ascend-sglang-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-16- linux-aarch64-a3-800t-ascend-sglang-feds-2 linux-aarch64-a3-800t-ascend-sglang-feds-2 linux-aarch64-a3-800t-ascend-sglang-fed-2 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-ascend-sglang-feds-4 linux-aarch64-a3-800t-ascend-sglang-feds-4 linux-aarch64-a3-800t-ascend-sglang-fed-4 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-ascend-sglang-feds-8 linux-aarch64-a3-800t-ascend-sglang-feds-8 linux-aarch64-a3-800t-ascend-sglang-fed-8 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-ascend-sglang-feds-16 linux-aarch64-a3-800t-ascend-sglang-feds-16 linux-aarch64-a3-800t-ascend-sglang-fed-16 linux-aarch64-a3-800t-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/sglang</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-2 + linux-aarch64-a3-2 + linux-aarch64-a3-2-; scale set: linux-aarch64-a3-ascend-sglang-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-4 + linux-aarch64-a3-4 + linux-aarch64-a3-4-; scale set: linux-aarch64-a3-ascend-sglang-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-8 + linux-aarch64-a3-8 + linux-aarch64-a3-8-; scale set: linux-aarch64-a3-ascend-sglang-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-16 + linux-aarch64-a3-16 + linux-aarch64-a3-16-; scale set: linux-aarch64-a3-ascend-sglang-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-ascend-sglang-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-ascend-sglang-feds-2 + linux-aarch64-a3-800t-ascend-sglang-fed-2 + linux-aarch64-a3-800t-2; scale set: linux-aarch64-a3-800t-ascend-sglang-feds-2"><span class="machine-label">linux-aarch64-a3-800t-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-ascend-sglang-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-ascend-sglang-feds-4 + linux-aarch64-a3-800t-ascend-sglang-fed-4 + linux-aarch64-a3-800t-4; scale set: linux-aarch64-a3-800t-ascend-sglang-feds-4"><span class="machine-label">linux-aarch64-a3-800t-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-ascend-sglang-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-ascend-sglang-feds-8 + linux-aarch64-a3-800t-ascend-sglang-fed-8 + linux-aarch64-a3-800t-8; scale set: linux-aarch64-a3-800t-ascend-sglang-feds-8"><span class="machine-label">linux-aarch64-a3-800t-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-ascend-sglang-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-ascend-sglang-feds-16 + linux-aarch64-a3-800t-ascend-sglang-fed-16 + linux-aarch64-a3-800t-16; scale set: linux-aarch64-a3-800t-ascend-sglang-feds-16"><span class="machine-label">linux-aarch64-a3-800t-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="ascend-gha-runners/sync-tools ascend-gha-runners/sync-tools linux-amd64-vllm-a3 linux-amd64-vllm-a3">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">ascend-gha-runners/sync-tools</span>
          <span class="project-count">1 label</span>
        </button>
        <a class="project-link" href="https://github.com/ascend-gha-runners/sync-tools" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-vllm-a3" data-npu="cpu" title="runs-on: linux-amd64-vllm-a3; scale set: linux-amd64-vllm-a3"><span class="machine-label">linux-amd64-vllm-a3</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="ascend-gha-runners/vllm-ascend ascend-gha-runners/vllm-ascend linux-aarch64-a3-test-0 linux-aarch64-a3-test-0 linux-aarch64-a3-test-2 linux-aarch64-a3-test-2 linux-aarch64-a3-test-4 linux-aarch64-a3-test-4 linux-aarch64-a3-test-8 linux-aarch64-a3-test-8 linux-arm64-cpu-test-24 linux-arm64-cpu-test-24 linux-aarch64-a3-test-16 linux-aarch64-a3-test-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">ascend-gha-runners/vllm-ascend</span>
          <span class="project-count">6 labels</span>
        </button>
        <a class="project-link" href="https://github.com/ascend-gha-runners/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a3-test-0" data-npu="on-demand" title="runs-on: linux-aarch64-a3-test-0; scale set: linux-aarch64-a3-test-0"><span class="machine-label">linux-aarch64-a3-test-0</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a3-test-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-test-2; scale set: linux-aarch64-a3-test-2"><span class="machine-label">linux-aarch64-a3-test-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-test-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-test-4; scale set: linux-aarch64-a3-test-4"><span class="machine-label">linux-aarch64-a3-test-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-test-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-test-8; scale set: linux-aarch64-a3-test-8"><span class="machine-label">linux-aarch64-a3-test-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine machine--cpu" data-label="linux-arm64-cpu-test-24" data-npu="cpu" title="runs-on: linux-arm64-cpu-test-24; scale set: linux-arm64-cpu-test-24"><span class="machine-label">linux-arm64-cpu-test-24</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-test-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-test-16; scale set: linux-aarch64-a3-test-16"><span class="machine-label">linux-aarch64-a3-test-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="cosdt/vllm-ascend-integration-ci cosdt/vllm-ascend-integration-ci nv-linux-aarch64-a3-0 nv-linux-aarch64-a3-0">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">cosdt/vllm-ascend-integration-ci</span>
          <span class="project-count">1 label</span>
        </button>
        <a class="project-link" href="https://github.com/cosdt/vllm-ascend-integration-ci" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="nv-linux-aarch64-a3-0" data-npu="on-demand" title="runs-on: nv-linux-aarch64-a3-0; scale set: nv-linux-aarch64-a3-0"><span class="machine-label">nv-linux-aarch64-a3-0</span><span class="machine-npu"> · on-demand</span></div>
      </div>
    </div>
    <div class="project-row" data-search="khalil2ji3mp6/sglang-pri khalil2ji3mp6/sglang-pri linux-aarch64-a3-sglang-pri-fed-2 linux-aarch64-a3-sglang-pri-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-sglang-pri-fed-4 linux-aarch64-a3-sglang-pri-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-sglang-pri-fed-8 linux-aarch64-a3-sglang-pri-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-sglang-pri-fed-16 linux-aarch64-a3-sglang-pri-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-800t-sglang-pri-feds-2 linux-aarch64-a3-800t-sglang-pri-feds-2 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-sglang-pri-feds-4 linux-aarch64-a3-800t-sglang-pri-feds-4 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-sglang-pri-feds-8 linux-aarch64-a3-800t-sglang-pri-feds-8 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-sglang-pri-feds-16 linux-aarch64-a3-800t-sglang-pri-feds-16 linux-aarch64-a3-800t-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">khalil2ji3mp6/sglang-pri</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/khalil2ji3mp6/sglang-pri" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-2 + linux-aarch64-a3-2; scale set: linux-aarch64-a3-sglang-pri-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-4 + linux-aarch64-a3-4; scale set: linux-aarch64-a3-sglang-pri-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-8 + linux-aarch64-a3-8; scale set: linux-aarch64-a3-sglang-pri-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-16 + linux-aarch64-a3-16; scale set: linux-aarch64-a3-sglang-pri-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sglang-pri-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sglang-pri-feds-2 + linux-aarch64-a3-800t-2; scale set: linux-aarch64-a3-800t-sglang-pri-feds-2"><span class="machine-label">linux-aarch64-a3-800t-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sglang-pri-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sglang-pri-feds-4 + linux-aarch64-a3-800t-4; scale set: linux-aarch64-a3-800t-sglang-pri-feds-4"><span class="machine-label">linux-aarch64-a3-800t-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sglang-pri-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sglang-pri-feds-8 + linux-aarch64-a3-800t-8; scale set: linux-aarch64-a3-800t-sglang-pri-feds-8"><span class="machine-label">linux-aarch64-a3-800t-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sglang-pri-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sglang-pri-feds-16 + linux-aarch64-a3-800t-16; scale set: linux-aarch64-a3-800t-sglang-pri-feds-16"><span class="machine-label">linux-aarch64-a3-800t-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="nv-action/vllm-benchmarks nv-action/vllm-benchmarks linux-arm64-cpu-8 linux-arm64-cpu-8 linux-aarch64-cpu-8 linux-arm64-cpu-16 linux-arm64-cpu-16 linux-aarch64-cpu-16 linux-amd64-cpu-4-gy005 linux-amd64-cpu-4 linux-aarch64-cpu-4-gy005 linux-arm64-cpu-4 linux-aarch64-cpu-4 linux-aarch64-a3-2-vllm-bench-p1 linux-aarch64-a3-2-vllm-bench-p1 linux-aarch64-a3-2 prior=1 linux-aarch64-a3-2-vllm-bench-p2 linux-aarch64-a3-2-vllm-bench-p2 linux-aarch64-a3-2 prior=2 linux-aarch64-a3-2-vllm-bench-p3 linux-aarch64-a3-2-vllm-bench-p3 linux-aarch64-a3-2 prior=3 linux-aarch64-a3-2-vllm-bench-p4 linux-aarch64-a3-2-vllm-bench-p4 linux-aarch64-a3-2 prior=4 linux-aarch64-a3-2-vllm-bench-p5 linux-aarch64-a3-2-vllm-bench-p5 linux-aarch64-a3-2 prior=5 linux-aarch64-a3-2-vllm-bench-p6 linux-aarch64-a3-2-vllm-bench-p6 linux-aarch64-a3-2 prior=6 linux-aarch64-a3-2-vllm-bench-p7 linux-aarch64-a3-2-vllm-bench-p7 linux-aarch64-a3-2 prior=7 linux-aarch64-a3-2-vllm-bench-p8 linux-aarch64-a3-2-vllm-bench-p8 linux-aarch64-a3-2 prior=8 linux-aarch64-a3-2-vllm-bench-p9 linux-aarch64-a3-2-vllm-bench-p9 linux-aarch64-a3-2 prior=9 linux-aarch64-a3-4-vllm-bench-p1 linux-aarch64-a3-4-vllm-bench-p1 linux-aarch64-a3-4 prior=1 linux-aarch64-a3-4-vllm-bench-p2 linux-aarch64-a3-4-vllm-bench-p2 linux-aarch64-a3-4 prior=2 linux-aarch64-a3-4-vllm-bench-p3 linux-aarch64-a3-4-vllm-bench-p3 linux-aarch64-a3-4 prior=3 linux-aarch64-a3-4-vllm-bench-p4 linux-aarch64-a3-4-vllm-bench-p4 linux-aarch64-a3-4 prior=4 linux-aarch64-a3-4-vllm-bench-p5 linux-aarch64-a3-4-vllm-bench-p5 linux-aarch64-a3-4 prior=5 linux-aarch64-a3-4-vllm-bench-p6 linux-aarch64-a3-4-vllm-bench-p6 linux-aarch64-a3-4 prior=6 linux-aarch64-a3-4-vllm-bench-p7 linux-aarch64-a3-4-vllm-bench-p7 linux-aarch64-a3-4 prior=7 linux-aarch64-a3-4-vllm-bench-p8 linux-aarch64-a3-4-vllm-bench-p8 linux-aarch64-a3-4 prior=8 linux-aarch64-a3-4-vllm-bench-p9 linux-aarch64-a3-4-vllm-bench-p9 linux-aarch64-a3-4 prior=9 linux-aarch64-a3-2-vllm-bench-p10 linux-aarch64-a3-2-vllm-bench-p10 linux-aarch64-a3-2 prior=10 linux-aarch64-a3-4-vllm-bench-p10 linux-aarch64-a3-4-vllm-bench-p10 linux-aarch64-a3-4 prior=10 linux-aarch64-a3-800t-2-vllm-bench-p1 linux-aarch64-a3-800t-2-vllm-bench-p1 linux-aarch64-a3-800t-2 prior=1 linux-aarch64-a3-800t-2-vllm-bench-p2 linux-aarch64-a3-800t-2-vllm-bench-p2 linux-aarch64-a3-800t-2 prior=2 linux-aarch64-a3-800t-2-vllm-bench-p3 linux-aarch64-a3-800t-2-vllm-bench-p3 linux-aarch64-a3-800t-2 prior=3 linux-aarch64-a3-800t-2-vllm-bench-p4 linux-aarch64-a3-800t-2-vllm-bench-p4 linux-aarch64-a3-800t-2 prior=4 linux-aarch64-a3-800t-2-vllm-bench-p5 linux-aarch64-a3-800t-2-vllm-bench-p5 linux-aarch64-a3-800t-2 prior=5 linux-aarch64-a3-800t-2-vllm-bench-p6 linux-aarch64-a3-800t-2-vllm-bench-p6 linux-aarch64-a3-800t-2 prior=6 linux-aarch64-a3-800t-2-vllm-bench-p7 linux-aarch64-a3-800t-2-vllm-bench-p7 linux-aarch64-a3-800t-2 prior=7 linux-aarch64-a3-800t-2-vllm-bench-p8 linux-aarch64-a3-800t-2-vllm-bench-p8 linux-aarch64-a3-800t-2 prior=8 linux-aarch64-a3-800t-2-vllm-bench-p9 linux-aarch64-a3-800t-2-vllm-bench-p9 linux-aarch64-a3-800t-2 prior=9 linux-aarch64-a3-800t-4-vllm-bench-p1 linux-aarch64-a3-800t-4-vllm-bench-p1 linux-aarch64-a3-800t-4 prior=1 linux-aarch64-a3-800t-4-vllm-bench-p2 linux-aarch64-a3-800t-4-vllm-bench-p2 linux-aarch64-a3-800t-4 prior=2 linux-aarch64-a3-800t-4-vllm-bench-p3 linux-aarch64-a3-800t-4-vllm-bench-p3 linux-aarch64-a3-800t-4 prior=3 linux-aarch64-a3-800t-4-vllm-bench-p4 linux-aarch64-a3-800t-4-vllm-bench-p4 linux-aarch64-a3-800t-4 prior=4 linux-aarch64-a3-800t-4-vllm-bench-p5 linux-aarch64-a3-800t-4-vllm-bench-p5 linux-aarch64-a3-800t-4 prior=5 linux-aarch64-a3-800t-4-vllm-bench-p6 linux-aarch64-a3-800t-4-vllm-bench-p6 linux-aarch64-a3-800t-4 prior=6 linux-aarch64-a3-800t-4-vllm-bench-p7 linux-aarch64-a3-800t-4-vllm-bench-p7 linux-aarch64-a3-800t-4 prior=7 linux-aarch64-a3-800t-4-vllm-bench-p8 linux-aarch64-a3-800t-4-vllm-bench-p8 linux-aarch64-a3-800t-4 prior=8 linux-aarch64-a3-800t-4-vllm-bench-p9 linux-aarch64-a3-800t-4-vllm-bench-p9 linux-aarch64-a3-800t-4 prior=9 linux-aarch64-a3-800t-8-vllm-bench-p1 linux-aarch64-a3-800t-8-vllm-bench-p1 linux-aarch64-a3-800t-8 prior=1 linux-aarch64-a3-800t-8-vllm-bench-p2 linux-aarch64-a3-800t-8-vllm-bench-p2 linux-aarch64-a3-800t-8 prior=2 linux-aarch64-a3-800t-8-vllm-bench-p3 linux-aarch64-a3-800t-8-vllm-bench-p3 linux-aarch64-a3-800t-8 prior=3 linux-aarch64-a3-800t-8-vllm-bench-p4 linux-aarch64-a3-800t-8-vllm-bench-p4 linux-aarch64-a3-800t-8 prior=4 linux-aarch64-a3-800t-8-vllm-bench-p5 linux-aarch64-a3-800t-8-vllm-bench-p5 linux-aarch64-a3-800t-8 prior=5 linux-aarch64-a3-800t-8-vllm-bench-p6 linux-aarch64-a3-800t-8-vllm-bench-p6 linux-aarch64-a3-800t-8 prior=6 linux-aarch64-a3-800t-8-vllm-bench-p7 linux-aarch64-a3-800t-8-vllm-bench-p7 linux-aarch64-a3-800t-8 prior=7 linux-aarch64-a3-800t-8-vllm-bench-p8 linux-aarch64-a3-800t-8-vllm-bench-p8 linux-aarch64-a3-800t-8 prior=8 linux-aarch64-a3-800t-8-vllm-bench-p9 linux-aarch64-a3-800t-8-vllm-bench-p9 linux-aarch64-a3-800t-8 prior=9 linux-aarch64-a3-800t-16-vllm-bench-p1 linux-aarch64-a3-800t-16-vllm-bench-p1 linux-aarch64-a3-800t-16 prior=1 linux-aarch64-a3-800t-16-vllm-bench-p2 linux-aarch64-a3-800t-16-vllm-bench-p2 linux-aarch64-a3-800t-16 prior=2 linux-aarch64-a3-800t-16-vllm-bench-p3 linux-aarch64-a3-800t-16-vllm-bench-p3 linux-aarch64-a3-800t-16 prior=3 linux-aarch64-a3-800t-16-vllm-bench-p4 linux-aarch64-a3-800t-16-vllm-bench-p4 linux-aarch64-a3-800t-16 prior=4 linux-aarch64-a3-800t-16-vllm-bench-p5 linux-aarch64-a3-800t-16-vllm-bench-p5 linux-aarch64-a3-800t-16 prior=5 linux-aarch64-a3-800t-16-vllm-bench-p6 linux-aarch64-a3-800t-16-vllm-bench-p6 linux-aarch64-a3-800t-16 prior=6 linux-aarch64-a3-800t-16-vllm-bench-p7 linux-aarch64-a3-800t-16-vllm-bench-p7 linux-aarch64-a3-800t-16 prior=7 linux-aarch64-a3-800t-16-vllm-bench-p8 linux-aarch64-a3-800t-16-vllm-bench-p8 linux-aarch64-a3-800t-16 prior=8 linux-aarch64-a3-800t-16-vllm-bench-p9 linux-aarch64-a3-800t-16-vllm-bench-p9 linux-aarch64-a3-800t-16 prior=9 linux-aarch64-a3-800t-2-vllm-bench-p10 linux-aarch64-a3-800t-2-vllm-bench-p10 linux-aarch64-a3-800t-2 prior=10 linux-aarch64-a3-800t-4-vllm-bench-p10 linux-aarch64-a3-800t-4-vllm-bench-p10 linux-aarch64-a3-800t-4 prior=10 linux-aarch64-a3-800t-8-vllm-bench-p10 linux-aarch64-a3-800t-8-vllm-bench-p10 linux-aarch64-a3-800t-8 prior=10 linux-aarch64-a3-800t-16-vllm-bench-p10 linux-aarch64-a3-800t-16-vllm-bench-p10 linux-aarch64-a3-800t-16 prior=10">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">nv-action/vllm-benchmarks</span>
          <span class="project-count">64 labels</span>
        </button>
        <a class="project-link" href="https://github.com/nv-action/vllm-benchmarks" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-arm64-cpu-8" data-npu="cpu" title="runs-on: linux-arm64-cpu-8 + linux-aarch64-cpu-8; scale set: linux-arm64-cpu-8"><span class="machine-label">linux-arm64-cpu-8</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-arm64-cpu-16" data-npu="cpu" title="runs-on: linux-arm64-cpu-16 + linux-aarch64-cpu-16; scale set: linux-arm64-cpu-16"><span class="machine-label">linux-arm64-cpu-16</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-gy005" data-npu="cpu" title="runs-on: linux-amd64-cpu-4; scale set: linux-amd64-cpu-4-gy005"><span class="machine-label">linux-amd64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-4-gy005" data-npu="cpu" title="runs-on: linux-arm64-cpu-4 + linux-aarch64-cpu-4; scale set: linux-aarch64-cpu-4-gy005"><span class="machine-label">linux-arm64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p1 + linux-aarch64-a3-2 + prior=1; scale set: linux-aarch64-a3-2-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p2 + linux-aarch64-a3-2 + prior=2; scale set: linux-aarch64-a3-2-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p3 + linux-aarch64-a3-2 + prior=3; scale set: linux-aarch64-a3-2-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p4 + linux-aarch64-a3-2 + prior=4; scale set: linux-aarch64-a3-2-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p5 + linux-aarch64-a3-2 + prior=5; scale set: linux-aarch64-a3-2-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p6 + linux-aarch64-a3-2 + prior=6; scale set: linux-aarch64-a3-2-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p7 + linux-aarch64-a3-2 + prior=7; scale set: linux-aarch64-a3-2-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p8 + linux-aarch64-a3-2 + prior=8; scale set: linux-aarch64-a3-2-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p9 + linux-aarch64-a3-2 + prior=9; scale set: linux-aarch64-a3-2-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p1 + linux-aarch64-a3-4 + prior=1; scale set: linux-aarch64-a3-4-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p2 + linux-aarch64-a3-4 + prior=2; scale set: linux-aarch64-a3-4-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p3 + linux-aarch64-a3-4 + prior=3; scale set: linux-aarch64-a3-4-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p4 + linux-aarch64-a3-4 + prior=4; scale set: linux-aarch64-a3-4-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p5 + linux-aarch64-a3-4 + prior=5; scale set: linux-aarch64-a3-4-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p6 + linux-aarch64-a3-4 + prior=6; scale set: linux-aarch64-a3-4-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p7 + linux-aarch64-a3-4 + prior=7; scale set: linux-aarch64-a3-4-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p8 + linux-aarch64-a3-4 + prior=8; scale set: linux-aarch64-a3-4-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p9 + linux-aarch64-a3-4 + prior=9; scale set: linux-aarch64-a3-4-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p10 + linux-aarch64-a3-2 + prior=10; scale set: linux-aarch64-a3-2-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p10 + linux-aarch64-a3-4 + prior=10; scale set: linux-aarch64-a3-4-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-2-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-2-vllm-bench-p1 + linux-aarch64-a3-800t-2 + prior=1; scale set: linux-aarch64-a3-800t-2-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-2-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-2-vllm-bench-p2 + linux-aarch64-a3-800t-2 + prior=2; scale set: linux-aarch64-a3-800t-2-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-2-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-2-vllm-bench-p3 + linux-aarch64-a3-800t-2 + prior=3; scale set: linux-aarch64-a3-800t-2-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-2-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-2-vllm-bench-p4 + linux-aarch64-a3-800t-2 + prior=4; scale set: linux-aarch64-a3-800t-2-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-2-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-2-vllm-bench-p5 + linux-aarch64-a3-800t-2 + prior=5; scale set: linux-aarch64-a3-800t-2-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-2-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-2-vllm-bench-p6 + linux-aarch64-a3-800t-2 + prior=6; scale set: linux-aarch64-a3-800t-2-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-2-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-2-vllm-bench-p7 + linux-aarch64-a3-800t-2 + prior=7; scale set: linux-aarch64-a3-800t-2-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-2-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-2-vllm-bench-p8 + linux-aarch64-a3-800t-2 + prior=8; scale set: linux-aarch64-a3-800t-2-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-2-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-2-vllm-bench-p9 + linux-aarch64-a3-800t-2 + prior=9; scale set: linux-aarch64-a3-800t-2-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-4-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-4-vllm-bench-p1 + linux-aarch64-a3-800t-4 + prior=1; scale set: linux-aarch64-a3-800t-4-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-4-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-4-vllm-bench-p2 + linux-aarch64-a3-800t-4 + prior=2; scale set: linux-aarch64-a3-800t-4-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-4-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-4-vllm-bench-p3 + linux-aarch64-a3-800t-4 + prior=3; scale set: linux-aarch64-a3-800t-4-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-4-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-4-vllm-bench-p4 + linux-aarch64-a3-800t-4 + prior=4; scale set: linux-aarch64-a3-800t-4-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-4-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-4-vllm-bench-p5 + linux-aarch64-a3-800t-4 + prior=5; scale set: linux-aarch64-a3-800t-4-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-4-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-4-vllm-bench-p6 + linux-aarch64-a3-800t-4 + prior=6; scale set: linux-aarch64-a3-800t-4-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-4-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-4-vllm-bench-p7 + linux-aarch64-a3-800t-4 + prior=7; scale set: linux-aarch64-a3-800t-4-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-4-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-4-vllm-bench-p8 + linux-aarch64-a3-800t-4 + prior=8; scale set: linux-aarch64-a3-800t-4-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-4-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-4-vllm-bench-p9 + linux-aarch64-a3-800t-4 + prior=9; scale set: linux-aarch64-a3-800t-4-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-8-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-8-vllm-bench-p1 + linux-aarch64-a3-800t-8 + prior=1; scale set: linux-aarch64-a3-800t-8-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-8-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-8-vllm-bench-p2 + linux-aarch64-a3-800t-8 + prior=2; scale set: linux-aarch64-a3-800t-8-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-8-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-8-vllm-bench-p3 + linux-aarch64-a3-800t-8 + prior=3; scale set: linux-aarch64-a3-800t-8-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-8-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-8-vllm-bench-p4 + linux-aarch64-a3-800t-8 + prior=4; scale set: linux-aarch64-a3-800t-8-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-8-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-8-vllm-bench-p5 + linux-aarch64-a3-800t-8 + prior=5; scale set: linux-aarch64-a3-800t-8-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-8-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-8-vllm-bench-p6 + linux-aarch64-a3-800t-8 + prior=6; scale set: linux-aarch64-a3-800t-8-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-8-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-8-vllm-bench-p7 + linux-aarch64-a3-800t-8 + prior=7; scale set: linux-aarch64-a3-800t-8-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-8-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-8-vllm-bench-p8 + linux-aarch64-a3-800t-8 + prior=8; scale set: linux-aarch64-a3-800t-8-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-8-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-8-vllm-bench-p9 + linux-aarch64-a3-800t-8 + prior=9; scale set: linux-aarch64-a3-800t-8-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-16-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-16-vllm-bench-p1 + linux-aarch64-a3-800t-16 + prior=1; scale set: linux-aarch64-a3-800t-16-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-16-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-16-vllm-bench-p2 + linux-aarch64-a3-800t-16 + prior=2; scale set: linux-aarch64-a3-800t-16-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-16-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-16-vllm-bench-p3 + linux-aarch64-a3-800t-16 + prior=3; scale set: linux-aarch64-a3-800t-16-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-16-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-16-vllm-bench-p4 + linux-aarch64-a3-800t-16 + prior=4; scale set: linux-aarch64-a3-800t-16-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-16-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-16-vllm-bench-p5 + linux-aarch64-a3-800t-16 + prior=5; scale set: linux-aarch64-a3-800t-16-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-16-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-16-vllm-bench-p6 + linux-aarch64-a3-800t-16 + prior=6; scale set: linux-aarch64-a3-800t-16-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-16-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-16-vllm-bench-p7 + linux-aarch64-a3-800t-16 + prior=7; scale set: linux-aarch64-a3-800t-16-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-16-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-16-vllm-bench-p8 + linux-aarch64-a3-800t-16 + prior=8; scale set: linux-aarch64-a3-800t-16-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-16-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-16-vllm-bench-p9 + linux-aarch64-a3-800t-16 + prior=9; scale set: linux-aarch64-a3-800t-16-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-2-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-2-vllm-bench-p10 + linux-aarch64-a3-800t-2 + prior=10; scale set: linux-aarch64-a3-800t-2-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-4-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-4-vllm-bench-p10 + linux-aarch64-a3-800t-4 + prior=10; scale set: linux-aarch64-a3-800t-4-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-8-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-8-vllm-bench-p10 + linux-aarch64-a3-800t-8 + prior=10; scale set: linux-aarch64-a3-800t-8-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-16-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-16-vllm-bench-p10 + linux-aarch64-a3-800t-16 + prior=10; scale set: linux-aarch64-a3-800t-16-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:ascend-gha-runners org:ascend-gha-runners linux-amd64-cpu-8-gy005 linux-amd64-cpu-8 linux-amd64-cpu-8-gy005 linux-aarch64-a3-2-gy005 linux-aarch64-a3 linux-aarch64-a3-2 linux-aarch64-a3-2-gy005">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:ascend-gha-runners</span>
          <span class="project-count">2 labels</span>
        </button>
        <a class="project-link" href="https://github.com/org:ascend-gha-runners" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-8-gy005" data-npu="cpu" title="runs-on: linux-amd64-cpu-8 + linux-amd64-cpu-8-gy005; scale set: linux-amd64-cpu-8-gy005"><span class="machine-label">linux-amd64-cpu-8</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-gy005" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3 + linux-aarch64-a3-2 + linux-aarch64-a3-2-gy005; scale set: linux-aarch64-a3-2-gy005"><span class="machine-label">linux-aarch64-a3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:vllm-ascend org:vllm-ascend linux-amd64-cpu-4-gy005 linux-amd64-cpu-4 linux-aarch64-cpu-4-gy005 linux-aarch64-cpu-4">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:vllm-ascend</span>
          <span class="project-count">2 labels</span>
        </button>
        <a class="project-link" href="https://github.com/org:vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-gy005" data-npu="cpu" title="runs-on: linux-amd64-cpu-4; scale set: linux-amd64-cpu-4-gy005"><span class="machine-label">linux-amd64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-4-gy005" data-npu="cpu" title="runs-on: linux-aarch64-cpu-4; scale set: linux-aarch64-cpu-4-gy005"><span class="machine-label">linux-aarch64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sgl-kernel-npu sgl-project/sgl-kernel-npu linux-aarch64-a3-sgl-kernel-fed-2 linux-aarch64-a3-sgl-kernel-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-2- linux-aarch64-a3-sgl-kernel-fed-4 linux-aarch64-a3-sgl-kernel-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-4- linux-aarch64-a3-sgl-kernel-fed-8 linux-aarch64-a3-sgl-kernel-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-8- linux-aarch64-a3-sgl-kernel-fed-16 linux-aarch64-a3-sgl-kernel-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-16- linux-aarch64-a3-800i-sgl-kernel-test-feds-16 linux-aarch64-a3-800i-sgl-kernel-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sgl-kernel-npu</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sgl-kernel-npu" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-2 + linux-aarch64-a3-2 + linux-aarch64-a3-2-; scale set: linux-aarch64-a3-sgl-kernel-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-4 + linux-aarch64-a3-4 + linux-aarch64-a3-4-; scale set: linux-aarch64-a3-sgl-kernel-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-8 + linux-aarch64-a3-8 + linux-aarch64-a3-8-; scale set: linux-aarch64-a3-sgl-kernel-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-16 + linux-aarch64-a3-16 + linux-aarch64-a3-16-; scale set: linux-aarch64-a3-sgl-kernel-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sgl-kernel-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sgl-kernel-test-feds-16; scale set: linux-aarch64-a3-800i-sgl-kernel-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-sgl-kernel-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sglang sgl-project/sglang linux-aarch64-a3-sglang-fed-2 linux-aarch64-a3-sglang-fed-2 linux-aarch64-a3-2- linux-aarch64-a3-sglang-fed-4 linux-aarch64-a3-sglang-fed-4 linux-aarch64-a3-4- linux-aarch64-a3-sglang-fed-8 linux-aarch64-a3-sglang-fed-8 linux-aarch64-a3-8- linux-aarch64-a3-sglang-fed-16 linux-aarch64-a3-sglang-fed-16 linux-aarch64-a3-16- linux-aarch64-a3-800t-sglang-feds-2 linux-aarch64-a3-800t-sglang-feds-2 linux-aarch64-a3-800t-sglang-fed-2 linux-aarch64-a3-800t-2 linux-aarch64-a3-800t-sglang-feds-4 linux-aarch64-a3-800t-sglang-feds-4 linux-aarch64-a3-800t-sglang-fed-4 linux-aarch64-a3-800t-4 linux-aarch64-a3-800t-sglang-feds-8 linux-aarch64-a3-800t-sglang-feds-8 linux-aarch64-a3-800t-sglang-fed-8 linux-aarch64-a3-800t-8 linux-aarch64-a3-800t-sglang-feds-16 linux-aarch64-a3-800t-sglang-feds-16 linux-aarch64-a3-800t-sglang-fed-16 linux-aarch64-a3-800t-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sglang</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-2 + linux-aarch64-a3-2-; scale set: linux-aarch64-a3-sglang-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-4 + linux-aarch64-a3-4-; scale set: linux-aarch64-a3-sglang-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-8 + linux-aarch64-a3-8-; scale set: linux-aarch64-a3-sglang-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-16 + linux-aarch64-a3-16-; scale set: linux-aarch64-a3-sglang-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sglang-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sglang-feds-2 + linux-aarch64-a3-800t-sglang-fed-2 + linux-aarch64-a3-800t-2; scale set: linux-aarch64-a3-800t-sglang-feds-2"><span class="machine-label">linux-aarch64-a3-800t-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sglang-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sglang-feds-4 + linux-aarch64-a3-800t-sglang-fed-4 + linux-aarch64-a3-800t-4; scale set: linux-aarch64-a3-800t-sglang-feds-4"><span class="machine-label">linux-aarch64-a3-800t-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sglang-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sglang-feds-8 + linux-aarch64-a3-800t-sglang-fed-8 + linux-aarch64-a3-800t-8; scale set: linux-aarch64-a3-800t-sglang-feds-8"><span class="machine-label">linux-aarch64-a3-800t-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-sglang-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-sglang-feds-16 + linux-aarch64-a3-800t-sglang-fed-16 + linux-aarch64-a3-800t-16; scale set: linux-aarch64-a3-800t-sglang-feds-16"><span class="machine-label">linux-aarch64-a3-800t-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="triton-lang/triton-ascend triton-lang/triton-ascend linux-amd64-cpu-8 linux-amd64-cpu-8 linux-amd64-cpu-16 linux-amd64-cpu-16 linux-aarch64-cpu-1 linux-aarch64-cpu-1 linux-aarch64-cpu-2 linux-aarch64-cpu-2 linux-aarch64-cpu-8 linux-aarch64-cpu-8 linux-aarch64-cpu-16 linux-aarch64-cpu-16 linux-amd64-cpu-4-gy005 linux-amd64-cpu-4 linux-aarch64-cpu-4-gy005 linux-aarch64-cpu-4">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">triton-lang/triton-ascend</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/triton-lang/triton-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-8" data-npu="cpu" title="runs-on: linux-amd64-cpu-8; scale set: linux-amd64-cpu-8"><span class="machine-label">linux-amd64-cpu-8</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-16" data-npu="cpu" title="runs-on: linux-amd64-cpu-16; scale set: linux-amd64-cpu-16"><span class="machine-label">linux-amd64-cpu-16</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-1" data-npu="cpu" title="runs-on: linux-aarch64-cpu-1; scale set: linux-aarch64-cpu-1"><span class="machine-label">linux-aarch64-cpu-1</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-2" data-npu="cpu" title="runs-on: linux-aarch64-cpu-2; scale set: linux-aarch64-cpu-2"><span class="machine-label">linux-aarch64-cpu-2</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-8" data-npu="cpu" title="runs-on: linux-aarch64-cpu-8; scale set: linux-aarch64-cpu-8"><span class="machine-label">linux-aarch64-cpu-8</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-16" data-npu="cpu" title="runs-on: linux-aarch64-cpu-16; scale set: linux-aarch64-cpu-16"><span class="machine-label">linux-aarch64-cpu-16</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-gy005" data-npu="cpu" title="runs-on: linux-amd64-cpu-4; scale set: linux-amd64-cpu-4-gy005"><span class="machine-label">linux-amd64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-4-gy005" data-npu="cpu" title="runs-on: linux-aarch64-cpu-4; scale set: linux-aarch64-cpu-4-gy005"><span class="machine-label">linux-aarch64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl verl-project/verl linux-aarch64-a3-verl-feds-2 linux-aarch64-a3-verl-feds-2 linux-aarch64-a3-2 linux-aarch64-a3-verl-feds-4 linux-aarch64-a3-verl-feds-4 linux-aarch64-a3-4 linux-aarch64-a3-verl-feds-8 linux-aarch64-a3-verl-feds-8 linux-aarch64-a3-8 linux-aarch64-a3-verl-feds-16 linux-aarch64-a3-verl-feds-16 linux-aarch64-a3-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-2 + linux-aarch64-a3-2; scale set: linux-aarch64-a3-verl-feds-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-4 + linux-aarch64-a3-4; scale set: linux-aarch64-a3-verl-feds-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-8 + linux-aarch64-a3-8; scale set: linux-aarch64-a3-verl-feds-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-16 + linux-aarch64-a3-16; scale set: linux-aarch64-a3-verl-feds-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-ascend-ci-dev/vllm-ascend vllm-ascend-ci-dev/vllm-ascend linux-aarch64-a3-2 linux-aarch64-a3-2 gy005">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-ascend-ci-dev/vllm-ascend</span>
          <span class="project-count">1 label</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-ascend-ci-dev/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2 + gy005; scale set: linux-aarch64-a3-2"><span class="machine-label">gy005</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-ascend/vllm-ascend-kimi-k3 vllm-ascend/vllm-ascend-kimi-k3 linux-aarch64-a3-2 linux-aarch64-a3-2 linux-aarch64-a3-4 linux-aarch64-a3-4">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-ascend/vllm-ascend-kimi-k3</span>
          <span class="project-count">2 labels</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-ascend/vllm-ascend-kimi-k3" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2; scale set: linux-aarch64-a3-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4; scale set: linux-aarch64-a3-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-project/vllm-ascend vllm-project/vllm-ascend linux-arm64-cpu-8 linux-arm64-cpu-8 linux-aarch64-cpu-8 linux-arm64-cpu-16 linux-arm64-cpu-16 linux-aarch64-cpu-16 linux-aarch64-a3-loop-2 linux-aarch64-a3-loop-2 linux-amd64-cpu-4-gy005 linux-amd64-cpu-4 linux-aarch64-a3-loop-16 linux-aarch64-a3-loop-16 linux-aarch64-cpu-4-gy005 linux-arm64-cpu-4 linux-aarch64-cpu-4 linux-aarch64-a3-test-16-gy005 linux-aarch64-a3-test-16-gy005 linux-aarch64-a3-vllm-ascend-fed-2 linux-aarch64-a3-vllm-ascend-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-vllm-ascend-fed-4 linux-aarch64-a3-vllm-ascend-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-vllm-ascend-fed-8 linux-aarch64-a3-vllm-ascend-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-vllm-ascend-fed-16 linux-aarch64-a3-vllm-ascend-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-800t-feds-nightly-2 linux-aarch64-a3-800t-feds-nightly-2 linux-aarch64-a3-800t-fed-nightly-2 linux-aarch64-a3-800t-nightly-2 linux-aarch64-a3-800t-feds-nightly-4 linux-aarch64-a3-800t-feds-nightly-4 linux-aarch64-a3-800t-fed-nightly-4 linux-aarch64-a3-800t-nightly-4 linux-aarch64-a3-800t-feds-nightly-8 linux-aarch64-a3-800t-feds-nightly-8 linux-aarch64-a3-800t-fed-nightly-8 linux-aarch64-a3-800t-nightly-8 linux-aarch64-a3-800t-feds-nightly-16 linux-aarch64-a3-800t-feds-nightly-16 linux-aarch64-a3-800t-fed-nightly-16 linux-aarch64-a3-800t-nightly-16 linux-aarch64-a3-800t-vllm-ascend-feds-2 linux-aarch64-a3-800t-vllm-ascend-feds-2 linux-aarch64-a3-800t-vllm-ascend-fed-2 linux-aarch64-a3-800t-vllm-ascend-feds-4 linux-aarch64-a3-800t-vllm-ascend-feds-4 linux-aarch64-a3-800t-vllm-ascend-fed-4 linux-aarch64-a3-800t-vllm-ascend-feds-8 linux-aarch64-a3-800t-vllm-ascend-feds-8 linux-aarch64-a3-800t-vllm-ascend-fed-8 linux-aarch64-a3-800t-vllm-ascend-feds-16 linux-aarch64-a3-800t-vllm-ascend-feds-16 linux-aarch64-a3-800t-vllm-ascend-fed-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-project/vllm-ascend</span>
          <span class="project-count">19 labels</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-project/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-arm64-cpu-8" data-npu="cpu" title="runs-on: linux-arm64-cpu-8 + linux-aarch64-cpu-8; scale set: linux-arm64-cpu-8"><span class="machine-label">linux-arm64-cpu-8</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-arm64-cpu-16" data-npu="cpu" title="runs-on: linux-arm64-cpu-16 + linux-aarch64-cpu-16; scale set: linux-arm64-cpu-16"><span class="machine-label">linux-arm64-cpu-16</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-loop-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-loop-2; scale set: linux-aarch64-a3-loop-2"><span class="machine-label">linux-aarch64-a3-loop-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-gy005" data-npu="cpu" title="runs-on: linux-amd64-cpu-4; scale set: linux-amd64-cpu-4-gy005"><span class="machine-label">linux-amd64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-loop-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-loop-16; scale set: linux-aarch64-a3-loop-16"><span class="machine-label">linux-aarch64-a3-loop-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-4-gy005" data-npu="cpu" title="runs-on: linux-arm64-cpu-4 + linux-aarch64-cpu-4; scale set: linux-aarch64-cpu-4-gy005"><span class="machine-label">linux-arm64-cpu-4</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-test-16-gy005" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-test-16-gy005; scale set: linux-aarch64-a3-test-16-gy005"><span class="machine-label">linux-aarch64-a3-test-16-gy005</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-vllm-ascend-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-vllm-ascend-fed-2 + linux-aarch64-a3-2; scale set: linux-aarch64-a3-vllm-ascend-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-vllm-ascend-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-vllm-ascend-fed-4 + linux-aarch64-a3-4; scale set: linux-aarch64-a3-vllm-ascend-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-vllm-ascend-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-vllm-ascend-fed-8 + linux-aarch64-a3-8; scale set: linux-aarch64-a3-vllm-ascend-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-vllm-ascend-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-vllm-ascend-fed-16 + linux-aarch64-a3-16; scale set: linux-aarch64-a3-vllm-ascend-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-feds-nightly-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-feds-nightly-2 + linux-aarch64-a3-800t-fed-nightly-2 + linux-aarch64-a3-800t-nightly-2; scale set: linux-aarch64-a3-800t-feds-nightly-2"><span class="machine-label">linux-aarch64-a3-800t-nightly-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-feds-nightly-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-feds-nightly-4 + linux-aarch64-a3-800t-fed-nightly-4 + linux-aarch64-a3-800t-nightly-4; scale set: linux-aarch64-a3-800t-feds-nightly-4"><span class="machine-label">linux-aarch64-a3-800t-nightly-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-feds-nightly-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-feds-nightly-8 + linux-aarch64-a3-800t-fed-nightly-8 + linux-aarch64-a3-800t-nightly-8; scale set: linux-aarch64-a3-800t-feds-nightly-8"><span class="machine-label">linux-aarch64-a3-800t-nightly-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-feds-nightly-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-feds-nightly-16 + linux-aarch64-a3-800t-fed-nightly-16 + linux-aarch64-a3-800t-nightly-16; scale set: linux-aarch64-a3-800t-feds-nightly-16"><span class="machine-label">linux-aarch64-a3-800t-nightly-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-vllm-ascend-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-vllm-ascend-feds-2 + linux-aarch64-a3-800t-vllm-ascend-fed-2; scale set: linux-aarch64-a3-800t-vllm-ascend-feds-2"><span class="machine-label">linux-aarch64-a3-800t-vllm-ascend-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-vllm-ascend-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-vllm-ascend-feds-4 + linux-aarch64-a3-800t-vllm-ascend-fed-4; scale set: linux-aarch64-a3-800t-vllm-ascend-feds-4"><span class="machine-label">linux-aarch64-a3-800t-vllm-ascend-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-vllm-ascend-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-vllm-ascend-feds-8 + linux-aarch64-a3-800t-vllm-ascend-fed-8; scale set: linux-aarch64-a3-800t-vllm-ascend-feds-8"><span class="machine-label">linux-aarch64-a3-800t-vllm-ascend-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800t-vllm-ascend-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800t-vllm-ascend-feds-16 + linux-aarch64-a3-800t-vllm-ascend-fed-16; scale set: linux-aarch64-a3-800t-vllm-ascend-feds-16"><span class="machine-label">linux-aarch64-a3-800t-vllm-ascend-fed-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="xuedinge233/triton-ascend xuedinge233/triton-ascend linux-amd64-cpu-8 linux-amd64-cpu-8 linux-amd64-cpu-16 linux-amd64-cpu-16 linux-aarch64-cpu-1 linux-aarch64-cpu-1 linux-aarch64-cpu-2 linux-aarch64-cpu-2 linux-aarch64-cpu-8 linux-aarch64-cpu-8 linux-aarch64-cpu-16 linux-aarch64-cpu-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">xuedinge233/triton-ascend</span>
          <span class="project-count">6 labels</span>
        </button>
        <a class="project-link" href="https://github.com/xuedinge233/triton-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-8" data-npu="cpu" title="runs-on: linux-amd64-cpu-8; scale set: linux-amd64-cpu-8"><span class="machine-label">linux-amd64-cpu-8</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-16" data-npu="cpu" title="runs-on: linux-amd64-cpu-16; scale set: linux-amd64-cpu-16"><span class="machine-label">linux-amd64-cpu-16</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-1" data-npu="cpu" title="runs-on: linux-aarch64-cpu-1; scale set: linux-aarch64-cpu-1"><span class="machine-label">linux-aarch64-cpu-1</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-2" data-npu="cpu" title="runs-on: linux-aarch64-cpu-2; scale set: linux-aarch64-cpu-2"><span class="machine-label">linux-aarch64-cpu-2</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-8" data-npu="cpu" title="runs-on: linux-aarch64-cpu-8; scale set: linux-aarch64-cpu-8"><span class="machine-label">linux-aarch64-cpu-8</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-16" data-npu="cpu" title="runs-on: linux-aarch64-cpu-16; scale set: linux-aarch64-cpu-16"><span class="machine-label">linux-aarch64-cpu-16</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
  </div>
</div>

<div class="cluster-divider">Other clusters</div>
<div class="cluster-card" data-name="aiframework">
  <div class="cluster-card-header">
    <span class="cluster-name">aiframework</span>
    <span class="cluster-meta">21 projects · 175 labels</span>
  </div>
  <div class="cluster-body">
    <div class="project-row" data-search="Ascend/docs Ascend/docs linux-aarch64-a3-800i-ascend-docs-feds-2 linux-aarch64-a3-800i-ascend-docs-feds-2 linux-aarch64-a3-800i-ascend-docs-fed-2 linux-aarch64-a3-800i-ascend-docs-feds-4 linux-aarch64-a3-800i-ascend-docs-feds-4 linux-aarch64-a3-800i-ascend-docs-fed-4 linux-aarch64-a3-800i-ascend-docs-feds-8 linux-aarch64-a3-800i-ascend-docs-feds-8 linux-aarch64-a3-800i-ascend-docs-fed-8 linux-aarch64-a3-800i-ascend-docs-feds-16 linux-aarch64-a3-800i-ascend-docs-feds-16 linux-aarch64-a3-800i-ascend-docs-fed-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/docs</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/docs" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-docs-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-docs-feds-2 + linux-aarch64-a3-800i-ascend-docs-fed-2; scale set: linux-aarch64-a3-800i-ascend-docs-feds-2"><span class="machine-label">linux-aarch64-a3-800i-ascend-docs-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-docs-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-docs-feds-4 + linux-aarch64-a3-800i-ascend-docs-fed-4; scale set: linux-aarch64-a3-800i-ascend-docs-feds-4"><span class="machine-label">linux-aarch64-a3-800i-ascend-docs-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-docs-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-docs-feds-8 + linux-aarch64-a3-800i-ascend-docs-fed-8; scale set: linux-aarch64-a3-800i-ascend-docs-feds-8"><span class="machine-label">linux-aarch64-a3-800i-ascend-docs-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-docs-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-docs-feds-16 + linux-aarch64-a3-800i-ascend-docs-fed-16; scale set: linux-aarch64-a3-800i-ascend-docs-feds-16"><span class="machine-label">linux-aarch64-a3-800i-ascend-docs-fed-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="Ascend/pytorch Ascend/pytorch linux-aarch64-a3-800i-pytorch-feds-2 linux-aarch64-a3-800i-pytorch-feds-2 linux-aarch64-a3-800i-pytorch-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-pytorch-feds-4 linux-aarch64-a3-800i-pytorch-feds-4 linux-aarch64-a3-800i-pytorch-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-pytorch-feds-8 linux-aarch64-a3-800i-pytorch-feds-8 linux-aarch64-a3-800i-pytorch-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-pytorch-feds-16 linux-aarch64-a3-800i-pytorch-feds-16 linux-aarch64-a3-800i-pytorch-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-pytorch-test-feds-16 linux-aarch64-a3-800i-pytorch-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/pytorch</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/pytorch" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-feds-2 + linux-aarch64-a3-800i-pytorch-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-pytorch-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-feds-4 + linux-aarch64-a3-800i-pytorch-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-pytorch-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-feds-8 + linux-aarch64-a3-800i-pytorch-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-pytorch-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-feds-16 + linux-aarch64-a3-800i-pytorch-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-pytorch-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-test-feds-16; scale set: linux-aarch64-a3-800i-pytorch-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-pytorch-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="Ascend/sglang Ascend/sglang linux-aarch64-a3-ascend-sglang-fed-2 linux-aarch64-a3-ascend-sglang-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-2- linux-aarch64-a3-ascend-sglang-fed-4 linux-aarch64-a3-ascend-sglang-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-4- linux-aarch64-a3-ascend-sglang-fed-8 linux-aarch64-a3-ascend-sglang-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-8- linux-aarch64-a3-ascend-sglang-fed-16 linux-aarch64-a3-ascend-sglang-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-16- linux-aarch64-a3-800i-ascend-sglang-feds-2 linux-aarch64-a3-800i-ascend-sglang-feds-2 linux-aarch64-a3-800i-ascend-sglang-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-ascend-sglang-feds-4 linux-aarch64-a3-800i-ascend-sglang-feds-4 linux-aarch64-a3-800i-ascend-sglang-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-ascend-sglang-feds-8 linux-aarch64-a3-800i-ascend-sglang-feds-8 linux-aarch64-a3-800i-ascend-sglang-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-ascend-sglang-feds-16 linux-aarch64-a3-800i-ascend-sglang-feds-16 linux-aarch64-a3-800i-ascend-sglang-fed-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/sglang</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-2 + linux-aarch64-a3-2 + linux-aarch64-a3-2-; scale set: linux-aarch64-a3-ascend-sglang-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-4 + linux-aarch64-a3-4 + linux-aarch64-a3-4-; scale set: linux-aarch64-a3-ascend-sglang-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-8 + linux-aarch64-a3-8 + linux-aarch64-a3-8-; scale set: linux-aarch64-a3-ascend-sglang-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-16 + linux-aarch64-a3-16 + linux-aarch64-a3-16-; scale set: linux-aarch64-a3-ascend-sglang-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-sglang-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-sglang-feds-2 + linux-aarch64-a3-800i-ascend-sglang-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-ascend-sglang-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-sglang-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-sglang-feds-4 + linux-aarch64-a3-800i-ascend-sglang-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-ascend-sglang-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-sglang-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-sglang-feds-8 + linux-aarch64-a3-800i-ascend-sglang-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-ascend-sglang-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-sglang-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-sglang-feds-16 + linux-aarch64-a3-800i-ascend-sglang-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-ascend-sglang-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="XPU-Forces/mojo_opset XPU-Forces/mojo_opset linux-aarch64-a3-800i-mojo-feds-2 linux-aarch64-a3-800i-mojo-feds-2 linux-aarch64-a3-800i-mojo-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-mojo-feds-4 linux-aarch64-a3-800i-mojo-feds-4 linux-aarch64-a3-800i-mojo-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-mojo-feds-8 linux-aarch64-a3-800i-mojo-feds-8 linux-aarch64-a3-800i-mojo-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-mojo-feds-16 linux-aarch64-a3-800i-mojo-feds-16 linux-aarch64-a3-800i-mojo-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-mojo-test-feds-16 linux-aarch64-a3-800i-mojo-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">XPU-Forces/mojo_opset</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/XPU-Forces/mojo_opset" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-mojo-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mojo-feds-2 + linux-aarch64-a3-800i-mojo-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-mojo-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mojo-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mojo-feds-4 + linux-aarch64-a3-800i-mojo-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-mojo-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mojo-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mojo-feds-8 + linux-aarch64-a3-800i-mojo-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-mojo-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mojo-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mojo-feds-16 + linux-aarch64-a3-800i-mojo-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-mojo-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mojo-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mojo-test-feds-16; scale set: linux-aarch64-a3-800i-mojo-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-mojo-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="alibaba/ROLL alibaba/ROLL linux-aarch64-a3-800i-roll-feds-2 linux-aarch64-a3-800i-roll-feds-2 linux-aarch64-a3-800i-roll-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-roll-feds-4 linux-aarch64-a3-800i-roll-feds-4 linux-aarch64-a3-800i-roll-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-roll-feds-8 linux-aarch64-a3-800i-roll-feds-8 linux-aarch64-a3-800i-roll-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-roll-feds-16 linux-aarch64-a3-800i-roll-feds-16 linux-aarch64-a3-800i-roll-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-roll-test-feds-16 linux-aarch64-a3-800i-roll-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">alibaba/ROLL</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/alibaba/ROLL" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-roll-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-roll-feds-2 + linux-aarch64-a3-800i-roll-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-roll-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-roll-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-roll-feds-4 + linux-aarch64-a3-800i-roll-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-roll-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-roll-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-roll-feds-8 + linux-aarch64-a3-800i-roll-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-roll-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-roll-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-roll-feds-16 + linux-aarch64-a3-800i-roll-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-roll-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-roll-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-roll-test-feds-16; scale set: linux-aarch64-a3-800i-roll-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-roll-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="areal-project/AReaL areal-project/AReaL linux-aarch64-a3-800i-areal-feds-2 linux-aarch64-a3-800i-areal-feds-2 linux-aarch64-a3-800i-areal-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-areal-feds-4 linux-aarch64-a3-800i-areal-feds-4 linux-aarch64-a3-800i-areal-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-areal-feds-8 linux-aarch64-a3-800i-areal-feds-8 linux-aarch64-a3-800i-areal-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-areal-feds-16 linux-aarch64-a3-800i-areal-feds-16 linux-aarch64-a3-800i-areal-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-areal-test-feds-16 linux-aarch64-a3-800i-areal-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">areal-project/AReaL</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/areal-project/AReaL" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-areal-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-areal-feds-2 + linux-aarch64-a3-800i-areal-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-areal-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-areal-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-areal-feds-4 + linux-aarch64-a3-800i-areal-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-areal-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-areal-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-areal-feds-8 + linux-aarch64-a3-800i-areal-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-areal-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-areal-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-areal-feds-16 + linux-aarch64-a3-800i-areal-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-areal-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-areal-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-areal-test-feds-16; scale set: linux-aarch64-a3-800i-areal-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-areal-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="ascend-gha-runners/pytorch ascend-gha-runners/pytorch linux-aarch64-cpu-test-7 linux-aarch64-cpu-test-7">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">ascend-gha-runners/pytorch</span>
          <span class="project-count">1 label</span>
        </button>
        <a class="project-link" href="https://github.com/ascend-gha-runners/pytorch" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-test-7" data-npu="cpu" title="runs-on: linux-aarch64-cpu-test-7; scale set: linux-aarch64-cpu-test-7"><span class="machine-label">linux-aarch64-cpu-test-7</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="inclusionAI/TorchTurbo inclusionAI/TorchTurbo linux-aarch64-a3-800i-torchturbo-feds-2 linux-aarch64-a3-800i-torchturbo-feds-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-torchturbo-feds-4 linux-aarch64-a3-800i-torchturbo-feds-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-torchturbo-feds-8 linux-aarch64-a3-800i-torchturbo-feds-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-torchturbo-feds-16 linux-aarch64-a3-800i-torchturbo-feds-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">inclusionAI/TorchTurbo</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/inclusionAI/TorchTurbo" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-torchturbo-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-torchturbo-feds-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-torchturbo-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-torchturbo-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-torchturbo-feds-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-torchturbo-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-torchturbo-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-torchturbo-feds-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-torchturbo-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-torchturbo-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-torchturbo-feds-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-torchturbo-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="khalil2ji3mp6/sglang-pri khalil2ji3mp6/sglang-pri linux-aarch64-a3-sglang-pri-fed-2 linux-aarch64-a3-sglang-pri-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-sglang-pri-fed-4 linux-aarch64-a3-sglang-pri-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-sglang-pri-fed-8 linux-aarch64-a3-sglang-pri-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-sglang-pri-fed-16 linux-aarch64-a3-sglang-pri-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-800i-sglang-pri-feds-2 linux-aarch64-a3-800i-sglang-pri-feds-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-sglang-pri-feds-4 linux-aarch64-a3-800i-sglang-pri-feds-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-sglang-pri-feds-8 linux-aarch64-a3-800i-sglang-pri-feds-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-sglang-pri-feds-16 linux-aarch64-a3-800i-sglang-pri-feds-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">khalil2ji3mp6/sglang-pri</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/khalil2ji3mp6/sglang-pri" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-2 + linux-aarch64-a3-2; scale set: linux-aarch64-a3-sglang-pri-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-4 + linux-aarch64-a3-4; scale set: linux-aarch64-a3-sglang-pri-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-8 + linux-aarch64-a3-8; scale set: linux-aarch64-a3-sglang-pri-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-16 + linux-aarch64-a3-16; scale set: linux-aarch64-a3-sglang-pri-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-pri-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-pri-feds-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-sglang-pri-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-pri-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-pri-feds-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-sglang-pri-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-pri-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-pri-feds-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-sglang-pri-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-pri-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-pri-feds-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-sglang-pri-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="mooncake-ai-test/mooncake mooncake-ai-test/mooncake linux-aarch64-a3-800i-mooncake-feds-2 linux-aarch64-a3-800i-mooncake-feds-2 linux-aarch64-a3-800i-mooncake-fed-2 linux-aarch64-a3-800i-2- linux-aarch64-a3-800i-mooncake-feds-4 linux-aarch64-a3-800i-mooncake-feds-4 linux-aarch64-a3-800i-mooncake-fed-4 linux-aarch64-a3-800i-4- linux-aarch64-a3-800i-mooncake-feds-8 linux-aarch64-a3-800i-mooncake-feds-8 linux-aarch64-a3-800i-mooncake-fed-8 linux-aarch64-a3-800i-8- linux-aarch64-a3-800i-mooncake-feds-16 linux-aarch64-a3-800i-mooncake-feds-16 linux-aarch64-a3-800i-mooncake-fed-16 linux-aarch64-a3-800i-16- linux-aarch64-a3-800i-mooncake-test-feds-16 linux-aarch64-a3-800i-mooncake-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">mooncake-ai-test/mooncake</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/mooncake-ai-test/mooncake" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-mooncake-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mooncake-feds-2 + linux-aarch64-a3-800i-mooncake-fed-2 + linux-aarch64-a3-800i-2-; scale set: linux-aarch64-a3-800i-mooncake-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mooncake-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mooncake-feds-4 + linux-aarch64-a3-800i-mooncake-fed-4 + linux-aarch64-a3-800i-4-; scale set: linux-aarch64-a3-800i-mooncake-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mooncake-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mooncake-feds-8 + linux-aarch64-a3-800i-mooncake-fed-8 + linux-aarch64-a3-800i-8-; scale set: linux-aarch64-a3-800i-mooncake-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mooncake-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mooncake-feds-16 + linux-aarch64-a3-800i-mooncake-fed-16 + linux-aarch64-a3-800i-16-; scale set: linux-aarch64-a3-800i-mooncake-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mooncake-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mooncake-test-feds-16; scale set: linux-aarch64-a3-800i-mooncake-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-mooncake-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="nv-action/vllm-benchmarks nv-action/vllm-benchmarks linux-aarch64-a3-800i-1 linux-aarch64-a3-800i-1 linux-aarch64-a3-2-vllm-bench-p1 linux-aarch64-a3-2-vllm-bench-p1 linux-aarch64-a3-2 prior=1 linux-aarch64-a3-2-vllm-bench-p2 linux-aarch64-a3-2-vllm-bench-p2 linux-aarch64-a3-2 prior=2 linux-aarch64-a3-2-vllm-bench-p3 linux-aarch64-a3-2-vllm-bench-p3 linux-aarch64-a3-2 prior=3 linux-aarch64-a3-2-vllm-bench-p4 linux-aarch64-a3-2-vllm-bench-p4 linux-aarch64-a3-2 prior=4 linux-aarch64-a3-2-vllm-bench-p5 linux-aarch64-a3-2-vllm-bench-p5 linux-aarch64-a3-2 prior=5 linux-aarch64-a3-2-vllm-bench-p6 linux-aarch64-a3-2-vllm-bench-p6 linux-aarch64-a3-2 prior=6 linux-aarch64-a3-2-vllm-bench-p7 linux-aarch64-a3-2-vllm-bench-p7 linux-aarch64-a3-2 prior=7 linux-aarch64-a3-2-vllm-bench-p8 linux-aarch64-a3-2-vllm-bench-p8 linux-aarch64-a3-2 prior=8 linux-aarch64-a3-2-vllm-bench-p9 linux-aarch64-a3-2-vllm-bench-p9 linux-aarch64-a3-2 prior=9 linux-aarch64-a3-4-vllm-bench-p1 linux-aarch64-a3-4-vllm-bench-p1 linux-aarch64-a3-4 prior=1 linux-aarch64-a3-4-vllm-bench-p2 linux-aarch64-a3-4-vllm-bench-p2 linux-aarch64-a3-4 prior=2 linux-aarch64-a3-4-vllm-bench-p3 linux-aarch64-a3-4-vllm-bench-p3 linux-aarch64-a3-4 prior=3 linux-aarch64-a3-4-vllm-bench-p4 linux-aarch64-a3-4-vllm-bench-p4 linux-aarch64-a3-4 prior=4 linux-aarch64-a3-4-vllm-bench-p5 linux-aarch64-a3-4-vllm-bench-p5 linux-aarch64-a3-4 prior=5 linux-aarch64-a3-4-vllm-bench-p6 linux-aarch64-a3-4-vllm-bench-p6 linux-aarch64-a3-4 prior=6 linux-aarch64-a3-4-vllm-bench-p7 linux-aarch64-a3-4-vllm-bench-p7 linux-aarch64-a3-4 prior=7 linux-aarch64-a3-4-vllm-bench-p8 linux-aarch64-a3-4-vllm-bench-p8 linux-aarch64-a3-4 prior=8 linux-aarch64-a3-4-vllm-bench-p9 linux-aarch64-a3-4-vllm-bench-p9 linux-aarch64-a3-4 prior=9 linux-aarch64-a3-2-vllm-bench-p10 linux-aarch64-a3-2-vllm-bench-p10 linux-aarch64-a3-2 prior=10 linux-aarch64-a3-4-vllm-bench-p10 linux-aarch64-a3-4-vllm-bench-p10 linux-aarch64-a3-4 prior=10 linux-aarch64-a3-800i-2-vllm-bench-p1 linux-aarch64-a3-800i-2-vllm-bench-p1 linux-aarch64-a3-800i-2 prior=1 linux-aarch64-a3-800i-2-vllm-bench-p2 linux-aarch64-a3-800i-2-vllm-bench-p2 linux-aarch64-a3-800i-2 prior=2 linux-aarch64-a3-800i-2-vllm-bench-p3 linux-aarch64-a3-800i-2-vllm-bench-p3 linux-aarch64-a3-800i-2 prior=3 linux-aarch64-a3-800i-2-vllm-bench-p4 linux-aarch64-a3-800i-2-vllm-bench-p4 linux-aarch64-a3-800i-2 prior=4 linux-aarch64-a3-800i-2-vllm-bench-p5 linux-aarch64-a3-800i-2-vllm-bench-p5 linux-aarch64-a3-800i-2 prior=5 linux-aarch64-a3-800i-2-vllm-bench-p6 linux-aarch64-a3-800i-2-vllm-bench-p6 linux-aarch64-a3-800i-2 prior=6 linux-aarch64-a3-800i-2-vllm-bench-p7 linux-aarch64-a3-800i-2-vllm-bench-p7 linux-aarch64-a3-800i-2 prior=7 linux-aarch64-a3-800i-2-vllm-bench-p8 linux-aarch64-a3-800i-2-vllm-bench-p8 linux-aarch64-a3-800i-2 prior=8 linux-aarch64-a3-800i-2-vllm-bench-p9 linux-aarch64-a3-800i-2-vllm-bench-p9 linux-aarch64-a3-800i-2 prior=9 linux-aarch64-a3-800i-4-vllm-bench-p1 linux-aarch64-a3-800i-4-vllm-bench-p1 linux-aarch64-a3-800i-4 prior=1 linux-aarch64-a3-800i-4-vllm-bench-p2 linux-aarch64-a3-800i-4-vllm-bench-p2 linux-aarch64-a3-800i-4 prior=2 linux-aarch64-a3-800i-4-vllm-bench-p3 linux-aarch64-a3-800i-4-vllm-bench-p3 linux-aarch64-a3-800i-4 prior=3 linux-aarch64-a3-800i-4-vllm-bench-p4 linux-aarch64-a3-800i-4-vllm-bench-p4 linux-aarch64-a3-800i-4 prior=4 linux-aarch64-a3-800i-4-vllm-bench-p5 linux-aarch64-a3-800i-4-vllm-bench-p5 linux-aarch64-a3-800i-4 prior=5 linux-aarch64-a3-800i-4-vllm-bench-p6 linux-aarch64-a3-800i-4-vllm-bench-p6 linux-aarch64-a3-800i-4 prior=6 linux-aarch64-a3-800i-4-vllm-bench-p7 linux-aarch64-a3-800i-4-vllm-bench-p7 linux-aarch64-a3-800i-4 prior=7 linux-aarch64-a3-800i-4-vllm-bench-p8 linux-aarch64-a3-800i-4-vllm-bench-p8 linux-aarch64-a3-800i-4 prior=8 linux-aarch64-a3-800i-4-vllm-bench-p9 linux-aarch64-a3-800i-4-vllm-bench-p9 linux-aarch64-a3-800i-4 prior=9 linux-aarch64-a3-800i-8-vllm-bench-p1 linux-aarch64-a3-800i-8-vllm-bench-p1 linux-aarch64-a3-800i-8 prior=1 linux-aarch64-a3-800i-8-vllm-bench-p2 linux-aarch64-a3-800i-8-vllm-bench-p2 linux-aarch64-a3-800i-8 prior=2 linux-aarch64-a3-800i-8-vllm-bench-p3 linux-aarch64-a3-800i-8-vllm-bench-p3 linux-aarch64-a3-800i-8 prior=3 linux-aarch64-a3-800i-8-vllm-bench-p4 linux-aarch64-a3-800i-8-vllm-bench-p4 linux-aarch64-a3-800i-8 prior=4 linux-aarch64-a3-800i-8-vllm-bench-p5 linux-aarch64-a3-800i-8-vllm-bench-p5 linux-aarch64-a3-800i-8 prior=5 linux-aarch64-a3-800i-8-vllm-bench-p6 linux-aarch64-a3-800i-8-vllm-bench-p6 linux-aarch64-a3-800i-8 prior=6 linux-aarch64-a3-800i-8-vllm-bench-p7 linux-aarch64-a3-800i-8-vllm-bench-p7 linux-aarch64-a3-800i-8 prior=7 linux-aarch64-a3-800i-8-vllm-bench-p8 linux-aarch64-a3-800i-8-vllm-bench-p8 linux-aarch64-a3-800i-8 prior=8 linux-aarch64-a3-800i-8-vllm-bench-p9 linux-aarch64-a3-800i-8-vllm-bench-p9 linux-aarch64-a3-800i-8 prior=9 linux-aarch64-a3-800i-16-vllm-bench-p1 linux-aarch64-a3-800i-16-vllm-bench-p1 linux-aarch64-a3-800i-16 prior=1 linux-aarch64-a3-800i-16-vllm-bench-p2 linux-aarch64-a3-800i-16-vllm-bench-p2 linux-aarch64-a3-800i-16 prior=2 linux-aarch64-a3-800i-16-vllm-bench-p3 linux-aarch64-a3-800i-16-vllm-bench-p3 linux-aarch64-a3-800i-16 prior=3 linux-aarch64-a3-800i-16-vllm-bench-p4 linux-aarch64-a3-800i-16-vllm-bench-p4 linux-aarch64-a3-800i-16 prior=4 linux-aarch64-a3-800i-16-vllm-bench-p5 linux-aarch64-a3-800i-16-vllm-bench-p5 linux-aarch64-a3-800i-16 prior=5 linux-aarch64-a3-800i-16-vllm-bench-p6 linux-aarch64-a3-800i-16-vllm-bench-p6 linux-aarch64-a3-800i-16 prior=6 linux-aarch64-a3-800i-16-vllm-bench-p7 linux-aarch64-a3-800i-16-vllm-bench-p7 linux-aarch64-a3-800i-16 prior=7 linux-aarch64-a3-800i-16-vllm-bench-p8 linux-aarch64-a3-800i-16-vllm-bench-p8 linux-aarch64-a3-800i-16 prior=8 linux-aarch64-a3-800i-16-vllm-bench-p9 linux-aarch64-a3-800i-16-vllm-bench-p9 linux-aarch64-a3-800i-16 prior=9 linux-aarch64-a3-800i-2-vllm-bench-p10 linux-aarch64-a3-800i-2-vllm-bench-p10 linux-aarch64-a3-800i-2 prior=10 linux-aarch64-a3-800i-4-vllm-bench-p10 linux-aarch64-a3-800i-4-vllm-bench-p10 linux-aarch64-a3-800i-4 prior=10 linux-aarch64-a3-800i-8-vllm-bench-p10 linux-aarch64-a3-800i-8-vllm-bench-p10 linux-aarch64-a3-800i-8 prior=10 linux-aarch64-a3-800i-16-vllm-bench-p10 linux-aarch64-a3-800i-16-vllm-bench-p10 linux-aarch64-a3-800i-16 prior=10">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">nv-action/vllm-benchmarks</span>
          <span class="project-count">61 labels</span>
        </button>
        <a class="project-link" href="https://github.com/nv-action/vllm-benchmarks" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-1; scale set: linux-aarch64-a3-800i-1"><span class="machine-label">linux-aarch64-a3-800i-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p1 + linux-aarch64-a3-2 + prior=1; scale set: linux-aarch64-a3-2-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p2 + linux-aarch64-a3-2 + prior=2; scale set: linux-aarch64-a3-2-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p3 + linux-aarch64-a3-2 + prior=3; scale set: linux-aarch64-a3-2-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p4 + linux-aarch64-a3-2 + prior=4; scale set: linux-aarch64-a3-2-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p5 + linux-aarch64-a3-2 + prior=5; scale set: linux-aarch64-a3-2-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p6 + linux-aarch64-a3-2 + prior=6; scale set: linux-aarch64-a3-2-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p7 + linux-aarch64-a3-2 + prior=7; scale set: linux-aarch64-a3-2-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p8 + linux-aarch64-a3-2 + prior=8; scale set: linux-aarch64-a3-2-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p9 + linux-aarch64-a3-2 + prior=9; scale set: linux-aarch64-a3-2-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p1 + linux-aarch64-a3-4 + prior=1; scale set: linux-aarch64-a3-4-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p2 + linux-aarch64-a3-4 + prior=2; scale set: linux-aarch64-a3-4-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p3 + linux-aarch64-a3-4 + prior=3; scale set: linux-aarch64-a3-4-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p4 + linux-aarch64-a3-4 + prior=4; scale set: linux-aarch64-a3-4-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p5 + linux-aarch64-a3-4 + prior=5; scale set: linux-aarch64-a3-4-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p6 + linux-aarch64-a3-4 + prior=6; scale set: linux-aarch64-a3-4-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p7 + linux-aarch64-a3-4 + prior=7; scale set: linux-aarch64-a3-4-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p8 + linux-aarch64-a3-4 + prior=8; scale set: linux-aarch64-a3-4-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p9 + linux-aarch64-a3-4 + prior=9; scale set: linux-aarch64-a3-4-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p10 + linux-aarch64-a3-2 + prior=10; scale set: linux-aarch64-a3-2-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p10 + linux-aarch64-a3-4 + prior=10; scale set: linux-aarch64-a3-4-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p1 + linux-aarch64-a3-800i-2 + prior=1; scale set: linux-aarch64-a3-800i-2-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p2 + linux-aarch64-a3-800i-2 + prior=2; scale set: linux-aarch64-a3-800i-2-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p3 + linux-aarch64-a3-800i-2 + prior=3; scale set: linux-aarch64-a3-800i-2-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p4 + linux-aarch64-a3-800i-2 + prior=4; scale set: linux-aarch64-a3-800i-2-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p5 + linux-aarch64-a3-800i-2 + prior=5; scale set: linux-aarch64-a3-800i-2-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p6 + linux-aarch64-a3-800i-2 + prior=6; scale set: linux-aarch64-a3-800i-2-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p7 + linux-aarch64-a3-800i-2 + prior=7; scale set: linux-aarch64-a3-800i-2-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p8 + linux-aarch64-a3-800i-2 + prior=8; scale set: linux-aarch64-a3-800i-2-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p9 + linux-aarch64-a3-800i-2 + prior=9; scale set: linux-aarch64-a3-800i-2-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p1 + linux-aarch64-a3-800i-4 + prior=1; scale set: linux-aarch64-a3-800i-4-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p2 + linux-aarch64-a3-800i-4 + prior=2; scale set: linux-aarch64-a3-800i-4-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p3 + linux-aarch64-a3-800i-4 + prior=3; scale set: linux-aarch64-a3-800i-4-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p4 + linux-aarch64-a3-800i-4 + prior=4; scale set: linux-aarch64-a3-800i-4-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p5 + linux-aarch64-a3-800i-4 + prior=5; scale set: linux-aarch64-a3-800i-4-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p6 + linux-aarch64-a3-800i-4 + prior=6; scale set: linux-aarch64-a3-800i-4-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p7 + linux-aarch64-a3-800i-4 + prior=7; scale set: linux-aarch64-a3-800i-4-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p8 + linux-aarch64-a3-800i-4 + prior=8; scale set: linux-aarch64-a3-800i-4-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p9 + linux-aarch64-a3-800i-4 + prior=9; scale set: linux-aarch64-a3-800i-4-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p1 + linux-aarch64-a3-800i-8 + prior=1; scale set: linux-aarch64-a3-800i-8-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p2 + linux-aarch64-a3-800i-8 + prior=2; scale set: linux-aarch64-a3-800i-8-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p3 + linux-aarch64-a3-800i-8 + prior=3; scale set: linux-aarch64-a3-800i-8-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p4 + linux-aarch64-a3-800i-8 + prior=4; scale set: linux-aarch64-a3-800i-8-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p5 + linux-aarch64-a3-800i-8 + prior=5; scale set: linux-aarch64-a3-800i-8-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p6 + linux-aarch64-a3-800i-8 + prior=6; scale set: linux-aarch64-a3-800i-8-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p7 + linux-aarch64-a3-800i-8 + prior=7; scale set: linux-aarch64-a3-800i-8-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p8 + linux-aarch64-a3-800i-8 + prior=8; scale set: linux-aarch64-a3-800i-8-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p9 + linux-aarch64-a3-800i-8 + prior=9; scale set: linux-aarch64-a3-800i-8-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p1 + linux-aarch64-a3-800i-16 + prior=1; scale set: linux-aarch64-a3-800i-16-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p2 + linux-aarch64-a3-800i-16 + prior=2; scale set: linux-aarch64-a3-800i-16-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p3 + linux-aarch64-a3-800i-16 + prior=3; scale set: linux-aarch64-a3-800i-16-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p4 + linux-aarch64-a3-800i-16 + prior=4; scale set: linux-aarch64-a3-800i-16-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p5 + linux-aarch64-a3-800i-16 + prior=5; scale set: linux-aarch64-a3-800i-16-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p6 + linux-aarch64-a3-800i-16 + prior=6; scale set: linux-aarch64-a3-800i-16-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p7 + linux-aarch64-a3-800i-16 + prior=7; scale set: linux-aarch64-a3-800i-16-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p8 + linux-aarch64-a3-800i-16 + prior=8; scale set: linux-aarch64-a3-800i-16-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p9 + linux-aarch64-a3-800i-16 + prior=9; scale set: linux-aarch64-a3-800i-16-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p10 + linux-aarch64-a3-800i-2 + prior=10; scale set: linux-aarch64-a3-800i-2-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p10 + linux-aarch64-a3-800i-4 + prior=10; scale set: linux-aarch64-a3-800i-4-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p10 + linux-aarch64-a3-800i-8 + prior=10; scale set: linux-aarch64-a3-800i-8-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p10 + linux-aarch64-a3-800i-16 + prior=10; scale set: linux-aarch64-a3-800i-16-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:ascend-gha-runners org:ascend-gha-runners linux-amd64-cpu-2-aiframe linux-amd64-cpu-2 linux-amd64-cpu-2-aiframe linux-aarch64-a3-2-aiframe linux-aarch64-a3 linux-aarch64-a3-2 linux-aarch64-a3-2-aiframe">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:ascend-gha-runners</span>
          <span class="project-count">2 labels</span>
        </button>
        <a class="project-link" href="https://github.com/org:ascend-gha-runners" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-2-aiframe" data-npu="cpu" title="runs-on: linux-amd64-cpu-2 + linux-amd64-cpu-2-aiframe; scale set: linux-amd64-cpu-2-aiframe"><span class="machine-label">linux-amd64-cpu-2</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-aiframe" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3 + linux-aarch64-a3-2 + linux-aarch64-a3-2-aiframe; scale set: linux-aarch64-a3-2-aiframe"><span class="machine-label">linux-aarch64-a3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sgl-kernel-npu sgl-project/sgl-kernel-npu linux-aarch64-a3-sgl-kernel-fed-2 linux-aarch64-a3-sgl-kernel-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-2- linux-aarch64-a3-sgl-kernel-fed-4 linux-aarch64-a3-sgl-kernel-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-4- linux-aarch64-a3-sgl-kernel-fed-8 linux-aarch64-a3-sgl-kernel-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-8- linux-aarch64-a3-sgl-kernel-fed-16 linux-aarch64-a3-sgl-kernel-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-16- linux-aarch64-a3-800i-sgl-kernel-feds-2 linux-aarch64-a3-800i-sgl-kernel-feds-2 linux-aarch64-a3-800i-sgl-kernel-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-sgl-kernel-feds-4 linux-aarch64-a3-800i-sgl-kernel-feds-4 linux-aarch64-a3-800i-sgl-kernel-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-sgl-kernel-feds-8 linux-aarch64-a3-800i-sgl-kernel-feds-8 linux-aarch64-a3-800i-sgl-kernel-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-sgl-kernel-feds-16 linux-aarch64-a3-800i-sgl-kernel-feds-16 linux-aarch64-a3-800i-sgl-kernel-fed-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sgl-kernel-npu</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sgl-kernel-npu" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-2 + linux-aarch64-a3-2 + linux-aarch64-a3-2-; scale set: linux-aarch64-a3-sgl-kernel-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-4 + linux-aarch64-a3-4 + linux-aarch64-a3-4-; scale set: linux-aarch64-a3-sgl-kernel-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-8 + linux-aarch64-a3-8 + linux-aarch64-a3-8-; scale set: linux-aarch64-a3-sgl-kernel-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-16 + linux-aarch64-a3-16 + linux-aarch64-a3-16-; scale set: linux-aarch64-a3-sgl-kernel-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sgl-kernel-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sgl-kernel-feds-2 + linux-aarch64-a3-800i-sgl-kernel-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-sgl-kernel-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sgl-kernel-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sgl-kernel-feds-4 + linux-aarch64-a3-800i-sgl-kernel-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-sgl-kernel-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sgl-kernel-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sgl-kernel-feds-8 + linux-aarch64-a3-800i-sgl-kernel-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-sgl-kernel-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sgl-kernel-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sgl-kernel-feds-16 + linux-aarch64-a3-800i-sgl-kernel-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-sgl-kernel-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sglang sgl-project/sglang linux-aarch64-a3-sglang-fed-2 linux-aarch64-a3-sglang-fed-2 linux-aarch64-a3-2- linux-aarch64-a3-sglang-fed-4 linux-aarch64-a3-sglang-fed-4 linux-aarch64-a3-4- linux-aarch64-a3-sglang-fed-8 linux-aarch64-a3-sglang-fed-8 linux-aarch64-a3-8- linux-aarch64-a3-sglang-fed-16 linux-aarch64-a3-sglang-fed-16 linux-aarch64-a3-16- linux-aarch64-a3-800i-sglang-feds-2 linux-aarch64-a3-800i-sglang-feds-2 linux-aarch64-a3-800i-sglang-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-sglang-feds-4 linux-aarch64-a3-800i-sglang-feds-4 linux-aarch64-a3-800i-sglang-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-sglang-feds-8 linux-aarch64-a3-800i-sglang-feds-8 linux-aarch64-a3-800i-sglang-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-sglang-feds-16 linux-aarch64-a3-800i-sglang-feds-16 linux-aarch64-a3-800i-sglang-fed-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sglang</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-2 + linux-aarch64-a3-2-; scale set: linux-aarch64-a3-sglang-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-4 + linux-aarch64-a3-4-; scale set: linux-aarch64-a3-sglang-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-8 + linux-aarch64-a3-8-; scale set: linux-aarch64-a3-sglang-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-16 + linux-aarch64-a3-16-; scale set: linux-aarch64-a3-sglang-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-feds-2 + linux-aarch64-a3-800i-sglang-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-sglang-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-feds-4 + linux-aarch64-a3-800i-sglang-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-sglang-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-feds-8 + linux-aarch64-a3-800i-sglang-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-sglang-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-feds-16 + linux-aarch64-a3-800i-sglang-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-sglang-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="tile-ai/tilelang-mlir-ascend tile-ai/tilelang-mlir-ascend linux-aarch64-a3-800i-tilelang-feds-2 linux-aarch64-a3-800i-tilelang-feds-2 linux-aarch64-a3-800i-tilelang-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-tilelang-feds-4 linux-aarch64-a3-800i-tilelang-feds-4 linux-aarch64-a3-800i-tilelang-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-tilelang-feds-8 linux-aarch64-a3-800i-tilelang-feds-8 linux-aarch64-a3-800i-tilelang-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-tilelang-feds-16 linux-aarch64-a3-800i-tilelang-feds-16 linux-aarch64-a3-800i-tilelang-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-tilelang-test-feds-16 linux-aarch64-a3-800i-tilelang-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">tile-ai/tilelang-mlir-ascend</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/tile-ai/tilelang-mlir-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-tilelang-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-tilelang-feds-2 + linux-aarch64-a3-800i-tilelang-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-tilelang-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-tilelang-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-tilelang-feds-4 + linux-aarch64-a3-800i-tilelang-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-tilelang-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-tilelang-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-tilelang-feds-8 + linux-aarch64-a3-800i-tilelang-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-tilelang-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-tilelang-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-tilelang-feds-16 + linux-aarch64-a3-800i-tilelang-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-tilelang-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-tilelang-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-tilelang-test-feds-16; scale set: linux-aarch64-a3-800i-tilelang-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-tilelang-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="triton-lang/triton-ascend triton-lang/triton-ascend linux-aarch64-a3-800i-triton-feds-2 linux-aarch64-a3-800i-triton-feds-2 linux-aarch64-a3-800i-triton-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-triton-feds-4 linux-aarch64-a3-800i-triton-feds-4 linux-aarch64-a3-800i-triton-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-triton-feds-8 linux-aarch64-a3-800i-triton-feds-8 linux-aarch64-a3-800i-triton-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-triton-feds-16 linux-aarch64-a3-800i-triton-feds-16 linux-aarch64-a3-800i-triton-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-triton-test-feds-16 linux-aarch64-a3-800i-triton-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">triton-lang/triton-ascend</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/triton-lang/triton-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-feds-2 + linux-aarch64-a3-800i-triton-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-triton-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-feds-4 + linux-aarch64-a3-800i-triton-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-triton-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-feds-8 + linux-aarch64-a3-800i-triton-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-triton-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-feds-16 + linux-aarch64-a3-800i-triton-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-triton-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-test-feds-16; scale set: linux-aarch64-a3-800i-triton-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-triton-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/rl-insight verl-project/rl-insight linux-aarch64-a3-800i-rl-insight-feds-2 linux-aarch64-a3-800i-rl-insight-feds-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-rl-insight-feds-4 linux-aarch64-a3-800i-rl-insight-feds-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-rl-insight-feds-8 linux-aarch64-a3-800i-rl-insight-feds-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-rl-insight-feds-16 linux-aarch64-a3-800i-rl-insight-feds-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/rl-insight</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/rl-insight" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-rl-insight-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-rl-insight-feds-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-rl-insight-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-rl-insight-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-rl-insight-feds-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-rl-insight-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-rl-insight-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-rl-insight-feds-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-rl-insight-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-rl-insight-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-rl-insight-feds-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-rl-insight-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl verl-project/verl linux-aarch64-a3-verl-feds-2 linux-aarch64-a3-verl-feds-2 linux-aarch64-a3-2 linux-aarch64-a3-verl-feds-4 linux-aarch64-a3-verl-feds-4 linux-aarch64-a3-4 linux-aarch64-a3-verl-feds-8 linux-aarch64-a3-verl-feds-8 linux-aarch64-a3-8 linux-aarch64-a3-verl-feds-16 linux-aarch64-a3-verl-feds-16 linux-aarch64-a3-16 linux-aarch64-a3-800i-verl-feds-2 linux-aarch64-a3-800i-verl-feds-2 linux-aarch64-a3-800i-verl-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-verl-feds-4 linux-aarch64-a3-800i-verl-feds-4 linux-aarch64-a3-800i-verl-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-verl-feds-8 linux-aarch64-a3-800i-verl-feds-8 linux-aarch64-a3-800i-verl-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-verl-feds-16 linux-aarch64-a3-800i-verl-feds-16 linux-aarch64-a3-800i-verl-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-2 + linux-aarch64-a3-2; scale set: linux-aarch64-a3-verl-feds-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-4 + linux-aarch64-a3-4; scale set: linux-aarch64-a3-verl-feds-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-8 + linux-aarch64-a3-8; scale set: linux-aarch64-a3-verl-feds-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-16 + linux-aarch64-a3-16; scale set: linux-aarch64-a3-verl-feds-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-feds-2 + linux-aarch64-a3-800i-verl-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-verl-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-feds-4 + linux-aarch64-a3-800i-verl-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-verl-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-feds-8 + linux-aarch64-a3-800i-verl-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-verl-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-feds-16 + linux-aarch64-a3-800i-verl-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-verl-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl-ascend-recipe verl-project/verl-ascend-recipe linux-aarch64-a3-verl-recipe-fed-2 linux-aarch64-a3-verl-recipe-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-verl-recipe-fed-4 linux-aarch64-a3-verl-recipe-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-verl-recipe-fed-8 linux-aarch64-a3-verl-recipe-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-verl-recipe-fed-16 linux-aarch64-a3-verl-recipe-fed-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl-ascend-recipe</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl-ascend-recipe" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-verl-recipe-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-recipe-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-verl-recipe-fed-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-recipe-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-recipe-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-verl-recipe-fed-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-recipe-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-recipe-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-verl-recipe-fed-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-recipe-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-recipe-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-verl-recipe-fed-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-ascend/vllm-ascend-recipes vllm-ascend/vllm-ascend-recipes linux-aarch64-a3-800i-recipes-feds-2 linux-aarch64-a3-800i-recipes-feds-2 linux-aarch64-a3-800i-recipes-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-recipes-feds-4 linux-aarch64-a3-800i-recipes-feds-4 linux-aarch64-a3-800i-recipes-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-recipes-feds-8 linux-aarch64-a3-800i-recipes-feds-8 linux-aarch64-a3-800i-recipes-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-recipes-feds-16 linux-aarch64-a3-800i-recipes-feds-16 linux-aarch64-a3-800i-recipes-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-ascend/vllm-ascend-recipes</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-ascend/vllm-ascend-recipes" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-recipes-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-recipes-feds-2 + linux-aarch64-a3-800i-recipes-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-recipes-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-recipes-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-recipes-feds-4 + linux-aarch64-a3-800i-recipes-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-recipes-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-recipes-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-recipes-feds-8 + linux-aarch64-a3-800i-recipes-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-recipes-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-recipes-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-recipes-feds-16 + linux-aarch64-a3-800i-recipes-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-recipes-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-project/vllm-ascend vllm-project/vllm-ascend linux-aarch64-a3-800i-feds-2 linux-aarch64-a3-800i-feds-2 linux-aarch64-a3-800i-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-feds-4 linux-aarch64-a3-800i-feds-4 linux-aarch64-a3-800i-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-feds-8 linux-aarch64-a3-800i-feds-8 linux-aarch64-a3-800i-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-feds-16 linux-aarch64-a3-800i-feds-16 linux-aarch64-a3-800i-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-feds-high-2 linux-aarch64-a3-800i-feds-high-2 linux-aarch64-a3-800i-fed-high-2 linux-aarch64-a3-800i-high-2 linux-aarch64-a3-800i-feds-high-4 linux-aarch64-a3-800i-feds-high-4 linux-aarch64-a3-800i-fed-high-4 linux-aarch64-a3-800i-high-4 linux-aarch64-a3-800i-feds-high-8 linux-aarch64-a3-800i-feds-high-8 linux-aarch64-a3-800i-fed-high-8 linux-aarch64-a3-800i-high-8 linux-aarch64-a3-800i-feds-high-16 linux-aarch64-a3-800i-feds-high-16 linux-aarch64-a3-800i-fed-high-16 linux-aarch64-a3-800i-high-16 linux-aarch64-a3-vllm-ascend-fed-2 linux-aarch64-a3-vllm-ascend-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-vllm-ascend-fed-4 linux-aarch64-a3-vllm-ascend-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-vllm-ascend-fed-8 linux-aarch64-a3-vllm-ascend-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-vllm-ascend-fed-16 linux-aarch64-a3-vllm-ascend-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-800i-feds-nightly-2 linux-aarch64-a3-800i-feds-nightly-2 linux-aarch64-a3-800i-fed-nightly-2 linux-aarch64-a3-800i-nightly-2 linux-aarch64-a3-800i-feds-nightly-4 linux-aarch64-a3-800i-feds-nightly-4 linux-aarch64-a3-800i-fed-nightly-4 linux-aarch64-a3-800i-nightly-4 linux-aarch64-a3-800i-feds-nightly-8 linux-aarch64-a3-800i-feds-nightly-8 linux-aarch64-a3-800i-fed-nightly-8 linux-aarch64-a3-800i-nightly-8 linux-aarch64-a3-800i-feds-nightly-16 linux-aarch64-a3-800i-feds-nightly-16 linux-aarch64-a3-800i-fed-nightly-16 linux-aarch64-a3-800i-nightly-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-project/vllm-ascend</span>
          <span class="project-count">16 labels</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-project/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-2 + linux-aarch64-a3-800i-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-4 + linux-aarch64-a3-800i-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-8 + linux-aarch64-a3-800i-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-16 + linux-aarch64-a3-800i-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-high-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-high-2 + linux-aarch64-a3-800i-fed-high-2 + linux-aarch64-a3-800i-high-2; scale set: linux-aarch64-a3-800i-feds-high-2"><span class="machine-label">linux-aarch64-a3-800i-high-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-high-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-high-4 + linux-aarch64-a3-800i-fed-high-4 + linux-aarch64-a3-800i-high-4; scale set: linux-aarch64-a3-800i-feds-high-4"><span class="machine-label">linux-aarch64-a3-800i-high-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-high-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-high-8 + linux-aarch64-a3-800i-fed-high-8 + linux-aarch64-a3-800i-high-8; scale set: linux-aarch64-a3-800i-feds-high-8"><span class="machine-label">linux-aarch64-a3-800i-high-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-high-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-high-16 + linux-aarch64-a3-800i-fed-high-16 + linux-aarch64-a3-800i-high-16; scale set: linux-aarch64-a3-800i-feds-high-16"><span class="machine-label">linux-aarch64-a3-800i-high-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-vllm-ascend-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-vllm-ascend-fed-2 + linux-aarch64-a3-2; scale set: linux-aarch64-a3-vllm-ascend-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-vllm-ascend-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-vllm-ascend-fed-4 + linux-aarch64-a3-4; scale set: linux-aarch64-a3-vllm-ascend-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-vllm-ascend-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-vllm-ascend-fed-8 + linux-aarch64-a3-8; scale set: linux-aarch64-a3-vllm-ascend-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-vllm-ascend-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-vllm-ascend-fed-16 + linux-aarch64-a3-16; scale set: linux-aarch64-a3-vllm-ascend-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-nightly-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-nightly-2 + linux-aarch64-a3-800i-fed-nightly-2 + linux-aarch64-a3-800i-nightly-2; scale set: linux-aarch64-a3-800i-feds-nightly-2"><span class="machine-label">linux-aarch64-a3-800i-nightly-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-nightly-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-nightly-4 + linux-aarch64-a3-800i-fed-nightly-4 + linux-aarch64-a3-800i-nightly-4; scale set: linux-aarch64-a3-800i-feds-nightly-4"><span class="machine-label">linux-aarch64-a3-800i-nightly-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-nightly-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-nightly-8 + linux-aarch64-a3-800i-fed-nightly-8 + linux-aarch64-a3-800i-nightly-8; scale set: linux-aarch64-a3-800i-feds-nightly-8"><span class="machine-label">linux-aarch64-a3-800i-nightly-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-nightly-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-nightly-16 + linux-aarch64-a3-800i-fed-nightly-16 + linux-aarch64-a3-800i-nightly-16; scale set: linux-aarch64-a3-800i-feds-nightly-16"><span class="machine-label">linux-aarch64-a3-800i-nightly-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
  </div>
</div>

<div class="cluster-card" data-name="karc">
  <div class="cluster-card-header">
    <span class="cluster-name">karc</span>
    <span class="cluster-meta">9 projects · 162 labels</span>
  </div>
  <div class="cluster-body">
    <div class="project-row" data-search="Ascend/pytorch Ascend/pytorch linux-aarch64-a3-800i-pytorch-feds-2 linux-aarch64-a3-800i-pytorch-feds-2 linux-aarch64-a3-800i-pytorch-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-pytorch-feds-4 linux-aarch64-a3-800i-pytorch-feds-4 linux-aarch64-a3-800i-pytorch-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-pytorch-feds-8 linux-aarch64-a3-800i-pytorch-feds-8 linux-aarch64-a3-800i-pytorch-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-pytorch-feds-16 linux-aarch64-a3-800i-pytorch-feds-16 linux-aarch64-a3-800i-pytorch-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-pytorch-karc-feds-2 linux-aarch64-a3-800i-pytorch-karc-feds-2 linux-aarch64-a3-800i-pytorch-karc-fed-2 linux-aarch64-a3-800i-pytorch-karc-feds-4 linux-aarch64-a3-800i-pytorch-karc-feds-4 linux-aarch64-a3-800i-pytorch-karc-fed-4 linux-aarch64-a3-800i-pytorch-karc-feds-8 linux-aarch64-a3-800i-pytorch-karc-feds-8 linux-aarch64-a3-800i-pytorch-karc-fed-8 linux-aarch64-a3-800i-pytorch-karc-feds-16 linux-aarch64-a3-800i-pytorch-karc-feds-16 linux-aarch64-a3-800i-pytorch-karc-fed-16 linux-aarch64-a3-800i-pytorch-test-feds-16 linux-aarch64-a3-800i-pytorch-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/pytorch</span>
          <span class="project-count">9 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/pytorch" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-feds-2 + linux-aarch64-a3-800i-pytorch-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-pytorch-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-feds-4 + linux-aarch64-a3-800i-pytorch-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-pytorch-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-feds-8 + linux-aarch64-a3-800i-pytorch-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-pytorch-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-feds-16 + linux-aarch64-a3-800i-pytorch-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-pytorch-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-karc-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-karc-feds-2 + linux-aarch64-a3-800i-pytorch-karc-fed-2; scale set: linux-aarch64-a3-800i-pytorch-karc-feds-2"><span class="machine-label">linux-aarch64-a3-800i-pytorch-karc-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-karc-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-karc-feds-4 + linux-aarch64-a3-800i-pytorch-karc-fed-4; scale set: linux-aarch64-a3-800i-pytorch-karc-feds-4"><span class="machine-label">linux-aarch64-a3-800i-pytorch-karc-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-karc-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-karc-feds-8 + linux-aarch64-a3-800i-pytorch-karc-fed-8; scale set: linux-aarch64-a3-800i-pytorch-karc-feds-8"><span class="machine-label">linux-aarch64-a3-800i-pytorch-karc-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-karc-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-karc-feds-16 + linux-aarch64-a3-800i-pytorch-karc-fed-16; scale set: linux-aarch64-a3-800i-pytorch-karc-feds-16"><span class="machine-label">linux-aarch64-a3-800i-pytorch-karc-fed-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-test-feds-16; scale set: linux-aarch64-a3-800i-pytorch-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-pytorch-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="nv-action/vllm-benchmarks nv-action/vllm-benchmarks linux-aarch64-a2-1-vllm-bench-p1 linux-aarch64-a2-1-vllm-bench-p1 linux-aarch64-a2-1 prior=1 linux-aarch64-a2-1-vllm-bench-p2 linux-aarch64-a2-1-vllm-bench-p2 linux-aarch64-a2-1 prior=2 linux-aarch64-a2-1-vllm-bench-p3 linux-aarch64-a2-1-vllm-bench-p3 linux-aarch64-a2-1 prior=3 linux-aarch64-a2-1-vllm-bench-p4 linux-aarch64-a2-1-vllm-bench-p4 linux-aarch64-a2-1 prior=4 linux-aarch64-a2-1-vllm-bench-p5 linux-aarch64-a2-1-vllm-bench-p5 linux-aarch64-a2-1 prior=5 linux-aarch64-a2-1-vllm-bench-p6 linux-aarch64-a2-1-vllm-bench-p6 linux-aarch64-a2-1 prior=6 linux-aarch64-a2-1-vllm-bench-p7 linux-aarch64-a2-1-vllm-bench-p7 linux-aarch64-a2-1 prior=7 linux-aarch64-a2-1-vllm-bench-p8 linux-aarch64-a2-1-vllm-bench-p8 linux-aarch64-a2-1 prior=8 linux-aarch64-a2-1-vllm-bench-p9 linux-aarch64-a2-1-vllm-bench-p9 linux-aarch64-a2-1 prior=9 linux-aarch64-a2-2-vllm-bench-p1 linux-aarch64-a2-2-vllm-bench-p1 linux-aarch64-a2-2 prior=1 linux-aarch64-a2-2-vllm-bench-p2 linux-aarch64-a2-2-vllm-bench-p2 linux-aarch64-a2-2 prior=2 linux-aarch64-a2-2-vllm-bench-p3 linux-aarch64-a2-2-vllm-bench-p3 linux-aarch64-a2-2 prior=3 linux-aarch64-a2-2-vllm-bench-p4 linux-aarch64-a2-2-vllm-bench-p4 linux-aarch64-a2-2 prior=4 linux-aarch64-a2-2-vllm-bench-p5 linux-aarch64-a2-2-vllm-bench-p5 linux-aarch64-a2-2 prior=5 linux-aarch64-a2-2-vllm-bench-p6 linux-aarch64-a2-2-vllm-bench-p6 linux-aarch64-a2-2 prior=6 linux-aarch64-a2-2-vllm-bench-p7 linux-aarch64-a2-2-vllm-bench-p7 linux-aarch64-a2-2 prior=7 linux-aarch64-a2-2-vllm-bench-p8 linux-aarch64-a2-2-vllm-bench-p8 linux-aarch64-a2-2 prior=8 linux-aarch64-a2-2-vllm-bench-p9 linux-aarch64-a2-2-vllm-bench-p9 linux-aarch64-a2-2 prior=9 linux-aarch64-a2-4-vllm-bench-p1 linux-aarch64-a2-4-vllm-bench-p1 linux-aarch64-a2-4 prior=1 linux-aarch64-a2-4-vllm-bench-p2 linux-aarch64-a2-4-vllm-bench-p2 linux-aarch64-a2-4 prior=2 linux-aarch64-a2-4-vllm-bench-p3 linux-aarch64-a2-4-vllm-bench-p3 linux-aarch64-a2-4 prior=3 linux-aarch64-a2-4-vllm-bench-p4 linux-aarch64-a2-4-vllm-bench-p4 linux-aarch64-a2-4 prior=4 linux-aarch64-a2-4-vllm-bench-p5 linux-aarch64-a2-4-vllm-bench-p5 linux-aarch64-a2-4 prior=5 linux-aarch64-a2-4-vllm-bench-p6 linux-aarch64-a2-4-vllm-bench-p6 linux-aarch64-a2-4 prior=6 linux-aarch64-a2-4-vllm-bench-p7 linux-aarch64-a2-4-vllm-bench-p7 linux-aarch64-a2-4 prior=7 linux-aarch64-a2-4-vllm-bench-p8 linux-aarch64-a2-4-vllm-bench-p8 linux-aarch64-a2-4 prior=8 linux-aarch64-a2-4-vllm-bench-p9 linux-aarch64-a2-4-vllm-bench-p9 linux-aarch64-a2-4 prior=9 linux-aarch64-a2-8-vllm-bench-p1 linux-aarch64-a2-8-vllm-bench-p1 linux-aarch64-a2-8 prior=1 linux-aarch64-a2-8-vllm-bench-p2 linux-aarch64-a2-8-vllm-bench-p2 linux-aarch64-a2-8 prior=2 linux-aarch64-a2-8-vllm-bench-p3 linux-aarch64-a2-8-vllm-bench-p3 linux-aarch64-a2-8 prior=3 linux-aarch64-a2-8-vllm-bench-p4 linux-aarch64-a2-8-vllm-bench-p4 linux-aarch64-a2-8 prior=4 linux-aarch64-a2-8-vllm-bench-p5 linux-aarch64-a2-8-vllm-bench-p5 linux-aarch64-a2-8 prior=5 linux-aarch64-a2-8-vllm-bench-p6 linux-aarch64-a2-8-vllm-bench-p6 linux-aarch64-a2-8 prior=6 linux-aarch64-a2-8-vllm-bench-p7 linux-aarch64-a2-8-vllm-bench-p7 linux-aarch64-a2-8 prior=7 linux-aarch64-a2-8-vllm-bench-p8 linux-aarch64-a2-8-vllm-bench-p8 linux-aarch64-a2-8 prior=8 linux-aarch64-a2-8-vllm-bench-p9 linux-aarch64-a2-8-vllm-bench-p9 linux-aarch64-a2-8 prior=9 linux-aarch64-a2-1-vllm-bench-p10 linux-aarch64-a2-1-vllm-bench-p10 linux-aarch64-a2-1 prior=10 linux-aarch64-a2-2-vllm-bench-p10 linux-aarch64-a2-2-vllm-bench-p10 linux-aarch64-a2-2 prior=10 linux-aarch64-a2-4-vllm-bench-p10 linux-aarch64-a2-4-vllm-bench-p10 linux-aarch64-a2-4 prior=10 linux-aarch64-a2-8-vllm-bench-p10 linux-aarch64-a2-8-vllm-bench-p10 linux-aarch64-a2-8 prior=10 linux-aarch64-a2b3-1-vllm-bench-p1 linux-aarch64-a2b3-1-vllm-bench-p1 linux-aarch64-a2b3-1 prior=1 linux-aarch64-a2b3-1-vllm-bench-p2 linux-aarch64-a2b3-1-vllm-bench-p2 linux-aarch64-a2b3-1 prior=2 linux-aarch64-a2b3-1-vllm-bench-p3 linux-aarch64-a2b3-1-vllm-bench-p3 linux-aarch64-a2b3-1 prior=3 linux-aarch64-a2b3-1-vllm-bench-p4 linux-aarch64-a2b3-1-vllm-bench-p4 linux-aarch64-a2b3-1 prior=4 linux-aarch64-a2b3-1-vllm-bench-p5 linux-aarch64-a2b3-1-vllm-bench-p5 linux-aarch64-a2b3-1 prior=5 linux-aarch64-a2b3-1-vllm-bench-p6 linux-aarch64-a2b3-1-vllm-bench-p6 linux-aarch64-a2b3-1 prior=6 linux-aarch64-a2b3-1-vllm-bench-p7 linux-aarch64-a2b3-1-vllm-bench-p7 linux-aarch64-a2b3-1 prior=7 linux-aarch64-a2b3-1-vllm-bench-p8 linux-aarch64-a2b3-1-vllm-bench-p8 linux-aarch64-a2b3-1 prior=8 linux-aarch64-a2b3-1-vllm-bench-p9 linux-aarch64-a2b3-1-vllm-bench-p9 linux-aarch64-a2b3-1 prior=9 linux-aarch64-a2b3-2-vllm-bench-p1 linux-aarch64-a2b3-2-vllm-bench-p1 linux-aarch64-a2b3-2 prior=1 linux-aarch64-a2b3-2-vllm-bench-p2 linux-aarch64-a2b3-2-vllm-bench-p2 linux-aarch64-a2b3-2 prior=2 linux-aarch64-a2b3-2-vllm-bench-p3 linux-aarch64-a2b3-2-vllm-bench-p3 linux-aarch64-a2b3-2 prior=3 linux-aarch64-a2b3-2-vllm-bench-p4 linux-aarch64-a2b3-2-vllm-bench-p4 linux-aarch64-a2b3-2 prior=4 linux-aarch64-a2b3-2-vllm-bench-p5 linux-aarch64-a2b3-2-vllm-bench-p5 linux-aarch64-a2b3-2 prior=5 linux-aarch64-a2b3-2-vllm-bench-p6 linux-aarch64-a2b3-2-vllm-bench-p6 linux-aarch64-a2b3-2 prior=6 linux-aarch64-a2b3-2-vllm-bench-p7 linux-aarch64-a2b3-2-vllm-bench-p7 linux-aarch64-a2b3-2 prior=7 linux-aarch64-a2b3-2-vllm-bench-p8 linux-aarch64-a2b3-2-vllm-bench-p8 linux-aarch64-a2b3-2 prior=8 linux-aarch64-a2b3-2-vllm-bench-p9 linux-aarch64-a2b3-2-vllm-bench-p9 linux-aarch64-a2b3-2 prior=9 linux-aarch64-a2b3-4-vllm-bench-p1 linux-aarch64-a2b3-4-vllm-bench-p1 linux-aarch64-a2b3-4 prior=1 linux-aarch64-a2b3-4-vllm-bench-p2 linux-aarch64-a2b3-4-vllm-bench-p2 linux-aarch64-a2b3-4 prior=2 linux-aarch64-a2b3-4-vllm-bench-p3 linux-aarch64-a2b3-4-vllm-bench-p3 linux-aarch64-a2b3-4 prior=3 linux-aarch64-a2b3-4-vllm-bench-p4 linux-aarch64-a2b3-4-vllm-bench-p4 linux-aarch64-a2b3-4 prior=4 linux-aarch64-a2b3-4-vllm-bench-p5 linux-aarch64-a2b3-4-vllm-bench-p5 linux-aarch64-a2b3-4 prior=5 linux-aarch64-a2b3-4-vllm-bench-p6 linux-aarch64-a2b3-4-vllm-bench-p6 linux-aarch64-a2b3-4 prior=6 linux-aarch64-a2b3-4-vllm-bench-p7 linux-aarch64-a2b3-4-vllm-bench-p7 linux-aarch64-a2b3-4 prior=7 linux-aarch64-a2b3-4-vllm-bench-p8 linux-aarch64-a2b3-4-vllm-bench-p8 linux-aarch64-a2b3-4 prior=8 linux-aarch64-a2b3-4-vllm-bench-p9 linux-aarch64-a2b3-4-vllm-bench-p9 linux-aarch64-a2b3-4 prior=9 linux-aarch64-a2b3-8-vllm-bench-p1 linux-aarch64-a2b3-8-vllm-bench-p1 linux-aarch64-a2b3-8 prior=1 linux-aarch64-a2b3-8-vllm-bench-p2 linux-aarch64-a2b3-8-vllm-bench-p2 linux-aarch64-a2b3-8 prior=2 linux-aarch64-a2b3-8-vllm-bench-p3 linux-aarch64-a2b3-8-vllm-bench-p3 linux-aarch64-a2b3-8 prior=3 linux-aarch64-a2b3-8-vllm-bench-p4 linux-aarch64-a2b3-8-vllm-bench-p4 linux-aarch64-a2b3-8 prior=4 linux-aarch64-a2b3-8-vllm-bench-p5 linux-aarch64-a2b3-8-vllm-bench-p5 linux-aarch64-a2b3-8 prior=5 linux-aarch64-a2b3-8-vllm-bench-p6 linux-aarch64-a2b3-8-vllm-bench-p6 linux-aarch64-a2b3-8 prior=6 linux-aarch64-a2b3-8-vllm-bench-p7 linux-aarch64-a2b3-8-vllm-bench-p7 linux-aarch64-a2b3-8 prior=7 linux-aarch64-a2b3-8-vllm-bench-p8 linux-aarch64-a2b3-8-vllm-bench-p8 linux-aarch64-a2b3-8 prior=8 linux-aarch64-a2b3-8-vllm-bench-p9 linux-aarch64-a2b3-8-vllm-bench-p9 linux-aarch64-a2b3-8 prior=9 linux-aarch64-a2b3-1-vllm-bench-p10 linux-aarch64-a2b3-1-vllm-bench-p10 linux-aarch64-a2b3-1 prior=10 linux-aarch64-a2b3-2-vllm-bench-p10 linux-aarch64-a2b3-2-vllm-bench-p10 linux-aarch64-a2b3-2 prior=10 linux-aarch64-a2b3-4-vllm-bench-p10 linux-aarch64-a2b3-4-vllm-bench-p10 linux-aarch64-a2b3-4 prior=10 linux-aarch64-a2b3-8-vllm-bench-p10 linux-aarch64-a2b3-8-vllm-bench-p10 linux-aarch64-a2b3-8 prior=10">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">nv-action/vllm-benchmarks</span>
          <span class="project-count">80 labels</span>
        </button>
        <a class="project-link" href="https://github.com/nv-action/vllm-benchmarks" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p1 + linux-aarch64-a2-1 + prior=1; scale set: linux-aarch64-a2-1-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p2 + linux-aarch64-a2-1 + prior=2; scale set: linux-aarch64-a2-1-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p3 + linux-aarch64-a2-1 + prior=3; scale set: linux-aarch64-a2-1-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p4 + linux-aarch64-a2-1 + prior=4; scale set: linux-aarch64-a2-1-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p5 + linux-aarch64-a2-1 + prior=5; scale set: linux-aarch64-a2-1-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p6 + linux-aarch64-a2-1 + prior=6; scale set: linux-aarch64-a2-1-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p7 + linux-aarch64-a2-1 + prior=7; scale set: linux-aarch64-a2-1-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p8 + linux-aarch64-a2-1 + prior=8; scale set: linux-aarch64-a2-1-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p9 + linux-aarch64-a2-1 + prior=9; scale set: linux-aarch64-a2-1-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p1 + linux-aarch64-a2-2 + prior=1; scale set: linux-aarch64-a2-2-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p2 + linux-aarch64-a2-2 + prior=2; scale set: linux-aarch64-a2-2-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p3 + linux-aarch64-a2-2 + prior=3; scale set: linux-aarch64-a2-2-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p4 + linux-aarch64-a2-2 + prior=4; scale set: linux-aarch64-a2-2-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p5 + linux-aarch64-a2-2 + prior=5; scale set: linux-aarch64-a2-2-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p6 + linux-aarch64-a2-2 + prior=6; scale set: linux-aarch64-a2-2-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p7 + linux-aarch64-a2-2 + prior=7; scale set: linux-aarch64-a2-2-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p8 + linux-aarch64-a2-2 + prior=8; scale set: linux-aarch64-a2-2-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p9 + linux-aarch64-a2-2 + prior=9; scale set: linux-aarch64-a2-2-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p1 + linux-aarch64-a2-4 + prior=1; scale set: linux-aarch64-a2-4-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p2 + linux-aarch64-a2-4 + prior=2; scale set: linux-aarch64-a2-4-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p3 + linux-aarch64-a2-4 + prior=3; scale set: linux-aarch64-a2-4-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p4 + linux-aarch64-a2-4 + prior=4; scale set: linux-aarch64-a2-4-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p5 + linux-aarch64-a2-4 + prior=5; scale set: linux-aarch64-a2-4-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p6 + linux-aarch64-a2-4 + prior=6; scale set: linux-aarch64-a2-4-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p7 + linux-aarch64-a2-4 + prior=7; scale set: linux-aarch64-a2-4-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p8 + linux-aarch64-a2-4 + prior=8; scale set: linux-aarch64-a2-4-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p9 + linux-aarch64-a2-4 + prior=9; scale set: linux-aarch64-a2-4-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p1 + linux-aarch64-a2-8 + prior=1; scale set: linux-aarch64-a2-8-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p2 + linux-aarch64-a2-8 + prior=2; scale set: linux-aarch64-a2-8-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p3 + linux-aarch64-a2-8 + prior=3; scale set: linux-aarch64-a2-8-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p4 + linux-aarch64-a2-8 + prior=4; scale set: linux-aarch64-a2-8-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p5 + linux-aarch64-a2-8 + prior=5; scale set: linux-aarch64-a2-8-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p6 + linux-aarch64-a2-8 + prior=6; scale set: linux-aarch64-a2-8-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p7 + linux-aarch64-a2-8 + prior=7; scale set: linux-aarch64-a2-8-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p8 + linux-aarch64-a2-8 + prior=8; scale set: linux-aarch64-a2-8-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p9 + linux-aarch64-a2-8 + prior=9; scale set: linux-aarch64-a2-8-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p10 + linux-aarch64-a2-1 + prior=10; scale set: linux-aarch64-a2-1-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p10 + linux-aarch64-a2-2 + prior=10; scale set: linux-aarch64-a2-2-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p10 + linux-aarch64-a2-4 + prior=10; scale set: linux-aarch64-a2-4-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p10 + linux-aarch64-a2-8 + prior=10; scale set: linux-aarch64-a2-8-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p1 + linux-aarch64-a2b3-1 + prior=1; scale set: linux-aarch64-a2b3-1-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p2 + linux-aarch64-a2b3-1 + prior=2; scale set: linux-aarch64-a2b3-1-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p3 + linux-aarch64-a2b3-1 + prior=3; scale set: linux-aarch64-a2b3-1-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p4 + linux-aarch64-a2b3-1 + prior=4; scale set: linux-aarch64-a2b3-1-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p5 + linux-aarch64-a2b3-1 + prior=5; scale set: linux-aarch64-a2b3-1-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p6 + linux-aarch64-a2b3-1 + prior=6; scale set: linux-aarch64-a2b3-1-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p7 + linux-aarch64-a2b3-1 + prior=7; scale set: linux-aarch64-a2b3-1-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p8 + linux-aarch64-a2b3-1 + prior=8; scale set: linux-aarch64-a2b3-1-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p9 + linux-aarch64-a2b3-1 + prior=9; scale set: linux-aarch64-a2b3-1-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p1 + linux-aarch64-a2b3-2 + prior=1; scale set: linux-aarch64-a2b3-2-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p2 + linux-aarch64-a2b3-2 + prior=2; scale set: linux-aarch64-a2b3-2-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p3 + linux-aarch64-a2b3-2 + prior=3; scale set: linux-aarch64-a2b3-2-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p4 + linux-aarch64-a2b3-2 + prior=4; scale set: linux-aarch64-a2b3-2-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p5 + linux-aarch64-a2b3-2 + prior=5; scale set: linux-aarch64-a2b3-2-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p6 + linux-aarch64-a2b3-2 + prior=6; scale set: linux-aarch64-a2b3-2-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p7 + linux-aarch64-a2b3-2 + prior=7; scale set: linux-aarch64-a2b3-2-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p8 + linux-aarch64-a2b3-2 + prior=8; scale set: linux-aarch64-a2b3-2-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p9 + linux-aarch64-a2b3-2 + prior=9; scale set: linux-aarch64-a2b3-2-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p1 + linux-aarch64-a2b3-4 + prior=1; scale set: linux-aarch64-a2b3-4-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p2 + linux-aarch64-a2b3-4 + prior=2; scale set: linux-aarch64-a2b3-4-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p3 + linux-aarch64-a2b3-4 + prior=3; scale set: linux-aarch64-a2b3-4-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p4 + linux-aarch64-a2b3-4 + prior=4; scale set: linux-aarch64-a2b3-4-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p5 + linux-aarch64-a2b3-4 + prior=5; scale set: linux-aarch64-a2b3-4-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p6 + linux-aarch64-a2b3-4 + prior=6; scale set: linux-aarch64-a2b3-4-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p7 + linux-aarch64-a2b3-4 + prior=7; scale set: linux-aarch64-a2b3-4-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p8 + linux-aarch64-a2b3-4 + prior=8; scale set: linux-aarch64-a2b3-4-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p9 + linux-aarch64-a2b3-4 + prior=9; scale set: linux-aarch64-a2b3-4-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p1 + linux-aarch64-a2b3-8 + prior=1; scale set: linux-aarch64-a2b3-8-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p2 + linux-aarch64-a2b3-8 + prior=2; scale set: linux-aarch64-a2b3-8-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p3 + linux-aarch64-a2b3-8 + prior=3; scale set: linux-aarch64-a2b3-8-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p4 + linux-aarch64-a2b3-8 + prior=4; scale set: linux-aarch64-a2b3-8-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p5 + linux-aarch64-a2b3-8 + prior=5; scale set: linux-aarch64-a2b3-8-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p6 + linux-aarch64-a2b3-8 + prior=6; scale set: linux-aarch64-a2b3-8-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p7 + linux-aarch64-a2b3-8 + prior=7; scale set: linux-aarch64-a2b3-8-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p8 + linux-aarch64-a2b3-8 + prior=8; scale set: linux-aarch64-a2b3-8-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p9 + linux-aarch64-a2b3-8 + prior=9; scale set: linux-aarch64-a2b3-8-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p10 + linux-aarch64-a2b3-1 + prior=10; scale set: linux-aarch64-a2b3-1-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p10 + linux-aarch64-a2b3-2 + prior=10; scale set: linux-aarch64-a2b3-2-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p10 + linux-aarch64-a2b3-4 + prior=10; scale set: linux-aarch64-a2b3-4-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p10 + linux-aarch64-a2b3-8 + prior=10; scale set: linux-aarch64-a2b3-8-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sglang sgl-project/sglang linux-aarch64-a3-800i-sglang-karc-feds-2 linux-aarch64-a3-800i-sglang-karc-feds-2 linux-aarch64-a3-800i-sglang-karc-fed-2 linux-aarch64-a3-800i-sglang-karc-feds-4 linux-aarch64-a3-800i-sglang-karc-feds-4 linux-aarch64-a3-800i-sglang-karc-fed-4 linux-aarch64-a3-800i-sglang-karc-feds-8 linux-aarch64-a3-800i-sglang-karc-feds-8 linux-aarch64-a3-800i-sglang-karc-fed-8 linux-aarch64-a3-800i-sglang-karc-feds-16 linux-aarch64-a3-800i-sglang-karc-feds-16 linux-aarch64-a3-800i-sglang-karc-fed-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sglang</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-karc-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-karc-feds-2 + linux-aarch64-a3-800i-sglang-karc-fed-2; scale set: linux-aarch64-a3-800i-sglang-karc-feds-2"><span class="machine-label">linux-aarch64-a3-800i-sglang-karc-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-karc-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-karc-feds-4 + linux-aarch64-a3-800i-sglang-karc-fed-4; scale set: linux-aarch64-a3-800i-sglang-karc-feds-4"><span class="machine-label">linux-aarch64-a3-800i-sglang-karc-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-karc-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-karc-feds-8 + linux-aarch64-a3-800i-sglang-karc-fed-8; scale set: linux-aarch64-a3-800i-sglang-karc-feds-8"><span class="machine-label">linux-aarch64-a3-800i-sglang-karc-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-karc-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-karc-feds-16 + linux-aarch64-a3-800i-sglang-karc-fed-16; scale set: linux-aarch64-a3-800i-sglang-karc-feds-16"><span class="machine-label">linux-aarch64-a3-800i-sglang-karc-fed-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="triton-lang/triton-ascend triton-lang/triton-ascend linux-aarch64-a3-800i-triton-feds-2 linux-aarch64-a3-800i-triton-feds-2 linux-aarch64-a3-800i-triton-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-triton-feds-4 linux-aarch64-a3-800i-triton-feds-4 linux-aarch64-a3-800i-triton-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-triton-feds-8 linux-aarch64-a3-800i-triton-feds-8 linux-aarch64-a3-800i-triton-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-triton-feds-16 linux-aarch64-a3-800i-triton-feds-16 linux-aarch64-a3-800i-triton-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-triton-karc-feds-2 linux-aarch64-a3-800i-triton-karc-feds-2 linux-aarch64-a3-800i-triton-karc-fed-2 linux-aarch64-a3-800i-triton-karc-feds-4 linux-aarch64-a3-800i-triton-karc-feds-4 linux-aarch64-a3-800i-triton-karc-fed-4 linux-aarch64-a3-800i-triton-karc-feds-8 linux-aarch64-a3-800i-triton-karc-feds-8 linux-aarch64-a3-800i-triton-karc-fed-8 linux-aarch64-a3-800i-triton-karc-feds-16 linux-aarch64-a3-800i-triton-karc-feds-16 linux-aarch64-a3-800i-triton-karc-fed-16 linux-aarch64-a3-800i-triton-test-feds-16 linux-aarch64-a3-800i-triton-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">triton-lang/triton-ascend</span>
          <span class="project-count">9 labels</span>
        </button>
        <a class="project-link" href="https://github.com/triton-lang/triton-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-feds-2 + linux-aarch64-a3-800i-triton-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-triton-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-feds-4 + linux-aarch64-a3-800i-triton-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-triton-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-feds-8 + linux-aarch64-a3-800i-triton-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-triton-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-feds-16 + linux-aarch64-a3-800i-triton-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-triton-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-karc-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-karc-feds-2 + linux-aarch64-a3-800i-triton-karc-fed-2; scale set: linux-aarch64-a3-800i-triton-karc-feds-2"><span class="machine-label">linux-aarch64-a3-800i-triton-karc-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-karc-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-karc-feds-4 + linux-aarch64-a3-800i-triton-karc-fed-4; scale set: linux-aarch64-a3-800i-triton-karc-feds-4"><span class="machine-label">linux-aarch64-a3-800i-triton-karc-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-karc-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-karc-feds-8 + linux-aarch64-a3-800i-triton-karc-fed-8; scale set: linux-aarch64-a3-800i-triton-karc-feds-8"><span class="machine-label">linux-aarch64-a3-800i-triton-karc-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-karc-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-karc-feds-16 + linux-aarch64-a3-800i-triton-karc-fed-16; scale set: linux-aarch64-a3-800i-triton-karc-feds-16"><span class="machine-label">linux-aarch64-a3-800i-triton-karc-fed-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-test-feds-16; scale set: linux-aarch64-a3-800i-triton-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-triton-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/rl-insight verl-project/rl-insight linux-aarch64-a3-800i-rl-insight-feds-2 linux-aarch64-a3-800i-rl-insight-feds-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-rl-insight-feds-4 linux-aarch64-a3-800i-rl-insight-feds-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-rl-insight-feds-8 linux-aarch64-a3-800i-rl-insight-feds-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-rl-insight-feds-16 linux-aarch64-a3-800i-rl-insight-feds-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/rl-insight</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/rl-insight" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-rl-insight-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-rl-insight-feds-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-rl-insight-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-rl-insight-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-rl-insight-feds-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-rl-insight-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-rl-insight-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-rl-insight-feds-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-rl-insight-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-rl-insight-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-rl-insight-feds-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-rl-insight-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl verl-project/verl linux-aarch64-a3-verl-feds-2 linux-aarch64-a3-verl-feds-2 linux-aarch64-a3-2 linux-aarch64-a3-verl-feds-4 linux-aarch64-a3-verl-feds-4 linux-aarch64-a3-4 linux-aarch64-a3-verl-feds-8 linux-aarch64-a3-verl-feds-8 linux-aarch64-a3-8 linux-aarch64-a3-verl-feds-16 linux-aarch64-a3-verl-feds-16 linux-aarch64-a3-16 linux-aarch64-a3-800i-verl-feds-2 linux-aarch64-a3-800i-verl-feds-2 linux-aarch64-a3-800i-verl-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-verl-feds-4 linux-aarch64-a3-800i-verl-feds-4 linux-aarch64-a3-800i-verl-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-verl-feds-8 linux-aarch64-a3-800i-verl-feds-8 linux-aarch64-a3-800i-verl-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-verl-feds-16 linux-aarch64-a3-800i-verl-feds-16 linux-aarch64-a3-800i-verl-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-verl-karc-feds-2 linux-aarch64-a3-800i-verl-karc-feds-2 linux-aarch64-a3-800i-verl-karc-feds-4 linux-aarch64-a3-800i-verl-karc-feds-4 linux-aarch64-a3-800i-verl-karc-feds-8 linux-aarch64-a3-800i-verl-karc-feds-8 linux-aarch64-a3-800i-verl-karc-feds-16 linux-aarch64-a3-800i-verl-karc-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl</span>
          <span class="project-count">12 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-2 + linux-aarch64-a3-2; scale set: linux-aarch64-a3-verl-feds-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-4 + linux-aarch64-a3-4; scale set: linux-aarch64-a3-verl-feds-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-8 + linux-aarch64-a3-8; scale set: linux-aarch64-a3-verl-feds-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-16 + linux-aarch64-a3-16; scale set: linux-aarch64-a3-verl-feds-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-feds-2 + linux-aarch64-a3-800i-verl-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-verl-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-feds-4 + linux-aarch64-a3-800i-verl-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-verl-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-feds-8 + linux-aarch64-a3-800i-verl-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-verl-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-feds-16 + linux-aarch64-a3-800i-verl-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-verl-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-karc-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-karc-feds-2; scale set: linux-aarch64-a3-800i-verl-karc-feds-2"><span class="machine-label">linux-aarch64-a3-800i-verl-karc-feds-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-karc-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-karc-feds-4; scale set: linux-aarch64-a3-800i-verl-karc-feds-4"><span class="machine-label">linux-aarch64-a3-800i-verl-karc-feds-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-karc-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-karc-feds-8; scale set: linux-aarch64-a3-800i-verl-karc-feds-8"><span class="machine-label">linux-aarch64-a3-800i-verl-karc-feds-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-karc-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-karc-feds-16; scale set: linux-aarch64-a3-800i-verl-karc-feds-16"><span class="machine-label">linux-aarch64-a3-800i-verl-karc-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl-SpeCo verl-project/verl-SpeCo linux-aarch64-a2b1b2b3-verl-speco-fed-1 linux-aarch64-a2b1b2b3-verl-speco-fed-1 linux-aarch64-a2b1b2b3-1 linux-aarch64-a2b1b2b3-verl-speco-fed-2 linux-aarch64-a2b1b2b3-verl-speco-fed-2 linux-aarch64-a2b1b2b3-2 linux-aarch64-a2b1b2b3-verl-speco-fed-4 linux-aarch64-a2b1b2b3-verl-speco-fed-4 linux-aarch64-a2b1b2b3-4 linux-aarch64-a2b1b2b3-verl-speco-fed-8 linux-aarch64-a2b1b2b3-verl-speco-fed-8 linux-aarch64-a2b1b2b3-8 linux-aarch64-a2b3-verl-speco-karc-fed-1 linux-aarch64-a2b3-verl-speco-karc-fed-1 linux-aarch64-a2b3-verl-speco-karc-fed-2 linux-aarch64-a2b3-verl-speco-karc-fed-2 linux-aarch64-a2b3-verl-speco-karc-fed-4 linux-aarch64-a2b3-verl-speco-karc-fed-4 linux-aarch64-a2b3-verl-speco-karc-fed-8 linux-aarch64-a2b3-verl-speco-karc-fed-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl-SpeCo</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl-SpeCo" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2b1b2b3-verl-speco-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b2b3-verl-speco-fed-1 + linux-aarch64-a2b1b2b3-1; scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-1"><span class="machine-label">linux-aarch64-a2b1b2b3-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b2b3-verl-speco-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b2b3-verl-speco-fed-2 + linux-aarch64-a2b1b2b3-2; scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-2"><span class="machine-label">linux-aarch64-a2b1b2b3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b2b3-verl-speco-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b2b3-verl-speco-fed-4 + linux-aarch64-a2b1b2b3-4; scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-4"><span class="machine-label">linux-aarch64-a2b1b2b3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b2b3-verl-speco-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b2b3-verl-speco-fed-8 + linux-aarch64-a2b1b2b3-8; scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-8"><span class="machine-label">linux-aarch64-a2b1b2b3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-verl-speco-karc-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-verl-speco-karc-fed-1; scale set: linux-aarch64-a2b3-verl-speco-karc-fed-1"><span class="machine-label">linux-aarch64-a2b3-verl-speco-karc-fed-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-verl-speco-karc-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-verl-speco-karc-fed-2; scale set: linux-aarch64-a2b3-verl-speco-karc-fed-2"><span class="machine-label">linux-aarch64-a2b3-verl-speco-karc-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-verl-speco-karc-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-verl-speco-karc-fed-4; scale set: linux-aarch64-a2b3-verl-speco-karc-fed-4"><span class="machine-label">linux-aarch64-a2b3-verl-speco-karc-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-verl-speco-karc-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-verl-speco-karc-fed-8; scale set: linux-aarch64-a2b3-verl-speco-karc-fed-8"><span class="machine-label">linux-aarch64-a2b3-verl-speco-karc-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl-omni verl-project/verl-omni linux-aarch64-a2-omni-fed-1 linux-aarch64-a2-omni-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-omni-fed-2 linux-aarch64-a2-omni-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-omni-fed-4 linux-aarch64-a2-omni-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-omni-fed-8 linux-aarch64-a2-omni-fed-8 linux-aarch64-a2-8 linux-aarch64-a2b4-omni-fed-1 linux-aarch64-a2b4-omni-fed-1 linux-aarch64-a2b4-1 linux-aarch64-a2b4-omni-fed-2 linux-aarch64-a2b4-omni-fed-2 linux-aarch64-a2b4-2 linux-aarch64-a2b4-omni-fed-4 linux-aarch64-a2b4-omni-fed-4 linux-aarch64-a2b4-4 linux-aarch64-a2b4-omni-fed-8 linux-aarch64-a2b4-omni-fed-8 linux-aarch64-a2b4-8 linux-aarch64-a2b4-omni-karc-fed-1 linux-aarch64-a2b4-omni-karc-fed-1 linux-aarch64-a2b4-omni-karc-fed-2 linux-aarch64-a2b4-omni-karc-fed-2 linux-aarch64-a2b4-omni-karc-fed-4 linux-aarch64-a2b4-omni-karc-fed-4 linux-aarch64-a2b4-omni-karc-fed-8 linux-aarch64-a2b4-omni-karc-fed-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl-omni</span>
          <span class="project-count">12 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl-omni" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-omni-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-omni-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-omni-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-omni-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-omni-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-omni-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-omni-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-omni-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-omni-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-omni-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-omni-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-omni-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-omni-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-omni-fed-1 + linux-aarch64-a2b4-1; scale set: linux-aarch64-a2b4-omni-fed-1"><span class="machine-label">linux-aarch64-a2b4-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-omni-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-omni-fed-2 + linux-aarch64-a2b4-2; scale set: linux-aarch64-a2b4-omni-fed-2"><span class="machine-label">linux-aarch64-a2b4-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-omni-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-omni-fed-4 + linux-aarch64-a2b4-4; scale set: linux-aarch64-a2b4-omni-fed-4"><span class="machine-label">linux-aarch64-a2b4-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-omni-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-omni-fed-8 + linux-aarch64-a2b4-8; scale set: linux-aarch64-a2b4-omni-fed-8"><span class="machine-label">linux-aarch64-a2b4-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-omni-karc-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-omni-karc-fed-1; scale set: linux-aarch64-a2b4-omni-karc-fed-1"><span class="machine-label">linux-aarch64-a2b4-omni-karc-fed-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-omni-karc-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-omni-karc-fed-2; scale set: linux-aarch64-a2b4-omni-karc-fed-2"><span class="machine-label">linux-aarch64-a2b4-omni-karc-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-omni-karc-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-omni-karc-fed-4; scale set: linux-aarch64-a2b4-omni-karc-fed-4"><span class="machine-label">linux-aarch64-a2b4-omni-karc-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-omni-karc-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-omni-karc-fed-8; scale set: linux-aarch64-a2b4-omni-karc-fed-8"><span class="machine-label">linux-aarch64-a2b4-omni-karc-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-project/vllm-ascend vllm-project/vllm-ascend linux-aarch64-a2-fed-1 linux-aarch64-a2-fed-1 linux-aarch64-a2-fed-2 linux-aarch64-a2-fed-2 linux-aarch64-a2-fed-4 linux-aarch64-a2-fed-4 linux-aarch64-a2-fed-8 linux-aarch64-a2-fed-8 linux-aarch64-a2b3-fed-1 linux-aarch64-a2b3-fed-1 linux-aarch64-a2b3-1 linux-aarch64-a2b3-fed-2 linux-aarch64-a2b3-fed-2 linux-aarch64-a2b3-2 linux-aarch64-a2b3-fed-4 linux-aarch64-a2b3-fed-4 linux-aarch64-a2b3-4 linux-aarch64-a2b3-fed-8 linux-aarch64-a2b3-fed-8 linux-aarch64-a2b3-8 linux-aarch64-a2b4-fed-1 linux-aarch64-a2b4-fed-1 linux-aarch64-a2b4-fed-2 linux-aarch64-a2b4-fed-2 linux-aarch64-a2b4-fed-4 linux-aarch64-a2b4-fed-4 linux-aarch64-a2b4-fed-8 linux-aarch64-a2b4-fed-8 linux-aarch64-a2b1b3-fed-1 linux-aarch64-a2b1b3-fed-1 linux-aarch64-a2b1b3-1-hk-001 linux-aarch64-a2-1 linux-aarch64-a2b1b3-fed-2 linux-aarch64-a2b1b3-fed-2 linux-aarch64-a2b1b3-2-hk-001 linux-aarch64-a2-2 linux-aarch64-a2b1b3-fed-4 linux-aarch64-a2b1b3-fed-4 linux-aarch64-a2b1b3-4-hk-001 linux-aarch64-a2-4 linux-aarch64-a2b1b3-fed-8 linux-aarch64-a2b1b3-fed-8 linux-aarch64-a2b1b3-8-hk-001 linux-aarch64-a2-8 linux-aarch64-a2b3-karc-fed-1 linux-aarch64-a2b3-karc-fed-1 linux-aarch64-a2b3-karc-fed-2 linux-aarch64-a2b3-karc-fed-2 linux-aarch64-a2b3-karc-fed-4 linux-aarch64-a2b3-karc-fed-4 linux-aarch64-a2b3-karc-fed-8 linux-aarch64-a2b3-karc-fed-8 linux-aarch64-a3-800i-karc-feds-2 linux-aarch64-a3-800i-karc-feds-2 linux-aarch64-a3-800i-karc-fed-2 linux-aarch64-a3-800i-karc-feds-4 linux-aarch64-a3-800i-karc-feds-4 linux-aarch64-a3-800i-karc-fed-4 linux-aarch64-a3-800i-karc-feds-8 linux-aarch64-a3-800i-karc-feds-8 linux-aarch64-a3-800i-karc-fed-8 linux-aarch64-a3-800i-karc-feds-16 linux-aarch64-a3-800i-karc-feds-16 linux-aarch64-a3-800i-karc-fed-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-project/vllm-ascend</span>
          <span class="project-count">24 labels</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-project/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fed-1; scale set: linux-aarch64-a2-fed-1"><span class="machine-label">linux-aarch64-a2-fed-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fed-2; scale set: linux-aarch64-a2-fed-2"><span class="machine-label">linux-aarch64-a2-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fed-4; scale set: linux-aarch64-a2-fed-4"><span class="machine-label">linux-aarch64-a2-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fed-8; scale set: linux-aarch64-a2-fed-8"><span class="machine-label">linux-aarch64-a2-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-fed-1 + linux-aarch64-a2b3-1; scale set: linux-aarch64-a2b3-fed-1"><span class="machine-label">linux-aarch64-a2b3-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-fed-2 + linux-aarch64-a2b3-2; scale set: linux-aarch64-a2b3-fed-2"><span class="machine-label">linux-aarch64-a2b3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-fed-4 + linux-aarch64-a2b3-4; scale set: linux-aarch64-a2b3-fed-4"><span class="machine-label">linux-aarch64-a2b3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-fed-8 + linux-aarch64-a2b3-8; scale set: linux-aarch64-a2b3-fed-8"><span class="machine-label">linux-aarch64-a2b3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-fed-1; scale set: linux-aarch64-a2b4-fed-1"><span class="machine-label">linux-aarch64-a2b4-fed-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-fed-2; scale set: linux-aarch64-a2b4-fed-2"><span class="machine-label">linux-aarch64-a2b4-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-fed-4; scale set: linux-aarch64-a2b4-fed-4"><span class="machine-label">linux-aarch64-a2b4-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b4-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b4-fed-8; scale set: linux-aarch64-a2b4-fed-8"><span class="machine-label">linux-aarch64-a2b4-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b3-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b3-fed-1 + linux-aarch64-a2b1b3-1-hk-001 + linux-aarch64-a2-1; scale set: linux-aarch64-a2b1b3-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b3-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b3-fed-2 + linux-aarch64-a2b1b3-2-hk-001 + linux-aarch64-a2-2; scale set: linux-aarch64-a2b1b3-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b3-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b3-fed-4 + linux-aarch64-a2b1b3-4-hk-001 + linux-aarch64-a2-4; scale set: linux-aarch64-a2b1b3-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b3-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b3-fed-8 + linux-aarch64-a2b1b3-8-hk-001 + linux-aarch64-a2-8; scale set: linux-aarch64-a2b1b3-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-karc-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-karc-fed-1; scale set: linux-aarch64-a2b3-karc-fed-1"><span class="machine-label">linux-aarch64-a2b3-karc-fed-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-karc-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-karc-fed-2; scale set: linux-aarch64-a2b3-karc-fed-2"><span class="machine-label">linux-aarch64-a2b3-karc-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-karc-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-karc-fed-4; scale set: linux-aarch64-a2b3-karc-fed-4"><span class="machine-label">linux-aarch64-a2b3-karc-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-karc-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-karc-fed-8; scale set: linux-aarch64-a2b3-karc-fed-8"><span class="machine-label">linux-aarch64-a2b3-karc-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-karc-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-karc-feds-2 + linux-aarch64-a3-800i-karc-fed-2; scale set: linux-aarch64-a3-800i-karc-feds-2"><span class="machine-label">linux-aarch64-a3-800i-karc-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-karc-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-karc-feds-4 + linux-aarch64-a3-800i-karc-fed-4; scale set: linux-aarch64-a3-800i-karc-feds-4"><span class="machine-label">linux-aarch64-a3-800i-karc-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-karc-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-karc-feds-8 + linux-aarch64-a3-800i-karc-fed-8; scale set: linux-aarch64-a3-800i-karc-feds-8"><span class="machine-label">linux-aarch64-a3-800i-karc-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-karc-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-karc-feds-16 + linux-aarch64-a3-800i-karc-fed-16; scale set: linux-aarch64-a3-800i-karc-feds-16"><span class="machine-label">linux-aarch64-a3-800i-karc-fed-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
  </div>
</div>

<div class="cluster-card" data-name="mind-third-ci">
  <div class="cluster-card-header">
    <span class="cluster-name">mind-third-ci</span>
    <span class="cluster-meta">20 projects · 175 labels</span>
  </div>
  <div class="cluster-body">
    <div class="project-row" data-search="Ascend/docs Ascend/docs linux-aarch64-a3-800i-ascend-docs-feds-2 linux-aarch64-a3-800i-ascend-docs-feds-2 linux-aarch64-a3-800i-ascend-docs-fed-2 linux-aarch64-a3-800i-ascend-docs-feds-4 linux-aarch64-a3-800i-ascend-docs-feds-4 linux-aarch64-a3-800i-ascend-docs-fed-4 linux-aarch64-a3-800i-ascend-docs-feds-8 linux-aarch64-a3-800i-ascend-docs-feds-8 linux-aarch64-a3-800i-ascend-docs-fed-8 linux-aarch64-a3-800i-ascend-docs-feds-16 linux-aarch64-a3-800i-ascend-docs-feds-16 linux-aarch64-a3-800i-ascend-docs-fed-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/docs</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/docs" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-docs-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-docs-feds-2 + linux-aarch64-a3-800i-ascend-docs-fed-2; scale set: linux-aarch64-a3-800i-ascend-docs-feds-2"><span class="machine-label">linux-aarch64-a3-800i-ascend-docs-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-docs-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-docs-feds-4 + linux-aarch64-a3-800i-ascend-docs-fed-4; scale set: linux-aarch64-a3-800i-ascend-docs-feds-4"><span class="machine-label">linux-aarch64-a3-800i-ascend-docs-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-docs-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-docs-feds-8 + linux-aarch64-a3-800i-ascend-docs-fed-8; scale set: linux-aarch64-a3-800i-ascend-docs-feds-8"><span class="machine-label">linux-aarch64-a3-800i-ascend-docs-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-docs-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-docs-feds-16 + linux-aarch64-a3-800i-ascend-docs-fed-16; scale set: linux-aarch64-a3-800i-ascend-docs-feds-16"><span class="machine-label">linux-aarch64-a3-800i-ascend-docs-fed-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="Ascend/pytorch Ascend/pytorch linux-aarch64-a3-800i-pytorch-feds-2 linux-aarch64-a3-800i-pytorch-feds-2 linux-aarch64-a3-800i-pytorch-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-pytorch-feds-4 linux-aarch64-a3-800i-pytorch-feds-4 linux-aarch64-a3-800i-pytorch-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-pytorch-feds-8 linux-aarch64-a3-800i-pytorch-feds-8 linux-aarch64-a3-800i-pytorch-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-pytorch-feds-16 linux-aarch64-a3-800i-pytorch-feds-16 linux-aarch64-a3-800i-pytorch-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-pytorch-test-feds-16 linux-aarch64-a3-800i-pytorch-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/pytorch</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/pytorch" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-feds-2 + linux-aarch64-a3-800i-pytorch-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-pytorch-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-feds-4 + linux-aarch64-a3-800i-pytorch-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-pytorch-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-feds-8 + linux-aarch64-a3-800i-pytorch-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-pytorch-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-feds-16 + linux-aarch64-a3-800i-pytorch-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-pytorch-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-pytorch-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-pytorch-test-feds-16; scale set: linux-aarch64-a3-800i-pytorch-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-pytorch-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="Ascend/sglang Ascend/sglang linux-aarch64-a3-ascend-sglang-fed-2 linux-aarch64-a3-ascend-sglang-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-2- linux-aarch64-a3-ascend-sglang-fed-4 linux-aarch64-a3-ascend-sglang-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-4- linux-aarch64-a3-ascend-sglang-fed-8 linux-aarch64-a3-ascend-sglang-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-8- linux-aarch64-a3-ascend-sglang-fed-16 linux-aarch64-a3-ascend-sglang-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-16- linux-aarch64-a3-800i-ascend-sglang-feds-2 linux-aarch64-a3-800i-ascend-sglang-feds-2 linux-aarch64-a3-800i-ascend-sglang-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-ascend-sglang-feds-4 linux-aarch64-a3-800i-ascend-sglang-feds-4 linux-aarch64-a3-800i-ascend-sglang-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-ascend-sglang-feds-8 linux-aarch64-a3-800i-ascend-sglang-feds-8 linux-aarch64-a3-800i-ascend-sglang-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-ascend-sglang-feds-16 linux-aarch64-a3-800i-ascend-sglang-feds-16 linux-aarch64-a3-800i-ascend-sglang-fed-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/sglang</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-2 + linux-aarch64-a3-2 + linux-aarch64-a3-2-; scale set: linux-aarch64-a3-ascend-sglang-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-4 + linux-aarch64-a3-4 + linux-aarch64-a3-4-; scale set: linux-aarch64-a3-ascend-sglang-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-8 + linux-aarch64-a3-8 + linux-aarch64-a3-8-; scale set: linux-aarch64-a3-ascend-sglang-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-ascend-sglang-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-ascend-sglang-fed-16 + linux-aarch64-a3-16 + linux-aarch64-a3-16-; scale set: linux-aarch64-a3-ascend-sglang-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-sglang-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-sglang-feds-2 + linux-aarch64-a3-800i-ascend-sglang-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-ascend-sglang-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-sglang-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-sglang-feds-4 + linux-aarch64-a3-800i-ascend-sglang-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-ascend-sglang-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-sglang-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-sglang-feds-8 + linux-aarch64-a3-800i-ascend-sglang-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-ascend-sglang-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-ascend-sglang-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-ascend-sglang-feds-16 + linux-aarch64-a3-800i-ascend-sglang-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-ascend-sglang-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="XPU-Forces/mojo_opset XPU-Forces/mojo_opset linux-aarch64-a3-800i-mojo-feds-2 linux-aarch64-a3-800i-mojo-feds-2 linux-aarch64-a3-800i-mojo-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-mojo-feds-4 linux-aarch64-a3-800i-mojo-feds-4 linux-aarch64-a3-800i-mojo-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-mojo-feds-8 linux-aarch64-a3-800i-mojo-feds-8 linux-aarch64-a3-800i-mojo-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-mojo-feds-16 linux-aarch64-a3-800i-mojo-feds-16 linux-aarch64-a3-800i-mojo-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-mojo-test-feds-16 linux-aarch64-a3-800i-mojo-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">XPU-Forces/mojo_opset</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/XPU-Forces/mojo_opset" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-mojo-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mojo-feds-2 + linux-aarch64-a3-800i-mojo-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-mojo-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mojo-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mojo-feds-4 + linux-aarch64-a3-800i-mojo-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-mojo-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mojo-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mojo-feds-8 + linux-aarch64-a3-800i-mojo-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-mojo-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mojo-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mojo-feds-16 + linux-aarch64-a3-800i-mojo-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-mojo-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mojo-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mojo-test-feds-16; scale set: linux-aarch64-a3-800i-mojo-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-mojo-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="alibaba/ROLL alibaba/ROLL linux-aarch64-a3-800i-roll-feds-2 linux-aarch64-a3-800i-roll-feds-2 linux-aarch64-a3-800i-roll-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-roll-feds-4 linux-aarch64-a3-800i-roll-feds-4 linux-aarch64-a3-800i-roll-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-roll-feds-8 linux-aarch64-a3-800i-roll-feds-8 linux-aarch64-a3-800i-roll-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-roll-feds-16 linux-aarch64-a3-800i-roll-feds-16 linux-aarch64-a3-800i-roll-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-roll-test-feds-16 linux-aarch64-a3-800i-roll-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">alibaba/ROLL</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/alibaba/ROLL" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-roll-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-roll-feds-2 + linux-aarch64-a3-800i-roll-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-roll-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-roll-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-roll-feds-4 + linux-aarch64-a3-800i-roll-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-roll-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-roll-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-roll-feds-8 + linux-aarch64-a3-800i-roll-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-roll-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-roll-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-roll-feds-16 + linux-aarch64-a3-800i-roll-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-roll-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-roll-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-roll-test-feds-16; scale set: linux-aarch64-a3-800i-roll-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-roll-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="areal-project/AReaL areal-project/AReaL linux-aarch64-a3-800i-areal-feds-2 linux-aarch64-a3-800i-areal-feds-2 linux-aarch64-a3-800i-areal-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-areal-feds-4 linux-aarch64-a3-800i-areal-feds-4 linux-aarch64-a3-800i-areal-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-areal-feds-8 linux-aarch64-a3-800i-areal-feds-8 linux-aarch64-a3-800i-areal-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-areal-feds-16 linux-aarch64-a3-800i-areal-feds-16 linux-aarch64-a3-800i-areal-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-areal-test-feds-16 linux-aarch64-a3-800i-areal-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">areal-project/AReaL</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/areal-project/AReaL" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-areal-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-areal-feds-2 + linux-aarch64-a3-800i-areal-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-areal-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-areal-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-areal-feds-4 + linux-aarch64-a3-800i-areal-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-areal-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-areal-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-areal-feds-8 + linux-aarch64-a3-800i-areal-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-areal-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-areal-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-areal-feds-16 + linux-aarch64-a3-800i-areal-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-areal-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-areal-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-areal-test-feds-16; scale set: linux-aarch64-a3-800i-areal-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-areal-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="inclusionAI/TorchTurbo inclusionAI/TorchTurbo linux-aarch64-a3-800i-torchturbo-feds-2 linux-aarch64-a3-800i-torchturbo-feds-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-torchturbo-feds-4 linux-aarch64-a3-800i-torchturbo-feds-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-torchturbo-feds-8 linux-aarch64-a3-800i-torchturbo-feds-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-torchturbo-feds-16 linux-aarch64-a3-800i-torchturbo-feds-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">inclusionAI/TorchTurbo</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/inclusionAI/TorchTurbo" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-torchturbo-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-torchturbo-feds-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-torchturbo-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-torchturbo-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-torchturbo-feds-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-torchturbo-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-torchturbo-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-torchturbo-feds-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-torchturbo-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-torchturbo-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-torchturbo-feds-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-torchturbo-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="khalil2ji3mp6/sglang-pri khalil2ji3mp6/sglang-pri linux-aarch64-a3-sglang-pri-fed-2 linux-aarch64-a3-sglang-pri-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-sglang-pri-fed-4 linux-aarch64-a3-sglang-pri-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-sglang-pri-fed-8 linux-aarch64-a3-sglang-pri-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-sglang-pri-fed-16 linux-aarch64-a3-sglang-pri-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-800i-sglang-pri-feds-2 linux-aarch64-a3-800i-sglang-pri-feds-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-sglang-pri-feds-4 linux-aarch64-a3-800i-sglang-pri-feds-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-sglang-pri-feds-8 linux-aarch64-a3-800i-sglang-pri-feds-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-sglang-pri-feds-16 linux-aarch64-a3-800i-sglang-pri-feds-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">khalil2ji3mp6/sglang-pri</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/khalil2ji3mp6/sglang-pri" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-2 + linux-aarch64-a3-2; scale set: linux-aarch64-a3-sglang-pri-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-4 + linux-aarch64-a3-4; scale set: linux-aarch64-a3-sglang-pri-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-8 + linux-aarch64-a3-8; scale set: linux-aarch64-a3-sglang-pri-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-pri-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-pri-fed-16 + linux-aarch64-a3-16; scale set: linux-aarch64-a3-sglang-pri-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-pri-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-pri-feds-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-sglang-pri-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-pri-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-pri-feds-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-sglang-pri-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-pri-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-pri-feds-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-sglang-pri-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-pri-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-pri-feds-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-sglang-pri-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="mooncake-ai-test/mooncake mooncake-ai-test/mooncake linux-aarch64-a3-800i-mooncake-feds-2 linux-aarch64-a3-800i-mooncake-feds-2 linux-aarch64-a3-800i-mooncake-fed-2 linux-aarch64-a3-800i-2- linux-aarch64-a3-800i-mooncake-feds-4 linux-aarch64-a3-800i-mooncake-feds-4 linux-aarch64-a3-800i-mooncake-fed-4 linux-aarch64-a3-800i-4- linux-aarch64-a3-800i-mooncake-feds-8 linux-aarch64-a3-800i-mooncake-feds-8 linux-aarch64-a3-800i-mooncake-fed-8 linux-aarch64-a3-800i-8- linux-aarch64-a3-800i-mooncake-feds-16 linux-aarch64-a3-800i-mooncake-feds-16 linux-aarch64-a3-800i-mooncake-fed-16 linux-aarch64-a3-800i-16- linux-aarch64-a3-800i-mooncake-test-feds-16 linux-aarch64-a3-800i-mooncake-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">mooncake-ai-test/mooncake</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/mooncake-ai-test/mooncake" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-mooncake-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mooncake-feds-2 + linux-aarch64-a3-800i-mooncake-fed-2 + linux-aarch64-a3-800i-2-; scale set: linux-aarch64-a3-800i-mooncake-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mooncake-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mooncake-feds-4 + linux-aarch64-a3-800i-mooncake-fed-4 + linux-aarch64-a3-800i-4-; scale set: linux-aarch64-a3-800i-mooncake-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mooncake-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mooncake-feds-8 + linux-aarch64-a3-800i-mooncake-fed-8 + linux-aarch64-a3-800i-8-; scale set: linux-aarch64-a3-800i-mooncake-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mooncake-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mooncake-feds-16 + linux-aarch64-a3-800i-mooncake-fed-16 + linux-aarch64-a3-800i-16-; scale set: linux-aarch64-a3-800i-mooncake-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-mooncake-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-mooncake-test-feds-16; scale set: linux-aarch64-a3-800i-mooncake-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-mooncake-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="nv-action/vllm-benchmarks nv-action/vllm-benchmarks linux-aarch64-a3-800i-1 linux-aarch64-a3-800i-1 linux-aarch64-a3-2-vllm-bench-p1 linux-aarch64-a3-2-vllm-bench-p1 linux-aarch64-a3-2 prior=1 linux-aarch64-a3-2-vllm-bench-p2 linux-aarch64-a3-2-vllm-bench-p2 linux-aarch64-a3-2 prior=2 linux-aarch64-a3-2-vllm-bench-p3 linux-aarch64-a3-2-vllm-bench-p3 linux-aarch64-a3-2 prior=3 linux-aarch64-a3-2-vllm-bench-p4 linux-aarch64-a3-2-vllm-bench-p4 linux-aarch64-a3-2 prior=4 linux-aarch64-a3-2-vllm-bench-p5 linux-aarch64-a3-2-vllm-bench-p5 linux-aarch64-a3-2 prior=5 linux-aarch64-a3-2-vllm-bench-p6 linux-aarch64-a3-2-vllm-bench-p6 linux-aarch64-a3-2 prior=6 linux-aarch64-a3-2-vllm-bench-p7 linux-aarch64-a3-2-vllm-bench-p7 linux-aarch64-a3-2 prior=7 linux-aarch64-a3-2-vllm-bench-p8 linux-aarch64-a3-2-vllm-bench-p8 linux-aarch64-a3-2 prior=8 linux-aarch64-a3-2-vllm-bench-p9 linux-aarch64-a3-2-vllm-bench-p9 linux-aarch64-a3-2 prior=9 linux-aarch64-a3-4-vllm-bench-p1 linux-aarch64-a3-4-vllm-bench-p1 linux-aarch64-a3-4 prior=1 linux-aarch64-a3-4-vllm-bench-p2 linux-aarch64-a3-4-vllm-bench-p2 linux-aarch64-a3-4 prior=2 linux-aarch64-a3-4-vllm-bench-p3 linux-aarch64-a3-4-vllm-bench-p3 linux-aarch64-a3-4 prior=3 linux-aarch64-a3-4-vllm-bench-p4 linux-aarch64-a3-4-vllm-bench-p4 linux-aarch64-a3-4 prior=4 linux-aarch64-a3-4-vllm-bench-p5 linux-aarch64-a3-4-vllm-bench-p5 linux-aarch64-a3-4 prior=5 linux-aarch64-a3-4-vllm-bench-p6 linux-aarch64-a3-4-vllm-bench-p6 linux-aarch64-a3-4 prior=6 linux-aarch64-a3-4-vllm-bench-p7 linux-aarch64-a3-4-vllm-bench-p7 linux-aarch64-a3-4 prior=7 linux-aarch64-a3-4-vllm-bench-p8 linux-aarch64-a3-4-vllm-bench-p8 linux-aarch64-a3-4 prior=8 linux-aarch64-a3-4-vllm-bench-p9 linux-aarch64-a3-4-vllm-bench-p9 linux-aarch64-a3-4 prior=9 linux-aarch64-a3-2-vllm-bench-p10 linux-aarch64-a3-2-vllm-bench-p10 linux-aarch64-a3-2 prior=10 linux-aarch64-a3-4-vllm-bench-p10 linux-aarch64-a3-4-vllm-bench-p10 linux-aarch64-a3-4 prior=10 linux-aarch64-a3-800i-2-vllm-bench-p1 linux-aarch64-a3-800i-2-vllm-bench-p1 linux-aarch64-a3-800i-2 prior=1 linux-aarch64-a3-800i-2-vllm-bench-p2 linux-aarch64-a3-800i-2-vllm-bench-p2 linux-aarch64-a3-800i-2 prior=2 linux-aarch64-a3-800i-2-vllm-bench-p3 linux-aarch64-a3-800i-2-vllm-bench-p3 linux-aarch64-a3-800i-2 prior=3 linux-aarch64-a3-800i-2-vllm-bench-p4 linux-aarch64-a3-800i-2-vllm-bench-p4 linux-aarch64-a3-800i-2 prior=4 linux-aarch64-a3-800i-2-vllm-bench-p5 linux-aarch64-a3-800i-2-vllm-bench-p5 linux-aarch64-a3-800i-2 prior=5 linux-aarch64-a3-800i-2-vllm-bench-p6 linux-aarch64-a3-800i-2-vllm-bench-p6 linux-aarch64-a3-800i-2 prior=6 linux-aarch64-a3-800i-2-vllm-bench-p7 linux-aarch64-a3-800i-2-vllm-bench-p7 linux-aarch64-a3-800i-2 prior=7 linux-aarch64-a3-800i-2-vllm-bench-p8 linux-aarch64-a3-800i-2-vllm-bench-p8 linux-aarch64-a3-800i-2 prior=8 linux-aarch64-a3-800i-2-vllm-bench-p9 linux-aarch64-a3-800i-2-vllm-bench-p9 linux-aarch64-a3-800i-2 prior=9 linux-aarch64-a3-800i-4-vllm-bench-p1 linux-aarch64-a3-800i-4-vllm-bench-p1 linux-aarch64-a3-800i-4 prior=1 linux-aarch64-a3-800i-4-vllm-bench-p2 linux-aarch64-a3-800i-4-vllm-bench-p2 linux-aarch64-a3-800i-4 prior=2 linux-aarch64-a3-800i-4-vllm-bench-p3 linux-aarch64-a3-800i-4-vllm-bench-p3 linux-aarch64-a3-800i-4 prior=3 linux-aarch64-a3-800i-4-vllm-bench-p4 linux-aarch64-a3-800i-4-vllm-bench-p4 linux-aarch64-a3-800i-4 prior=4 linux-aarch64-a3-800i-4-vllm-bench-p5 linux-aarch64-a3-800i-4-vllm-bench-p5 linux-aarch64-a3-800i-4 prior=5 linux-aarch64-a3-800i-4-vllm-bench-p6 linux-aarch64-a3-800i-4-vllm-bench-p6 linux-aarch64-a3-800i-4 prior=6 linux-aarch64-a3-800i-4-vllm-bench-p7 linux-aarch64-a3-800i-4-vllm-bench-p7 linux-aarch64-a3-800i-4 prior=7 linux-aarch64-a3-800i-4-vllm-bench-p8 linux-aarch64-a3-800i-4-vllm-bench-p8 linux-aarch64-a3-800i-4 prior=8 linux-aarch64-a3-800i-4-vllm-bench-p9 linux-aarch64-a3-800i-4-vllm-bench-p9 linux-aarch64-a3-800i-4 prior=9 linux-aarch64-a3-800i-8-vllm-bench-p1 linux-aarch64-a3-800i-8-vllm-bench-p1 linux-aarch64-a3-800i-8 prior=1 linux-aarch64-a3-800i-8-vllm-bench-p2 linux-aarch64-a3-800i-8-vllm-bench-p2 linux-aarch64-a3-800i-8 prior=2 linux-aarch64-a3-800i-8-vllm-bench-p3 linux-aarch64-a3-800i-8-vllm-bench-p3 linux-aarch64-a3-800i-8 prior=3 linux-aarch64-a3-800i-8-vllm-bench-p4 linux-aarch64-a3-800i-8-vllm-bench-p4 linux-aarch64-a3-800i-8 prior=4 linux-aarch64-a3-800i-8-vllm-bench-p5 linux-aarch64-a3-800i-8-vllm-bench-p5 linux-aarch64-a3-800i-8 prior=5 linux-aarch64-a3-800i-8-vllm-bench-p6 linux-aarch64-a3-800i-8-vllm-bench-p6 linux-aarch64-a3-800i-8 prior=6 linux-aarch64-a3-800i-8-vllm-bench-p7 linux-aarch64-a3-800i-8-vllm-bench-p7 linux-aarch64-a3-800i-8 prior=7 linux-aarch64-a3-800i-8-vllm-bench-p8 linux-aarch64-a3-800i-8-vllm-bench-p8 linux-aarch64-a3-800i-8 prior=8 linux-aarch64-a3-800i-8-vllm-bench-p9 linux-aarch64-a3-800i-8-vllm-bench-p9 linux-aarch64-a3-800i-8 prior=9 linux-aarch64-a3-800i-16-vllm-bench-p1 linux-aarch64-a3-800i-16-vllm-bench-p1 linux-aarch64-a3-800i-16 prior=1 linux-aarch64-a3-800i-16-vllm-bench-p2 linux-aarch64-a3-800i-16-vllm-bench-p2 linux-aarch64-a3-800i-16 prior=2 linux-aarch64-a3-800i-16-vllm-bench-p3 linux-aarch64-a3-800i-16-vllm-bench-p3 linux-aarch64-a3-800i-16 prior=3 linux-aarch64-a3-800i-16-vllm-bench-p4 linux-aarch64-a3-800i-16-vllm-bench-p4 linux-aarch64-a3-800i-16 prior=4 linux-aarch64-a3-800i-16-vllm-bench-p5 linux-aarch64-a3-800i-16-vllm-bench-p5 linux-aarch64-a3-800i-16 prior=5 linux-aarch64-a3-800i-16-vllm-bench-p6 linux-aarch64-a3-800i-16-vllm-bench-p6 linux-aarch64-a3-800i-16 prior=6 linux-aarch64-a3-800i-16-vllm-bench-p7 linux-aarch64-a3-800i-16-vllm-bench-p7 linux-aarch64-a3-800i-16 prior=7 linux-aarch64-a3-800i-16-vllm-bench-p8 linux-aarch64-a3-800i-16-vllm-bench-p8 linux-aarch64-a3-800i-16 prior=8 linux-aarch64-a3-800i-16-vllm-bench-p9 linux-aarch64-a3-800i-16-vllm-bench-p9 linux-aarch64-a3-800i-16 prior=9 linux-aarch64-a3-800i-2-vllm-bench-p10 linux-aarch64-a3-800i-2-vllm-bench-p10 linux-aarch64-a3-800i-2 prior=10 linux-aarch64-a3-800i-4-vllm-bench-p10 linux-aarch64-a3-800i-4-vllm-bench-p10 linux-aarch64-a3-800i-4 prior=10 linux-aarch64-a3-800i-8-vllm-bench-p10 linux-aarch64-a3-800i-8-vllm-bench-p10 linux-aarch64-a3-800i-8 prior=10 linux-aarch64-a3-800i-16-vllm-bench-p10 linux-aarch64-a3-800i-16-vllm-bench-p10 linux-aarch64-a3-800i-16 prior=10">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">nv-action/vllm-benchmarks</span>
          <span class="project-count">61 labels</span>
        </button>
        <a class="project-link" href="https://github.com/nv-action/vllm-benchmarks" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-1; scale set: linux-aarch64-a3-800i-1"><span class="machine-label">linux-aarch64-a3-800i-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p1 + linux-aarch64-a3-2 + prior=1; scale set: linux-aarch64-a3-2-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p2 + linux-aarch64-a3-2 + prior=2; scale set: linux-aarch64-a3-2-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p3 + linux-aarch64-a3-2 + prior=3; scale set: linux-aarch64-a3-2-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p4 + linux-aarch64-a3-2 + prior=4; scale set: linux-aarch64-a3-2-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p5 + linux-aarch64-a3-2 + prior=5; scale set: linux-aarch64-a3-2-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p6 + linux-aarch64-a3-2 + prior=6; scale set: linux-aarch64-a3-2-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p7 + linux-aarch64-a3-2 + prior=7; scale set: linux-aarch64-a3-2-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p8 + linux-aarch64-a3-2 + prior=8; scale set: linux-aarch64-a3-2-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p9 + linux-aarch64-a3-2 + prior=9; scale set: linux-aarch64-a3-2-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p1 + linux-aarch64-a3-4 + prior=1; scale set: linux-aarch64-a3-4-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p2 + linux-aarch64-a3-4 + prior=2; scale set: linux-aarch64-a3-4-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p3 + linux-aarch64-a3-4 + prior=3; scale set: linux-aarch64-a3-4-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p4 + linux-aarch64-a3-4 + prior=4; scale set: linux-aarch64-a3-4-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p5 + linux-aarch64-a3-4 + prior=5; scale set: linux-aarch64-a3-4-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p6 + linux-aarch64-a3-4 + prior=6; scale set: linux-aarch64-a3-4-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p7 + linux-aarch64-a3-4 + prior=7; scale set: linux-aarch64-a3-4-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p8 + linux-aarch64-a3-4 + prior=8; scale set: linux-aarch64-a3-4-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p9 + linux-aarch64-a3-4 + prior=9; scale set: linux-aarch64-a3-4-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-2-vllm-bench-p10 + linux-aarch64-a3-2 + prior=10; scale set: linux-aarch64-a3-2-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-4-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-4-vllm-bench-p10 + linux-aarch64-a3-4 + prior=10; scale set: linux-aarch64-a3-4-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p1 + linux-aarch64-a3-800i-2 + prior=1; scale set: linux-aarch64-a3-800i-2-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p2 + linux-aarch64-a3-800i-2 + prior=2; scale set: linux-aarch64-a3-800i-2-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p3 + linux-aarch64-a3-800i-2 + prior=3; scale set: linux-aarch64-a3-800i-2-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p4 + linux-aarch64-a3-800i-2 + prior=4; scale set: linux-aarch64-a3-800i-2-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p5 + linux-aarch64-a3-800i-2 + prior=5; scale set: linux-aarch64-a3-800i-2-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p6 + linux-aarch64-a3-800i-2 + prior=6; scale set: linux-aarch64-a3-800i-2-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p7 + linux-aarch64-a3-800i-2 + prior=7; scale set: linux-aarch64-a3-800i-2-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p8 + linux-aarch64-a3-800i-2 + prior=8; scale set: linux-aarch64-a3-800i-2-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p9 + linux-aarch64-a3-800i-2 + prior=9; scale set: linux-aarch64-a3-800i-2-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p1 + linux-aarch64-a3-800i-4 + prior=1; scale set: linux-aarch64-a3-800i-4-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p2 + linux-aarch64-a3-800i-4 + prior=2; scale set: linux-aarch64-a3-800i-4-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p3 + linux-aarch64-a3-800i-4 + prior=3; scale set: linux-aarch64-a3-800i-4-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p4 + linux-aarch64-a3-800i-4 + prior=4; scale set: linux-aarch64-a3-800i-4-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p5 + linux-aarch64-a3-800i-4 + prior=5; scale set: linux-aarch64-a3-800i-4-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p6 + linux-aarch64-a3-800i-4 + prior=6; scale set: linux-aarch64-a3-800i-4-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p7 + linux-aarch64-a3-800i-4 + prior=7; scale set: linux-aarch64-a3-800i-4-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p8 + linux-aarch64-a3-800i-4 + prior=8; scale set: linux-aarch64-a3-800i-4-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p9 + linux-aarch64-a3-800i-4 + prior=9; scale set: linux-aarch64-a3-800i-4-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p1 + linux-aarch64-a3-800i-8 + prior=1; scale set: linux-aarch64-a3-800i-8-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p2 + linux-aarch64-a3-800i-8 + prior=2; scale set: linux-aarch64-a3-800i-8-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p3 + linux-aarch64-a3-800i-8 + prior=3; scale set: linux-aarch64-a3-800i-8-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p4 + linux-aarch64-a3-800i-8 + prior=4; scale set: linux-aarch64-a3-800i-8-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p5 + linux-aarch64-a3-800i-8 + prior=5; scale set: linux-aarch64-a3-800i-8-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p6 + linux-aarch64-a3-800i-8 + prior=6; scale set: linux-aarch64-a3-800i-8-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p7 + linux-aarch64-a3-800i-8 + prior=7; scale set: linux-aarch64-a3-800i-8-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p8 + linux-aarch64-a3-800i-8 + prior=8; scale set: linux-aarch64-a3-800i-8-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p9 + linux-aarch64-a3-800i-8 + prior=9; scale set: linux-aarch64-a3-800i-8-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p1 + linux-aarch64-a3-800i-16 + prior=1; scale set: linux-aarch64-a3-800i-16-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p2 + linux-aarch64-a3-800i-16 + prior=2; scale set: linux-aarch64-a3-800i-16-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p3 + linux-aarch64-a3-800i-16 + prior=3; scale set: linux-aarch64-a3-800i-16-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p4 + linux-aarch64-a3-800i-16 + prior=4; scale set: linux-aarch64-a3-800i-16-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p5 + linux-aarch64-a3-800i-16 + prior=5; scale set: linux-aarch64-a3-800i-16-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p6 + linux-aarch64-a3-800i-16 + prior=6; scale set: linux-aarch64-a3-800i-16-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p7 + linux-aarch64-a3-800i-16 + prior=7; scale set: linux-aarch64-a3-800i-16-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p8 + linux-aarch64-a3-800i-16 + prior=8; scale set: linux-aarch64-a3-800i-16-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p9 + linux-aarch64-a3-800i-16 + prior=9; scale set: linux-aarch64-a3-800i-16-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-2-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-2-vllm-bench-p10 + linux-aarch64-a3-800i-2 + prior=10; scale set: linux-aarch64-a3-800i-2-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-4-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-4-vllm-bench-p10 + linux-aarch64-a3-800i-4 + prior=10; scale set: linux-aarch64-a3-800i-4-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-8-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-8-vllm-bench-p10 + linux-aarch64-a3-800i-8 + prior=10; scale set: linux-aarch64-a3-800i-8-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-16-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-16-vllm-bench-p10 + linux-aarch64-a3-800i-16 + prior=10; scale set: linux-aarch64-a3-800i-16-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:ascend-gha-runners org:ascend-gha-runners linux-amd64-verl-a3 linux-amd64-verl-a3 linux-amd64-cpu-2-mind-third linux-amd64-cpu-2 linux-amd64-cpu-2-mind-third linux-aarch64-a3-2-mind-third linux-aarch64-a3 linux-aarch64-a3-2 linux-aarch64-a3-2-mind-third">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:ascend-gha-runners</span>
          <span class="project-count">3 labels</span>
        </button>
        <a class="project-link" href="https://github.com/org:ascend-gha-runners" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-verl-a3" data-npu="cpu" title="runs-on: linux-amd64-verl-a3; scale set: linux-amd64-verl-a3"><span class="machine-label">linux-amd64-verl-a3</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-2-mind-third" data-npu="cpu" title="runs-on: linux-amd64-cpu-2 + linux-amd64-cpu-2-mind-third; scale set: linux-amd64-cpu-2-mind-third"><span class="machine-label">linux-amd64-cpu-2</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a3-2-mind-third" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3 + linux-aarch64-a3-2 + linux-aarch64-a3-2-mind-third; scale set: linux-aarch64-a3-2-mind-third"><span class="machine-label">linux-aarch64-a3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sgl-kernel-npu sgl-project/sgl-kernel-npu linux-aarch64-a3-sgl-kernel-fed-2 linux-aarch64-a3-sgl-kernel-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-2- linux-aarch64-a3-sgl-kernel-fed-4 linux-aarch64-a3-sgl-kernel-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-4- linux-aarch64-a3-sgl-kernel-fed-8 linux-aarch64-a3-sgl-kernel-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-8- linux-aarch64-a3-sgl-kernel-fed-16 linux-aarch64-a3-sgl-kernel-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-16- linux-aarch64-a3-800i-sgl-kernel-feds-2 linux-aarch64-a3-800i-sgl-kernel-feds-2 linux-aarch64-a3-800i-sgl-kernel-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-sgl-kernel-feds-4 linux-aarch64-a3-800i-sgl-kernel-feds-4 linux-aarch64-a3-800i-sgl-kernel-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-sgl-kernel-feds-8 linux-aarch64-a3-800i-sgl-kernel-feds-8 linux-aarch64-a3-800i-sgl-kernel-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-sgl-kernel-feds-16 linux-aarch64-a3-800i-sgl-kernel-feds-16 linux-aarch64-a3-800i-sgl-kernel-fed-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sgl-kernel-npu</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sgl-kernel-npu" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-2 + linux-aarch64-a3-2 + linux-aarch64-a3-2-; scale set: linux-aarch64-a3-sgl-kernel-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-4 + linux-aarch64-a3-4 + linux-aarch64-a3-4-; scale set: linux-aarch64-a3-sgl-kernel-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-8 + linux-aarch64-a3-8 + linux-aarch64-a3-8-; scale set: linux-aarch64-a3-sgl-kernel-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sgl-kernel-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sgl-kernel-fed-16 + linux-aarch64-a3-16 + linux-aarch64-a3-16-; scale set: linux-aarch64-a3-sgl-kernel-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sgl-kernel-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sgl-kernel-feds-2 + linux-aarch64-a3-800i-sgl-kernel-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-sgl-kernel-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sgl-kernel-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sgl-kernel-feds-4 + linux-aarch64-a3-800i-sgl-kernel-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-sgl-kernel-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sgl-kernel-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sgl-kernel-feds-8 + linux-aarch64-a3-800i-sgl-kernel-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-sgl-kernel-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sgl-kernel-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sgl-kernel-feds-16 + linux-aarch64-a3-800i-sgl-kernel-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-sgl-kernel-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sglang sgl-project/sglang linux-aarch64-a3-sglang-fed-2 linux-aarch64-a3-sglang-fed-2 linux-aarch64-a3-2- linux-aarch64-a3-sglang-fed-4 linux-aarch64-a3-sglang-fed-4 linux-aarch64-a3-4- linux-aarch64-a3-sglang-fed-8 linux-aarch64-a3-sglang-fed-8 linux-aarch64-a3-8- linux-aarch64-a3-sglang-fed-16 linux-aarch64-a3-sglang-fed-16 linux-aarch64-a3-16- linux-aarch64-a3-800i-sglang-feds-2 linux-aarch64-a3-800i-sglang-feds-2 linux-aarch64-a3-800i-sglang-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-sglang-feds-4 linux-aarch64-a3-800i-sglang-feds-4 linux-aarch64-a3-800i-sglang-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-sglang-feds-8 linux-aarch64-a3-800i-sglang-feds-8 linux-aarch64-a3-800i-sglang-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-sglang-feds-16 linux-aarch64-a3-800i-sglang-feds-16 linux-aarch64-a3-800i-sglang-fed-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sglang</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-2 + linux-aarch64-a3-2-; scale set: linux-aarch64-a3-sglang-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-4 + linux-aarch64-a3-4-; scale set: linux-aarch64-a3-sglang-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-8 + linux-aarch64-a3-8-; scale set: linux-aarch64-a3-sglang-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-sglang-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-sglang-fed-16 + linux-aarch64-a3-16-; scale set: linux-aarch64-a3-sglang-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-feds-2 + linux-aarch64-a3-800i-sglang-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-sglang-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-feds-4 + linux-aarch64-a3-800i-sglang-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-sglang-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-feds-8 + linux-aarch64-a3-800i-sglang-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-sglang-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-sglang-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-sglang-feds-16 + linux-aarch64-a3-800i-sglang-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-sglang-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="tile-ai/tilelang-mlir-ascend tile-ai/tilelang-mlir-ascend linux-aarch64-a3-800i-tilelang-feds-2 linux-aarch64-a3-800i-tilelang-feds-2 linux-aarch64-a3-800i-tilelang-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-tilelang-feds-4 linux-aarch64-a3-800i-tilelang-feds-4 linux-aarch64-a3-800i-tilelang-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-tilelang-feds-8 linux-aarch64-a3-800i-tilelang-feds-8 linux-aarch64-a3-800i-tilelang-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-tilelang-feds-16 linux-aarch64-a3-800i-tilelang-feds-16 linux-aarch64-a3-800i-tilelang-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-tilelang-test-feds-16 linux-aarch64-a3-800i-tilelang-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">tile-ai/tilelang-mlir-ascend</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/tile-ai/tilelang-mlir-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-tilelang-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-tilelang-feds-2 + linux-aarch64-a3-800i-tilelang-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-tilelang-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-tilelang-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-tilelang-feds-4 + linux-aarch64-a3-800i-tilelang-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-tilelang-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-tilelang-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-tilelang-feds-8 + linux-aarch64-a3-800i-tilelang-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-tilelang-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-tilelang-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-tilelang-feds-16 + linux-aarch64-a3-800i-tilelang-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-tilelang-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-tilelang-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-tilelang-test-feds-16; scale set: linux-aarch64-a3-800i-tilelang-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-tilelang-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="triton-lang/triton-ascend triton-lang/triton-ascend linux-aarch64-a3-800i-triton-feds-2 linux-aarch64-a3-800i-triton-feds-2 linux-aarch64-a3-800i-triton-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-triton-feds-4 linux-aarch64-a3-800i-triton-feds-4 linux-aarch64-a3-800i-triton-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-triton-feds-8 linux-aarch64-a3-800i-triton-feds-8 linux-aarch64-a3-800i-triton-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-triton-feds-16 linux-aarch64-a3-800i-triton-feds-16 linux-aarch64-a3-800i-triton-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001 linux-aarch64-a3-800i-triton-test-feds-16 linux-aarch64-a3-800i-triton-test-feds-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">triton-lang/triton-ascend</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/triton-lang/triton-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-feds-2 + linux-aarch64-a3-800i-triton-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-triton-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-feds-4 + linux-aarch64-a3-800i-triton-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-triton-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-feds-8 + linux-aarch64-a3-800i-triton-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-triton-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-feds-16 + linux-aarch64-a3-800i-triton-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-triton-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-triton-test-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-triton-test-feds-16; scale set: linux-aarch64-a3-800i-triton-test-feds-16"><span class="machine-label">linux-aarch64-a3-800i-triton-test-feds-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/rl-insight verl-project/rl-insight linux-aarch64-a3-800i-rl-insight-feds-2 linux-aarch64-a3-800i-rl-insight-feds-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-rl-insight-feds-4 linux-aarch64-a3-800i-rl-insight-feds-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-rl-insight-feds-8 linux-aarch64-a3-800i-rl-insight-feds-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-rl-insight-feds-16 linux-aarch64-a3-800i-rl-insight-feds-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/rl-insight</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/rl-insight" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-rl-insight-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-rl-insight-feds-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-rl-insight-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-rl-insight-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-rl-insight-feds-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-rl-insight-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-rl-insight-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-rl-insight-feds-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-rl-insight-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-rl-insight-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-rl-insight-feds-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-rl-insight-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl verl-project/verl linux-aarch64-a3-verl-feds-2 linux-aarch64-a3-verl-feds-2 linux-aarch64-a3-2 linux-aarch64-a3-verl-feds-4 linux-aarch64-a3-verl-feds-4 linux-aarch64-a3-4 linux-aarch64-a3-verl-feds-8 linux-aarch64-a3-verl-feds-8 linux-aarch64-a3-8 linux-aarch64-a3-verl-feds-16 linux-aarch64-a3-verl-feds-16 linux-aarch64-a3-16 linux-aarch64-a3-800i-verl-feds-2 linux-aarch64-a3-800i-verl-feds-2 linux-aarch64-a3-800i-verl-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-verl-feds-4 linux-aarch64-a3-800i-verl-feds-4 linux-aarch64-a3-800i-verl-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-verl-feds-8 linux-aarch64-a3-800i-verl-feds-8 linux-aarch64-a3-800i-verl-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-verl-feds-16 linux-aarch64-a3-800i-verl-feds-16 linux-aarch64-a3-800i-verl-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl</span>
          <span class="project-count">8 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-2 + linux-aarch64-a3-2; scale set: linux-aarch64-a3-verl-feds-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-4 + linux-aarch64-a3-4; scale set: linux-aarch64-a3-verl-feds-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-8 + linux-aarch64-a3-8; scale set: linux-aarch64-a3-verl-feds-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-feds-16 + linux-aarch64-a3-16; scale set: linux-aarch64-a3-verl-feds-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-feds-2 + linux-aarch64-a3-800i-verl-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-verl-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-feds-4 + linux-aarch64-a3-800i-verl-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-verl-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-feds-8 + linux-aarch64-a3-800i-verl-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-verl-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-verl-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-verl-feds-16 + linux-aarch64-a3-800i-verl-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-verl-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl-ascend-recipe verl-project/verl-ascend-recipe linux-aarch64-a3-verl-recipe-fed-2 linux-aarch64-a3-verl-recipe-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-verl-recipe-fed-4 linux-aarch64-a3-verl-recipe-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-verl-recipe-fed-8 linux-aarch64-a3-verl-recipe-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-verl-recipe-fed-16 linux-aarch64-a3-verl-recipe-fed-16 linux-aarch64-a3-800i-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl-ascend-recipe</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl-ascend-recipe" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-verl-recipe-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-recipe-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-verl-recipe-fed-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-recipe-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-recipe-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-verl-recipe-fed-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-recipe-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-recipe-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-verl-recipe-fed-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-verl-recipe-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-verl-recipe-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-verl-recipe-fed-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-ascend/vllm-ascend-recipes vllm-ascend/vllm-ascend-recipes linux-aarch64-a3-800i-recipes-feds-2 linux-aarch64-a3-800i-recipes-feds-2 linux-aarch64-a3-800i-recipes-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-2-cn12-001 linux-aarch64-a3-800i-recipes-feds-4 linux-aarch64-a3-800i-recipes-feds-4 linux-aarch64-a3-800i-recipes-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-4-cn12-001 linux-aarch64-a3-800i-recipes-feds-8 linux-aarch64-a3-800i-recipes-feds-8 linux-aarch64-a3-800i-recipes-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-8-cn12-001 linux-aarch64-a3-800i-recipes-feds-16 linux-aarch64-a3-800i-recipes-feds-16 linux-aarch64-a3-800i-recipes-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-16-cn12-001">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-ascend/vllm-ascend-recipes</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-ascend/vllm-ascend-recipes" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-recipes-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-recipes-feds-2 + linux-aarch64-a3-800i-recipes-fed-2 + linux-aarch64-a3-800i-2 + linux-aarch64-a3-800i-2-cn12-001; scale set: linux-aarch64-a3-800i-recipes-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-recipes-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-recipes-feds-4 + linux-aarch64-a3-800i-recipes-fed-4 + linux-aarch64-a3-800i-4 + linux-aarch64-a3-800i-4-cn12-001; scale set: linux-aarch64-a3-800i-recipes-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-recipes-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-recipes-feds-8 + linux-aarch64-a3-800i-recipes-fed-8 + linux-aarch64-a3-800i-8 + linux-aarch64-a3-800i-8-cn12-001; scale set: linux-aarch64-a3-800i-recipes-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-recipes-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-recipes-feds-16 + linux-aarch64-a3-800i-recipes-fed-16 + linux-aarch64-a3-800i-16 + linux-aarch64-a3-800i-16-cn12-001; scale set: linux-aarch64-a3-800i-recipes-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-project/vllm-ascend vllm-project/vllm-ascend linux-aarch64-a3-800i-feds-2 linux-aarch64-a3-800i-feds-2 linux-aarch64-a3-800i-fed-2 linux-aarch64-a3-800i-2 linux-aarch64-a3-800i-feds-4 linux-aarch64-a3-800i-feds-4 linux-aarch64-a3-800i-fed-4 linux-aarch64-a3-800i-4 linux-aarch64-a3-800i-feds-8 linux-aarch64-a3-800i-feds-8 linux-aarch64-a3-800i-fed-8 linux-aarch64-a3-800i-8 linux-aarch64-a3-800i-feds-16 linux-aarch64-a3-800i-feds-16 linux-aarch64-a3-800i-fed-16 linux-aarch64-a3-800i-16 linux-aarch64-a3-800i-feds-high-2 linux-aarch64-a3-800i-feds-high-2 linux-aarch64-a3-800i-fed-high-2 linux-aarch64-a3-800i-high-2 linux-aarch64-a3-800i-feds-high-4 linux-aarch64-a3-800i-feds-high-4 linux-aarch64-a3-800i-fed-high-4 linux-aarch64-a3-800i-high-4 linux-aarch64-a3-800i-feds-high-8 linux-aarch64-a3-800i-feds-high-8 linux-aarch64-a3-800i-fed-high-8 linux-aarch64-a3-800i-high-8 linux-aarch64-a3-800i-feds-high-16 linux-aarch64-a3-800i-feds-high-16 linux-aarch64-a3-800i-fed-high-16 linux-aarch64-a3-800i-high-16 linux-aarch64-a3-vllm-ascend-fed-2 linux-aarch64-a3-vllm-ascend-fed-2 linux-aarch64-a3-2 linux-aarch64-a3-vllm-ascend-fed-4 linux-aarch64-a3-vllm-ascend-fed-4 linux-aarch64-a3-4 linux-aarch64-a3-vllm-ascend-fed-8 linux-aarch64-a3-vllm-ascend-fed-8 linux-aarch64-a3-8 linux-aarch64-a3-vllm-ascend-fed-16 linux-aarch64-a3-vllm-ascend-fed-16 linux-aarch64-a3-16 linux-aarch64-a3-800i-feds-nightly-2 linux-aarch64-a3-800i-feds-nightly-2 linux-aarch64-a3-800i-fed-nightly-2 linux-aarch64-a3-800i-nightly-2 linux-aarch64-a3-800i-feds-nightly-4 linux-aarch64-a3-800i-feds-nightly-4 linux-aarch64-a3-800i-fed-nightly-4 linux-aarch64-a3-800i-nightly-4 linux-aarch64-a3-800i-feds-nightly-8 linux-aarch64-a3-800i-feds-nightly-8 linux-aarch64-a3-800i-fed-nightly-8 linux-aarch64-a3-800i-nightly-8 linux-aarch64-a3-800i-feds-nightly-16 linux-aarch64-a3-800i-feds-nightly-16 linux-aarch64-a3-800i-fed-nightly-16 linux-aarch64-a3-800i-nightly-16">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-project/vllm-ascend</span>
          <span class="project-count">16 labels</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-project/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-2 + linux-aarch64-a3-800i-fed-2 + linux-aarch64-a3-800i-2; scale set: linux-aarch64-a3-800i-feds-2"><span class="machine-label">linux-aarch64-a3-800i-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-4 + linux-aarch64-a3-800i-fed-4 + linux-aarch64-a3-800i-4; scale set: linux-aarch64-a3-800i-feds-4"><span class="machine-label">linux-aarch64-a3-800i-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-8 + linux-aarch64-a3-800i-fed-8 + linux-aarch64-a3-800i-8; scale set: linux-aarch64-a3-800i-feds-8"><span class="machine-label">linux-aarch64-a3-800i-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-16 + linux-aarch64-a3-800i-fed-16 + linux-aarch64-a3-800i-16; scale set: linux-aarch64-a3-800i-feds-16"><span class="machine-label">linux-aarch64-a3-800i-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-high-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-high-2 + linux-aarch64-a3-800i-fed-high-2 + linux-aarch64-a3-800i-high-2; scale set: linux-aarch64-a3-800i-feds-high-2"><span class="machine-label">linux-aarch64-a3-800i-high-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-high-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-high-4 + linux-aarch64-a3-800i-fed-high-4 + linux-aarch64-a3-800i-high-4; scale set: linux-aarch64-a3-800i-feds-high-4"><span class="machine-label">linux-aarch64-a3-800i-high-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-high-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-high-8 + linux-aarch64-a3-800i-fed-high-8 + linux-aarch64-a3-800i-high-8; scale set: linux-aarch64-a3-800i-feds-high-8"><span class="machine-label">linux-aarch64-a3-800i-high-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-high-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-high-16 + linux-aarch64-a3-800i-fed-high-16 + linux-aarch64-a3-800i-high-16; scale set: linux-aarch64-a3-800i-feds-high-16"><span class="machine-label">linux-aarch64-a3-800i-high-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-vllm-ascend-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-vllm-ascend-fed-2 + linux-aarch64-a3-2; scale set: linux-aarch64-a3-vllm-ascend-fed-2"><span class="machine-label">linux-aarch64-a3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-vllm-ascend-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-vllm-ascend-fed-4 + linux-aarch64-a3-4; scale set: linux-aarch64-a3-vllm-ascend-fed-4"><span class="machine-label">linux-aarch64-a3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-vllm-ascend-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-vllm-ascend-fed-8 + linux-aarch64-a3-8; scale set: linux-aarch64-a3-vllm-ascend-fed-8"><span class="machine-label">linux-aarch64-a3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-vllm-ascend-fed-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-vllm-ascend-fed-16 + linux-aarch64-a3-16; scale set: linux-aarch64-a3-vllm-ascend-fed-16"><span class="machine-label">linux-aarch64-a3-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-nightly-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-nightly-2 + linux-aarch64-a3-800i-fed-nightly-2 + linux-aarch64-a3-800i-nightly-2; scale set: linux-aarch64-a3-800i-feds-nightly-2"><span class="machine-label">linux-aarch64-a3-800i-nightly-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-nightly-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-nightly-4 + linux-aarch64-a3-800i-fed-nightly-4 + linux-aarch64-a3-800i-nightly-4; scale set: linux-aarch64-a3-800i-feds-nightly-4"><span class="machine-label">linux-aarch64-a3-800i-nightly-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-nightly-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-nightly-8 + linux-aarch64-a3-800i-fed-nightly-8 + linux-aarch64-a3-800i-nightly-8; scale set: linux-aarch64-a3-800i-feds-nightly-8"><span class="machine-label">linux-aarch64-a3-800i-nightly-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-800i-feds-nightly-16" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-800i-feds-nightly-16 + linux-aarch64-a3-800i-fed-nightly-16 + linux-aarch64-a3-800i-nightly-16; scale set: linux-aarch64-a3-800i-feds-nightly-16"><span class="machine-label">linux-aarch64-a3-800i-nightly-16</span><span class="machine-npu"> · 16 × ascend-1980</span></div>
      </div>
    </div>
  </div>
</div>

<div class="cluster-card" data-name="openmerlin-guiyang-006">
  <div class="cluster-card-header">
    <span class="cluster-name">openmerlin-guiyang-006</span>
    <span class="cluster-meta">6 projects · 20 labels</span>
  </div>
  <div class="cluster-body">
    <div class="project-row" data-search="ascend-gha-runners/add-node-check ascend-gha-runners/add-node-check linux-arm64-npu-2 linux-arm64-npu-2">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">ascend-gha-runners/add-node-check</span>
          <span class="project-count">1 label</span>
        </button>
        <a class="project-link" href="https://github.com/ascend-gha-runners/add-node-check" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-arm64-npu-2" data-npu="ascend-1980" title="runs-on: linux-arm64-npu-2; scale set: linux-arm64-npu-2"><span class="machine-label">linux-arm64-npu-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="ascend-gha-runners/vllm-ascend ascend-gha-runners/vllm-ascend linux-aarch64-a3-test-0-gy006 linux-aarch64-a3-test-0-label linux-aarch64-a3-test-2-gy006 linux-aarch64-a3-test-2-label linux-aarch64-a3-test-4-gy006 linux-aarch64-a3-test-4-label linux-aarch64-cpu-2-gitcdn-test-gy006 linux-aarch64-cpu-2-gitcdn-test">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">ascend-gha-runners/vllm-ascend</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/ascend-gha-runners/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a3-test-0-gy006" data-npu="on-demand" title="runs-on: linux-aarch64-a3-test-0-label; scale set: linux-aarch64-a3-test-0-gy006"><span class="machine-label">linux-aarch64-a3-test-0-label</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a3-test-2-gy006" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-test-2-label; scale set: linux-aarch64-a3-test-2-gy006"><span class="machine-label">linux-aarch64-a3-test-2-label</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a3-test-4-gy006" data-npu="ascend-1980" title="runs-on: linux-aarch64-a3-test-4-label; scale set: linux-aarch64-a3-test-4-gy006"><span class="machine-label">linux-aarch64-a3-test-4-label</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-cpu-2-gitcdn-test-gy006" data-npu="ascend-1980" title="runs-on: linux-aarch64-cpu-2-gitcdn-test; scale set: linux-aarch64-cpu-2-gitcdn-test-gy006"><span class="machine-label">linux-aarch64-cpu-2-gitcdn-test</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="huangxiaojun15/sgl-kernel-npu huangxiaojun15/sgl-kernel-npu linux-amd64-cpu-4-buildkit-gy006-test linux-amd64-cpu-4 gy006 linux-aarch64-cpu-4-buildkit-gy006-test linux-aarch64-cpu-4 gy006">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">huangxiaojun15/sgl-kernel-npu</span>
          <span class="project-count">2 labels</span>
        </button>
        <a class="project-link" href="https://github.com/huangxiaojun15/sgl-kernel-npu" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-buildkit-gy006-test" data-npu="cpu" title="runs-on: linux-amd64-cpu-4 + gy006; scale set: linux-amd64-cpu-4-buildkit-gy006-test"><span class="machine-label">gy006</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-4-buildkit-gy006-test" data-npu="cpu" title="runs-on: linux-aarch64-cpu-4 + gy006; scale set: linux-aarch64-cpu-4-buildkit-gy006-test"><span class="machine-label">gy006</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="nv-action/vllm-benchmarks nv-action/vllm-benchmarks linux-amd64-cpu-4-gy006 linux-amd64-cpu-4 gy006 linux-aarch64-cpu-4-gy006 linux-arm64-cpu-4 linux-aarch64-cpu-4 gy006">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">nv-action/vllm-benchmarks</span>
          <span class="project-count">2 labels</span>
        </button>
        <a class="project-link" href="https://github.com/nv-action/vllm-benchmarks" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-gy006" data-npu="cpu" title="runs-on: linux-amd64-cpu-4 + gy006; scale set: linux-amd64-cpu-4-gy006"><span class="machine-label">gy006</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-4-gy006" data-npu="cpu" title="runs-on: linux-arm64-cpu-4 + linux-aarch64-cpu-4 + gy006; scale set: linux-aarch64-cpu-4-gy006"><span class="machine-label">gy006</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:ascend-gha-runners org:ascend-gha-runners linux-amd64-cpu-1 linux-amd64-cpu-1 linux-arm64-npu-1 linux-arm64-npu-1 linux-arm64-npu-1-test linux-arm64-npu-1-test linux-amd64-cpu-2-gy006 linux-amd64-cpu-2 linux-amd64-cpu-2-gy006 linux-aarch64-a2-1-gy006 linux-aarch64-a2 linux-aarch64-a2-1 linux-aarch64-a2-1-gy006 linux-aarch64-a2-2-gy006 linux-aarch64-a2-2 linux-aarch64-a2-2-gy006 linux-aarch64-a2-4-gy006 linux-aarch64-a2-4 linux-aarch64-a2-4-gy006 linux-aarch64-a2-8-gy006 linux-aarch64-a2-8 linux-aarch64-a2-8-gy006 linux-amd64-cpu-4-karpenter-test-gy006 linux-amd64-cpu-4-karpenter-test linux-amd64-cpu-4-karpenter-test-gy006">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:ascend-gha-runners</span>
          <span class="project-count">9 labels</span>
        </button>
        <a class="project-link" href="https://github.com/org:ascend-gha-runners" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-1" data-npu="cpu" title="runs-on: linux-amd64-cpu-1; scale set: linux-amd64-cpu-1"><span class="machine-label">linux-amd64-cpu-1</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-arm64-npu-1" data-npu="ascend-1980" title="runs-on: linux-arm64-npu-1; scale set: linux-arm64-npu-1"><span class="machine-label">linux-arm64-npu-1</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-arm64-npu-1-test" data-npu="ascend-1980" title="runs-on: linux-arm64-npu-1-test; scale set: linux-arm64-npu-1-test"><span class="machine-label">linux-arm64-npu-1-test</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-2-gy006" data-npu="cpu" title="runs-on: linux-amd64-cpu-2 + linux-amd64-cpu-2-gy006; scale set: linux-amd64-cpu-2-gy006"><span class="machine-label">linux-amd64-cpu-2</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-gy006" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2 + linux-aarch64-a2-1 + linux-aarch64-a2-1-gy006; scale set: linux-aarch64-a2-1-gy006"><span class="machine-label">linux-aarch64-a2</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-gy006" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2 + linux-aarch64-a2-2-gy006; scale set: linux-aarch64-a2-2-gy006"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-gy006" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4 + linux-aarch64-a2-4-gy006; scale set: linux-aarch64-a2-4-gy006"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-gy006" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8 + linux-aarch64-a2-8-gy006; scale set: linux-aarch64-a2-8-gy006"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-karpenter-test-gy006" data-npu="cpu" title="runs-on: linux-amd64-cpu-4-karpenter-test + linux-amd64-cpu-4-karpenter-test-gy006; scale set: linux-amd64-cpu-4-karpenter-test-gy006"><span class="machine-label">linux-amd64-cpu-4-karpenter-test</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:opensourceways org:opensourceways linux-amd64-cpu-4-buildkit-gy006 linux-amd64-cpu-4 gy006 linux-aarch64-cpu-4-buildkit-gy006 linux-aarch64-cpu-4 gy006">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:opensourceways</span>
          <span class="project-count">2 labels</span>
        </button>
        <a class="project-link" href="https://github.com/org:opensourceways" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--cpu" data-label="linux-amd64-cpu-4-buildkit-gy006" data-npu="cpu" title="runs-on: linux-amd64-cpu-4 + gy006; scale set: linux-amd64-cpu-4-buildkit-gy006"><span class="machine-label">gy006</span><span class="machine-npu"> · cpu</span></div>
        <div class="machine machine--cpu" data-label="linux-aarch64-cpu-4-buildkit-gy006" data-npu="cpu" title="runs-on: linux-aarch64-cpu-4 + gy006; scale set: linux-aarch64-cpu-4-buildkit-gy006"><span class="machine-label">gy006</span><span class="machine-npu"> · cpu</span></div>
      </div>
    </div>
  </div>
</div>

<div class="cluster-card" data-name="sh-002">
  <div class="cluster-card-header">
    <span class="cluster-name">sh-002</span>
    <span class="cluster-meta">15 projects · 53 labels</span>
  </div>
  <div class="cluster-body">
    <div class="project-row" data-search="Ascend/Ascend-CI Ascend/Ascend-CI linux-amd64-a5-1-ascend-ci linux-amd64-a5-1 linux-amd64-a5-2-ascend-ci linux-amd64-a5-2 linux-amd64-a5-4-ascend-ci linux-amd64-a5-4 linux-amd64-a5-8-ascend-ci linux-amd64-a5-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/Ascend-CI</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/Ascend-CI" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-amd64-a5-1-ascend-ci" data-npu="npu" title="runs-on: linux-amd64-a5-1; scale set: linux-amd64-a5-1-ascend-ci"><span class="machine-label">linux-amd64-a5-1</span><span class="machine-npu"> · 1 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-2-ascend-ci" data-npu="npu" title="runs-on: linux-amd64-a5-2; scale set: linux-amd64-a5-2-ascend-ci"><span class="machine-label">linux-amd64-a5-2</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-4-ascend-ci" data-npu="npu" title="runs-on: linux-amd64-a5-4; scale set: linux-amd64-a5-4-ascend-ci"><span class="machine-label">linux-amd64-a5-4</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-8-ascend-ci" data-npu="npu" title="runs-on: linux-amd64-a5-8; scale set: linux-amd64-a5-8-ascend-ci"><span class="machine-label">linux-amd64-a5-8</span><span class="machine-npu"> · 8 × npu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="Ascend/DeepEP Ascend/DeepEP linux-amd64-a5-1 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-4 linux-amd64-a5-8 linux-amd64-a5-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/DeepEP</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/DeepEP" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-amd64-a5-1" data-npu="npu" title="runs-on: linux-amd64-a5-1; scale set: linux-amd64-a5-1"><span class="machine-label">linux-amd64-a5-1</span><span class="machine-npu"> · 1 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-2" data-npu="npu" title="runs-on: linux-amd64-a5-2; scale set: linux-amd64-a5-2"><span class="machine-label">linux-amd64-a5-2</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-4" data-npu="npu" title="runs-on: linux-amd64-a5-4; scale set: linux-amd64-a5-4"><span class="machine-label">linux-amd64-a5-4</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-8" data-npu="npu" title="runs-on: linux-amd64-a5-8; scale set: linux-amd64-a5-8"><span class="machine-label">linux-amd64-a5-8</span><span class="machine-npu"> · 8 × npu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="Ascend/pytorch Ascend/pytorch linux-amd64-a5-2 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-4 linux-amd64-a5-8 linux-amd64-a5-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/pytorch</span>
          <span class="project-count">3 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/pytorch" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-amd64-a5-2" data-npu="npu" title="runs-on: linux-amd64-a5-2; scale set: linux-amd64-a5-2"><span class="machine-label">linux-amd64-a5-2</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-4" data-npu="npu" title="runs-on: linux-amd64-a5-4; scale set: linux-amd64-a5-4"><span class="machine-label">linux-amd64-a5-4</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-8" data-npu="npu" title="runs-on: linux-amd64-a5-8; scale set: linux-amd64-a5-8"><span class="machine-label">linux-amd64-a5-8</span><span class="machine-npu"> · 8 × npu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="Ascend/sglang Ascend/sglang linux-amd64-a5-1 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-4 linux-amd64-a5-8 linux-amd64-a5-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">Ascend/sglang</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/Ascend/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-amd64-a5-1" data-npu="npu" title="runs-on: linux-amd64-a5-1; scale set: linux-amd64-a5-1"><span class="machine-label">linux-amd64-a5-1</span><span class="machine-npu"> · 1 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-2" data-npu="npu" title="runs-on: linux-amd64-a5-2; scale set: linux-amd64-a5-2"><span class="machine-label">linux-amd64-a5-2</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-4" data-npu="npu" title="runs-on: linux-amd64-a5-4; scale set: linux-amd64-a5-4"><span class="machine-label">linux-amd64-a5-4</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-8" data-npu="npu" title="runs-on: linux-amd64-a5-8; scale set: linux-amd64-a5-8"><span class="machine-label">linux-amd64-a5-8</span><span class="machine-npu"> · 8 × npu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="ascend-gha-runners/vllm-ascend ascend-gha-runners/vllm-ascend linux-amd64-a5-2 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-4 linux-amd64-a5-8 linux-amd64-a5-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">ascend-gha-runners/vllm-ascend</span>
          <span class="project-count">3 labels</span>
        </button>
        <a class="project-link" href="https://github.com/ascend-gha-runners/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-amd64-a5-2" data-npu="npu" title="runs-on: linux-amd64-a5-2; scale set: linux-amd64-a5-2"><span class="machine-label">linux-amd64-a5-2</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-4" data-npu="npu" title="runs-on: linux-amd64-a5-4; scale set: linux-amd64-a5-4"><span class="machine-label">linux-amd64-a5-4</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-8" data-npu="npu" title="runs-on: linux-amd64-a5-8; scale set: linux-amd64-a5-8"><span class="machine-label">linux-amd64-a5-8</span><span class="machine-npu"> · 8 × npu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="fla-org/flash-linear-attention fla-org/flash-linear-attention linux-amd64-a5-fla-fed-1 linux-amd64-a5-fla-fed-1 linux-aarch64-a5-1 linux-amd64-a5-1 linux-amd64-a5-fla-fed-2 linux-amd64-a5-fla-fed-2 linux-aarch64-a5-2 linux-amd64-a5-2 linux-amd64-a5-fla-fed-4 linux-amd64-a5-fla-fed-4 linux-aarch64-a5-4 linux-amd64-a5-4 linux-amd64-a5-fla-fed-8 linux-amd64-a5-fla-fed-8 linux-aarch64-a5-8 linux-amd64-a5-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">fla-org/flash-linear-attention</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/fla-org/flash-linear-attention" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-amd64-a5-fla-fed-1" data-npu="npu" title="runs-on: linux-amd64-a5-fla-fed-1 + linux-aarch64-a5-1 + linux-amd64-a5-1; scale set: linux-amd64-a5-fla-fed-1"><span class="machine-label">linux-amd64-a5-1</span><span class="machine-npu"> · 1 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-fla-fed-2" data-npu="npu" title="runs-on: linux-amd64-a5-fla-fed-2 + linux-aarch64-a5-2 + linux-amd64-a5-2; scale set: linux-amd64-a5-fla-fed-2"><span class="machine-label">linux-amd64-a5-2</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-fla-fed-4" data-npu="npu" title="runs-on: linux-amd64-a5-fla-fed-4 + linux-aarch64-a5-4 + linux-amd64-a5-4; scale set: linux-amd64-a5-fla-fed-4"><span class="machine-label">linux-amd64-a5-4</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-fla-fed-8" data-npu="npu" title="runs-on: linux-amd64-a5-fla-fed-8 + linux-aarch64-a5-8 + linux-amd64-a5-8; scale set: linux-amd64-a5-fla-fed-8"><span class="machine-label">linux-amd64-a5-8</span><span class="machine-npu"> · 8 × npu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="khalil2ji3mp6/sglang-pri khalil2ji3mp6/sglang-pri linux-amd64-a5-sglang-pri-fed-1 linux-amd64-a5-sglang-pri-fed-1 linux-amd64-a5-1 linux-amd64-a5-sglang-pri-fed-2 linux-amd64-a5-sglang-pri-fed-2 linux-amd64-a5-2 linux-amd64-a5-sglang-pri-fed-4 linux-amd64-a5-sglang-pri-fed-4 linux-amd64-a5-4 linux-amd64-a5-sglang-pri-fed-8 linux-amd64-a5-sglang-pri-fed-8 linux-amd64-a5-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">khalil2ji3mp6/sglang-pri</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/khalil2ji3mp6/sglang-pri" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-amd64-a5-sglang-pri-fed-1" data-npu="npu" title="runs-on: linux-amd64-a5-sglang-pri-fed-1 + linux-amd64-a5-1; scale set: linux-amd64-a5-sglang-pri-fed-1"><span class="machine-label">linux-amd64-a5-1</span><span class="machine-npu"> · 1 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-sglang-pri-fed-2" data-npu="npu" title="runs-on: linux-amd64-a5-sglang-pri-fed-2 + linux-amd64-a5-2; scale set: linux-amd64-a5-sglang-pri-fed-2"><span class="machine-label">linux-amd64-a5-2</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-sglang-pri-fed-4" data-npu="npu" title="runs-on: linux-amd64-a5-sglang-pri-fed-4 + linux-amd64-a5-4; scale set: linux-amd64-a5-sglang-pri-fed-4"><span class="machine-label">linux-amd64-a5-4</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-sglang-pri-fed-8" data-npu="npu" title="runs-on: linux-amd64-a5-sglang-pri-fed-8 + linux-amd64-a5-8; scale set: linux-amd64-a5-sglang-pri-fed-8"><span class="machine-label">linux-amd64-a5-8</span><span class="machine-npu"> · 8 × npu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="mooncake-ai-test/mooncake mooncake-ai-test/mooncake linux-amd64-a5-mooncake-fed-2 linux-amd64-a5-mooncake-fed-2 linux-amd64-a5-2- linux-amd64-a5-mooncake-fed-4 linux-amd64-a5-mooncake-fed-4 linux-amd64-a5-4- linux-amd64-a5-mooncake-fed-8 linux-amd64-a5-mooncake-fed-8 linux-amd64-a5-8-">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">mooncake-ai-test/mooncake</span>
          <span class="project-count">3 labels</span>
        </button>
        <a class="project-link" href="https://github.com/mooncake-ai-test/mooncake" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-amd64-a5-mooncake-fed-2" data-npu="npu" title="runs-on: linux-amd64-a5-mooncake-fed-2 + linux-amd64-a5-2-; scale set: linux-amd64-a5-mooncake-fed-2"><span class="machine-label">linux-amd64-a5-2</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-mooncake-fed-4" data-npu="npu" title="runs-on: linux-amd64-a5-mooncake-fed-4 + linux-amd64-a5-4-; scale set: linux-amd64-a5-mooncake-fed-4"><span class="machine-label">linux-amd64-a5-4</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-mooncake-fed-8" data-npu="npu" title="runs-on: linux-amd64-a5-mooncake-fed-8 + linux-amd64-a5-8-; scale set: linux-amd64-a5-mooncake-fed-8"><span class="machine-label">linux-amd64-a5-8</span><span class="machine-npu"> · 8 × npu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:ascend-gha-runners org:ascend-gha-runners linux-amd64-a5-0-sh002 linux-amd64-a5-0 linux-amd64-a5-0-sh002 linux-amd64-a5-2-sh002 linux-amd64-a5 linux-amd64-a5-2 linux-amd64-a5-2-sh002 linux-amd64-a5-0-sh002-sglang linux-amd64-a5-0-sh002-sglang">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:ascend-gha-runners</span>
          <span class="project-count">3 labels</span>
        </button>
        <a class="project-link" href="https://github.com/org:ascend-gha-runners" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="linux-amd64-a5-0-sh002" data-npu="on-demand" title="runs-on: linux-amd64-a5-0 + linux-amd64-a5-0-sh002; scale set: linux-amd64-a5-0-sh002"><span class="machine-label">linux-amd64-a5-0</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-amd64-a5-2-sh002" data-npu="npu" title="runs-on: linux-amd64-a5 + linux-amd64-a5-2 + linux-amd64-a5-2-sh002; scale set: linux-amd64-a5-2-sh002"><span class="machine-label">linux-amd64-a5</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine machine--ondemand" data-label="linux-amd64-a5-0-sh002-sglang" data-npu="on-demand" title="runs-on: linux-amd64-a5-0-sh002-sglang; scale set: linux-amd64-a5-0-sh002-sglang"><span class="machine-label">linux-amd64-a5-0-sh002-sglang</span><span class="machine-npu"> · on-demand</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sgl-kernel-npu sgl-project/sgl-kernel-npu linux-amd64-a5-1 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-4 linux-amd64-a5-8 linux-amd64-a5-8 linux-amd64-a5-1-tilelang-sh-002 linux-amd64-a5-1-tilelang">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sgl-kernel-npu</span>
          <span class="project-count">5 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sgl-kernel-npu" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-amd64-a5-1" data-npu="npu" title="runs-on: linux-amd64-a5-1; scale set: linux-amd64-a5-1"><span class="machine-label">linux-amd64-a5-1</span><span class="machine-npu"> · 1 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-2" data-npu="npu" title="runs-on: linux-amd64-a5-2; scale set: linux-amd64-a5-2"><span class="machine-label">linux-amd64-a5-2</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-4" data-npu="npu" title="runs-on: linux-amd64-a5-4; scale set: linux-amd64-a5-4"><span class="machine-label">linux-amd64-a5-4</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-8" data-npu="npu" title="runs-on: linux-amd64-a5-8; scale set: linux-amd64-a5-8"><span class="machine-label">linux-amd64-a5-8</span><span class="machine-npu"> · 8 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-1-tilelang-sh-002" data-npu="npu" title="runs-on: linux-amd64-a5-1-tilelang; scale set: linux-amd64-a5-1-tilelang-sh-002"><span class="machine-label">linux-amd64-a5-1-tilelang</span><span class="machine-npu"> · 1 × npu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sglang sgl-project/sglang linux-amd64-a5-1 linux-amd64-a5-1 linux-amd64-a5-2 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-4 linux-amd64-a5-8 linux-amd64-a5-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sglang</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sglang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-amd64-a5-1" data-npu="npu" title="runs-on: linux-amd64-a5-1; scale set: linux-amd64-a5-1"><span class="machine-label">linux-amd64-a5-1</span><span class="machine-npu"> · 1 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-2" data-npu="npu" title="runs-on: linux-amd64-a5-2; scale set: linux-amd64-a5-2"><span class="machine-label">linux-amd64-a5-2</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-4" data-npu="npu" title="runs-on: linux-amd64-a5-4; scale set: linux-amd64-a5-4"><span class="machine-label">linux-amd64-a5-4</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-8" data-npu="npu" title="runs-on: linux-amd64-a5-8; scale set: linux-amd64-a5-8"><span class="machine-label">linux-amd64-a5-8</span><span class="machine-npu"> · 8 × npu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="tile-ai/tilelang tile-ai/tilelang linux-amd64-a5-1-sh-002 linux-amd64-a5-1 linux-amd64-a5-2-sh-002 linux-amd64-a5-2 linux-amd64-a5-4-sh-002 linux-amd64-a5-4 linux-amd64-a5-8-sh-002 linux-amd64-a5-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">tile-ai/tilelang</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/tile-ai/tilelang" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-amd64-a5-1-sh-002" data-npu="npu" title="runs-on: linux-amd64-a5-1; scale set: linux-amd64-a5-1-sh-002"><span class="machine-label">linux-amd64-a5-1</span><span class="machine-npu"> · 1 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-2-sh-002" data-npu="npu" title="runs-on: linux-amd64-a5-2; scale set: linux-amd64-a5-2-sh-002"><span class="machine-label">linux-amd64-a5-2</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-4-sh-002" data-npu="npu" title="runs-on: linux-amd64-a5-4; scale set: linux-amd64-a5-4-sh-002"><span class="machine-label">linux-amd64-a5-4</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-8-sh-002" data-npu="npu" title="runs-on: linux-amd64-a5-8; scale set: linux-amd64-a5-8-sh-002"><span class="machine-label">linux-amd64-a5-8</span><span class="machine-npu"> · 8 × npu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="tile-ai/tilelang-mlir-ascend tile-ai/tilelang-mlir-ascend linux-amd64-a5-1-sh-002 linux-amd64-a5-1 linux-amd64-a5-2-sh-002 linux-amd64-a5-2 linux-amd64-a5-4-sh-002 linux-amd64-a5-4 linux-amd64-a5-8-sh-002 linux-amd64-a5-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">tile-ai/tilelang-mlir-ascend</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/tile-ai/tilelang-mlir-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-amd64-a5-1-sh-002" data-npu="npu" title="runs-on: linux-amd64-a5-1; scale set: linux-amd64-a5-1-sh-002"><span class="machine-label">linux-amd64-a5-1</span><span class="machine-npu"> · 1 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-2-sh-002" data-npu="npu" title="runs-on: linux-amd64-a5-2; scale set: linux-amd64-a5-2-sh-002"><span class="machine-label">linux-amd64-a5-2</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-4-sh-002" data-npu="npu" title="runs-on: linux-amd64-a5-4; scale set: linux-amd64-a5-4-sh-002"><span class="machine-label">linux-amd64-a5-4</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-8-sh-002" data-npu="npu" title="runs-on: linux-amd64-a5-8; scale set: linux-amd64-a5-8-sh-002"><span class="machine-label">linux-amd64-a5-8</span><span class="machine-npu"> · 8 × npu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="triton-lang/triton-ascend triton-lang/triton-ascend linux-amd64-a5-2 linux-amd64-a5-2 linux-amd64-a5-4 linux-amd64-a5-4 linux-amd64-a5-8 linux-amd64-a5-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">triton-lang/triton-ascend</span>
          <span class="project-count">3 labels</span>
        </button>
        <a class="project-link" href="https://github.com/triton-lang/triton-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-amd64-a5-2" data-npu="npu" title="runs-on: linux-amd64-a5-2; scale set: linux-amd64-a5-2"><span class="machine-label">linux-amd64-a5-2</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-4" data-npu="npu" title="runs-on: linux-amd64-a5-4; scale set: linux-amd64-a5-4"><span class="machine-label">linux-amd64-a5-4</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-amd64-a5-8" data-npu="npu" title="runs-on: linux-amd64-a5-8; scale set: linux-amd64-a5-8"><span class="machine-label">linux-amd64-a5-8</span><span class="machine-npu"> · 8 × npu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl-rsi verl-project/verl-rsi linux-amd64-a5-0 linux-amd64-a5-0">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl-rsi</span>
          <span class="project-count">1 label</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl-rsi" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="linux-amd64-a5-0" data-npu="on-demand" title="runs-on: linux-amd64-a5-0; scale set: linux-amd64-a5-0"><span class="machine-label">linux-amd64-a5-0</span><span class="machine-npu"> · on-demand</span></div>
      </div>
    </div>
  </div>
</div>

<div class="cluster-card" data-name="wlcb-001">
  <div class="cluster-card-header">
    <span class="cluster-name">wlcb-001</span>
    <span class="cluster-meta">14 projects · 148 labels</span>
  </div>
  <div class="cluster-body">
    <div class="project-row" data-search="XPU-Forces/mojo_opset XPU-Forces/mojo_opset linux-aarch64-a2-mojo-fed-1 linux-aarch64-a2-mojo-fed-1 linux-aarch64-a2b3-1 linux-aarch64-a2b3-1-hk-001 linux-aarch64-a2-mojo-fed-2 linux-aarch64-a2-mojo-fed-2 linux-aarch64-a2b3-2 linux-aarch64-a2b3-2-hk-001 linux-aarch64-a2-mojo-fed-4 linux-aarch64-a2-mojo-fed-4 linux-aarch64-a2b3-4 linux-aarch64-a2b3-4-hk-001 linux-aarch64-a2-mojo-fed-8 linux-aarch64-a2-mojo-fed-8 linux-aarch64-a2b3-8 linux-aarch64-a2b3-8-hk-001">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">XPU-Forces/mojo_opset</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/XPU-Forces/mojo_opset" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-mojo-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-mojo-fed-1 + linux-aarch64-a2b3-1 + linux-aarch64-a2b3-1-hk-001; scale set: linux-aarch64-a2-mojo-fed-1"><span class="machine-label">linux-aarch64-a2b3-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-mojo-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-mojo-fed-2 + linux-aarch64-a2b3-2 + linux-aarch64-a2b3-2-hk-001; scale set: linux-aarch64-a2-mojo-fed-2"><span class="machine-label">linux-aarch64-a2b3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-mojo-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-mojo-fed-4 + linux-aarch64-a2b3-4 + linux-aarch64-a2b3-4-hk-001; scale set: linux-aarch64-a2-mojo-fed-4"><span class="machine-label">linux-aarch64-a2b3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-mojo-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-mojo-fed-8 + linux-aarch64-a2b3-8 + linux-aarch64-a2b3-8-hk-001; scale set: linux-aarch64-a2-mojo-fed-8"><span class="machine-label">linux-aarch64-a2b3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="fla-org/flash-linear-attention fla-org/flash-linear-attention linux-aarch64-a2-fla-fed-1 linux-aarch64-a2-fla-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-fla-fed-2 linux-aarch64-a2-fla-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-fla-fed-4 linux-aarch64-a2-fla-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-fla-fed-8 linux-aarch64-a2-fla-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">fla-org/flash-linear-attention</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/fla-org/flash-linear-attention" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-fla-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fla-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-fla-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fla-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fla-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-fla-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fla-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fla-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-fla-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fla-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fla-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-fla-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="hiyouga/LlamaFactory hiyouga/LlamaFactory linux-aarch64-a2-llamafactory-fed-1 linux-aarch64-a2-llamafactory-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-llamafactory-fed-2 linux-aarch64-a2-llamafactory-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-llamafactory-fed-4 linux-aarch64-a2-llamafactory-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-llamafactory-fed-8 linux-aarch64-a2-llamafactory-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">hiyouga/LlamaFactory</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/hiyouga/LlamaFactory" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-llamafactory-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-llamafactory-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-llamafactory-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-llamafactory-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-llamafactory-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-llamafactory-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-llamafactory-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-llamafactory-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-llamafactory-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-llamafactory-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-llamafactory-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-llamafactory-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="lan3jin/ascend-ci-smoke lan3jin/ascend-ci-smoke linux-aarch64-a2-smoke-fed-1 linux-aarch64-a2-smoke-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-smoke-fed-2 linux-aarch64-a2-smoke-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-smoke-fed-4 linux-aarch64-a2-smoke-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-smoke-fed-8 linux-aarch64-a2-smoke-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">lan3jin/ascend-ci-smoke</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/lan3jin/ascend-ci-smoke" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-smoke-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-smoke-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-smoke-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-smoke-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-smoke-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-smoke-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-smoke-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-smoke-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-smoke-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-smoke-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-smoke-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-smoke-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="modelscope/ms-swift modelscope/ms-swift linux-aarch64-a2-swift-fed-1 linux-aarch64-a2-swift-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-swift-fed-2 linux-aarch64-a2-swift-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-swift-fed-4 linux-aarch64-a2-swift-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-swift-fed-8 linux-aarch64-a2-swift-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">modelscope/ms-swift</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/modelscope/ms-swift" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-swift-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-swift-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-swift-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-swift-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-swift-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-swift-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-swift-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-swift-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-swift-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-swift-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-swift-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-swift-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="mooncake-ai-test/mooncake mooncake-ai-test/mooncake linux-aarch64-a2-mooncake-fed-2 linux-aarch64-a2-mooncake-fed-2 linux-aarch64-a2-2- linux-aarch64-a2-mooncake-fed-4 linux-aarch64-a2-mooncake-fed-4 linux-aarch64-a2-4- linux-aarch64-a2-mooncake-fed-8 linux-aarch64-a2-mooncake-fed-8 linux-aarch64-a2-8-">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">mooncake-ai-test/mooncake</span>
          <span class="project-count">3 labels</span>
        </button>
        <a class="project-link" href="https://github.com/mooncake-ai-test/mooncake" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-mooncake-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-mooncake-fed-2 + linux-aarch64-a2-2-; scale set: linux-aarch64-a2-mooncake-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-mooncake-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-mooncake-fed-4 + linux-aarch64-a2-4-; scale set: linux-aarch64-a2-mooncake-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-mooncake-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-mooncake-fed-8 + linux-aarch64-a2-8-; scale set: linux-aarch64-a2-mooncake-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="nv-action/vllm-benchmarks nv-action/vllm-benchmarks linux-aarch64-a2-1-vllm-bench-p1 linux-aarch64-a2-1-vllm-bench-p1 linux-aarch64-a2-1 prior=1 linux-aarch64-a2-1-vllm-bench-p2 linux-aarch64-a2-1-vllm-bench-p2 linux-aarch64-a2-1 prior=2 linux-aarch64-a2-1-vllm-bench-p3 linux-aarch64-a2-1-vllm-bench-p3 linux-aarch64-a2-1 prior=3 linux-aarch64-a2-1-vllm-bench-p4 linux-aarch64-a2-1-vllm-bench-p4 linux-aarch64-a2-1 prior=4 linux-aarch64-a2-1-vllm-bench-p5 linux-aarch64-a2-1-vllm-bench-p5 linux-aarch64-a2-1 prior=5 linux-aarch64-a2-1-vllm-bench-p6 linux-aarch64-a2-1-vllm-bench-p6 linux-aarch64-a2-1 prior=6 linux-aarch64-a2-1-vllm-bench-p7 linux-aarch64-a2-1-vllm-bench-p7 linux-aarch64-a2-1 prior=7 linux-aarch64-a2-1-vllm-bench-p8 linux-aarch64-a2-1-vllm-bench-p8 linux-aarch64-a2-1 prior=8 linux-aarch64-a2-1-vllm-bench-p9 linux-aarch64-a2-1-vllm-bench-p9 linux-aarch64-a2-1 prior=9 linux-aarch64-a2-2-vllm-bench-p1 linux-aarch64-a2-2-vllm-bench-p1 linux-aarch64-a2-2 prior=1 linux-aarch64-a2-2-vllm-bench-p2 linux-aarch64-a2-2-vllm-bench-p2 linux-aarch64-a2-2 prior=2 linux-aarch64-a2-2-vllm-bench-p3 linux-aarch64-a2-2-vllm-bench-p3 linux-aarch64-a2-2 prior=3 linux-aarch64-a2-2-vllm-bench-p4 linux-aarch64-a2-2-vllm-bench-p4 linux-aarch64-a2-2 prior=4 linux-aarch64-a2-2-vllm-bench-p5 linux-aarch64-a2-2-vllm-bench-p5 linux-aarch64-a2-2 prior=5 linux-aarch64-a2-2-vllm-bench-p6 linux-aarch64-a2-2-vllm-bench-p6 linux-aarch64-a2-2 prior=6 linux-aarch64-a2-2-vllm-bench-p7 linux-aarch64-a2-2-vllm-bench-p7 linux-aarch64-a2-2 prior=7 linux-aarch64-a2-2-vllm-bench-p8 linux-aarch64-a2-2-vllm-bench-p8 linux-aarch64-a2-2 prior=8 linux-aarch64-a2-2-vllm-bench-p9 linux-aarch64-a2-2-vllm-bench-p9 linux-aarch64-a2-2 prior=9 linux-aarch64-a2-4-vllm-bench-p1 linux-aarch64-a2-4-vllm-bench-p1 linux-aarch64-a2-4 prior=1 linux-aarch64-a2-4-vllm-bench-p2 linux-aarch64-a2-4-vllm-bench-p2 linux-aarch64-a2-4 prior=2 linux-aarch64-a2-4-vllm-bench-p3 linux-aarch64-a2-4-vllm-bench-p3 linux-aarch64-a2-4 prior=3 linux-aarch64-a2-4-vllm-bench-p4 linux-aarch64-a2-4-vllm-bench-p4 linux-aarch64-a2-4 prior=4 linux-aarch64-a2-4-vllm-bench-p5 linux-aarch64-a2-4-vllm-bench-p5 linux-aarch64-a2-4 prior=5 linux-aarch64-a2-4-vllm-bench-p6 linux-aarch64-a2-4-vllm-bench-p6 linux-aarch64-a2-4 prior=6 linux-aarch64-a2-4-vllm-bench-p7 linux-aarch64-a2-4-vllm-bench-p7 linux-aarch64-a2-4 prior=7 linux-aarch64-a2-4-vllm-bench-p8 linux-aarch64-a2-4-vllm-bench-p8 linux-aarch64-a2-4 prior=8 linux-aarch64-a2-4-vllm-bench-p9 linux-aarch64-a2-4-vllm-bench-p9 linux-aarch64-a2-4 prior=9 linux-aarch64-a2-8-vllm-bench-p1 linux-aarch64-a2-8-vllm-bench-p1 linux-aarch64-a2-8 prior=1 linux-aarch64-a2-8-vllm-bench-p2 linux-aarch64-a2-8-vllm-bench-p2 linux-aarch64-a2-8 prior=2 linux-aarch64-a2-8-vllm-bench-p3 linux-aarch64-a2-8-vllm-bench-p3 linux-aarch64-a2-8 prior=3 linux-aarch64-a2-8-vllm-bench-p4 linux-aarch64-a2-8-vllm-bench-p4 linux-aarch64-a2-8 prior=4 linux-aarch64-a2-8-vllm-bench-p5 linux-aarch64-a2-8-vllm-bench-p5 linux-aarch64-a2-8 prior=5 linux-aarch64-a2-8-vllm-bench-p6 linux-aarch64-a2-8-vllm-bench-p6 linux-aarch64-a2-8 prior=6 linux-aarch64-a2-8-vllm-bench-p7 linux-aarch64-a2-8-vllm-bench-p7 linux-aarch64-a2-8 prior=7 linux-aarch64-a2-8-vllm-bench-p8 linux-aarch64-a2-8-vllm-bench-p8 linux-aarch64-a2-8 prior=8 linux-aarch64-a2-8-vllm-bench-p9 linux-aarch64-a2-8-vllm-bench-p9 linux-aarch64-a2-8 prior=9 linux-aarch64-a2-1-vllm-bench-p10 linux-aarch64-a2-1-vllm-bench-p10 linux-aarch64-a2-1 prior=10 linux-aarch64-a2-2-vllm-bench-p10 linux-aarch64-a2-2-vllm-bench-p10 linux-aarch64-a2-2 prior=10 linux-aarch64-a2-4-vllm-bench-p10 linux-aarch64-a2-4-vllm-bench-p10 linux-aarch64-a2-4 prior=10 linux-aarch64-a2-8-vllm-bench-p10 linux-aarch64-a2-8-vllm-bench-p10 linux-aarch64-a2-8 prior=10 linux-aarch64-a2b3-1-vllm-bench-p1 linux-aarch64-a2b3-1-vllm-bench-p1 linux-aarch64-a2b3-1 prior=1 linux-aarch64-a2b3-1-vllm-bench-p2 linux-aarch64-a2b3-1-vllm-bench-p2 linux-aarch64-a2b3-1 prior=2 linux-aarch64-a2b3-1-vllm-bench-p3 linux-aarch64-a2b3-1-vllm-bench-p3 linux-aarch64-a2b3-1 prior=3 linux-aarch64-a2b3-1-vllm-bench-p4 linux-aarch64-a2b3-1-vllm-bench-p4 linux-aarch64-a2b3-1 prior=4 linux-aarch64-a2b3-1-vllm-bench-p5 linux-aarch64-a2b3-1-vllm-bench-p5 linux-aarch64-a2b3-1 prior=5 linux-aarch64-a2b3-1-vllm-bench-p6 linux-aarch64-a2b3-1-vllm-bench-p6 linux-aarch64-a2b3-1 prior=6 linux-aarch64-a2b3-1-vllm-bench-p7 linux-aarch64-a2b3-1-vllm-bench-p7 linux-aarch64-a2b3-1 prior=7 linux-aarch64-a2b3-1-vllm-bench-p8 linux-aarch64-a2b3-1-vllm-bench-p8 linux-aarch64-a2b3-1 prior=8 linux-aarch64-a2b3-1-vllm-bench-p9 linux-aarch64-a2b3-1-vllm-bench-p9 linux-aarch64-a2b3-1 prior=9 linux-aarch64-a2b3-2-vllm-bench-p1 linux-aarch64-a2b3-2-vllm-bench-p1 linux-aarch64-a2b3-2 prior=1 linux-aarch64-a2b3-2-vllm-bench-p2 linux-aarch64-a2b3-2-vllm-bench-p2 linux-aarch64-a2b3-2 prior=2 linux-aarch64-a2b3-2-vllm-bench-p3 linux-aarch64-a2b3-2-vllm-bench-p3 linux-aarch64-a2b3-2 prior=3 linux-aarch64-a2b3-2-vllm-bench-p4 linux-aarch64-a2b3-2-vllm-bench-p4 linux-aarch64-a2b3-2 prior=4 linux-aarch64-a2b3-2-vllm-bench-p5 linux-aarch64-a2b3-2-vllm-bench-p5 linux-aarch64-a2b3-2 prior=5 linux-aarch64-a2b3-2-vllm-bench-p6 linux-aarch64-a2b3-2-vllm-bench-p6 linux-aarch64-a2b3-2 prior=6 linux-aarch64-a2b3-2-vllm-bench-p7 linux-aarch64-a2b3-2-vllm-bench-p7 linux-aarch64-a2b3-2 prior=7 linux-aarch64-a2b3-2-vllm-bench-p8 linux-aarch64-a2b3-2-vllm-bench-p8 linux-aarch64-a2b3-2 prior=8 linux-aarch64-a2b3-2-vllm-bench-p9 linux-aarch64-a2b3-2-vllm-bench-p9 linux-aarch64-a2b3-2 prior=9 linux-aarch64-a2b3-4-vllm-bench-p1 linux-aarch64-a2b3-4-vllm-bench-p1 linux-aarch64-a2b3-4 prior=1 linux-aarch64-a2b3-4-vllm-bench-p2 linux-aarch64-a2b3-4-vllm-bench-p2 linux-aarch64-a2b3-4 prior=2 linux-aarch64-a2b3-4-vllm-bench-p3 linux-aarch64-a2b3-4-vllm-bench-p3 linux-aarch64-a2b3-4 prior=3 linux-aarch64-a2b3-4-vllm-bench-p4 linux-aarch64-a2b3-4-vllm-bench-p4 linux-aarch64-a2b3-4 prior=4 linux-aarch64-a2b3-4-vllm-bench-p5 linux-aarch64-a2b3-4-vllm-bench-p5 linux-aarch64-a2b3-4 prior=5 linux-aarch64-a2b3-4-vllm-bench-p6 linux-aarch64-a2b3-4-vllm-bench-p6 linux-aarch64-a2b3-4 prior=6 linux-aarch64-a2b3-4-vllm-bench-p7 linux-aarch64-a2b3-4-vllm-bench-p7 linux-aarch64-a2b3-4 prior=7 linux-aarch64-a2b3-4-vllm-bench-p8 linux-aarch64-a2b3-4-vllm-bench-p8 linux-aarch64-a2b3-4 prior=8 linux-aarch64-a2b3-4-vllm-bench-p9 linux-aarch64-a2b3-4-vllm-bench-p9 linux-aarch64-a2b3-4 prior=9 linux-aarch64-a2b3-8-vllm-bench-p1 linux-aarch64-a2b3-8-vllm-bench-p1 linux-aarch64-a2b3-8 prior=1 linux-aarch64-a2b3-8-vllm-bench-p2 linux-aarch64-a2b3-8-vllm-bench-p2 linux-aarch64-a2b3-8 prior=2 linux-aarch64-a2b3-8-vllm-bench-p3 linux-aarch64-a2b3-8-vllm-bench-p3 linux-aarch64-a2b3-8 prior=3 linux-aarch64-a2b3-8-vllm-bench-p4 linux-aarch64-a2b3-8-vllm-bench-p4 linux-aarch64-a2b3-8 prior=4 linux-aarch64-a2b3-8-vllm-bench-p5 linux-aarch64-a2b3-8-vllm-bench-p5 linux-aarch64-a2b3-8 prior=5 linux-aarch64-a2b3-8-vllm-bench-p6 linux-aarch64-a2b3-8-vllm-bench-p6 linux-aarch64-a2b3-8 prior=6 linux-aarch64-a2b3-8-vllm-bench-p7 linux-aarch64-a2b3-8-vllm-bench-p7 linux-aarch64-a2b3-8 prior=7 linux-aarch64-a2b3-8-vllm-bench-p8 linux-aarch64-a2b3-8-vllm-bench-p8 linux-aarch64-a2b3-8 prior=8 linux-aarch64-a2b3-8-vllm-bench-p9 linux-aarch64-a2b3-8-vllm-bench-p9 linux-aarch64-a2b3-8 prior=9 linux-aarch64-a2b3-1-vllm-bench-p10 linux-aarch64-a2b3-1-vllm-bench-p10 linux-aarch64-a2b3-1 prior=10 linux-aarch64-a2b3-2-vllm-bench-p10 linux-aarch64-a2b3-2-vllm-bench-p10 linux-aarch64-a2b3-2 prior=10 linux-aarch64-a2b3-4-vllm-bench-p10 linux-aarch64-a2b3-4-vllm-bench-p10 linux-aarch64-a2b3-4 prior=10 linux-aarch64-a2b3-8-vllm-bench-p10 linux-aarch64-a2b3-8-vllm-bench-p10 linux-aarch64-a2b3-8 prior=10">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">nv-action/vllm-benchmarks</span>
          <span class="project-count">80 labels</span>
        </button>
        <a class="project-link" href="https://github.com/nv-action/vllm-benchmarks" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p1 + linux-aarch64-a2-1 + prior=1; scale set: linux-aarch64-a2-1-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p2 + linux-aarch64-a2-1 + prior=2; scale set: linux-aarch64-a2-1-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p3 + linux-aarch64-a2-1 + prior=3; scale set: linux-aarch64-a2-1-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p4 + linux-aarch64-a2-1 + prior=4; scale set: linux-aarch64-a2-1-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p5 + linux-aarch64-a2-1 + prior=5; scale set: linux-aarch64-a2-1-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p6 + linux-aarch64-a2-1 + prior=6; scale set: linux-aarch64-a2-1-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p7 + linux-aarch64-a2-1 + prior=7; scale set: linux-aarch64-a2-1-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p8 + linux-aarch64-a2-1 + prior=8; scale set: linux-aarch64-a2-1-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p9 + linux-aarch64-a2-1 + prior=9; scale set: linux-aarch64-a2-1-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p1 + linux-aarch64-a2-2 + prior=1; scale set: linux-aarch64-a2-2-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p2 + linux-aarch64-a2-2 + prior=2; scale set: linux-aarch64-a2-2-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p3 + linux-aarch64-a2-2 + prior=3; scale set: linux-aarch64-a2-2-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p4 + linux-aarch64-a2-2 + prior=4; scale set: linux-aarch64-a2-2-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p5 + linux-aarch64-a2-2 + prior=5; scale set: linux-aarch64-a2-2-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p6 + linux-aarch64-a2-2 + prior=6; scale set: linux-aarch64-a2-2-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p7 + linux-aarch64-a2-2 + prior=7; scale set: linux-aarch64-a2-2-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p8 + linux-aarch64-a2-2 + prior=8; scale set: linux-aarch64-a2-2-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p9 + linux-aarch64-a2-2 + prior=9; scale set: linux-aarch64-a2-2-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p1 + linux-aarch64-a2-4 + prior=1; scale set: linux-aarch64-a2-4-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p2 + linux-aarch64-a2-4 + prior=2; scale set: linux-aarch64-a2-4-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p3 + linux-aarch64-a2-4 + prior=3; scale set: linux-aarch64-a2-4-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p4 + linux-aarch64-a2-4 + prior=4; scale set: linux-aarch64-a2-4-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p5 + linux-aarch64-a2-4 + prior=5; scale set: linux-aarch64-a2-4-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p6 + linux-aarch64-a2-4 + prior=6; scale set: linux-aarch64-a2-4-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p7 + linux-aarch64-a2-4 + prior=7; scale set: linux-aarch64-a2-4-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p8 + linux-aarch64-a2-4 + prior=8; scale set: linux-aarch64-a2-4-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p9 + linux-aarch64-a2-4 + prior=9; scale set: linux-aarch64-a2-4-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p1 + linux-aarch64-a2-8 + prior=1; scale set: linux-aarch64-a2-8-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p2 + linux-aarch64-a2-8 + prior=2; scale set: linux-aarch64-a2-8-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p3 + linux-aarch64-a2-8 + prior=3; scale set: linux-aarch64-a2-8-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p4 + linux-aarch64-a2-8 + prior=4; scale set: linux-aarch64-a2-8-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p5 + linux-aarch64-a2-8 + prior=5; scale set: linux-aarch64-a2-8-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p6 + linux-aarch64-a2-8 + prior=6; scale set: linux-aarch64-a2-8-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p7 + linux-aarch64-a2-8 + prior=7; scale set: linux-aarch64-a2-8-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p8 + linux-aarch64-a2-8 + prior=8; scale set: linux-aarch64-a2-8-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p9 + linux-aarch64-a2-8 + prior=9; scale set: linux-aarch64-a2-8-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-1-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-1-vllm-bench-p10 + linux-aarch64-a2-1 + prior=10; scale set: linux-aarch64-a2-1-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-2-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-2-vllm-bench-p10 + linux-aarch64-a2-2 + prior=10; scale set: linux-aarch64-a2-2-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-4-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-4-vllm-bench-p10 + linux-aarch64-a2-4 + prior=10; scale set: linux-aarch64-a2-4-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-8-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-8-vllm-bench-p10 + linux-aarch64-a2-8 + prior=10; scale set: linux-aarch64-a2-8-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p1 + linux-aarch64-a2b3-1 + prior=1; scale set: linux-aarch64-a2b3-1-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p2 + linux-aarch64-a2b3-1 + prior=2; scale set: linux-aarch64-a2b3-1-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p3 + linux-aarch64-a2b3-1 + prior=3; scale set: linux-aarch64-a2b3-1-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p4 + linux-aarch64-a2b3-1 + prior=4; scale set: linux-aarch64-a2b3-1-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p5 + linux-aarch64-a2b3-1 + prior=5; scale set: linux-aarch64-a2b3-1-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p6 + linux-aarch64-a2b3-1 + prior=6; scale set: linux-aarch64-a2b3-1-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p7 + linux-aarch64-a2b3-1 + prior=7; scale set: linux-aarch64-a2b3-1-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p8 + linux-aarch64-a2b3-1 + prior=8; scale set: linux-aarch64-a2b3-1-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p9 + linux-aarch64-a2b3-1 + prior=9; scale set: linux-aarch64-a2b3-1-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p1 + linux-aarch64-a2b3-2 + prior=1; scale set: linux-aarch64-a2b3-2-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p2 + linux-aarch64-a2b3-2 + prior=2; scale set: linux-aarch64-a2b3-2-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p3 + linux-aarch64-a2b3-2 + prior=3; scale set: linux-aarch64-a2b3-2-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p4 + linux-aarch64-a2b3-2 + prior=4; scale set: linux-aarch64-a2b3-2-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p5 + linux-aarch64-a2b3-2 + prior=5; scale set: linux-aarch64-a2b3-2-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p6 + linux-aarch64-a2b3-2 + prior=6; scale set: linux-aarch64-a2b3-2-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p7 + linux-aarch64-a2b3-2 + prior=7; scale set: linux-aarch64-a2b3-2-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p8 + linux-aarch64-a2b3-2 + prior=8; scale set: linux-aarch64-a2b3-2-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p9 + linux-aarch64-a2b3-2 + prior=9; scale set: linux-aarch64-a2b3-2-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p1 + linux-aarch64-a2b3-4 + prior=1; scale set: linux-aarch64-a2b3-4-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p2 + linux-aarch64-a2b3-4 + prior=2; scale set: linux-aarch64-a2b3-4-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p3 + linux-aarch64-a2b3-4 + prior=3; scale set: linux-aarch64-a2b3-4-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p4 + linux-aarch64-a2b3-4 + prior=4; scale set: linux-aarch64-a2b3-4-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p5 + linux-aarch64-a2b3-4 + prior=5; scale set: linux-aarch64-a2b3-4-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p6 + linux-aarch64-a2b3-4 + prior=6; scale set: linux-aarch64-a2b3-4-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p7 + linux-aarch64-a2b3-4 + prior=7; scale set: linux-aarch64-a2b3-4-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p8 + linux-aarch64-a2b3-4 + prior=8; scale set: linux-aarch64-a2b3-4-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p9 + linux-aarch64-a2b3-4 + prior=9; scale set: linux-aarch64-a2b3-4-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p1 + linux-aarch64-a2b3-8 + prior=1; scale set: linux-aarch64-a2b3-8-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p2 + linux-aarch64-a2b3-8 + prior=2; scale set: linux-aarch64-a2b3-8-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p3" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p3 + linux-aarch64-a2b3-8 + prior=3; scale set: linux-aarch64-a2b3-8-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p4 + linux-aarch64-a2b3-8 + prior=4; scale set: linux-aarch64-a2b3-8-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p5" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p5 + linux-aarch64-a2b3-8 + prior=5; scale set: linux-aarch64-a2b3-8-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p6" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p6 + linux-aarch64-a2b3-8 + prior=6; scale set: linux-aarch64-a2b3-8-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p7" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p7 + linux-aarch64-a2b3-8 + prior=7; scale set: linux-aarch64-a2b3-8-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p8 + linux-aarch64-a2b3-8 + prior=8; scale set: linux-aarch64-a2b3-8-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p9" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p9 + linux-aarch64-a2b3-8 + prior=9; scale set: linux-aarch64-a2b3-8-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-1-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-1-vllm-bench-p10 + linux-aarch64-a2b3-1 + prior=10; scale set: linux-aarch64-a2b3-1-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-2-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-2-vllm-bench-p10 + linux-aarch64-a2b3-2 + prior=10; scale set: linux-aarch64-a2b3-2-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-4-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-4-vllm-bench-p10 + linux-aarch64-a2b3-4 + prior=10; scale set: linux-aarch64-a2b3-4-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-8-vllm-bench-p10" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-8-vllm-bench-p10 + linux-aarch64-a2b3-8 + prior=10; scale set: linux-aarch64-a2b3-8-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:ascend-gha-runners org:ascend-gha-runners linux-aarch64-a2-0-wlcb001 linux-aarch64-a2-0 wlcb linux-aarch64-a2-0-wlcb001">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:ascend-gha-runners</span>
          <span class="project-count">1 label</span>
        </button>
        <a class="project-link" href="https://github.com/org:ascend-gha-runners" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a2-0-wlcb001" data-npu="on-demand" title="runs-on: linux-aarch64-a2-0 + wlcb + linux-aarch64-a2-0-wlcb001; scale set: linux-aarch64-a2-0-wlcb001"><span class="machine-label">wlcb</span><span class="machine-npu"> · on-demand</span></div>
      </div>
    </div>
    <div class="project-row" data-search="sgl-project/sglang-omni sgl-project/sglang-omni linux-aarch64-a2-sglang-omni-fed-1 linux-aarch64-a2-sglang-omni-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-sglang-omni-fed-2 linux-aarch64-a2-sglang-omni-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-sglang-omni-fed-4 linux-aarch64-a2-sglang-omni-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-sglang-omni-fed-8 linux-aarch64-a2-sglang-omni-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">sgl-project/sglang-omni</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/sgl-project/sglang-omni" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-sglang-omni-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-sglang-omni-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-sglang-omni-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-sglang-omni-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-sglang-omni-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-sglang-omni-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-sglang-omni-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-sglang-omni-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-sglang-omni-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-sglang-omni-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-sglang-omni-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-sglang-omni-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/uni-agent verl-project/uni-agent linux-aarch64-a2-uni-agent-fed-1 linux-aarch64-a2-uni-agent-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-uni-agent-fed-2 linux-aarch64-a2-uni-agent-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-uni-agent-fed-4 linux-aarch64-a2-uni-agent-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-uni-agent-fed-8 linux-aarch64-a2-uni-agent-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/uni-agent</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/uni-agent" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-uni-agent-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-uni-agent-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-uni-agent-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-uni-agent-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-uni-agent-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-uni-agent-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-uni-agent-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-uni-agent-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-uni-agent-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-uni-agent-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-uni-agent-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-uni-agent-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl verl-project/verl linux-aarch64-a2-verl-fed-1 linux-aarch64-a2-verl-fed-1 linux-aarch64-a2-verl-fed-2 linux-aarch64-a2-verl-fed-2 linux-aarch64-a2-verl-fed-4 linux-aarch64-a2-verl-fed-4 linux-aarch64-a2-verl-fed-8 linux-aarch64-a2-verl-fed-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-verl-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-fed-1; scale set: linux-aarch64-a2-verl-fed-1"><span class="machine-label">linux-aarch64-a2-verl-fed-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-verl-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-fed-2; scale set: linux-aarch64-a2-verl-fed-2"><span class="machine-label">linux-aarch64-a2-verl-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-verl-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-fed-4; scale set: linux-aarch64-a2-verl-fed-4"><span class="machine-label">linux-aarch64-a2-verl-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-verl-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-fed-8; scale set: linux-aarch64-a2-verl-fed-8"><span class="machine-label">linux-aarch64-a2-verl-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl-SpeCo verl-project/verl-SpeCo linux-aarch64-a2-verl-speco-fed-1 linux-aarch64-a2-verl-speco-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-verl-speco-fed-2 linux-aarch64-a2-verl-speco-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-verl-speco-fed-4 linux-aarch64-a2-verl-speco-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-verl-speco-fed-8 linux-aarch64-a2-verl-speco-fed-8 linux-aarch64-a2-8 linux-aarch64-a2b3-verl-speco-fed-1 linux-aarch64-a2b3-verl-speco-fed-1 linux-aarch64-a2b3-1 linux-aarch64-a2b3-verl-speco-fed-2 linux-aarch64-a2b3-verl-speco-fed-2 linux-aarch64-a2b3-2 linux-aarch64-a2b3-verl-speco-fed-4 linux-aarch64-a2b3-verl-speco-fed-4 linux-aarch64-a2b3-4 linux-aarch64-a2b3-verl-speco-fed-8 linux-aarch64-a2b3-verl-speco-fed-8 linux-aarch64-a2b3-8 linux-aarch64-a2b1b2b3-verl-speco-fed-1 linux-aarch64-a2b1b2b3-verl-speco-fed-1 linux-aarch64-a2b1b2b3-1 linux-aarch64-a2b1b2b3-verl-speco-fed-2 linux-aarch64-a2b1b2b3-verl-speco-fed-2 linux-aarch64-a2b1b2b3-2 linux-aarch64-a2b1b2b3-verl-speco-fed-4 linux-aarch64-a2b1b2b3-verl-speco-fed-4 linux-aarch64-a2b1b2b3-4 linux-aarch64-a2b1b2b3-verl-speco-fed-8 linux-aarch64-a2b1b2b3-verl-speco-fed-8 linux-aarch64-a2b1b2b3-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl-SpeCo</span>
          <span class="project-count">12 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl-SpeCo" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-verl-speco-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-speco-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-verl-speco-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-verl-speco-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-speco-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-verl-speco-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-verl-speco-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-speco-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-verl-speco-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-verl-speco-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-verl-speco-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-verl-speco-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-verl-speco-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-verl-speco-fed-1 + linux-aarch64-a2b3-1; scale set: linux-aarch64-a2b3-verl-speco-fed-1"><span class="machine-label">linux-aarch64-a2b3-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-verl-speco-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-verl-speco-fed-2 + linux-aarch64-a2b3-2; scale set: linux-aarch64-a2b3-verl-speco-fed-2"><span class="machine-label">linux-aarch64-a2b3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-verl-speco-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-verl-speco-fed-4 + linux-aarch64-a2b3-4; scale set: linux-aarch64-a2b3-verl-speco-fed-4"><span class="machine-label">linux-aarch64-a2b3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-verl-speco-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-verl-speco-fed-8 + linux-aarch64-a2b3-8; scale set: linux-aarch64-a2b3-verl-speco-fed-8"><span class="machine-label">linux-aarch64-a2b3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b2b3-verl-speco-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b2b3-verl-speco-fed-1 + linux-aarch64-a2b1b2b3-1; scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-1"><span class="machine-label">linux-aarch64-a2b1b2b3-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b2b3-verl-speco-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b2b3-verl-speco-fed-2 + linux-aarch64-a2b1b2b3-2; scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-2"><span class="machine-label">linux-aarch64-a2b1b2b3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b2b3-verl-speco-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b2b3-verl-speco-fed-4 + linux-aarch64-a2b1b2b3-4; scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-4"><span class="machine-label">linux-aarch64-a2b1b2b3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b2b3-verl-speco-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b2b3-verl-speco-fed-8 + linux-aarch64-a2b1b2b3-8; scale set: linux-aarch64-a2b1b2b3-verl-speco-fed-8"><span class="machine-label">linux-aarch64-a2b1b2b3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="verl-project/verl-omni verl-project/verl-omni linux-aarch64-a2-omni-fed-1 linux-aarch64-a2-omni-fed-1 linux-aarch64-a2-1 linux-aarch64-a2-omni-fed-2 linux-aarch64-a2-omni-fed-2 linux-aarch64-a2-2 linux-aarch64-a2-omni-fed-4 linux-aarch64-a2-omni-fed-4 linux-aarch64-a2-4 linux-aarch64-a2-omni-fed-8 linux-aarch64-a2-omni-fed-8 linux-aarch64-a2-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">verl-project/verl-omni</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/verl-project/verl-omni" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-omni-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-omni-fed-1 + linux-aarch64-a2-1; scale set: linux-aarch64-a2-omni-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-omni-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-omni-fed-2 + linux-aarch64-a2-2; scale set: linux-aarch64-a2-omni-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-omni-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-omni-fed-4 + linux-aarch64-a2-4; scale set: linux-aarch64-a2-omni-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-omni-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-omni-fed-8 + linux-aarch64-a2-8; scale set: linux-aarch64-a2-omni-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-project/vllm-ascend vllm-project/vllm-ascend linux-aarch64-a2-fed-1 linux-aarch64-a2-fed-1 linux-aarch64-a2-fed-2 linux-aarch64-a2-fed-2 linux-aarch64-a2-fed-4 linux-aarch64-a2-fed-4 linux-aarch64-a2-fed-8 linux-aarch64-a2-fed-8 linux-aarch64-a2b3-fed-1 linux-aarch64-a2b3-fed-1 linux-aarch64-a2b3-1 linux-aarch64-a2b3-fed-2 linux-aarch64-a2b3-fed-2 linux-aarch64-a2b3-2 linux-aarch64-a2b3-fed-4 linux-aarch64-a2b3-fed-4 linux-aarch64-a2b3-4 linux-aarch64-a2b3-fed-8 linux-aarch64-a2b3-fed-8 linux-aarch64-a2b3-8 linux-aarch64-a2b1b3-fed-1 linux-aarch64-a2b1b3-fed-1 linux-aarch64-a2b1b3-1-hk-001 linux-aarch64-a2-1 linux-aarch64-a2b1b3-fed-2 linux-aarch64-a2b1b3-fed-2 linux-aarch64-a2b1b3-2-hk-001 linux-aarch64-a2-2 linux-aarch64-a2b1b3-fed-4 linux-aarch64-a2b1b3-fed-4 linux-aarch64-a2b1b3-4-hk-001 linux-aarch64-a2-4 linux-aarch64-a2b1b3-fed-8 linux-aarch64-a2b1b3-fed-8 linux-aarch64-a2b1b3-8-hk-001 linux-aarch64-a2-8 linux-aarch64-a2b3-nightly-fed-1 linux-aarch64-a2b3-nightly-fed-1 linux-aarch64-a2b3-nightly-fed-2 linux-aarch64-a2b3-nightly-fed-2 linux-aarch64-a2b3-nightly-fed-4 linux-aarch64-a2b3-nightly-fed-4 linux-aarch64-a2b3-nightly-fed-8 linux-aarch64-a2b3-nightly-fed-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-project/vllm-ascend</span>
          <span class="project-count">16 labels</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-project/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a2-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fed-1; scale set: linux-aarch64-a2-fed-1"><span class="machine-label">linux-aarch64-a2-fed-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fed-2; scale set: linux-aarch64-a2-fed-2"><span class="machine-label">linux-aarch64-a2-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fed-4; scale set: linux-aarch64-a2-fed-4"><span class="machine-label">linux-aarch64-a2-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2-fed-8; scale set: linux-aarch64-a2-fed-8"><span class="machine-label">linux-aarch64-a2-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-fed-1 + linux-aarch64-a2b3-1; scale set: linux-aarch64-a2b3-fed-1"><span class="machine-label">linux-aarch64-a2b3-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-fed-2 + linux-aarch64-a2b3-2; scale set: linux-aarch64-a2b3-fed-2"><span class="machine-label">linux-aarch64-a2b3-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-fed-4 + linux-aarch64-a2b3-4; scale set: linux-aarch64-a2b3-fed-4"><span class="machine-label">linux-aarch64-a2b3-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-fed-8 + linux-aarch64-a2b3-8; scale set: linux-aarch64-a2b3-fed-8"><span class="machine-label">linux-aarch64-a2b3-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b3-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b3-fed-1 + linux-aarch64-a2b1b3-1-hk-001 + linux-aarch64-a2-1; scale set: linux-aarch64-a2b1b3-fed-1"><span class="machine-label">linux-aarch64-a2-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b3-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b3-fed-2 + linux-aarch64-a2b1b3-2-hk-001 + linux-aarch64-a2-2; scale set: linux-aarch64-a2b1b3-fed-2"><span class="machine-label">linux-aarch64-a2-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b3-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b3-fed-4 + linux-aarch64-a2b1b3-4-hk-001 + linux-aarch64-a2-4; scale set: linux-aarch64-a2b1b3-fed-4"><span class="machine-label">linux-aarch64-a2-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b1b3-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b1b3-fed-8 + linux-aarch64-a2b1b3-8-hk-001 + linux-aarch64-a2-8; scale set: linux-aarch64-a2b1b3-fed-8"><span class="machine-label">linux-aarch64-a2-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-nightly-fed-1" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-nightly-fed-1; scale set: linux-aarch64-a2b3-nightly-fed-1"><span class="machine-label">linux-aarch64-a2b3-nightly-fed-1</span><span class="machine-npu"> · 1 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-nightly-fed-2" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-nightly-fed-2; scale set: linux-aarch64-a2b3-nightly-fed-2"><span class="machine-label">linux-aarch64-a2b3-nightly-fed-2</span><span class="machine-npu"> · 2 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-nightly-fed-4" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-nightly-fed-4; scale set: linux-aarch64-a2b3-nightly-fed-4"><span class="machine-label">linux-aarch64-a2b3-nightly-fed-4</span><span class="machine-npu"> · 4 × ascend-1980</span></div>
        <div class="machine" data-label="linux-aarch64-a2b3-nightly-fed-8" data-npu="ascend-1980" title="runs-on: linux-aarch64-a2b3-nightly-fed-8; scale set: linux-aarch64-a2b3-nightly-fed-8"><span class="machine-label">linux-aarch64-a2b3-nightly-fed-8</span><span class="machine-npu"> · 8 × ascend-1980</span></div>
      </div>
    </div>
  </div>
</div>

<div class="cluster-card" data-name="wlcb-002">
  <div class="cluster-card-header">
    <span class="cluster-name">wlcb-002</span>
    <span class="cluster-meta">6 projects · 58 labels</span>
  </div>
  <div class="cluster-body">
    <div class="project-row" data-search="fla-org/flash-linear-attention fla-org/flash-linear-attention linux-aarch64-a5-fed-1 linux-aarch64-a5-fed-1 linux-aarch64-a5-1 linux-aarch64-a5-fed-2 linux-aarch64-a5-fed-2 linux-aarch64-a5-2 linux-aarch64-a5-fed-4 linux-aarch64-a5-fed-4 linux-aarch64-a5-4 linux-aarch64-a5-fed-8 linux-aarch64-a5-fed-8 linux-aarch64-a5-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">fla-org/flash-linear-attention</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/fla-org/flash-linear-attention" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a5-fed-1" data-npu="npu" title="runs-on: linux-aarch64-a5-fed-1 + linux-aarch64-a5-1; scale set: linux-aarch64-a5-fed-1"><span class="machine-label">linux-aarch64-a5-1</span><span class="machine-npu"> · 1 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-a5-fed-2" data-npu="npu" title="runs-on: linux-aarch64-a5-fed-2 + linux-aarch64-a5-2; scale set: linux-aarch64-a5-fed-2"><span class="machine-label">linux-aarch64-a5-2</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-a5-fed-4" data-npu="npu" title="runs-on: linux-aarch64-a5-fed-4 + linux-aarch64-a5-4; scale set: linux-aarch64-a5-fed-4"><span class="machine-label">linux-aarch64-a5-4</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-a5-fed-8" data-npu="npu" title="runs-on: linux-aarch64-a5-fed-8 + linux-aarch64-a5-8; scale set: linux-aarch64-a5-fed-8"><span class="machine-label">linux-aarch64-a5-8</span><span class="machine-npu"> · 8 × npu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="nv-action/vllm-benchmarks nv-action/vllm-benchmarks linux-a5-2-vllm-bench-p1 linux-a5-2-vllm-bench-p1 linux-a5-2 linux-aarch64-a5-2 prior=1 linux-a5-2-vllm-bench-p2 linux-a5-2-vllm-bench-p2 linux-a5-2 linux-aarch64-a5-2 prior=2 linux-a5-2-vllm-bench-p3 linux-a5-2-vllm-bench-p3 linux-a5-2 linux-aarch64-a5-2 prior=3 linux-a5-2-vllm-bench-p4 linux-a5-2-vllm-bench-p4 linux-a5-2 linux-aarch64-a5-2 prior=4 linux-a5-2-vllm-bench-p5 linux-a5-2-vllm-bench-p5 linux-a5-2 linux-aarch64-a5-2 prior=5 linux-a5-2-vllm-bench-p6 linux-a5-2-vllm-bench-p6 linux-a5-2 linux-aarch64-a5-2 prior=6 linux-a5-2-vllm-bench-p7 linux-a5-2-vllm-bench-p7 linux-a5-2 linux-aarch64-a5-2 prior=7 linux-a5-2-vllm-bench-p8 linux-a5-2-vllm-bench-p8 linux-a5-2 linux-aarch64-a5-2 prior=8 linux-a5-2-vllm-bench-p9 linux-a5-2-vllm-bench-p9 linux-a5-2 linux-aarch64-a5-2 prior=9 linux-a5-4-vllm-bench-p1 linux-a5-4-vllm-bench-p1 linux-a5-4 linux-aarch64-a5-4 prior=1 linux-a5-4-vllm-bench-p2 linux-a5-4-vllm-bench-p2 linux-a5-4 linux-aarch64-a5-4 prior=2 linux-a5-4-vllm-bench-p3 linux-a5-4-vllm-bench-p3 linux-a5-4 linux-aarch64-a5-4 prior=3 linux-a5-4-vllm-bench-p4 linux-a5-4-vllm-bench-p4 linux-a5-4 linux-aarch64-a5-4 prior=4 linux-a5-4-vllm-bench-p5 linux-a5-4-vllm-bench-p5 linux-a5-4 linux-aarch64-a5-4 prior=5 linux-a5-4-vllm-bench-p6 linux-a5-4-vllm-bench-p6 linux-a5-4 linux-aarch64-a5-4 prior=6 linux-a5-4-vllm-bench-p7 linux-a5-4-vllm-bench-p7 linux-a5-4 linux-aarch64-a5-4 prior=7 linux-a5-4-vllm-bench-p8 linux-a5-4-vllm-bench-p8 linux-a5-4 linux-aarch64-a5-4 prior=8 linux-a5-4-vllm-bench-p9 linux-a5-4-vllm-bench-p9 linux-a5-4 linux-aarch64-a5-4 prior=9 linux-a5-8-vllm-bench-p1 linux-a5-8-vllm-bench-p1 linux-a5-8 linux-aarch64-a5-8 prior=1 linux-a5-8-vllm-bench-p2 linux-a5-8-vllm-bench-p2 linux-a5-8 linux-aarch64-a5-8 prior=2 linux-a5-8-vllm-bench-p3 linux-a5-8-vllm-bench-p3 linux-a5-8 linux-aarch64-a5-8 prior=3 linux-a5-8-vllm-bench-p4 linux-a5-8-vllm-bench-p4 linux-a5-8 linux-aarch64-a5-8 prior=4 linux-a5-8-vllm-bench-p5 linux-a5-8-vllm-bench-p5 linux-a5-8 linux-aarch64-a5-8 prior=5 linux-a5-8-vllm-bench-p6 linux-a5-8-vllm-bench-p6 linux-a5-8 linux-aarch64-a5-8 prior=6 linux-a5-8-vllm-bench-p7 linux-a5-8-vllm-bench-p7 linux-a5-8 linux-aarch64-a5-8 prior=7 linux-a5-8-vllm-bench-p8 linux-a5-8-vllm-bench-p8 linux-a5-8 linux-aarch64-a5-8 prior=8 linux-a5-8-vllm-bench-p9 linux-a5-8-vllm-bench-p9 linux-a5-8 linux-aarch64-a5-8 prior=9 linux-a5-2-vllm-bench-p10 linux-a5-2-vllm-bench-p10 linux-a5-2 linux-aarch64-a5-2 prior=10 linux-a5-4-vllm-bench-p10 linux-a5-4-vllm-bench-p10 linux-a5-4 linux-aarch64-a5-4 prior=10 linux-a5-8-vllm-bench-p10 linux-a5-8-vllm-bench-p10 linux-a5-8 linux-aarch64-a5-8 prior=10 linux-aarch64-a5-wlcb002-0 linux-aarch64-a5-wlcb002-0 linux-aarch64-a5-0 linux-a5-0 linux-a5-wlcb-0 wlcb002 sh-001 linux-aarch64-nightly-a5-0 linux-aarch64-nightly-a5-benchmarks-fed-2 linux-aarch64-nightly-a5-benchmarks-fed-2 linux-aarch64-nightly-a5-2 sh-001 linux-aarch64-nightly-a5-benchmarks-fed-4 linux-aarch64-nightly-a5-benchmarks-fed-4 linux-aarch64-nightly-a5-4 sh-001 linux-aarch64-nightly-a5-benchmarks-fed-8 linux-aarch64-nightly-a5-benchmarks-fed-8 linux-aarch64-nightly-a5-8 sh-001">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">nv-action/vllm-benchmarks</span>
          <span class="project-count">34 labels</span>
        </button>
        <a class="project-link" href="https://github.com/nv-action/vllm-benchmarks" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-a5-2-vllm-bench-p1" data-npu="npu" title="runs-on: linux-a5-2-vllm-bench-p1 + linux-a5-2 + linux-aarch64-a5-2 + prior=1; scale set: linux-a5-2-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-a5-2-vllm-bench-p2" data-npu="npu" title="runs-on: linux-a5-2-vllm-bench-p2 + linux-a5-2 + linux-aarch64-a5-2 + prior=2; scale set: linux-a5-2-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-a5-2-vllm-bench-p3" data-npu="npu" title="runs-on: linux-a5-2-vllm-bench-p3 + linux-a5-2 + linux-aarch64-a5-2 + prior=3; scale set: linux-a5-2-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-a5-2-vllm-bench-p4" data-npu="npu" title="runs-on: linux-a5-2-vllm-bench-p4 + linux-a5-2 + linux-aarch64-a5-2 + prior=4; scale set: linux-a5-2-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-a5-2-vllm-bench-p5" data-npu="npu" title="runs-on: linux-a5-2-vllm-bench-p5 + linux-a5-2 + linux-aarch64-a5-2 + prior=5; scale set: linux-a5-2-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-a5-2-vllm-bench-p6" data-npu="npu" title="runs-on: linux-a5-2-vllm-bench-p6 + linux-a5-2 + linux-aarch64-a5-2 + prior=6; scale set: linux-a5-2-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-a5-2-vllm-bench-p7" data-npu="npu" title="runs-on: linux-a5-2-vllm-bench-p7 + linux-a5-2 + linux-aarch64-a5-2 + prior=7; scale set: linux-a5-2-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-a5-2-vllm-bench-p8" data-npu="npu" title="runs-on: linux-a5-2-vllm-bench-p8 + linux-a5-2 + linux-aarch64-a5-2 + prior=8; scale set: linux-a5-2-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-a5-2-vllm-bench-p9" data-npu="npu" title="runs-on: linux-a5-2-vllm-bench-p9 + linux-a5-2 + linux-aarch64-a5-2 + prior=9; scale set: linux-a5-2-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-a5-4-vllm-bench-p1" data-npu="npu" title="runs-on: linux-a5-4-vllm-bench-p1 + linux-a5-4 + linux-aarch64-a5-4 + prior=1; scale set: linux-a5-4-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-a5-4-vllm-bench-p2" data-npu="npu" title="runs-on: linux-a5-4-vllm-bench-p2 + linux-a5-4 + linux-aarch64-a5-4 + prior=2; scale set: linux-a5-4-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-a5-4-vllm-bench-p3" data-npu="npu" title="runs-on: linux-a5-4-vllm-bench-p3 + linux-a5-4 + linux-aarch64-a5-4 + prior=3; scale set: linux-a5-4-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-a5-4-vllm-bench-p4" data-npu="npu" title="runs-on: linux-a5-4-vllm-bench-p4 + linux-a5-4 + linux-aarch64-a5-4 + prior=4; scale set: linux-a5-4-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-a5-4-vllm-bench-p5" data-npu="npu" title="runs-on: linux-a5-4-vllm-bench-p5 + linux-a5-4 + linux-aarch64-a5-4 + prior=5; scale set: linux-a5-4-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-a5-4-vllm-bench-p6" data-npu="npu" title="runs-on: linux-a5-4-vllm-bench-p6 + linux-a5-4 + linux-aarch64-a5-4 + prior=6; scale set: linux-a5-4-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-a5-4-vllm-bench-p7" data-npu="npu" title="runs-on: linux-a5-4-vllm-bench-p7 + linux-a5-4 + linux-aarch64-a5-4 + prior=7; scale set: linux-a5-4-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-a5-4-vllm-bench-p8" data-npu="npu" title="runs-on: linux-a5-4-vllm-bench-p8 + linux-a5-4 + linux-aarch64-a5-4 + prior=8; scale set: linux-a5-4-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-a5-4-vllm-bench-p9" data-npu="npu" title="runs-on: linux-a5-4-vllm-bench-p9 + linux-a5-4 + linux-aarch64-a5-4 + prior=9; scale set: linux-a5-4-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-a5-8-vllm-bench-p1" data-npu="npu" title="runs-on: linux-a5-8-vllm-bench-p1 + linux-a5-8 + linux-aarch64-a5-8 + prior=1; scale set: linux-a5-8-vllm-bench-p1"><span class="machine-label">prior=1</span><span class="machine-npu"> · 8 × npu</span></div>
        <div class="machine" data-label="linux-a5-8-vllm-bench-p2" data-npu="npu" title="runs-on: linux-a5-8-vllm-bench-p2 + linux-a5-8 + linux-aarch64-a5-8 + prior=2; scale set: linux-a5-8-vllm-bench-p2"><span class="machine-label">prior=2</span><span class="machine-npu"> · 8 × npu</span></div>
        <div class="machine" data-label="linux-a5-8-vllm-bench-p3" data-npu="npu" title="runs-on: linux-a5-8-vllm-bench-p3 + linux-a5-8 + linux-aarch64-a5-8 + prior=3; scale set: linux-a5-8-vllm-bench-p3"><span class="machine-label">prior=3</span><span class="machine-npu"> · 8 × npu</span></div>
        <div class="machine" data-label="linux-a5-8-vllm-bench-p4" data-npu="npu" title="runs-on: linux-a5-8-vllm-bench-p4 + linux-a5-8 + linux-aarch64-a5-8 + prior=4; scale set: linux-a5-8-vllm-bench-p4"><span class="machine-label">prior=4</span><span class="machine-npu"> · 8 × npu</span></div>
        <div class="machine" data-label="linux-a5-8-vllm-bench-p5" data-npu="npu" title="runs-on: linux-a5-8-vllm-bench-p5 + linux-a5-8 + linux-aarch64-a5-8 + prior=5; scale set: linux-a5-8-vllm-bench-p5"><span class="machine-label">prior=5</span><span class="machine-npu"> · 8 × npu</span></div>
        <div class="machine" data-label="linux-a5-8-vllm-bench-p6" data-npu="npu" title="runs-on: linux-a5-8-vllm-bench-p6 + linux-a5-8 + linux-aarch64-a5-8 + prior=6; scale set: linux-a5-8-vllm-bench-p6"><span class="machine-label">prior=6</span><span class="machine-npu"> · 8 × npu</span></div>
        <div class="machine" data-label="linux-a5-8-vllm-bench-p7" data-npu="npu" title="runs-on: linux-a5-8-vllm-bench-p7 + linux-a5-8 + linux-aarch64-a5-8 + prior=7; scale set: linux-a5-8-vllm-bench-p7"><span class="machine-label">prior=7</span><span class="machine-npu"> · 8 × npu</span></div>
        <div class="machine" data-label="linux-a5-8-vllm-bench-p8" data-npu="npu" title="runs-on: linux-a5-8-vllm-bench-p8 + linux-a5-8 + linux-aarch64-a5-8 + prior=8; scale set: linux-a5-8-vllm-bench-p8"><span class="machine-label">prior=8</span><span class="machine-npu"> · 8 × npu</span></div>
        <div class="machine" data-label="linux-a5-8-vllm-bench-p9" data-npu="npu" title="runs-on: linux-a5-8-vllm-bench-p9 + linux-a5-8 + linux-aarch64-a5-8 + prior=9; scale set: linux-a5-8-vllm-bench-p9"><span class="machine-label">prior=9</span><span class="machine-npu"> · 8 × npu</span></div>
        <div class="machine" data-label="linux-a5-2-vllm-bench-p10" data-npu="npu" title="runs-on: linux-a5-2-vllm-bench-p10 + linux-a5-2 + linux-aarch64-a5-2 + prior=10; scale set: linux-a5-2-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-a5-4-vllm-bench-p10" data-npu="npu" title="runs-on: linux-a5-4-vllm-bench-p10 + linux-a5-4 + linux-aarch64-a5-4 + prior=10; scale set: linux-a5-4-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-a5-8-vllm-bench-p10" data-npu="npu" title="runs-on: linux-a5-8-vllm-bench-p10 + linux-a5-8 + linux-aarch64-a5-8 + prior=10; scale set: linux-a5-8-vllm-bench-p10"><span class="machine-label">prior=10</span><span class="machine-npu"> · 8 × npu</span></div>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a5-wlcb002-0" data-npu="on-demand" title="runs-on: linux-aarch64-a5-wlcb002-0 + linux-aarch64-a5-0 + linux-a5-0 + linux-a5-wlcb-0 + wlcb002 + sh-001 + linux-aarch64-nightly-a5-0; scale set: linux-aarch64-a5-wlcb002-0"><span class="machine-label">sh-001</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-nightly-a5-benchmarks-fed-2" data-npu="npu" title="runs-on: linux-aarch64-nightly-a5-benchmarks-fed-2 + linux-aarch64-nightly-a5-2 + sh-001; scale set: linux-aarch64-nightly-a5-benchmarks-fed-2"><span class="machine-label">sh-001</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-nightly-a5-benchmarks-fed-4" data-npu="npu" title="runs-on: linux-aarch64-nightly-a5-benchmarks-fed-4 + linux-aarch64-nightly-a5-4 + sh-001; scale set: linux-aarch64-nightly-a5-benchmarks-fed-4"><span class="machine-label">sh-001</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-nightly-a5-benchmarks-fed-8" data-npu="npu" title="runs-on: linux-aarch64-nightly-a5-benchmarks-fed-8 + linux-aarch64-nightly-a5-8 + sh-001; scale set: linux-aarch64-nightly-a5-benchmarks-fed-8"><span class="machine-label">sh-001</span><span class="machine-npu"> · 8 × npu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="org:ascend-gha-runners org:ascend-gha-runners linux-aarch64-a5-org-fed-2 linux-aarch64-a5-org-fed-2 linux-aarch64-a5 linux-aarch64-a5-2 sh-001 linux-aarch64-a5-2-sh001 wlcb002 linux-aarch64-a5-wlcb002-0 linux-aarch64-a5-wlcb002-0 linux-aarch64-a5-0 wlcb002 linux-aarch64-a5-0-sh001 sh-001 linux-aarch64-a5-0-wlcb002">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">org:ascend-gha-runners</span>
          <span class="project-count">2 labels</span>
        </button>
        <a class="project-link" href="https://github.com/org:ascend-gha-runners" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a5-org-fed-2" data-npu="npu" title="runs-on: linux-aarch64-a5-org-fed-2 + linux-aarch64-a5 + linux-aarch64-a5-2 + sh-001 + linux-aarch64-a5-2-sh001 + wlcb002; scale set: linux-aarch64-a5-org-fed-2"><span class="machine-label">sh-001</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a5-wlcb002-0" data-npu="on-demand" title="runs-on: linux-aarch64-a5-wlcb002-0 + linux-aarch64-a5-0 + wlcb002 + linux-aarch64-a5-0-sh001 + sh-001 + linux-aarch64-a5-0-wlcb002; scale set: linux-aarch64-a5-wlcb002-0"><span class="machine-label">sh-001</span><span class="machine-npu"> · on-demand</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-ascend-ci-dev/vllm-ascend vllm-ascend-ci-dev/vllm-ascend linux-aarch64-a5-ci-dev-fed-2 linux-aarch64-a5-ci-dev-fed-2 linux-aarch64-a5-2 sh-001">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-ascend-ci-dev/vllm-ascend</span>
          <span class="project-count">1 label</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-ascend-ci-dev/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine" data-label="linux-aarch64-a5-ci-dev-fed-2" data-npu="npu" title="runs-on: linux-aarch64-a5-ci-dev-fed-2 + linux-aarch64-a5-2 + sh-001; scale set: linux-aarch64-a5-ci-dev-fed-2"><span class="machine-label">sh-001</span><span class="machine-npu"> · 2 × npu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-ascend/vllm-ascend-recipes vllm-ascend/vllm-ascend-recipes linux-aarch64-a5-wlcb002-0 linux-aarch64-a5-wlcb002-0 linux-aarch64-a5-0 wlcb002 sh-001 linux-aarch64-a5-recipes-fed-2 linux-aarch64-a5-recipes-fed-2 linux-aarch64-a5-2 sh-001 linux-aarch64-a5-recipes-fed-4 linux-aarch64-a5-recipes-fed-4 linux-aarch64-a5-4 sh-001 linux-aarch64-a5-recipes-fed-8 linux-aarch64-a5-recipes-fed-8 linux-aarch64-a5-8 sh-001">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-ascend/vllm-ascend-recipes</span>
          <span class="project-count">4 labels</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-ascend/vllm-ascend-recipes" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a5-wlcb002-0" data-npu="on-demand" title="runs-on: linux-aarch64-a5-wlcb002-0 + linux-aarch64-a5-0 + wlcb002 + sh-001; scale set: linux-aarch64-a5-wlcb002-0"><span class="machine-label">sh-001</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a5-recipes-fed-2" data-npu="npu" title="runs-on: linux-aarch64-a5-recipes-fed-2 + linux-aarch64-a5-2 + sh-001; scale set: linux-aarch64-a5-recipes-fed-2"><span class="machine-label">sh-001</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-a5-recipes-fed-4" data-npu="npu" title="runs-on: linux-aarch64-a5-recipes-fed-4 + linux-aarch64-a5-4 + sh-001; scale set: linux-aarch64-a5-recipes-fed-4"><span class="machine-label">sh-001</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-a5-recipes-fed-8" data-npu="npu" title="runs-on: linux-aarch64-a5-recipes-fed-8 + linux-aarch64-a5-8 + sh-001; scale set: linux-aarch64-a5-recipes-fed-8"><span class="machine-label">sh-001</span><span class="machine-npu"> · 8 × npu</span></div>
      </div>
    </div>
    <div class="project-row" data-search="vllm-project/vllm-ascend vllm-project/vllm-ascend linux-aarch64-a5-wlcb002-0 linux-aarch64-a5-wlcb002-0 linux-a5-wlcb-0 wlcb002 linux-a5-0 linux-aarch64-a5-0 linux-aarch64-a5-wlcb002-1 linux-aarch64-a5-wlcb002-1 linux-a5-wlcb-1 wlcb002 linux-aarch64-a5-wlcb002-2 linux-aarch64-a5-wlcb002-2 linux-a5-wlcb-2 wlcb002 linux-aarch64-a5-wlcb002-4 linux-aarch64-a5-wlcb002-4 linux-a5-wlcb-4 wlcb002 linux-aarch64-a5-wlcb002-8 linux-aarch64-a5-wlcb002-8 linux-a5-wlcb-8 wlcb002 linux-aarch64-a5-vllm-ascend-fed-1 linux-aarch64-a5-vllm-ascend-fed-1 linux-a5-1 linux-aarch64-a5-1 linux-aarch64-a5-vllm-ascend-fed-2 linux-aarch64-a5-vllm-ascend-fed-2 linux-a5-2 linux-aarch64-a5-2 linux-aarch64-a5-vllm-ascend-fed-4 linux-aarch64-a5-vllm-ascend-fed-4 linux-a5-4 linux-aarch64-a5-4 linux-aarch64-a5-vllm-ascend-fed-8 linux-aarch64-a5-vllm-ascend-fed-8 linux-a5-8 linux-aarch64-a5-8 linux-aarch64-a5-vllm-ascend-950dt-fed-1 linux-aarch64-a5-vllm-ascend-950dt-fed-1 linux-aarch64-a5-950dt-fed-1 linux-aarch64-a5-fed-1 linux-aarch64-a5-vllm-ascend-950dt-fed-2 linux-aarch64-a5-vllm-ascend-950dt-fed-2 linux-aarch64-a5-950dt-fed-2 linux-aarch64-a5-fed-2 linux-aarch64-a5-vllm-ascend-950dt-fed-4 linux-aarch64-a5-vllm-ascend-950dt-fed-4 linux-aarch64-a5-950dt-fed-4 linux-aarch64-a5-fed-4 linux-aarch64-a5-vllm-ascend-950dt-fed-8 linux-aarch64-a5-vllm-ascend-950dt-fed-8 linux-aarch64-a5-950dt-fed-8 linux-aarch64-a5-fed-8">
      <div class="project-line">
        <button type="button" class="project-head" aria-expanded="false">
          <span class="project-toggle"></span>
          <span class="project-name-text">vllm-project/vllm-ascend</span>
          <span class="project-count">13 labels</span>
        </button>
        <a class="project-link" href="https://github.com/vllm-project/vllm-ascend" target="_blank" rel="noopener" title="Open on GitHub">↗</a>
      </div>
      <div class="machine-list" hidden>
        <div class="machine machine--ondemand" data-label="linux-aarch64-a5-wlcb002-0" data-npu="on-demand" title="runs-on: linux-aarch64-a5-wlcb002-0 + linux-a5-wlcb-0 + wlcb002 + linux-a5-0 + linux-aarch64-a5-0; scale set: linux-aarch64-a5-wlcb002-0"><span class="machine-label">wlcb002</span><span class="machine-npu"> · on-demand</span></div>
        <div class="machine" data-label="linux-aarch64-a5-wlcb002-1" data-npu="npu" title="runs-on: linux-aarch64-a5-wlcb002-1 + linux-a5-wlcb-1 + wlcb002; scale set: linux-aarch64-a5-wlcb002-1"><span class="machine-label">wlcb002</span><span class="machine-npu"> · 1 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-a5-wlcb002-2" data-npu="npu" title="runs-on: linux-aarch64-a5-wlcb002-2 + linux-a5-wlcb-2 + wlcb002; scale set: linux-aarch64-a5-wlcb002-2"><span class="machine-label">wlcb002</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-a5-wlcb002-4" data-npu="npu" title="runs-on: linux-aarch64-a5-wlcb002-4 + linux-a5-wlcb-4 + wlcb002; scale set: linux-aarch64-a5-wlcb002-4"><span class="machine-label">wlcb002</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-a5-wlcb002-8" data-npu="npu" title="runs-on: linux-aarch64-a5-wlcb002-8 + linux-a5-wlcb-8 + wlcb002; scale set: linux-aarch64-a5-wlcb002-8"><span class="machine-label">wlcb002</span><span class="machine-npu"> · 8 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-a5-vllm-ascend-fed-1" data-npu="npu" title="runs-on: linux-aarch64-a5-vllm-ascend-fed-1 + linux-a5-1 + linux-aarch64-a5-1; scale set: linux-aarch64-a5-vllm-ascend-fed-1"><span class="machine-label">linux-a5-1</span><span class="machine-npu"> · 1 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-a5-vllm-ascend-fed-2" data-npu="npu" title="runs-on: linux-aarch64-a5-vllm-ascend-fed-2 + linux-a5-2 + linux-aarch64-a5-2; scale set: linux-aarch64-a5-vllm-ascend-fed-2"><span class="machine-label">linux-a5-2</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-a5-vllm-ascend-fed-4" data-npu="npu" title="runs-on: linux-aarch64-a5-vllm-ascend-fed-4 + linux-a5-4 + linux-aarch64-a5-4; scale set: linux-aarch64-a5-vllm-ascend-fed-4"><span class="machine-label">linux-a5-4</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-a5-vllm-ascend-fed-8" data-npu="npu" title="runs-on: linux-aarch64-a5-vllm-ascend-fed-8 + linux-a5-8 + linux-aarch64-a5-8; scale set: linux-aarch64-a5-vllm-ascend-fed-8"><span class="machine-label">linux-a5-8</span><span class="machine-npu"> · 8 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-a5-vllm-ascend-950dt-fed-1" data-npu="npu" title="runs-on: linux-aarch64-a5-vllm-ascend-950dt-fed-1 + linux-aarch64-a5-950dt-fed-1 + linux-aarch64-a5-fed-1; scale set: linux-aarch64-a5-vllm-ascend-950dt-fed-1"><span class="machine-label">linux-aarch64-a5-fed-1</span><span class="machine-npu"> · 1 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-a5-vllm-ascend-950dt-fed-2" data-npu="npu" title="runs-on: linux-aarch64-a5-vllm-ascend-950dt-fed-2 + linux-aarch64-a5-950dt-fed-2 + linux-aarch64-a5-fed-2; scale set: linux-aarch64-a5-vllm-ascend-950dt-fed-2"><span class="machine-label">linux-aarch64-a5-fed-2</span><span class="machine-npu"> · 2 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-a5-vllm-ascend-950dt-fed-4" data-npu="npu" title="runs-on: linux-aarch64-a5-vllm-ascend-950dt-fed-4 + linux-aarch64-a5-950dt-fed-4 + linux-aarch64-a5-fed-4; scale set: linux-aarch64-a5-vllm-ascend-950dt-fed-4"><span class="machine-label">linux-aarch64-a5-fed-4</span><span class="machine-npu"> · 4 × npu</span></div>
        <div class="machine" data-label="linux-aarch64-a5-vllm-ascend-950dt-fed-8" data-npu="npu" title="runs-on: linux-aarch64-a5-vllm-ascend-950dt-fed-8 + linux-aarch64-a5-950dt-fed-8 + linux-aarch64-a5-fed-8; scale set: linux-aarch64-a5-vllm-ascend-950dt-fed-8"><span class="machine-label">linux-aarch64-a5-fed-8</span><span class="machine-npu"> · 8 × npu</span></div>
      </div>
    </div>
  </div>
</div>

</div>
<div class="cluster-empty" id="cluster-empty" hidden><p>No matching clusters.</p></div>
<!-- CLUSTER_MAP_END -->
