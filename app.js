/* ==========================================================================
   AI&DATA Contribution Map - interfaz
   Requiere: roster.js (Roster), data.js (ORG_STRUCTURE, ORG_ALIAS) y, para leer Excel, XLSX.
   Los datos del Excel viven solo en memoria: no se guardan en el navegador.
   ========================================================================== */
(function () {
  "use strict";

  var R = window.Roster;
  var STATE = {
    model: null,
    fileName: "",
    loadedAt: null,
    view: "resumen",
    collapsed: {},          // id de nodo -> true si está contraído
    search: "",
    filters: { q: "", mol: "", estado: "activos", rol: "todos", sap: "" },
    dirLimit: 150,
    poolFilter: "",
    error: ""
  };

  var TONE_LABEL = {
    offering: "Offering", mol: "MOL", tgl: "TGL", kl: "KL", coord: "Coordinador",
    champion: "Champion", enabler: "Enabler", lead: "Líder"
  };

  // ---------- utilidades ----------
  function esc(s) {
    return String(s === null || s === undefined ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  }
  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }
  function pct(a, b) { return b ? Math.round((a / b) * 100) : 0; }
  function uniq(arr) {
    var seen = {}; var out = [];
    arr.forEach(function (x) { if (x && !seen[x]) { seen[x] = true; out.push(x); } });
    return out.sort(function (a, b) { return a.localeCompare(b, "es"); });
  }
  function initials(name) {
    var parts = String(name || "").split(" ").filter(Boolean);
    return ((parts[0] || "").charAt(0) + (parts[1] || "").charAt(0)).toUpperCase() || "?";
  }

  var toastTimer = null;
  function toast(msg) {
    var t = $("#toast");
    t.textContent = msg;
    t.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { t.classList.remove("show"); }, 2600);
  }

  // ---------- carga de datos ----------
  function parseWorkbook(wb, fileName) {
    var mainName = wb.SheetNames.indexOf("Main DB") !== -1 ? "Main DB" : wb.SheetNames[0];
    var rowsOf = function (name) {
      var ws = wb.Sheets[name];
      return ws ? XLSX.utils.sheet_to_json(ws, { header: 1, defval: null, raw: true }) : [];
    };
    var roster = R.parseMainDb(rowsOf(mainName));
    var openRoles = R.parseOpenRoles(rowsOf("Open roles"));
    var model = R.buildModel({
      structure: window.ORG_STRUCTURE,
      alias: window.ORG_ALIAS,
      roster: roster,
      openRoles: openRoles
    });
    STATE.model = model;
    STATE.fileName = fileName;
    STATE.loadedAt = new Date();
    STATE.error = "";
    STATE.collapsed = {};
    renderAll();
    toast("Datos cargados: " + model.stats.rosterCount + " personas");
  }

  function loadFile(file) {
    if (!file) return;
    if (typeof XLSX === "undefined") {
      setError("No se pudo cargar la librería de Excel (XLSX). Revisa tu conexión a internet.");
      return;
    }
    if (!/\.xlsx?$/i.test(file.name)) {
      setError("El archivo debe ser .xlsx o .xls.");
      return;
    }
    var reader = new FileReader();
    reader.onload = function (e) {
      try {
        var wb = XLSX.read(new Uint8Array(e.target.result), { type: "array", cellDates: false });
        parseWorkbook(wb, file.name);
      } catch (err) {
        setError(err.message || "No pude leer el Excel.");
      }
    };
    reader.readAsArrayBuffer(file);
  }

  // Intenta cargar roster.xlsx si está publicado junto a la app (opcional).
  function tryLoadBundled() {
    if (typeof XLSX === "undefined" || !window.fetch) return;
    fetch("roster.xlsx", { cache: "no-store" }).then(function (r) {
      if (!r.ok) return null;
      return r.arrayBuffer();
    }).then(function (buf) {
      if (!buf) return;
      try {
        parseWorkbook(XLSX.read(new Uint8Array(buf), { type: "array" }), "roster.xlsx");
      } catch (err) {
        setError(err.message || "No pude leer roster.xlsx.");
      }
    }).catch(function () { /* sin archivo publicado: se usa el botón de carga */ });
  }

  function setError(msg) {
    STATE.error = msg;
    toast(msg);
    renderDatos();
  }

  function clearData() {
    STATE.model = null;
    STATE.fileName = "";
    STATE.loadedAt = null;
    renderAll();
    toast("Datos quitados de la pantalla");
  }

  // ---------- encabezado ----------
  function renderHero() {
    var m = STATE.model;
    var el = $("#heroStats");
    if (!m) {
      el.innerHTML = '<span class="chip muted">Sin datos cargados</span>';
      return;
    }
    var s = m.stats;
    el.innerHTML =
      '<span class="chip"><b>' + s.rosterCount + '</b> personas</span>' +
      '<span class="chip"><b>' + s.withRole + '</b> con rol</span>' +
      '<span class="chip"><b>' + s.bench + '</b> banco</span>' +
      '<span class="chip"><b>' + s.filled + '/' + s.positions + '</b> posiciones</span>';
  }

  // ---------- resumen ----------
  function countBy(list, fn) {
    var out = {};
    list.forEach(function (x) {
      var k = fn(x) || "Sin dato";
      out[k] = (out[k] || 0) + 1;
    });
    return Object.keys(out).map(function (k) { return { k: k, v: out[k] }; })
      .sort(function (a, b) { return b.v - a.v; });
  }

  function bars(rows, total) {
    var max = rows.length ? rows[0].v : 1;
    return rows.map(function (r) {
      return '<div class="bar-row"><span class="bar-label" title="' + esc(r.k) + '">' + esc(r.k) + '</span>' +
        '<div class="bar-track"><i style="width:' + Math.max(4, Math.round((r.v / max) * 100)) + '%"></i></div>' +
        '<b>' + r.v + '</b><em>' + pct(r.v, total) + '%</em></div>';
    }).join("");
  }

  function renderResumen() {
    var el = $("#view-resumen");
    var m = STATE.model;
    if (!m) { el.innerHTML = emptyState("Carga el Excel para ver el resumen."); return; }
    var s = m.stats;
    var mol = countBy(m.people, function (p) { return p.mol; });
    var sap = countBy(m.people, function (p) { return p.sap; });
    var open = m.openRoles.filter(function (r) { return /open/i.test(r.status); });

    el.innerHTML =
      '<div class="kpis">' +
        kpi("Personas en Excel", s.rosterCount, s.activeCount + " activas") +
        kpi("Con rol de contribución", s.withRole, pct(s.withRole, s.rosterCount) + "% del total") +
        kpi("Banco (sin rol)", s.bench, pct(s.bench, s.rosterCount) + "% del total") +
        kpi("Posiciones cubiertas", s.filled + " / " + s.positions, pct(s.filled, s.positions) + "% del organigrama") +
        kpi("Vacantes abiertas", s.openVacancies, s.openRoleCount + " roles en el Excel") +
        kpi("Sin posición en organigrama", s.poolCount, "Visibles en su pestaña") +
      '</div>' +
      '<div class="grid-2">' +
        '<section class="card"><h3>Personas por MOL</h3><div class="bars">' + bars(mol, s.rosterCount) + '</div></section>' +
        '<section class="card"><h3>Personas por SAP</h3><div class="bars">' + bars(sap, s.rosterCount) + '</div></section>' +
      '</div>' +
      '<section class="card"><h3>Roles abiertos</h3>' +
        (open.length ? '<ul class="open-list">' + open.map(function (r) {
          return '<li><span>' + esc(r.role) + '</span><b>' + r.vacancies + ' vacante' + (r.vacancies === 1 ? "" : "s") + '</b></li>';
        }).join("") + '</ul>' : '<p class="muted">No hay roles abiertos en la hoja "Open roles".</p>') +
      '</section>';
  }

  function kpi(label, value, sub) {
    return '<div class="kpi"><span>' + esc(label) + '</span><b>' + esc(value) + '</b><em>' + esc(sub) + '</em></div>';
  }

  function emptyState(msg) {
    return '<div class="empty"><div class="empty-mark">◎</div><p>' + esc(msg) + '</p>' +
      '<button class="btn primary" data-go="datos">Cargar Excel</button></div>';
  }

  // ---------- organigrama ----------
  function nodeHTML(n) {
    var person = n.person;
    var who;
    if (person) {
      who = '<button class="node-person" data-person="' + n.id + '">' + esc(person.name) + '</button>' +
        '<span class="pill ' + (person.active ? "ok" : "off") + '">' + esc(person.status) + '</span>';
    } else {
      who = '<span class="node-vacant">Por asignar</span>';
    }
    return '<div class="node tone-' + esc(n.tone) + (person ? "" : " vacant") + '" data-node="' + n.id + '">' +
      '<span class="badge">' + esc(n.code || initials(n.title)) + '</span>' +
      '<div class="node-body"><div class="node-title">' + esc(n.title) + '</div>' +
      '<div class="node-who">' + who + '</div></div>' +
      (n.childIds.length ? '<button class="toggle" data-toggle="' + n.id + '" aria-label="Expandir o contraer">' +
        (STATE.collapsed[n.id] ? "+" : "–") + ' ' + n.childIds.length + '</button>' : '') +
      '</div>';
  }

  function treeHTML(id, filterQ) {
    var n = STATE.model.nodes[id];
    var kids = n.childIds;
    var html = '<li>' + nodeHTML(n);
    if (kids.length && !STATE.collapsed[id]) {
      html += '<ul>' + kids.map(function (k) { return treeHTML(k, filterQ); }).join("") + '</ul>';
    }
    return html + '</li>';
  }

  function renderTree() {
    var el = $("#view-organigrama");
    var m = STATE.model;
    if (!m) { el.innerHTML = emptyState("Carga el Excel para ver el organigrama."); return; }
    el.innerHTML =
      '<div class="toolbar">' +
        '<button class="btn ghost" data-tree="expand">Expandir todo</button>' +
        '<button class="btn ghost" data-tree="collapse">Contraer</button>' +
        '<span class="spacer"></span>' +
        '<span class="muted small">Nombres del Excel · estructura del PDF</span>' +
      '</div>' +
      '<div class="tree-scroll"><ul class="tree root">' + treeHTML(0) + '</ul></div>';
  }

  function setAllCollapsed(value) {
    var m = STATE.model;
    if (!m) return;
    STATE.collapsed = {};
    if (value) {
      m.nodes.forEach(function (n) { if (n.childIds.length && n.id !== 0) STATE.collapsed[n.id] = true; });
    }
    renderTree();
  }

  // ---------- directorio ----------
  function filteredPeople() {
    var m = STATE.model;
    var f = STATE.filters;
    var q = R.normName(f.q);
    return m.people.filter(function (p) {
      if (f.estado === "activos" && !p.active) return false;
      if (f.estado === "inactivos" && p.active) return false;
      if (f.rol === "con" && !p.hasRole) return false;
      if (f.rol === "banco" && p.hasRole) return false;
      if (f.mol && p.mol !== f.mol) return false;
      if (f.sap && p.sap !== f.sap) return false;
      if (q) {
        var hay = R.normName([p.name, p.primaryRole, p.sap, p.talent, p.tgl, p.mol,
          p.roles.map(function (r) { return r.name; }).join(" ")].join(" "));
        if (hay.indexOf(q) === -1) return false;
      }
      return true;
    });
  }

  function selectOptions(values, current, allLabel) {
    return '<option value="">' + esc(allLabel) + '</option>' + values.map(function (v) {
      return '<option value="' + esc(v) + '"' + (v === current ? " selected" : "") + '>' + esc(v) + '</option>';
    }).join("");
  }

  function renderDirectory() {
    var el = $("#view-directorio");
    var m = STATE.model;
    if (!m) { el.innerHTML = emptyState("Carga el Excel para ver el directorio."); return; }
    var f = STATE.filters;
    var list = filteredPeople();
    var shown = list.slice(0, STATE.dirLimit);
    var mols = uniq(m.people.map(function (p) { return p.mol; }));
    var saps = uniq(m.people.map(function (p) { return p.sap; }));

    el.innerHTML =
      '<div class="toolbar wrap">' +
        '<input id="dirSearch" class="input grow" type="search" placeholder="Buscar por nombre, rol, SAP o grupo" value="' + esc(f.q) + '">' +
        '<select id="fMol" class="input">' + selectOptions(mols, f.mol, "Todos los MOL") + '</select>' +
        '<select id="fSap" class="input">' + selectOptions(saps, f.sap, "Todos los SAP") + '</select>' +
        '<select id="fEstado" class="input">' +
          '<option value="activos"' + (f.estado === "activos" ? " selected" : "") + '>Solo activos</option>' +
          '<option value="inactivos"' + (f.estado === "inactivos" ? " selected" : "") + '>Solo inactivos</option>' +
          '<option value="todos"' + (f.estado === "todos" ? " selected" : "") + '>Todos los estados</option>' +
        '</select>' +
        '<select id="fRol" class="input">' +
          '<option value="todos"' + (f.rol === "todos" ? " selected" : "") + '>Con y sin rol</option>' +
          '<option value="con"' + (f.rol === "con" ? " selected" : "") + '>Con rol</option>' +
          '<option value="banco"' + (f.rol === "banco" ? " selected" : "") + '>Banco</option>' +
        '</select>' +
        '<button class="btn ghost" id="btnCsv">Exportar CSV</button>' +
      '</div>' +
      '<p class="muted small">' + list.length + ' resultado' + (list.length === 1 ? "" : "s") + '</p>' +
      '<div class="table-wrap"><table class="table"><thead><tr>' +
        '<th>Nombre</th><th>SAP</th><th>MOL</th><th>Grupo de talento</th><th>Rol principal</th><th>Estado</th>' +
      '</tr></thead><tbody>' +
      shown.map(function (p) {
        return '<tr data-pid="' + esc(p.key) + '"><td class="strong">' + esc(p.name) + '</td>' +
          '<td>' + esc(p.sap) + '</td><td>' + esc(p.mol) + '</td><td>' + esc(p.talent) + '</td>' +
          '<td>' + esc(p.primaryRole) + '</td>' +
          '<td><span class="pill ' + (p.active ? "ok" : "off") + '">' + esc(p.status) + '</span></td></tr>';
      }).join("") +
      '</tbody></table></div>' +
      (list.length > shown.length ? '<div class="center"><button class="btn ghost" id="btnMore">Mostrar más (' + (list.length - shown.length) + ' restantes)</button></div>' : '');
  }

  function csvEscape(v) {
    var s = String(v === null || v === undefined ? "" : v);
    return /[",\n;]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
  }

  function exportCSV(list) {
    var head = ["Nombre", "Estado", "Tiene rol", "SAP", "MOL", "Grupo MOL", "TGL", "Grupo de talento", "Rol principal", "Posiciones en organigrama"];
    var m = STATE.model;
    var lines = [head.map(csvEscape).join(",")];
    list.forEach(function (p) {
      var pos = p.positions.map(function (id) { return m.nodes[id].title; }).join(" | ");
      lines.push([p.name, p.status, p.hasRole ? "Sí" : "No", p.sap, p.mol, p.mog, p.tgl, p.talent, p.primaryRole, pos]
        .map(csvEscape).join(","));
    });
    var blob = new Blob(["﻿" + lines.join("\n")], { type: "text/csv;charset=utf-8" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "AIDATA_contribution_map_" + new Date().toISOString().slice(0, 10) + ".csv";
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }

  // ---------- sin posición ----------
  function renderPool() {
    var el = $("#view-pool");
    var m = STATE.model;
    if (!m) { el.innerHTML = emptyState("Carga el Excel para ver quién no está en el organigrama."); return; }
    var pool = m.pool;
    var groups = {};
    pool.forEach(function (p) {
      var k = p.mol || "Sin MOL";
      (groups[k] = groups[k] || []).push(p);
    });
    var keys = Object.keys(groups).sort(function (a, b) { return groups[b].length - groups[a].length; });
    el.innerHTML =
      '<p class="lede">Personas del Excel que no aparecen en el organigrama del PDF. Se muestran tal cual están en el Excel.</p>' +
      (keys.length ? keys.map(function (k) {
        return '<section class="card"><div class="card-head"><h3>' + esc(k) + '</h3><span class="pill">' + groups[k].length + '</span></div>' +
          '<div class="chips">' + groups[k].map(function (p) {
            return '<button class="chip-btn" data-pid="' + esc(p.key) + '">' + esc(p.name) +
              (p.sap ? ' <em>' + esc(p.sap) + '</em>' : '') + '</button>';
          }).join("") + '</div></section>';
      }).join("") : '<div class="empty"><p>Todas las personas del Excel están en el organigrama.</p></div>');
  }

  // ---------- datos ----------
  function renderDatos() {
    var el = $("#view-datos");
    var m = STATE.model;
    var info = m ? (
      '<section class="card"><div class="card-head"><h3>Datos cargados</h3>' +
        '<button class="btn ghost small" id="btnClear">Quitar de pantalla</button></div>' +
        '<dl class="defs">' +
          '<dt>Archivo</dt><dd>' + esc(STATE.fileName) + '</dd>' +
          '<dt>Cargado</dt><dd>' + esc(STATE.loadedAt ? STATE.loadedAt.toLocaleString("es-MX") : "") + '</dd>' +
          '<dt>Personas en Excel</dt><dd>' + m.stats.rosterCount + '</dd>' +
          '<dt>Posiciones del organigrama</dt><dd>' + m.stats.positions + '</dd>' +
          '<dt>Posiciones cubiertas</dt><dd>' + m.stats.filled + '</dd>' +
          '<dt>Posiciones sin persona</dt><dd>' + m.missingTitles.length + '</dd>' +
          '<dt>Personas en organigrama</dt><dd>' + m.stats.placedCount + '</dd>' +
          '<dt>Personas sin posición</dt><dd>' + m.stats.poolCount + '</dd>' +
          '<dt>Filas duplicadas omitidas</dt><dd>' + m.stats.duplicates + '</dd>' +
          '<dt>Nombres del PDF sin fila en el Excel</dt><dd>' + m.stats.pdfUnresolved + '</dd>' +
        '</dl>' +
        '<p class="muted small">Los nombres del PDF que no existen en el Excel no se muestran. Sus posiciones aparecen como “Por asignar”.</p>' +
      '</section>'
    ) : "";
    el.innerHTML =
      '<div class="grid-2">' +
        '<section class="card">' +
          '<div class="card-head"><h3>Cargar el Excel</h3></div>' +
          '<label class="drop" id="drop">' +
            '<input id="fileInput" type="file" accept=".xlsx,.xls" hidden>' +
            '<span class="drop-title">Arrastra el Excel aquí o haz clic</span>' +
            '<span class="muted small">Hoja “Main DB” (y “Open roles” si existe). Se usa solo en esta sesión.</span>' +
          '</label>' +
          (STATE.error ? '<p class="error">' + esc(STATE.error) + '</p>' : '') +
          '<p class="muted small">Para que cargue automáticamente, publica el archivo en la raíz del sitio como <code>roster.xlsx</code>. Los datos de personas no se guardan en el repositorio.</p>' +
        '</section>' +
        info +
      '</div>';
  }

  // ---------- drawer ----------
  function openPerson(key) {
    var m = STATE.model;
    var p = m.people.filter(function (x) { return x.key === key; })[0];
    if (!p) return;
    var d = $("#drawer");
    d.innerHTML = drawerPersonHTML(p);
    showDrawer();
  }

  function openNode(id) {
    var n = STATE.model.nodes[id];
    var d = $("#drawer");
    if (n.person) { d.innerHTML = drawerPersonHTML(n.person, n); }
    else {
      d.innerHTML = '<div class="drawer-head"><span class="badge big">' + esc(n.code || "") + '</span>' +
        '<div><h2>' + esc(n.title) + '</h2><p class="muted">Posición sin persona asignada</p></div></div>' +
        '<p class="muted">Esta posición aparece en el PDF, pero no hay una persona de esa posición en el Excel.</p>' +
        '<button class="btn ghost" data-close>Cerrar</button>';
    }
    showDrawer();
  }

  function drawerPersonHTML(p, node) {
    var m = STATE.model;
    var roles = p.roles.length ? '<ul class="roles">' + p.roles.map(function (r) {
      return '<li><span class="strong">' + esc(r.name) + '</span>' +
        '<span class="pill ' + (r.active ? "ok" : "off") + '">' + esc(r.status || "Sin estado") + '</span>' +
        (r.roleType ? '<em>' + esc(r.roleType) + '</em>' : '') +
        (r.evaluator ? '<em>Evaluador: ' + esc(r.evaluator) + '</em>' : '') + '</li>';
    }).join("") + '</ul>' : '<p class="muted">Sin roles de contribución registrados.</p>';
    var pos = p.positions.length ? p.positions.map(function (id) {
      return '<li>' + esc(m.nodes[id].title) + '</li>';
    }).join("") : '<li class="muted">No está en el organigrama del PDF</li>';
    return '<div class="drawer-head"><span class="avatar">' + esc(initials(p.name)) + '</span>' +
      '<div><h2>' + esc(p.name) + '</h2>' +
      '<span class="pill ' + (p.active ? "ok" : "off") + '">' + esc(p.status) + '</span> ' +
      '<span class="pill">' + (p.hasRole ? "Con rol" : "Banco") + '</span></div></div>' +
      '<dl class="defs">' +
        '<dt>SAP</dt><dd>' + esc(p.sap || "—") + '</dd>' +
        '<dt>Offering</dt><dd>' + esc(p.offering || "—") + '</dd>' +
        '<dt>MOL</dt><dd>' + esc(p.mol || "—") + '</dd>' +
        '<dt>Grupo MOL</dt><dd>' + esc(p.mog || "—") + '</dd>' +
        '<dt>TGL</dt><dd>' + esc(p.tgl || "—") + '</dd>' +
        '<dt>Grupo de talento</dt><dd>' + esc(p.talent || "—") + '</dd>' +
      '</dl>' +
      '<h4>Posiciones en el organigrama</h4><ul class="plain">' + pos + '</ul>' +
      '<h4>Roles de contribución</h4>' + roles +
      '<button class="btn ghost" data-close>Cerrar</button>';
  }

  function showDrawer() {
    $("#drawer").classList.add("open");
    $("#scrim").classList.add("open");
  }
  function closeDrawer() {
    $("#drawer").classList.remove("open");
    $("#scrim").classList.remove("open");
  }

  // ---------- navegación y eventos ----------
  function setView(name) {
    STATE.view = name;
    $$(".tab").forEach(function (b) { b.classList.toggle("active", b.getAttribute("data-view") === name); });
    $$(".view").forEach(function (v) { v.hidden = v.id !== "view-" + name; });
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function renderAll() {
    renderHero();
    renderResumen();
    renderTree();
    renderDirectory();
    renderPool();
    renderDatos();
    var hasData = !!STATE.model;
    $$(".tab[data-view]").forEach(function (b) {
      if (b.getAttribute("data-view") !== "datos") b.disabled = !hasData;
    });
    if (!hasData && STATE.view !== "datos") setView("datos");
  }

  function bind() {
    document.addEventListener("click", function (e) {
      var t = e.target;
      var tab = t.closest(".tab[data-view]");
      if (tab && !tab.disabled) { setView(tab.getAttribute("data-view")); return; }
      var go = t.closest("[data-go]");
      if (go) { setView(go.getAttribute("data-go")); return; }
      if (t.closest("[data-close]") || t.id === "scrim") { closeDrawer(); return; }
      var tg = t.closest("[data-toggle]");
      if (tg) {
        var id = Number(tg.getAttribute("data-toggle"));
        STATE.collapsed[id] = !STATE.collapsed[id];
        renderTree();
        return;
      }
      var tr = t.closest("[data-tree]");
      if (tr) { setAllCollapsed(tr.getAttribute("data-tree") === "collapse"); return; }
      var nd = t.closest(".node");
      if (nd && !t.closest(".toggle")) { openNode(Number(nd.getAttribute("data-node"))); return; }
      var pid = t.closest("[data-pid]");
      if (pid) { openPerson(pid.getAttribute("data-pid")); return; }
      if (t.id === "btnMore") { STATE.dirLimit += 150; renderDirectory(); return; }
      if (t.id === "btnCsv") { exportCSV(filteredPeople()); return; }
      if (t.id === "btnClear") { clearData(); return; }
    });

    document.addEventListener("input", function (e) {
      if (e.target.id === "dirSearch") {
        STATE.filters.q = e.target.value;
        STATE.dirLimit = 150;
        renderDirectory();
        var s = $("#dirSearch"); if (s) { s.focus(); s.setSelectionRange(s.value.length, s.value.length); }
      }
    });

    document.addEventListener("change", function (e) {
      var id = e.target.id;
      var f = STATE.filters;
      if (id === "fMol") f.mol = e.target.value;
      else if (id === "fSap") f.sap = e.target.value;
      else if (id === "fEstado") f.estado = e.target.value;
      else if (id === "fRol") f.rol = e.target.value;
      else if (id === "fileInput") { loadFile(e.target.files[0]); return; }
      else return;
      STATE.dirLimit = 150;
      renderDirectory();
    });

    var drop = null;
    document.addEventListener("dragover", function (e) {
      drop = e.target.closest && e.target.closest("#drop");
      if (drop) { e.preventDefault(); drop.classList.add("over"); }
    });
    document.addEventListener("dragleave", function (e) {
      if (e.target.closest && e.target.closest("#drop")) e.target.closest("#drop").classList.remove("over");
    });
    document.addEventListener("drop", function (e) {
      var d = e.target.closest && e.target.closest("#drop");
      if (!d) return;
      e.preventDefault();
      d.classList.remove("over");
      loadFile(e.dataTransfer.files[0]);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") closeDrawer();
    });
  }

  // ---------- arranque ----------
  function start() {
    bind();
    renderAll();
    tryLoadBundled();
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
