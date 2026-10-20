with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Remove style="display:none;" from #view-horizontal-tree
old_ht_sec = '<section id="view-horizontal-tree" class="view-container" style="display:none; overflow:hidden; position:relative; background:radial-gradient(circle at 30% 50%, #08112b 0%, #030712 100%);">'
new_ht_sec = '<section id="view-horizontal-tree" class="view-container" style="overflow:hidden; position:relative; background:radial-gradient(circle at 30% 50%, #08112b 0%, #030712 100%);">'
if old_ht_sec in html:
    html = html.replace(old_ht_sec, new_ht_sec)
    print("Replaced horizontal tree section style.")
else:
    print("Warning: old_ht_sec not found directly, checking regex")

# 2. Update SolarApp constructor & switchView
old_solar_app_part = '''class SolarApp {
  constructor() {
    this.currentView = "solar-3d";
    this.solar3D = null;
    this.radarView = null;
    this.constellationView = null;
    this.directoryView = null;
    this.selectedNode = null;
    this.isMuted = true;
  }'''

new_solar_app_part = '''class SolarApp {
  constructor() {
    this.currentView = "solar-3d";
    this.solar3D = null;
    this.horizontalTreeView = null;
    this.radarView = null;
    this.constellationView = null;
    this.directoryView = null;
    this.selectedNode = null;
    this.isMuted = true;
  }'''

if old_solar_app_part in html:
    html = html.replace(old_solar_app_part, new_solar_app_part)
    print("Updated SolarApp constructor.")

# 3. Invalidate old localstorage cache in SolarApp.init
old_cache_check = '''    // Check saved dataset in localStorage
    try {
      const savedDataset = localStorage.getItem("solar_system_custom_data");'''

new_cache_check = '''    // Invalidate stale localStorage cache from earlier versions
    try {
      const CACHE_VERSION = "py27_master_v4";
      if (localStorage.getItem("solar_system_cache_version") !== CACHE_VERSION) {
        localStorage.removeItem("solar_system_custom_data");
        localStorage.setItem("solar_system_cache_version", CACHE_VERSION);
      }
    } catch (e) {}

    // Check saved dataset in localStorage
    try {
      const savedDataset = localStorage.getItem("solar_system_custom_data");'''

if old_cache_check in html:
    html = html.replace(old_cache_check, new_cache_check)
    print("Updated cache invalidator in SolarApp.init.")

# 4. Update switchView
old_switch_view = '''  switchView(viewMode) {
    if (this.currentView === viewMode) return;
    this.currentView = viewMode;

    if (window.spaceAudio) window.spaceAudio.playSelect();

    // Update Tab Buttons
    document.querySelectorAll(".nav-tab-btn").forEach(btn => {
      btn.classList.toggle("active", btn.dataset.view === viewMode);
    });

    // Update Container Visibilities
    const views = {
      "solar-3d": document.getElementById("view-solar-3d"),
      "radar-2d": document.getElementById("view-radar-2d"),
      "constellation": document.getElementById("view-constellation"),
      "directory": document.getElementById("view-directory")
    };

    Object.keys(views).forEach(k => {
      if (views[k]) {
        views[k].classList.toggle("active-view", k === viewMode);
      }
    });

    // Lazy initialize 2D views on first open
    if (viewMode === "radar-2d") {
      if (!this.radarView) {
        this.radarView = new RadarView("radar-canvas");
        this.radarView.init();
      } else {
        this.radarView.isActive = true;
        this.radarView.resize();
      }
    } else if (this.radarView) {
      this.radarView.isActive = false;
    }

    if (viewMode === "constellation") {
      if (!this.constellationView) {
        this.constellationView = new ConstellationView("constellation-canvas");
        this.constellationView.init();
      } else {
        this.constellationView.isActive = true;
        this.constellationView.resize();
      }
    } else if (this.constellationView) {
      this.constellationView.isActive = false;
    }

    if (viewMode === "directory") {
      this.directoryView.renderList();
    }
  }'''

new_switch_view = '''  switchView(viewMode) {
    if (this.currentView === viewMode) return;
    this.currentView = viewMode;

    if (window.spaceAudio) window.spaceAudio.playSelect();

    // Update Tab Buttons
    document.querySelectorAll(".nav-tab-btn").forEach(btn => {
      btn.classList.toggle("active", btn.dataset.view === viewMode);
    });

    // Update Container Visibilities
    const views = {
      "solar-3d": document.getElementById("view-solar-3d"),
      "horizontal-tree": document.getElementById("view-horizontal-tree"),
      "radar-2d": document.getElementById("view-radar-2d"),
      "constellation": document.getElementById("view-constellation"),
      "directory": document.getElementById("view-directory")
    };

    Object.keys(views).forEach(k => {
      if (views[k]) {
        views[k].classList.toggle("active-view", k === viewMode);
      }
    });

    // Lazy initialize Horizontal Tree View
    if (viewMode === "horizontal-tree") {
      if (!this.horizontalTreeView) {
        this.horizontalTreeView = new HorizontalTreeView("horizontal-tree-container");
        this.horizontalTreeView.init();
      } else {
        setTimeout(() => this.horizontalTreeView.zoomFit(), 60);
      }
    }

    // Lazy initialize 2D views on first open
    if (viewMode === "radar-2d") {
      if (!this.radarView) {
        this.radarView = new RadarView("radar-canvas");
        this.radarView.init();
      } else {
        this.radarView.isActive = true;
        this.radarView.resize();
      }
    } else if (this.radarView) {
      this.radarView.isActive = false;
    }

    if (viewMode === "constellation") {
      if (!this.constellationView) {
        this.constellationView = new ConstellationView("constellation-canvas");
        this.constellationView.init();
      } else {
        this.constellationView.isActive = true;
        this.constellationView.resize();
      }
    } else if (this.constellationView) {
      this.constellationView.isActive = false;
    }

    if (viewMode === "directory") {
      if (this.directoryView) {
        this.directoryView.renderList();
      }
    }
  }

  treeViewZoomFit() {
    if (this.horizontalTreeView) this.horizontalTreeView.zoomFit();
  }

  treeViewExpandAll() {
    if (this.horizontalTreeView) this.horizontalTreeView.expandAll();
  }

  treeViewCollapseAll() {
    if (this.horizontalTreeView) this.horizontalTreeView.collapseAll();
  }'''

if old_switch_view in html:
    html = html.replace(old_switch_view, new_switch_view)
    print("Updated switchView and added tree helper methods.")
else:
    print("Warning: old_switch_view not found.")

# 5. Safe Boot handler
old_boot = '''// Boot on DOM ready
document.addEventListener("DOMContentLoaded", () => {
  window.solarApp.init();
});'''

new_boot = '''// Safe Boot on DOM ready or immediate if already loaded
if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", () => {
    window.solarApp.init();
  });
} else {
  window.solarApp.init();
}'''

if old_boot in html:
    html = html.replace(old_boot, new_boot)
    print("Updated boot handler.")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Saved index.html successfully.")
