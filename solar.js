/* ==========================================================================
   AI&DATA Contribution Map - 3D solar system (Three.js r128)
   The org structure is the solar system:
     sun      = AI&Data Offering Lead
     planets  = MOLs and enablers (depth 1)
     moons    = Tech Growth Leaders, champions, leaders (depth 2)
     satellites = coordinators and KLs (depth 3+)
   Each node orbits its parent. Unassigned positions are wireframe ghosts;
   inactive people are dimmed. Uses only the model; no personal data is stored here.
   ========================================================================== */
(function (root) {
  "use strict";

  var TONE_COLOR = {
    offering: 0x7FD3FF, mol: 0x0062E6, enabler: 0x0AA3A9, tgl: 0x4F8BFF,
    kl: 0x8DA2C0, coord: 0x3DD06A, champion: 0x7FE0D8, lead: 0x2BB8C0, role: 0x0062E6
  };
  var SIZE_BY_DEPTH = [1.7, 0.72, 0.4, 0.26, 0.18];

  function sizeOf(depth) { return SIZE_BY_DEPTH[Math.min(depth, SIZE_BY_DEPTH.length - 1)]; }

  // Create a soft radial glow texture (canvas) for the sun and stars.
  function glowTexture(THREE) {
    var c = document.createElement("canvas");
    c.width = c.height = 128;
    var g = c.getContext("2d");
    var grd = g.createRadialGradient(64, 64, 0, 64, 64, 64);
    grd.addColorStop(0, "rgba(255,255,255,1)");
    grd.addColorStop(0.3, "rgba(127,211,255,0.55)");
    grd.addColorStop(1, "rgba(0,98,230,0)");
    g.fillStyle = grd;
    g.fillRect(0, 0, 128, 128);
    return new THREE.CanvasTexture(c);
  }

  /**
   * Build the scene.
   * opts: { container, model, THREE, onSelect(nodeId), onHover(nodeId|null) }
   * Returns a controller: { setActive, setSpeed, setLabels, reset, resize, dispose }
   */
  function createSolar(opts) {
    var THREE = opts.THREE;
    var container = opts.container;
    var model = opts.model;
    var nodes = model.nodes;

    var renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    container.innerHTML = "";
    container.appendChild(renderer.domElement);

    var scene = new THREE.Scene();
    var camera = new THREE.PerspectiveCamera(50, 1, 0.1, 500);
    camera.position.set(0, 18, 26);
    camera.lookAt(0, 0, 0);

    scene.add(new THREE.AmbientLight(0x88a8d8, 0.55));
    var sunLight = new THREE.PointLight(0xffffff, 1.6, 0);
    scene.add(sunLight);

    // Stars
    var starGeo = new THREE.BufferGeometry();
    var starPos = [];
    for (var s = 0; s < 1400; s++) {
      var r = 120 + Math.random() * 90;
      var th = Math.random() * Math.PI * 2;
      var ph = Math.acos(2 * Math.random() - 1);
      starPos.push(r * Math.sin(ph) * Math.cos(th), r * Math.cos(ph), r * Math.sin(ph) * Math.sin(th));
    }
    starGeo.setAttribute("position", new THREE.Float32BufferAttribute(starPos, 3));
    scene.add(new THREE.Points(starGeo, new THREE.PointsMaterial({ color: 0xffffff, size: 0.7, transparent: true, opacity: 0.75 })));

    var glowTex = glowTexture(THREE);
    var labelLayer = document.createElement("div");
    labelLayer.className = "solar-labels";
    container.appendChild(labelLayer);

    // ---- build the hierarchy ----
    var meshes = [];          // clickable bodies
    var byMesh = new Map();   // mesh -> node id
    var anim = [];            // { orbit, speed }
    var labelEls = {};        // node id -> element

    function makeBody(n, radius) {
      var placed = !!n.person;
      var active = placed ? !!n.person.active : false;
      var color = TONE_COLOR[n.tone] || 0x0062E6;
      var geo = new THREE.SphereGeometry(radius, 32, 24);
      var mat;
      if (!placed) {
        mat = new THREE.MeshBasicMaterial({ color: 0x8DA2C0, wireframe: true, transparent: true, opacity: 0.55 });
      } else {
        mat = new THREE.MeshStandardMaterial({
          color: color, emissive: color, emissiveIntensity: active ? 0.28 : 0.06,
          roughness: 0.55, metalness: 0.1, transparent: !active, opacity: active ? 1 : 0.4
        });
      }
      var mesh = new THREE.Mesh(geo, mat);
      meshes.push(mesh);
      return mesh;
    }

    // Sun
    var sunNode = nodes[0];
    var sunOrbit = new THREE.Group();
    scene.add(sunOrbit);
    var sunBody = makeBody(sunNode, sizeOf(0));
    sunBody.material = new THREE.MeshBasicMaterial({ color: 0x7FD3FF });
    sunOrbit.add(sunBody);
    byMesh.set(sunBody, sunNode.id);
    var sunGlow = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: 0x7FD3FF, transparent: true, opacity: 0.8, depthWrite: false }));
    sunGlow.scale.set(7.5, 7.5, 1);
    sunOrbit.add(sunGlow);
    nodes[0]._body = sunBody;
    nodes[0]._orbit = sunOrbit;

    // Place children around their parent, recursively.
    function place(n) {
      var kids = n.childIds;
      var depth = n.depth;
      var parentBody = n._body;
      var parentSize = sizeOf(depth);
      kids.forEach(function (cid, i) {
        var c = nodes[cid];
        var r;
        if (depth === 0) {
          r = 8.2;                                   // planets ring
        } else {
          r = parentSize * 2.3 + 1.1 + (i % 2) * 0.55 + Math.min(kids.length, 10) * 0.05;
        }
        var orbit = new THREE.Group();
        parentBody.add(orbit);
        var body = makeBody(c, sizeOf(c.depth));
        body.position.set(r, 0, 0);
        orbit.add(body);
        byMesh.set(body, c.id);
        c._body = body;
        c._orbit = orbit;

        // orbit path (drawn in the parent's frame)
        var ring = new THREE.LineLoop(
          new THREE.BufferGeometry().setFromPoints(
            Array.from({ length: 128 }, function (_, k) {
              var a = (k / 128) * Math.PI * 2;
              return new THREE.Vector3(Math.cos(a) * r, 0, Math.sin(a) * r);
            })),
          new THREE.LineBasicMaterial({ color: 0x3D5A8A, transparent: true, opacity: depth === 0 ? 0.45 : 0.22 })
        );
        parentBody.add(ring);

        // starting angle spreads siblings evenly
        var angle = (i / Math.max(kids.length, 1)) * Math.PI * 2 + (depth === 0 ? 0 : i * 0.37);
        orbit.rotation.y = angle;

        // angular speed: faster for closer orbits
        var w = depth === 0 ? 0.16 : 0.55 / Math.sqrt(r);
        anim.push({ orbit: orbit, w: w * (depth === 0 ? 1 : 1) });

        if (c.childIds.length) place(c);
      });
    }
    place(sunNode);

    // Labels for sun and planets (projected each frame)
    nodes.forEach(function (n) {
      if (n.depth > 1) return;
      var el = document.createElement("span");
      el.className = "solar-label" + (n.person ? "" : " vacant");
      el.textContent = n.depth === 0 ? "AI&Data Lead" : shortTitle(n);
      labelLayer.appendChild(el);
      labelEls[n.id] = el;
    });

    function shortTitle(n) {
      var t = n.title.replace(/\s*·.*$/, "");
      return t.length > 26 ? t.slice(0, 24) + "…" : t;
    }

    // ---- interaction ----
    var raycaster = new THREE.Raycaster();
    var mouse = new THREE.Vector2(-9, -9);
    var hovered = null;
    var pointerDown = null;

    var controls = null;
    if (THREE.OrbitControls) {
      controls = new THREE.OrbitControls(camera, renderer.domElement);
      controls.enableDamping = true;
      controls.dampingFactor = 0.08;
      controls.minDistance = 6;
      controls.maxDistance = 70;
      controls.target.set(0, 0, 0);
    }

    function pick(ev) {
      var rect = renderer.domElement.getBoundingClientRect();
      mouse.x = ((ev.clientX - rect.left) / rect.width) * 2 - 1;
      mouse.y = -((ev.clientY - rect.top) / rect.height) * 2 + 1;
      raycaster.setFromCamera(mouse, camera);
      var hit = raycaster.intersectObjects(meshes, false)[0];
      return hit ? byMesh.get(hit.object) : null;
    }

    function onMove(ev) {
      var id = pick(ev);
      if (id !== hovered) {
        hovered = id;
        renderer.domElement.style.cursor = id === null ? "grab" : "pointer";
        if (opts.onHover) opts.onHover(id, ev);
      } else if (id !== null && opts.onHover) {
        opts.onHover(id, ev);
      }
    }
    function onDown(ev) { pointerDown = { x: ev.clientX, y: ev.clientY }; }
    function onUp(ev) {
      if (!pointerDown) return;
      var moved = Math.hypot(ev.clientX - pointerDown.x, ev.clientY - pointerDown.y);
      pointerDown = null;
      if (moved > 5) return;   // it was a drag, not a click
      var id = pick(ev);
      if (id !== null && opts.onSelect) opts.onSelect(id);
    }
    function onLeave() { hovered = null; if (opts.onHover) opts.onHover(null); }

    var el = renderer.domElement;
    el.addEventListener("pointermove", onMove);
    el.addEventListener("pointerdown", onDown);
    el.addEventListener("pointerup", onUp);
    el.addEventListener("pointerleave", onLeave);

    // ---- state & loop ----
    var state = { active: false, speed: 1, labels: true, running: true, raf: null, last: 0 };

    function resize() {
      var w = container.clientWidth || 800;
      var h = container.clientHeight || 600;
      renderer.setSize(w, h, false);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
    }

    function project() {
      if (!state.labels) {
        Object.keys(labelEls).forEach(function (k) { labelEls[k].style.display = "none"; });
        return;
      }
      var w = container.clientWidth, h = container.clientHeight;
      nodes.forEach(function (n) {
        var el2 = labelEls[n.id];
        if (!el2 || !n._body) return;
        var v = new THREE.Vector3();
        n._body.getWorldPosition(v);
        v.project(camera);
        var behind = v.z > 1;
        el2.style.display = behind ? "none" : "block";
        el2.style.transform = "translate(" + ((v.x * 0.5 + 0.5) * w) + "px," + ((-v.y * 0.5 + 0.5) * h) + "px)";
      });
    }

    function frame(now) {
      state.raf = requestAnimationFrame(frame);
      if (!state.active) return;
      var dt = Math.max(0, Math.min((now - state.last) / 1000, 0.05));
      state.last = now;
      if (state.running) {
        anim.forEach(function (a) { a.orbit.rotation.y += a.w * dt * state.speed; });
        sunBody.rotation.y += 0.05 * dt;
      }
      if (controls) controls.update();
      renderer.render(scene, camera);
      project();
    }

    return {
      start: function () {
        resize();
        state.active = true;
        state.last = performance.now();
        if (!state.raf) state.raf = requestAnimationFrame(frame);
      },
      setActive: function (v) {
        state.active = !!v;
        if (v) { resize(); state.last = performance.now(); }
      },
      setSpeed: function (v) { state.speed = v; },
      setRunning: function (v) { state.running = !!v; },
      setLabels: function (v) {
        state.labels = !!v;
        labelLayer.style.display = v ? "block" : "none";
      },
      reset: function () {
        camera.position.set(0, 18, 26);
        if (controls) { controls.target.set(0, 0, 0); controls.update(); }
      },
      resize: resize,
      dispose: function () {
        cancelAnimationFrame(state.raf);
        el.removeEventListener("pointermove", onMove);
        el.removeEventListener("pointerdown", onDown);
        el.removeEventListener("pointerup", onUp);
        el.removeEventListener("pointerleave", onLeave);
        renderer.dispose();
        container.innerHTML = "";
      },
      _meshCount: meshes.length,
      _orbitCount: anim.length
    };
  }

  var api = { createSolar: createSolar, TONE_COLOR: TONE_COLOR, sizeOf: sizeOf };
  root.Solar = api;
  if (typeof module !== "undefined" && module.exports) module.exports = api;
})(typeof window !== "undefined" ? window : globalThis);
