/* Table sort with asc/desc/original cycle for MkDocs Material tables.
   The Repo.md table (marked by <!-- CACHE_AUDIT_TABLE_START -->) auto-sorts
   ascending on its first column (Repository) on load.
   Runs immediately + on DOMContentLoaded + via MutationObserver so it works
   regardless of when the table appears. */
(function () {
  var state = new WeakMap(); // table -> { col, dir, originalRows }

  function cellText(td) {
    var s = td && (td.textContent != null ? td.textContent : td.innerText);
    return (s || "").toString().trim().toLowerCase();
  }

  function rawValue(td) {
    if (!td) return "";
    if (td.dataset && td.dataset.sort != null) return String(td.dataset.sort).trim();
    return cellText(td);
  }

  function isNumeric(s) {
    return s !== "" && !isNaN(Number(s));
  }

  function parseValue(raw) {
    var s = String(raw == null ? "" : raw).trim();
    if (!s || s === "-" || s === "–" || s === "—") {
      return { empty: true, nums: null, text: "" };
    }
    // Resource cells use "machines / cards (dies die)" tuples.
    var m = s.match(/^(\d+(?:\.\d+)?)\s*\/\s*(\d+(?:\.\d+)?)/);
    if (m) {
      var nums = [Number(m[1]), Number(m[2])];
      var die = s.match(/(\d+(?:\.\d+)?)\s*die/i);
      if (die) nums.push(Number(die[1]));
      return { empty: false, nums: nums, text: s.toLowerCase() };
    }
    if (isNumeric(s)) return { empty: false, nums: [Number(s)], text: s };
    return { empty: false, nums: null, text: s.toLowerCase() };
  }

  function compareText(a, b) {
    return a < b ? -1 : a > b ? 1 : 0;
  }

  function compareNums(a, b) {
    var n = Math.max(a.length, b.length);
    for (var i = 0; i < n; i++) {
      var av = a[i] || 0;
      var bv = b[i] || 0;
      if (av !== bv) return av - bv;
    }
    return 0;
  }

  function isPinnedRow(tr) {
    return !!(tr && tr.getAttribute && tr.getAttribute("data-sort-pin") === "last");
  }

  /* Map each header cell to its effective body column index, accounting for
     rowspan / colspan in grouped (multi-row) headers. Only leaf cells
     (rowspan = 1, colspan = 1) are sortable. */
  function headerMap(table) {
    var rows = Array.from(table.querySelectorAll("thead tr"));
    var occupied = []; // occupied[r][c] = true when a cell above already spans here
    var map = [];
    rows.forEach(function (tr, r) {
      occupied[r] = occupied[r] || [];
      var col = 0;
      Array.from(tr.children).forEach(function (th) {
        while (occupied[r][col]) col++;
        var cs = th.colSpan || 1;
        var rs = th.rowSpan || 1;
        for (var rr = r; rr < r + rs; rr++) {
          occupied[rr] = occupied[rr] || [];
          for (var cc = col; cc < col + cs; cc++) occupied[rr][cc] = true;
        }
        map.push({ th: th, col: col, span: cs, leaf: cs === 1 && r + rs >= rows.length });
        col += cs;
      });
    });
    return map;
  }

  function clearSortMarkers(table) {
    headerMap(table).forEach(function (h) { h.th.dataset.sortDir = ""; });
  }

  function applySort(table, colIdx, dir, marker, originalRows) {
    var tbody = table.querySelector("tbody");
    var map = headerMap(table);
    if (!tbody || colIdx < 0) return;

    if (!dir) {
      if (originalRows) originalRows.forEach(function (r) { tbody.appendChild(r); });
      clearSortMarkers(table);
      return;
    }

    var allRows = Array.from(tbody.querySelectorAll("tr"));
    var pinned = allRows.filter(isPinnedRow);
    var rows = allRows.filter(function (r) { return !isPinnedRow(r); });
    var parsed = rows.map(function (r) {
      return parseValue(rawValue(r.querySelectorAll("td")[colIdx]));
    });
    var numericMode = parsed.some(function (p) { return !!p.nums; }) &&
      parsed.every(function (p) { return p.empty || !!p.nums; });

    var keyed = rows.map(function (r, i) { return { row: r, val: parsed[i] }; });
    keyed.sort(function (a, b) {
      if (a.val.empty && b.val.empty) return 0;
      if (a.val.empty) return 1;
      if (b.val.empty) return -1;
      var cmp = numericMode ? compareNums(a.val.nums, b.val.nums) : compareText(a.val.text, b.val.text);
      return cmp * (dir === "asc" ? 1 : -1);
    });
    keyed.forEach(function (k) { tbody.appendChild(k.row); });
    pinned.forEach(function (r) { tbody.appendChild(r); });

    clearSortMarkers(table);
    var target = marker || (map.filter(function (h) { return h.col === colIdx && h.leaf; })[0] || {}).th;
    if (target) target.dataset.sortDir = dir;
  }

  function sortTable(th) {
    var table = th.closest("table");
    var colIdx = parseInt(th.dataset.col, 10);
    if (isNaN(colIdx)) return;
    var s = state.get(table) || { col: -1, dir: "", originalRows: [], interacted: false };
    var nextDir;
    if (s.col === colIdx) {
      nextDir = s.dir === "asc" ? "desc" : s.dir === "desc" ? "" : "asc";
    } else {
      nextDir = "asc";
    }
    if (!nextDir) {
      applySort(table, colIdx, "", th, s.originalRows);
      state.set(table, { col: -1, dir: "", originalRows: s.originalRows, interacted: true });
      return;
    }
    applySort(table, colIdx, nextDir, th, s.originalRows);
    state.set(table, { col: colIdx, dir: nextDir, originalRows: s.originalRows, interacted: true });
  }

  function initTable(table) {
    if (state.has(table)) return; // already wired up
    var thead = table.querySelector("thead");
    var tbody = table.querySelector("tbody");
    if (!thead || !tbody) return;
    var originalRows = Array.from(tbody.querySelectorAll("tr"));
    state.set(table, { col: -1, dir: "", originalRows: originalRows, interacted: false });
    headerMap(table).forEach(function (h) {
      if (!h.leaf) return; // group header cell (colspan) is not sortable
      h.th.dataset.col = String(h.col);
      h.th.classList.add("sortable");
      h.th.title = "点击排序：升序 → 降序 → 还原";
      h.th.addEventListener("click", function () { sortTable(h.th); });
    });
  }

  /* Find tables preceded by a CACHE_AUDIT_TABLE_START marker (Repo.md) and
     sort column 0 ascending — unless the user has already sorted it. */
  function applyDefaultSorts() {
    document.querySelectorAll("article").forEach(function (article) {
      var walker = document.createTreeWalker(article, NodeFilter.SHOW_COMMENT);
      while (walker.nextNode()) {
        var comment = walker.currentNode;
        if (comment.nodeValue.indexOf("CACHE_AUDIT_TABLE_START") === -1) continue;
        var el = comment.nextSibling;
        while (el && el.nodeType !== Node.ELEMENT_NODE) el = el.nextSibling;
        if (!el || el.tagName !== "TABLE") continue;
        // data-* 而非 class：保留 Material 的 table:not([class]) 默认样式（边框等）
        el.dataset.cacheAudit = "";
        initTable(el);
        var s = state.get(el);
        if (s && (s.col !== -1 || s.interacted)) continue; // already sorted by user
        applySort(el, 0, "asc", null, s && s.originalRows);
        state.set(el, {
          col: 0,
          dir: "asc",
          originalRows: s ? s.originalRows : [],
          interacted: false
        });
      }
    });
  }

  function initAll() {
    document.querySelectorAll("article table").forEach(initTable);
    applyDefaultSorts();
  }

  document.addEventListener("DOMContentLoaded", initAll);
  initAll(); // covers case where DOM is already parsed
  var timer;
  var observer = new MutationObserver(function () {
    clearTimeout(timer);
    timer = setTimeout(initAll, 150);
  });
  observer.observe(document.body, { childList: true, subtree: true });
})();
