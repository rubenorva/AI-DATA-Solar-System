/* ==========================================================================
   AI&DATA Contribution Map - interface
   Requires: roster.js (Roster), data.js (ORG_STRUCTURE, ORG_ALIAS),
   solar.js (Solar) for the 3D view, XLSX to read Excel, THREE for the 3D view.
   Roster data lives only in memory for this session; it is never stored in the browser.
   ========================================================================== */
(function () {
  "use strict";

  var R = window.Roster;
  var STATE = {
    model: null,
    fileName: "",
    loadedAt: null,
    view: "summary",
    collapsed: {},
    filters: { q: "", mol: "", sap: "", status: "active", role: "all" },
    dirLimit: 150,
    error: "",
    solar: null,
    solarError: ""
  };

  var TONE_LABEL = {
    offering: "Offering", mol: "MOL", tgl: "TGL", kl: "KL", coord: "Coordinator",
    champion: "Champion", enabler: "Enabler", lead: "Leader", role: "Role"
  };

  // ---------- helpers ----------
  function esc(s) {
    return String(s === null || s === undefined ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  }
  function $(sel) { return document.querySelector(sel); }
  function $$(sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); }
  function pct(a, b) { return b ? Math.round((a / b) * 100) : 0; }
  function plural(n, word) { return n + " " + word + (n === 1 ? "" : "s"); }
  function uniq(arr) {
    var seen = {}; var out = [];
    arr.forEach(function (x) { if (x && !seen[x]) { seen[x] = true; out.push(x); } });
    return out.sort(function (a, b) { return a.localeCompare(b, "en"); });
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

  // Active-only view of the roster. Every KPI uses this.
  function activePeople(m) {
    return m.people.filter(function (p) { return p.active; });
  }

  // ---------- loading ----------
  function parseWorkbook(wb, fileName) {
    var mainName = wb.SheetNames.indexOf("Main DB") !== -1 ? "Main DB" : wb.SheetNames[0];
    var rowsOf = function (name) {
      var ws = wb.Sheets[name];
      return ws ? XLSX.utils.sheet_to_json(ws, { header: 1, defval: null, raw: true }) : [];
    };
    var roster = R.parseMainDb(rowsOf(mainName));
    var openRoles = R.parseOpenRoles(rowsOf("Open roles"));
    // Save the parsed roster (never the raw sheet, so no email or location) before buildModel mutates it.
    saveRoster({ fileName: fileName, loadedAt: new Date().toISOString(), people: roster.people,
      duplicates: roster.duplicates, openRoles: openRoles });
    applyRoster(roster, openRoles, fileName, new Date());
    toast("Loaded " + plural(activePeople(STATE.model).length, "active person") + ".");
  }

  function applyRoster(roster, openRoles, fileName, loadedAt) {
    STATE.model = R.buildModel({
      structure: window.ORG_STRUCTURE,
      alias: window.ORG_ALIAS,
      roster: roster,
      openRoles: openRoles
    });
    STATE.fileName = fileName;
    STATE.loadedAt = loadedAt;
    STATE.error = "";
    STATE.collapsed = {};
    destroySolar();
    renderAll();
  }

  // ---------- per-browser memory (localStorage; nothing is shared between viewers) ----------
  var STORE_KEY = "aidata-roster-v1";
  function saveRoster(snapshot) {
    try { localStorage.setItem(STORE_KEY, JSON.stringify(snapshot)); } catch (e) { /* storage blocked: keep in memory only */ }
  }
  function forgetRoster() {
    try { localStorage.removeItem(STORE_KEY); } catch (e) { /* ignore */ }
  }
  function restoreRoster() {
    try {
      var raw = localStorage.getItem(STORE_KEY);
      if (!raw) return false;
      var s = JSON.parse(raw);
      if (!s || !Array.isArray(s.people)) return false;
      applyRoster({ people: s.people, duplicates: s.duplicates || 0 }, s.openRoles || [], s.fileName || "saved roster", new Date(s.loadedAt));
      toast("Restored the roster saved in this browser.");
      return true;
    } catch (e) {
      return false;
    }
  }

  function loadFile(file) {
    if (!file) return;
    if (typeof XLSX === "undefined") {
      setError("The Excel library (XLSX) did not load. Check your internet connection.");
      return;
    }
    if (!/\.xlsx?$/i.test(file.name)) {
      setError("The file must be an .xlsx or .xls file.");
      return;
    }
    var reader = new FileReader();
    reader.onload = function (e) {
      try {
        parseWorkbook(XLSX.read(new Uint8Array(e.target.result), { type: "array" }), file.name);
      } catch (err) {
        setError(err.message || "Could not read the Excel file.");
      }
    };
    reader.readAsArrayBuffer(file);
  }

  // Loads roster.xlsx when it is published next to the app (optional).
  function tryLoadBundled() {
    if (typeof XLSX === "undefined" || !window.fetch) return;
    fetch("roster.xlsx", { cache: "no-store" }).then(function (r) {
      return r.ok ? r.arrayBuffer() : null;
    }).then(function (buf) {
      if (!buf) return;
      try {
        parseWorkbook(XLSX.read(new Uint8Array(buf), { type: "array" }), "roster.xlsx");
      } catch (err) {
        setError(err.message || "Could not read roster.xlsx.");
      }
    }).catch(function () { /* no bundled file: use the upload button */ });
  }

  function setError(msg) {
    STATE.error = msg;
    toast(msg);
    renderDatos();
  }

  function clearData() {
    destroySolar();
    forgetRoster();
    STATE.model = null;
    STATE.fileName = "";
    STATE.loadedAt = null;
    renderAll();
    toast("Data cleared from this screen and from this browser.");
  }

  // ---------- header ----------
  function renderHero() {
    var el = $("#heroStats");
    var m = STATE.model;
    if (!m) { el.innerHTML = '<span class="chip muted">No data loaded</span>'; return; }
    var act = activePeople(m);
    var withRole = act.filter(function (p) { return p.hasRole; }).length;
    var filled = m.nodes.filter(function (n) { return n.person && n.person.active; }).length;
    el.innerHTML =
      '<span class="chip"><b>' + act.length + '</b> active</span>' +
      '<span class="chip"><b>' + withRole + '</b> with role</span>' +
      '<span class="chip"><b>' + (act.length - withRole) + '</b> bench</span>' +
      '<span class="chip"><b>' + filled + '/' + m.stats.positions + '</b> positions filled</span>';
  }

  // ---------- summary (active people only) ----------
  function countBy(list, fn) {
    var out = {};
    list.forEach(function (x) {
      var k = fn(x) || "No data";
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

  function kpi(label, value, sub) {
    return '<div class="kpi"><span>' + esc(label) + '</span><b>' + esc(value) + '</b><em>' + esc(sub) + '</em></div>';
  }

  function renderSummary() {
    var el = $("#view-summary");
    var m = STATE.model;
    if (!m) { el.innerHTML = emptyState("Load the Excel file to see the summary."); return; }
    var act = activePeople(m);
    var withRole = act.filter(function (p) { return p.hasRole; }).length;
    var bench = act.length - withRole;
    var filled = m.nodes.filter(function (n) { return n.person && n.person.active; }).length;
    var activePool = m.pool.filter(function (p) { return p.active; }).length;
    var open = m.openRoles.filter(function (r) { return /open/i.test(r.status); });
    var openVac = open.reduce(function (s, r) { return s + (r.vacancies || 0); }, 0);

    el.innerHTML =
      '<div class="kpis">' +
        kpi("Active people", act.length, pct(act.length, m.people.length) + "% of the Excel roster") +
        kpi("With contribution role", withRole, pct(withRole, act.length) + "% of active people") +
        kpi("Bench (no role)", bench, pct(bench, act.length) + "% of active people") +
        kpi("Positions filled", filled + " / " + m.stats.positions, pct(filled, m.stats.positions) + "% of the org chart") +
        kpi("Open vacancies", openVac, plural(open.length, "open role")) +
        kpi("Active, not in org chart", activePool, "Shown under Not in org chart") +
      '</div>' +
      '<div class="grid-2">' +
        '<section class="card"><h3>Active people by MOL</h3><div class="bars">' +
          bars(countBy(act, function (p) { return p.mol; }), act.length) + '</div></section>' +
        '<section class="card"><h3>Active people by SAP grade</h3><div class="bars">' +
          bars(countBy(act, function (p) { return p.sap; }), act.length) + '</div></section>' +
      '</div>' +
      '<section class="card"><h3>Open roles</h3>' +
        (open.length ? '<ul class="open-list">' + open.map(function (r) {
          return '<li><span>' + esc(r.role) + '</span><b>' + plural(r.vacancies, "vacancy") +'</b></li>';
        }).join("") + '</ul>' : '<p class="muted">No open roles in the "Open roles" sheet.</p>') +
      '</section>';
  }

  function emptyState(msg) {
    return '<div class="empty"><div class="empty-mark">◎</div><p>' + esc(msg) + '</p>' +
      '<button class="btn primary" data-go="data">Load Excel</button></div>';
  }

  // ---------- org chart ----------
  // Branch colours match the 3D map: the Sun is gold, each MOL/enabler has its planet colour,
  // and everyone under a leader inherits that leader's colour.
  var TREE_ROOT_HUE = 0xFFB800;
  var PLANET_STYLES = (window.Solar && window.Solar.PLANET_STYLES) || [{ hue: 0x5C7BA6, kind: "rock" }];
  function hueCss(h) { return "#" + ("000000" + h.toString(16)).slice(-6); }
  function inkFor(h) {
    var r = (h >> 16) & 255, g = (h >> 8) & 255, b = h & 255;
    return (0.299 * r + 0.587 * g + 0.114 * b) > 150 ? "#04101f" : "#FFFFFF";
  }

  // Bubble size per body, following the 3D map: Sun > planets (by type) > moons > asteroids.
  var PLANET_BUBBLE = { jupiter: 48, neptune: 48, uranus: 48, ringed: 48, ringed2: 48, rock: 48 };   // equal size for all main planets
  function bubbleSize(depth, planetKind) {
    if (depth === 0) return 68;
    if (depth === 1) return PLANET_BUBBLE[planetKind] || 40;
    if (depth === 2) return 28;
    if (depth === 3) return 18;
    return 12;
  }

  function nodeHTML(n, hue, planetKind) {
    var person = n.person;
    var who = person
      ? '<button class="node-person">' + esc(person.name) + '</button>' +
        '<span class="pill ' + (person.active ? "ok" : "off") + '">' + esc(person.status) + '</span>'
      : '<span class="node-vacant">Unassigned</span>';
    var size = bubbleSize(n.depth, planetKind);
    var style = ' style="--size:' + size + 'px' +
      (hue === null || hue === undefined ? "" : ';--hue:' + hueCss(hue) + ';--ink:' + inkFor(hue)) + '"';
    var planetAttr = planetKind && n.depth === 1 ? ' data-planet="' + planetKind + '"' : '';
    var tip = (person ? person.name : "Unassigned") + " · " + n.title;
    var depthCls = " depth-" + Math.min(n.depth, 4);
    return '<div class="node bubble tone-' + esc(n.tone) + depthCls + (person ? "" : " vacant") + '" data-node="' + n.id + '"' + style + planetAttr +
      ' title="' + esc(tip) + '">' +
      '<span class="badge orb">' + (n.depth <= 1 ? esc(n.code || initials(n.title)) : "") + '</span>' +
      '<div class="node-body"><div class="node-title">' + esc(n.title) + '</div>' +
      '<div class="node-who">' + who + '</div></div>' +
      (n.childIds.length ? '<button class="toggle" data-toggle="' + n.id + '" aria-label="Expand or collapse">' +
        (STATE.collapsed[n.id] ? "+" : "–") + ' ' + n.childIds.length + '</button>' : '') +
      '</div>';
  }

  function treeHTML(id, hue, planetKind) {
    var n = STATE.model.nodes[id];
    var html = '<li>' + nodeHTML(n, hue, planetKind);
    if (n.childIds.length && !STATE.collapsed[id]) {
      html += '<ul>' + n.childIds.map(function (cid, i) {
        // Under the Sun each MOL/enabler gets its planet colour and body type; deeper levels inherit the colour.
        if (id === 0) {
          var st = PLANET_STYLES[i % PLANET_STYLES.length];
          return treeHTML(cid, st.hue, st.kind);
        }
        return treeHTML(cid, hue, null);
      }).join("") + '</ul>';
    }
    return html + '</li>';
  }

  // Body colour and planet type of any node, as in the 3D map (planets under the Sun, then inherited).
  function styleOf(id) {
    var m = STATE.model, n = m.nodes[id];
    if (n.depth === 0) return { hue: TREE_ROOT_HUE, kind: null };
    var anc = id;
    while (m.nodes[anc].depth > 1) anc = m.nodes[anc].parent;
    var st = PLANET_STYLES[m.nodes[0].childIds.indexOf(anc) % PLANET_STYLES.length];
    return { hue: st.hue, kind: st.kind };
  }

  // ---------- orbit view: an expanding constellation around the focused person ----------
  // Opened branches stay where they are. Each person's reports orbit around them and sway gently.
  // Everything (growth, sway, camera, zoom) is driven by one requestAnimationFrame loop.
  var ORB = null;              // state for the loaded model; rebuilt when the model changes
  var ORB_GROW_TAU = 0.22;     // seconds: how fast new bodies grow out of their parent
  var ORB_SWAY = 0.1;          // radians: how far a ring sways around its base angle
  var ORB_GAP = 18;            // px: clear space kept between bubbles
  var ORB_WEDGE = 0.6;         // radians: side facing the parent that stays free

  function orbitState() {
    var m = STATE.model;
    if (!ORB || ORB.model !== m) {
      ORB = { model: m, expanded: {}, focus: 0, ring: {}, dir: {}, spin: {}, grow: { 0: 1 },
        items: {}, rings: {}, cam: { x: 0, y: 0 }, zoom: 1, raf: 0, last: 0, t: 0 };
      ORB.expanded[0] = true;
      orbitRing(0);
    }
    return ORB;
  }

  // Resting position of a body (no sway, fully grown). Used to find free space for new rings.
  function restPos(id) {
    if (id === 0) return { x: 0, y: 0 };
    var p = STATE.model.nodes[id].parent, pp = restPos(p);
    var R = ORB.ring[p] || 0, a = ORB.dir[id] || 0;
    return { x: pp.x + R * Math.cos(a), y: pp.y + R * Math.sin(a) };
  }

  // Footprint of a body on screen: its bubble, plus its name/role label under it when the label is shown.
  var ORB_LABEL_H = 34, ORB_LABEL_GAP = 6;
  function orbitLabelW(id) {
    var n = STATE.model.nodes[id];
    var nameLen = (n.person ? n.person.name : "Unassigned").length;
    return Math.min(200, Math.max(100, Math.round(Math.max(nameLen * 7.4, n.title.length * 6.4))));
  }
  function orbitFoot(x, y, s, w) {
    var f = { cx: x, cy: y, r: s / 2, rect: null };
    if (w) f.rect = { x0: x - w / 2, x1: x + w / 2, y0: y + s / 2 + ORB_LABEL_GAP, y1: y + s / 2 + ORB_LABEL_GAP + ORB_LABEL_H };
    return f;
  }
  // True when two footprints come closer than the gap (circle/circle, circle/rect, rect/rect).
  function orbitHit(a, b, gap) {
    function cc(p, q) { var dx = p.cx - q.cx, dy = p.cy - q.cy; return Math.sqrt(dx * dx + dy * dy) < p.r + q.r + gap; }
    function cr(c, rc) {
      var nx = Math.max(rc.x0 - gap, Math.min(c.cx, rc.x1 + gap)), ny = Math.max(rc.y0 - gap, Math.min(c.cy, rc.y1 + gap));
      var dx = c.cx - nx, dy = c.cy - ny;
      return Math.sqrt(dx * dx + dy * dy) < c.r;
    }
    function rr(p, q) { return p.x0 < q.x1 + gap && q.x0 < p.x1 + gap && p.y0 < q.y1 + gap && q.y0 < p.y1 + gap; }
    if (cc(a, b)) return true;
    if (a.rect && cr(b, a.rect)) return true;
    if (b.rect && cr(a, b.rect)) return true;
    if (a.rect && b.rect && rr(a.rect, b.rect)) return true;
    return false;
  }

  // Try to place every direct report on a ring of radius R around (cx, cy) with no overlap, bubbles or labels:
  // not on top of any visible footprint, not on top of each other, and not on the side facing the parent.
  // fpOf(i, x, y) gives the footprint of the i-th report at (x, y). Returns the angles, or null when this radius does not fit.
  function orbitFit(cx, cy, R, cnt, fpOf, obstacles, wedge, step) {
    for (var trial = 0; trial < 8; trial++) {
      var th0 = trial * step / 8, angles = [], placed = obstacles.slice();
      for (var k = 0; k < Math.ceil(2 * Math.PI / step) + 1 && angles.length < cnt; k++) {
        var th = th0 + k * step;
        if (wedge !== null) {
          var d = Math.abs(Math.atan2(Math.sin(th - wedge), Math.cos(th - wedge)));
          if (d < ORB_WEDGE) continue;
        }
        var fp = fpOf(angles.length, cx + R * Math.cos(th), cy + R * Math.sin(th)), ok = true;
        for (var j = 0; j < placed.length; j++) {
          if (orbitHit(fp, placed[j], ORB_GAP)) { ok = false; break; }
        }
        if (ok) { angles.push(th); placed.push(fp); }
      }
      if (angles.length === cnt) return angles;
    }
    return null;
  }

  // Lay out the rings of direct reports around node id. The root uses a full circle;
  // other people face outward, away from their own parent. The ring grows outward until it fits.
  function orbitRing(id) {
    if (ORB.ring[id] !== undefined) return;
    var m = STATE.model, kids = m.nodes[id].childIds, cnt = kids.length;
    if (!cnt) return;
    var maxS = 0, maxW = 0;
    kids.forEach(function (c) {
      var s = bubbleSize(m.nodes[c].depth, styleOf(c).kind); if (s > maxS) maxS = s;
      var w = orbitLabelW(c); if (w > maxW) maxW = w;
    });
    var R0 = Math.max(130, Math.ceil(cnt * (maxS + 36) / (2 * Math.PI)));
    var c0 = restPos(id), wedge = null;
    if (id !== 0) {
      var pp = restPos(m.nodes[id].parent);
      wedge = Math.atan2(pp.y - c0.y, pp.x - c0.x);
    }
    var memo = {}, obstacles = [];
    for (var b = 0; b < m.nodes.length; b++) {
      if (!orbitVisible(b, memo)) continue;
      var rb = restPos(b);
      obstacles.push(orbitFoot(rb.x, rb.y, bubbleSize(m.nodes[b].depth, styleOf(b).kind), orbitLabelW(b)));
    }
    var fpOf = function (i, x, y) { var c = kids[i]; return orbitFoot(x, y, bubbleSize(m.nodes[c].depth, styleOf(c).kind), orbitLabelW(c)); };
    var step = function (R) { return 2 * Math.asin(Math.min(1, (maxS + maxW / 2 + ORB_GAP + 1) / (2 * R))); };
    var fit = null, R = R0;
    for (var rr = R0; rr <= R0 + 900 && !fit; rr += 16) {
      fit = orbitFit(c0.x, c0.y, rr, cnt, fpOf, obstacles, wedge, step(rr));
      if (fit) R = rr;
    }
    if (!fit) {   // nowhere free: fall back to an even ring so the view still works
      fit = [];
      for (var i = 0; i < cnt; i++) fit.push((wedge === null ? -Math.PI / 2 : wedge + ORB_WEDGE) + (wedge === null ? 2 : 2 * Math.PI - 2 * ORB_WEDGE) * (i + 0.5) / cnt);
    }
    ORB.ring[id] = R;
    ORB.spin[id] = { w: 0.16 + Math.random() * 0.12, ph: Math.random() * Math.PI * 2 };
    kids.forEach(function (c, i) { ORB.dir[c] = fit[i]; });
  }

  // Current world position of a body: its parent's position plus its own orbit offset.
  function orbitPos(id) {
    if (id === 0) return { x: 0, y: 0 };
    var p = STATE.model.nodes[id].parent, pp = orbitPos(p);
    var R = ORB.ring[p] || 0, g = ORB.grow[id] || 0, sp = ORB.spin[p] || { w: 0, ph: 0 };
    var a = (ORB.dir[id] || 0) + ORB_SWAY * Math.sin(ORB.t * sp.w + sp.ph);
    return { x: pp.x + R * g * Math.cos(a), y: pp.y + R * g * Math.sin(a) };
  }

  // A body is shown when its parent is open and that parent is shown too.
  function orbitVisible(id, memo) {
    if (id === 0) return true;
    if (memo[id] !== undefined) return memo[id];
    var p = STATE.model.nodes[id].parent;
    return (memo[id] = !!(ORB.expanded[p] && orbitVisible(p, memo)));
  }

  function orbitExpand(id) {
    if (!STATE.model.nodes[id].childIds.length || ORB.expanded[id]) return;
    ORB.expanded[id] = true;
    orbitRing(id);
  }

  function orbitBarHTML() {
    var m = STATE.model, f = m.nodes[ORB.focus];
    var back = f.parent !== null && f.parent !== undefined
      ? '<button class="btn ghost" data-orbit-id="' + f.parent + '">← Back to ' + esc(m.nodes[f.parent].title) + '</button>' : '';
    return back +
      '<span class="orbit-now"><b>' + esc(f.person ? f.person.name : "Unassigned") + '</b> · ' + esc(f.title) + '</span>' +
      '<span class="spacer"></span>' +
      '<div class="orbit-find"><input class="input" id="orbitFind" type="search" placeholder="Find a person…" autocomplete="off" aria-label="Find a person">' +
        '<div class="orbit-results" id="orbitResults" hidden></div></div>' +
      '<button class="btn ghost" data-orbit-open="' + ORB.focus + '">Open profile</button>' +
      '<button class="btn ghost" data-orbit-reset="1">Reset</button>';
  }

  // Search: people with a seat on the map. Picking one opens every branch above them and centres them.
  function orbitSearch(q) {
    q = String(q || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().trim();
    if (!q) return [];
    return STATE.model.people.filter(function (p) {
      return p.positions && p.positions.length &&
        (p.name + " " + p.primaryRole).normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().indexOf(q) !== -1;
    }).slice(0, 8).map(function (p) { return { name: p.name, title: STATE.model.nodes[p.positions[0]].title, id: p.positions[0] }; });
  }

  function orbitSearchInput(q) {
    var box = $("#orbitResults");
    if (!box) return;
    var hits = orbitSearch(q);
    box.hidden = !hits.length;
    box.innerHTML = hits.map(function (h) {
      return '<button class="orbit-result" data-orbit-find="' + h.id + '"><b>' + esc(h.name) + '</b><span class="muted"> · ' + esc(h.title) + '</span></button>';
    }).join("");
  }

  function orbitReveal(id) {
    var o = orbitState(), m = STATE.model, chain = [];
    for (var a = m.nodes[id].parent; a !== null && a !== undefined; a = m.nodes[a].parent) chain.unshift(a);
    chain.forEach(function (x) { if (m.nodes[x].childIds.length) { o.expanded[x] = true; orbitRing(x); } });
    o.focus = id;
    orbitExpand(id);
    orbitRefreshBar();
    var input = $("#orbitFind");
    if (input) input.value = "";
  }

  function orbitRefreshBar() {
    var bar = $("#orbitBar");
    if (bar) bar.innerHTML = orbitBarHTML();
  }

  // Click: a person who is not in the centre moves to the centre and opens their reports.
  // A click on the person already in the centre opens their profile.
  // Click a person who is not in the centre: they move to the centre and open.
  // Click the person in the centre again: their branch closes (or opens, if it was closed).
  // A person with no reports opens their profile instead.
  function orbitClick(id) {
    var o = orbitState();
    if (id === o.focus) {
      if (!STATE.model.nodes[id].childIds.length) { openNode(id); return; }
      if (o.expanded[id]) delete o.expanded[id]; else orbitExpand(id);
      orbitRefreshBar();
      return;
    }
    o.focus = id;
    orbitExpand(id);
    orbitRefreshBar();
  }

  function orbitReset() {
    var o = orbitState();
    o.expanded = { 0: true };
    o.ring = {}; o.dir = {}; o.spin = {};
    o.focus = 0;
    orbitRing(0);
    orbitRefreshBar();
  }

  function orbitMakeItem(id) {
    var o = ORB, m = STATE.model, n = m.nodes[id], st = styleOf(id), s = bubbleSize(n.depth, st.kind);
    var el = document.createElement("div");
    el.className = "node bubble orbit-item depth-" + Math.min(n.depth, 4) + " tone-" + n.tone + (n.person ? "" : " vacant");
    el.setAttribute("data-orbit-id", id);
    el.setAttribute("title", (n.person ? n.person.name : "Unassigned") + " · " + n.title);
    if (st.kind && n.depth === 1) el.setAttribute("data-planet", st.kind);
    el.style.position = "absolute";
    el.style.left = "0px"; el.style.top = "0px";
    el.style.width = s + "px"; el.style.height = s + "px";
    el.style.setProperty("--size", s + "px");
    el.style.setProperty("--hue", hueCss(st.hue));
    el.style.setProperty("--ink", inkFor(st.hue));
    var lw = orbitLabelW(id);
    el.innerHTML = '<span class="badge orb">' + (n.depth <= 1 ? esc(n.code || initials(n.title)) : "") + '</span>' +
      '<span class="orbit-label"' + (lw ? ' style="width:' + lw + 'px"' : ' hidden') + '>' + esc(n.person ? n.person.name : "Unassigned") + '<br><span class="muted">' + esc(n.title) + '</span></span>' +
      (n.childIds.length ? '<span class="orbit-count">+' + n.childIds.length + '</span>' : '');
    o.items[id] = el;
    $("#orbitStage").appendChild(el);
    return el;
  }

  function orbitMakeRing(id) {
    var el = document.createElement("div");
    el.className = "orbit-ring";
    el.style.position = "absolute";
    el.style.left = "0px"; el.style.top = "0px";
    $("#orbitStage").insertBefore(el, $("#orbitStage").firstChild);
    ORB.rings[id] = el;
    return el;
  }

  function orbitFrame(now) {
    var o = ORB;
    if (!o) return;
    var stage = $("#orbitStage"), view = $("#orbitView");
    if (!stage || !stage.isConnected) { o.raf = 0; return; }
    o.raf = requestAnimationFrame(orbitFrame);
    if (!view || view.offsetParent === null) { o.last = 0; return; }   // hidden tab: keep the loop, skip work

    var dt = o.last ? Math.min(0.05, (now - o.last) / 1000) : 0;
    o.last = now; o.t += dt;
    var m = STATE.model, memo = {}, k;

    // Growth: visible bodies grow to full size; hidden ones shrink back into their parent and are removed.
    for (var id = 0; id < m.nodes.length; id++) {
      var vis = orbitVisible(id, memo);
      var target = vis ? 1 : 0, g = o.grow[id] || 0;
      if (g !== target) {
        g += (target - g) * (1 - Math.exp(-dt / ORB_GROW_TAU));
        if (Math.abs(target - g) < 0.002) g = target;
        o.grow[id] = g;
      }
      if (!vis && g === 0) {
        if (o.items[id]) { o.items[id].remove(); delete o.items[id]; }
      }
    }
    // Rings: one per open person, centred on them.
    Object.keys(o.rings).forEach(function (rid) {
      if (!o.expanded[rid] || !orbitVisible(Number(rid), memo)) { o.rings[rid].remove(); delete o.rings[rid]; }
    });
    Object.keys(o.expanded).forEach(function (eid) {
      if (!o.expanded[eid] || !o.ring[eid]) return;
      if (!o.rings[eid]) orbitMakeRing(eid);
      var c = orbitPos(Number(eid)), R = o.ring[eid], el = o.rings[eid];
      el.style.width = (2 * R) + "px"; el.style.height = (2 * R) + "px";
      el.style.transform = "translate(" + (c.x - R) + "px," + (c.y - R) + "px)";
      el.style.opacity = String(o.grow[eid] || 0);
    });
    // Bodies: position and grow each visible or shrinking one.
    for (var bid = 0; bid < m.nodes.length; bid++) {
      var gg = o.grow[bid] || 0;
      if (gg <= 0) continue;
      var el2 = o.items[bid] || orbitMakeItem(bid);
      var s = bubbleSize(m.nodes[bid].depth, styleOf(bid).kind);
      var p = orbitPos(bid);
      el2.style.transform = "translate(" + (p.x - s / 2) + "px," + (p.y - s / 2) + "px) scale(" + gg + ")";
      el2.style.opacity = String(Math.min(1, gg * 1.4));
      el2.classList.toggle("focused", bid === o.focus);
    }

    // Camera: glide towards the focused person, and zoom out as their branch grows.
    var fp = orbitPos(o.focus);
    k = 1 - Math.exp(-dt * 4);
    o.cam.x += (fp.x - o.cam.x) * k;
    o.cam.y += (fp.y - o.cam.y) * k;
    var reach = o.expanded[o.focus] && o.ring[o.focus] ? o.ring[o.focus] : 0;
    var extent = reach + 170;   // ring radius plus room for a bubble and its name on each side
    var minDim = Math.min(view.clientWidth, view.clientHeight) || 560;
    var zt = Math.max(0.4, Math.min(1, minDim / (2 * extent)));
    o.zoom += (zt - o.zoom) * k;
    stage.style.transform = "scale(" + o.zoom.toFixed(4) + ") translate(" + (-o.cam.x).toFixed(2) + "px," + (-o.cam.y).toFixed(2) + "px)";
  }

  function orbitStart() {
    var o = orbitState();
    if (!o.raf) { o.last = 0; o.raf = requestAnimationFrame(orbitFrame); }
  }

  function renderTree() {
    var el = $("#view-org");
    var m = STATE.model;
    if (!m) { el.innerHTML = emptyState("Load the Excel file to see the org chart."); return; }
    var orbit = !!STATE.orbitMode;
    if (orbit) {
      var o = orbitState();
      o.items = {}; o.rings = {};   // the shell below is new: bodies are recreated by the loop
    }
    el.innerHTML =
      '<div class="toolbar">' +
        (orbit ? '' :
          '<button class="btn ghost" data-tree="expand">Expand all</button>' +
          '<button class="btn ghost" data-tree="collapse">Collapse all</button>') +
        '<button class="btn ghost" data-tree="mode-' + (orbit ? "tree" : "orbit") + '">' + (orbit ? "Tree view" : "Orbit view") + '</button>' +
        '<span class="spacer"></span>' +
        '<span class="muted small">Positions from the PDF · names from the Excel · colours match the 3D map</span>' +
      '</div>' +
      (orbit
        ? '<div class="orbit-bar" id="orbitBar">' + orbitBarHTML() + '</div>' +
          '<div class="orbit-view tree" id="orbitView"><div class="orbit-stage" id="orbitStage"></div></div>'
        : '<div class="tree-scroll"><ul class="tree root">' + treeHTML(0, TREE_ROOT_HUE) + '</ul></div>');
    if (orbit) orbitStart();
    // Entering the tree view: once it is on screen, bring the Sun (left, vertically centred) into view.
    if (!orbit && STATE.lastOrgMode !== "tree") orgCenterOnSun();
    STATE.lastOrgMode = orbit ? "orbit" : "tree";
  }

  function setAllCollapsed(value) {
    STATE.collapsed = {};
    if (value) STATE.model.nodes.forEach(function (n) { if (n.childIds.length && n.id !== 0) STATE.collapsed[n.id] = true; });
    renderTree();
  }

  // ---------- directory ----------
  function filteredPeople() {
    var f = STATE.filters;
    var q = R.normName(f.q);
    return STATE.model.people.filter(function (p) {
      if (f.status === "active" && !p.active) return false;
      if (f.status === "inactive" && p.active) return false;
      if (f.role === "with" && !p.hasRole) return false;
      if (f.role === "bench" && p.hasRole) return false;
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

  function options(values, current, allLabel) {
    return '<option value="">' + esc(allLabel) + '</option>' + values.map(function (v) {
      return '<option value="' + esc(v) + '"' + (v === current ? " selected" : "") + '>' + esc(v) + '</option>';
    }).join("");
  }

  function renderDirectory() {
    var el = $("#view-directory");
    var m = STATE.model;
    if (!m) { el.innerHTML = emptyState("Load the Excel file to browse people."); return; }
    var f = STATE.filters;
    var list = filteredPeople();
    var shown = list.slice(0, STATE.dirLimit);
    var mols = uniq(m.people.map(function (p) { return p.mol; }));
    var saps = uniq(m.people.map(function (p) { return p.sap; }));

    el.innerHTML =
      '<div class="toolbar wrap">' +
        '<input id="dirSearch" class="input grow" type="search" placeholder="Search name, role, SAP or group" value="' + esc(f.q) + '">' +
        '<select id="fMol" class="input">' + options(mols, f.mol, "All MOLs") + '</select>' +
        '<select id="fSap" class="input">' + options(saps, f.sap, "All SAP grades") + '</select>' +
        '<select id="fStatus" class="input">' +
          '<option value="active"' + (f.status === "active" ? " selected" : "") + '>Active only</option>' +
          '<option value="inactive"' + (f.status === "inactive" ? " selected" : "") + '>Inactive only</option>' +
          '<option value="all"' + (f.status === "all" ? " selected" : "") + '>All statuses</option>' +
        '</select>' +
        '<select id="fRole" class="input">' +
          '<option value="all"' + (f.role === "all" ? " selected" : "") + '>With and without role</option>' +
          '<option value="with"' + (f.role === "with" ? " selected" : "") + '>With role</option>' +
          '<option value="bench"' + (f.role === "bench" ? " selected" : "") + '>Bench</option>' +
        '</select>' +
        '<button class="btn ghost" id="btnCsv">Export CSV</button>' +
      '</div>' +
      '<p class="muted small">' + plural(list.length, "result") + '</p>' +
      '<div class="table-wrap"><table class="table"><thead><tr>' +
        '<th>Name</th><th>SAP</th><th>MOL</th><th>Talent group</th><th>Primary role</th><th>Status</th>' +
      '</tr></thead><tbody>' +
      shown.map(function (p) {
        return '<tr data-pid="' + esc(p.key) + '"><td class="strong">' + esc(p.name) + '</td>' +
          '<td>' + esc(p.sap) + '</td><td>' + esc(p.mol) + '</td><td>' + esc(p.talent) + '</td>' +
          '<td>' + esc(p.primaryRole) + '</td>' +
          '<td><span class="pill ' + (p.active ? "ok" : "off") + '">' + esc(p.status) + '</span></td></tr>';
      }).join("") +
      '</tbody></table></div>' +
      (list.length > shown.length ? '<div class="center"><button class="btn ghost" id="btnMore">Show more (' + (list.length - shown.length) + ' left)</button></div>' : '');
  }

  function csvEscape(v) {
    var s = String(v === null || v === undefined ? "" : v);
    return /[",\n;]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
  }

  function exportCSV(list) {
    var head = ["Name", "Status", "Has role", "SAP", "MOL", "MOL group", "TGL", "Talent group", "Primary role", "Org chart positions"];
    var m = STATE.model;
    var lines = [head.map(csvEscape).join(",")];
    list.forEach(function (p) {
      var pos = p.positions.map(function (id) { return m.nodes[id].title; }).join(" | ");
      lines.push([p.name, p.status, p.hasRole ? "Yes" : "No", p.sap, p.mol, p.mog, p.tgl, p.talent, p.primaryRole, pos]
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

  // ---------- not in org chart ----------
  function renderPool() {
    var el = $("#view-pool");
    var m = STATE.model;
    if (!m) { el.innerHTML = emptyState("Load the Excel file to see people who are not in the org chart."); return; }
    var groups = {};
    m.pool.forEach(function (p) {
      var k = p.mol || "No MOL";
      (groups[k] = groups[k] || []).push(p);
    });
    var keys = Object.keys(groups).sort(function (a, b) { return groups[b].length - groups[a].length; });
    el.innerHTML =
      '<p class="lede">People in the Excel roster who do not appear in the PDF org chart. Shown as they are in the Excel.</p>' +
      (keys.length ? keys.map(function (k) {
        return '<section class="card"><div class="card-head"><h3>' + esc(k) + '</h3><span class="pill">' + groups[k].length + '</span></div>' +
          '<div class="chips">' + groups[k].map(function (p) {
            return '<button class="chip-btn ' + (p.active ? "" : "inactive") + '" data-pid="' + esc(p.key) + '">' + esc(p.name) +
              (p.sap ? ' <em>' + esc(p.sap) + '</em>' : '') + '</button>';
          }).join("") + '</div></section>';
      }).join("") : '<div class="empty"><p>Everyone in the Excel roster is in the org chart.</p></div>');
  }

  // ---------- data ----------
  function renderDatos() {
    var el = $("#view-data");
    var m = STATE.model;
    var info = m ? (
      '<section class="card"><div class="card-head"><h3>Loaded data</h3>' +
        '<button class="btn ghost small" id="btnClear">Clear from screen</button></div>' +
        '<dl class="defs">' +
          '<dt>File</dt><dd>' + esc(STATE.fileName) + '</dd>' +
          '<dt>Loaded</dt><dd>' + esc(STATE.loadedAt ? STATE.loadedAt.toLocaleString("en-US") : "") + '</dd>' +
          '<dt>People in Excel</dt><dd>' + m.stats.rosterCount + ' (' + activePeople(m).length + ' active)</dd>' +
          '<dt>Org chart positions</dt><dd>' + m.stats.positions + '</dd>' +
          '<dt>Positions filled</dt><dd>' + m.stats.filled + '</dd>' +
          '<dt>Positions unassigned</dt><dd>' + m.missingTitles.length + '</dd>' +
          '<dt>People in org chart</dt><dd>' + m.stats.placedCount + '</dd>' +
          '<dt>People not in org chart</dt><dd>' + m.stats.poolCount + '</dd>' +
          '<dt>Duplicate rows skipped</dt><dd>' + m.stats.duplicates + '</dd>' +
          '<dt>PDF names missing from Excel</dt><dd>' + m.stats.pdfUnresolved + '</dd>' +
        '</dl>' +
        '<p class="muted small">PDF names that are not in the Excel are never shown. Their positions appear as "Unassigned".</p>' +
      '</section>'
    ) : "";
    el.innerHTML =
      '<div class="grid-2">' +
        '<section class="card">' +
          '<div class="card-head"><h3>Load the Excel file</h3></div>' +
          '<label class="drop" id="drop">' +
            '<input id="fileInput" type="file" accept=".xlsx,.xls" hidden>' +
            '<span class="drop-title">Drop the Excel file here, or click to choose</span>' +
            '<span class="muted small">Uses the "Main DB" sheet (and "Open roles" if present). Stays in this session only.</span>' +
          '</label>' +
          (STATE.error ? '<p class="error">' + esc(STATE.error) + '</p>' : '') +
          '<p class="muted small">To load it automatically, publish the file at the site root as <code>roster.xlsx</code>. Personal data is never committed to the repository.</p>' +
        '</section>' +
        info +
      '</div>';
  }

  // ---------- drawer ----------
  function showDrawer() {
    $("#drawer").classList.add("open");
    $("#scrim").classList.add("open");
  }
  function closeDrawer() {
    $("#drawer").classList.remove("open");
    $("#scrim").classList.remove("open");
  }

  function openPerson(key) {
    var p = STATE.model.people.filter(function (x) { return x.key === key; })[0];
    if (!p) return;
    $("#drawer").innerHTML = personDrawerHTML(p);
    showDrawer();
  }

  function openNode(id) {
    var n = STATE.model.nodes[id];
    var d = $("#drawer");
    if (n.person) {
      d.innerHTML = personDrawerHTML(n.person);
    } else {
      d.innerHTML = '<div class="drawer-head"><span class="badge big">' + esc(n.code || "") + '</span>' +
        '<div><h2>' + esc(n.title) + '</h2><p class="muted">Unassigned position</p></div></div>' +
        '<p class="muted">This position is in the PDF org chart, but no matching person is in the Excel.</p>' +
        '<button class="btn ghost" data-close>Close</button>';
    }
    showDrawer();
  }

  function personDrawerHTML(p) {
    var m = STATE.model;
    var roles = p.roles.length ? '<ul class="roles">' + p.roles.map(function (r) {
      return '<li><span class="strong">' + esc(r.name) + '</span>' +
        '<span class="pill ' + (r.active ? "ok" : "off") + '">' + esc(r.status || "No status") + '</span>' +
        (r.roleType ? '<em>' + esc(r.roleType) + '</em>' : '') +
        (r.evaluator ? '<em>Evaluator: ' + esc(r.evaluator) + '</em>' : '') + '</li>';
    }).join("") + '</ul>' : '<p class="muted">No contribution roles recorded.</p>';
    var pos = p.positions.length ? p.positions.map(function (id) {
      return '<li>' + esc(m.nodes[id].title) + '</li>';
    }).join("") : '<li class="muted">Not in the PDF org chart</li>';
    return '<div class="drawer-head"><span class="avatar">' + esc(initials(p.name)) + '</span>' +
      '<div><h2>' + esc(p.name) + '</h2>' +
      '<span class="pill ' + (p.active ? "ok" : "off") + '">' + esc(p.status) + '</span> ' +
      '<span class="pill">' + (p.hasRole ? "With role" : "Bench") + '</span></div></div>' +
      '<dl class="defs">' +
        '<dt>SAP</dt><dd>' + esc(p.sap || "—") + '</dd>' +
        '<dt>Offering</dt><dd>' + esc(p.offering || "—") + '</dd>' +
        '<dt>MOL</dt><dd>' + esc(p.mol || "—") + '</dd>' +
        '<dt>MOL group</dt><dd>' + esc(p.mog || "—") + '</dd>' +
        '<dt>TGL</dt><dd>' + esc(p.tgl || "—") + '</dd>' +
        '<dt>Talent group</dt><dd>' + esc(p.talent || "—") + '</dd>' +
      '</dl>' +
      '<h4>Org chart positions</h4><ul class="plain">' + pos + '</ul>' +
      '<h4>Contribution roles</h4>' + roles +
      '<button class="btn ghost" data-close>Close</button>';
  }

  // ---------- 3D solar system ----------
  // ---------- guided tour of the 3D map: one room (main planet) at a time, like a museum visit ----------
  var TOUR = { ids: [], i: 0, timer: 0 };
  var TOUR_SECONDS = 12;

  // Active people under a node, counted once each.
  function branchPeople(id) {
    var m = STATE.model, seen = {}, count = 0;
    (function walk(x) {
      var n = m.nodes[x];
      if (n.person && n.person.active && !seen[n.person.key]) { seen[n.person.key] = true; count++; }
      n.childIds.forEach(walk);
    })(id);
    return count;
  }

  function tourShow() {
    var box = $("#solarPlaque");
    if (!box || !STATE.model) return;
    var id = TOUR.ids[TOUR.i], n = STATE.model.nodes[id], total = TOUR.ids.length;
    box.hidden = false;
    box.innerHTML =
      '<p class="plaque-kicker">Room ' + (TOUR.i + 1) + ' of ' + total + '</p>' +
      '<h3 class="plaque-title">' + esc(n.title) + '</h3>' +
      '<p class="plaque-name">' + esc(n.person ? n.person.name : "Unassigned") + '</p>' +
      '<p class="plaque-note">' + plural(branchPeople(id), "active person") + ' in this branch.</p>' +
      '<div class="plaque-nav">' +
        '<button class="btn ghost small" data-tour="prev">← Previous</button>' +
        '<button class="btn ghost small" data-tour="exit">Close tour</button>' +
        '<button class="btn ghost small" data-tour="next">Next →</button>' +
      '</div>';
    if (STATE.solar) STATE.solar.focus({ type: "node", id: id });
  }

  function tourStep(dir) {
    if (!TOUR.ids.length) return;
    TOUR.i = (TOUR.i + dir + TOUR.ids.length) % TOUR.ids.length;
    tourShow();
    clearInterval(TOUR.timer);
    TOUR.timer = setInterval(function () { tourStep(1); }, TOUR_SECONDS * 1000);
  }

  function tourStart() {
    if (!STATE.model) return;
    if (!ensureSolarReady()) return;
    TOUR.ids = STATE.model.nodes[0].childIds.slice();
    if (!TOUR.ids.length) return;
    TOUR.i = 0;
    tourShow();
    clearInterval(TOUR.timer);
    TOUR.timer = setInterval(function () { tourStep(1); }, TOUR_SECONDS * 1000);
  }

  function tourStop() {
    clearInterval(TOUR.timer);
    TOUR.timer = 0;
    var box = $("#solarPlaque");
    if (box) { box.hidden = true; box.innerHTML = ""; }
  }

  // The tour needs the 3D view running, so open it first if needed.
  function ensureSolarReady() {
    if (!STATE.solar) { setView("solar"); }
    return !!STATE.solar;
  }

  function ensureSolar() {
    var holder = $("#solarStage");
    if (!STATE.model || !window.THREE || !window.Solar) {
      STATE.solarError = !window.THREE
        ? "The 3D library (Three.js) did not load. Check your internet connection."
        : "Load the Excel file to see the solar system.";
      $("#solarMsg").textContent = STATE.solarError;
      $("#solarMsg").hidden = false;
      return;
    }
    $("#solarMsg").hidden = true;
    if (!STATE.solar) {
      try {
        STATE.solar = window.Solar.createSolar({
          THREE: window.THREE,
          container: holder,
          model: STATE.model,
          comet: window.SOLAR_COMET,
          onSelect: function (p) {
            if (p.type === "node") openNode(p.id);
            else if (p.type === "person") openPerson(p.key);
            else if (p.type === "comet") openComet();
          },
          onHover: showTip
        });
        STATE.solar.setSpeed(Number($("#solarSpeed").value));
        STATE.solar.setLabels($("#solarLabels").checked);
      } catch (err) {
        STATE.solarError = "The 3D view could not start: " + (err.message || err);
        $("#solarMsg").textContent = STATE.solarError;
        $("#solarMsg").hidden = false;
        return;
      }
    }
    STATE.solar.setActive(STATE.view === "solar");
    if (STATE.view === "solar") STATE.solar.start();
  }

  function destroySolar() {
    if (STATE.solar) { STATE.solar.dispose(); STATE.solar = null; }
  }

  function openComet() {
    var c = window.SOLAR_COMET;
    if (!c) return;
    $("#drawer").innerHTML =
      '<div class="drawer-head"><span class="badge big">\u2605</span>' +
      '<div><p class="muted small"><b>' + esc(c.badge) + '</b></p><h2>' + esc(c.name) + '</h2><p class="muted">' + esc(c.role) + '</p></div></div>' +
      '<blockquote class="comet-quote">' + esc(c.quote) + '</blockquote>' +
      '<h3>' + esc(c.journeyTitle) + '</h3>' +
      '<p>' + esc(c.journey) + '</p>' +
      '<p>' + esc(c.closing) + '</p>' +
      '<p class="muted small">' + esc(c.note) + '</p>' +
      '<button class="btn ghost" data-close>Close</button>';
    showDrawer();
  }

  // hover payload from solar.js: { type, id|key, label, sub, status, active }
  function showTip(p, ev) {
    var tip = $("#solarTip");
    if (!p) { tip.hidden = true; return; }
    tip.innerHTML = '<b>' + esc(p.label) + '</b>' +
      '<span>' + esc(p.sub) + '</span>' +
      (p.sap ? '<span>' + esc(p.sap) + '</span>' : '') +
      '<em class="' + (p.active ? "ok" : "off") + '">' + esc(p.status) + '</em>';
    tip.hidden = false;
    var host = $("#solarStage").getBoundingClientRect();
    tip.style.left = Math.min(ev.clientX - host.left + 14, host.width - 240) + "px";
    tip.style.top = Math.max(8, ev.clientY - host.top - 10) + "px";
  }

  // ---------- navigation ----------
  function setView(name) {
    STATE.view = name;
    $$(".tab").forEach(function (b) { b.classList.toggle("active", b.getAttribute("data-view") === name); });
    $$(".view").forEach(function (v) { v.hidden = v.id !== "view-" + name; });
    if (name === "solar") ensureSolar();
    else if (STATE.solar) STATE.solar.setActive(false);
    if (name === "org") { STATE.lastOrgMode = null; orgCenterOnSun(); }   // the Sun is the start of the tree
    else window.scrollTo({ top: 0, behavior: "smooth" });
  }

  // Put the Sun (left side of the horizontal tree, vertically centred) in the middle of the screen.
  function orgCenterOnSun() {
    setTimeout(function () {
      var sun = $("#view-org") && $("#view-org").querySelector(".tree.root > li > .node");
      if (!sun || $("#view-org").hidden) return;
      var b = sun.getBoundingClientRect();
      window.scrollTo({ top: window.scrollY + b.top + b.height / 2 - window.innerHeight / 2, behavior: "auto" });
    }, 0);
  }

  function renderAll() {
    renderHero();
    renderSummary();
    renderTree();
    renderDirectory();
    renderPool();
    renderDatos();
    // Tabs stay clickable; each view shows an empty state until the Excel is loaded.
    if (STATE.view === "solar") ensureSolar();
  }

  // ---------- events ----------
  function bind() {
    document.addEventListener("input", function (e) {
      if (e.target && e.target.id === "orbitFind") orbitSearchInput(e.target.value);
    });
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
      if (t.closest("#solarTour")) { tourStart(); return; }
      var tour = t.closest("[data-tour]");
      if (tour) {
        var act = tour.getAttribute("data-tour");
        if (act === "next") tourStep(1); else if (act === "prev") tourStep(-1); else tourStop();
        return;
      }
      var tr = t.closest("[data-tree]");
      if (tr) {
        var mode = tr.getAttribute("data-tree");
        if (mode === "mode-orbit" || mode === "mode-tree") {
          STATE.orbitMode = mode === "mode-orbit";
          renderTree();
          return;
        }
        setAllCollapsed(mode === "collapse");
        return;
      }
      var orb = t.closest("[data-orbit-id]");
      if (orb) { orbitClick(Number(orb.getAttribute("data-orbit-id"))); return; }
      var find = t.closest("[data-orbit-find]");
      if (find) { orbitReveal(Number(find.getAttribute("data-orbit-find"))); return; }
      var orbOpen = t.closest("[data-orbit-open]");
      if (orbOpen) { openNode(Number(orbOpen.getAttribute("data-orbit-open"))); return; }
      if (t.closest("[data-orbit-reset]")) { orbitReset(); return; }
      var nd = t.closest(".node");
      if (nd && !t.closest(".toggle")) { openNode(Number(nd.getAttribute("data-node"))); return; }
      var pid = t.closest("[data-pid]");
      if (pid) { openPerson(pid.getAttribute("data-pid")); return; }
      if (t.id === "btnMore") { STATE.dirLimit += 150; renderDirectory(); return; }
      if (t.id === "btnCsv") { exportCSV(filteredPeople()); return; }
      if (t.id === "btnClear") { clearData(); return; }
      if (t.id === "solarPlay") {
        var running = t.getAttribute("data-running") !== "false";
        t.setAttribute("data-running", running ? "false" : "true");
        t.textContent = running ? "Play" : "Pause";
        if (STATE.solar) STATE.solar.setRunning(!running);
        return;
      }
      if (t.id === "solarReset") { if (STATE.solar) STATE.solar.reset(); return; }
    });

    document.addEventListener("input", function (e) {
      if (e.target.id === "dirSearch") {
        STATE.filters.q = e.target.value;
        STATE.dirLimit = 150;
        renderDirectory();
        var s = $("#dirSearch");
        if (s) { s.focus(); s.setSelectionRange(s.value.length, s.value.length); }
      } else if (e.target.id === "solarSpeed") {
        if (STATE.solar) STATE.solar.setSpeed(Number(e.target.value));
      }
    });

    document.addEventListener("change", function (e) {
      var id = e.target.id;
      var f = STATE.filters;
      if (id === "fileInput") { loadFile(e.target.files[0]); return; }
      if (id === "solarLabels") { if (STATE.solar) STATE.solar.setLabels(e.target.checked); return; }
      if (id === "fMol") f.mol = e.target.value;
      else if (id === "fSap") f.sap = e.target.value;
      else if (id === "fStatus") f.status = e.target.value;
      else if (id === "fRole") f.role = e.target.value;
      else return;
      STATE.dirLimit = 150;
      renderDirectory();
    });

    document.addEventListener("dragover", function (e) {
      var d = e.target.closest && e.target.closest("#drop");
      if (d) { e.preventDefault(); d.classList.add("over"); }
    });
    document.addEventListener("dragleave", function (e) {
      var d = e.target.closest && e.target.closest("#drop");
      if (d) d.classList.remove("over");
    });
    document.addEventListener("drop", function (e) {
      var d = e.target.closest && e.target.closest("#drop");
      if (!d) return;
      e.preventDefault();
      d.classList.remove("over");
      loadFile(e.dataTransfer.files[0]);
    });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeDrawer(); });
    window.addEventListener("resize", function () { if (STATE.solar) STATE.solar.resize(); });
  }

  function start() {
    bind();
    renderAll();
    if (!restoreRoster()) tryLoadBundled();
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
