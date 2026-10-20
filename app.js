/* ==========================================================================
   AI & DATA GALAXY 3D - THREE.JS INTERACTIVE SOLAR SYSTEM (PARTICLE RENDERING)
   - Sin oscurecimiento en Zoom Out (fondo estelar nítido, sin niebla agresiva)
   - Renderizado y texturizado estilo nube de partículas cósmicas (Point Clouds & Glow Shaders)
   - Control dinámico de velocidad de giro orbital
   - Inclusión de Cometa Pamela Esquivel con estela luminosa
   - Branding oficial KEI (Knowledge Exchange Intranet)
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {
  const data = window.OFFERING_DATA;
  if (!data || !data.solar3d) {
    console.error("OFFERING_DATA.solar3d no encontrado");
    return;
  }

  // Inicializar Lucide Icons
  if (window.lucide) {
    window.lucide.createIcons();
  }

  // Variables de Estado 3D y UI
  let currentView = 'solar3d';
  let isRotating = true;
  let showOrbits = true;
  let showLabels = true;
  let speedMultiplier = 0.5; // Velocidad pausada por defecto
  let selectedNode = null;
  let soundEnabled = false;

  const container = document.getElementById('webgl-container');
  let width = window.innerWidth;
  let height = window.innerHeight;

  // ==========================================================================
  // 1. ESCENA, CÁMARA Y RENDERER (SIN OSCURECIMIENTO AL HACER ZOOM OUT)
  // ==========================================================================
  const scene = new THREE.Scene();
  // SIN NIEBLA OSCURA: Mantenemos el espacio brillante, claro y con visibilidad total
  scene.fog = null;

  const camera = new THREE.PerspectiveCamera(45, width / height, 1, 12000);
  camera.position.set(0, 360, 720);

  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: "high-performance" });
  renderer.setSize(width, height);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.35;
  container.appendChild(renderer.domElement);

  // OrbitControls 3D
  const controls = new THREE.OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.dampingFactor = 0.05;
  controls.maxDistance = 4500;
  controls.minDistance = 60;
  controls.target.set(0, 0, 0);

  // Iluminación Cósmica
  const ambientLight = new THREE.AmbientLight(0x475569, 1.8);
  scene.add(ambientLight);

  const sunLight = new THREE.PointLight(0xfff7ed, 4.0, 4500, 0.4);
  sunLight.position.set(0, 0, 0);
  scene.add(sunLight);

  const sunGlowLight = new THREE.PointLight(0xfacc15, 2.5, 2000, 0.8);
  sunGlowLight.position.set(0, 0, 0);
  scene.add(sunGlowLight);

  // ==========================================================================
  // 2. TEXTURIZADOR PROCEDURAL DE PARTÍCULAS (CANVAS TEXTURE GLOW)
  // ==========================================================================
  // Genera un mapa circular con gradiente suave para que cada partícula sea una esfera de luz
  function generateParticleTexture() {
    const canvas = document.createElement('canvas');
    canvas.width = 64;
    canvas.height = 64;
    const ctx = canvas.getContext('2d');
    const grad = ctx.createRadialGradient(32, 32, 0, 32, 32, 32);
    grad.addColorStop(0, 'rgba(255, 255, 255, 1)');
    grad.addColorStop(0.3, 'rgba(255, 255, 255, 0.8)');
    grad.addColorStop(0.6, 'rgba(255, 255, 255, 0.3)');
    grad.addColorStop(1, 'rgba(255, 255, 255, 0)');
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, 64, 64);
    return new THREE.CanvasTexture(canvas);
  }

  const particleTexture = generateParticleTexture();

  // Helper para construir un astro como Nube de Partículas Celestes
  function createParticlePlanet(radius, colorHex, particleCount = 600, pointSize = 3.5) {
    const group = new THREE.Group();

    // 1. Núcleo sólido interior semitransparente
    const coreGeo = new THREE.SphereGeometry(radius * 0.75, 32, 32);
    const coreMat = new THREE.MeshBasicMaterial({
      color: new THREE.Color(colorHex),
      transparent: true,
      opacity: 0.35
    });
    const coreMesh = new THREE.Mesh(coreGeo, coreMat);
    group.add(coreMesh);

    // 2. Nube esférica de partículas superficiales (Point Cloud)
    const pointsGeo = new THREE.BufferGeometry();
    const positions = new Float32Array(particleCount * 3);
    const colors = new Float32Array(particleCount * 3);
    const baseColor = new THREE.Color(colorHex);

    for (let i = 0; i < particleCount; i++) {
      // Distribución Fibonacci en la superficie de la esfera con ligera variación de radio
      const phi = Math.acos(-1 + (2 * i) / particleCount);
      const theta = Math.sqrt(particleCount * Math.PI) * phi;
      const r = radius * (0.9 + Math.random() * 0.2);

      positions[i * 3] = r * Math.sin(phi) * Math.cos(theta);
      positions[i * 3 + 1] = r * Math.cos(phi);
      positions[i * 3 + 2] = r * Math.sin(phi) * Math.sin(theta);

      // Variación sutil de color
      const c = baseColor.clone().offsetHSL(0, 0, (Math.random() - 0.5) * 0.2);
      colors[i * 3] = c.r;
      colors[i * 3 + 1] = c.g;
      colors[i * 3 + 2] = c.b;
    }

    pointsGeo.setAttribute('position', new THREE.BufferAttribute(positions, 3));
    pointsGeo.setAttribute('color', new THREE.BufferAttribute(colors, 3));

    const pointsMat = new THREE.PointsMaterial({
      size: pointSize,
      map: particleTexture,
      vertexColors: true,
      transparent: true,
      opacity: 0.85,
      blending: THREE.AdditiveBlending,
      depthWrite: false
    });

    const pointsMesh = new THREE.Points(pointsGeo, pointsMat);
    group.add(pointsMesh);

    // 3. Esfera de colisión invisible para clics exactos de raycasting
    const hitGeo = new THREE.SphereGeometry(radius * 1.25, 16, 16);
    const hitMat = new THREE.MeshBasicMaterial({ visible: false });
    const hitMesh = new THREE.Mesh(hitGeo, hitMat);
    group.add(hitMesh);

    return { group, pointsMesh, hitMesh };
  }

  // ==========================================================================
  // 3. FONDO ESTELAR PROFUNDO (3500 ESTRELLAS BRILLANTES)
  // ==========================================================================
  function createDeepStarfield() {
    const starCount = 3800;
    const geometry = new THREE.BufferGeometry();
    const positions = new Float32Array(starCount * 3);
    const colors = new Float32Array(starCount * 3);

    const palette = [
      new THREE.Color(0xffffff),
      new THREE.Color(0x38bdf8),
      new THREE.Color(0xa7f3d0),
      new THREE.Color(0xfef08a),
      new THREE.Color(0xfbcfe8)
    ];

    for (let i = 0; i < starCount; i++) {
      const r = THREE.MathUtils.randFloat(900, 4800);
      const theta = THREE.MathUtils.randFloat(0, Math.PI * 2);
      const phi = THREE.MathUtils.randFloat(0, Math.PI);

      positions[i * 3] = r * Math.sin(phi) * Math.cos(theta);
      positions[i * 3 + 1] = r * Math.sin(phi) * Math.sin(theta);
      positions[i * 3 + 2] = r * Math.cos(phi);

      const col = palette[Math.floor(Math.random() * palette.length)];
      colors[i * 3] = col.r;
      colors[i * 3 + 1] = col.g;
      colors[i * 3 + 2] = col.b;
    }

    geometry.setAttribute('position', new THREE.BufferAttribute(positions, 3));
    geometry.setAttribute('color', new THREE.BufferAttribute(colors, 3));

    const material = new THREE.PointsMaterial({
      size: 3.5,
      map: particleTexture,
      vertexColors: true,
      transparent: true,
      opacity: 0.9,
      blending: THREE.AdditiveBlending,
      depthWrite: false
    });

    const starfield = new THREE.Points(geometry, material);
    scene.add(starfield);
    return starfield;
  }

  const starfield = createDeepStarfield();

  // ==========================================================================
  // 4. SOL CENTRAL (IVAN VELAZCO) EN NUBE DE PARTÍCULAS DORADAS
  // ==========================================================================
  const interactiveObjects = [];
  const celestialNodesMap = new Map();
  const allLabels = [];

  const sunData = data.solar3d;
  const sunRadius = sunData.size || 44;

  const { group: sunGroup, pointsMesh: sunPoints, hitMesh: sunHit } = createParticlePlanet(
    sunRadius,
    '#facc15',
    1800,
    5.5
  );
  scene.add(sunGroup);

  // Corona / Halo solar expansivo
  const sunCoronaGeo = new THREE.SphereGeometry(sunRadius * 1.5, 32, 32);
  const sunCoronaMat = new THREE.MeshBasicMaterial({
    color: 0xf59e0b,
    transparent: true,
    opacity: 0.18,
    side: THREE.BackSide,
    blending: THREE.AdditiveBlending
  });
  const sunCoronaMesh = new THREE.Mesh(sunCoronaGeo, sunCoronaMat);
  sunGroup.add(sunCoronaMesh);

  // Metadata y raycast
  sunHit.userData = { ...sunData, group: sunGroup, isSun: true };
  interactiveObjects.push(sunHit);
  celestialNodesMap.set(sunData.id, sunHit);

  // ==========================================================================
  // 5. HELPER PARA ETIQUETAS DE TEXTO HUD (SPRITES DE ALTA RESOLUCIÓN)
  // ==========================================================================
  function createPillSprite(badgeCode, name, title, borderColorHex) {
    const canvas = document.createElement('canvas');
    canvas.width = 512;
    canvas.height = 160;
    const ctx = canvas.getContext('2d');

    // Fondo estilo pill translúcido
    ctx.fillStyle = 'rgba(7, 13, 30, 0.88)';
    ctx.roundRect(14, 18, 484, 124, 26);
    ctx.fill();
    ctx.lineWidth = 4;
    ctx.strokeStyle = borderColorHex || '#00a3e0';
    ctx.stroke();

    // Badge circular a la izquierda
    ctx.beginPath();
    ctx.arc(60, 80, 32, 0, Math.PI * 2);
    ctx.fillStyle = borderColorHex || '#00a3e0';
    ctx.fill();

    // Texto del badge
    ctx.fillStyle = '#000000';
    ctx.font = 'bold 24px "Space Grotesk", monospace';
    ctx.textAlign = 'center';
    ctx.fillText(badgeCode || 'RO', 60, 88);

    // Nombre principal
    ctx.fillStyle = '#ffffff';
    ctx.font = 'bold 34px "Plus Jakarta Sans", sans-serif';
    ctx.textAlign = 'left';
    ctx.fillText(name, 110, 68);

    // Rol / Subtítulo
    ctx.fillStyle = '#94a3b8';
    ctx.font = '600 22px "Plus Jakarta Sans", sans-serif';
    const sub = title.length > 28 ? title.substring(0, 26) + '...' : title;
    ctx.fillText(sub, 110, 110);

    const texture = new THREE.CanvasTexture(canvas);
    const spriteMat = new THREE.SpriteMaterial({
      map: texture,
      transparent: true,
      depthTest: false,
      depthWrite: false
    });
    const sprite = new THREE.Sprite(spriteMat);
    sprite.scale.set(44, 13.8, 1);
    allLabels.push(sprite);
    return sprite;
  }

  // Label del Sol
  const sunSprite = createPillSprite(sunData.code, 'Ivan Velazco', 'AI&Data Offering Lead', '#facc15');
  sunSprite.position.set(0, sunRadius + 22, 0);
  sunGroup.add(sunSprite);

  // ==========================================================================
  // 6. GENERACIÓN DE ÓRBITAS, PLANETAS GIGANTES Y LÍDERES FUNCIONALES
  // ==========================================================================
  const orbitPivots = [];
  const orbitRingsGroup = new THREE.Group();
  scene.add(orbitRingsGroup);

  function createOrbitRingLine(radius, colorHex = '#ffffff', opacity = 0.16) {
    const segments = 160;
    const ringGeo = new THREE.BufferGeometry();
    const positions = new Float32Array((segments + 1) * 3);

    for (let i = 0; i <= segments; i++) {
      const theta = (i / segments) * Math.PI * 2;
      positions[i * 3] = Math.cos(theta) * radius;
      positions[i * 3 + 1] = 0;
      positions[i * 3 + 2] = Math.sin(theta) * radius;
    }

    ringGeo.setAttribute('position', new THREE.BufferAttribute(positions, 3));
    const ringMat = new THREE.LineBasicMaterial({
      color: new THREE.Color(colorHex),
      transparent: true,
      opacity: opacity
    });
    const line = new THREE.Line(ringGeo, ringMat);
    orbitRingsGroup.add(line);
    return line;
  }

  // Anillos de partículas estilo Saturno
  function createParticleRing(parentGroup, innerR, outerR, colorHex, particleCount = 450) {
    const geo = new THREE.BufferGeometry();
    const pos = new Float32Array(particleCount * 3);
    const col = new Float32Array(particleCount * 3);
    const baseColor = new THREE.Color(colorHex);

    for (let i = 0; i < particleCount; i++) {
      const theta = Math.random() * Math.PI * 2;
      const r = THREE.MathUtils.randFloat(innerR, outerR);
      pos[i * 3] = Math.cos(theta) * r;
      pos[i * 3 + 1] = (Math.random() - 0.5) * 2;
      pos[i * 3 + 2] = Math.sin(theta) * r;

      col[i * 3] = baseColor.r;
      col[i * 3 + 1] = baseColor.g;
      col[i * 3 + 2] = baseColor.b;
    }

    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geo.setAttribute('color', new THREE.BufferAttribute(col, 3));

    const mat = new THREE.PointsMaterial({
      size: 2.8,
      map: particleTexture,
      vertexColors: true,
      transparent: true,
      opacity: 0.65,
      blending: THREE.AdditiveBlending,
      depthWrite: false
    });

    const ringPoints = new THREE.Points(geo, mat);
    ringPoints.rotation.x = Math.PI / 2.3;
    parentGroup.add(ringPoints);
  }

  // Helper para construir un Planeta en el Universo
  function buildParticleSystemPlanet(node, isMajorGiant = false) {
    const pivot = new THREE.Group();
    scene.add(pivot);

    // Trazar línea de órbita concéntrica alrededor del Sol
    createOrbitRingLine(node.orbitDist, node.color, isMajorGiant ? 0.25 : 0.14);

    // Construir planeta con nube de partículas
    const pRadius = node.size || 20;
    const pCount = isMajorGiant ? 1000 : 500;
    const { group: planetGroup, pointsMesh: pPoints, hitMesh: pHit } = createParticlePlanet(
      pRadius,
      node.color,
      pCount,
      isMajorGiant ? 4.2 : 3.2
    );

    // Posición inicial desfasada en ángulo
    const startAngle = Math.random() * Math.PI * 2;
    planetGroup.position.set(
      Math.cos(startAngle) * node.orbitDist,
      (Math.random() - 0.5) * 12,
      Math.sin(startAngle) * node.orbitDist
    );
    pivot.add(planetGroup);

    // Anillo si es un MOL gigante
    if (node.ring) {
      createParticleRing(planetGroup, pRadius * 1.35, pRadius * 2.2, node.color, 500);
    }

    // Label flotante
    const sprite = createPillSprite(node.code, node.name, node.title, node.color);
    sprite.position.set(0, pRadius + 18, 0);
    planetGroup.add(sprite);

    // Metadata y raycast
    pHit.userData = { ...node, group: planetGroup, isMajorGiant };
    interactiveObjects.push(pHit);
    celestialNodesMap.set(node.id, pHit);

    orbitPivots.push({
      group: pivot,
      baseSpeed: node.orbitSpeed || 0.005,
      planetGroup: planetGroup
    });

    // ------------------------------------------------------------------------
    // CONSTRUIR SATÉLITES / LUNAS QUE ORBITAN A ESTE PLANETA
    // ------------------------------------------------------------------------
    const satellites = node.satellites || [];
    satellites.forEach((sat, sIdx) => {
      const satPivot = new THREE.Group();
      planetGroup.add(satPivot);

      const satDist = pRadius * 1.3 + (sIdx + 1) * 16;
      const sRadius = sat.size || 8;
      const { group: satGroup, hitMesh: sHit } = createParticlePlanet(sRadius, sat.color || '#38bdf8', 250, 2.5);

      const satAngle = (sIdx / satellites.length) * Math.PI * 2;
      satGroup.position.set(
        Math.cos(satAngle) * satDist,
        (Math.random() - 0.5) * 6,
        Math.sin(satAngle) * satDist
      );
      satPivot.add(satGroup);

      // Label satélite
      const sSprite = createPillSprite(sat.code, sat.name, sat.title, sat.color);
      sSprite.scale.set(30, 9.5, 1);
      sSprite.position.set(0, sRadius + 12, 0);
      satGroup.add(sSprite);

      sHit.userData = { ...sat, group: satGroup, parentPlanet: node };
      interactiveObjects.push(sHit);
      celestialNodesMap.set(sat.id, sHit);

      orbitPivots.push({
        group: satPivot,
        baseSpeed: 0.015 + sIdx * 0.004,
        planetGroup: satGroup
      });

      // Lunas menores de nivel 3 (Coordinadores / KLs)
      const moons = sat.moons || [];
      moons.forEach((moon, mIdx) => {
        const moonPivot = new THREE.Group();
        satGroup.add(moonPivot);

        const moonDist = sRadius * 1.2 + (mIdx + 1) * 8;
        const mRadius = moon.size || 5;
        const { group: moonGroup, hitMesh: mHit } = createParticlePlanet(mRadius, moon.color || '#ade8f4', 120, 2.0);

        const moonAngle = (mIdx / moons.length) * Math.PI * 2;
        moonGroup.position.set(Math.cos(moonAngle) * moonDist, 0, Math.sin(moonAngle) * moonDist);
        moonPivot.add(moonGroup);

        mHit.userData = { ...moon, group: moonGroup, parentSatellite: sat };
        interactiveObjects.push(mHit);
        celestialNodesMap.set(moon.id, mHit);

        orbitPivots.push({
          group: moonPivot,
          baseSpeed: 0.03 + mIdx * 0.008,
          planetGroup: moonGroup
        });
      });
    });
  }

  // Construir los 3 PLANETAS GIGANTES (MOLs)
  data.solar3d.majorPlanets.forEach(mol => buildParticleSystemPlanet(mol, true));

  // Construir los 5 LÍDERES FUNCIONALES DIRECTOS
  data.solar3d.functionalPlanets.forEach(func => buildParticleSystemPlanet(func, false));

  // ==========================================================================
  // 7. COMETA ELÍPTICO: PAMELA ESQUIVEL (EVALUATOR & PARTNER STRATEGIC)
  // ==========================================================================
  // Tal como se observa en la referencia visual, un cometa luminoso con estela
  const cometPivot = new THREE.Group();
  scene.add(cometPivot);

  const cometRadius = 13;
  const { group: cometGroup, hitMesh: cometHit } = createParticlePlanet(
    cometRadius,
    '#f43f5e',
    650,
    3.8
  );

  // Label del Cometa con estilo vibrante magenta
  const cometSprite = createPillSprite('PE', 'Pamela Esquivel', 'Cometa - Evaluator & Partner', '#f43f5e');
  cometSprite.position.set(0, cometRadius + 16, 0);
  cometGroup.add(cometSprite);

  // Estela de partículas luminosas del cometa (Tail)
  const tailCount = 200;
  const tailGeo = new THREE.BufferGeometry();
  const tailPos = new Float32Array(tailCount * 3);
  const tailCol = new Float32Array(tailCount * 3);
  const tailBaseCol = new THREE.Color('#fb7185');

  for (let i = 0; i < tailCount; i++) {
    const t = i / tailCount;
    tailPos[i * 3] = -t * 140; // Estela hacia atrás
    tailPos[i * 3 + 1] = (Math.random() - 0.5) * 6;
    tailPos[i * 3 + 2] = (Math.random() - 0.5) * 10;

    tailCol[i * 3] = tailBaseCol.r;
    tailCol[i * 3 + 1] = tailBaseCol.g;
    tailCol[i * 3 + 2] = tailBaseCol.b;
  }
  tailGeo.setAttribute('position', new THREE.BufferAttribute(tailPos, 3));
  tailGeo.setAttribute('color', new THREE.BufferAttribute(tailCol, 3));

  const tailMat = new THREE.PointsMaterial({
    size: 4.5,
    map: particleTexture,
    vertexColors: true,
    transparent: true,
    opacity: 0.75,
    blending: THREE.AdditiveBlending,
    depthWrite: false
  });
  const cometTail = new THREE.Points(tailGeo, tailMat);
  cometGroup.add(cometTail);

  cometPivot.add(cometGroup);

  // Datos de Pamela Esquivel para Raycast & Drawer
  cometHit.userData = {
    id: 'comet_pamela',
    name: 'Pamela Esquivel',
    title: 'Evaluator & Strategic Partner',
    tierName: 'Cometa Especial',
    code: 'PE',
    color: '#f43f5e',
    email: 'paesquivel@deloitte.com',
    location: 'ADMX Core',
    sapCategory: 'Gerente / Partner',
    desc: 'Líder clave y evaluadora estratégica histórica en la evolución de los roles de contribución, coaching y gobernanza de talento de AI&DATA.',
    allRoles: [
      { name: 'Evaluator & Partner', status: 'ACTIVE', type: 'Leadership', evaluator: 'Offering Board' },
      { name: 'G&D Strategy Partner', status: 'ACTIVE', type: 'Portfolio', evaluator: 'Ivan Velazco' }
    ],
    group: cometGroup
  };
  interactiveObjects.push(cometHit);
  celestialNodesMap.set('comet_pamela', cometHit);

  // Órbita elíptica del cometa
  let cometAngle = 0;

  // ==========================================================================
  // 8. BUCLE DE ANIMACIÓN Y RENDERIZADO 3D (CON VELOCIDAD CONTROLABLE)
  // ==========================================================================
  function animate() {
    requestAnimationFrame(animate);

    // Rotación del Sol y corona
    sunGroup.rotation.y += 0.003 * speedMultiplier;
    sunCoronaMesh.rotation.y -= 0.002 * speedMultiplier;

    // Deriva estelar suave
    starfield.rotation.y += 0.00015;

    // Rotación de los sistemas planetarios con velocidad ajustable
    if (isRotating && speedMultiplier > 0) {
      orbitPivots.forEach(p => {
        p.group.rotation.y += p.baseSpeed * speedMultiplier;
        if (p.planetGroup) {
          p.planetGroup.rotation.y += 0.006 * speedMultiplier;
        }
      });

      // Movimiento elíptico especial del Cometa Pamela Esquivel
      cometAngle += 0.005 * speedMultiplier;
      const cometA = 270; // Semieje mayor
      const cometB = 140; // Semieje menor
      cometGroup.position.set(
        Math.cos(cometAngle) * cometA,
        Math.sin(cometAngle * 2) * 18,
        Math.sin(cometAngle) * cometB
      );
      // Orientar estela hacia la tangente opuesta
      cometGroup.rotation.y = -cometAngle + Math.PI / 2;
    }

    controls.update();
    renderer.render(scene, camera);
  }

  animate();

  // ==========================================================================
  // 9. CONTROLES DE VELOCIDAD, ROTACIÓN Y ETIQUETAS
  // ==========================================================================
  const speedSlider = document.getElementById('speed-slider');
  const speedValText = document.getElementById('speed-val');

  speedSlider.addEventListener('input', (e) => {
    speedMultiplier = parseFloat(e.target.value);
    speedValText.textContent = `${speedMultiplier.toFixed(1)}x`;
  });

  const toggleOrbitBtn = document.getElementById('toggle-orbit-anim');
  toggleOrbitBtn.addEventListener('click', () => {
    isRotating = !isRotating;
    toggleOrbitBtn.classList.toggle('active', isRotating);
    toggleOrbitBtn.querySelector('span').textContent = isRotating ? 'Giro' : 'Pausa';
    playSound('toggle');
  });

  const toggleRingsBtn = document.getElementById('toggle-rings');
  toggleRingsBtn.addEventListener('click', () => {
    showOrbits = !showOrbits;
    orbitRingsGroup.visible = showOrbits;
    toggleRingsBtn.classList.toggle('active', showOrbits);
    playSound('toggle');
  });

  const toggleLabelsBtn = document.getElementById('toggle-labels');
  toggleLabelsBtn.addEventListener('click', () => {
    showLabels = !showLabels;
    allLabels.forEach(lbl => lbl.visible = showLabels);
    toggleLabelsBtn.classList.toggle('active', showLabels);
    playSound('toggle');
  });

  document.getElementById('reset-cam-btn').addEventListener('click', () => {
    camera.position.set(0, 360, 720);
    controls.target.set(0, 0, 0);
    playSound('whoosh');
  });

  // ==========================================================================
  // 10. INTERACCIÓN DE CLICS (RAYCASTING 3D CON VIAJE DE CÁMARA)
  // ==========================================================================
  const raycaster = new THREE.Raycaster();
  const mouse = new THREE.Vector2();

  function onPointerDown(event) {
    if (event.target.closest('.glass-header, .system-filter-bar, .glass-drawer, .modal-backdrop, .solar-hud')) {
      return;
    }

    mouse.x = (event.clientX / window.innerWidth) * 2 - 1;
    mouse.y = -(event.clientY / window.innerHeight) * 2 + 1;

    raycaster.setFromCamera(mouse, camera);
    const intersects = raycaster.intersectObjects(interactiveObjects, false);

    if (intersects.length > 0) {
      const targetMesh = intersects[0].object;
      const nodeData = targetMesh.userData;
      if (nodeData) {
        openNodeDrawer(nodeData);
        travelCameraToTarget(nodeData.group || targetMesh);
        playSound('click');
      }
    }
  }

  window.addEventListener('pointerdown', onPointerDown);

  function travelCameraToTarget(object3D) {
    const worldPos = new THREE.Vector3();
    object3D.getWorldPosition(worldPos);

    const targetCamPos = new THREE.Vector3()
      .copy(worldPos)
      .add(new THREE.Vector3(60, 45, 120));

    const startTime = performance.now();
    const duration = 1200;
    const initialCamPos = camera.position.clone();
    const initialControlsTarget = controls.target.clone();

    function updateCamera(now) {
      const elapsed = now - startTime;
      const progress = Math.min(elapsed / duration, 1);
      const ease = 1 - Math.pow(1 - progress, 3);

      camera.position.lerpVectors(initialCamPos, targetCamPos, ease);
      controls.target.lerpVectors(initialControlsTarget, worldPos, ease);

      if (progress < 1) {
        requestAnimationFrame(updateCamera);
      }
    }

    requestAnimationFrame(updateCamera);
    playSound('whoosh');
  }

  // ==========================================================================
  // 11. QUICK JUMP CHIPS
  // ==========================================================================
  document.querySelectorAll('#quick-jump-chips .chip').forEach(chip => {
    chip.addEventListener('click', () => {
      document.querySelectorAll('#quick-jump-chips .chip').forEach(c => c.classList.remove('active'));
      chip.classList.add('active');

      const targetId = chip.getAttribute('data-target');
      if (targetId === 'sun') {
        travelCameraToTarget(sunGroup);
      } else if (targetId === 'all_functional') {
        camera.position.set(0, 560, 720);
        controls.target.set(0, 0, 0);
      } else {
        const hit = celestialNodesMap.get(targetId);
        if (hit && hit.userData.group) {
          travelCameraToTarget(hit.userData.group);
        }
      }
      playSound('toggle');
    });
  });

  // ==========================================================================
  // 12. DRAWER LATERAL DE DETALLES
  // ==========================================================================
  const drawer = document.getElementById('node-drawer');
  const closeDrawerBtn = document.getElementById('close-drawer-btn');

  closeDrawerBtn.addEventListener('click', () => drawer.classList.remove('open'));

  function openNodeDrawer(node) {
    selectedNode = node;
    drawer.classList.add('open');

    document.getElementById('drawer-name').textContent = node.name;
    document.getElementById('drawer-title').textContent = node.title;
    document.getElementById('drawer-code-badge').textContent = node.code || 'RO';
    document.getElementById('drawer-type-badge').textContent = node.tierName || 'LÍDER';
    document.getElementById('drawer-orbit-level').textContent = node.isSun ? 'Sol Central del Universo' : (node.tierName || 'Astro en Órbita');

    const sphere = document.getElementById('drawer-planet-sphere');
    sphere.style.background = `radial-gradient(circle at 35% 35%, #fff 0%, ${node.color || '#00a3e0'} 65%, #0369a1 100%)`;
    sphere.style.boxShadow = `0 0 25px ${node.color || '#00a3e0'}`;

    document.getElementById('drawer-email').textContent = node.email || 'No disponible';
    document.getElementById('drawer-location').textContent = node.location || 'ADMX';
    document.getElementById('drawer-sap').textContent = node.sapCategory || 'Consultor / Líder';
    document.getElementById('drawer-tier').textContent = node.tierName || 'Offering Core';

    const descBox = document.getElementById('drawer-desc');
    if (node.desc) {
      descBox.textContent = node.desc;
    } else {
      const matchedDescKey = Object.keys(data.descriptions).find(k => 
        node.title.toLowerCase().includes(k.toLowerCase()) || 
        (node.allRoles && node.allRoles.some(r => r.name.toLowerCase().includes(k.toLowerCase())))
      );
      if (matchedDescKey) {
        descBox.textContent = data.descriptions[matchedDescKey];
      } else {
        descBox.textContent = `Responsable clave en el Offering de AI&DATA en el rol de ${node.title}, impulsando excelencia técnica y metodológica en ADMX.`;
      }
    }

    // Satélites directos
    const teamList = document.getElementById('drawer-team-list');
    teamList.innerHTML = '';
    const satellites = node.satellites || node.majorPlanets || node.moons || [];
    document.getElementById('team-count').textContent = satellites.length;

    if (satellites.length === 0) {
      teamList.innerHTML = `<p style="font-size:12px; color:#94a3b8; text-align:center; padding:20px;">No tiene satélites directos subordinados en esta órbita.</p>`;
    } else {
      satellites.forEach(c => {
        const card = document.createElement('div');
        card.className = 'team-card';
        card.innerHTML = `
          <div class="team-card-info">
            <span class="team-card-dot" style="background:${c.color || '#00a3e0'}; color:${c.color || '#00a3e0'};"></span>
            <div>
              <div class="team-card-name">${c.name}</div>
              <div class="team-card-role">${c.title}</div>
            </div>
          </div>
          <i data-lucide="send" style="width:14px; color:#64748b;"></i>
        `;
        card.addEventListener('click', () => {
          openNodeDrawer(c);
          const hit = celestialNodesMap.get(c.id);
          if (hit && hit.userData.group) travelCameraToTarget(hit.userData.group);
        });
        teamList.appendChild(card);
      });
      if (window.lucide) window.lucide.createIcons();
    }

    // Historial Master DB
    const rolesList = document.getElementById('drawer-roles-timeline');
    rolesList.innerHTML = '';
    const roles = node.allRoles || [];

    if (roles.length === 0) {
      rolesList.innerHTML = `<p style="font-size:12px; color:#94a3b8; text-align:center; padding:20px;">Sin registros adicionales en el catálogo oficial de Contribution Roles.</p>`;
    } else {
      roles.forEach(r => {
        const item = document.createElement('div');
        item.className = 'role-entry';
        item.innerHTML = `
          <div class="role-entry-title">${r.name}</div>
          <div class="role-entry-meta">
            <span><strong>Estado:</strong> ${r.status}</span>
            <span><strong>Tipo:</strong> ${r.type || 'Contribución'}</span>
          </div>
          <div class="role-entry-eval">Evaluador: ${r.evaluator || 'N/A'}</div>
        `;
        rolesList.appendChild(item);
      });
    }

    switchDrawerTab('profile');
  }

  document.getElementById('travel-to-node-btn').addEventListener('click', () => {
    if (selectedNode) {
      const hit = celestialNodesMap.get(selectedNode.id);
      if (hit && hit.userData.group) travelCameraToTarget(hit.userData.group);
    }
  });

  document.querySelectorAll('.drawer-tab').forEach(tab => {
    tab.addEventListener('click', () => switchDrawerTab(tab.getAttribute('data-tab')));
  });

  function switchDrawerTab(tabTarget) {
    document.querySelectorAll('.drawer-tab').forEach(t => t.classList.remove('active'));
    document.querySelectorAll('.tab-pane').forEach(p => p.classList.remove('active'));
    
    const activeBtn = document.querySelector(`.drawer-tab[data-tab="${tabTarget}"]`);
    const activePane = document.getElementById(`tab-${tabTarget}`);
    if (activeBtn) activeBtn.classList.add('active');
    if (activePane) activePane.classList.add('active');
  }

  // ==========================================================================
  // 13. VISTA 2: ÁRBOL JERÁRQUICO (D3 TREE)
  // ==========================================================================
  let hierarchyInitialized = false;

  function initHierarchyView() {
    if (hierarchyInitialized) return;
    hierarchyInitialized = true;

    function transformToTree(root) {
      const node = { name: root.name, title: root.title, color: root.color, id: root.id, children: [] };

      (root.majorPlanets || []).forEach(p => {
        const pNode = { name: p.name, title: p.title, color: p.color, id: p.id, children: [] };
        (p.satellites || []).forEach(s => {
          const sNode = { name: s.name, title: s.title, color: s.color, id: s.id, children: [] };
          (s.moons || []).forEach(m => sNode.children.push({ name: m.name, title: m.title, color: m.color, id: m.id }));
          pNode.children.push(sNode);
        });
        node.children.push(pNode);
      });

      (root.functionalPlanets || []).forEach(f => {
        const fNode = { name: f.name, title: f.title, color: f.color, id: f.id, children: [] };
        (f.satellites || []).forEach(s => {
          const sNode = { name: s.name, title: s.title, color: s.color, id: s.id, children: [] };
          (s.moons || []).forEach(m => sNode.children.push({ name: m.name, title: m.title, color: m.color, id: m.id }));
          fNode.children.push(sNode);
        });
        node.children.push(fNode);
      });

      // Agregar a Pamela Esquivel
      node.children.push({
        name: 'Pamela Esquivel',
        title: 'Evaluator & Strategic Partner',
        color: '#f43f5e',
        id: 'comet_pamela'
      });

      return node;
    }

    const treeData = transformToTree(data.solar3d);
    const wrapper = document.getElementById('tree-canvas-wrapper');
    const w = wrapper.clientWidth || 1200;
    const h = wrapper.clientHeight || 750;

    const hierSvg = d3.select('#hierarchy-svg');
    const hierG = hierSvg.append('g').attr('class', 'hierarchy-root');

    const hierZoom = d3.zoom()
      .scaleExtent([0.2, 3])
      .on('zoom', (e) => hierG.attr('transform', e.transform));

    hierSvg.call(hierZoom);

    const rootHierarchy = d3.hierarchy(treeData);
    const treeLayout = d3.tree().nodeSize([45, 230]);
    treeLayout(rootHierarchy);

    hierSvg.call(hierZoom.transform, d3.zoomIdentity.translate(140, h / 2).scale(0.8));

    hierG.selectAll('.tree-link')
      .data(rootHierarchy.links())
      .enter()
      .append('path')
      .attr('class', 'tree-link')
      .attr('fill', 'none')
      .attr('stroke', d => d.target.data.color || 'rgba(0, 163, 224, 0.4)')
      .attr('stroke-width', 1.5)
      .attr('d', d3.linkHorizontal().x(d => d.y).y(d => d.x));

    const treeNodes = hierG.selectAll('.tree-node')
      .data(rootHierarchy.descendants())
      .enter()
      .append('g')
      .attr('class', 'tree-node')
      .attr('transform', d => `translate(${d.y}, ${d.x})`)
      .style('cursor', 'pointer')
      .on('click', (event, d) => {
        const hit = celestialNodesMap.get(d.data.id);
        if (hit) {
          openNodeDrawer(hit.userData);
          if (hit.userData.group) travelCameraToTarget(hit.userData.group);
        }
        playSound('click');
      });

    treeNodes.append('circle')
      .attr('r', d => d.depth === 0 ? 16 : d.depth === 1 ? 12 : d.depth === 2 ? 8 : 6)
      .attr('fill', d => d.data.color || '#00a3e0')
      .attr('stroke', '#fff')
      .attr('stroke-width', 1.5);

    treeNodes.append('text')
      .attr('x', d => d.children ? -12 : 12)
      .attr('dy', -2)
      .attr('text-anchor', d => d.children ? 'end' : 'start')
      .attr('fill', '#fff')
      .attr('font-size', '11px')
      .attr('font-weight', '700')
      .text(d => d.data.name);

    treeNodes.append('text')
      .attr('x', d => d.children ? -12 : 12)
      .attr('dy', 12)
      .attr('text-anchor', d => d.children ? 'end' : 'start')
      .attr('fill', '#94a3b8')
      .attr('font-size', '9.5px')
      .text(d => d.data.title);
  }

  // ==========================================================================
  // 14. VISTA 3: DIRECTORIO MASTER DB
  // ==========================================================================
  let filteredPeople = [...data.allPeople];
  let currentPage = 1;
  const pageSize = 15;

  function renderDirectoryTable() {
    const tbody = document.getElementById('directory-tbody');
    tbody.innerHTML = '';

    const start = (currentPage - 1) * pageSize;
    const end = start + pageSize;
    const pageItems = filteredPeople.slice(start, end);

    if (pageItems.length === 0) {
      tbody.innerHTML = `<tr><td colspan="8" style="text-align:center; padding:30px; color:#94a3b8;">No se encontraron personas con los filtros seleccionados.</td></tr>`;
      return;
    }

    pageItems.forEach(p => {
      const tr = document.createElement('tr');
      const statusClass = p.status.toLowerCase() === 'active' ? 'active' : 'inactive';
      
      const rolesBadges = p.roles.map(r => {
        const isCurrent = r.status.toUpperCase() === 'ACTIVE';
        return `<span class="role-tag-pill" style="${isCurrent ? '' : 'opacity:0.5; border-style:dashed;'}">${r.name}</span>`;
      }).join('') || '<span style="color:#64748b; font-size:11px;">Sin rol de contribución</span>';

      tr.innerHTML = `
        <td><strong>${p.name}</strong><br><span style="color:#64748b; font-size:10.5px;">${p.email || 'Sin correo registrado'}</span></td>
        <td><span class="badge-status ${statusClass}">${p.status}</span></td>
        <td>${p.sap || '-'}</td>
        <td>${p.location || '-'}</td>
        <td>${p.marketingGroup || p.marketingLeader || '-'}</td>
        <td>${p.techGrowthLeader || '-'}</td>
        <td>${rolesBadges}</td>
        <td>
          <button class="table-btn" data-person-name="${p.name}"><i data-lucide="eye"></i> Ver</button>
        </td>
      `;
      tbody.appendChild(tr);
    });

    if (window.lucide) window.lucide.createIcons();

    tbody.querySelectorAll('.table-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        const pName = btn.getAttribute('data-person-name');
        const pObj = data.allPeople.find(x => x.name === pName);
        if (pObj) {
          openPersonDrawerFromDB(pObj);
          playSound('click');
        }
      });
    });

    renderPagination();
  }

  function renderPagination() {
    const container = document.getElementById('directory-pagination');
    const totalPages = Math.ceil(filteredPeople.length / pageSize) || 1;
    container.innerHTML = `
      <span>Mostrando ${Math.min(filteredPeople.length, (currentPage - 1) * pageSize + 1)} - ${Math.min(filteredPeople.length, currentPage * pageSize)} de ${filteredPeople.length} practitioners</span>
      <div style="display:flex; gap:6px;">
        <button id="prev-page" class="table-btn" ${currentPage === 1 ? 'disabled style="opacity:0.5;cursor:not-allowed;"' : ''}>Anterior</button>
        <span style="padding:4px 8px; font-weight:700;">${currentPage} / ${totalPages}</span>
        <button id="next-page" class="table-btn" ${currentPage === totalPages ? 'disabled style="opacity:0.5;cursor:not-allowed;"' : ''}>Siguiente</button>
      </div>
    `;

    const prevBtn = document.getElementById('prev-page');
    const nextBtn = document.getElementById('next-page');

    if (prevBtn && currentPage > 1) {
      prevBtn.addEventListener('click', () => { currentPage--; renderDirectoryTable(); });
    }
    if (nextBtn && currentPage < totalPages) {
      nextBtn.addEventListener('click', () => { currentPage++; renderDirectoryTable(); });
    }
  }

  function openPersonDrawerFromDB(person) {
    const mockNode = {
      name: person.name,
      title: person.roles.length > 0 ? person.roles[0].name : 'Practitioner AI&DATA',
      code: 'DB',
      tierName: 'Practitioner',
      color: '#00a3e0',
      email: person.email,
      location: person.location,
      sapCategory: person.sap,
      marketingGroup: person.marketingGroup,
      allRoles: person.roles,
      satellites: []
    };
    openNodeDrawer(mockNode);
  }

  function applyTableFilters() {
    const sapVal = document.getElementById('filter-sap').value;
    const statusVal = document.getElementById('filter-status').value;
    const roleHasVal = document.getElementById('filter-role-has').value;

    filteredPeople = data.allPeople.filter(p => {
      if (sapVal && p.sap !== sapVal) return false;
      if (statusVal && p.status !== statusVal) return false;
      if (roleHasVal === 'YES' && p.roles.length === 0) return false;
      if (roleHasVal === 'NO' && p.roles.length > 0) return false;
      return true;
    });

    currentPage = 1;
    renderDirectoryTable();
  }

  document.getElementById('filter-sap').addEventListener('change', applyTableFilters);
  document.getElementById('filter-status').addEventListener('change', applyTableFilters);
  document.getElementById('filter-role-has').addEventListener('change', applyTableFilters);

  // ==========================================================================
  // 15. BÚSQUEDA GLOBAL
  // ==========================================================================
  const searchInput = document.getElementById('global-search');
  const searchDropdown = document.getElementById('search-dropdown');
  const clearSearchBtn = document.getElementById('clear-search');

  searchInput.addEventListener('input', (e) => {
    const q = e.target.value.toLowerCase().trim();
    if (!q) {
      searchDropdown.style.display = 'none';
      clearSearchBtn.style.display = 'none';
      return;
    }

    clearSearchBtn.style.display = 'block';

    const matchedAstros = interactiveObjects.filter(mesh => {
      const d = mesh.userData;
      return d.name && (d.name.toLowerCase().includes(q) || d.title.toLowerCase().includes(q));
    }).slice(0, 6);

    const matchedPeople = data.allPeople.filter(p => 
      p.name.toLowerCase().includes(q) || 
      p.roles.some(r => r.name.toLowerCase().includes(q))
    ).slice(0, 6);

    searchDropdown.innerHTML = '';

    if (matchedAstros.length === 0 && matchedPeople.length === 0) {
      searchDropdown.innerHTML = `<div style="padding:12px; font-size:12px; color:#94a3b8; text-align:center;">No se encontraron resultados para "${q}"</div>`;
      searchDropdown.style.display = 'block';
      return;
    }

    if (matchedAstros.length > 0) {
      const header = document.createElement('div');
      header.style = 'font-size:10px; font-weight:800; color:#00a3e0; text-transform:uppercase; padding:6px 10px; letter-spacing:1px;';
      header.textContent = 'Astros en el Universo 3D';
      searchDropdown.appendChild(header);

      matchedAstros.forEach(mesh => {
        const d = mesh.userData;
        const item = document.createElement('div');
        item.className = 'search-item';
        item.innerHTML = `
          <div class="search-item-top">
            <span class="search-item-name">${d.name}</span>
            <span class="search-item-code">${d.code || 'RO'}</span>
          </div>
          <div class="search-item-role">${d.title}</div>
        `;
        item.addEventListener('click', () => {
          openNodeDrawer(d);
          if (d.group) travelCameraToTarget(d.group);
          searchDropdown.style.display = 'none';
        });
        searchDropdown.appendChild(item);
      });
    }

    if (matchedPeople.length > 0) {
      const header = document.createElement('div');
      header.style = 'font-size:10px; font-weight:800; color:#a855f7; text-transform:uppercase; padding:6px 10px 4px; letter-spacing:1px; border-top:1px solid rgba(255,255,255,0.06); margin-top:4px;';
      header.textContent = 'Practitioners Master DB';
      searchDropdown.appendChild(header);

      matchedPeople.forEach(p => {
        const item = document.createElement('div');
        item.className = 'search-item';
        item.innerHTML = `
          <div class="search-item-top">
            <span class="search-item-name">${p.name}</span>
            <span class="search-item-code" style="background:rgba(168, 85, 247, 0.2); color:#c084fc;">${p.sap || 'DB'}</span>
          </div>
          <div class="search-item-role">${p.roles[0]?.name || 'Practitioner'} • ${p.location}</div>
        `;
        item.addEventListener('click', () => {
          openPersonDrawerFromDB(p);
          searchDropdown.style.display = 'none';
        });
        searchDropdown.appendChild(item);
      });
    }

    searchDropdown.style.display = 'block';
  });

  clearSearchBtn.addEventListener('click', () => {
    searchInput.value = '';
    searchDropdown.style.display = 'none';
    clearSearchBtn.style.display = 'none';
  });

  document.addEventListener('click', (e) => {
    if (!e.target.closest('.search-box')) searchDropdown.style.display = 'none';
  });

  // ==========================================================================
  // 16. SWITCH DE VISTAS (SOLAR 3D / ÁRBOL / DIRECTORIO)
  // ==========================================================================
  document.querySelectorAll('.toggle-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const viewTarget = btn.getAttribute('data-view');
      switchView(viewTarget);
      playSound('toggle');
    });
  });

  function switchView(viewName) {
    currentView = viewName;

    document.querySelectorAll('.toggle-btn').forEach(b => {
      b.classList.toggle('active', b.getAttribute('data-view') === viewName);
    });

    document.querySelectorAll('.view-panel').forEach(p => p.classList.remove('active'));
    const activePanel = document.getElementById(`${viewName}-view`);
    if (activePanel) activePanel.classList.add('active');

    container.style.opacity = (viewName === 'solar3d') ? '1' : '0.12';
    container.style.pointerEvents = (viewName === 'solar3d') ? 'auto' : 'none';

    if (viewName === 'hierarchy') {
      initHierarchyView();
    } else if (viewName === 'directory') {
      renderDirectoryTable();
    }
  }

  // ==========================================================================
  // 17. MODAL DICCIONARIO DE ROLES & VACANTES
  // ==========================================================================
  const modal = document.getElementById('roles-modal');
  const openModalBtn = document.getElementById('open-descriptions-btn');
  const closeModalBtn = document.getElementById('close-modal-btn');

  openModalBtn.addEventListener('click', () => {
    modal.classList.add('open');
    renderDescriptionsModal();
    playSound('modal');
  });

  closeModalBtn.addEventListener('click', () => modal.classList.remove('open'));
  modal.addEventListener('click', (e) => { if (e.target === modal) modal.classList.remove('open'); });

  function renderDescriptionsModal() {
    const descContainer = document.getElementById('descriptions-container');
    const vacanciesContainer = document.getElementById('vacancies-container');
    
    descContainer.innerHTML = '';
    Object.entries(data.descriptions).forEach(([groupName, desc]) => {
      const card = document.createElement('div');
      card.className = 'desc-card';
      card.innerHTML = `
        <div class="desc-card-title"><i data-lucide="compass" style="width:16px;"></i> ${groupName}</div>
        <div class="desc-card-body">${desc}</div>
      `;
      descContainer.appendChild(card);
    });

    vacanciesContainer.innerHTML = '';
    data.openRoles.forEach(v => {
      const card = document.createElement('div');
      card.className = 'vacancy-card';
      card.innerHTML = `
        <div class="vacancy-role">${v.role}</div>
        <div class="vacancy-meta">
          <span>Evaluador: <strong>${v.evaluator || 'Liderazgo'}</strong></span>
          <span>Vacantes: <strong>${v.vacancies || 1}</strong></span>
        </div>
        ${v.comments ? `<div class="vacancy-comment">"${v.comments}"</div>` : ''}
      `;
      vacanciesContainer.appendChild(card);
    });

    if (window.lucide) window.lucide.createIcons();

    const searchModal = document.getElementById('modal-role-search');
    searchModal.addEventListener('input', (e) => {
      const term = e.target.value.toLowerCase();
      document.querySelectorAll('.desc-card').forEach(c => {
        const title = c.querySelector('.desc-card-title').textContent.toLowerCase();
        const body = c.querySelector('.desc-card-body').textContent.toLowerCase();
        c.style.display = (title.includes(term) || body.includes(term)) ? 'flex' : 'none';
      });
    });
  }

  // ==========================================================================
  // 18. AUDIO SINTETIZADO (WEB AUDIO API)
  // ==========================================================================
  const audioBtn = document.getElementById('audio-toggle');
  let audioCtx = null;

  audioBtn.addEventListener('click', () => {
    soundEnabled = !soundEnabled;
    audioBtn.classList.toggle('active', soundEnabled);
    if (soundEnabled && !audioCtx) {
      audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    }
  });

  function playSound(type) {
    if (!soundEnabled || !audioCtx) return;
    try {
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      const now = audioCtx.currentTime;

      if (type === 'click') {
        osc.type = 'sine';
        osc.frequency.setValueAtTime(520, now);
        osc.frequency.exponentialRampToValueAtTime(880, now + 0.08);
        gain.gain.setValueAtTime(0.08, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.08);
        osc.start(now);
        osc.stop(now + 0.08);
      } else if (type === 'whoosh') {
        osc.type = 'triangle';
        osc.frequency.setValueAtTime(180, now);
        osc.frequency.exponentialRampToValueAtTime(60, now + 0.3);
        gain.gain.setValueAtTime(0.07, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.3);
        osc.start(now);
        osc.stop(now + 0.3);
      } else if (type === 'toggle') {
        osc.type = 'sine';
        osc.frequency.setValueAtTime(600, now);
        osc.frequency.setValueAtTime(750, now + 0.05);
        gain.gain.setValueAtTime(0.05, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.1);
        osc.start(now);
        osc.stop(now + 0.1);
      }
    } catch (e) {}
  }

  // ==========================================================================
  // 19. RESPONSIVE RESIZE THREE.JS
  // ==========================================================================
  window.addEventListener('resize', () => {
    width = window.innerWidth;
    height = window.innerHeight;
    camera.aspect = width / height;
    camera.updateProjectionMatrix();
    renderer.setSize(width, height);
  });

  console.log("KEI AI & DATA GALAXY 3D inicializado con éxito.");
});
