/* Cluster & Runner Map interactions:
   - Section 1 (inventory): filter cluster cards / model rows by keyword and model.
   - Section 2 (runner map): click a project head to expand/collapse runners;
     filter projects / runners by keyword (project, runner label, cluster, model)
     and by target model. Matched projects auto-expand while filtering. */
(function () {
  function tokenize(q) {
    return q ? q.split(/\s+/).filter(Boolean) : [];
  }

  function matchesAll(tokens, hay) {
    if (!tokens.length) return true;
    var text = hay.toLowerCase();
    return tokens.every(function (t) { return text.indexOf(t) !== -1; });
  }

  function initLegacy() {
    var input = document.getElementById("cluster-filter");
    var npuSelect = document.getElementById("cluster-npu");
    var grid = document.getElementById("cluster-grid");
    var empty = document.getElementById("cluster-empty");
    if (!input || !npuSelect || !grid) return;

    var hint = document.querySelector(".cluster-hint");
    var totalText = hint ? hint.textContent : "";
    if (hint && !hint.getAttribute("data-total")) hint.setAttribute("data-total", totalText);

    function expand(row, open) {
      var head = row.querySelector(".project-head");
      var list = row.querySelector(".machine-list");
      if (!head || !list) return;
      head.setAttribute("aria-expanded", open ? "true" : "false");
      list.hidden = !open;
    }
    grid.querySelectorAll(".project-head").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var row = btn.closest(".project-row");
        expand(row, btn.getAttribute("aria-expanded") !== "true");
      });
    });

    function labelMatches(tokens, label) {
      if (!tokens.length) return false;
      var hay = label.toLowerCase();
      return tokens.some(function (t) { return hay.indexOf(t) !== -1; });
    }

    function apply() {
      var tokens = tokenize(input.value.trim().toLowerCase());
      var npu = npuSelect.value;
      var hasFilter = !!(tokens.length || npu);
      var totalCards = 0;
      var visible = 0;

      grid.querySelectorAll(".cluster-card").forEach(function (card) {
        var cardName = card.getAttribute("data-name") || "";
        var cardShown = false;
        card.querySelectorAll(".project-row").forEach(function (row) {
          var searchOk = matchesAll(tokens, cardName + "\n" + (row.getAttribute("data-search") || ""));
          var anyMachine = false;
          row.querySelectorAll(".machine").forEach(function (m) {
            var mNpu = m.getAttribute("data-npu") || "";
            var npuOk = !npu || mNpu.split(/\s+/).indexOf(npu) !== -1;
            var show = npuOk && searchOk;
            m.hidden = !show;
            if (show) anyMachine = true;
            var labelEl = m.querySelector(".machine-label");
            var labelText = labelEl ? labelEl.textContent : "";
            m.classList.toggle("is-match", labelMatches(tokens, labelText));
          });
          var rowShown = anyMachine;
          row.classList.toggle("is-hidden", !rowShown);
          if (rowShown) cardShown = true;
          expand(row, hasFilter ? rowShown : false);
        });
        card.classList.toggle("is-hidden", !cardShown);
        if (cardShown) visible++;
        totalCards++;
      });

      if (empty) empty.hidden = visible > 0;
      if (hint) {
        hint.textContent = hasFilter
          ? visible + " of " + totalCards + " clusters"
          : totalText;
      }
    }

    input.addEventListener("input", apply);
    npuSelect.addEventListener("change", apply);
  }

  function initInventory() {
    var input = document.getElementById("inventory-filter");
    var select = document.getElementById("inventory-model");
    var grid = document.getElementById("inventory-grid");
    var empty = document.getElementById("inventory-empty");
    var hint = document.getElementById("inventory-hint");
    if (!input || !select || !grid) return;

    var totalText = hint ? hint.textContent : "";

    function apply() {
      var tokens = tokenize(input.value.trim().toLowerCase());
      var model = select.value;
      var hasFilter = !!(tokens.length || model);
      var visible = 0;
      var total = 0;

      grid.querySelectorAll(".cluster-card").forEach(function (card) {
        var cardName = card.getAttribute("data-name") || "";
        var aliases = card.getAttribute("data-aliases") || "";
        var clusterHay = cardName + "\n" + aliases;
        var anyRow = false;

        card.querySelectorAll(".model-row").forEach(function (row) {
          var rowHay = clusterHay + "\n" + (row.getAttribute("data-search") || "");
          var searchOk = matchesAll(tokens, rowHay);
          var modelOk = !model || row.getAttribute("data-model") === model;
          var show = searchOk && modelOk;
          row.classList.toggle("is-hidden", !show);
          if (show) anyRow = true;
        });

        card.classList.toggle("is-hidden", !anyRow);
        if (anyRow) visible++;
        total++;
      });

      if (empty) empty.hidden = visible > 0;
      if (hint) {
        hint.textContent = hasFilter
          ? visible + " of " + total + " clusters"
          : totalText;
      }
    }

    input.addEventListener("input", apply);
    select.addEventListener("change", apply);
  }

  function initRunners() {
    var input = document.getElementById("runner-filter");
    var select = document.getElementById("runner-model");
    var grid = document.getElementById("runner-map");
    var empty = document.getElementById("runner-empty");
    var hint = document.getElementById("runner-hint");
    if (!input || !select || !grid) return;

    var totalText = hint ? hint.textContent : "";

    function expand(row, open) {
      var head = row.querySelector(".project-head");
      var list = row.querySelector(".machine-list");
      if (!head || !list) return;
      head.setAttribute("aria-expanded", open ? "true" : "false");
      list.hidden = !open;
    }

    grid.querySelectorAll(".project-head").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var row = btn.closest(".project-row");
        expand(row, btn.getAttribute("aria-expanded") !== "true");
      });
    });

    function apply() {
      var tokens = tokenize(input.value.trim().toLowerCase());
      var model = select.value;
      var hasFilter = !!(tokens.length || model);
      var visible = 0;

      grid.querySelectorAll(".project-row").forEach(function (row) {
        var projectName = row.getAttribute("data-name") || "";
        var shown = 0;

        row.querySelectorAll(".runner-row").forEach(function (runner) {
          var hay = projectName + "\n" + (runner.getAttribute("data-search") || "");
          var searchOk = matchesAll(tokens, hay);
          var models = (runner.getAttribute("data-models") || "").split("|").filter(Boolean);
          var modelOk = !model || models.indexOf(model) !== -1;
          var show = searchOk && modelOk;
          runner.classList.toggle("is-hidden", !show);
          if (show) shown++;
        });

        var rowShown = shown > 0;
        row.classList.toggle("is-hidden", !rowShown);
        if (rowShown) visible++;
        expand(row, hasFilter ? rowShown : false);
      });

      if (empty) empty.hidden = visible > 0;
      if (hint) {
        hint.textContent = hasFilter
          ? visible + " of " + grid.querySelectorAll(".project-row").length + " projects"
          : totalText;
      }
    }

    input.addEventListener("input", apply);
    select.addEventListener("change", apply);
  }

  document.addEventListener("DOMContentLoaded", function () {
    initLegacy();
    initInventory();
    initRunners();
  });
})();
