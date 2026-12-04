/* AI & DATA Offering - KEI Solar System (app). Datos en data.json. */

    // ==========================================
    // AUDIO ENGINE (SYNTHESIZED WEB AUDIO API)
    // ==========================================
    class SpaceAudio {
      constructor() {
        this.ctx = null;
        this.enabled = false;
        this.ambientGain = null;
        this.osc = null;
      }

      init() {
        if (this.ctx) return;
        try {
          const AudioContext = window.AudioContext || window.webkitAudioContext;
          this.ctx = new AudioContext();
          this.ambientGain = this.ctx.createGain();
          this.ambientGain.gain.setValueAtTime(0.015, this.ctx.currentTime);
          this.ambientGain.connect(this.ctx.destination);
        } catch(e) {
          console.warn("AudioContext not supported", e);
        }
      }

      toggle() {
        this.init();
        if (!this.ctx) return false;
        if (this.ctx.state === "suspended") this.ctx.resume();
        this.enabled = !this.enabled;

        if (this.enabled) {
          this.startAmbient();
        } else {
          this.stopAmbient();
        }
        return this.enabled;
      }

      startAmbient() {
        if (!this.ctx || this.osc) return;
        try {
          this.osc = this.ctx.createOscillator();
          this.osc.type = "sine";
          this.osc.frequency.setValueAtTime(65, this.ctx.currentTime);
          this.osc.connect(this.ambientGain);
          this.osc.start();
        } catch(e) {}
      }

      stopAmbient() {
        if (this.osc) {
          try {
            this.osc.stop();
            this.osc.disconnect();
          } catch(e) {}
          this.osc = null;
        }
      }

      playHover() {
        if (!this.enabled || !this.ctx) return;
        try {
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = "triangle";
          osc.frequency.setValueAtTime(380, this.ctx.currentTime);
          osc.frequency.exponentialRampToValueAtTime(580, this.ctx.currentTime + 0.08);
          gain.gain.setValueAtTime(0.02, this.ctx.currentTime);
          gain.gain.linearRampToValueAtTime(0.001, this.ctx.currentTime + 0.08);
          osc.connect(gain);
          gain.connect(this.ctx.destination);
          osc.start();
          osc.stop(this.ctx.currentTime + 0.08);
        } catch(e) {}
      }

      playSelect() {
        if (!this.enabled || !this.ctx) return;
        try {
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = "sine";
          osc.frequency.setValueAtTime(520, this.ctx.currentTime);
          osc.frequency.exponentialRampToValueAtTime(840, this.ctx.currentTime + 0.16);
          gain.gain.setValueAtTime(0.06, this.ctx.currentTime);
          gain.gain.linearRampToValueAtTime(0.001, this.ctx.currentTime + 0.16);
          osc.connect(gain);
          gain.connect(this.ctx.destination);
          osc.start();
          osc.stop(this.ctx.currentTime + 0.16);
        } catch(e) {}
      }
    }
    window.spaceAudio = new SpaceAudio();

    // ==========================================
    // 3D SOLAR SYSTEM ENGINE (THREE.JS)
    // Default Labels: ONLY Sun, the 3 MOLs, and Strategy Enablers
    // Continuous Camera Orbit Tracking
    // Generous Hitboxes on ALL Bodies
    // ==========================================
    class SolarSystem3D {
      constructor(containerId) {
        this.container = document.getElementById(containerId);
        this.scene = null;
        this.camera = null;
        this.renderer = null;
        this.controls = null;
        this.clock = new THREE.Clock();

        this.celestialObjects = [];
        this.orbitGroup = null;
        this.labelsGroup = null;
        this.asteroidGroup = null;
        this.cometGroup = null;

        this.speedMultiplier = 0.35;
        this.isPaused = false;
        this.showLabels = true;
        this.showOrbits = true;

        this.raycaster = new THREE.Raycaster();
        this.mouse = new THREE.Vector2();
        this.hoveredObject = null;

        // Camera Orbit Tracking System
        this.trackedObject = null;
        this.isFollowingTarget = false;
        this.isFlyingToTarget = false;
        this.flyStartTime = 0;
        this.flyDuration = 1200;
        this.flyStartTarget = new THREE.Vector3();
        this.flyStartCam = new THREE.Vector3();
        this.followOffset = new THREE.Vector3(60, 40, 80);
        this.lastTargetPos = new THREE.Vector3();

        // 3D Tooltip DOM
        this.tooltip = document.getElementById("solar-3d-tooltip");
        this.ttName = document.getElementById("tt-name");
        this.ttRole = document.getElementById("tt-role");
        this.ttPillar = document.getElementById("tt-pillar");

        this.trackingStatusPill = document.getElementById("tracking-status-pill");
        this.trackedNameSpan = document.getElementById("tracked-object-name");

        this.onPointerMove = this.onPointerMove.bind(this);
        this.onPointerDown = this.onPointerDown.bind(this);
        this.onWindowResize = this.onWindowResize.bind(this);
      }

      init() {
        const width = this.container.clientWidth || window.innerWidth;
        const height = this.container.clientHeight || window.innerHeight;

        this.scene = new THREE.Scene();
        this.scene.fog = new THREE.FogExp2(0x020617, 0.00045);

        this.camera = new THREE.PerspectiveCamera(45, width / height, 1, 6000);
        this.camera.position.set(0, 520, 920);

        this.renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: "high-performance" });
        this.renderer.setSize(width, height);
        this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
        this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
        this.renderer.toneMappingExposure = 1.25;
        this.container.appendChild(this.renderer.domElement);

        this.controls = new THREE.OrbitControls(this.camera, this.renderer.domElement);
        this.controls.enableDamping = true;
        this.controls.dampingFactor = 0.05;
        this.controls.maxDistance = 2400;
        this.controls.minDistance = 25;
        this.controls.maxPolarAngle = Math.PI / 2 + 0.15;

        // Lighting
        const ambientLight = new THREE.AmbientLight(0xffffff, 0.45);
        this.scene.add(ambientLight);

        const sunPointLight = new THREE.PointLight(0xfffae0, 2.8, 3000, 0.85);
        sunPointLight.position.set(0, 0, 0);
        this.scene.add(sunPointLight);

        this.orbitGroup = new THREE.Group();
        this.scene.add(this.orbitGroup);

        this.labelsGroup = new THREE.Group();
        this.scene.add(this.labelsGroup);

        this.createStarfield();
        this.createSolarHierarchy();
        this.createAsteroidBelt();
        this.setupComet();

        this.container.addEventListener("pointermove", this.onPointerMove);
        this.container.addEventListener("pointerdown", this.onPointerDown);
        window.addEventListener("resize", this.onWindowResize);

        this.animate = this.animate.bind(this);
        requestAnimationFrame(this.animate);
      }

      createBillboardLabel(mainText, subText, accentColor, scaleX = 40, scaleY = 12.5) {
        const canvas = document.createElement("canvas");
        canvas.width = 512;
        canvas.height = 160;
        const ctx = canvas.getContext("2d");

        // Rounded pill background
        ctx.fillStyle = "rgba(4, 10, 26, 0.94)";
        const x = 12, y = 12, w = 488, h = 136, r = 24;
        ctx.beginPath();
        ctx.moveTo(x + r, y);
        ctx.lineTo(x + w - r, y);
        ctx.quadraticCurveTo(x + w, y, x + w, y + r);
        ctx.lineTo(x + w, y + h - r);
        ctx.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
        ctx.lineTo(x + r, y + h);
        ctx.quadraticCurveTo(x, y + h, x, y + h - r);
        ctx.lineTo(x, y + r);
        ctx.quadraticCurveTo(x, y, x + r, y);
        ctx.closePath();
        ctx.fill();

        // Glowing border
        ctx.lineWidth = 5;
        ctx.strokeStyle = accentColor || "#86BC25";
        ctx.stroke();

        // Accent indicator dot
        ctx.fillStyle = accentColor || "#86BC25";
        ctx.beginPath();
        ctx.arc(52, 60, 14, 0, Math.PI * 2);
        ctx.fill();

        // Main Name text
        ctx.fillStyle = "#FFFFFF";
        ctx.font = 'bold 30px "Plus Jakarta Sans", sans-serif';
        ctx.textBaseline = "middle";
        ctx.fillText(mainText, 80, 58);

        // Subtitle / Role
        ctx.fillStyle = accentColor || "#86BC25";
        ctx.font = '600 20px "Inter", sans-serif';
        ctx.fillText(subText, 80, 100);

        const texture = new THREE.CanvasTexture(canvas);
        texture.minFilter = THREE.LinearFilter;
        texture.generateMipmaps = false;

        const spriteMat = new THREE.SpriteMaterial({
          map: texture,
          transparent: true,
          depthTest: false,
          depthWrite: false
        });
        const sprite = new THREE.Sprite(spriteMat);
        sprite.scale.set(scaleX, scaleY, 1);
        return sprite;
      }

      createNoiseTexture(baseHex, ringHex) {
        const canvas = document.createElement("canvas");
        canvas.width = 256;
        canvas.height = 256;
        const ctx = canvas.getContext("2d");

        const grad = ctx.createLinearGradient(0, 0, 256, 256);
        grad.addColorStop(0, baseHex);
        grad.addColorStop(0.5, ringHex);
        grad.addColorStop(1, baseHex);
        ctx.fillStyle = grad;
        ctx.fillRect(0, 0, 256, 256);

        ctx.fillStyle = "rgba(255, 255, 255, 0.06)";
        for (let i = 0; i < 40; i++) {
          ctx.fillRect(0, Math.random() * 256, 256, Math.random() * 12);
        }
        return new THREE.CanvasTexture(canvas);
      }

      createStarfield() {
        const starGeo = new THREE.BufferGeometry();
        const starCount = 3800;
        const starPositions = new Float32Array(starCount * 3);
        const starColors = new Float32Array(starCount * 3);

        const palette = [
          new THREE.Color(0xffffff),
          new THREE.Color(0x86bc25),
          new THREE.Color(0x00f0ff),
          new THREE.Color(0x0066ff),
          new THREE.Color(0xffb800)
        ];

        for (let i = 0; i < starCount * 3; i += 3) {
          const r = 1800 + Math.random() * 2200;
          const theta = Math.random() * Math.PI * 2;
          const phi = Math.acos(Math.random() * 2 - 1);

          starPositions[i] = r * Math.sin(phi) * Math.cos(theta);
          starPositions[i + 1] = r * Math.sin(phi) * Math.sin(theta);
          starPositions[i + 2] = r * Math.cos(phi);

          const c = palette[Math.floor(Math.random() * palette.length)];
          starColors[i] = c.r;
          starColors[i + 1] = c.g;
          starColors[i + 2] = c.b;
        }

        starGeo.setAttribute("position", new THREE.BufferAttribute(starPositions, 3));
        starGeo.setAttribute("color", new THREE.BufferAttribute(starColors, 3));

        const starMat = new THREE.PointsMaterial({
          size: 2.2,
          vertexColors: true,
          transparent: true,
          opacity: 0.85
        });

        this.scene.add(new THREE.Points(starGeo, starMat));
      }

      createSolarHierarchy() {
        const nodes = window.SOLAR_SYSTEM_DATA || [];
        const objMap = {};

        // 1. Sun and Level 1 Major Planets
        nodes.forEach(node => {
          if (node.tier === 0) {
            // Sun: Ivan Velazco
            const sunGeo = new THREE.SphereGeometry(node.size, 48, 48);
            const sunMat = new THREE.MeshStandardMaterial({
              color: 0xffb800,
              emissive: 0xffa500,
              emissiveIntensity: 1.8,
              roughness: 0.2
            });
            const sunMesh = new THREE.Mesh(sunGeo, sunMat);
            this.scene.add(sunMesh);

            // Sun Golden Concentric Waves
            for (let w = 1; w <= 3; w++) {
              const ringGeo = new THREE.RingGeometry(node.size * (1 + w * 0.45), node.size * (1 + w * 0.45) + 1.8, 64);
              const ringMat = new THREE.MeshBasicMaterial({
                color: 0xffc700,
                side: THREE.DoubleSide,
                transparent: true,
                opacity: 0.35 - (w * 0.08)
              });
              const waveMesh = new THREE.Mesh(ringGeo, ringMat);
              waveMesh.rotation.x = Math.PI / 2;
              this.scene.add(waveMesh);
            }

            const coronaGeo = new THREE.SphereGeometry(node.size * 1.35, 32, 32);
            const coronaMat = new THREE.MeshBasicMaterial({
              color: 0xffd700,
              transparent: true,
              opacity: 0.22,
              blending: THREE.AdditiveBlending
            });
            this.scene.add(new THREE.Mesh(coronaGeo, coronaMat));

            // Default Visible Label for Sun
            const sunLabel = this.createBillboardLabel("☀️ Ivan Velazco", "AI & DATA Offering Leader", "#FFB800", 52, 16.25);
            sunLabel.position.set(0, node.size + 18, 0);
            sunMesh.add(sunLabel);
            this.labelsGroup.add(sunLabel);

            // Generous hit box
            const hitMesh = new THREE.Mesh(
              new THREE.SphereGeometry(node.size * 1.6, 12, 12),
              new THREE.MeshBasicMaterial({ visible: false })
            );
            sunMesh.add(hitMesh);

            const ref = {
              id: node.id,
              mesh: sunMesh,
              nodeData: node,
              type: "sun",
              parentObj: null,
              orbitRadius: 0,
              orbitSpeed: 0,
              angle: 0
            };
            this.celestialObjects.push(ref);
            objMap[node.id] = ref;
            sunMesh.userData = ref;
            hitMesh.userData = ref;

          } else if (node.tier === 1) {
            // Major Planets: The 3 MOLs and the 5 Strategy Enablers
            const pTexture = this.createNoiseTexture(node.color, "#030a1c");
            const pGeo = new THREE.SphereGeometry(node.size, 36, 36);
            const pMat = new THREE.MeshStandardMaterial({
              map: pTexture,
              roughness: 0.6,
              metalness: 0.2
            });
            const pMesh = new THREE.Mesh(pGeo, pMat);

            const atmoGeo = new THREE.SphereGeometry(node.size * 1.15, 32, 32);
            const atmoMat = new THREE.MeshBasicMaterial({
              color: new THREE.Color(node.color),
              transparent: true,
              opacity: 0.25,
              blending: THREE.AdditiveBlending
            });
            pMesh.add(new THREE.Mesh(atmoGeo, atmoMat));

            // Orbital Path Line around Sun
            const curve = new THREE.EllipseCurve(0, 0, node.orbitRadius, node.orbitRadius, 0, 2 * Math.PI, false, 0);
            const pts = curve.getPoints(128);
            const oGeo = new THREE.BufferGeometry().setFromPoints(pts);
            const oMat = new THREE.LineBasicMaterial({
              color: new THREE.Color(node.color),
              transparent: true,
              opacity: 0.22
            });
            const oLine = new THREE.Line(oGeo, oMat);
            oLine.rotation.x = Math.PI / 2;
            this.orbitGroup.add(oLine);

            this.scene.add(pMesh);

            // DEFAULT VISIBLE LABEL: Exactly one per major planet (MOLs & Enablers)!
            const isMOL = node.id.startsWith("mol-");
            const labelScaleX = isMOL ? 42 : 36;
            const labelScaleY = isMOL ? 13.1 : 11.25;
            const pLabel = this.createBillboardLabel(node.name, node.role, node.color, labelScaleX, labelScaleY);
            pLabel.position.set(0, node.size + 14, 0);
            pMesh.add(pLabel);
            this.labelsGroup.add(pLabel);

            // Generous hit box
            const hitMesh = new THREE.Mesh(
              new THREE.SphereGeometry(Math.max(node.size * 1.8, 18), 12, 12),
              new THREE.MeshBasicMaterial({ visible: false })
            );
            pMesh.add(hitMesh);

            const ref = {
              id: node.id,
              mesh: pMesh,
              nodeData: node,
              type: "planet",
              parentObj: objMap["ivan-velazco"],
              orbitRadius: node.orbitRadius,
              orbitSpeed: node.orbitSpeed,
              angle: Math.random() * Math.PI * 2,
              childrenRefs: []
            };
            this.celestialObjects.push(ref);
            objMap[node.id] = ref;
            pMesh.userData = ref;
            hitMesh.userData = ref;
          }
        });

        // 2. Second pass: Level 2 (TGLs, Managers, Champions)
        nodes.forEach(node => {
          if (node.tier === 2) {
            const parent = objMap[node.parentId] || objMap["mol-luis-martinez"];
            const tglGeo = new THREE.SphereGeometry(node.size, 24, 24);
            const tglMat = new THREE.MeshStandardMaterial({
              color: new THREE.Color(node.color),
              roughness: 0.5,
              metalness: 0.3
            });
            const tglMesh = new THREE.Mesh(tglGeo, tglMat);
            this.scene.add(tglMesh);

            // Glowing atmosphere
            const glowGeo = new THREE.SphereGeometry(node.size * 1.3, 16, 16);
            const glowMat = new THREE.MeshBasicMaterial({
              color: new THREE.Color(node.color),
              transparent: true,
              opacity: 0.35,
              blending: THREE.AdditiveBlending
            });
            tglMesh.add(new THREE.Mesh(glowGeo, glowMat));

            // Generous hit box
            const hitMesh = new THREE.Mesh(
              new THREE.SphereGeometry(Math.max(node.size * 2.2, 12), 10, 10),
              new THREE.MeshBasicMaterial({ visible: false })
            );
            tglMesh.add(hitMesh);

            const ref = {
              id: node.id,
              mesh: tglMesh,
              nodeData: node,
              type: "tgl",
              parentObj: parent,
              orbitRadius: node.orbitRadius || 35,
              orbitSpeed: node.orbitSpeed || 0.02,
              angle: Math.random() * Math.PI * 2,
              childrenRefs: []
            };
            this.celestialObjects.push(ref);
            objMap[node.id] = ref;
            tglMesh.userData = ref;
            hitMesh.userData = ref;
            if (parent && parent.childrenRefs) parent.childrenRefs.push(ref);
          }
        });

        // 3. Third pass: Level 3 & 4 (Knowledge Leads, Coordinators, Specialists)
        nodes.forEach(node => {
          if (node.tier >= 3 && node.tier !== "comet") {
            const parent = objMap[node.parentId] || objMap["tgl-ricardo-haro"] || objMap["mol-luis-martinez"];
            const satGeo = new THREE.SphereGeometry(node.size || 3.2, 16, 16);
            const satMat = new THREE.MeshStandardMaterial({
              color: new THREE.Color(node.color),
              roughness: 0.6
            });
            const satMesh = new THREE.Mesh(satGeo, satMat);
            this.scene.add(satMesh);

            // Generous hit box
            const hitMesh = new THREE.Mesh(
              new THREE.SphereGeometry(Math.max((node.size || 3.2) * 2.5, 9), 8, 8),
              new THREE.MeshBasicMaterial({ visible: false })
            );
            satMesh.add(hitMesh);

            const ref = {
              id: node.id,
              mesh: satMesh,
              nodeData: node,
              type: "moon",
              parentObj: parent,
              orbitRadius: node.orbitRadius || 18,
              orbitSpeed: node.orbitSpeed || 0.035,
              angle: Math.random() * Math.PI * 2
            };
            this.celestialObjects.push(ref);
            objMap[node.id] = ref;
            satMesh.userData = ref;
            hitMesh.userData = ref;
            if (parent && parent.childrenRefs) parent.childrenRefs.push(ref);
          }
        });
      }

      createAsteroidBelt() {
        const pool = window.MASTER_WITHOUT_ROLE || [];
        if (pool.length === 0) return;

        this.asteroidGroup = new THREE.Group();
        this.scene.add(this.asteroidGroup);

        const beltInnerR = 450;
        const beltOuterR = 580;
        const count = pool.length;

        const astTexture = this.createNoiseTexture("#64748b", "#94a3b8");

        pool.forEach((person, idx) => {
          const angle = (idx / count) * Math.PI * 2 + (Math.random() - 0.5) * 0.12;
          const dist = beltInnerR + Math.random() * (beltOuterR - beltInnerR);
          const yOff = (Math.random() - 0.5) * 45;

          const size = 1.8 + Math.random() * 2.2;
          const astGeo = new THREE.DodecahedronGeometry(size, 1);

          const pos = astGeo.attributes.position;
          for (let i = 0; i < pos.count; i++) {
            const vx = pos.getX(i);
            const vy = pos.getY(i);
            const vz = pos.getZ(i);
            const factor = 0.82 + Math.random() * 0.36;
            pos.setXYZ(i, vx * factor, vy * factor, vz * factor);
          }
          astGeo.computeVertexNormals();

          const astMat = new THREE.MeshStandardMaterial({
            map: astTexture,
            roughness: 0.9,
            metalness: 0.1,
            color: 0x94a3b8
          });

          const astMesh = new THREE.Mesh(astGeo, astMat);
          astMesh.position.set(Math.cos(angle) * dist, yOff, Math.sin(angle) * dist);
          astMesh.rotation.set(Math.random() * Math.PI, Math.random() * Math.PI, 0);

          this.asteroidGroup.add(astMesh);

          // Generous hit box for clicking asteroid
          const hitMesh = new THREE.Mesh(
            new THREE.SphereGeometry(Math.max(size * 2.8, 8), 8, 8),
            new THREE.MeshBasicMaterial({ visible: false })
          );
          astMesh.add(hitMesh);

          const objRef = {
            id: `asteroid-${idx}`,
            mesh: astMesh,
            nodeData: {
              id: `asteroid-${idx}`,
              name: person.name,
              role: "Talent Pool (Available for Assignment)",
              acronym: "AST",
              pillarId: "asteroid-belt",
              pillarName: "Talent Pool (Asteroid Belt)",
              tier: "asteroid",
              color: "#94a3b8",
              size: size,
              sap: person.sap,
              email: person.email,
              location: person.location,
              tech: [person.sap, person.location, "AI&DATA Talent Pool"],
              bio: `${person.name} is an active practitioner in the AI&DATA Offering currently available in the talent pool for client engagements, skill certifications, and upcoming contribution roles in PY27.`,
              responsibilities: [
                "Participation in core client project delivery and sprint milestones",
                "Available for application to open PY27 contribution opportunities",
                "Ongoing skills acquisition, cloud certifications, and offering community events"
              ],
              hasRole: "NO"
            },
            type: "asteroid",
            orbitRadius: dist,
            orbitSpeed: 0.0016 + (Math.random() - 0.5) * 0.0005,
            angle: angle
          };

          this.celestialObjects.push(objRef);
          astMesh.userData = objRef;
          hitMesh.userData = objRef;
        });

        const ringGeo = new THREE.RingGeometry(beltInnerR - 4, beltOuterR + 4, 128);
        const ringMat = new THREE.MeshBasicMaterial({
          color: 0x475569,
          side: THREE.DoubleSide,
          transparent: true,
          opacity: 0.08
        });
        const beltPlane = new THREE.Mesh(ringGeo, ringMat);
        beltPlane.rotation.x = Math.PI / 2;
        this.scene.add(beltPlane);
      }

      setupComet() {
        const cometNode = (window.SOLAR_SYSTEM_DATA || []).find(n => n.id === "comet-pamela-esquivel");
        if (!cometNode) return;

        this.cometGroup = new THREE.Group();

        const nucGeo = new THREE.SphereGeometry(3.8, 24, 24);
        const nucMat = new THREE.MeshStandardMaterial({
          color: 0xff0088,
          emissive: 0xff0066,
          emissiveIntensity: 1.8,
          roughness: 0.2
        });
        const nucMesh = new THREE.Mesh(nucGeo, nucMat);
        this.cometGroup.add(nucMesh);

        // Comet Glowing Halo
        const haloGeo = new THREE.SphereGeometry(5.2, 16, 16);
        const haloMat = new THREE.MeshBasicMaterial({
          color: 0xff33aa,
          transparent: true,
          opacity: 0.45,
          blending: THREE.AdditiveBlending
        });
        this.cometGroup.add(new THREE.Mesh(haloGeo, haloMat));

        // Billboard Label for Comet
        const cometLabel = this.createBillboardLabel("☄️ Pamela Esquivel", "AI&DATA Offering Coordinator", "#FF0088", 38, 11.8);
        cometLabel.position.set(0, 10, 0);
        this.cometGroup.add(cometLabel);
        this.labelsGroup.add(cometLabel);

        // Generous hit box
        const hitMesh = new THREE.Mesh(
          new THREE.SphereGeometry(12, 10, 10),
          new THREE.MeshBasicMaterial({ visible: false })
        );
        nucMesh.add(hitMesh);

        this.cometRef = {
          id: cometNode.id,
          mesh: this.cometGroup,
          nodeData: cometNode,
          type: "comet",
          angle: 0
        };
        this.celestialObjects.push(this.cometRef);
        nucMesh.userData = this.cometRef;
        hitMesh.userData = this.cometRef;

        this.scene.add(this.cometGroup);

        // --- AUTHENTIC COMET DUST PARTICLES TRAIL (RASTRO DE POLVO) ---
        this.trailLength = 110;
        this.trailPositions = new Float32Array(this.trailLength * 3);
        this.trailColors = new Float32Array(this.trailLength * 3);
        this.cometHistory = [];

        const trailGeo = new THREE.BufferGeometry();
        trailGeo.setAttribute("position", new THREE.BufferAttribute(this.trailPositions, 3));
        trailGeo.setAttribute("color", new THREE.BufferAttribute(this.trailColors, 3));

        // Create glowing dust particle sprite texture
        const dustCanvas = document.createElement("canvas");
        dustCanvas.width = 64;
        dustCanvas.height = 64;
        const dctx = dustCanvas.getContext("2d");
        const dgrad = dctx.createRadialGradient(32, 32, 0, 32, 32, 32);
        dgrad.addColorStop(0, "rgba(255, 255, 255, 1)");
        dgrad.addColorStop(0.2, "rgba(255, 0, 136, 0.95)");
        dgrad.addColorStop(0.55, "rgba(0, 240, 255, 0.45)");
        dgrad.addColorStop(1, "rgba(0, 0, 0, 0)");
        dctx.fillStyle = dgrad;
        dctx.fillRect(0, 0, 64, 64);
        const dustTexture = new THREE.CanvasTexture(dustCanvas);

        const trailMat = new THREE.PointsMaterial({
          size: 8.5,
          vertexColors: true,
          map: dustTexture,
          transparent: true,
          blending: THREE.AdditiveBlending,
          depthWrite: false
        });

        this.cometTrailPoints = new THREE.Points(trailGeo, trailMat);
        this.scene.add(this.cometTrailPoints);
      }

      updateComet(delta) {
        if (!this.cometRef) return;
        this.cometRef.angle += 0.012 * delta * 15;
        const a = 420;
        const b = 180;
        const x = Math.cos(this.cometRef.angle) * a;
        const z = Math.sin(this.cometRef.angle) * b;
        const y = Math.sin(this.cometRef.angle * 2) * 60;
        this.cometGroup.position.set(x, y, z);

        // Update dust trail history
        this.cometHistory.unshift({ x, y, z });
        if (this.cometHistory.length > this.trailLength) {
          this.cometHistory.pop();
        }

        if (this.cometTrailPoints) {
          const posAttr = this.cometTrailPoints.geometry.attributes.position;
          const colAttr = this.cometTrailPoints.geometry.attributes.color;

          for (let i = 0; i < this.trailLength; i++) {
            if (i < this.cometHistory.length) {
              const h = this.cometHistory[i];
              // Disperse dust particles slightly outward as they age
              const dispersion = (i / this.trailLength) * 5.2;
              const jitterX = (Math.sin(i * 1.7 + this.cometRef.angle * 5) - 0.5) * dispersion;
              const jitterY = (Math.cos(i * 2.3 + this.cometRef.angle * 5) - 0.5) * dispersion;
              const jitterZ = (Math.sin(i * 3.1 + this.cometRef.angle * 5) - 0.5) * dispersion;

              posAttr.setXYZ(i, h.x + jitterX, h.y + jitterY, h.z + jitterZ);

              // Color fades from hot magenta (#FF0088) to bright cyan to space
              const life = 1 - (i / this.trailLength);
              const r = life > 0.35 ? 1.0 * life : 0.2 * life;
              const g = life > 0.65 ? 0.25 * life : (1 - life) * 0.9 * life;
              const b_col = (1 - life) * 1.0 * life + 0.6 * life;
              colAttr.setXYZ(i, r, g, b_col);
            } else {
              posAttr.setXYZ(i, x, y, z);
              colAttr.setXYZ(i, 0, 0, 0);
            }
          }
          posAttr.needsUpdate = true;
          colAttr.needsUpdate = true;
        }
      }

      onThemeChange(theme) {
        if (!this.renderer) return;
        if (theme === "light") {
          this.renderer.setClearColor(0x0a1128, 1);
        } else {
          this.renderer.setClearColor(0x020617, 1);
        }
      }

      animate() {
        requestAnimationFrame(this.animate);

        const delta = Math.min(this.clock.getDelta(), 0.1);
        const effectiveSpeed = this.isPaused ? 0 : this.speedMultiplier;

        // 1. Orbital position updates
        this.celestialObjects.forEach(obj => {
          if (obj.type === "planet") {
            obj.angle += obj.orbitSpeed * delta * effectiveSpeed * 15;
            obj.mesh.position.x = Math.cos(obj.angle) * obj.orbitRadius;
            obj.mesh.position.z = Math.sin(obj.angle) * obj.orbitRadius;
            obj.mesh.rotation.y += 0.012;
          } else if (obj.type === "tgl" && obj.parentObj) {
            obj.angle += obj.orbitSpeed * delta * effectiveSpeed * 15;
            obj.mesh.position.x = obj.parentObj.mesh.position.x + Math.cos(obj.angle) * obj.orbitRadius;
            obj.mesh.position.z = obj.parentObj.mesh.position.z + Math.sin(obj.angle) * obj.orbitRadius;
            obj.mesh.position.y = obj.parentObj.mesh.position.y + Math.sin(obj.angle * 2) * 4;
            obj.mesh.rotation.y += 0.018;
          } else if (obj.type === "moon" && obj.parentObj) {
            obj.angle += obj.orbitSpeed * delta * effectiveSpeed * 15;
            obj.mesh.position.x = obj.parentObj.mesh.position.x + Math.cos(obj.angle) * obj.orbitRadius;
            obj.mesh.position.z = obj.parentObj.mesh.position.z + Math.sin(obj.angle) * obj.orbitRadius;
            obj.mesh.position.y = obj.parentObj.mesh.position.y + Math.sin(obj.angle * 2) * 2;
            obj.mesh.rotation.y += 0.02;
          } else if (obj.type === "asteroid") {
            obj.angle += obj.orbitSpeed * delta * effectiveSpeed * 15;
            obj.mesh.position.x = Math.cos(obj.angle) * obj.orbitRadius;
            obj.mesh.position.z = Math.sin(obj.angle) * obj.orbitRadius;
            obj.mesh.rotation.y += 0.01;
          }
        });

        this.updateComet(effectiveSpeed * delta);

        // 2. Real-time Camera Orbit Tracking
        if (this.trackedObject && this.trackedObject.mesh) {
          const currentTargetPos = new THREE.Vector3();
          this.trackedObject.mesh.getWorldPosition(currentTargetPos);

          if (this.isFlyingToTarget) {
            const elapsed = performance.now() - this.flyStartTime;
            const progress = Math.min(1, elapsed / this.flyDuration);
            const ease = 1 - Math.pow(1 - progress, 3);

            this.controls.target.lerpVectors(this.flyStartTarget, currentTargetPos, ease);
            const desiredCamPos = currentTargetPos.clone().add(this.followOffset);
            this.camera.position.lerpVectors(this.flyStartCam, desiredCamPos, ease);

            if (progress >= 1) {
              this.isFlyingToTarget = false;
              this.isFollowingTarget = true;
              this.lastTargetPos.copy(currentTargetPos);
            }
          } else if (this.isFollowingTarget) {
            // Continually move camera with target as it orbits!
            const deltaMove = currentTargetPos.clone().sub(this.lastTargetPos);
            this.camera.position.add(deltaMove);
            this.controls.target.copy(currentTargetPos);
            this.lastTargetPos.copy(currentTargetPos);
          }
        }

        this.controls.update();
        this.renderer.render(this.scene, this.camera);
      }

      findNodeDataObject(obj) {
        let cur = obj;
        while (cur) {
          if (cur.userData && cur.userData.nodeData) return cur.userData;
          cur = cur.parent;
        }
        return null;
      }

      onPointerMove(e) {
        const rect = this.renderer.domElement.getBoundingClientRect();
        this.mouse.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
        this.mouse.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;

        this.raycaster.setFromCamera(this.mouse, this.camera);
        const meshes = this.celestialObjects.map(o => o.mesh);
        const intersects = this.raycaster.intersectObjects(meshes, true);

        if (intersects.length > 0) {
          const hitObj = this.findNodeDataObject(intersects[0].object);
          if (hitObj && hitObj.nodeData) {
            if (this.hoveredObject !== hitObj) {
              this.hoveredObject = hitObj;
              this.container.style.cursor = "pointer";
              if (window.spaceAudio) window.spaceAudio.playHover();
            }

            // Update Tooltip
            if (this.tooltip) {
              this.ttName.textContent = hitObj.nodeData.name;
              this.ttRole.textContent = hitObj.nodeData.role;
              this.ttPillar.textContent = hitObj.nodeData.pillarName || "AI & DATA Offering";
              this.tooltip.style.left = `${e.clientX}px`;
              this.tooltip.style.top = `${e.clientY}px`;
              this.tooltip.style.display = "flex";
            }
            return;
          }
        }

        if (this.hoveredObject) {
          this.hoveredObject = null;
          this.container.style.cursor = "default";
          if (this.tooltip) this.tooltip.style.display = "none";
        }
      }

      onPointerDown(e) {
        const rect = this.renderer.domElement.getBoundingClientRect();
        this.mouse.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
        this.mouse.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;

        this.raycaster.setFromCamera(this.mouse, this.camera);
        const meshes = this.celestialObjects.map(o => o.mesh);
        const intersects = this.raycaster.intersectObjects(meshes, true);

        if (intersects.length > 0) {
          const hitObj = this.findNodeDataObject(intersects[0].object);
          if (hitObj && hitObj.nodeData) {
            if (window.spaceAudio) window.spaceAudio.playSelect();
            window.solarApp.openDrawer(hitObj.nodeData);
            this.focusCelestialObject(hitObj);
          }
        }
      }

      focusCelestialObject(obj) {
        if (!obj || !obj.mesh) return;
        this.trackedObject = obj;
        this.isFlyingToTarget = true;
        this.flyStartTime = performance.now();
        this.flyDuration = 1200;

        const targetPos = new THREE.Vector3();
        obj.mesh.getWorldPosition(targetPos);

        this.flyStartTarget = this.controls.target.clone();
        this.flyStartCam = this.camera.position.clone();

        const dist = obj.type === "sun" ? 140 : (obj.type === "planet" ? 85 : (obj.type === "tgl" ? 48 : 28));
        this.followOffset = new THREE.Vector3(dist * 0.65, dist * 0.45, dist * 0.85);

        this.lastTargetPos.copy(targetPos);
        this.isFollowingTarget = false;

        // Show HUD status pill
        if (this.trackingStatusPill) {
          this.trackedNameSpan.textContent = obj.nodeData.name;
          this.trackingStatusPill.style.display = "flex";
        }
      }

      untrack() {
        this.trackedObject = null;
        this.isFlyingToTarget = false;
        this.isFollowingTarget = false;
        if (this.trackingStatusPill) {
          this.trackingStatusPill.style.display = "none";
        }
      }

      focusNodeById(nodeId) {
        const obj = this.celestialObjects.find(o => o.id === nodeId);
        if (obj) {
          this.focusCelestialObject(obj);
          window.solarApp.openDrawer(obj.nodeData);
        }
      }

      focusAsteroids() {
        this.untrack();
        if (!this.asteroidGroup) return;
        const targetPos = new THREE.Vector3(480, 0, 0);
        const endCamPos = new THREE.Vector3(560, 160, 240);
        this.camera.position.set(endCamPos.x, endCamPos.y, endCamPos.z);
        this.controls.target.set(targetPos.x, targetPos.y, targetPos.z);
        if (window.MASTER_WITHOUT_ROLE && window.MASTER_WITHOUT_ROLE[0]) {
          const sample = window.MASTER_WITHOUT_ROLE[0];
          window.solarApp.openDrawer({
            name: sample.name,
            role: "Talent Pool (Asteroid Belt)",
            sap: sample.sap,
            email: sample.email,
            location: sample.location,
            pillarName: "Talent Pool (Asteroid Belt)",
            bio: `${sample.name} is part of the 118 AI&DATA practitioners in the Talent Pool awaiting or preparing for PY27 contribution assignments.`
          });
        }
      }

      resetCamera() {
        this.untrack();
        this.camera.position.set(0, 520, 920);
        this.controls.target.set(0, 0, 0);
        if (window.spaceAudio) window.spaceAudio.playSelect();
      }

      setSpeed(val) {
        this.speedMultiplier = parseFloat(val);
      }

      togglePause() {
        this.isPaused = !this.isPaused;
        return this.isPaused;
      }

      toggleLabels() {
        this.showLabels = !this.showLabels;
        this.labelsGroup.visible = this.showLabels;
        return this.showLabels;
      }

      toggleOrbits() {
        this.showOrbits = !this.showOrbits;
        this.orbitGroup.visible = this.showOrbits;
        return this.showOrbits;
      }

      onWindowResize() {
        const w = this.container.clientWidth || window.innerWidth;
        const h = this.container.clientHeight || window.innerHeight;
        this.camera.aspect = w / h;
        this.camera.updateProjectionMatrix();
        this.renderer.setSize(w, h);
      }
    }

    // ==========================================
    // COLLAPSIBLE HORIZONTAL ORG EXPLORER (D3.JS)
    // Bulletproof branch-by-branch hierarchy
    // Guaranteed Zero Overlap with generous node sizing
    // ==========================================
    class CollapsibleOrgExplorer {
      constructor(containerId) {
        this.container = document.getElementById(containerId);
        this.svg = d3.select("#diagram-svg");
        this.g = null;
        this.zoom = null;
        this.root = null;
        this.i = 0;
        this.duration = 450;
        this.cardWidth = 270;
        this.cardHeight = 64;
        this.pillarFilter = "ALL";
        this.isInitialized = false;
      }

      init() {
        if (this.isInitialized) return;
        this.isInitialized = true;

        this.g = this.svg.append("g").attr("class", "org-explorer-group");

        this.zoom = d3.zoom()
          .scaleExtent([0.15, 3.0])
          .on("zoom", (event) => {
            this.g.attr("transform", event.transform);
          });

        this.svg.call(this.zoom);

        this.buildTreeData();
        this.update(this.root);
        this.ensureVisibleAndCentered(true);
      }

      ensureVisibleAndCentered(immediate = false) {
        if (!this.isInitialized) {
          this.init();
          return;
        }

        const runFit = () => {
          if (!this.container || !this.g) return;
          const containerRect = this.container.getBoundingClientRect();
          if (containerRect.width < 50 || containerRect.height < 50) return;

          try {
            const bounds = this.g.node().getBBox();
            const fullWidth = containerRect.width;
            const fullHeight = containerRect.height;

            if (!bounds || bounds.width === 0 || bounds.height === 0) {
              const defaultTransform = d3.zoomIdentity
                .translate(80, fullHeight / 2)
                .scale(0.85);
              this.svg.call(this.zoom.transform, defaultTransform);
              return;
            }

            const width = Math.max(bounds.width, 350);
            const height = Math.max(bounds.height, 250);

            const midX = bounds.x + width / 2;
            const midY = bounds.y + height / 2;

            const scale = Math.min(1.05, Math.max(0.35, 0.88 / Math.max(width / fullWidth, height / fullHeight)));
            const tx = fullWidth / 2 - scale * midX;
            const ty = fullHeight / 2 - scale * midY;

            if (immediate) {
              this.svg.call(this.zoom.transform, d3.zoomIdentity.translate(tx, ty).scale(scale));
            } else {
              this.svg.transition().duration(400).call(
                this.zoom.transform,
                d3.zoomIdentity.translate(tx, ty).scale(scale)
              );
            }
          } catch(e) {
            console.warn("Auto-center fit calculation failed:", e);
          }
        };

        runFit();
        requestAnimationFrame(() => {
          runFit();
          setTimeout(runFit, 50);
          setTimeout(runFit, 200);
        });
      }

      buildTreeData() {
        const allNodes = window.SOLAR_SYSTEM_DATA || [];
        const nodeMap = {};
        allNodes.forEach(n => {
          nodeMap[n.id] = { ...n, children: [] };
        });

        let rootItem = null;
        allNodes.forEach(n => {
          if (!n.parentId) {
            rootItem = nodeMap[n.id];
          } else if (nodeMap[n.parentId]) {
            nodeMap[n.parentId].children.push(nodeMap[n.id]);
          }
        });

        this.root = d3.hierarchy(rootItem, d => d.children);
        this.root.x0 = (this.container.clientHeight || window.innerHeight) / 2;
        this.root.y0 = 60;

        // Default: Root Level 0 and Level 1 (MOLs & Enablers) are expanded.
        // All children of Level 1 start collapsed!
        if (this.root.children) {
          this.root.children.forEach(c => this.collapseNode(c));
        }
      }

      collapseNode(d) {
        if (d.children) {
          d._children = d.children;
          d._children.forEach(c => this.collapseNode(c));
          d.children = null;
        }
      }

      expandNode(d) {
        if (d._children) {
          d.children = d._children;
          d.children.forEach(c => this.expandNode(c));
          d._children = null;
        }
      }

      update(source) {
        // Guaranteed spacious layout so NOTHING ever overlaps:
        // 96px vertical distance between card centers (64px card + 32px clear gap)
        // 350px horizontal level spacing (270px card + 80px connecting curve gap)
        const treeLayout = d3.tree().nodeSize([96, 350]);
        treeLayout.separation((a, b) => (a.parent === b.parent ? 1.08 : 1.25));

        const treeData = treeLayout(this.root);

        const nodes = treeData.descendants().filter(d => {
          if (this.pillarFilter === "ALL") return true;
          if (d.depth === 0) return true;
          let cur = d;
          while (cur) {
            if (cur.data && cur.data.pillarId === this.pillarFilter) return true;
            cur = cur.parent;
          }
          return false;
        });

        const links = treeData.links().filter(l => {
          return nodes.includes(l.source) && nodes.includes(l.target);
        });

        // Assign persistent unique id to each node
        nodes.forEach(d => {
          if (!d.uniqueId) d.uniqueId = ++this.i;
        });

        // ---------------------------------------------
        // 1. LINKS SELECTION
        // ---------------------------------------------
        const link = this.g.selectAll("path.tree-link")
          .data(links, d => d.target.uniqueId);

        const linkEnter = link.enter().insert("path", "g")
          .attr("class", "tree-link")
          .attr("fill", "none")
          .attr("stroke", d => d.target.data.color || "#86BC25")
          .attr("stroke-opacity", 0.45)
          .attr("stroke-width", 2)
          .attr("d", d => {
            const o = { x: source.x0 !== undefined ? source.x0 : source.x, y: source.y0 !== undefined ? source.y0 : source.y };
            return d3.linkHorizontal().x(d => d.y).y(d => d.x)({ source: o, target: o });
          });

        const linkUpdate = linkEnter.merge(link);
        linkUpdate.transition().duration(this.duration)
          .attr("stroke", d => d.target.data.color || "#86BC25")
          .attr("stroke-opacity", 0.45)
          .attr("stroke-width", 2)
          .attr("d", d3.linkHorizontal().x(d => d.y).y(d => d.x));

        link.exit().transition().duration(this.duration)
          .attr("d", d => {
            const o = { x: source.x, y: source.y };
            return d3.linkHorizontal().x(d => d.y).y(d => d.x)({ source: o, target: o });
          })
          .remove();

        // ---------------------------------------------
        // 2. NODES SELECTION
        // ---------------------------------------------
        const node = this.g.selectAll("g.tree-card-node")
          .data(nodes, d => d.uniqueId);

        const nodeEnter = node.enter().append("g")
          .attr("class", "tree-card-node")
          .attr("transform", d => `translate(${source.y0 !== undefined ? source.y0 : source.y},${source.x0 !== undefined ? source.x0 : source.x})`)
          .style("opacity", 0)
          .style("cursor", "pointer")
          .on("click", (event, d) => {
            event.stopPropagation();
            this.toggle(d);
          });

        // Card background rect
        nodeEnter.append("rect")
          .attr("class", "tree-card-rect")
          .attr("x", 0)
          .attr("y", -this.cardHeight / 2)
          .attr("width", this.cardWidth)
          .attr("height", this.cardHeight)
          .attr("rx", 10)
          .attr("fill", "rgba(6, 14, 34, 0.94)")
          .attr("stroke", d => d.data.color || "#86BC25")
          .attr("stroke-width", 1.5)
          .attr("filter", "drop-shadow(0 4px 16px rgba(0,0,0,0.65))");

        // Left Colored Accent Stripe
        nodeEnter.append("rect")
          .attr("x", 0)
          .attr("y", -this.cardHeight / 2)
          .attr("width", 5)
          .attr("height", this.cardHeight)
          .attr("rx", 2)
          .attr("fill", d => d.data.color || "#86BC25");

        // Avatar Circle
        nodeEnter.append("circle")
          .attr("cx", 26)
          .attr("cy", 0)
          .attr("r", 15)
          .attr("fill", d => d.data.color || "#86BC25");

        nodeEnter.append("text")
          .attr("x", 26)
          .attr("y", 4)
          .attr("text-anchor", "middle")
          .attr("fill", "#fff")
          .attr("font-size", "10px")
          .attr("font-weight", "800")
          .attr("font-family", "Inter, sans-serif")
          .text(d => d.data.acronym || (d.data.name || "").substring(0, 2).toUpperCase());

        // Name text (strictly truncated)
        nodeEnter.append("text")
          .attr("class", "node-text-name")
          .attr("x", 48)
          .attr("y", -8)
          .attr("fill", "#fff")
          .attr("font-size", "12px")
          .attr("font-weight", "700")
          .attr("font-family", "Plus Jakarta Sans, sans-serif")
          .text(d => {
            const n = d.data.name || "";
            return n.length > 22 ? n.substring(0, 20) + "..." : n;
          });

        // Role text (strictly truncated)
        nodeEnter.append("text")
          .attr("class", "node-text-role")
          .attr("x", 48)
          .attr("y", 8)
          .attr("fill", d => d.data.color || "#86BC25")
          .attr("font-size", "10px")
          .attr("font-weight", "600")
          .attr("font-family", "Inter, sans-serif")
          .text(d => {
            const r = d.data.role || "";
            return r.length > 26 ? r.substring(0, 24) + "..." : r;
          });

        // Subtitle info
        nodeEnter.append("text")
          .attr("x", 48)
          .attr("y", 22)
          .attr("class", "node-text-meta")
          .attr("fill", "#94A3B8")
          .attr("font-size", "9px")
          .attr("font-family", "Inter, sans-serif")
          .text(d => `${d.data.sap ? d.data.sap.split('/')[0].trim() : 'Practitioner'} • ${d.data.location ? d.data.location.split(',')[0].trim() : 'ADMX'}`);

        // Expand/Collapse Badge on Right Edge
        const badgeGroup = nodeEnter.append("g")
          .attr("class", "node-badge-group")
          .attr("transform", `translate(${this.cardWidth - 24}, 0)`);

        badgeGroup.append("circle")
          .attr("r", 12)
          .attr("class", "node-badge-circle")
          .attr("fill", d => (d._children ? (d.data.color || "#FFB800") : "rgba(255,255,255,0.14)"))
          .attr("stroke", "#fff")
          .attr("stroke-width", 1);

        badgeGroup.append("text")
          .attr("class", "node-badge-text")
          .attr("text-anchor", "middle")
          .attr("dy", 3.5)
          .attr("font-size", "9px")
          .attr("font-weight", "800")
          .attr("fill", d => (d._children ? "#000" : "#fff"))
          .text(d => {
            if (d._children) return `+${d._children.length}`;
            if (d.children) return "−";
            return "";
          });

        // UPDATE PHASE
        const nodeUpdate = nodeEnter.merge(node);
        nodeUpdate.transition().duration(this.duration)
          .attr("transform", d => `translate(${d.y},${d.x})`)
          .style("opacity", 1);

        // Update badge visibility & contents
        nodeUpdate.select(".node-badge-group")
          .style("display", d => (d.children || d._children ? "block" : "none"));

        nodeUpdate.select(".node-badge-circle")
          .attr("fill", d => (d._children ? (d.data.color || "#FFB800") : "rgba(255,255,255,0.14)"));

        nodeUpdate.select(".node-badge-text")
          .attr("fill", d => (d._children ? "#000" : "#fff"))
          .text(d => {
            if (d._children) return `+${d._children.length}`;
            if (d.children) return "−";
            return "";
          });

        // EXIT PHASE
        node.exit().transition().duration(this.duration)
          .attr("transform", d => `translate(${source.y},${source.x})`)
          .style("opacity", 0)
          .remove();

        // Save positions for next transition
        nodes.forEach(d => {
          d.x0 = d.x;
          d.y0 = d.y;
        });
      }

      toggle(d) {
        if (d.children) {
          d._children = d.children;
          d.children = null;
        } else if (d._children) {
          d.children = d._children;
          d._children = null;
        }
        if (window.spaceAudio) window.spaceAudio.playSelect();
        window.solarApp.openDrawer(d.data);
        this.update(d);
      }

      collapseToCore() {
        if (this.root.children) {
          this.root.children.forEach(c => this.collapseNode(c));
        }
        this.update(this.root);
        this.zoomFit();
      }

      expandMOLs() {
        // Expand Level 1 & 2 (MOLs, Enablers and their direct reports)
        if (this.root._children) {
          this.root.children = this.root._children;
          this.root._children = null;
        }
        if (this.root.children) {
          this.root.children.forEach(c => {
            if (c._children) {
              c.children = c._children;
              c._children = null;
            }
            if (c.children) {
              c.children.forEach(gc => this.collapseNode(gc));
            }
          });
        }
        this.update(this.root);
        this.zoomFit();
      }

      expandAll() {
        const expandAllNodes = (d) => {
          if (d._children) {
            d.children = d._children;
            d._children = null;
          }
          if (d.children) d.children.forEach(expandAllNodes);
        };
        expandAllNodes(this.root);
        this.update(this.root);
        this.zoomFit();
      }

      searchAndFocus(query) {
        if (!query) return;
        const q = query.toLowerCase().trim();

        let matched = null;
        const search = (d) => {
          if (matched) return;
          const name = (d.data.name || "").toLowerCase();
          const role = (d.data.role || "").toLowerCase();
          if (name.includes(q) || role.includes(q)) {
            matched = d;
            return;
          }
          const list = d.children || d._children || [];
          for (let c of list) search(c);
        };
        search(this.root);

        if (matched) {
          // Expand all parent nodes up to root
          let cur = matched;
          while (cur.parent) {
            if (cur.parent._children) {
              cur.parent.children = cur.parent._children;
              cur.parent._children = null;
            }
            cur = cur.parent;
          }
          this.update(this.root);

          const width = this.container.clientWidth || window.innerWidth;
          const height = this.container.clientHeight || window.innerHeight;
          const scale = 1.0;
          const x = width / 2 - matched.y;
          const y = height / 2 - matched.x;

          this.svg.transition().duration(750).call(
            this.zoom.transform,
            d3.zoomIdentity.translate(x, y).scale(scale)
          );

          window.solarApp.openDrawer(matched.data);
        }
      }

      setFilter(pillarId) {
        this.pillarFilter = pillarId;
        this.update(this.root);
        this.zoomFit();
      }

      zoomFit() {
        this.ensureVisibleAndCentered(false);
      }

      zoomIn() {
        this.svg.transition().duration(300).call(this.zoom.scaleBy, 1.3);
      }

      zoomOut() {
        this.svg.transition().duration(300).call(this.zoom.scaleBy, 0.77);
      }
    }

    // ==========================================
    // TALENT DIRECTORY (MASTER DB - 254 PRACTITIONERS)
    // ==========================================
    class TalentDirectory {
      constructor(containerId) {
        this.container = document.getElementById(containerId);
        this.allData = window.MASTER_ALL_PEOPLE || [];
        this.filteredData = [...this.allData];
        this.viewMode = "grid";
        this.currentPage = 1;
        this.pageSize = 24;
        this.searchQuery = "";
        this.statusFilter = "ALL";
        this.sapFilter = "ALL";
        this.locationFilter = "ALL";
      }

      init() {
        this.applyFilters();
      }

      onSearch(query) {
        this.searchQuery = (query || "").toLowerCase().trim();
        this.currentPage = 1;
        this.applyFilters();
      }

      onFilterChange() {
        this.statusFilter = document.getElementById("dir-status-filter").value;
        this.sapFilter = document.getElementById("dir-sap-filter").value;
        this.locationFilter = document.getElementById("dir-location-filter").value;
        this.currentPage = 1;
        this.applyFilters();
      }

      setViewMode(mode) {
        this.viewMode = mode;
        document.getElementById("btn-view-grid").classList.toggle("active", mode === "grid");
        document.getElementById("btn-view-table").classList.toggle("active", mode === "table");
        this.renderContent();
      }

      applyFilters() {
        this.filteredData = this.allData.filter(p => {
          if (this.searchQuery) {
            const matchName = (p.name || "").toLowerCase().includes(this.searchQuery);
            const matchRole = (p.primaryRole || "").toLowerCase().includes(this.searchQuery);
            const matchEmail = (p.email || "").toLowerCase().includes(this.searchQuery);
            const matchTg = (p.talentGroup || "").toLowerCase().includes(this.searchQuery);
            const matchSap = (p.sap || "").toLowerCase().includes(this.searchQuery);
            if (!matchName && !matchRole && !matchEmail && !matchTg && !matchSap) return false;
          }

          if (this.statusFilter === "WITH_ROLE" && p.hasRole !== "YES") return false;
          if (this.statusFilter === "POOL" && p.hasRole !== "NO") return false;
          if (this.sapFilter !== "ALL" && p.sap !== this.sapFilter) return false;
          if (this.locationFilter !== "ALL" && !(p.location || "").includes(this.locationFilter)) return false;

          return true;
        });

        this.renderContent();
        this.renderPagination();
      }

      renderContent() {
        const target = document.getElementById("directory-content-target");
        if (!target) return;

        const startIdx = (this.currentPage - 1) * this.pageSize;
        const pageItems = this.filteredData.slice(startIdx, startIdx + this.pageSize);

        if (pageItems.length === 0) {
          target.innerHTML = `
            <div style="text-align:center; padding:60px 20px; color:var(--text-muted);">
              <div style="font-size:36px; margin-bottom:12px;">🔍</div>
              <div style="font-size:16px; font-weight:700; color:#fff;">No practitioners found</div>
              <div style="font-size:13px; margin-top:4px;">Try clearing search filters or selecting 'All Practitioners'</div>
            </div>`;
          return;
        }

        if (this.viewMode === "grid") {
          let html = '<div class="dir-grid">';
          pageItems.forEach(p => {
            const isAssigned = p.hasRole === "YES";
            const color = isAssigned ? "var(--deloitte-green)" : "#94A3B8";
            const initials = p.name.split(" ").slice(0, 2).map(w => w[0]).join("").toUpperCase();

            html += `
              <div class="dir-talent-card" style="--card-accent: ${color};" onclick="window.solarApp.openDrawerByPersonName('${encodeURIComponent(p.name)}')">
                <div class="dir-card-header">
                  <div class="dir-card-avatar" style="background:${color};">${initials}</div>
                  <div class="dir-card-names">
                    <div class="dir-card-name">${p.name}</div>
                    <div class="dir-card-role">${p.primaryRole}</div>
                  </div>
                </div>
                <div style="font-size:11px; color:var(--text-secondary); margin-bottom:6px;">
                  <span>💼 ${p.sap}</span> • <span>📍 ${p.location}</span>
                </div>
                <div style="font-size:11px; color:var(--text-muted); margin-bottom:12px;">
                  Group: ${p.talentGroup || 'General Delivery'}
                </div>
                <div class="dir-card-tags">
                  <span class="dir-pill-tag" style="background:${isAssigned ? 'rgba(134,188,37,0.15); color:var(--deloitte-green);' : 'rgba(148,163,184,0.15); color:#94A3B8;'}">
                    ${isAssigned ? '✓ Assigned Role' : '🪨 Talent Pool'}
                  </span>
                  <span class="dir-pill-tag">${p.molGroup || 'Offering'}</span>
                  ${p.email ? `<span class="dir-pill-tag" style="margin-left:auto;">${p.email.split('@')[0]}</span>` : ''}
                </div>
              </div>`;
          });
          html += '</div>';
          target.innerHTML = html;
        } else {
          let html = `
            <div class="dir-table-wrap">
              <table class="dir-table">
                <thead>
                  <tr>
                    <th>Practitioner Name</th>
                    <th>Contribution Role</th>
                    <th>SAP Grade</th>
                    <th>Talent Group</th>
                    <th>Location</th>
                    <th>Status</th>
                    <th>Contact</th>
                  </tr>
                </thead>
                <tbody>`;
          pageItems.forEach(p => {
            const isAssigned = p.hasRole === "YES";
            html += `
              <tr onclick="window.solarApp.openDrawerByPersonName('${encodeURIComponent(p.name)}')">
                <td style="font-weight:700; color:#fff;">${p.name}</td>
                <td>${p.primaryRole}</td>
                <td>${p.sap}</td>
                <td>${p.talentGroup || '-'}</td>
                <td>${p.location}</td>
                <td>
                  <span class="dir-pill-tag" style="background:${isAssigned ? 'rgba(134,188,37,0.15); color:var(--deloitte-green);' : 'rgba(148,163,184,0.15); color:#94A3B8;'}">
                    ${isAssigned ? 'Assigned' : 'Talent Pool'}
                  </span>
                </td>
                <td style="font-family:monospace; font-size:11px;">${escHtml(p.email)}</td>
              </tr>`;
          });
          html += `</tbody></table></div>`;
          target.innerHTML = html;
        }
      }

      renderPagination() {
        const target = document.getElementById("dir-pagination-target");
        if (!target) return;

        const totalPages = Math.ceil(this.filteredData.length / this.pageSize);
        if (totalPages <= 1) {
          target.innerHTML = '';
          return;
        }

        let html = '';
        html += `<button class="dir-page-btn" ${this.currentPage === 1 ? 'disabled' : ''} onclick="window.solarApp.directoryView.goToPage(${this.currentPage - 1})">Previous</button>`;
        
        for (let i = 1; i <= Math.min(totalPages, 8); i++) {
          html += `<button class="dir-page-btn ${this.currentPage === i ? 'active' : ''}" onclick="window.solarApp.directoryView.goToPage(${i})">${i}</button>`;
        }

        if (totalPages > 8) {
          html += `<span style="color:var(--text-muted); padding:0 4px;">...</span>`;
          html += `<button class="dir-page-btn ${this.currentPage === totalPages ? 'active' : ''}" onclick="window.solarApp.directoryView.goToPage(${totalPages})">${totalPages}</button>`;
        }

        html += `<button class="dir-page-btn" ${this.currentPage === totalPages ? 'disabled' : ''} onclick="window.solarApp.directoryView.goToPage(${this.currentPage + 1})">Next</button>`;

        target.innerHTML = html;
      }

      goToPage(page) {
        this.currentPage = page;
        this.renderContent();
        this.renderPagination();
        const viewDir = document.getElementById("view-directory");
        if (viewDir) viewDir.scrollTop = 0;
      }

      exportCSV() {
        const headers = ["Name", "Status", "Has Role", "SAP Grade", "Offering Group", "TGL", "Talent Group", "Email", "Location", "Primary Contribution Role", "Evaluator"];
        const rows = this.filteredData.map(p => [
          `"${p.name.replace(/"/g, '""')}"`,
          `"${p.status}"`,
          `"${p.hasRole}"`,
          `"${p.sap}"`,
          `"${p.molGroup || ''}"`,
          `"${p.tgl || ''}"`,
          `"${p.talentGroup || ''}"`,
          `"${p.email || ''}"`,
          `"${p.location || ''}"`,
          `"${p.primaryRole.replace(/"/g, '""')}"`,
          `"${p.evaluator || ''}"`
        ]);

        const csvContent = "\uFEFF" + [headers.join(",")].concat(rows.map(r => r.join(","))).join("\r\n");
        const blob = new Blob([csvContent], { type: "text/csv;charset=utf-8;" });
        const url = URL.createObjectURL(blob);
        const link = document.createElement("a");
        link.setAttribute("href", url);
        link.setAttribute("download", "Deloitte_AI_DATA_Talent_Directory.csv");
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
      }
    }

    // ==========================================
    // MAIN APP CONTROLLER
    // ==========================================
    class SolarApp {
      constructor() {
        this.currentView = "solar-3d";
        this.solar3D = null;
        this.diagramView = null;
        this.directoryView = null;
        this.selectedNode = null;
      }

      init() {
        console.log("🌌 Booting KEI Enterprise Experience...");

        this.solar3D = new SolarSystem3D("solar-3d-canvas-container");
        this.solar3D.init();

        this.directoryView = new TalentDirectory("directory-content-target");
        this.directoryView.init();

        this.setupSearch();
        this.initTheme();

        document.addEventListener("click", (e) => {
          const dropdown = document.getElementById("search-results-dropdown");
          const searchInput = document.getElementById("global-search-input");
          if (dropdown && !dropdown.contains(e.target) && e.target !== searchInput) {
            dropdown.classList.remove("visible");
          }
        });

        document.addEventListener("keydown", (e) => {
          if (e.key === "/" && document.activeElement.tagName !== "INPUT") {
            e.preventDefault();
            const input = document.getElementById("global-search-input");
            if (input) {
              input.focus();
              input.select();
            }
          }
          if (e.key === "Escape") {
            this.closeDrawer();
            this.closeStatsModal();
            this.closeExcelModal();
          }
        });
      }

      switchView(viewMode) {
        if (this.currentView === viewMode) return;
        this.currentView = viewMode;

        if (window.spaceAudio) window.spaceAudio.playSelect();

        document.querySelectorAll(".nav-tab-btn").forEach(btn => {
          btn.classList.toggle("active", btn.dataset.view === viewMode);
        });

        const views = {
          "solar-3d": document.getElementById("view-solar-3d"),
          "diagram": document.getElementById("view-diagram"),
          "directory": document.getElementById("view-directory"),
          "pillars-tech": document.getElementById("view-pillars-tech")
        };

        Object.keys(views).forEach(k => {
          if (views[k]) {
            views[k].classList.toggle("active-view", k === viewMode);
          }
        });

        if (viewMode === "diagram") {
          if (!this.diagramView) {
            this.diagramView = new CollapsibleOrgExplorer("diagram-container");
            this.diagramView.init();
          }
          // Zero-delay auto centering and fit
          this.diagramView.ensureVisibleAndCentered(true);
        }

        if (viewMode === "directory") {
          if (this.directoryView) {
            this.directoryView.renderContent();
          }
        }
      }

      // Diagram View Helpers
      onDiagramPillarFilter(pillarId) {
        if (this.diagramView) this.diagramView.setFilter(pillarId);
      }
      onDiagramSearch(query) {
        if (this.diagramView) this.diagramView.searchAndFocus(query);
      }
      diagramZoomFit() {
        if (this.diagramView) this.diagramView.zoomFit();
      }
      diagramCollapseToCore() {
        if (this.diagramView) this.diagramView.collapseToCore();
      }
      diagramExpandMOLs() {
        if (this.diagramView) this.diagramView.expandMOLs();
      }
      diagramExpandAll() {
        if (this.diagramView) this.diagramView.expandAll();
      }
      diagramZoomIn() {
        if (this.diagramView) this.diagramView.zoomIn();
      }
      diagramZoomOut() {
        if (this.diagramView) this.diagramView.zoomOut();
      }

      setupSearch() {
        const input = document.getElementById("global-search-input");
        const dropdown = document.getElementById("search-results-dropdown");
        if (!input || !dropdown) return;

        input.addEventListener("input", (e) => {
          const q = (e.target.value || "").toLowerCase().trim();
          if (!q) {
            dropdown.classList.remove("visible");
            dropdown.innerHTML = "";
            return;
          }

          const matches = (window.MASTER_ALL_PEOPLE || []).filter(p => 
            p.name.toLowerCase().includes(q) ||
            p.primaryRole.toLowerCase().includes(q) ||
            (p.talentGroup || "").toLowerCase().includes(q)
          ).slice(0, 8);

          if (matches.length === 0) {
            dropdown.innerHTML = `<div class="search-item empty" style="color:var(--text-muted); font-size:12px; padding:10px;">No results matching "${escHtml(q)}"</div>`;
          } else {
            let html = "";
            matches.forEach(p => {
              const initials = p.name.split(" ").slice(0, 2).map(w => w[0]).join("").toUpperCase();
              html += `
                <div class="search-item" onclick="window.solarApp.openDrawerByPersonName('${encodeURIComponent(p.name)}')">
                  <div class="search-acronym" style="background:${p.hasRole === 'YES' ? 'var(--deloitte-green)' : '#94A3B8'}">${initials}</div>
                  <div class="search-info">
                    <div class="search-name">${p.name}</div>
                    <div class="search-role">${p.primaryRole} • ${p.sap}</div>
                  </div>
                </div>`;
            });
            dropdown.innerHTML = html;
          }
          dropdown.classList.add("visible");
        });
      }

      openDrawer(nodeData) {
        this.selectedNode = nodeData;
        const drawer = document.getElementById("node-detail-drawer");
        if (!drawer) return;

        const color = nodeData.color || (nodeData.hasRole === "YES" ? "var(--deloitte-green)" : "#94A3B8");
        const initials = nodeData.acronym || (nodeData.name || "").split(" ").slice(0, 2).map(w => w[0]).join("").toUpperCase() || "TM";

        const avatar = document.getElementById("drawer-avatar");
        avatar.textContent = initials;
        avatar.style.background = color;

        document.getElementById("drawer-name").textContent = nodeData.name;
        document.getElementById("drawer-role").textContent = nodeData.role || nodeData.primaryRole;
        document.getElementById("drawer-role").style.color = color;

        document.getElementById("drawer-sap").textContent = nodeData.sap || "-";
        document.getElementById("drawer-pillar").textContent = nodeData.pillarName || nodeData.molGroup || "Offering Operations";
        document.getElementById("drawer-location").textContent = nodeData.location || "ADMX Delivery Center";
        document.getElementById("drawer-evaluator").textContent = nodeData.evaluator || "Offering Leadership";

        document.getElementById("drawer-bio").textContent = nodeData.bio || `${nodeData.name} is a key contributor to the Deloitte AI & DATA Offering for PY27.`;

        // Responsibilities
        const respList = document.getElementById("drawer-responsibilities");
        respList.innerHTML = "";
        const resps = nodeData.responsibilities || [
          "Leadership in offering community events and active practitioner mentoring",
          "Contribution to strategic client pursuits and alliance enablement",
          "Adherence to offering quality benchmarks and technical rigor"
        ];
        resps.forEach(r => {
          const li = document.createElement("li");
          li.textContent = r;
          respList.appendChild(li);
        });

        // Tech stack tags
        const techBox = document.getElementById("drawer-tech-tags");
        techBox.innerHTML = "";
        const techs = nodeData.tech || ["Cloud Data Architecture", "Deloitte Methodologies", "Enterprise AI"];
        techs.forEach(t => {
          const span = document.createElement("span");
          span.className = "dir-pill-tag";
          span.textContent = t;
          techBox.appendChild(span);
        });

        drawer.classList.add("open");
      }

      openDrawerByPersonName(encodedName) {
        const name = decodeURIComponent(encodedName);
        const person = (window.MASTER_ALL_PEOPLE || []).find(p => p.name === name);
        if (person) {
          const node = (window.SOLAR_SYSTEM_DATA || []).find(n => n.name.toLowerCase() === name.toLowerCase()) || {
            name: person.name,
            role: person.primaryRole,
            acronym: person.name.split(" ").slice(0, 2).map(w => w[0]).join("").toUpperCase(),
            sap: person.sap,
            email: person.email,
            location: person.location,
            pillarName: person.molGroup || "AI&DATA Talent Pool",
            evaluator: person.evaluator,
            hasRole: person.hasRole,
            bio: `${person.name} is an active practitioner at Deloitte ADMX specializing in ${person.primaryRole}.`,
            color: person.hasRole === "YES" ? "var(--deloitte-green)" : "#94A3B8"
          };
          this.openDrawer(node);
        }
      }

      closeDrawer() {
        const drawer = document.getElementById("node-detail-drawer");
        if (drawer) drawer.classList.remove("open");
      }

      flyToCurrentDrawerNode() {
        if (!this.selectedNode) return;
        this.switchView("solar-3d");
        this.closeDrawer();

        const match = this.solar3D.celestialObjects.find(o => 
          o.nodeData && (o.nodeData.id === this.selectedNode.id || o.nodeData.name.toLowerCase() === this.selectedNode.name.toLowerCase())
        );

        if (match) {
          this.solar3D.focusCelestialObject(match);
        } else {
          this.solar3D.focusAsteroids();
        }
      }

      copyCurrentEmail() {
        if (!this.selectedNode) return;
        let email = this.selectedNode.email;
        if (!email) {
          const p = (window.MASTER_ALL_PEOPLE || []).find(x => x.name.toLowerCase() === this.selectedNode.name.toLowerCase());
          if (p) email = p.email;
        }
        if (email) {
          navigator.clipboard.writeText(email);
          const btn = document.getElementById("drawer-btn-copy-email");
          const original = btn.textContent;
          btn.textContent = "✓ Copied!";
          setTimeout(() => btn.textContent = original, 1800);
        }
      }

      // Solar 3D Controls
      focusNode(nodeId) {
        if (this.currentView !== "solar-3d") this.switchView("solar-3d");
        this.solar3D.focusNodeById(nodeId);
      }
      focusAsteroids() {
        if (this.currentView !== "solar-3d") this.switchView("solar-3d");
        this.solar3D.focusAsteroids();
      }
      resetCamera() {
        this.solar3D.resetCamera();
      }
      togglePause() {
        const isPaused = this.solar3D.togglePause();
        const btn = document.getElementById("btn-pause-orbit");
        if (btn) btn.textContent = isPaused ? "▶ Resume" : "⏸ Pause";
      }
      setOrbitSpeed(val) {
        this.solar3D.setSpeed(val);
        const lbl = document.getElementById("speed-val-label");
        if (lbl) lbl.textContent = `${val}x`;
      }
      toggleLabels() {
        this.solar3D.toggleLabels();
      }
      toggleOrbits() {
        this.solar3D.toggleOrbits();
      }
      triggerComet() {
        if (this.solar3D.cometRef) {
          this.focusNode(this.solar3D.cometRef.id);
        }
      }

      // Audio
      toggleAudio() {
        const enabled = window.spaceAudio.toggle();
        const btn = document.getElementById("btn-audio-toggle");
        if (btn) {
          btn.innerHTML = enabled ? `
            <div class="audio-visualizer-bar">
              <div class="audio-bar" style="animation-delay:0s"></div>
              <div class="audio-bar" style="animation-delay:0.2s"></div>
              <div class="audio-bar" style="animation-delay:0.4s"></div>
            </div>
            Audio On` : `🔇 Audio`;
        }
      }

      // Modals
      openStatsModal() {
        document.getElementById("modal-stats").classList.add("open");
      }
      closeStatsModal() {
        document.getElementById("modal-stats").classList.remove("open");
      }
      openExcelModal() {
        document.getElementById("modal-excel").classList.add("open");
      }
      toggleTheme() {
        const html = document.documentElement;
        const currentTheme = html.getAttribute("data-theme") || "dark";
        const newTheme = currentTheme === "dark" ? "light" : "dark";
        html.setAttribute("data-theme", newTheme);
        localStorage.setItem("kei-theme-preference", newTheme);

        const btn = document.getElementById("btn-theme-toggle");
        if (btn) {
          btn.innerHTML = newTheme === "light" ? "☀️ Light Mode" : "🌙 Dark Mode";
        }

        if (this.solar3D && this.solar3D.onThemeChange) {
          this.solar3D.onThemeChange(newTheme);
        }
      }

      initTheme() {
        const savedTheme = localStorage.getItem("kei-theme-preference") || "dark";
        document.documentElement.setAttribute("data-theme", savedTheme);
        const btn = document.getElementById("btn-theme-toggle");
        if (btn) {
          btn.innerHTML = savedTheme === "light" ? "☀️ Light Mode" : "🌙 Dark Mode";
        }
        if (this.solar3D && this.solar3D.onThemeChange) {
          this.solar3D.onThemeChange(savedTheme);
        }
      }

      closeExcelModal() {
        document.getElementById("modal-excel").classList.remove("open");
      }
      resetToDefaultData() {
        localStorage.clear();
        location.reload();
      }
      takeScreenshot() {
        try {
          const canvas = this.solar3D.renderer.domElement;
          const img = canvas.toDataURL("image/png");
          const link = document.createElement("a");
          link.download = `Deloitte_AI_DATA_Solar_PY27_${new Date().toISOString().split('T')[0]}.png`;
          link.href = img;
          link.click();
        } catch(e) {
          window.print();
        }
      }
    }

    // Launch Application
    // Escapa texto de usuario o de datos antes de insertarlo con innerHTML
function escHtml(s) {
  return String(s == null ? "" : s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"})[c]);
}

// Launch Application (el loader de index.html inyecta este archivo tras cargar data.json)
function launchSolarApp() {
  window.solarApp = new SolarApp();
  window.solarApp.init();
}
if (document.readyState === "loading") {
  window.addEventListener("DOMContentLoaded", launchSolarApp);
} else {
  launchSolarApp();
}


