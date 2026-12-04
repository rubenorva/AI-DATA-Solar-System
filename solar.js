/* ==========================================================================
   AI&DATA Contribution Map - 3D solar system (Three.js r128). Exposes window.Solar.
   - Sun = AI&Data Offering Lead.
   - Planets = MOLs and enablers (depth 1). Each planet has its own colour, its own tilted
     orbit and its own direction of spin; its children orbit around it.
   - Orbit radii are computed from subtree sizes, so no orbit or body overlaps another.
   - Asteroid belt = active people with no contribution role. Each rock is one person.
   - Comet = an occasional visitor on a highly eccentric orbit (SOLAR_COMET in data.js).
     It is an honorary mention and is not counted in the KPIs.
   Uses only the model passed in; no personal data is stored here.
   ========================================================================== */
(function (root) {
  "use strict";

  var SIZE_BY_DEPTH = [2.2, 1.1, 0.55, 0.32, 0.2];
  var PLANET_HUES = [0x5EC8FF, 0xFFB870, 0xB38CFF, 0x6FE3A6, 0xFF7A90, 0xF4E07A, 0x7FD3FF, 0xFF9BD6, 0x9BE36B, 0xFFA94D];
  var COMET_HEX = 0xFF0088;
  var COMET_CYAN = 0x00F0FF;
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
    var el = renderer.domElement;
    el.className = "solar-canvas";
    container.insertBefore(el, container.firstChild);
    var labelLayer = document.createElement("div");
    labelLayer.className = "solar-labels";
    container.appendChild(labelLayer);

    var scene = new THREE.Scene();
    var camera = new THREE.PerspectiveCamera(45, 1, 0.5, 6000);
    var controls = THREE.OrbitControls ? new THREE.OrbitControls(camera, el) : null;
    if (controls) { controls.enableDamping = true; controls.dampingFactor = 0.08; controls.minDistance = 4; controls.maxDistance = 900; }

    var pickables = [];
    var labelItems = [];
    var updaters = [];
    var rocks = [];
    var meshCount = 0;
    var orbitCount = 0;

    // ---------- textures (skipped when no 2D canvas is available) ----------
    function canvas(w, h) {
      var c = document.createElement("canvas");
      c.width = w; c.height = h;
      var g = c.getContext ? c.getContext("2d") : null;
      return g ? { c: c, g: g } : null;
    }
    function css(col, a) {
      return "rgba(" + Math.round(col.r * 255) + "," + Math.round(col.g * 255) + "," + Math.round(col.b * 255) + "," + a + ")";
    }
    function planetTexture(hex, kind) {
      var cv = canvas(512, 256);
      if (!cv) return null;
      var g = cv.g;
      var base = new THREE.Color(hex);
      var dark = base.clone().multiplyScalar(0.5);
      var light = base.clone().lerp(new THREE.Color(0xffffff), 0.45);
      g.fillStyle = css(base, 1); g.fillRect(0, 0, 512, 256);
      if (kind === "gas") {
        for (var y = 0; y < 256; y += 2) {
          g.fillStyle = css(rnd() < 0.5 ? dark : light, 0.12 + rnd() * 0.3);
          g.fillRect(0, y, 512, 2 + rnd() * 6);
        }
      } else {
        for (var i = 0; i < 110; i++) {
          var x = rnd() * 512, yy = rnd() * 256, rad = 5 + rnd() * 34;
          var col = rnd() < 0.5 ? dark : light;
          var gr = g.createRadialGradient(x, yy, 0, x, yy, rad);
          gr.addColorStop(0, css(col, 0.55));
          gr.addColorStop(1, css(col, 0));
          g.fillStyle = gr;
          g.fillRect(x - rad, yy - rad, rad * 2, rad * 2);
        }
      }
      var craters = kind === "moon" ? 70 : 16;
      for (var k = 0; k < craters; k++) {
        var cx = rnd() * 512, cy = rnd() * 256, cr = 1 + rnd() * (kind === "moon" ? 5 : 10);
        g.fillStyle = "rgba(0,0,0,0.3)";
        g.beginPath(); g.arc(cx, cy, cr, 0, Math.PI * 2); g.fill();
        g.fillStyle = "rgba(255,255,255,0.12)";
        g.beginPath(); g.arc(cx + cr * 0.3, cy + cr * 0.3, cr * 0.7, 0, Math.PI * 2); g.fill();
      }
      return new THREE.CanvasTexture(cv.c);
    }
    function glowSprite(stops, size, opacity, hex) {
      var cv = canvas(128, 128);
      var map = null;
      if (cv) {
        var gr = cv.g.createRadialGradient(64, 64, 0, 64, 64, 64);
        stops.forEach(function (s) { gr.addColorStop(s[0], s[1]); });
        cv.g.fillStyle = gr;
        cv.g.fillRect(0, 0, 128, 128);
        map = new THREE.CanvasTexture(cv.c);
      }
      var s = new THREE.Sprite(new THREE.SpriteMaterial({
        map: map, color: hex, transparent: true, opacity: opacity,
        blending: THREE.AdditiveBlending, depthWrite: false
      }));
      s.scale.set(size, size, 1);
      return s;
    }
    function sunTexture() {
      var cv = canvas(512, 256);
      if (!cv) return null;
      var g = cv.g;
      g.fillStyle = "#FFB020"; g.fillRect(0, 0, 512, 256);
      for (var i = 0; i < 240; i++) {
        var x = rnd() * 512, y = rnd() * 256, rad = 6 + rnd() * 28;
        var gr = g.createRadialGradient(x, y, 0, x, y, rad);
        gr.addColorStop(0, rnd() < 0.5 ? "rgba(255,240,170,0.55)" : "rgba(255,120,20,0.45)");
        gr.addColorStop(1, "rgba(255,120,20,0)");
        g.fillStyle = gr; g.fillRect(x - rad, y - rad, rad * 2, rad * 2);
      }
      return new THREE.CanvasTexture(cv.c);
    }

    // ---------- layout: radii from subtree sizes, so nothing overlaps ----------
    // Consecutive orbit radii differ by at least the two subtree extents plus a gap. Every
    // point of one subtree is then at least `gap` away from every point of its neighbour.
    function extentOf(n) {
      var s = sizeOf(n.depth);
      var kids = n.childIds.map(function (id) { return nodes[id]; });
      n._ext = s;
      if (!kids.length) return s;
      var r = 0, prev = 0;
      kids.forEach(function (c, i) {
        var ce = extentOf(c);
        r = i === 0 ? s + ce + 0.35 : r + prev + ce + 0.2;
        c._r = r;
        prev = ce;
      });
      n._ext = r + prev;
      return n._ext;
    }
    extentOf(nodes[0]);
    var planetNodes = nodes[0].childIds.map(function (id) { return nodes[id]; });
    var lastPlanet = planetNodes[planetNodes.length - 1];
    var planetEdge = lastPlanet ? lastPlanet._r + lastPlanet._ext : 20;
    var beltInner = planetEdge + 6;
    var beltOuter = beltInner + 7;
    // Comet: eccentric orbit with the Sun at one focus. Aphelion sits beyond the belt.
    var cometE = 0.6;
    var cometA = beltOuter * 1.1;
    var cometB = cometA * Math.sqrt(1 - cometE * cometE);
    var cometPeriod = 240; // seconds at speed 1: a visit every few minutes
    // The camera frames the planets and the belt. The comet is allowed to leave the frame on its visit.
    var sceneRadius = beltOuter * 1.05;

    // ---------- Sun ----------
    var sunNode = nodes[0];
    var sunMat = new THREE.MeshBasicMaterial({ color: 0xFFD27A, map: sunTexture() });
    var sun = new THREE.Mesh(new THREE.SphereGeometry(sizeOf(0), 48, 32), sunMat);
    scene.add(sun);
    meshCount++;
    sun.userData.pick = {
      type: "node", id: 0,
      label: sunNode.person ? sunNode.person.name : "Unassigned",
      sub: sunNode.title,
      status: sunNode.person ? sunNode.person.status : "No person in the Excel",
      active: !!(sunNode.person && sunNode.person.active)
    };
    pickables.push(sun);
    scene.add(glowSprite([[0, "rgba(255,230,160,1)"], [0.25, "rgba(255,170,60,0.7)"], [1, "rgba(255,120,20,0)"]], 16, 0.9, 0xFFFFFF));
    scene.add(glowSprite([[0, "rgba(255,255,255,0.8)"], [1, "rgba(120,200,255,0)"]], 6, 0.6, 0xFFFFFF));
    scene.add(new THREE.AmbientLight(0x404a66, 0.6));
    scene.add(new THREE.PointLight(0xFFE2A8, 2.6, 0, 1.1));
    labelItems.push({ obj: sun, text: "AI&DATA Offering Lead", cls: "sun" });

    // ---------- starfield and faint nebula ----------
    var starCount = 2600;
    var sPos = new Float32Array(starCount * 3), sCol = new Float32Array(starCount * 3);
    var tints = [[1, 1, 1], [0.7, 0.85, 1], [1, 0.9, 0.7], [0.85, 0.7, 1]];
    for (var s = 0; s < starCount; s++) {
      var th = rnd() * Math.PI * 2, ph = Math.acos(2 * rnd() - 1), R = 900 + rnd() * 900;
      sPos[s * 3] = R * Math.sin(ph) * Math.cos(th);
      sPos[s * 3 + 1] = R * Math.cos(ph);
      sPos[s * 3 + 2] = R * Math.sin(ph) * Math.sin(th);
      var tint = tints[Math.floor(rnd() * tints.length)];
      var br = 0.5 + rnd() * 0.5;
      sCol[s * 3] = tint[0] * br; sCol[s * 3 + 1] = tint[1] * br; sCol[s * 3 + 2] = tint[2] * br;
    }
    var starGeo = new THREE.BufferGeometry();
    starGeo.setAttribute("position", new THREE.Float32BufferAttribute(sPos, 3));
    starGeo.setAttribute("color", new THREE.Float32BufferAttribute(sCol, 3));
    scene.add(new THREE.Points(starGeo, new THREE.PointsMaterial({ size: 1.6, vertexColors: true, sizeAttenuation: false, transparent: true, opacity: 0.9 })));
    [[0x7b3fe4, -700, 200, -500], [0x00c2ff, 600, -180, -420], [0xff3c8e, 100, 360, 700]].forEach(function (n) {
      var sp = glowSprite([[0, "rgba(255,255,255,0.6)"], [1, "rgba(255,255,255,0)"]], 900, 0.1, n[0]);
      sp.position.set(n[1], n[2], n[3]);
      scene.add(sp);
    });

    // ---------- bodies ----------
    function makeBody(n, hue, kindIndex) {
      var size = sizeOf(n.depth);
      var person = n.person;
      var planet = n.depth === 1;
      var mesh;
      if (!person) {
        // Unassigned position: a wireframe ghost in the tone colour.
        mesh = new THREE.Mesh(new THREE.SphereGeometry(size, 16, 12),
          new THREE.MeshBasicMaterial({ color: TONE_COLOR[n.tone] || 0x5C7BA6, wireframe: true, transparent: true, opacity: 0.6 }));
      } else {
        var kind = planet ? (kindIndex % 2 === 0 ? "gas" : "rock") : "moon";
        var map = planetTexture(hue.getHex(), kind);
        var mat = new THREE.MeshStandardMaterial({
          color: map ? 0xffffff : hue, map: map, roughness: 0.82, metalness: 0.04,
          emissive: hue, emissiveIntensity: person.active ? 0.14 : 0,
          transparent: !person.active, opacity: person.active ? 1 : 0.38
        });
        if (!person.active) mat.color.lerp(new THREE.Color(0x667788), 0.7);
        mesh = new THREE.Mesh(new THREE.SphereGeometry(size, 40, 28), mat);
      }
      mesh.userData.pick = {
        type: "node", id: n.id,
        label: person ? person.name : "Unassigned",
        sub: n.title,
        status: person ? person.status : "No person in the Excel",
        active: !!(person && person.active)
      };
      meshCount++;
      pickables.push(mesh);
      if (planet && person) {
        // Soft atmosphere halo, plus a ring on every third planet.
        mesh.add(new THREE.Mesh(new THREE.SphereGeometry(size * 1.14, 32, 20),
          new THREE.MeshBasicMaterial({ color: hue, transparent: true, opacity: 0.1, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.BackSide })));
        if (kindIndex % 3 === 0) {
          var ring = new THREE.Mesh(new THREE.RingGeometry(size * 1.5, size * 2.35, 96),
            new THREE.MeshBasicMaterial({ color: hue, transparent: true, opacity: 0.45, side: THREE.DoubleSide, depthWrite: false }));
          ring.rotation.x = Math.PI / 2 - 0.35;
          mesh.add(ring);
        }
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
        var hue = planet
          ? new THREE.Color(PLANET_HUES[i % PLANET_HUES.length])
          : (parentHue || new THREE.Color(0x9ec5ff)).clone().lerp(new THREE.Color(0xffffff), 0.22);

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
        var w = (planet ? 0.55 : 1.3) / Math.sqrt(c._r) * (0.85 + rnd() * 0.3) * (retro ? -1 : 1);

        var body = makeBody(c, hue, i);
        body.position.x = c._r;
        spin.add(body);
        orbitLine(tiltG, c._r, planet ? hue.getHex() : 0x5C7BA6, planet ? 0.5 : 0.2);
        updaters.push(function (dt) { spin.rotation.y += w * dt; });
        if (c.person) labelItems.push({ obj: body, text: c.person.name, cls: planet ? "planet" : "moon" });
        attach(body, c, hue);
      });
    }
    attach(scene, sunNode, null);

    // ---------- asteroid belt: active people with no contribution role ----------
    var bench = (model.people || []).filter(function (p) { return p.active && !p.hasRole && !p.virtual; });
    var beltGroup = new THREE.Group();
    scene.add(beltGroup);
    var rockColors = [0x9C8C7A, 0x7E8492, 0xB09A80, 0x6C6F7A, 0xA7A08F];
    bench.forEach(function (p) {
      var r = beltInner + rnd() * (beltOuter - beltInner);
      var geo = new THREE.IcosahedronGeometry(0.08 + rnd() * 0.18, 0);
      var arr = geo.attributes.position.array;
      for (var j = 0; j < arr.length; j++) arr[j] *= 0.78 + rnd() * 0.44;
      var m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({
        color: rockColors[Math.floor(rnd() * rockColors.length)], roughness: 0.95, metalness: 0.05, flatShading: true
      }));
      m.userData.pick = { type: "person", key: p.key, label: p.name, sub: "No contribution role", status: p.status, active: true };
      beltGroup.add(m);
      meshCount++;
      pickables.push(m);
      rocks.push({ mesh: m, r: r, a: rnd() * Math.PI * 2, w: 46 / Math.pow(r, 1.5), y: (rnd() - 0.5) * 2.4 });
    });
    // Dust in the belt.
    var dustN = 1600;
    var dPos = new Float32Array(dustN * 3);
    for (var d = 0; d < dustN; d++) {
      var da = rnd() * Math.PI * 2, dr = beltInner - 1 + rnd() * (beltOuter - beltInner + 2);
      dPos[d * 3] = Math.cos(da) * dr; dPos[d * 3 + 1] = (rnd() - 0.5) * 1.6; dPos[d * 3 + 2] = Math.sin(da) * dr;
    }
    var dustGeo = new THREE.BufferGeometry();
    dustGeo.setAttribute("position", new THREE.Float32BufferAttribute(dPos, 3));
    scene.add(new THREE.Points(dustGeo, new THREE.PointsMaterial({ size: 0.35, color: 0xB7C2D9, transparent: true, opacity: 0.55, depthWrite: false })));

    // ---------- comet (honorary mention) ----------
    var cometTilt = null, cometGroup = null, cometM = 0, trailPos = null, trailN = 140;
    if (comet) {
      cometTilt = new THREE.Group();
      cometTilt.rotation.x = 0.24;
      cometTilt.rotation.z = 0.4;
      scene.add(cometTilt);
      cometGroup = new THREE.Group();
      cometTilt.add(cometGroup);

      var nuc = new THREE.Mesh(new THREE.IcosahedronGeometry(0.9, 1),
        new THREE.MeshStandardMaterial({ color: 0xC4CEDD, roughness: 0.9, flatShading: true, emissive: COMET_HEX, emissiveIntensity: 0.55 }));
      nuc.userData.pick = { type: "comet", label: comet.name, sub: comet.role, status: "Honorary mention", active: true };
      cometGroup.add(nuc);
      meshCount++;
      pickables.push(nuc);
      cometGroup.add(glowSprite([[0, "rgba(255,255,255,1)"], [0.3, "rgba(255,0,136,0.8)"], [1, "rgba(255,0,136,0)"]], 9, 0.95, 0xFFFFFF));
      cometGroup.add(glowSprite([[0, "rgba(0,240,255,0.5)"], [1, "rgba(0,240,255,0)"]], 18, 0.35, 0xFFFFFF));

      // Drawn orbit: the ellipse with the Sun at its focus.
      var ePts = [];
      for (var e = 0; e <= 240; e++) {
        var E = (e / 240) * Math.PI * 2;
        ePts.push(new THREE.Vector3(cometA * (Math.cos(E) - cometE), 0, cometB * Math.sin(E)));
      }
      cometTilt.add(new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints(ePts),
        new THREE.LineBasicMaterial({ color: COMET_HEX, transparent: true, opacity: 0.35 })));
      orbitCount++;

      // Dust trail: newest point first, colour fades from pink to cyan and out.
      trailPos = new Float32Array(trailN * 3);
      var trailCol = new Float32Array(trailN * 3);
      var cPink = new THREE.Color(COMET_HEX), cCyan = new THREE.Color(COMET_CYAN);
      for (var t = 0; t < trailN; t++) {
        var f = t / trailN;
        var col = cPink.clone().lerp(cCyan, f).multiplyScalar(1 - f * 0.85);
        trailCol[t * 3] = col.r; trailCol[t * 3 + 1] = col.g; trailCol[t * 3 + 2] = col.b;
      }
      var tGeo = new THREE.BufferGeometry();
      tGeo.setAttribute("position", new THREE.BufferAttribute(trailPos, 3));
      tGeo.setAttribute("color", new THREE.BufferAttribute(trailCol, 3));
      cometTilt.add(new THREE.Points(tGeo, new THREE.PointsMaterial({
        size: 2.4, vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false
      })));
      labelItems.push({ obj: nuc, text: comet.name, cls: "comet" });
    }

    // Label elements (projected to the screen every frame).
    labelItems.forEach(function (it) {
      var div = document.createElement("div");
      div.className = "solar-label " + it.cls;
      div.textContent = it.text;
      div.style.position = "absolute";
      div.style.left = "0"; div.style.top = "0";
      labelLayer.appendChild(div);
      it.el = div;
    });

    function frameCamera() {
      // Frame the whole system from far enough away to read it at a glance (same ratio as the reference page).
      var D = sceneRadius * 1.9;
      camera.position.set(0, D * 0.46, D * 0.89);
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
        obj: obj, dist: Math.max(3.5, radius * 7), t: 0,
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
        trailPos.copyWithin(3, 0, (trailN - 1) * 3);
        trailPos[0] = x; trailPos[1] = 0; trailPos[2] = z;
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

  var api = { createSolar: createSolar, TONE_COLOR: TONE_COLOR, sizeOf: sizeOf };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.Solar = api;
})(typeof window !== "undefined" ? window : globalThis);
