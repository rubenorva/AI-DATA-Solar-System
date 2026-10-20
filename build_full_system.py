import json, re

# Load cleaned Master DB data
with open('master_clean_data.json', 'r', encoding='utf-8') as f:
    master = json.load(f)

people = master['people']
descriptions = master['descriptions']
open_roles = master['openRoles']

with_role = [p for p in people if p['hasRole'] == 'YES']
without_role = [p for p in people if p['hasRole'] == 'NO']

print(f"Total: {len(people)} | Con Rol: {len(with_role)} | Cinturón Asteroides: {len(without_role)}")

# Load base index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update navigation tabs:
# Tab 1: 3D Cosmos
# Tab 2: Organigrama Horizontal (Árbol)
# Tab 3: Directorio Master DB
# Tab 4: Roles & Vacantes (Diccionario)

old_nav = '''<nav class="view-nav-tabs">
        <button class="nav-tab-btn active" data-view="solar-3d" onclick="window.solarApp.switchView('solar-3d')">
          <span>🪐</span> 3D Cosmos
        </button>
        <button class="nav-tab-btn" data-view="radar-2d" onclick="window.solarApp.switchView('radar-2d')">
          <span>📡</span> Radar Táctico
        </button>
        <button class="nav-tab-btn" data-view="constellation" onclick="window.solarApp.switchView('constellation')">
          <span>✨</span> Constelación
        </button>
        <button class="nav-tab-btn" data-view="directory" onclick="window.solarApp.switchView('directory')">
          <span>👥</span> Directorio
        </button>
      </nav>'''

# Replace tabs with new ones
new_nav = '''<nav class="view-nav-tabs">
        <button class="nav-tab-btn active" data-view="solar-3d" onclick="window.solarApp.switchView('solar-3d')">
          <span>🪐</span> Sistema Solar 3D
        </button>
        <button class="nav-tab-btn" data-view="horizontal-tree" onclick="window.solarApp.switchView('horizontal-tree')">
          <span>🌳</span> Organigrama Horizontal
        </button>
        <button class="nav-tab-btn" data-view="directory" onclick="window.solarApp.switchView('directory')">
          <span>👥</span> Directorio Master DB (<span id="dir-count-badge">254</span>)
        </button>
        <button class="nav-tab-btn" data-view="roles-dict" onclick="window.solarApp.openExcelModal()">
          <span>📖</span> Roles & Vacantes (<span id="vacancies-count-badge">15</span>)
        </button>
      </nav>'''

if '<nav class="view-nav-tabs">' in html:
    # replace using regex or slice
    nav_start = html.find('<nav class="view-nav-tabs">')
    nav_end = html.find('</nav>', nav_start) + 6
    html = html[:nav_start] + new_nav + html[nav_end:]
    print("Navigation tabs updated!")

# 2. Add container for horizontal tree view and ensure containers are ready
views_block_old = '''    <!-- View 2: 2D Tactical Radar (Canvas) -->
    <section id="view-radar-2d" class="view-container">
      <canvas id="radar-canvas"></canvas>
    </section>

    <!-- View 3: Constellation Star Map (Canvas) -->
    <section id="view-constellation" class="view-container">
      <canvas id="constellation-canvas"></canvas>
    </section>'''

views_block_new = '''    <!-- View 2: Organigrama Horizontal Interactivo (D3 / SVG Tree) -->
    <section id="view-horizontal-tree" class="view-container" style="display:none; overflow:hidden; position:relative; background:radial-gradient(circle at 30% 50%, #08112b 0%, #030712 100%);">
      <div class="tree-view-toolbar" style="position:absolute; top:84px; left:24px; z-index:40; display:flex; gap:10px; align-items:center; background:rgba(11,18,38,0.85); backdrop-filter:blur(16px); padding:8px 16px; border-radius:30px; border:1px solid rgba(255,255,255,0.12);">
        <span style="font-size:12px; font-weight:700; color:#38bdf8;">🌳 Vista Organigrama Horizontal</span>
        <button class="dock-btn" onclick="window.solarApp.treeViewZoomFit()" style="padding:4px 10px; font-size:11px;">🔍 Ajustar Vista</button>
        <button class="dock-btn" onclick="window.solarApp.treeViewExpandAll()" style="padding:4px 10px; font-size:11px;">➕ Expandir Todo</button>
        <button class="dock-btn" onclick="window.solarApp.treeViewCollapseAll()" style="padding:4px 10px; font-size:11px;">➖ Contraer Nodos</button>
      </div>
      <div id="horizontal-tree-container" style="width:100%; height:100%; cursor:grab;">
        <svg id="horizontal-tree-svg" style="width:100%; height:100%;"></svg>
      </div>
    </section>

    <!-- View 3: Constellation Star Map (Canvas) -->
    <section id="view-constellation" class="view-container">
      <canvas id="constellation-canvas"></canvas>
    </section>'''

if 'id="view-radar-2d"' in html:
    html = html.replace(views_block_old, views_block_new)
    print("View containers updated with horizontal-tree!")

# 3. Add Asteroid Belt logic into SolarSystem3D
# Inject asteroid creation right inside SolarSystem3D after createPlanetarySystems()
asteroid_logic_js = '''
  // ==========================================
  // ASTEROID BELT (118 PRACTITIONERS SIN ROL)
  // ==========================================
  createAsteroidBelt() {
    const withoutRoleList = window.MASTER_WITHOUT_ROLE || [];
    if (withoutRoleList.length === 0) return;

    this.asteroidGroup = new THREE.Group();
    this.scene.add(this.asteroidGroup);

    const asteroidCount = withoutRoleList.length;
    // Anillo de asteroides ubicado después de los planetas principales (Radio 360 a 480)
    const beltInnerR = 370;
    const beltOuterR = 500;

    // Crear textura de partícula para asteroides
    const astTexture = this.createNoiseTexture("#71717a", "#d4d4d8", "planet");

    withoutRoleList.forEach((person, idx) => {
      // Posición orbital en el cinturón
      const angle = (idx / asteroidCount) * Math.PI * 2 + (Math.random() - 0.5) * 0.15;
      const distance = beltInnerR + Math.random() * (beltOuterR - beltInnerR);
      const yOffset = (Math.random() - 0.5) * 28;

      // Tamaño de roca asteroide
      const astSize = 2.2 + Math.random() * 1.6;
      const astGeo = new THREE.DodecahedronGeometry(astSize, 1);
      const astMat = new THREE.MeshStandardMaterial({
        color: new THREE.Color(0x94a3b8),
        roughness: 0.85,
        metalness: 0.2
      });

      const astMesh = new THREE.Mesh(astGeo, astMat);
      astMesh.position.set(
        Math.cos(angle) * distance,
        yOffset,
        Math.sin(angle) * distance
      );

      this.asteroidGroup.add(astMesh);

      // Metadata del asteroide (Practitioner sin rol)
      const objRef = {
        id: "asteroid-" + idx,
        mesh: astMesh,
        nodeData: {
          id: "asteroid-" + idx,
          name: person.name,
          role: "Practitioner en Espera de Rol (Cinturón de Asteroides)",
          acronym: "AST",
          pillarId: "asteroid-belt",
          pillarName: "Cinturón de Asteroides (Pool sin rol)",
          tier: "asteroid",
          color: "#94a3b8",
          size: astSize,
          tech: [person.sap, person.location, "AI&DATA Pool"].filter(Boolean),
          location: person.location || "ADMX",
          email: person.email || "",
          sapCategory: person.sap,
          hasRole: "NO",
          bio: `${person.name} es un practitioner del Offering de AI&DATA en espera o preparación para asignación de un Contribution Role oficial en PY27.`,
          responsibilities: [
            "Participación en proyectos cliente y capacitaciones",
            "Disponible para postulación a roles abiertos de contribución",
            "Alineación con Talent Group y monitoreo de horas"
          ]
        },
        type: "asteroid",
        orbitRadius: distance,
        orbitSpeed: 0.0018 + (Math.random() - 0.5) * 0.0006,
        angle: angle,
        worldPos: new THREE.Vector3()
      };

      this.celestialObjects.push(objRef);
      astMesh.userData = objRef;
    });

    // Anillo sutil del cinturón de asteroides
    const ringGeo = new THREE.RingGeometry(beltInnerR - 5, beltOuterR + 5, 128);
    const ringMat = new THREE.MeshBasicMaterial({
      color: 0x475569,
      side: THREE.DoubleSide,
      transparent: true,
      opacity: 0.06
    });
    const beltPlane = new THREE.Mesh(ringGeo, ringMat);
    beltPlane.rotation.x = Math.PI / 2;
    this.scene.add(beltPlane);

    console.log(`✨ Cinturón de asteroides creado con ${asteroidCount} practitioners sin rol asignado.`);
  }
'''

# Check where to call createAsteroidBelt
if 'createAsteroidBelt()' not in html:
    html = html.replace('this.createPlanetarySystems();', 'this.createPlanetarySystems();\n    this.createAsteroidBelt();')
    # add the method
    html = html.replace('createComet3DLabel(', asteroid_logic_js + '\n\n  createComet3DLabel(')
    print("createAsteroidBelt integrated into SolarSystem3D!")

# 4. Inject MASTER_WITHOUT_ROLE and MASTER_WITH_ROLE globally
data_inject = f'''
// Datos Oficiales Maestro PY27
window.MASTER_ALL_PEOPLE = {json.dumps(people, ensure_ascii=False)};
window.MASTER_WITH_ROLE = {json.dumps(with_role, ensure_ascii=False)};
window.MASTER_WITHOUT_ROLE = {json.dumps(without_role, ensure_ascii=False)};
window.MASTER_DESCRIPTIONS = {json.dumps(descriptions, ensure_ascii=False)};
window.MASTER_OPEN_ROLES = {json.dumps(open_roles, ensure_ascii=False)};
'''

if 'window.MASTER_ALL_PEOPLE' not in html:
    html = html.replace('// Global lookup maps & statistics', data_inject + '\n// Global lookup maps & statistics')
    print("Master clean datasets injected into global scope!")

# 5. Save updated index.html
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Successfully written updated index.html!")
