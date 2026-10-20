import sys
sys.stdout.reconfigure(encoding='utf-8')
import os
import re
import build_v4_perfect_app

print("Building Final Version 4 of KEI Solar & Org Explorer Application...")

# 1. Base HTML from build_v4_perfect_app.py
base_html = build_v4_perfect_app.html_content

# Additional high-contrast light theme CSS rules to insert right before </style>
light_theme_extra_css = '''
/* Additional High-Contrast Light Theme Overrides */
[data-theme="light"] .tgl-mol-card {
  background: #FFFFFF !important;
  border-color: rgba(15, 23, 42, 0.12) !important;
  box-shadow: 0 4px 18px rgba(15, 23, 42, 0.06) !important;
}
[data-theme="light"] .pillar-official-card {
  background: #FFFFFF !important;
  border-color: rgba(15, 23, 42, 0.12) !important;
  box-shadow: 0 4px 18px rgba(15, 23, 42, 0.06) !important;
}
[data-theme="light"] .pillar-brand-logo-wrap {
  background: #F8FAFC !important;
  border: 1px solid rgba(15, 23, 42, 0.08) !important;
}
[data-theme="light"] .node-drawer {
  background: rgba(255, 255, 255, 0.98) !important;
  border-left: 1px solid rgba(15, 23, 42, 0.15) !important;
  box-shadow: -10px 0 35px rgba(0, 0, 0, 0.12) !important;
}
[data-theme="light"] .drawer-prop-card {
  background: #F1F5F9 !important;
  border: 1px solid #E2E8F0 !important;
}
[data-theme="light"] .dir-talent-card {
  background: #FFFFFF !important;
  border-color: rgba(15, 23, 42, 0.12) !important;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04) !important;
}
[data-theme="light"] .dir-metric-card {
  background: #FFFFFF !important;
  border-color: rgba(15, 23, 42, 0.12) !important;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04) !important;
}
[data-theme="light"] .dir-table-wrap {
  background: #FFFFFF !important;
  border-color: rgba(15, 23, 42, 0.12) !important;
}
[data-theme="light"] .modal-card {
  background: #FFFFFF !important;
  border-color: rgba(15, 23, 42, 0.15) !important;
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.18) !important;
}
[data-theme="light"] .tree-card-rect {
  fill: #FFFFFF !important;
  stroke: rgba(15, 23, 42, 0.18) !important;
  filter: drop-shadow(0 4px 14px rgba(15, 23, 42, 0.09)) !important;
}
[data-theme="light"] .node-text-name {
  fill: #0F172A !important;
}
[data-theme="light"] .node-text-meta {
  fill: #475569 !important;
}
[data-theme="light"] .node-badge-circle {
  stroke: #0F172A !important;
}
'''

base_html = base_html.replace('</style>', light_theme_extra_css + '\n</style>')

# 2. Load Compiled Data
with open('app_data_compiled.js', 'r', encoding='utf-8') as f:
    compiled_data = f.read()

# 3. Load Base JavaScript Logic
with open('app_logic_v3.js', 'r', encoding='utf-8') as f:
    logic_js = f.read()

# =========================================================================
# ENHANCEMENT A: COMET DUST TRAIL (RASTRO DE POLVO) FOR PAMELA ESQUIVEL
# =========================================================================
old_setup_comet = '''      setupComet() {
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
      }'''

new_setup_comet = '''      setupComet() {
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
      }'''

old_update_comet = '''      updateComet(delta) {
        if (!this.cometRef) return;
        this.cometRef.angle += 0.012 * delta * 15;
        const a = 420;
        const b = 180;
        const x = Math.cos(this.cometRef.angle) * a;
        const z = Math.sin(this.cometRef.angle) * b;
        const y = Math.sin(this.cometRef.angle * 2) * 60;
        this.cometGroup.position.set(x, y, z);
      }'''

new_update_comet = '''      updateComet(delta) {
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
      }'''

logic_js = logic_js.replace(old_setup_comet, new_setup_comet)
logic_js = logic_js.replace(old_update_comet, new_update_comet)

# =========================================================================
# ENHANCEMENT B: ORG EXPLORER GUARANTEED AUTO-CENTER & VISIBILITY ON TAB SWITCH
# =========================================================================
old_org_init = '''        this.buildTreeData();
        this.update(this.root);
        setTimeout(() => this.zoomFit(), 120);
      }'''

new_org_init = '''        this.buildTreeData();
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
      }'''

old_zoom_fit = '''      zoomFit() {
        const bounds = this.g.node().getBBox();
        const fullWidth = this.container.clientWidth || window.innerWidth;
        const fullHeight = this.container.clientHeight || window.innerHeight;

        const width = bounds.width || 800;
        const height = bounds.height || 600;

        if (width === 0 || height === 0) return;

        const midX = bounds.x + width / 2;
        const midY = bounds.y + height / 2;

        const scale = 0.85 / Math.max(width / fullWidth, height / fullHeight);
        const translate = [fullWidth / 2 - scale * midX, fullHeight / 2 - scale * midY];

        this.svg.transition().duration(750).call(
          this.zoom.transform,
          d3.zoomIdentity.translate(translate[0], translate[1]).scale(scale)
        );
      }'''

new_zoom_fit = '''      zoomFit() {
        this.ensureVisibleAndCentered(false);
      }'''

logic_js = logic_js.replace(old_org_init, new_org_init)
logic_js = logic_js.replace(old_zoom_fit, new_zoom_fit)

# Also ensure node text classes have node-text-meta for clean light mode
logic_js = logic_js.replace(
    '.attr("fill", "#94A3B8")\n          .attr("font-size", "9px")',
    '.attr("class", "node-text-meta")\n          .attr("fill", "#94A3B8")\n          .attr("font-size", "9px")'
)

# =========================================================================
# ENHANCEMENT C: SOLARAPP SWITCHVIEW & THEME TOGGLE
# =========================================================================
old_switch_view_diagram = '''        if (viewMode === "diagram") {
          if (!this.diagramView) {
            this.diagramView = new CollapsibleOrgExplorer("diagram-container");
            this.diagramView.init();
          } else {
            setTimeout(() => this.diagramView.zoomFit(), 60);
          }
        }'''

new_switch_view_diagram = '''        if (viewMode === "diagram") {
          if (!this.diagramView) {
            this.diagramView = new CollapsibleOrgExplorer("diagram-container");
            this.diagramView.init();
          }
          // Zero-delay auto centering and fit
          this.diagramView.ensureVisibleAndCentered(true);
        }'''

logic_js = logic_js.replace(old_switch_view_diagram, new_switch_view_diagram)

# Add theme initialization to SolarApp.init()
old_app_init = '''        this.setupSearch();'''

new_app_init = '''        this.setupSearch();
        this.initTheme();'''

logic_js = logic_js.replace(old_app_init, new_app_init)

# Add toggleTheme and initTheme methods to SolarApp class
theme_methods = '''      toggleTheme() {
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
'''

logic_js = logic_js.replace('      closeExcelModal() {', theme_methods + '\n      closeExcelModal() {')

# Assemble complete index.html
complete_html = base_html + '\n' + compiled_data + '\n' + logic_js + '\n  </script>\n</body>\n</html>'

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(complete_html)

print("SUCCESS: index.html compiled successfully. File size:", os.path.getsize('index.html'), "bytes")
