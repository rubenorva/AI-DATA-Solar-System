/* ==========================================================================
   AI&DATA Contribution Map - lógica de datos (sin DOM)
   - El Excel (hoja "Main DB" y "Open roles") es la fuente de la verdad de las personas.
   - El organigrama (data.js) define la estructura; solo muestra personas que existen en el Excel.
   - Los correos y ubicaciones del Excel se ignoran a propósito (no se cargan en memoria).
   ========================================================================== */
(function (root) {
  "use strict";

  function clean(s) {
    return s === null || s === undefined ? "" : String(s).replace(/\s+/g, " ").trim();
  }

  // Clave de comparación: sin acentos, mayúsculas, solo letras y espacios.
  function normName(s) {
    return clean(s)
      .normalize("NFD").replace(/[̀-ͯ]/g, "")
      .toUpperCase().replace(/[^A-Z ]/g, " ").replace(/\s+/g, " ").trim();
  }

  // SAP categories in the Excel are in Spanish. Show them as English level names (L15 to L65).
  // Edit this table if your level mapping differs; unknown values are shown as they are.
  var SAP_LEVELS = {
    "TRAINEE": "L15 · Trainee",
    "ANALISTA": "L25 · Analyst",
    "CONSULTOR": "L35 · Consultant",
    "CONSULTOR SNR": "L45 · Senior Consultant",
    "GERENTE": "L55 · Manager",
    "GERENTE SNR": "L65 · Senior Manager"
  };
  function sapLabel(s) {
    var k = clean(s).toUpperCase();
    return SAP_LEVELS[k] || clean(s);
  }

  function titleCase(s) {
    return clean(s).toLowerCase().split(" ").map(function (w) {
      return w.charAt(0).toUpperCase() + w.slice(1);
    }).join(" ");
  }

  function findHeaderRow(rows) {
    var max = Math.min(rows.length, 40);
    for (var i = 0; i < max; i++) {
      var cells = (rows[i] || []).map(function (c) { return clean(c).toLowerCase(); });
      if (cells.indexOf("name") !== -1 && cells.indexOf("status") !== -1) return i;
    }
    return -1;
  }

  // Lee la hoja principal. Cada fila = una persona; los roles vienen en bloques repetidos
  // ("Contribution Role Name", "...2", "...3", ...). Cada bloque se localiza por su encabezado.
  function parseMainDb(rows) {
    var h = findHeaderRow(rows);
    if (h < 0) {
      throw new Error("Could not find the header row (Name / Status) in the Main DB sheet.");
    }
    var hdr = (rows[h] || []).map(clean);
    var lower = hdr.map(function (x) { return x.toLowerCase(); });

    function col(label, from) {
      for (var j = from || 0; j < lower.length; j++) {
        if (lower[j] === label.toLowerCase()) return j;
      }
      return -1;
    }

    var C = {
      name: col("Name"),
      status: col("Status"),
      hasRole: col("Has Role"),
      sap: col("SAP Category"),
      offering: col("Offering"),
      mol: col("Marketing Offering Lead"),
      mog: col("Marketing Offering Group"),
      tgl: col("Technology Growth Lead"),
      talent: col("Talent Group")
    };

    // Bloques de rol: el nombre del rol va después de Status, Start Date y End Date.
    var slots = [];
    lower.forEach(function (lab, j) {
      if (lab.indexOf("contribution role name") !== 0) return;
      function near(label, max) {
        for (var k = j + 1; k <= Math.min(lower.length - 1, j + max); k++) {
          if (lower[k] === label) return k;
        }
        return -1;
      }
      slots.push({
        name: j,
        status: j - 3 >= 0 && lower[j - 3].indexOf("contribution role status") === 0 ? j - 3 : -1,
        category: near("category", 4),
        roleType: near("role type", 4),
        impact: near("impact type", 5),
        evaluator: near("evaluator name", 6)
      });
    });

    var people = [];
    var duplicates = 0;
    var seen = {};
    for (var i = h + 1; i < rows.length; i++) {
      var r = rows[i] || [];
      var name = clean(r[C.name]);
      if (!name) continue;

      var roles = [];
      slots.forEach(function (s) {
        var rn = clean(r[s.name]);
        if (!rn) return;
        var st = clean(r[s.status]);
        roles.push({
          name: rn,
          status: st,
          active: /^active$/i.test(st),
          category: s.category >= 0 ? clean(r[s.category]) : "",
          roleType: s.roleType >= 0 ? clean(r[s.roleType]) : "",
          impact: s.impact >= 0 ? clean(r[s.impact]) : "",
          evaluator: s.evaluator >= 0 ? clean(r[s.evaluator]) : ""
        });
      });

      var key = normName(name);
      if (seen[key]) { duplicates++; continue; }
      seen[key] = true;

      people.push({
        key: key,
        name: titleCase(name),
        status: clean(r[C.status]) || "No status",
        active: /^active$/i.test(clean(r[C.status])),
        hasRole: /^yes$/i.test(clean(r[C.hasRole])),
        sap: clean(r[C.sap]),
        offering: clean(r[C.offering]),
        mol: clean(r[C.mol]),
        mog: clean(r[C.mog]),
        tgl: clean(r[C.tgl]),
        talent: clean(r[C.talent]),
        roles: roles,
        primaryRole: (roles.filter(function (x) { return x.active; })[0] || roles[0] || { name: "" }).name,
        positions: []
      });
    }

    return { people: people, duplicates: duplicates };
  }

  function parseOpenRoles(rows) {
    var out = [];
    if (!rows || !rows.length) return out;
    var h = -1;
    for (var i = 0; i < Math.min(rows.length, 20); i++) {
      var cells = (rows[i] || []).map(function (c) { return clean(c).toLowerCase(); });
      if (cells.indexOf("contribution role name") !== -1) { h = i; break; }
    }
    if (h < 0) return out;
    var lower = (rows[h] || []).map(function (c) { return clean(c).toLowerCase(); });
    var iRole = lower.indexOf("contribution role name");
    var iEval = lower.indexOf("evaluator");
    var iVac = lower.findIndex(function (x) { return x.indexOf("vacanc") !== -1; });
    var iStat = lower.indexOf("status");
    for (var k = h + 1; k < rows.length; k++) {
      var r = rows[k] || [];
      var role = clean(r[iRole]);
      if (!role) continue;
      out.push({
        role: role,
        evaluator: iEval >= 0 ? clean(r[iEval]) : "",
        vacancies: iVac >= 0 ? (Number(r[iVac]) || 0) : 0,
        status: iStat >= 0 ? clean(r[iStat]) : ""
      });
    }
    return out;
  }

  // Aplana el organigrama y enlaza cada posición con una persona del Excel.
  // alias: { "Nombre en PDF": "Nombre en Excel" } (solo cuando no coinciden tal cual)
  function buildModel(opts) {
    var structure = opts.structure;
    var alias = opts.alias || {};
    var roster = opts.roster;
    var openRoles = opts.openRoles || [];
    roster.people.forEach(function (p) { p.sap = sapLabel(p.sap); });

    // Manual overrides, used when the Excel is not updated yet. Keys are normName() of the Excel name.
    // Each listed person is treated as inactive everywhere (no seat, no pool, no belt).
    var FORCE_INACTIVE = { "GONZALEZ RAMIREZ CRISTIAN": true };
    roster.people.forEach(function (p) {
      if (FORCE_INACTIVE[p.key]) { p.active = false; p.status = "Inactive"; }
    });

    var byKey = {};
    roster.people.forEach(function (p) { byKey[p.key] = p; });

    // Líderes que aparecen en las columnas MOL/TGL pero no tienen fila propia en el Excel.
    var leaderNames = {};
    roster.people.forEach(function (p) {
      [p.mol, p.tgl].forEach(function (n) {
        var k = normName(n);
        if (k && !byKey[k]) leaderNames[k] = clean(n);
      });
    });

    var nodes = [];
    var pdfUnresolved = 0;
    var placed = {};

    function resolve(pdfName) {
      var k = normName(alias[pdfName] || pdfName);
      if (byKey[k]) {
        // Inactive people are not placed anywhere: their seat stays unassigned.
        if (!byKey[k].active) return null;
        // Show the alias (the name as written in the org chart) wherever this person appears.
        if (alias[pdfName]) byKey[k].name = clean(pdfName);
        return byKey[k];
      }
      if (leaderNames[k]) {
        var virtual = { key: k, name: titleCase(leaderNames[k]), virtual: true, roles: [], positions: [],
          status: "Leader (MOL/TGL)", active: true, hasRole: false, sap: "", offering: "", mol: "", mog: "",
          tgl: "", talent: "", primaryRole: "" };
        byKey[k] = virtual;
        return virtual;
      }
      return null;
    }

    function walk(n, parentId, depth) {
      var id = nodes.length;
      var person = null;
      if (n.p) {
        person = resolve(n.p);
        var pk = normName(alias[n.p] || n.p);
        var inactiveMatch = byKey[pk] && !byKey[pk].active;
        if (!person && !inactiveMatch) pdfUnresolved++;
      }
      var node = {
        id: id, parent: parentId, depth: depth,
        title: n.t, code: n.c || "", tone: n.tone || "role",
        person: person, childIds: []
      };
      nodes.push(node);
      if (person) {
        placed[person.key] = true;
        person.positions.push(id);
      }
      if (parentId !== null) nodes[parentId].childIds.push(id);
      (n.ch || []).forEach(function (c) { walk(c, id, depth + 1); });
    }
    walk(structure, null, 0);

    var positions = nodes.length;
    var filled = nodes.filter(function (x) { return !!x.person; }).length;
    var missingTitles = nodes.filter(function (x) { return !x.person; }).map(function (x) { return x.title; });

    // Only active people who have no seat go to the "Not in org chart" pool and the asteroid belt.
    var pool = roster.people.filter(function (p) { return p.active && !placed[p.key]; });
    var withRole = roster.people.filter(function (p) { return p.hasRole; }).length;

    var open = openRoles.filter(function (r) { return /open/i.test(r.status); });
    var vacancies = open.reduce(function (s, r) { return s + (r.vacancies || 0); }, 0);

    return {
      nodes: nodes,
      root: nodes[0],
      people: roster.people,
      pool: pool,
      openRoles: openRoles,
      stats: {
        rosterCount: roster.people.length,
        activeCount: roster.people.filter(function (p) { return p.active; }).length,
        withRole: withRole,
        bench: roster.people.length - withRole,
        placedCount: Object.keys(placed).length,
        poolCount: pool.length,
        positions: positions,
        filled: filled,
        vacantPositions: positions - filled,
        openRoleCount: open.length,
        openVacancies: vacancies,
        duplicates: roster.duplicates,
        pdfUnresolved: pdfUnresolved
      },
      missingTitles: missingTitles
    };
  }

  var api = {
    clean: clean,
    sapLabel: sapLabel,
    normName: normName,
    titleCase: titleCase,
    parseMainDb: parseMainDb,
    parseOpenRoles: parseOpenRoles,
    buildModel: buildModel
  };

  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.Roster = api;
})(typeof window !== "undefined" ? window : globalThis);
