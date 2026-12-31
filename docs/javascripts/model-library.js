/* Model Library search: model x repo/label -> per-cluster availability. */
(function () {
  'use strict';

  var root = document.getElementById('model-library-search');
  if (!root) return;

  var input = document.getElementById('ml-model');
  var repoSelect = document.getElementById('ml-repo');
  var labelSelect = document.getElementById('ml-label');
  var suggestionsEl = document.getElementById('ml-suggestions');
  var summaryEl = document.getElementById('ml-summary');
  var resultsEl = document.getElementById('ml-results');
  if (!input || !repoSelect || !labelSelect || !summaryEl || !resultsEl) return;

  var DATA_URL = '../assets/model-library-data.json';
  var STATUS_TEXT = {
    current: '最新',
    outdated: '上游已更新',
    unknown: '未知'
  };
  var data = null;
  var models = [];
  var activeModel = null;

  input.disabled = true;
  repoSelect.disabled = true;
  labelSelect.disabled = true;

  function esc(value) {
    return String(value == null ? '' : value).replace(/[&<>"']/g, function (ch) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch];
    });
  }

  function platformLabel(platform) {
    return platform === 'huggingface' ? 'HF' : 'MS';
  }

  function statusHtml(status) {
    var text = STATUS_TEXT[status] || status || '-';
    return '<span class="ml-status ml-status--' + esc(status || 'unknown') + '">' + esc(text) + '</span>';
  }

  function modelTitle(model) {
    return model.org + '/' + model.name;
  }

  function findModel(full) {
    var needle = String(full || '').trim().toLowerCase();
    if (!needle) return null;
    for (var i = 0; i < models.length; i++) {
      if (modelTitle(models[i]).toLowerCase() === needle) return models[i];
    }
    return null;
  }

  function matchModels(query) {
    var tokens = String(query || '').trim().toLowerCase().split(/\s+/).filter(Boolean);
    if (!tokens.length) return [];
    return models.filter(function (model) {
      var hay = (
        model.org + '/' + model.name + ' ' + model.platform + ' ' + platformLabel(model.platform)
      ).toLowerCase();
      return tokens.every(function (t) { return hay.indexOf(t) !== -1; });
    });
  }

  function renderSuggestions(list) {
    if (!list.length) {
      suggestionsEl.hidden = true;
      suggestionsEl.innerHTML = '';
      return;
    }
    var limited = list.slice(0, 40);
    var html = limited.map(function (m) {
      var clusterCount = Object.keys(m.clusters || {}).length;
      var active = activeModel && activeModel.platform === m.platform &&
        activeModel.org === m.org && activeModel.name === m.name;
      return (
        '<button type="button" class="ml-suggestion' + (active ? ' is-active' : '') +
        '" data-key="' + esc(m.platform + '|' + m.org + '|' + m.name) + '">' +
        '<span class="ml-suggestion-name">' + esc(modelTitle(m)) + '</span>' +
        '<span class="ml-badge">' + esc(platformLabel(m.platform)) + '</span>' +
        statusHtml(m.status) +
        '<span class="ml-suggestion-meta">' + clusterCount + ' 个集群</span>' +
        '</button>'
      );
    }).join('');
    if (list.length > limited.length) {
      html += '<div class="ml-suggestion-more">仅显示前 ' + limited.length +
        ' 条，请继续输入缩小范围</div>';
    }
    suggestionsEl.innerHTML = html;
    suggestionsEl.hidden = false;
  }

  function populateRepos() {
    var repos = Object.keys(data.repos || {}).sort(function (a, b) {
      var al = a.toLowerCase();
      var bl = b.toLowerCase();
      return al < bl ? -1 : al > bl ? 1 : 0;
    });
    repoSelect.innerHTML = '<option value="">请选择仓库</option>' + repos.map(function (r) {
      return '<option value="' + esc(r) + '">' + esc(r) + '</option>';
    }).join('');
    repoSelect.disabled = false;
  }

  function populateLabels(repo) {
    var labels = (data.repos && data.repos[repo]) ? Object.keys(data.repos[repo]) : [];
    labels.sort();
    labelSelect.innerHTML = '<option value="">' +
      (repo ? '请选择标签' : '请先选择仓库') + '</option>' + labels.map(function (l) {
      return '<option value="' + esc(l) + '">' + esc(l) + '</option>';
    }).join('');
    labelSelect.disabled = !repo;
  }

  function renderClusterTable(rows) {
    var html = '<div class="ml-table-wrap"><table class="ml-table"><thead><tr>' +
      '<th>集群</th><th>是否存在</th><th>版本状态</th><th>本地版本</th>' +
      '<th>上游最新</th><th>说明</th></tr></thead><tbody>';
    rows.forEach(function (row) {
      var presentText = row.present ? '有' : (row.noLedger ? '无台账' : '未发现');
      var presentClass = row.present ? 'ml-present ml-present--yes' : 'ml-present ml-present--no';
      html += '<tr><td><code>' + esc(row.cluster) + '</code></td>' +
        '<td><span class="' + presentClass + '">' + esc(presentText) + '</span></td>' +
        '<td>' + (row.present ? statusHtml(row.status) : '-') + '</td>' +
        '<td>' + esc(row.local || '-') + '</td>' +
        '<td>' + esc(row.upstream || '-') + '</td>' +
        '<td>' + esc(row.detail || '-') + '</td></tr>';
    });
    html += '</tbody></table></div>';
    return html;
  }

  function render() {
    var repo = repoSelect.value;
    var label = labelSelect.value;
    if (!activeModel) {
      summaryEl.innerHTML = '';
      resultsEl.innerHTML = '';
      return;
    }
    var link = '<a href="' + esc(activeModel.url) + '" target="_blank" rel="noopener">' +
      esc(modelTitle(activeModel)) + '</a>';
    if (!repo || !label) {
      var allRows = Object.keys(activeModel.clusters || {}).sort().map(function (cluster) {
        var info = activeModel.clusters[cluster];
        return {
          cluster: cluster,
          present: true,
          status: info.status,
          detail: info.detail,
          local: info.local,
          upstream: info.upstream
        };
      });
      summaryEl.innerHTML = '<div class="ml-summary-line">' +
        '<span class="ml-badge">' + esc(platformLabel(activeModel.platform)) + '</span> ' + link +
        ' · 请选择业务仓库和标签，判断目标集群是否齐全</div>';
      resultsEl.innerHTML = allRows.length
        ? '<p class="ml-sub">该模型当前在以下集群盘上有记录：</p>' + renderClusterTable(allRows)
        : '';
      return;
    }

    var repoMap = (data.repos || {})[repo] || {};
    var targets = repoMap[label];
    if (!targets || !targets.length) {
      summaryEl.innerHTML = '<div class="ml-verdict ml-verdict--warn">该仓库下未找到标签 <code>' +
        esc(label) + '</code> 的落点集群</div>';
      resultsEl.innerHTML = '';
      return;
    }

    var knownClusters = data.clusters || [];
    var rows = targets.map(function (cluster) {
      var info = (activeModel.clusters || {})[cluster];
      if (info) {
        return {
          cluster: cluster,
          present: true,
          status: info.status,
          detail: info.detail,
          local: info.local,
          upstream: info.upstream
        };
      }
      return {
        cluster: cluster,
        present: false,
        noLedger: knownClusters.indexOf(cluster) === -1
      };
    });
    var missing = rows.filter(function (r) { return !r.present && !r.noLedger; });
    var noLedgerRows = rows.filter(function (r) { return !r.present && r.noLedger; });
    var presentRows = rows.filter(function (r) { return r.present; });
    var outdated = presentRows.filter(function (r) { return r.status === 'outdated'; });
    var unknown = presentRows.filter(function (r) { return r.status === 'unknown'; });
    var verdictClass = 'ok';
    var verdictText = '';
    if (missing.length) {
      verdictClass = 'bad';
      verdictText = '不全：' + targets.length + ' 个目标集群中缺 ' + missing.length +
        ' 个（' + missing.map(function (r) { return r.cluster; }).join(', ') + '）';
      if (noLedgerRows.length) {
        verdictText += '；另有 ' + noLedgerRows.length + ' 个集群无扫盘台账（' +
          noLedgerRows.map(function (r) { return r.cluster; }).join(', ') + '）';
      }
    } else if (noLedgerRows.length) {
      verdictClass = 'warn';
      verdictText = '无法完全确认：' + noLedgerRows.length + ' 个集群无扫盘台账（' +
        noLedgerRows.map(function (r) { return r.cluster; }).join(', ') + '），其余 ' +
        presentRows.length + ' 个目标集群均有该模型' +
        (outdated.length ? '，其中 ' + outdated.length + ' 个版本落后' : '') +
        (unknown.length ? '，其中 ' + unknown.length + ' 个版本未知' : '');
    } else if (outdated.length) {
      verdictClass = 'warn';
      verdictText = '齐全：' + targets.length + ' 个目标集群均有该模型，但 ' + outdated.length +
        ' 个集群版本落后（' + outdated.map(function (r) { return r.cluster; }).join(', ') + '）';
    } else if (unknown.length) {
      verdictClass = 'warn';
      verdictText = '齐全：' + targets.length + ' 个目标集群均有该模型，但 ' + unknown.length +
        ' 个集群版本未知（' + unknown.map(function (r) { return r.cluster; }).join(', ') + '）';
    } else {
      verdictText = '齐全：' + targets.length + ' 个目标集群均有该模型且版本最新';
    }
    var extras = Object.keys(activeModel.clusters || {}).filter(function (c) {
      return targets.indexOf(c) === -1;
    });
    summaryEl.innerHTML = '<div class="ml-summary-line">' +
      '<span class="ml-badge">' + esc(platformLabel(activeModel.platform)) + '</span> ' + link +
      ' · 仓库 <code>' + esc(repo) + '</code> · 标签 <code>' + esc(label) + '</code>' +
      ' · 落点集群 ' + esc(targets.join(', ')) + '</div>' +
      '<div class="ml-verdict ml-verdict--' + verdictClass + '">' + esc(verdictText) + '</div>' +
      (extras.length ? '<div class="ml-extra">其他集群也有该模型：' +
        esc(extras.join(', ')) + '</div>' : '');
    resultsEl.innerHTML = renderClusterTable(rows);
  }

  input.addEventListener('input', function () {
    var list = matchModels(input.value);
    activeModel = list.length === 1 ? list[0] : null;
    renderSuggestions(list);
    render();
  });

  input.addEventListener('keydown', function (ev) {
    if (ev.key !== 'Enter') return;
    var list = matchModels(input.value);
    if (!list.length) return;
    ev.preventDefault();
    activeModel = findModel(input.value) || list[0];
    input.value = modelTitle(activeModel);
    suggestionsEl.hidden = true;
    render();
  });

  suggestionsEl.addEventListener('click', function (ev) {
    var btn = ev.target && ev.target.closest ? ev.target.closest('.ml-suggestion') : null;
    if (!btn) return;
    var parts = (btn.getAttribute('data-key') || '').split('|');
    if (parts.length !== 3) return;
    activeModel = null;
    for (var i = 0; i < models.length; i++) {
      var m = models[i];
      if (m.platform === parts[0] && m.org === parts[1] && m.name === parts[2]) {
        activeModel = m;
        break;
      }
    }
    input.value = activeModel ? modelTitle(activeModel) : '';
    suggestionsEl.hidden = true;
    render();
  });

  repoSelect.addEventListener('change', function () {
    populateLabels(repoSelect.value);
    render();
  });

  labelSelect.addEventListener('change', render);

  fetch(DATA_URL)
    .then(function (resp) {
      if (!resp.ok) throw new Error('HTTP ' + resp.status);
      return resp.json();
    })
    .then(function (payload) {
      data = payload || {};
      models = data.models || [];
      populateRepos();
      populateLabels('');
      input.disabled = false;
      render();
    })
    .catch(function (err) {
      summaryEl.innerHTML = '<div class="ml-verdict ml-verdict--bad">加载模型数据失败：' +
        esc(err && err.message ? err.message : err) + '</div>';
    });
})();
