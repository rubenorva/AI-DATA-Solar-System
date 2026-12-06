/* ==========================================================================
   AI&DATA Contribution Map - 3D solar system (Three.js r128). Exposes window.Solar.
   - Sun = AI&Data Offering Lead.
   - Planets = MOLs and enablers (depth 1). Each planet has its own colour, its own tilted
     orbit and its own direction of spin; its children orbit around it.
   - Scale, orbit radii, sizes and speeds follow the reference solar-system page.
   - Asteroid belt = active people with no contribution role. Each rock is one person.
   - Comet = an occasional visitor on a highly eccentric orbit (SOLAR_COMET in data.js).
     It is an honorary mention and is not counted in the KPIs.
   Uses only the model passed in; no personal data is stored here.
   ========================================================================== */
(function (root) {
  "use strict";

  // Reference scale (solar-system reference page): sun 24, planets on fixed orbits 95 to 390.
  var SUN_SIZE = 24;
  var SIZE_BY_DEPTH = [SUN_SIZE, 9.5, 6.5, 4, 3.2, 2.5];
  var PLANET_R = [95, 140, 185, 230, 270, 310, 350, 390];
  var PLANET_SIZE = [14, 14, 14, 14, 14, 14, 14, 14];   // same size for every main planet, whatever its type
  var PLANET_W = [0.009, 0.0075, 0.006, 0.0048, 0.0042, 0.0036, 0.0031, 0.0026];
  var CHILD_W = [0, 0, 0.02, 0.032, 0.045, 0.05];
  // Eight well-separated colours (no gold, which belongs to the Sun) and a body type for each.
  // jupiter: big banded gas giant; neptune / uranus: big smooth giants; ringed: one tilted ring;
  // ringed2: two rings, a fine outer one too; rock: plain.
  var PLANET_STYLES = [
    { hue: 0xFF8C42, kind: "jupiter" }, { hue: 0xFF3B30, kind: "ringed" },
    { hue: 0x2F6BFF, kind: "neptune" }, { hue: 0x00E5FF, kind: "uranus" },
    { hue: 0x7CFC00, kind: "rock" },    { hue: 0xB388FF, kind: "ringed2" },
    { hue: 0xFF4FB8, kind: "ringed" },  { hue: 0xD0D7E2, kind: "rock" }
  ];
  var PLANET_SIZE_BY_KIND = { jupiter: 14, neptune: 14, uranus: 14, ringed: 14, ringed2: 14, rock: 14 };   // equal size; type changes only the look
  var COMET_HEX = 0xFF0088;
  var TONE_COLOR = {
    offering: 0xFFD166, mol: 0x7FD3FF, tgl: 0xB38CFF, kl: 0x6FE3A6, coord: 0xFFA94D,
    champion: 0xFF9BD6, enabler: 0x5EC8FF, lead: 0xF4E07A
  };

  function sizeOf(depth) { return SIZE_BY_DEPTH[Math.min(depth, SIZE_BY_DEPTH.length - 1)]; }

  // Seeded random: the same layout and textures on every load.
  function rng(seed) {
    var a = seed >>> 0;
    return function () {
      a = (a + 0x6D2B79F5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function createSolar(opts) {
    var THREE = opts.THREE;
    var model = opts.model;
    var container = opts.container;
    var comet = opts.comet || null;
    var rnd = rng(20261204);
    var nodes = model.nodes;

    var renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setClearColor(0x020617, 1);
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.25;
    var el = renderer.domElement;
    el.className = "solar-canvas";
    container.insertBefore(el, container.firstChild);
    var labelLayer = document.createElement("div");
    labelLayer.className = "solar-labels";
    container.appendChild(labelLayer);

    var scene = new THREE.Scene();
    scene.fog = new THREE.FogExp2(0x020617, 0.00045);
    var camera = new THREE.PerspectiveCamera(45, 1, 0.5, 6000);
    var controls = THREE.OrbitControls ? new THREE.OrbitControls(camera, el) : null;
    if (controls) { controls.enableDamping = true; controls.dampingFactor = 0.08; controls.minDistance = 25; controls.maxDistance = 2400; }

    var pickables = [];
    var labelItems = [];
    var updaters = [];
    var rocks = [];
    var meshCount = 0;
    var orbitCount = 0;

    // ---------- textures (reference page: noise bands for bodies, radial sprite for dust) ----------
    function canvas(w, h) {
      var c = document.createElement("canvas");
      c.width = w; c.height = h;
      var g = c.getContext ? c.getContext("2d") : null;
      return g ? { c: c, g: g } : null;
    }
    function cssHex(n) { return "#" + ("000000" + n.toString(16)).slice(-6); }
    function noiseTexture(baseCss, ringCss) {
      var cv = canvas(256, 256);
      if (!cv) return null;
      var g = cv.g;
      var grad = g.createLinearGradient(0, 0, 256, 256);
      grad.addColorStop(0, baseCss); grad.addColorStop(0.5, ringCss); grad.addColorStop(1, baseCss);
      g.fillStyle = grad; g.fillRect(0, 0, 256, 256);
      g.fillStyle = "rgba(255,255,255,0.06)";
      for (var i = 0; i < 40; i++) g.fillRect(0, rnd() * 256, 256, rnd() * 12);
      return new THREE.CanvasTexture(cv.c);
    }
    // Gas-giant bands (Jupiter): alternating light and dark stripes in the planet colour.
    function bandTexture(baseCss) {
      var cv = canvas(256, 256);
      if (!cv) return null;
      var g = cv.g;
      g.fillStyle = baseCss; g.fillRect(0, 0, 256, 256);
      for (var y = 0; y < 256;) {
        var h = 6 + rnd() * 14;
        g.fillStyle = rnd() < 0.5 ? "rgba(255,255,255,0.22)" : "rgba(0,0,0,0.25)";
        g.fillRect(0, y, 256, h);
        y += h;
      }
      return new THREE.CanvasTexture(cv.c);
    }
    function dustTexture() {
      var cv = canvas(64, 64);
      if (!cv) return null;
      var gr = cv.g.createRadialGradient(32, 32, 0, 32, 32, 32);
      gr.addColorStop(0, "rgba(255,255,255,1)");
      gr.addColorStop(0.2, "rgba(255,0,136,0.95)");
      gr.addColorStop(0.55, "rgba(0,240,255,0.45)");
      gr.addColorStop(1, "rgba(0,0,0,0)");
      cv.g.fillStyle = gr; cv.g.fillRect(0, 0, 64, 64);
      return new THREE.CanvasTexture(cv.c);
    }

    // ---------- layout (reference page): planets on fixed orbits, children on short orbits ----------
    function assignLayout(n) {
      n.childIds.forEach(function (id, j) {
        var c = nodes[id];
        if (n.depth === 0) {
          c._r = PLANET_R[j % PLANET_R.length];
          c._size = PLANET_SIZE[j % PLANET_SIZE.length];
          c._w = PLANET_W[j % PLANET_W.length];
        } else {
          var base = n.depth === 1 ? 28 : n.depth === 2 ? 16 : 12;
          var step = n.depth === 1 ? 12 : 6;
          c._r = base + step * j;
          c._size = sizeOf(c.depth);
          c._w = CHILD_W[Math.min(c.depth, CHILD_W.length - 1)];
        }
        assignLayout(c);
      });
    }
    nodes[0]._size = SUN_SIZE;
    assignLayout(nodes[0]);
    var beltInner = 450;
    var beltOuter = 580;
    // Comet: eccentric orbit with the Sun at one focus, reaching out past the planets.
    var cometE = 0.6;
    var cometA = 440;
    var cometB = cometA * Math.sqrt(1 - cometE * cometE);
    var cometPeriod = 240; // seconds at speed 1: a visit every few minutes
    // Reference default view: camera at (0, 520, 920).

    // ---------- Sun (reference page: emissive gold, three waves and a corona) ----------
    var sunNode = nodes[0];
    var sunMat = new THREE.MeshStandardMaterial({ color: 0xFFB800, emissive: 0xFFA500, emissiveIntensity: 1.8, roughness: 0.2 });
    var sun = new THREE.Mesh(new THREE.SphereGeometry(sizeOf(0), 48, 48), sunMat);
    scene.add(sun);
    meshCount++;
    sun.userData.pick = {
      type: "node", id: 0,
      label: sunNode.person ? sunNode.person.name : "Unassigned",
      sub: sunNode.title,
      sap: sunNode.person ? sunNode.person.sap : "",
      status: sunNode.person ? sunNode.person.status : "No person in the Excel",
      active: !!(sunNode.person && sunNode.person.active)
    };
    pickables.push(sun);
    for (var w = 1; w <= 3; w++) {
      var wr = sizeOf(0) * (1 + w * 0.45);
      var wave = new THREE.Mesh(new THREE.RingGeometry(wr, wr + 1.8, 64),
        new THREE.MeshBasicMaterial({ color: 0xFFC700, side: THREE.DoubleSide, transparent: true, opacity: 0.35 - w * 0.08 }));
      wave.rotation.x = Math.PI / 2;
      scene.add(wave);
    }
    scene.add(new THREE.Mesh(new THREE.SphereGeometry(sizeOf(0) * 1.35, 32, 32),
      new THREE.MeshBasicMaterial({ color: 0xFFD700, transparent: true, opacity: 0.22, blending: THREE.AdditiveBlending })));
    scene.add(new THREE.AmbientLight(0xffffff, 0.45));
    scene.add(new THREE.PointLight(0xFFFAE0, 2.8, 3000, 0.85));
    labelItems.push({ obj: sun, text: sunNode.person ? sunNode.person.name : "AI&DATA Offering Lead", cls: "sun" });

    // ---------- starfield: 3800 sparkling points in white and brand tints (reference page) ----------
    var starCount = 3800;
    var sPos = new Float32Array(starCount * 3), sCol = new Float32Array(starCount * 3);
    var starPalette = [new THREE.Color(0xffffff), new THREE.Color(0x86bc25), new THREE.Color(0x00f0ff), new THREE.Color(0x0066ff), new THREE.Color(0xffb800)];
    for (var s = 0; s < starCount; s++) {
      var th = rnd() * Math.PI * 2, ph = Math.acos(2 * rnd() - 1), R = 1800 + rnd() * 2200;
      sPos[s * 3] = R * Math.sin(ph) * Math.cos(th);
      sPos[s * 3 + 1] = R * Math.sin(ph) * Math.sin(th);
      sPos[s * 3 + 2] = R * Math.cos(ph);
      var sc = starPalette[Math.floor(rnd() * starPalette.length)];
      sCol[s * 3] = sc.r; sCol[s * 3 + 1] = sc.g; sCol[s * 3 + 2] = sc.b;
    }
    var starGeo = new THREE.BufferGeometry();
    starGeo.setAttribute("position", new THREE.Float32BufferAttribute(sPos, 3));
    starGeo.setAttribute("color", new THREE.Float32BufferAttribute(sCol, 3));
    scene.add(new THREE.Points(starGeo, new THREE.PointsMaterial({ size: 2.2, vertexColors: true, transparent: true, opacity: 0.85 })));

    // ---------- bodies ----------
    function makeBody(n, hue, kind) {
      var size = n._size || sizeOf(n.depth);
      var person = n.person;
      var planet = n.depth === 1;
      var mesh;
      if (!person) {
        // Unassigned position: a wireframe ghost in the tone colour.
        mesh = new THREE.Mesh(new THREE.SphereGeometry(size, 16, 12),
          new THREE.MeshBasicMaterial({ color: TONE_COLOR[n.tone] || 0x5C7BA6, wireframe: true, transparent: true, opacity: 0.6 }));
      } else {
        var mat;
        if (planet) {
          // Planets: banded noise texture in their own colour, matte with a little metal (reference page).
          var map = kind === "jupiter" ? bandTexture(cssHex(hue.getHex())) : noiseTexture(cssHex(hue.getHex()), "#030a1c");
          mat = new THREE.MeshStandardMaterial({ color: map ? 0xffffff : hue, map: map, roughness: 0.6, metalness: 0.2 });
        } else if (n.depth === 2) {
          mat = new THREE.MeshStandardMaterial({ color: hue, roughness: 0.5, metalness: 0.3 });
        } else {
          mat = new THREE.MeshStandardMaterial({ color: hue, roughness: 0.6 });
        }
        if (!person.active) {
          mat.transparent = true;
          mat.opacity = 0.38;
          mat.color.lerp(new THREE.Color(0x667788), 0.7);
        }
        mesh = new THREE.Mesh(new THREE.SphereGeometry(size, planet ? 36 : 24, planet ? 36 : 24), mat);
      }
      mesh.userData.pick = {
        type: "node", id: n.id,
        label: person ? person.name : "Unassigned",
        sub: n.title,
        sap: person ? person.sap : "",
        status: person ? person.status : "No person in the Excel",
        active: !!(person && person.active)
      };
      meshCount++;
      pickables.push(mesh);
      if (planet && person) {
        // Additive atmosphere halo (reference page).
        mesh.add(new THREE.Mesh(new THREE.SphereGeometry(size * 1.15, 32, 32),
          new THREE.MeshBasicMaterial({ color: hue, transparent: true, opacity: 0.25, blending: THREE.AdditiveBlending })));
        if (kind === "ringed" || kind === "ringed2") {
          // Saturn-style ring, tilted (planet types "ringed" and "ringed2").
          var ring = new THREE.Mesh(new THREE.RingGeometry(size * 1.5, size * 2.3, 96),
            new THREE.MeshBasicMaterial({ color: hue, transparent: true, opacity: 0.55, side: THREE.DoubleSide, depthWrite: false }));
          ring.rotation.x = Math.PI / 2 - 0.35;
          mesh.add(ring);
        }
        if (kind === "ringed2") {
          // A second, finer ring further out, tilted the other way.
          var ring2 = new THREE.Mesh(new THREE.RingGeometry(size * 2.5, size * 2.6, 96),
            new THREE.MeshBasicMaterial({ color: 0xFFFFFF, transparent: true, opacity: 0.35, side: THREE.DoubleSide, depthWrite: false }));
          ring2.rotation.x = Math.PI / 2 + 0.25;
          mesh.add(ring2);
        }
      } else if (n.depth === 2 && person) {
        // Team-lead glow (reference page).
        mesh.add(new THREE.Mesh(new THREE.SphereGeometry(size * 1.3, 16, 16),
          new THREE.MeshBasicMaterial({ color: hue, transparent: true, opacity: 0.35, blending: THREE.AdditiveBlending, depthWrite: false })));
      }
      return mesh;
    }

    function orbitLine(parent, r, hex, opacity) {
      var pts = [];
      for (var i = 0; i <= 128; i++) {
        var a = (i / 128) * Math.PI * 2;
        pts.push(new THREE.Vector3(Math.cos(a) * r, 0, Math.sin(a) * r));
      }
      parent.add(new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints(pts),
        new THREE.LineBasicMaterial({ color: hex, transparent: true, opacity: opacity })));
      orbitCount++;
    }

    // Places the children of `n` on their own orbits around `frame` (the centre of n).
    function attach(frame, n, parentHue) {
      n.childIds.forEach(function (id, i) {
        var c = nodes[id];
        var planet = c.depth === 1;
        var style = planet ? PLANET_STYLES[i % PLANET_STYLES.length] : null;
        var hue = planet
          ? new THREE.Color(style.hue)
          : (parentHue || new THREE.Color(0x00F0FF));
        var kind = planet ? style.kind : null;
        if (planet) c._size = PLANET_SIZE_BY_KIND[kind];

        // Planets get wide, varied tilts and yaw so no two orbital planes line up.
        var tiltX = planet ? (0.06 + rnd() * 0.38) * (rnd() < 0.5 ? -1 : 1) : (rnd() - 0.5) * 1.0;
        var tiltG = new THREE.Group();
        tiltG.rotation.x = tiltX;
        tiltG.rotation.z = rnd() * Math.PI * 2;
        frame.add(tiltG);

        var spin = new THREE.Group();
        spin.rotation.y = rnd() * Math.PI * 2;
        tiltG.add(spin);

        var retro = planet ? (i % 3 === 2) : (rnd() < 0.2);
        var w = c._w * 15 * (retro ? -1 : 1);

        var body = makeBody(c, hue, kind);
        body.position.x = c._r;
        spin.add(body);
        orbitLine(tiltG, c._r, hue.getHex(), planet ? 0.22 : 0.12);
        updaters.push(function (dt) { spin.rotation.y += w * dt; });
        // Labels only on the parents: the Offering Lead (sun) and the planets (MOLs and enablers).
        if (c.person && planet) labelItems.push({ obj: body, text: c.person.name, cls: "planet", hue: hue.getHex() });
        attach(body, c, hue);
      });
    }
    attach(scene, sunNode, null);

    // ---------- asteroid belt: active people with no contribution role (reference rock style) ----------
    var bench = (model.people || []).filter(function (p) { return p.active && !p.hasRole && !p.virtual; });
    var beltGroup = new THREE.Group();
    scene.add(beltGroup);
    var rockTexture = noiseTexture("#64748b", "#94a3b8");
    bench.forEach(function (p) {
      var r = beltInner + rnd() * (beltOuter - beltInner);
      var size = 1.8 + rnd() * 2.2;
      var geo = new THREE.DodecahedronGeometry(size, 1);
      var pos = geo.attributes.position;
      for (var j = 0; j < pos.count; j++) {
        var f = 0.82 + rnd() * 0.36;
        pos.setXYZ(j, pos.getX(j) * f, pos.getY(j) * f, pos.getZ(j) * f);
      }
      geo.computeVertexNormals();
      var m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({
        map: rockTexture, color: 0x94a3b8, roughness: 0.9, metalness: 0.1
      }));
      m.userData.pick = { type: "person", key: p.key, label: p.name, sub: "No contribution role", sap: p.sap, status: p.status, active: true };
      beltGroup.add(m);
      meshCount++;
      pickables.push(m);
      rocks.push({ mesh: m, r: r, a: rnd() * Math.PI * 2, w: 0.02 + rnd() * 0.012, y: (rnd() - 0.5) * 45 });
    });
    // Faint belt plane (reference page).
    var beltPlane = new THREE.Mesh(new THREE.RingGeometry(beltInner - 4, beltOuter + 4, 128),
      new THREE.MeshBasicMaterial({ color: 0x475569, side: THREE.DoubleSide, transparent: true, opacity: 0.08 }));
    beltPlane.rotation.x = Math.PI / 2;
    scene.add(beltPlane);

    // ---------- comet (honorary mention): pink nucleus, halo and dust trail (reference page) ----------
    var cometTilt = null, cometGroup = null, cometM = 0, trailPos = null, trailBase = null, trailN = 110;
    if (comet) {
      cometTilt = new THREE.Group();
      cometTilt.rotation.x = 0.24;
      cometTilt.rotation.z = 0.4;
      scene.add(cometTilt);
      cometGroup = new THREE.Group();
      cometTilt.add(cometGroup);

      var nuc = new THREE.Mesh(new THREE.SphereGeometry(3.8, 24, 24),
        new THREE.MeshStandardMaterial({ emissive: COMET_HEX, emissiveIntensity: 1.8, roughness: 0.2 }));
      cometGroup.add(nuc);
      cometGroup.add(new THREE.Mesh(new THREE.SphereGeometry(5.2, 16, 16),
        new THREE.MeshBasicMaterial({ color: 0xFF33AA, transparent: true, opacity: 0.45, blending: THREE.AdditiveBlending })));

      // Generous invisible hit sphere so the comet is easy to click.
      var hit = new THREE.Mesh(new THREE.SphereGeometry(12, 10, 10), new THREE.MeshBasicMaterial({ visible: false }));
      hit.userData.pick = { type: "comet", label: comet.name, sub: comet.role, status: "Honorary mention", active: true };
      cometGroup.add(hit);
      meshCount++;
      pickables.push(hit);

      // Drawn orbit: the ellipse with the Sun at its focus.
      var ePts = [];
      for (var e = 0; e <= 240; e++) {
        var E = (e / 240) * Math.PI * 2;
        ePts.push(new THREE.Vector3(cometA * (Math.cos(E) - cometE), 0, cometB * Math.sin(E)));
      }
      cometTilt.add(new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints(ePts),
        new THREE.LineBasicMaterial({ color: COMET_HEX, transparent: true, opacity: 0.35 })));
      orbitCount++;

      // Dust trail: newest point first; colour fades pink -> cyan -> out (reference formula).
      trailPos = new Float32Array(trailN * 3);
      trailBase = new Float32Array(trailN * 3);
      var startX = cometA * (1 - cometE);   // comet position at M = 0
      for (var q0 = 0; q0 < trailN; q0++) trailBase[q0 * 3] = startX;
      trailPos.set(trailBase);
      var trailCol = new Float32Array(trailN * 3);
      for (var t = 0; t < trailN; t++) {
        var life = 1 - t / trailN;
        trailCol[t * 3] = life > 0.35 ? life : 0.2 * life;
        trailCol[t * 3 + 1] = life > 0.65 ? 0.25 * life : (1 - life) * 0.9 * life;
        trailCol[t * 3 + 2] = (1 - life) * life + 0.6 * life;
      }
      var tGeo = new THREE.BufferGeometry();
      tGeo.setAttribute("position", new THREE.BufferAttribute(trailPos, 3));
      tGeo.setAttribute("color", new THREE.BufferAttribute(trailCol, 3));
      cometTilt.add(new THREE.Points(tGeo, new THREE.PointsMaterial({
        size: 8.5, vertexColors: true, map: dustTexture(), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false
      })));
    }

    // Label elements (projected to the screen every frame).
    labelItems.forEach(function (it) {
      var div = document.createElement("div");
      div.className = "solar-label " + it.cls;
      div.textContent = it.text;
      if (it.hue !== undefined) div.style.borderColor = "#" + ("000000" + it.hue.toString(16)).slice(-6);
      div.style.position = "absolute";
      div.style.left = "0"; div.style.top = "0";
      labelLayer.appendChild(div);
      it.el = div;
    });

    // Auto-fit: the whole system (out to the belt) fills the stage, at the reference viewing angle.
    var FIT_RADIUS = beltOuter + 40;
    function frameCamera() {
      var tanHalf = Math.tan(camera.fov * Math.PI / 360);
      var dist = Math.max(FIT_RADIUS / tanHalf, FIT_RADIUS / (tanHalf * (camera.aspect || 1))) * 1.05;
      var dir = new THREE.Vector3(0, 520, 920).normalize();
      if (controls) controls.maxDistance = Math.max(2400, dist * 1.6);
      camera.position.copy(dir.multiplyScalar(dist));
      camera.lookAt(0, 0, 0);
      if (controls) { controls.target.set(0, 0, 0); controls.update(); }
    }
    frameCamera();

    // ---------- interaction ----------
    var raycaster = new THREE.Raycaster();
    var mouse = new THREE.Vector2();
    var pressAt = null;
    var hoverKey = null;

    function pickAt(ev) {
      var r = el.getBoundingClientRect();
      mouse.x = ((ev.clientX - r.left) / r.width) * 2 - 1;
      mouse.y = -((ev.clientY - r.top) / r.height) * 2 + 1;
      raycaster.setFromCamera(mouse, camera);
      var hits = raycaster.intersectObjects(pickables, false);
      return hits.length ? hits[0].object.userData.pick : null;
    }
    function keyOf(p) { return p.type + ":" + (p.id !== undefined ? p.id : p.key); }

    el.addEventListener("pointermove", function (ev) {
      if (pressAt) return;
      var p = pickAt(ev);
      el.style.cursor = p ? "pointer" : "grab";
      if (p) { hoverKey = keyOf(p); if (opts.onHover) opts.onHover(p, ev); }
      else if (hoverKey) { hoverKey = null; if (opts.onHover) opts.onHover(null, ev); }
    });
    el.addEventListener("pointerleave", function () {
      hoverKey = null;
      if (opts.onHover) opts.onHover(null, null);
    });
    el.addEventListener("pointerdown", function (ev) { pressAt = { x: ev.clientX, y: ev.clientY }; });
    el.addEventListener("pointerup", function (ev) {
      if (!pressAt) return;
      var moved = Math.hypot(ev.clientX - pressAt.x, ev.clientY - pressAt.y);
      pressAt = null;
      if (moved <= 5) {
        var p = pickAt(ev);
        if (p) focusOn(p); else stopFollow();
        if (p && opts.onSelect) opts.onSelect(p);
      }
    });

    // ---------- focus & follow ----------
    // Click a body: the camera flies to it and then keeps it at the same framing as it moves.
    // Click empty space or press "Reset view" to let go.
    var follow = null;
    function findObj(p) {
      var key = keyOf(p);
      for (var i = 0; i < pickables.length; i++) {
        if (keyOf(pickables[i].userData.pick) === key) return pickables[i];
      }
      return null;
    }
    function focusOn(p) {
      var obj = findObj(p);
      if (!obj || !controls) return;
      var radius = (obj.geometry && obj.geometry.parameters && obj.geometry.parameters.radius) || 0.5;
      var fromPos = camera.position.clone();
      var fromTarget = controls.target.clone();
      var dir = fromPos.clone().sub(fromTarget);
      if (dir.lengthSq() < 1e-6) dir.set(0, 0.4, 1);
      follow = {
        obj: obj, dist: Math.max(40, radius * 6), t: 0,
        fromPos: fromPos, fromTarget: fromTarget, dir: dir.normalize(), last: null
      };
    }
    function stopFollow() { follow = null; }
    function updateFollow(dt) {
      if (!follow || !controls) return;
      var target = new THREE.Vector3();
      follow.obj.getWorldPosition(target);
      if (follow.t < 1) {
        follow.t = Math.min(1, follow.t + dt / 1.1);
        var e = follow.t * follow.t * (3 - 2 * follow.t); // ease in and out
        var dest = target.clone().add(follow.dir.clone().multiplyScalar(follow.dist));
        controls.target.lerpVectors(follow.fromTarget, target, e);
        camera.position.lerpVectors(follow.fromPos, dest, e);
      } else {
        // Move the camera by the same amount as the body, so the view stays on it.
        var delta = target.clone().sub(follow.last);
        controls.target.copy(target);
        camera.position.add(delta);
      }
      follow.last = target;
    }

    // ---------- animation ----------
    var running = true, active = false, speed = 1, labelsOn = true, raf = 0, last = 0;

    function solveKepler(M) {
      var E = M;
      for (var k = 0; k < 6; k++) E -= (E - cometE * Math.sin(E) - M) / (1 - cometE * Math.cos(E));
      return E;
    }

    function step(dt) {
      updaters.forEach(function (u) { u(dt); });
      rocks.forEach(function (k) {
        k.a += k.w * dt;
        k.mesh.position.set(Math.cos(k.a) * k.r, k.y, Math.sin(k.a) * k.r);
        k.mesh.rotation.y += dt * 0.6;
      });
      beltGroup.rotation.y += dt * 0.004;
      if (cometGroup) {
        cometM = (cometM + dt * 2 * Math.PI / cometPeriod) % (2 * Math.PI);
        var E = solveKepler(cometM);
        var x = cometA * (Math.cos(E) - cometE), z = cometB * Math.sin(E);
        cometGroup.position.set(x, 0, z);
        trailBase.copyWithin(3, 0, (trailN - 1) * 3);
        trailBase[0] = x; trailBase[1] = 0; trailBase[2] = z;
        // Dust disperses outward with age (reference page jitter).
        var ph = cometM * 5;
        for (var q = 0; q < trailN; q++) {
          var disp = (q / trailN) * 5.2;
          trailPos[q * 3] = trailBase[q * 3] + (Math.sin(q * 1.7 + ph) - 0.5) * disp;
          trailPos[q * 3 + 1] = (Math.cos(q * 2.3 + ph) - 0.5) * disp;
          trailPos[q * 3 + 2] = trailBase[q * 3 + 2] + (Math.sin(q * 3.1 + ph) - 0.5) * disp;
        }
        cometTilt.children.forEach(function (c) { if (c.isPoints) c.geometry.attributes.position.needsUpdate = true; });
      }
    }

    function updateLabels() {
      var r = el.getBoundingClientRect();
      var v = new THREE.Vector3();
      labelItems.forEach(function (it) {
        if (!labelsOn) { it.el.hidden = true; return; }
        it.obj.getWorldPosition(v);
        v.project(camera);
        var ok = v.z < 1 && Math.abs(v.x) < 1.05 && Math.abs(v.y) < 1.05;
        it.el.hidden = !ok;
        if (ok) it.el.style.transform = "translate(" + Math.round((v.x + 1) / 2 * r.width) + "px," + Math.round((1 - v.y) / 2 * r.height) + "px)";
      });
      // Declutter: labels are in priority order (Sun first), so a label that would sit on top of one already
      // shown is hidden instead. Names stay readable when planets pass in front of each other.
      var shown = [];
      labelItems.forEach(function (it) {
        if (it.el.hidden) return;
        var b = it.el.getBoundingClientRect(), clash = false;
        for (var i = 0; i < shown.length; i++) {
          var q = shown[i];
          if (b.left < q.right + 4 && q.left < b.right + 4 && b.top < q.bottom + 4 && q.top < b.bottom + 4) { clash = true; break; }
        }
        if (clash) it.el.hidden = true; else shown.push(b);
      });
    }

    function frame(now) {
      raf = 0;
      if (!active) return;
      var raw = Math.max(0, Math.min((now - last) / 1000, 0.05));
      last = now;
      if (running) step(raw * speed);
      updateFollow(raw);
      if (controls) controls.update();
      renderer.render(scene, camera);
      updateLabels();
      raf = requestAnimationFrame(frame);
    }

    function setActive(on) {
      on = !!on;
      if (on === active) return;
      active = on;
      if (active) {
        last = performance.now();
        raf = requestAnimationFrame(frame);
      } else if (raf) {
        cancelAnimationFrame(raf);
        raf = 0;
      }
    }

    function resize() {
      var w = container.clientWidth || 800, h = container.clientHeight || 600;
      renderer.setSize(w, h, false);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
      if (!follow) frameCamera();   // keep the whole system in view as the stage changes size
    }
    resize();

    return {
      start: function () { setActive(true); },
      setActive: setActive,
      setSpeed: function (v) { speed = Math.max(0, Math.min(3, Number(v) || 0)); },
      setRunning: function (on) { running = !!on; },
      setLabels: function (on) {
        labelsOn = !!on;
        if (!labelsOn) labelItems.forEach(function (it) { it.el.hidden = true; });
      },
      reset: function () { stopFollow(); frameCamera(); },
      focus: function (p) { if (p) focusOn(p); else stopFollow(); },
      _state: function () {
        return {
          following: !!follow && follow.t >= 1,
          camera: camera.position.clone(),
          target: controls ? controls.target.clone() : null
        };
      },
      resize: resize,
      dispose: function () {
        setActive(false);
        if (controls && controls.dispose) controls.dispose();
        renderer.dispose();
        if (el.parentNode) el.parentNode.removeChild(el);
        if (labelLayer.parentNode) labelLayer.parentNode.removeChild(labelLayer);
      },
      _meshCount: meshCount,
      _orbitCount: orbitCount,
      _beltCount: rocks.length
    };
  }

  var api = { createSolar: createSolar, TONE_COLOR: TONE_COLOR, sizeOf: sizeOf, PLANET_STYLES: PLANET_STYLES };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.Solar = api;
})(typeof window !== "undefined" ? window : globalThis);
