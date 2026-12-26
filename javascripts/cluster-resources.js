/* Repo -> Karmada cluster/resource lookup for cluster-resources.md. */
(function () {
  'use strict';

  var input = document.getElementById('resource-repo-input');
  if (!input) return;

  var datalist = document.getElementById('resource-repo-list');
  var clearBtn = document.getElementById('resource-repo-clear');
  var hintEl = document.getElementById('resource-repo-hint');
  var chipsEl = document.getElementById('resource-repo-chips');
  var resultsEl = document.getElementById('resource-repo-results');
  var DATA_URL = '../assets/cluster-resources.json';
  var data = null;
  var repoKeys = [];

  function esc(value) {
    return String(value == null ? '' : value).replace(/[&<>"']/g, function (ch) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch];
    });
  }

  function chipsLabel(pool) {
    var chips = pool.chips || [];
    if (!chips.length) return esc(pool.family_label || '—');
    var missing = pool.missing_chips || [];
    return chips
      .map(function (chip) {
        if (missing.indexOf(chip) !== -1) {
          return (
            '<span class="resource-chip resource-chip--missing" title="选择器包含，但成员集群当前无此芯片节点">' +
            esc(chip) +
            '（成员集群无此芯片）</span>'
          );
        }
        return '<span class="resource-chip">' + esc(chip) + '</span>';
      })
      .join('<span class="resource-chip-sep"> + </span>');
  }

  function normalizeQuery(raw) {
    return String(raw || '')
      .trim()
      .replace(/^https?:\/\/github\.com\//i, '')
      .replace(/\.git$/i, '')
      .toLowerCase();
  }

  function renderRepoChips() {
    if (!chipsEl) return;
    chipsEl.innerHTML = repoKeys
      .map(function (repo) {
        return (
          '<button type="button" class="resource-repo-chip" data-repo="' +
          esc(repo) +
          '">' +
          esc(repo) +
          '</button>'
        );
      })
      .join('');
  }

  function renderRepo(repo, info) {
    var pools = info.pools || [];
    var html = '<div class="resource-repo-result">';
    html +=
      '<h3><a href="https://github.com/' +
      esc(repo) +
      '" target="_blank" rel="noopener">' +
      esc(repo) +
      '</a></h3>';
    html +=
      '<p class="cluster-legend">' +
      pools.length +
      ' 个资源池 · ' +
      info.label_count +
      ' 个主标签' +
      (info.alias_count ? ' · ' + info.alias_count + ' 个别名' : '') +
      ' · 联邦：' +
      esc((info.federations || []).join(', ')) +
      '</p>';
    html +=
      '<div class="resource-result-wrap"><table class="resource-result-table"><thead><tr>' +
      '<th>资源池</th><th>芯片</th><th>标签</th>' +
      '<th>目标集群（台 / 卡）</th><th>联邦</th>' +
      '</tr></thead><tbody>';

    pools.forEach(function (pool) {
      var poolShowDie = !!pool.show_die;
      var targets = (pool.targets || [])
        .map(function (target) {
          var empty =
            target.machines === 0 && target.physical_cards === 0 && target.dies === 0;
          return (
            '<span class="resource-target' +
            (empty ? ' resource-target--empty' : '') +
            '"><strong>' +
            esc(target.cluster) +
            '</strong> ' +
            target.machines +
            ' 台 / ' +
            target.physical_cards +
            ' 卡' +
            (target.show_die
              ? '<span class="resource-die">(' + target.dies + ' die)</span>'
              : '') +
            '</span>'
          );
        })
        .join('');
      if (!targets) targets = '<span class="resource-cell-empty">—</span>';
      else targets = '<div class="resource-targets-list">' + targets + '</div>';

      var labels = pool.labels || [];
      var aliases = pool.aliases || [];
      var labelsSummary =
        labels.length +
        ' 个主标签' +
        (aliases.length ? ' · ' + aliases.length + ' 个别名' : '');
      var labelsHtml =
        '<details class="resource-labels"><summary>' +
        labelsSummary +
        '</summary><div class="resource-label-list">' +
        labels
          .map(function (label) {
            return '<code>' + esc(label) + '</code>';
          })
          .join('') +
        (aliases.length
          ? '<div class="resource-alias-list"><span class="resource-alias-tag">别名</span>' +
            aliases
              .map(function (label) {
                return '<code>' + esc(label) + '</code>';
              })
              .join('') +
            '</div>'
          : '') +
        '</div></details>';

      html +=
        '<tr><td class="resource-pool-cell"><span class="resource-tag">' +
        esc(pool.tag) +
        '</span><div class="resource-pool-total">' +
        pool.total_machines +
        ' 台 / ' +
        pool.total_physical_cards +
        ' 卡' +
        (poolShowDie
          ? '<span class="resource-die">(' + pool.total_dies + ' die)</span>'
          : '') +
        '</div></td>';
      html += '<td>' + chipsLabel(pool) + '</td>';
      html += '<td>' + labelsHtml + '</td>';
      html += '<td class="resource-targets-cell">' + targets + '</td>';
      html += '<td><code>' + esc(pool.federation) + '</code></td></tr>';
    });

    html += '</tbody></table></div></div>';
    return html;
  }

  function render() {
    if (!data) return;
    var query = normalizeQuery(input.value);
    if (!query) {
      if (hintEl) hintEl.textContent = '共 ' + repoKeys.length + ' 个联邦仓库';
      if (resultsEl) resultsEl.innerHTML = '';
      if (chipsEl) chipsEl.hidden = false;
      return;
    }
    var matches = repoKeys.filter(function (repo) {
      return repo.toLowerCase().indexOf(query) !== -1;
    });
    if (chipsEl) chipsEl.hidden = true;
    if (!matches.length) {
      if (hintEl) hintEl.textContent = '未找到匹配“' + input.value.trim() + '”的联邦仓库';
      if (resultsEl) {
        resultsEl.innerHTML =
          '<p class="cluster-empty">该仓库未配置 Karmada 联邦 runner 标签。</p>';
      }
      return;
    }
    if (hintEl) {
      hintEl.textContent =
        '匹配 ' + matches.length + ' 个仓库' + (matches.length > 1 ? '（显示全部）' : '');
    }
    if (resultsEl) {
      resultsEl.innerHTML = matches
        .map(function (repo) {
          return renderRepo(repo, data.repos[repo]);
        })
        .join('');
    }
  }

  if (clearBtn) {
    clearBtn.addEventListener('click', function () {
      input.value = '';
      render();
      input.focus();
    });
  }
  if (chipsEl) {
    chipsEl.addEventListener('click', function (event) {
      var btn = event.target && event.target.closest
        ? event.target.closest('.resource-repo-chip')
        : null;
      if (!btn) return;
      input.value = btn.getAttribute('data-repo') || '';
      render();
    });
  }
  input.addEventListener('input', render);

  fetch(DATA_URL, { cache: 'no-store' })
    .then(function (resp) {
      if (!resp.ok) throw new Error('HTTP ' + resp.status);
      return resp.json();
    })
    .then(function (json) {
      data = json;
      repoKeys = Object.keys(json.repos || {}).sort(function (a, b) {
        return a.toLowerCase() < b.toLowerCase() ? -1 : a.toLowerCase() > b.toLowerCase() ? 1 : 0;
      });
      if (datalist) {
        datalist.innerHTML = repoKeys
          .map(function (repo) {
            return '<option value="' + esc(repo) + '"></option>';
          })
          .join('');
      }
      renderRepoChips();
      render();
    })
    .catch(function (err) {
      if (hintEl) hintEl.textContent = '资源数据加载失败';
      if (resultsEl) {
        resultsEl.innerHTML =
          '<p class="cluster-empty">无法加载 assets/cluster-resources.json（' +
          esc(err.message) +
          '）</p>';
      }
    });
})();
