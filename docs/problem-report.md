---
title: 问题登记
---

<div class="problem-report">

<style>
/* 独立页：隐藏站点左右侧栏，让内容区占满可用全宽 */
.md-sidebar--primary, .md-sidebar--secondary { display: none !important; }
.md-main__inner { max-width: none !important; grid-template-columns: 1fr !important; }
.md-content { grid-column: 1 !important; }
.md-content__inner { max-width: none !important; }

.problem-report { max-width: none; }
.problem-report h2 { font-size: 1.05rem; margin: 0 0 0.5rem; }
.problem-report h3 { font-size: 0.9rem; margin: 0 0 0.5rem; }

/* 左右布局：左侧步骤流程，右侧表单 */
.pr-layout { display: flex; gap: 1.6rem; align-items: flex-start; }
.pr-sidenav { flex: 0 0 12.5rem; position: sticky; top: 5rem; }

/* 左侧：节点 + 连线 */
.pr-steps-v { list-style: none; margin: 0; padding: 0; }
.pr-step { position: relative; display: flex; gap: 0.7rem; padding: 0 0 1.4rem 0; }
.pr-step:not(:last-child)::after {
  content: ''; position: absolute; left: 0.9rem; top: 1.75rem; bottom: 0;
  width: 2px; background: var(--md-default-fg-color--lightest);
}
.pr-step-dot {
  position: relative; z-index: 1; flex-shrink: 0; width: 1.8rem; height: 1.8rem;
  border-radius: 50%; display: inline-flex; align-items: center; justify-content: center;
  font-size: 0.82rem; font-weight: 700; background: var(--md-default-bg-color);
  border: 2px solid var(--md-default-fg-color--lightest); color: var(--md-default-fg-color--light);
}
.pr-step-meta { display: flex; flex-direction: column; gap: 0.1rem; padding-top: 0.15rem; }
.pr-step-title { font-size: 0.88rem; color: var(--md-default-fg-color--light); line-height: 1.2; }
.pr-step-sub { font-size: 0.72rem; color: var(--md-default-fg-color--lighter); }
.pr-step.is-done { cursor: pointer; }
.pr-step.is-done .pr-step-dot { background: var(--md-primary-fg-color); border-color: var(--md-primary-fg-color); color: var(--md-default-bg-color); }
.pr-step.is-done:not(:last-child)::after { background: var(--md-primary-fg-color); }
.pr-step.is-done .pr-step-title { color: var(--md-primary-fg-color); }
.pr-step.is-active .pr-step-dot { background: var(--md-primary-fg-color); border-color: var(--md-primary-fg-color); color: var(--md-default-bg-color); box-shadow: 0 0 0 3px var(--md-primary-fg-color--transparent, rgba(0,0,0,0.15)); }
.pr-step.is-active .pr-step-title { color: var(--md-typeset-color); font-weight: 600; }

/* 右侧面板 */
.pr-main { flex: 1 1 auto; min-width: 0; }
.pr-panel { border: 1px solid var(--md-default-fg-color--lightest); border-radius: 12px; background: var(--md-default-bg-color--light); padding: 0.75rem 0.95rem 0.85rem; margin-bottom: 0.8rem; }

/* 搜索（复用 Cluster 风格） */
.pr-repo-search { width: 100%; max-width: none; margin-bottom: 0.75rem; }

/* 项目/标签选择胶囊 */
.pr-pills { display: flex; flex-wrap: wrap; gap: 0.5rem; }
.pr-pill {
  padding: 0.35rem 0.85rem; font-size: 0.8rem; color: var(--md-typeset-color);
  background: var(--md-default-bg-color); border: 1px solid var(--md-default-fg-color--lightest);
  border-radius: 999px; cursor: pointer; transition: border-color 0.2s, box-shadow 0.2s, color 0.2s;
}
.pr-pill:hover { border-color: var(--md-primary-fg-color); color: var(--md-primary-fg-color); }
.pr-pill.is-selected { border-color: var(--md-primary-fg-color); background: rgba(66, 140, 255, 0.18); color: var(--md-typeset-color); box-shadow: 0 0 0 3px var(--md-primary-fg-color--transparent, rgba(66, 140, 255, 0.15)); }
.pr-pills .pr-pill.is-match { border-color: var(--md-primary-fg-color); box-shadow: 0 0 0 1.5px var(--md-primary-fg-color); }
.pr-pill-sm { font-family: var(--md-code-font-family); font-size: 0.72rem; padding: 0.22rem 0.6rem; }
.pr-pill-other { color: var(--md-default-fg-color--light); }

/* 表单字段 */
.pr-field { margin: 0.6rem 0; }
.pr-field label { display: block; font-weight: 600; font-size: 0.85rem; margin-bottom: 0.3rem; }
.problem-report input[type="text"], .problem-report input[type="search"], .problem-report input[type="number"], .problem-report textarea {
  width: 100%; padding: 0.5rem 0.7rem; font-size: 0.85rem; box-sizing: border-box;
  color: var(--md-typeset-color); background: var(--md-default-bg-color);
  border: 1px solid var(--md-default-fg-color--lightest); border-radius: 8px; outline: none;
  transition: border-color 0.2s, box-shadow 0.2s;
}
.problem-report input:focus, .problem-report textarea:focus {
  border-color: var(--md-primary-fg-color); box-shadow: 0 0 0 3px var(--md-primary-fg-color--transparent, rgba(0,0,0,0.15));
}
.problem-report textarea { font-family: inherit; resize: vertical; }
.pr-hint { font-size: 0.78rem; color: var(--md-default-fg-color--light); margin: 0.25rem 0 0; }

/* 紧急程度 */
.pr-urgency-row { display: flex; align-items: center; gap: 0.6rem; }
.pr-select {
  width: 100%; padding: 0.5rem 0.6rem; font-size: 0.85rem; box-sizing: border-box;
  color: var(--md-typeset-color); background: var(--md-default-bg-color);
  border: 1px solid var(--md-default-fg-color--lightest); border-radius: 8px; outline: none;
  transition: border-color 0.2s, box-shadow 0.2s;
}
.pr-urgency-row .pr-select { flex: 0 0 50%; }  /* 下拉框占一半，右侧留给 xx内解决 */
.pr-select:focus { border-color: var(--md-primary-fg-color); box-shadow: 0 0 0 3px var(--md-primary-fg-color--transparent, rgba(0,0,0,0.15)); }
.pr-urgency-num { display: flex; align-items: center; gap: 0.45rem; }
.pr-urgency-num[hidden] { display: none; }  /* 确保 hidden 属性生效（覆盖上面的 display） */
.pr-urgency-num input[type="number"] { flex: 0 0 5rem; }
.pr-urgency-unit { font-size: 0.78rem; color: var(--md-default-fg-color--light); white-space: nowrap; }

/* 现象描述四段式 */
.pr-desc-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 0 1rem; }
.pr-desc-grid .pr-field { margin: 0.35rem 0; }
.pr-desc-grid .pr-desc-no { display: inline-block; min-width: 1.35rem; height: 1.35rem; border-radius: 50%; background: var(--md-default-fg-color--lightest); color: var(--md-default-bg-color); font-size: 0.72rem; font-weight: 700; text-align: center; line-height: 1.35rem; margin-right: 0.35rem; }

/* 任务类型 / 执行过程：自定义下拉（宽度与输入框一致，主题蓝样式） */
.pr-cb { position: relative; }
.pr-cb-list {
  position: absolute; top: calc(100% + 4px); left: 0; right: 0; z-index: 50;
  list-style: none; margin: 0; padding: 0.3rem; max-height: 220px; overflow: auto;
  background: var(--md-default-bg-color); border: 1px solid var(--md-default-fg-color--lightest);
  border-radius: 8px; box-shadow: var(--md-shadow-z2, 0 2px 8px rgba(0, 0, 0, 0.2));
}
.pr-cb-list li { padding: 0.4rem 0.6rem; font-size: 0.82rem; border-radius: 6px; cursor: pointer; color: var(--md-typeset-color); }
.pr-cb-list li:hover, .pr-cb-list li.is-active { background: rgba(66, 140, 255, 0.15); }
.pr-cb-list li[hidden] { display: none; }
.pr-cb-list .pr-cb-empty { cursor: default; color: var(--md-default-fg-color--light); }

/* 决策树：自查与自助 */
.pr-tree-path { display: flex; flex-wrap: wrap; align-items: center; gap: 0.35rem; margin: 0.4rem 0 0.6rem; min-height: 1.5rem; }
.pr-tree-crumb {
  display: inline-flex; align-items: center; font-size: 0.78rem;
  color: var(--md-typeset-color); background: var(--md-default-bg-color);
  border: 1px solid var(--md-default-fg-color--lightest); border-radius: 999px;
  padding: 0.2rem 0.6rem;
}
.pr-tree-arrow { color: var(--md-default-fg-color--light); font-size: 0.7rem; }
.pr-tree-node .pr-tree-qtitle { font-size: 0.95rem; font-weight: 600; margin: 0 0 0.2rem; }
.pr-tree-node .pr-tree-qtext { font-size: 0.82rem; color: var(--md-default-fg-color--light); margin: 0 0 0.5rem; }
.pr-tree-branches { display: flex; flex-wrap: wrap; gap: 0.5rem; }
.pr-tree-branch {
  padding: 0.4rem 0.9rem; font-size: 0.82rem; color: var(--md-typeset-color);
  background: var(--md-default-bg-color); border: 1px solid var(--md-default-fg-color--lightest);
  border-radius: 999px; cursor: pointer; transition: border-color 0.2s, color 0.2s;
}
.pr-tree-branch:hover { border-color: var(--md-primary-fg-color); color: var(--md-primary-fg-color); }

/* 决策树：报错关键词搜索 */
.pr-tree-search { width: 100%; max-width: none; margin-bottom: 0.5rem; }
.pr-tree-results { display: flex; flex-direction: column; gap: 0.35rem; margin: 0 0 0.6rem; max-height: 320px; overflow: auto; }
.pr-tree-results[hidden] { display: none; }  /* 确保 hidden 属性生效（覆盖上面的 display） */
.pr-tree-result {
  display: block; width: 100%; text-align: left; cursor: pointer;
  padding: 0.45rem 0.7rem; font-size: 0.82rem; color: var(--md-typeset-color);
  background: var(--md-default-bg-color); border: 1px solid var(--md-default-fg-color--lightest);
  border-radius: 8px; transition: border-color 0.2s, color 0.2s;
}
.pr-tree-result:hover { border-color: var(--md-primary-fg-color); }
.pr-tree-result-title { display: block; font-weight: 600; }
.pr-tree-result-path { display: block; margin-top: 0.15rem; font-size: 0.74rem; color: var(--md-default-fg-color--light); }
.pr-tree-noresult { font-size: 0.78rem; color: var(--md-default-fg-color--light); margin: 0; }

/* 第 1 步：两个入口（Job 链接 / 报错搜索） */
.pr-tabs { display: flex; flex-wrap: wrap; gap: 0.4rem; margin: 0 0 0.6rem; }
.pr-tab {
  font-size: 0.82rem; padding: 0.32rem 0.7rem; border-radius: 999px; cursor: pointer;
  background: transparent; color: var(--md-default-fg-color--light);
  border: 1px solid var(--md-default-fg-color--lighter);
}
.pr-tab:hover { border-color: var(--md-primary-fg-color); color: var(--md-primary-fg-color); }
.pr-tab.is-active { background: var(--md-primary-fg-color); border-color: var(--md-primary-fg-color); color: var(--md-primary-bg-color); }
.pr-entry[hidden] { display: none; }
.pr-job-row { display: flex; gap: 0.4rem; align-items: center; }
.pr-job-row input { flex: 0 1 40%; max-width: 40%; margin: 0; padding: 0.45rem 0.7rem; min-height: 2.4rem; font-size: 0.95rem; }
@media (max-width: 600px) {
  .pr-job-row { flex-wrap: wrap; }
  .pr-job-row input { flex: 1 1 100%; max-width: 100%; }
}
.pr-job-result { margin-top: 0.55rem; }
.pr-job-result[hidden] { display: none; }
.pr-job-kv { font-size: 0.8rem; line-height: 1.75; margin: 0 0 0.45rem; }
.pr-job-kv-grid { display: grid; grid-template-columns: max-content 1fr; column-gap: 0.9rem; row-gap: 0.1rem; align-items: baseline; }
.pr-job-k { color: var(--md-default-fg-color--light); white-space: nowrap; }
.pr-job-v { word-break: break-all; }
.pr-job-badge { display: inline-block; border-radius: 999px; padding: 0.06rem 0.5rem; font-size: 0.72rem; font-weight: 600; vertical-align: middle; }
.pr-job-badge--fail { background: rgba(217, 48, 37, 0.14); color: #d93025; }
.pr-job-badge--run { background: rgba(26, 115, 232, 0.14); color: #1a73e8; }
.pr-job-badge--ok { background: rgba(30, 126, 52, 0.14); color: #1e7e34; }
.pr-job-badge--wait { background: rgba(160, 90, 0, 0.14); color: #a05a00; }
.pr-job-note { font-size: 0.76rem; color: var(--md-default-fg-color--light); margin: 0.35rem 0 0; }
.pr-link-btn {
  background: none; border: none; padding: 0; cursor: pointer; font-size: 0.8rem;
  color: var(--md-primary-fg-color); text-decoration: underline;
}
.pr-job-pick { display: flex; flex-direction: column; gap: 0.35rem; margin: 0.4rem 0 0.2rem; max-height: 260px; overflow: auto; }
.pr-hook-ann {
  margin: 0.25rem 0 0; padding: 0.45rem 0.6rem; max-height: 180px; overflow: auto;
  font-family: var(--md-code-font-family); font-size: 0.72rem;
  white-space: pre-wrap; word-break: break-word;
  background: var(--md-code-bg-color); border-radius: 6px;
}
.pr-hook-paste { margin-top: 0.45rem; font-size: 0.78rem; }
.pr-hook-token-box { margin: 0.45rem 0 0; font-size: 0.78rem; }
.pr-hook-token-box summary { cursor: pointer; color: var(--md-primary-fg-color); }
.pr-token-row { display: flex; flex-wrap: wrap; gap: 0.4rem; align-items: center; margin-top: 0.4rem; }
.pr-token-row input { flex: 1 1 16rem; max-width: 100%; margin: 0; padding: 0.4rem 0.6rem; min-height: 2rem; font-size: 0.78rem; }
.pr-hook-paste summary { cursor: pointer; color: var(--md-primary-fg-color); }
.pr-hook-paste textarea { margin-top: 0.35rem; font-family: var(--md-code-font-family); font-size: 0.72rem; }
.pr-hook-paste-actions { display: flex; flex-wrap: wrap; align-items: center; gap: 0.5rem; margin-top: 0.35rem; }

/* 叶子：案例卡 */
.pr-leaf { border: 1px solid var(--md-default-fg-color--lightest); border-left: 3px solid var(--md-primary-fg-color); border-radius: 10px; padding: 0.6rem 0.9rem; }
.pr-leaf-title { font-size: 0.95rem; font-weight: 600; margin: 0 0 0.35rem; }
/* 叶子归属徽标（node.badge）：淡橙=用户可自查修改，淡蓝=CI 侧基础设施处理 */
.pr-leaf-badge {
  display: inline-block; font-size: 0.68rem; font-weight: 600; vertical-align: middle;
  border-radius: 999px; padding: 0.08rem 0.55rem; margin-left: 0.4rem; white-space: nowrap;
}
.pr-leaf-badge--user {
  color: #b26a00; background: rgba(255, 152, 0, 0.15);
  border: 1px solid rgba(255, 152, 0, 0.45);
}
.pr-leaf-badge--ci {
  color: #0969da; background: rgba(9, 105, 218, 0.12);
  border: 1px solid rgba(9, 105, 218, 0.4);
}
.pr-leaf-summary { font-size: 0.82rem; color: var(--md-default-fg-color--light); margin: 0 0 0.45rem; }
.pr-leaf-steps { margin: 0 0 0.5rem; padding-left: 1.2rem; font-size: 0.82rem; }
.pr-leaf-steps li { margin: 0.2rem 0; }
.pr-leaf-links { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 0.6rem; }
.pr-leaf-links a { font-size: 0.8rem; }
.pr-leaf-related { margin: 0 0 0.4rem; }
.pr-leaf-related-title { font-size: 0.76rem; color: var(--md-default-fg-color--light); margin: 0 0 0.35rem; }
.pr-related { font-size: 0.78rem; }

/* 补充信息复选框 */
.pr-field .pr-chk-inline { display: inline-flex; align-items: center; gap: 0.3rem; margin-right: 1.2rem; font-size: 0.82rem; cursor: pointer; font-weight: 400; }

/* 摘要 */
.pr-summary { margin-bottom: 1rem; }
.pr-summary-table { width: 100%; font-size: 0.82rem; }
.pr-summary-table th { width: 8rem; text-align: left; vertical-align: top; color: var(--md-default-fg-color--light); font-weight: 500; padding: 0.25rem 0.5rem 0.25rem 0; }
.pr-summary-table td { padding: 0.25rem 0; word-break: break-all; }

/* 按钮 */
.pr-btn {
  display: inline-block; background: var(--md-primary-fg-color); color: var(--md-default-bg-color);
  border: none; border-radius: 999px; padding: 0.55rem 1.3rem; font-size: 0.88rem; cursor: pointer;
  text-decoration: none; transition: opacity 0.2s;
}
.pr-btn:hover { opacity: 0.88; }
.pr-btn:disabled { opacity: 0.5; cursor: not-allowed; }
.pr-btn[hidden] { display: none; }  /* 确保 hidden 属性生效（覆盖上面的 display） */
.pr-btn-ghost { background: none; border: 1px solid var(--md-default-fg-color--lightest); color: var(--md-typeset-color); }
.pr-btn-sm { padding: 0.42rem 0.95rem; font-size: 0.8rem; }
.pr-nav { display: flex; justify-content: flex-end; gap: 0.75rem; margin-top: 0.5rem; }
.pr-error { color: #d93025; font-size: 0.82rem; margin: 0.6rem 0 0; }
.pr-result { margin-top: 0.9rem; font-size: 0.85rem; }
.pr-link { font-size: 0.85rem; word-break: break-all; }

@media (max-width: 76.25rem) {
  .pr-layout { flex-direction: column; }
  .pr-sidenav { flex: none; width: 100%; position: static; }
  .pr-steps-v { display: flex; gap: 0.75rem; }
  .pr-step { flex: 1; flex-direction: column; align-items: center; text-align: center; padding: 0; }
  .pr-step:not(:last-child)::after { left: 50%; top: 1.8rem; right: -50%; width: 100%; height: 2px; bottom: auto; }
  .pr-desc-grid { grid-template-columns: 1fr; }
}
</style>

<div class="pr-layout">

  <aside class="pr-sidenav">
    <ol class="pr-steps-v" aria-label="登记流程">
      <li class="pr-step is-active" data-step="1">
        <span class="pr-step-dot">1</span>
        <span class="pr-step-meta"><span class="pr-step-title">定位问题</span><span class="pr-step-sub">Job 链接或报错搜索</span></span>
      </li>
      <li class="pr-step" data-step="2">
        <span class="pr-step-dot">2</span>
        <span class="pr-step-meta"><span class="pr-step-title">选择项目</span><span class="pr-step-sub">仓库 / 社区</span></span>
      </li>
      <li class="pr-step" data-step="3">
        <span class="pr-step-dot">3</span>
        <span class="pr-step-meta"><span class="pr-step-title">确认标签</span><span class="pr-step-sub">runs-on</span></span>
      </li>
      <li class="pr-step" data-step="4">
        <span class="pr-step-dot">4</span>
        <span class="pr-step-meta"><span class="pr-step-title">描述问题</span><span class="pr-step-sub">URL / 现象</span></span>
      </li>
      <li class="pr-step" data-step="5">
        <span class="pr-step-dot">5</span>
        <span class="pr-step-meta"><span class="pr-step-title">提单与生成</span><span class="pr-step-sub">提单人 / Issue</span></span>
      </li>
    </ol>
  </aside>

  <div class="pr-main">
    <form id="pr-form" autocomplete="off">

      <section class="pr-panel" data-step="1">
        <h2>1 · 定位问题</h2>
        <p class="pr-hint">先贴失败的 Job 链接，自动识别状态、标签、集群并匹配案例；也可以按报错关键词或现象找案例；都没找到再登记。</p>
        <div class="pr-tabs" role="tablist">
          <button type="button" class="pr-tab is-active" data-entry="job" role="tab">根据失败 Job 链接</button>
          <button type="button" class="pr-tab" data-entry="tree" role="tab">根据报错信息和现象</button>
        </div>
        <div class="pr-entry" id="pr-entry-job">
          <div class="pr-job-row">
            <input type="url" id="pr-job-url" autocomplete="off"
                   placeholder="粘贴 .../actions/runs/123456/job/789012 或 .../actions/runs/123456">
            <button type="button" id="pr-job-btn" class="pr-btn pr-btn-sm">识别任务</button>
          </div>
          <p class="pr-job-note">支持单个 Job 链接或整条 run 链接（会列出该次运行的 job 让你选）；识别任务信息只读 GitHub 公开接口，不需要登录。</p>
          <details class="pr-hook-token-box" id="pr-token-box">
            <summary>用 GitHub Token 自动读取任务日志（可选）</summary>
            <p class="pr-job-note">不填也能继续用下面的粘贴解析。Token 只保存在当前页面内存，只直接请求 <code>api.github.com</code>，不写入浏览器存储、不经过本站服务器。建议使用 Fine-grained PAT：仅授权需要的仓库、权限选 <code>Actions: Read-only</code> 并设置最短有效期；公共电脑用完请点“清除”。</p>
            <div class="pr-token-row">
              <input type="password" id="pr-gh-token" autocomplete="off" spellcheck="false" placeholder="github_pat_...">
              <button type="button" id="pr-token-load" class="pr-btn pr-btn-sm">读取当前任务日志</button>
              <button type="button" id="pr-token-clear" class="pr-btn pr-btn-sm pr-btn-ghost">清除</button>
            </div>
            <p class="pr-job-note" id="pr-token-msg"></p>
          </details>
          <div id="pr-job-result" class="pr-job-result" hidden></div>
        </div>
        <div class="pr-entry" id="pr-entry-tree" hidden>
          <input type="search" id="pr-tree-search" class="pr-tree-search"
                 placeholder="输入报错关键词搜索案例，如 ErrImagePull / exit 137 / Disk quota…" autocomplete="off" aria-label="搜索错误信息">
          <div id="pr-tree-results" class="pr-tree-results" hidden></div>
          <div class="pr-tree" id="pr-tree">
            <div class="pr-tree-path" id="pr-tree-path" aria-label="已选择路径"></div>
            <div class="pr-tree-node" id="pr-tree-node"></div>
          </div>
        </div>
      </section>

      <section class="pr-panel" data-step="2" hidden>
        <h2>2 · 选择项目</h2>
        <p class="pr-hint">输入关键字搜索，或从列表中选择出现问题的仓库。</p>
        <input type="search" id="pr-repo-input" class="cluster-filter pr-repo-search"
               placeholder="搜索项目，空格分隔多关键词，例如 vllm sglang…" autocomplete="off" aria-label="搜索项目">
        <div id="pr-repo-options" class="pr-pills pr-options"></div>
      </section>

      <section class="pr-panel" data-step="3" hidden>
        <h2>3 · 确认 runs-on 标签</h2>
        <p class="pr-hint" id="pr-label-hint"></p>
        <input type="search" id="pr-label-search" class="pr-repo-search"
               placeholder="搜索标签，空格分隔多关键词，例如 a2 b3…" autocomplete="off" aria-label="搜索 runs-on 标签">
        <div id="pr-label-options" class="pr-pills pr-options"></div>
      </section>

      <section class="pr-panel" data-step="4" hidden>
        <h2>4 · 描述问题</h2>
        <div class="pr-field">
          <label for="pr-url">问题 URL * <span class="pr-hint">（出问题的 PR 或 Job，GitHub Action 页面可见）</span></label>
          <textarea id="pr-url" rows="2" placeholder="粘贴出问题的 PR 或 GitHub Action Job 链接，可粘贴多个，用换行/空格/中英文逗号分隔"></textarea>
        </div>
        <div class="pr-field">
          <label>简单描述你看到的现象 *</label>
          <div class="pr-desc-grid">
            <div class="pr-field">
              <label for="pr-desc-task"><span class="pr-desc-no">1</span>任务类型</label>
              <div class="pr-cb">
                <input type="text" id="pr-desc-task" placeholder="选择或输入，例如：vllm-ascend 编译" autocomplete="off">
                <ul class="pr-cb-list" id="pr-cb-task-list" hidden></ul>
              </div>
            </div>
            <div class="pr-field">
              <label for="pr-desc-proc"><span class="pr-desc-no">2</span>执行过程</label>
              <div class="pr-cb">
                <input type="text" id="pr-desc-proc" placeholder="选择或输入，例如：Running运行" autocomplete="off">
                <ul class="pr-cb-list" id="pr-cb-proc-list" hidden></ul>
              </div>
            </div>
            <div class="pr-field">
              <label for="pr-desc-problem"><span class="pr-desc-no">3</span>出现的问题 *</label>
              <textarea id="pr-desc-problem" rows="2" placeholder="例如：不同架构编译产物冲突导致失败"></textarea>
            </div>
            <div class="pr-field">
              <label for="pr-err">错误信息</label>
              <textarea id="pr-err" rows="2" placeholder="粘贴关键报错，如 undefined symbol / connection refused…"></textarea>
            </div>
            <div class="pr-field">
              <label for="pr-desc-expected"><span class="pr-desc-no">4</span>预期</label>
              <input type="text" id="pr-desc-expected" placeholder="例如：应能正常编译通过">
            </div>
            <div class="pr-field">
              <label for="pr-urgency">紧急程度</label>
              <div class="pr-urgency-row">
                <select id="pr-urgency" class="pr-select">
                  <option value="提示">提示</option>
                  <option value="一般" selected>一般</option>
                  <option value="重要">重要</option>
                  <option value="紧急">紧急</option>
                </select>
                <div class="pr-urgency-num" id="pr-urgency-num" hidden>
                  <input type="number" id="pr-urgency-value" min="1" max="30" step="1" value="3">
                  <span class="pr-urgency-unit" id="pr-urgency-unit">天内解决</span>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div class="pr-field">
          <label>补充信息（可选）</label>
          <label class="pr-chk-inline"><input type="checkbox" id="pr-running"> 是否正在运行（可看后台日志）</label>
          <label class="pr-chk-inline"><input type="checkbox" id="pr-known"> 是否为已知问题</label>
        </div>
      </section>

      <section class="pr-panel" data-step="5" hidden>
        <h2>5 · 提单与生成提交</h2>
        <div class="pr-field">
          <label for="pr-reporter">提单人（可选，脱敏）</label>
          <input type="text" id="pr-reporter" placeholder="名字缩写 + 工号前5位，如 zs 12345">
          <p class="pr-hint">保护隐私：请勿填全名与完整工号，用「名字缩写 + 工号前 5 位」即可，内部据此定位到你；也可留空或填任意可标识信息。</p>
        </div>
        <p class="pr-hint">确认信息无误后，点击按钮打开预填好的 GitHub Issue 页，提交即完成登记。</p>
        <div id="pr-summary" class="pr-summary"></div>
        <button type="button" id="pr-generate" class="pr-btn">打开预填的 GitHub Issue 页</button>
        <button type="button" id="pr-copy" class="pr-btn pr-btn-ghost">复制链接</button>
        <button type="button" id="pr-reset" class="pr-btn pr-btn-ghost" hidden>重新登记</button>
        <div id="pr-result" class="pr-result"></div>
      </section>

      <p id="pr-error" class="pr-error" hidden></p>

      <div class="pr-nav">
        <button type="button" id="pr-prev" class="pr-btn pr-btn-ghost" hidden>上一步</button>
        <button type="button" id="pr-next" class="pr-btn">登记问题</button>
        <button type="button" id="pr-job-solved" class="pr-btn" hidden>已解决，生成记录</button>
        <button type="button" id="pr-job-fill" class="pr-btn" hidden>未解决，根据信息登记</button>
      </div>

    </form>
  </div>

</div>
</div>
