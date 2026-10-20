import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace TalentDirectory class with ultra modern UX/UI directory featuring all 254 practitioners
modern_directory_js = '''
class TalentDirectory {
  constructor(containerId) {
    this.container = document.getElementById(containerId);
    this.searchQuery = "";
    this.selectedSap = "all";
    this.selectedRoleState = "all";
    this.selectedLocation = "all";
    this.selectedPillar = "all";
    this.currentPage = 1;
    this.pageSize = 18;
    this.viewMode = "grid"; // 'grid' or 'table'
  }

  init() {
    this.render();
  }

  setSearch(query) {
    this.searchQuery = query.toLowerCase().trim();
    this.currentPage = 1;
    this.renderList();
  }

  setSap(sap) {
    this.selectedSap = sap;
    this.currentPage = 1;
    this.renderList();
  }

  setRoleState(state) {
    this.selectedRoleState = state;
    this.currentPage = 1;
    this.renderList();
  }

  setLocation(loc) {
    this.selectedLocation = loc;
    this.currentPage = 1;
    this.renderList();
  }

  setPillar(pillar) {
    this.selectedPillar = pillar;
    this.currentPage = 1;
    this.renderList();
  }

  getFilteredData() {
    const list = window.MASTER_ALL_PEOPLE || [];
    return list.filter(item => {
      // 1. Text search
      if (this.searchQuery) {
        const matchName = item.name.toLowerCase().includes(this.searchQuery);
        const matchEmail = (item.email || "").toLowerCase().includes(this.searchQuery);
        const matchLoc = (item.location || "").toLowerCase().includes(this.searchQuery);
        const matchSap = (item.sap || "").toLowerCase().includes(this.searchQuery);
        const matchRoles = item.roles && item.roles.some(r => r.name.toLowerCase().includes(this.searchQuery));
        const matchMol = (item.mol || "").toLowerCase().includes(this.searchQuery);

        if (!matchName && !matchEmail && !matchLoc && !matchSap && !matchRoles && !matchMol) {
          return false;
        }
      }

      // 2. SAP filter
      if (this.selectedSap !== "all") {
        if (!item.sap || !item.sap.toUpperCase().includes(this.selectedSap.toUpperCase())) return false;
      }

      // 3. Has role filter
      if (this.selectedRoleState !== "all") {
        if (this.selectedRoleState === "YES" && item.hasRole !== "YES") return false;
        if (this.selectedRoleState === "NO" && item.hasRole !== "NO") return false;
      }

      // 4. Location filter
      if (this.selectedLocation !== "all") {
        if (!item.location || !item.location.toUpperCase().includes(this.selectedLocation.toUpperCase())) return false;
      }

      // 5. Pillar / MOL filter
      if (this.selectedPillar !== "all") {
        if (!item.mol || !item.mol.toLowerCase().includes(this.selectedPillar.toLowerCase())) return false;
      }

      return true;
    });
  }

  render() {
    if (!this.container) return;

    const allLocations = Array.from(new Set((window.MASTER_ALL_PEOPLE || []).map(p => p.location).filter(Boolean))).sort();

    this.container.innerHTML = `
      <div class="directory-wrapper" style="padding: 24px 32px; height: calc(100vh - 120px); display: flex; flex-direction: column;">
        
        <!-- Modern Directory Header & Filters -->
        <div class="directory-toolbar" style="background: rgba(11, 19, 43, 0.85); backdrop-filter: blur(20px); border: 1px solid rgba(255,255,255,0.12); border-radius: 16px; padding: 18px 24px; margin-bottom: 20px; box-shadow: 0 10px 30px rgba(0,0,0,0.5);">
          
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom: 16px; flex-wrap: wrap; gap: 12px;">
            <div>
              <h2 style="font-size: 20px; font-weight: 800; color: #fff; margin-bottom: 4px;">👥 Directorio Oficial AI&DATA (Master DB PY27)</h2>
              <p style="font-size: 12px; color: #94a3b8;">Consulta los <strong style="color:#00a3e0">254 practitioners</strong>, asignación de roles de contribución, evaluadores y ubicaciones.</p>
            </div>
            
            <div style="display:flex; gap:10px; align-items:center;">
              <span id="directory-count-badge" style="background: rgba(0, 163, 224, 0.15); border: 1px solid rgba(0, 163, 224, 0.35); color: #00a3e0; padding: 6px 14px; border-radius: 20px; font-size: 12px; font-weight: 700;">254 Personas</span>
              
              <div class="view-toggle-btns" style="display:flex; background:rgba(0,0,0,0.4); padding:3px; border-radius:20px; border:1px solid rgba(255,255,255,0.1);">
                <button class="btn-toggle active" id="btn-view-grid" onclick="window.solarApp.setDirView('grid')" style="border:none; background:rgba(0,163,224,0.3); color:#fff; padding:5px 12px; border-radius:16px; font-size:11px; font-weight:700; cursor:pointer;">Tarjetas</button>
                <button class="btn-toggle" id="btn-view-table" onclick="window.solarApp.setDirView('table')" style="border:none; background:transparent; color:#94a3b8; padding:5px 12px; border-radius:16px; font-size:11px; font-weight:700; cursor:pointer;">Tabla Completa</button>
              </div>
            </div>
          </div>

          <!-- Filter inputs -->
          <div style="display:grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 12px;">
            
            <!-- Quick Search Input -->
            <div style="position:relative;">
              <input type="text" id="dir-search-input" placeholder="🔍 Buscar nombre, rol o email..." style="width:100%; height:38px; background:rgba(0,0,0,0.45); border:1px solid rgba(255,255,255,0.15); border-radius:10px; padding:0 14px; color:#fff; font-size:12px; outline:none;" oninput="window.solarApp.onDirSearch(this.value)">
            </div>

            <!-- Role status filter -->
            <select id="dir-rolestate-select" style="height:38px; background:rgba(7,13,30,0.9); border:1px solid rgba(255,255,255,0.15); border-radius:10px; padding:0 12px; color:#fff; font-size:12px; outline:none;" onchange="window.solarApp.onDirRoleStateChange(this.value)">
              <option value="all">🌟 Con & Sin Rol (Todos)</option>
              <option value="YES">🪐 Con Rol de Contribución (136)</option>
              <option value="NO">☄️ Sin Rol / Cinturón Asteroides (118)</option>
            </select>

            <!-- SAP Category filter -->
            <select id="dir-sap-select" style="height:38px; background:rgba(7,13,30,0.9); border:1px solid rgba(255,255,255,0.15); border-radius:10px; padding:0 12px; color:#fff; font-size:12px; outline:none;" onchange="window.solarApp.onDirSapChange(this.value)">
              <option value="all">👔 Todas las Categorías SAP</option>
              <option value="GERENTE">Gerentes</option>
              <option value="CONSULTOR SNR">Consultores Senior</option>
              <option value="CONSULTOR">Consultores</option>
              <option value="ANALISTA">Analistas</option>
            </select>

            <!-- Location filter -->
            <select id="dir-loc-select" style="height:38px; background:rgba(7,13,30,0.9); border:1px solid rgba(255,255,255,0.15); border-radius:10px; padding:0 12px; color:#fff; font-size:12px; outline:none;" onchange="window.solarApp.onDirLocationChange(this.value)">
              <option value="all">📍 Todas las Ubicaciones</option>
              ${allLocations.map(loc => `<option value="${loc}">${loc}</option>`).join("")}
            </select>

          </div>
        </div>

        <!-- Directory Content (Cards / Table) -->
        <div id="directory-content-list" style="flex:1; overflow-y:auto; padding-right:6px;"></div>

        <!-- Pagination Bar -->
        <div id="directory-pagination-bar" style="margin-top: 14px; display:flex; justify-content:space-between; align-items:center; background:rgba(11,19,43,0.7); backdrop-filter:blur(14px); padding:10px 20px; border-radius:12px; border:1px solid rgba(255,255,255,0.08);"></div>

      </div>
    `;

    this.renderList();
  }

  renderList() {
    const content = document.getElementById("directory-content-list");
    const countBadge = document.getElementById("directory-count-badge");
    const pagBar = document.getElementById("directory-pagination-bar");
    if (!content) return;

    const filtered = this.getFilteredData();
    if (countBadge) countBadge.textContent = `${filtered.length} Integrantes`;

    const totalPages = Math.ceil(filtered.length / this.pageSize) || 1;
    if (this.currentPage > totalPages) this.currentPage = 1;

    const start = (this.currentPage - 1) * this.pageSize;
    const pageItems = filtered.slice(start, start + this.pageSize);

    if (pageItems.length === 0) {
      content.innerHTML = `
        <div style="text-align:center; padding:60px 20px; color:#94a3b8;">
          <div style="font-size:36px; margin-bottom:12px;">🛸</div>
          <h3 style="font-size:16px; color:#fff; margin-bottom:6px;">No se encontraron personas con los filtros seleccionados</h3>
          <p style="font-size:12px;">Intenta cambiar el criterio de búsqueda o limpiar los filtros.</p>
        </div>
      `;
      if (pagBar) pagBar.innerHTML = "";
      return;
    }

    if (this.viewMode === "grid") {
      // GRID VIEW (CARDS MODERNAS)
      content.innerHTML = `
        <div style="display:grid; grid-template-columns:repeat(auto-fill, minmax(320px, 1fr)); gap:14px;">
          ${pageItems.map(p => {
            const hasRole = p.hasRole === "YES";
            const roleBadgeColor = hasRole ? "#00F0FF" : "#94a3b8";
            const activeRole = p.roles.find(r => r.status === "ACTIVE") || p.roles[0];
            const roleName = activeRole ? activeRole.name : (hasRole ? "Rol de Contribución Asignado" : "Cinturón de Asteroides (Sin Rol)");

            return `
              <div class="dir-card" style="background:rgba(14,23,48,0.75); border:1px solid rgba(255,255,255,0.08); border-top:3px solid ${roleBadgeColor}; border-radius:14px; padding:16px; display:flex; flex-direction:column; justify-content:space-between; transition:all 0.2s; cursor:pointer;" onclick="window.solarApp.openDrawerByPersonName('${p.name.replace(/'/g, "\\'")}')">
                
                <div>
                  <div style="display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:10px;">
                    <div>
                      <h3 style="font-size:14px; font-weight:800; color:#fff; line-height:1.2;">${p.name}</h3>
                      <div style="font-size:11px; color:#00a3e0; font-weight:600; margin-top:2px;">${p.sap} • ${p.location || "ADMX"}</div>
                    </div>
                    <span style="font-size:10px; font-weight:700; padding:2px 8px; border-radius:12px; background:${hasRole ? 'rgba(0,240,255,0.15)' : 'rgba(255,255,255,0.08)'}; color:${hasRole ? '#00F0FF' : '#94a3b8'}; border:1px solid ${hasRole ? 'rgba(0,240,255,0.3)' : 'rgba(255,255,255,0.15)'};">
                      ${hasRole ? '🪐 Con Rol' : '☄️ Asteroide'}
                    </span>
                  </div>

                  <div style="background:rgba(0,0,0,0.3); border:1px solid rgba(255,255,255,0.06); border-radius:8px; padding:8px 10px; margin-bottom:10px;">
                    <div style="font-size:10px; color:#94a3b8; text-transform:uppercase; font-weight:700; margin-bottom:2px;">Rol de Contribución:</div>
                    <div style="font-size:12px; font-weight:700; color:#fff;">${roleName}</div>
                    ${activeRole && activeRole.evaluator ? `<div style="font-size:10.5px; color:#cbd5e1; margin-top:2px;">Evaluador: ${activeRole.evaluator}</div>` : ''}
                  </div>
                </div>

                <div style="display:flex; justify-content:space-between; align-items:center; font-size:11px; color:#64748b; border-top:1px solid rgba(255,255,255,0.06); padding-top:8px;">
                  <span style="overflow:hidden; text-overflow:ellipsis; white-space:nowrap; max-width:200px;">${p.email || 'Sin correo registrado'}</span>
                  <button style="border:none; background:rgba(255,255,255,0.08); color:#38bdf8; font-size:11px; font-weight:700; padding:4px 8px; border-radius:6px; cursor:pointer;">Ver Ficha →</button>
                </div>

              </div>
            `;
          }).join("")}
        </div>
      `;
    } else {
      // TABLE VIEW (TABLA COMPACTA Y ULTRA RÁPIDA)
      content.innerHTML = `
        <div style="overflow-x:auto; background:rgba(14,23,48,0.75); border:1px solid rgba(255,255,255,0.08); border-radius:14px;">
          <table style="width:100%; border-collapse:collapse; text-align:left; font-size:12px;">
            <thead>
              <tr style="background:rgba(0,0,0,0.5); border-bottom:1px solid rgba(255,255,255,0.1); color:#94a3b8; font-size:11px; text-transform:uppercase;">
                <th style="padding:12px 16px;">Nombre</th>
                <th style="padding:12px 16px;">Estado Rol</th>
                <th style="padding:12px 16px;">Categoría SAP</th>
                <th style="padding:12px 16px;">Ubicación</th>
                <th style="padding:12px 16px;">Marketing Leader</th>
                <th style="padding:12px 16px;">Rol de Contribución</th>
                <th style="padding:12px 16px;">Acción</th>
              </tr>
            </thead>
            <tbody>
              ${pageItems.map(p => {
                const hasRole = p.hasRole === "YES";
                const activeRole = p.roles.find(r => r.status === "ACTIVE") || p.roles[0];
                const roleName = activeRole ? activeRole.name : (hasRole ? "Asignado" : "Sin Rol (Asteroide)");

                return `
                  <tr style="border-bottom:1px solid rgba(255,255,255,0.04); transition:background 0.15s;" onmouseover="this.style.background='rgba(0,163,224,0.08)'" onmouseout="this.style.background='transparent'">
                    <td style="padding:10px 16px;">
                      <strong style="color:#fff;">${p.name}</strong><br>
                      <span style="font-size:10.5px; color:#64748b;">${p.email || '-'}</span>
                    </td>
                    <td style="padding:10px 16px;">
                      <span style="font-size:10px; font-weight:700; padding:2px 8px; border-radius:12px; background:${hasRole ? 'rgba(0,240,255,0.15)' : 'rgba(255,255,255,0.08)'}; color:${hasRole ? '#00F0FF' : '#94a3b8'};">
                        ${hasRole ? 'Con Rol' : 'Sin Rol'}
                      </span>
                    </td>
                    <td style="padding:10px 16px; color:#cbd5e1;">${p.sap}</td>
                    <td style="padding:10px 16px; color:#cbd5e1;">${p.location || '-'}</td>
                    <td style="padding:10px 16px; color:#cbd5e1;">${p.mol || '-'}</td>
                    <td style="padding:10px 16px; font-weight:600; color:#38bdf8;">${roleName}</td>
                    <td style="padding:10px 16px;">
                      <button style="border:1px solid rgba(255,255,255,0.15); background:rgba(255,255,255,0.06); color:#fff; font-size:11px; font-weight:600; padding:4px 10px; border-radius:8px; cursor:pointer;" onclick="window.solarApp.openDrawerByPersonName('${p.name.replace(/'/g, "\\'")}')">Ver</button>
                    </td>
                  </tr>
                `;
              }).join("")}
            </tbody>
          </table>
        </div>
      `;
    }

    // Render Pagination Bar
    if (pagBar) {
      pagBar.innerHTML = `
        <span style="font-size:12px; color:#94a3b8;">
          Mostrando <strong>${start + 1} - ${Math.min(filtered.length, start + this.pageSize)}</strong> de <strong>${filtered.length}</strong> integrantes
        </span>
        <div style="display:flex; gap:6px; align-items:center;">
          <button style="border:1px solid rgba(255,255,255,0.15); background:rgba(255,255,255,0.06); color:#fff; font-size:11px; font-weight:700; padding:5px 12px; border-radius:8px; cursor:pointer; ${this.currentPage === 1 ? 'opacity:0.4; cursor:not-allowed;' : ''}" onclick="window.solarApp.onDirPageChange(${this.currentPage - 1})" ${this.currentPage === 1 ? 'disabled' : ''}>← Anterior</button>
          <span style="font-size:12px; font-weight:700; color:#fff; padding:0 8px;">Página ${this.currentPage} de ${totalPages}</span>
          <button style="border:1px solid rgba(255,255,255,0.15); background:rgba(255,255,255,0.06); color:#fff; font-size:11px; font-weight:700; padding:5px 12px; border-radius:8px; cursor:pointer; ${this.currentPage === totalPages ? 'opacity:0.4; cursor:not-allowed;' : ''}" onclick="window.solarApp.onDirPageChange(${this.currentPage + 1})" ${this.currentPage === totalPages ? 'disabled' : ''}>Siguiente →</button>
        </div>
      `;
    }
  }
}
'''

# Replace TalentDirectory in html
pos_td = html.find('class TalentDirectory')
pos_td_end = html.find('class SolarApp', pos_td)

if pos_td != -1 and pos_td_end != -1:
    html = html[:pos_td] + modern_directory_js + '\n\n' + html[pos_td_end:]
    print("TalentDirectory replaced with ultra modern 254-practitioner UX/UI!")

# Add helper methods in SolarApp
dir_helpers_js = '''
  onDirSearch(val) {
    if (this.directoryView) this.directoryView.setSearch(val);
  }

  onDirSapChange(val) {
    if (this.directoryView) this.directoryView.setSap(val);
  }

  onDirRoleStateChange(val) {
    if (this.directoryView) this.directoryView.setRoleState(val);
  }

  onDirLocationChange(val) {
    if (this.directoryView) this.directoryView.setLocation(val);
  }

  onDirPageChange(page) {
    if (this.directoryView) {
      this.directoryView.currentPage = page;
      this.directoryView.renderList();
    }
  }

  setDirView(mode) {
    if (this.directoryView) {
      this.directoryView.viewMode = mode;
      const btnGrid = document.getElementById("btn-view-grid");
      const btnTable = document.getElementById("btn-view-table");
      if (btnGrid && btnTable) {
        btnGrid.style.background = mode === "grid" ? "rgba(0,163,224,0.3)" : "transparent";
        btnGrid.style.color = mode === "grid" ? "#fff" : "#94a3b8";
        btnTable.style.background = mode === "table" ? "rgba(0,163,224,0.3)" : "transparent";
        btnTable.style.color = mode === "table" ? "#fff" : "#94a3b8";
      }
      this.directoryView.renderList();
    }
  }

  openDrawerByPersonName(name) {
    const list = window.MASTER_ALL_PEOPLE || [];
    const person = list.find(p => p.name === name);
    if (person) {
      const activeRole = (person.roles || []).find(r => r.status === "ACTIVE") || (person.roles || [])[0];
      const mockNode = {
        id: "person-" + person.name,
        name: person.name,
        role: activeRole ? activeRole.name : (person.hasRole === "YES" ? "Rol de Contribución" : "Cinturón de Asteroides (Sin Rol)"),
        acronym: person.name.split(" ").slice(0, 2).map(w => w[0]).join("").toUpperCase(),
        pillarId: "master-db",
        pillarName: person.molGroup || person.mol || "AI&DATA Offering",
        tier: person.hasRole === "YES" ? 3 : "asteroid",
        color: person.hasRole === "YES" ? "#00F0FF" : "#94a3b8",
        tech: [person.sap, person.location, person.molGroup].filter(Boolean),
        location: person.location || "ADMX",
        email: person.email || "",
        sapCategory: person.sap,
        masterRoles: person.roles || [],
        bio: `${person.name} está registrado en la base oficial del Offering de AI&DATA en categoría ${person.sap}.`,
        responsibilities: [
          `Líder de Marketing Offering asignado: ${person.mol || 'N/A'}`,
          `Talent Group: ${person.talentGroup || 'General'}`,
          `Technology Growth Leader: ${person.tgl || 'N/A'}`
        ]
      };
      this.openDrawer(mockNode);
    }
  }
'''

if 'openDrawerByPersonName' not in html:
    html = html.replace('treeViewZoomFit() {', dir_helpers_js + '\n  treeViewZoomFit() {')
    print("Directory helpers added to SolarApp!")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Modern Talent Directory and helpers written to index.html successfully!")
