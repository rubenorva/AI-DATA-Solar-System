import sys
sys.stdout.reconfigure(encoding='utf-8')
import json

print("Building complete super-pro KEI Solar System application...")

# Read the compiled data
with open('app_data_compiled.js', 'r', encoding='utf-8') as f:
    compiled_js_data = f.read()

# Build HTML template
html_template = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
  <title>AI & DATA Offering • Knowledge Exchange Intranet (KEI)</title>
  
  <!-- Modern Corporate Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Orbitron:wght@600;800;900&display=swap" rel="stylesheet">

  <!-- Core External Libraries -->
  <script src="https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/d3/7.8.5/d3.min.js"></script>

  <style>
/* ==========================================================================
   KEI (KNOWLEDGE EXCHANGE INTRANET) - SOLAR SYSTEM UI THEME
   Inspired by Deloitte ADMX KEI Brand Language
   ========================================================================== */

:root {
  --kei-deep-space: #020617;
  --kei-navy-dark: #050b1d;
  --kei-navy-card: rgba(8, 16, 36, 0.75);
  --kei-navy-card-hover: rgba(14, 28, 60, 0.88);
  --kei-glass-heavy: rgba(6, 12, 28, 0.92);

  --deloitte-green: #86BC25;
  --deloitte-green-glow: rgba(134, 188, 37, 0.45);
  --deloitte-green-bright: #9EE330;

  --tech-cyan: #00F0FF;
  --tech-cyan-glow: rgba(0, 240, 255, 0.45);
  --tech-blue: #0066FF;
  --tech-blue-glow: rgba(0, 102, 255, 0.45);

  --solar-gold: #FFB800;
  --solar-gold-glow: rgba(255, 184, 0, 0.5);

  --accent-pink: #EC4899;
  --accent-purple: #8B5CF6;
  --accent-amber: #F59E0B;
  --accent-emerald: #10B981;

  --text-primary: #FFFFFF;
  --text-secondary: #CBD5E1;
  --text-muted: #64748B;

  --border-subtle: rgba(255, 255, 255, 0.08);
  --border-glow: rgba(134, 188, 37, 0.35);

  --font-main: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  --font-heading: 'Plus Jakarta Sans', var(--font-main);
  --font-display: 'Orbitron', monospace;

  --radius-xs: 4px;
  --radius-sm: 8px;
  --radius-md: 12px;
  --radius-lg: 18px;
  --radius-full: 9999px;

  --shadow-hud: 0 12px 36px rgba(0, 0, 0, 0.7), 0 0 24px rgba(134, 188, 37, 0.12);
  --shadow-card: 0 8px 24px rgba(0, 0, 0, 0.55);
  --transition-smooth: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
  user-select: none;
}

html, body {
  width: 100%;
  height: 100%;
  overflow: hidden;
  background-color: var(--kei-deep-space);
  color: var(--text-primary);
  font-family: var(--font-main);
  -webkit-font-smoothing: antialiased;
}

#app-root {
  position: relative;
  width: 100vw;
  height: 100vh;
  display: flex;
  flex-direction: column;
}

/* ==========================================================================
   TOP HEADER HUD (KEI INTRANET BRANDING)
   ========================================================================== */
.top-hud-bar {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 68px;
  background: linear-gradient(180deg, rgba(2, 6, 23, 0.95) 0%, rgba(5, 11, 29, 0.8) 85%, transparent 100%);
  backdrop-filter: blur(16px);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px;
  z-index: 100;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}

.brand-section {
  display: flex;
  align-items: center;
  gap: 16px;
}

.brand-logos-wrapper {
  display: flex;
  align-items: center;
  gap: 14px;
}

.logo-kei-img {
  height: 38px;
  width: auto;
  object-fit: contain;
  filter: drop-shadow(0 2px 8px rgba(0, 102, 255, 0.25));
}

.logo-divider {
  width: 1px;
  height: 26px;
  background: rgba(255, 255, 255, 0.15);
}

.logo-aidata-img {
  height: 30px;
  width: auto;
  object-fit: contain;
  filter: drop-shadow(0 2px 8px rgba(134, 188, 37, 0.25));
}

.brand-title-group {
  display: flex;
  flex-direction: column;
}

.brand-title-group h1 {
  font-family: var(--font-heading);
  font-size: 15px;
  font-weight: 700;
  letter-spacing: 0.3px;
  color: #fff;
  display: flex;
  align-items: center;
  gap: 8px;
}

.brand-title-group h1 span {
  background: linear-gradient(90deg, var(--deloitte-green), var(--tech-cyan));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  font-weight: 800;
}

.brand-subtitle {
  font-size: 11px;
  color: var(--text-muted);
  letter-spacing: 0.8px;
  text-transform: uppercase;
  font-weight: 500;
}

/* Navigation Tabs */
.view-nav-tabs {
  display: flex;
  background: rgba(10, 20, 44, 0.7);
  padding: 4px;
  border-radius: var(--radius-full);
  border: 1px solid var(--border-subtle);
  backdrop-filter: blur(12px);
  gap: 2px;
}

.nav-tab-btn {
  padding: 8px 16px;
  border-radius: var(--radius-full);
  border: none;
  background: transparent;
  color: var(--text-secondary);
  font-family: var(--font-heading);
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
  transition: var(--transition-smooth);
}

.nav-tab-btn:hover {
  color: #fff;
  background: rgba(255, 255, 255, 0.08);
}

.nav-tab-btn.active {
  background: linear-gradient(135deg, var(--deloitte-green), #4d8800);
  color: #fff;
  box-shadow: 0 0 16px var(--deloitte-green-glow);
}

.tab-badge {
  font-size: 10px;
  padding: 2px 7px;
  border-radius: var(--radius-full);
  background: rgba(0, 0, 0, 0.35);
  font-weight: 700;
  color: #fff;
}

/* Right HUD Actions */
.hud-actions {
  display: flex;
  align-items: center;
  gap: 10px;
}

.search-box-container {
  position: relative;
}

.search-input {
  width: 210px;
  padding: 8px 36px 8px 34px;
  background: rgba(14, 25, 52, 0.7);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-full);
  color: #fff;
  font-size: 12px;
  outline: none;
  transition: var(--transition-smooth);
}

.search-input:focus {
  width: 280px;
  border-color: var(--deloitte-green);
  box-shadow: 0 0 14px var(--deloitte-green-glow);
  background: rgba(18, 32, 66, 0.9);
}

.search-icon-decor {
  position: absolute;
  left: 12px;
  top: 50%;
  transform: translateY(-50%);
  color: var(--text-muted);
  font-size: 12px;
}

.search-hotkey-badge {
  position: absolute;
  right: 12px;
  top: 50%;
  transform: translateY(-50%);
  font-size: 10px;
  color: var(--text-muted);
  border: 1px solid rgba(255, 255, 255, 0.15);
  padding: 1px 5px;
  border-radius: 4px;
  pointer-events: none;
}

.search-dropdown {
  position: absolute;
  top: calc(100% + 8px);
  right: 0;
  width: 360px;
  background: var(--kei-glass-heavy);
  border: 1px solid var(--border-glow);
  border-radius: var(--radius-md);
  backdrop-filter: blur(20px);
  box-shadow: var(--shadow-hud);
  max-height: 400px;
  overflow-y: auto;
  display: none;
  z-index: 200;
}

.search-dropdown.visible {
  display: block;
}

.search-item {
  padding: 10px 14px;
  display: flex;
  align-items: center;
  gap: 12px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
  cursor: pointer;
  transition: var(--transition-smooth);
}

.search-item:hover {
  background: rgba(134, 188, 37, 0.15);
}

.search-item.empty {
  color: var(--text-muted);
  font-size: 12px;
  justify-content: center;
}

.search-acronym {
  width: 30px;
  height: 30px;
  border-radius: var(--radius-sm);
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 11px;
  color: #fff;
  flex-shrink: 0;
}

.search-info {
  display: flex;
  flex-direction: column;
  overflow: hidden;
  flex: 1;
}

.search-name {
  font-size: 13px;
  font-weight: 600;
  color: #fff;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.search-role {
  font-size: 11px;
  color: var(--text-muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.btn-hud-icon {
  padding: 8px 14px;
  border-radius: var(--radius-full);
  border: 1px solid var(--border-subtle);
  background: rgba(14, 25, 52, 0.7);
  color: var(--text-secondary);
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 6px;
  transition: var(--transition-smooth);
}

.btn-hud-icon:hover {
  border-color: var(--deloitte-green);
  color: #fff;
  background: rgba(255, 255, 255, 0.08);
}

.btn-hud-icon.audible {
  border-color: var(--deloitte-green);
  color: var(--deloitte-green-bright);
  box-shadow: 0 0 12px var(--deloitte-green-glow);
}

/* ==========================================================================
   VIEW CONTAINERS
   ========================================================================== */
.view-container {
  position: absolute;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  display: none;
}

.view-container.active-view {
  display: block;
}

#solar-3d-canvas-container {
  width: 100%;
  height: 100%;
}

/* ==========================================================================
   3D FLOATING FAST JUMP DOCK (INTUITIVE NAVIGATION)
   ========================================================================== */
.fast-jump-dock {
  position: absolute;
  top: 84px;
  left: 24px;
  z-index: 50;
  display: flex;
  flex-direction: column;
  gap: 8px;
  background: rgba(6, 12, 28, 0.88);
  backdrop-filter: blur(16px);
  padding: 12px 14px;
  border-radius: var(--radius-md);
  border: 1px solid rgba(255, 255, 255, 0.1);
  box-shadow: var(--shadow-card);
  max-width: 320px;
}

.fast-jump-dock-header {
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.8px;
  text-transform: uppercase;
  color: var(--text-muted);
  margin-bottom: 4px;
  display: flex;
  align-items: center;
  gap: 6px;
}

.fast-jump-dock-header span {
  color: var(--deloitte-green);
}

.fast-jump-btn {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 6px 12px;
  border-radius: var(--radius-sm);
  background: rgba(255, 255, 255, 0.04);
  border: 1px solid rgba(255, 255, 255, 0.06);
  color: var(--text-secondary);
  font-size: 11.5px;
  font-weight: 500;
  cursor: pointer;
  transition: var(--transition-smooth);
  text-align: left;
}

.fast-jump-btn:hover {
  background: rgba(255, 255, 255, 0.12);
  color: #fff;
  border-color: rgba(255, 255, 255, 0.2);
  transform: translateX(3px);
}

.fast-jump-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  flex-shrink: 0;
}

/* Bottom Controls Dock */
.bottom-control-dock {
  position: absolute;
  bottom: 24px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 50;
  display: flex;
  align-items: center;
  gap: 12px;
  background: rgba(6, 12, 28, 0.88);
  backdrop-filter: blur(20px);
  padding: 8px 18px;
  border-radius: var(--radius-full);
  border: 1px solid rgba(255, 255, 255, 0.12);
  box-shadow: var(--shadow-hud);
}

.dock-btn {
  padding: 8px 16px;
  border-radius: var(--radius-full);
  border: 1px solid rgba(255, 255, 255, 0.08);
  background: rgba(255, 255, 255, 0.05);
  color: var(--text-secondary);
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 6px;
  transition: var(--transition-smooth);
}

.dock-btn:hover {
  color: #fff;
  background: rgba(255, 255, 255, 0.12);
  border-color: var(--deloitte-green);
}

.dock-divider {
  width: 1px;
  height: 22px;
  background: rgba(255, 255, 255, 0.12);
}

.speed-control-group {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 11px;
  color: var(--text-muted);
  font-weight: 600;
}

.speed-slider {
  width: 80px;
  accent-color: var(--deloitte-green);
  cursor: pointer;
}

.legend-dock {
  position: absolute;
  bottom: 24px;
  right: 24px;
  z-index: 50;
  background: rgba(6, 12, 28, 0.85);
  backdrop-filter: blur(16px);
  padding: 10px 14px;
  border-radius: var(--radius-md);
  border: 1px solid rgba(255, 255, 255, 0.1);
  box-shadow: var(--shadow-card);
  font-size: 11px;
}

.legend-title {
  font-weight: 700;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.8px;
  margin-bottom: 6px;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 8px;
  color: var(--text-secondary);
  margin-bottom: 4px;
}

.legend-color-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
}

/* ==========================================================================
   VIEW 2: DIAGRAM VIEW (SOLAR INFOGRAPHIC + HORIZONTAL TREE TOGGLE)
   ========================================================================== */
#view-diagram {
  overflow: hidden;
  background: radial-gradient(circle at 50% 50%, #07102a 0%, #020617 100%);
}

.diagram-top-toolbar {
  position: absolute;
  top: 84px;
  left: 24px;
  right: 24px;
  z-index: 40;
  display: flex;
  align-items: center;
  justify-content: space-between;
  pointer-events: none;
}

.diagram-toolbar-card {
  pointer-events: auto;
  display: flex;
  align-items: center;
  gap: 10px;
  background: rgba(6, 12, 28, 0.9);
  backdrop-filter: blur(18px);
  padding: 8px 16px;
  border-radius: var(--radius-full);
  border: 1px solid rgba(255, 255, 255, 0.12);
  box-shadow: var(--shadow-card);
}

.diagram-mode-switch {
  display: flex;
  background: rgba(14, 25, 52, 0.85);
  padding: 2px;
  border-radius: var(--radius-full);
  border: 1px solid var(--border-subtle);
}

.diagram-switch-btn {
  padding: 6px 14px;
  border-radius: var(--radius-full);
  border: none;
  background: transparent;
  color: var(--text-muted);
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 6px;
  transition: var(--transition-smooth);
}

.diagram-switch-btn.active {
  background: var(--deloitte-green);
  color: #fff;
  box-shadow: 0 0 12px var(--deloitte-green-glow);
}

.diagram-container {
  width: 100%;
  height: 100%;
  cursor: grab;
}

.diagram-container:active {
  cursor: grabbing;
}

/* Radial Solar Infographic Styling */
.orbit-guide-circle {
  fill: none;
  stroke: rgba(255, 255, 255, 0.08);
  stroke-dasharray: 4, 4;
}

.solar-arc-link {
  fill: none;
  stroke-linecap: round;
  transition: stroke 0.3s ease, stroke-width 0.3s ease, stroke-opacity 0.3s ease;
}

.solar-infographic-node {
  cursor: pointer;
  transition: transform 0.25s ease;
}

.solar-infographic-node:hover {
  filter: drop-shadow(0 0 14px rgba(134, 188, 37, 0.5));
}

.node-expand-pill {
  font-size: 10px;
  font-weight: 800;
  cursor: pointer;
}

/* ==========================================================================
   VIEW 3: TALENT DIRECTORY (MASTER DB - 254 PRACTITIONERS)
   ========================================================================== */
#view-directory {
  overflow-y: auto;
  background: radial-gradient(circle at 50% 20%, #071026 0%, #020617 80%);
  padding-top: 84px;
  padding-bottom: 60px;
}

.dir-container {
  max-width: 1400px;
  margin: 0 auto;
  padding: 0 24px;
}

.dir-metrics-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  margin-bottom: 24px;
}

.dir-metric-card {
  background: var(--kei-navy-card);
  backdrop-filter: blur(12px);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  padding: 16px 20px;
  display: flex;
  align-items: center;
  gap: 16px;
  transition: var(--transition-smooth);
}

.dir-metric-card:hover {
  border-color: var(--deloitte-green);
  transform: translateY(-2px);
}

.dir-metric-icon {
  width: 44px;
  height: 44px;
  border-radius: var(--radius-sm);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 22px;
}

.dir-metric-content {
  display: flex;
  flex-direction: column;
}

.dir-metric-value {
  font-family: var(--font-heading);
  font-size: 24px;
  font-weight: 800;
  color: #fff;
}

.dir-metric-label {
  font-size: 12px;
  color: var(--text-muted);
  font-weight: 500;
}

.dir-filters-bar {
  background: var(--kei-navy-card);
  backdrop-filter: blur(16px);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  padding: 14px 18px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  margin-bottom: 20px;
}

.dir-filters-group {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 10px;
}

.dir-select {
  background: rgba(14, 25, 52, 0.85);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-sm);
  color: var(--text-secondary);
  font-size: 12px;
  padding: 6px 12px;
  outline: none;
  cursor: pointer;
  transition: var(--transition-smooth);
}

.dir-select:focus, .dir-select:hover {
  border-color: var(--deloitte-green);
  color: #fff;
}

.dir-search-input {
  background: rgba(14, 25, 52, 0.85);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-sm);
  color: #fff;
  font-size: 12px;
  padding: 7px 14px;
  width: 260px;
  outline: none;
}

.dir-search-input:focus {
  border-color: var(--deloitte-green);
  box-shadow: 0 0 10px var(--deloitte-green-glow);
}

.dir-view-mode-toggle {
  display: flex;
  background: rgba(14, 25, 52, 0.85);
  padding: 2px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border-subtle);
}

.dir-toggle-btn {
  padding: 6px 12px;
  border-radius: var(--radius-xs);
  border: none;
  background: transparent;
  color: var(--text-muted);
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: var(--transition-smooth);
}

.dir-toggle-btn.active {
  background: var(--deloitte-green);
  color: #fff;
}

.dir-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 16px;
  margin-bottom: 24px;
}

.dir-talent-card {
  background: var(--kei-navy-card);
  backdrop-filter: blur(12px);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  padding: 18px;
  cursor: pointer;
  transition: var(--transition-smooth);
  display: flex;
  flex-direction: column;
  position: relative;
  overflow: hidden;
}

.dir-talent-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(90deg, var(--card-accent, var(--deloitte-green)), transparent);
}

.dir-talent-card:hover {
  border-color: var(--card-accent, var(--deloitte-green));
  transform: translateY(-3px);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.6), 0 0 16px rgba(134, 188, 37, 0.15);
}

.dir-card-header {
  display: flex;
  align-items: center;
  gap: 14px;
  margin-bottom: 12px;
}

.dir-card-avatar {
  width: 44px;
  height: 44px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 14px;
  color: #fff;
  flex-shrink: 0;
  border: 2px solid rgba(255, 255, 255, 0.15);
}

.dir-card-names {
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.dir-card-name {
  font-family: var(--font-heading);
  font-size: 14px;
  font-weight: 700;
  color: #fff;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.dir-card-role {
  font-size: 12px;
  color: var(--text-muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  margin-top: 2px;
}

.dir-card-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-top: auto;
  padding-top: 12px;
  border-top: 1px solid rgba(255, 255, 255, 0.06);
}

.dir-pill-tag {
  font-size: 10px;
  padding: 3px 8px;
  border-radius: var(--radius-full);
  background: rgba(255, 255, 255, 0.06);
  color: var(--text-secondary);
  font-weight: 600;
}

.dir-table-wrap {
  background: var(--kei-navy-card);
  backdrop-filter: blur(16px);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  overflow-x: auto;
  margin-bottom: 24px;
}

.dir-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 12px;
  text-align: left;
}

.dir-table th {
  padding: 12px 16px;
  color: var(--text-muted);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.6px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.dir-table td {
  padding: 12px 16px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.04);
  color: var(--text-secondary);
}

.dir-table tr:hover td {
  background: rgba(134, 188, 37, 0.08);
  color: #fff;
  cursor: pointer;
}

.dir-pagination {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  margin-top: 20px;
}

.dir-page-btn {
  padding: 6px 14px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border-subtle);
  background: rgba(14, 25, 52, 0.8);
  color: var(--text-secondary);
  font-size: 12px;
  cursor: pointer;
  transition: var(--transition-smooth);
}

.dir-page-btn:hover:not(:disabled) {
  border-color: var(--deloitte-green);
  color: #fff;
}

.dir-page-btn.active {
  background: var(--deloitte-green);
  color: #fff;
  border-color: var(--deloitte-green);
}

.dir-page-btn:disabled {
  opacity: 0.4;
  cursor: not-allowed;
}

/* ==========================================================================
   VIEW 4: STRATEGIC PILLARS & GROWTH TECHNOLOGIES
   ========================================================================== */
#view-pillars-tech {
  overflow-y: auto;
  background: radial-gradient(circle at 50% 15%, #081434 0%, #020617 85%);
  padding-top: 90px;
  padding-bottom: 60px;
}

.pillars-tech-container {
  max-width: 1300px;
  margin: 0 auto;
  padding: 0 24px;
}

.kei-showcase-hero {
  text-align: center;
  margin-bottom: 40px;
}

.kei-showcase-hero h2 {
  font-family: var(--font-heading);
  font-size: 34px;
  font-weight: 800;
  letter-spacing: -0.5px;
  color: #fff;
  margin-bottom: 10px;
}

.kei-showcase-hero h2 span {
  background: linear-gradient(90deg, var(--deloitte-green), var(--tech-cyan));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.kei-showcase-hero p {
  color: var(--text-secondary);
  font-size: 15px;
  max-width: 780px;
  margin: 0 auto;
  line-height: 1.6;
}

.section-headline {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 20px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  padding-bottom: 12px;
}

.section-headline h3 {
  font-family: var(--font-heading);
  font-size: 20px;
  font-weight: 700;
  color: #fff;
  display: flex;
  align-items: center;
  gap: 10px;
}

.pillars-cards-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
  margin-bottom: 50px;
}

.pillar-feature-card {
  background: var(--kei-navy-card);
  backdrop-filter: blur(16px);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-lg);
  padding: 24px;
  display: flex;
  flex-direction: column;
  transition: var(--transition-smooth);
  position: relative;
  overflow: hidden;
}

.pillar-feature-card:hover {
  border-color: var(--pillar-color, var(--deloitte-green));
  transform: translateY(-4px);
  box-shadow: 0 14px 32px rgba(0, 0, 0, 0.6);
}

.pillar-logo-wrap {
  width: 56px;
  height: 56px;
  border-radius: var(--radius-md);
  background: rgba(255, 255, 255, 0.05);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  margin-bottom: 18px;
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.pillar-card-title {
  font-family: var(--font-heading);
  font-size: 18px;
  font-weight: 700;
  color: #fff;
  margin-bottom: 6px;
}

.pillar-card-lead {
  font-size: 12px;
  color: var(--deloitte-green-bright);
  font-weight: 600;
  margin-bottom: 12px;
}

.pillar-card-desc {
  font-size: 13px;
  color: var(--text-secondary);
  line-height: 1.55;
  margin-bottom: 20px;
  flex: 1;
}

.pillar-card-bullets {
  list-style: none;
  font-size: 12px;
  color: var(--text-muted);
  display: flex;
  flex-direction: column;
  gap: 6px;
  margin-bottom: 20px;
}

.pillar-card-bullets li {
  display: flex;
  align-items: center;
  gap: 6px;
}

.pillar-card-bullets li::before {
  content: '•';
  color: var(--pillar-color, var(--deloitte-green));
  font-size: 14px;
}

.tech-alliances-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
}

.tech-alliance-card {
  background: var(--kei-navy-card);
  backdrop-filter: blur(16px);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-lg);
  padding: 24px;
  display: flex;
  align-items: flex-start;
  gap: 18px;
  transition: var(--transition-smooth);
}

.tech-alliance-card:hover {
  border-color: var(--tech-cyan);
  transform: translateY(-3px);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.6);
}

.tech-icon-pill {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.08);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  flex-shrink: 0;
  border: 1px solid rgba(255, 255, 255, 0.12);
}

.tech-info {
  display: flex;
  flex-direction: column;
}

.tech-name {
  font-family: var(--font-heading);
  font-size: 16px;
  font-weight: 700;
  color: #fff;
  margin-bottom: 4px;
}

.tech-tgl {
  font-size: 12px;
  color: var(--tech-cyan);
  font-weight: 600;
  margin-bottom: 8px;
}

.tech-desc {
  font-size: 12px;
  color: var(--text-secondary);
  line-height: 1.5;
}

/* ==========================================================================
   DETAIL DRAWER (RIGHT-HAND PROFILE INSPECTION)
   ========================================================================== */
#node-detail-drawer {
  position: absolute;
  top: 0;
  right: 0;
  width: 440px;
  height: 100vh;
  background: var(--kei-glass-heavy);
  backdrop-filter: blur(24px);
  border-left: 1px solid rgba(255, 255, 255, 0.12);
  box-shadow: -10px 0 40px rgba(0, 0, 0, 0.8);
  z-index: 150;
  transform: translateX(100%);
  transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1);
  display: flex;
  flex-direction: column;
}

#node-detail-drawer.open {
  transform: translateX(0);
}

.drawer-header {
  padding: 24px 24px 18px 24px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  position: relative;
}

.drawer-avatar-badge-wrap {
  display: flex;
  align-items: center;
  gap: 16px;
}

.drawer-avatar {
  width: 58px;
  height: 58px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 800;
  font-size: 20px;
  color: #fff;
  box-shadow: 0 0 20px rgba(0, 0, 0, 0.5);
  border: 2px solid rgba(255, 255, 255, 0.2);
}

.drawer-title-box {
  display: flex;
  flex-direction: column;
}

.drawer-name {
  font-family: var(--font-heading);
  font-size: 18px;
  font-weight: 800;
  color: #fff;
  line-height: 1.25;
}

.drawer-role {
  font-size: 13px;
  color: var(--deloitte-green-bright);
  font-weight: 600;
  margin-top: 4px;
}

.drawer-close-btn {
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.1);
  color: #fff;
  width: 32px;
  height: 32px;
  border-radius: 50%;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  transition: var(--transition-smooth);
}

.drawer-close-btn:hover {
  background: rgba(255, 255, 255, 0.2);
  transform: rotate(90deg);
}

.drawer-quick-actions {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 14px 24px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.06);
  background: rgba(255, 255, 255, 0.02);
}

.drawer-action-btn {
  flex: 1;
  padding: 8px 12px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border-subtle);
  background: rgba(255, 255, 255, 0.05);
  color: #fff;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  transition: var(--transition-smooth);
}

.drawer-action-btn:hover {
  border-color: var(--deloitte-green);
  background: rgba(134, 188, 37, 0.15);
}

.drawer-content {
  padding: 20px 24px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 20px;
  flex: 1;
}

.drawer-section-title {
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.8px;
  color: var(--text-muted);
  margin-bottom: 8px;
}

.drawer-grid-props {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}

.drawer-prop-card {
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid rgba(255, 255, 255, 0.06);
  border-radius: var(--radius-sm);
  padding: 10px 12px;
  display: flex;
  flex-direction: column;
}

.drawer-prop-label {
  font-size: 10px;
  color: var(--text-muted);
  font-weight: 600;
  text-transform: uppercase;
}

.drawer-prop-val {
  font-size: 12px;
  color: #fff;
  font-weight: 600;
  margin-top: 2px;
}

.drawer-bullets-list {
  list-style: none;
  font-size: 12px;
  color: var(--text-secondary);
  line-height: 1.6;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.drawer-bullets-list li {
  position: relative;
  padding-left: 14px;
}

.drawer-bullets-list li::before {
  content: '▸';
  position: absolute;
  left: 0;
  color: var(--deloitte-green);
}

.drawer-tags-wrap {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

/* Modals */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background: rgba(2, 6, 23, 0.85);
  backdrop-filter: blur(16px);
  z-index: 250;
  display: none;
  align-items: center;
  justify-content: center;
  padding: 24px;
}

.modal-overlay.open {
  display: flex;
}

.modal-card {
  background: var(--kei-glass-heavy);
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: var(--radius-lg);
  width: 900px;
  max-width: 95vw;
  max-height: 85vh;
  display: flex;
  flex-direction: column;
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.9);
  overflow: hidden;
}

.modal-header {
  padding: 20px 24px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.modal-title {
  font-family: var(--font-heading);
  font-size: 18px;
  font-weight: 700;
  color: #fff;
  display: flex;
  align-items: center;
  gap: 10px;
}

.modal-content {
  padding: 24px;
  overflow-y: auto;
  flex: 1;
}
  </style>
</head>
<body>

  <div id="app-root">

    <!-- TOP MISSION CONTROL HUD HEADER -->
    <header class="top-hud-bar">
      <!-- Brand & Logos -->
      <div class="brand-section">
        <div class="brand-logos-wrapper">
          <img src="kei_full_logo.png" alt="Deloitte KEI Logo" class="logo-kei-img" onerror="this.style.display='none'">
          <div class="logo-divider"></div>
          <img src="ai_data_admx_logo.png" alt="AI & DATA ADMX" class="logo-aidata-img" onerror="this.style.display='none'">
        </div>
        <div class="brand-title-group">
          <h1>AI & DATA <span>OFFERING</span></h1>
          <div class="brand-subtitle">Deloitte Galaxy • Knowledge Exchange Intranet</div>
        </div>
      </div>

      <!-- Center View Switcher Tabs -->
      <nav class="view-nav-tabs">
        <button class="nav-tab-btn active" data-view="solar-3d" onclick="window.solarApp.switchView('solar-3d')">
          <span>🪐</span> 3D Solar Universe
        </button>
        <button class="nav-tab-btn" data-view="diagram" onclick="window.solarApp.switchView('diagram')">
          <span>🌌</span> Interactive Solar Infographic
        </button>
        <button class="nav-tab-btn" data-view="directory" onclick="window.solarApp.switchView('directory')">
          <span>👥</span> Talent Directory <span class="tab-badge" id="dir-count-badge">254</span>
        </button>
        <button class="nav-tab-btn" data-view="pillars-tech" onclick="window.solarApp.switchView('pillars-tech')">
          <span>🏛️</span> Pillars & Tech
        </button>
        <button class="nav-tab-btn" data-view="roles-dict" onclick="window.solarApp.openRolesModal()">
          <span>📋</span> Roles & Vacancies <span class="tab-badge" id="vacancies-count-badge">15</span>
        </button>
      </nav>

      <!-- Right HUD Actions & Search -->
      <div class="hud-actions">
        <div class="search-box-container">
          <span class="search-icon-decor">🔍</span>
          <input type="text" id="global-search-input" class="search-input" placeholder="Search talent, skills, roles..." autocomplete="off">
          <span class="search-hotkey-badge">/</span>
          <div id="search-results-dropdown" class="search-dropdown"></div>
        </div>

        <button id="btn-audio-toggle" class="btn-hud-icon" onclick="window.solarApp.toggleAudio()" title="Toggle ambient cosmic soundscape">
          🔇 Audio
        </button>

        <button class="btn-hud-icon" onclick="window.solarApp.openStatsModal()" title="View Offering Key Metrics">
          📊 Analytics
        </button>

        <button class="btn-hud-icon" onclick="window.solarApp.openExcelModal()" title="Sync data with Master Excel">
          📁 Excel Data
        </button>

        <button class="btn-hud-icon" onclick="window.solarApp.takeScreenshot()" title="Capture High-Resolution Snapshot">
          📸 Snapshot
        </button>
      </div>
    </header>

    <!-- ==========================================
         VIEW 1: 3D SOLAR SYSTEM (THREE.JS)
         ========================================== -->
    <main id="view-solar-3d" class="view-container active-view">
      <div id="solar-3d-canvas-container"></div>
      
      <!-- Floating Fast Jump Bar (Intuitive Navigation) -->
      <div class="fast-jump-dock">
        <div class="fast-jump-dock-header"><span>⚡</span> Quick Focus Systems</div>
        <button class="fast-jump-btn" onclick="window.solarApp.focusNode('ivan-velazco')">
          <div class="fast-jump-dot" style="background: #FFB800;"></div>
          <span>☀️ Ivan Velazco (Offering Lead)</span>
        </button>
        <button class="fast-jump-btn" onclick="window.solarApp.focusNode('mol-luis-martinez')">
          <div class="fast-jump-dot" style="background: #00F0FF;"></div>
          <span>🪐 Luis Martinez (AI & Insights System)</span>
        </button>
        <button class="fast-jump-btn" onclick="window.solarApp.focusNode('mol-guillermo-hernandez')">
          <div class="fast-jump-dot" style="background: #86BC25;"></div>
          <span>🪐 Guillermo Hernandez (Data Ops System)</span>
        </button>
        <button class="fast-jump-btn" onclick="window.solarApp.focusNode('mol-julio-ramirez')">
          <div class="fast-jump-dot" style="background: #0066FF;"></div>
          <span>🪐 Julio Ramirez (Data Eng System)</span>
        </button>
        <button class="fast-jump-btn" onclick="window.solarApp.focusNode('enabler-marco-pina')">
          <div class="fast-jump-dot" style="background: #F59E0B;"></div>
          <span>🛡️ Strategic Enablers System</span>
        </button>
        <button class="fast-jump-btn" onclick="window.solarApp.focusNode('comet-pamela-esquivel')">
          <div class="fast-jump-dot" style="background: #FF0088;"></div>
          <span>☄️ Pamela Esquivel (Coordinator)</span>
        </button>
        <button class="fast-jump-btn" onclick="window.solarApp.focusAsteroids()">
          <div class="fast-jump-dot" style="background: #94A3B8;"></div>
          <span>🪨 Asteroid Belt (Talent Pool - 118)</span>
        </button>
        <button class="fast-jump-btn" onclick="window.solarApp.resetCamera()">
          <div class="fast-jump-dot" style="background: #E2E8F0;"></div>
          <span>🔭 Full Solar System Overview</span>
        </button>
      </div>

      <!-- Bottom Controls Dock -->
      <div class="bottom-control-dock">
        <button class="dock-btn" onclick="window.solarApp.resetCamera()">
          <span>🪐</span> Reset Orbit View
        </button>
        <button id="btn-pause-orbit" class="dock-btn" onclick="window.solarApp.togglePause()">
          ⏸ Pause
        </button>
        <div class="dock-divider"></div>
        <div class="speed-control-group">
          <span>Orbit Speed:</span>
          <input type="range" id="orbit-speed-slider" class="speed-slider" min="0" max="3" step="0.1" value="0.4" oninput="window.solarApp.setOrbitSpeed(this.value)">
          <span id="speed-val-label">0.4x</span>
        </div>
        <div class="dock-divider"></div>
        <button class="dock-btn" onclick="window.solarApp.toggleLabels()">
          🏷️ Labels
        </button>
        <button class="dock-btn" onclick="window.solarApp.toggleOrbits()">
          ⭕ Orbit Paths
        </button>
        <button class="dock-btn" onclick="window.solarApp.triggerComet()">
          ☄️ Launch Comet
        </button>
      </div>

      <!-- Collapsible 3D Legend -->
      <div class="legend-dock">
        <div class="legend-title">Celestial System Guide</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#FFB800"></div> Sun: Ivan Velazco</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#00F0FF"></div> Giant Planet: AI & Insights (Luis Martinez)</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#86BC25"></div> Giant Planet: Data Ops (Guillermo Hernandez)</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#0066FF"></div> Giant Planet: Data Eng (Julio Ramirez)</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#F59E0B"></div> Intermediate: Enabler Leaders</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#FF0088"></div> Comet: Pamela Esquivel</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#94A3B8"></div> Asteroids: Talent Pool (118)</div>
      </div>
    </main>

    <!-- ==========================================
         VIEW 2: DIAGRAM VIEW (SOLAR INFOGRAPHIC + TREE)
         ========================================== -->
    <section id="view-diagram" class="view-container">
      <div class="diagram-top-toolbar">
        <!-- View Mode Switcher -->
        <div class="diagram-toolbar-card">
          <div class="diagram-mode-switch">
            <button id="btn-diag-solar" class="diagram-switch-btn active" onclick="window.solarApp.setDiagramMode('solar')">
              <span>🪐</span> Solar System Infographic
            </button>
            <button id="btn-diag-tree" class="diagram-switch-btn" onclick="window.solarApp.setDiagramMode('tree')">
              <span>🌳</span> Horizontal Org Tree
            </button>
          </div>
          <div class="dock-divider"></div>
          <!-- Filter Pillar -->
          <select id="diagram-pillar-filter" class="dir-select" onchange="window.solarApp.onDiagramPillarFilter(this.value)">
            <option value="ALL">All Pillars & Enablers</option>
            <option value="ai-insights">AI & Insights (Luis Martinez)</option>
            <option value="data-ops">Data Operations (Guillermo Hernandez)</option>
            <option value="data-eng">Data Eng & Analytics (Julio Ramirez)</option>
            <option value="strategic-enablers">Strategic Enablers</option>
          </select>
        </div>

        <!-- Controls (Zoom, Fit, Expand) -->
        <div class="diagram-toolbar-card">
          <button class="dock-btn" onclick="window.solarApp.diagramZoomFit()">🔍 Fit to Screen</button>
          <button class="dock-btn" onclick="window.solarApp.diagramExpandAll()">➕ Expand All</button>
          <button class="dock-btn" onclick="window.solarApp.diagramCollapseAll()">➖ Collapse All</button>
          <div class="dock-divider"></div>
          <button class="dock-btn" onclick="window.solarApp.diagramZoomIn()">🔎 Zoom In</button>
          <button class="dock-btn" onclick="window.solarApp.diagramZoomOut()">🔎 Zoom Out</button>
        </div>
      </div>

      <!-- Diagram SVG Container -->
      <div id="diagram-container" class="diagram-container">
        <svg id="diagram-svg" style="width:100%; height:100%;"></svg>
      </div>
    </section>

    <!-- ==========================================
         VIEW 3: TALENT DIRECTORY (MASTER DB)
         ========================================== -->
    <section id="view-directory" class="view-container">
      <div class="dir-container">
        
        <!-- Summary KPIs -->
        <div class="dir-metrics-grid">
          <div class="dir-metric-card">
            <div class="dir-metric-icon" style="background: rgba(134,188,37,0.15); color: var(--deloitte-green);">👥</div>
            <div class="dir-metric-content">
              <span class="dir-metric-value">254</span>
              <span class="dir-metric-label">Total Talent Directory</span>
            </div>
          </div>
          <div class="dir-metric-card">
            <div class="dir-metric-icon" style="background: rgba(0,240,255,0.15); color: var(--tech-cyan);">🪐</div>
            <div class="dir-metric-content">
              <span class="dir-metric-value">136</span>
              <span class="dir-metric-label">Assigned Contribution Roles</span>
            </div>
          </div>
          <div class="dir-metric-card">
            <div class="dir-metric-icon" style="background: rgba(148,163,184,0.15); color: #94A3B8;">🪨</div>
            <div class="dir-metric-content">
              <span class="dir-metric-value">118</span>
              <span class="dir-metric-label">Talent Pool (Asteroid Belt)</span>
            </div>
          </div>
          <div class="dir-metric-card">
            <div class="dir-metric-icon" style="background: rgba(255,184,0,0.15); color: var(--solar-gold);">📋</div>
            <div class="dir-metric-content">
              <span class="dir-metric-value">15</span>
              <span class="dir-metric-label">Open Opportunities</span>
            </div>
          </div>
        </div>

        <!-- Filters Bar -->
        <div class="dir-filters-bar">
          <div class="dir-filters-group">
            <input type="text" id="dir-search-box" class="dir-search-input" placeholder="Search by name, role, skill, email..." oninput="window.solarApp.directoryView.onSearch(this.value)">
            
            <select id="dir-status-filter" class="dir-select" onchange="window.solarApp.directoryView.onFilterChange()">
              <option value="ALL">All Practitioners (254)</option>
              <option value="WITH_ROLE">With Assigned Role (136)</option>
              <option value="POOL">Talent Pool / Asteroid Belt (118)</option>
            </select>

            <select id="dir-sap-filter" class="dir-select" onchange="window.solarApp.directoryView.onFilterChange()">
              <option value="ALL">All SAP Grades</option>
              <option value="Partner">Partner / Director</option>
              <option value="Senior Manager">Senior Manager</option>
              <option value="Manager">Manager</option>
              <option value="Senior Consultant">Senior Consultant</option>
              <option value="Consultant">Consultant</option>
              <option value="Business Analyst">Business Analyst</option>
              <option value="Analyst Trainee">Analyst Trainee</option>
            </select>

            <select id="dir-location-filter" class="dir-select" onchange="window.solarApp.directoryView.onFilterChange()">
              <option value="ALL">All Locations</option>
              <option value="Queretaro">Queretaro, MX</option>
              <option value="Mexico City">Mexico City, MX</option>
              <option value="Guadalajara">Guadalajara, MX</option>
              <option value="Monterrey">Monterrey, MX</option>
            </select>
          </div>

          <div class="dir-filters-group">
            <div class="dir-view-mode-toggle">
              <button id="btn-view-grid" class="dir-toggle-btn active" onclick="window.solarApp.directoryView.setViewMode('grid')">Cards</button>
              <button id="btn-view-table" class="dir-toggle-btn" onclick="window.solarApp.directoryView.setViewMode('table')">Table</button>
            </div>
            <button class="dock-btn" onclick="window.solarApp.directoryView.exportCSV()">
              📥 Export CSV
            </button>
          </div>
        </div>

        <!-- Directory Container (Grid or Table) -->
        <div id="directory-content-target"></div>

        <!-- Pagination Controls -->
        <div id="dir-pagination-target" class="dir-pagination"></div>

      </div>
    </section>

    <!-- ==========================================
         VIEW 4: STRATEGIC PILLARS & GROWTH TECHNOLOGIES
         ========================================== -->
    <section id="view-pillars-tech" class="view-container">
      <div class="pillars-tech-container">
        
        <div class="kei-showcase-hero">
          <h2>We Are <span>AI & DATA</span>!</h2>
          <p>Deloitte ADMX Knowledge Exchange Intranet (KEI) — Connecting our offering through cross-functional strategic enablers, next-generation technology alliances, and a vibrant community of talent.</p>
        </div>

        <!-- Strategic Enabler Pillars -->
        <div class="section-headline">
          <h3><span>🛡️</span> Strategic Enabler Pillars</h3>
          <span style="font-size:12px; color:var(--text-muted);">Offering Transformation Framework</span>
        </div>

        <div class="pillars-cards-grid">
          <!-- PX Card -->
          <div class="pillar-feature-card" style="--pillar-color: #EC4899;">
            <div class="pillar-logo-wrap" style="color: #EC4899;">🤝</div>
            <div class="pillar-card-title">People & Experience (PX)</div>
            <div class="pillar-card-lead">Lead: Anaid Garcia (Senior Manager)</div>
            <div class="pillar-card-desc">Drives People & Culture integration through planning, initiative tracking, communications, engagement programs, automation, and participation analysis.</div>
            <ul class="pillar-card-bullets">
              <li>Talent Wellness & Belonging programs</li>
              <li>Leadership Connects & On-Stage sessions</li>
              <li>Onboarding & Career mentorship tracking</li>
              <li>Talent retention risk management</li>
            </ul>
            <button class="dock-btn" onclick="window.solarApp.focusNode('enabler-anaid-garcia')" style="width:100%; justify-content:center;">View in 3D Galaxy</button>
          </div>

          <!-- GD Card -->
          <div class="pillar-feature-card" style="--pillar-color: #10B981;">
            <div class="pillar-logo-wrap" style="color: #10B981;">⚖️</div>
            <div class="pillar-card-title">Growth & Development (GD)</div>
            <div class="pillar-card-lead">Lead: Anahi Jimenez (Manager)</div>
            <div class="pillar-card-desc">We uphold the highest standards of honesty, integrity, and ethical behavior in all our actions and decisions across the entire Offering.</div>
            <ul class="pillar-card-bullets">
              <li>Independence & regulatory compliance</li>
              <li>Ethics advocacy and confidential escalation</li>
              <li>Mandatory learning & certifications</li>
              <li>Alignment with Global Risk standards</li>
            </ul>
            <button class="dock-btn" onclick="window.solarApp.focusNode('enabler-anahi-jimenez')" style="width:100%; justify-content:center;">View in 3D Galaxy</button>
          </div>

          <!-- ST Card -->
          <div class="pillar-feature-card" style="--pillar-color: #8B5CF6;">
            <div class="pillar-logo-wrap" style="color: #8B5CF6;">🎯</div>
            <div class="pillar-card-title">Service Team (ST)</div>
            <div class="pillar-card-lead">Lead: Alejandra Pina (Senior Manager)</div>
            <div class="pillar-card-desc">We are committed to continuous learning, quality assurance, and delivery excellence, providing opportunities for practitioners to grow their skills.</div>
            <ul class="pillar-card-bullets">
              <li>Quality reviews and delivery gates</li>
              <li>Service Team coordinator enablement</li>
              <li>Continuous improvement frameworks</li>
              <li>Peer code audits and best practice sharing</li>
            </ul>
            <button class="dock-btn" onclick="window.solarApp.focusNode('enabler-alejandra-pina')" style="width:100%; justify-content:center;">View in 3D Galaxy</button>
          </div>

          <!-- Operations Card -->
          <div class="pillar-feature-card" style="--pillar-color: #F59E0B;">
            <div class="pillar-logo-wrap" style="color: #F59E0B;">⚙️</div>
            <div class="pillar-card-title">Operations & Demand</div>
            <div class="pillar-card-lead">Lead: Marco Pina (Senior Manager)</div>
            <div class="pillar-card-desc">We're committed to fostering a culture of operational discipline, resource optimization, staffing demand accuracy, and continuous innovation.</div>
            <ul class="pillar-card-bullets">
              <li>Weekly portfolio operations cadence</li>
              <li>MySource & DTE time-charge reconciliation</li>
              <li>Master DB & Talent Map governance</li>
              <li>Demand alignment with US & Global leadership</li>
            </ul>
            <button class="dock-btn" onclick="window.solarApp.focusNode('enabler-marco-pina')" style="width:100%; justify-content:center;">View in 3D Galaxy</button>
          </div>
        </div>

        <!-- Growth Technologies Section -->
        <div class="section-headline">
          <h3><span>⚡</span> Growth Technologies Alliances</h3>
          <span style="font-size:12px; color:var(--text-muted);">Cloud & Platform Ecosystems</span>
        </div>

        <div class="tech-alliances-grid">
          <!-- Databricks -->
          <div class="tech-alliance-card">
            <div class="tech-icon-pill" style="color:#FF3621;">🧱</div>
            <div class="tech-info">
              <div class="tech-name">Databricks Lakehouse</div>
              <div class="tech-tgl">Lead: Somnath Deshmukh</div>
              <div class="tech-desc">Unified analytics platform combining data warehouses and data lakes on Apache Spark, Delta Lake, and Unity Catalog governance.</div>
            </div>
          </div>

          <!-- AWS -->
          <div class="tech-alliance-card">
            <div class="tech-icon-pill" style="color:#FF9900;">☁️</div>
            <div class="tech-info">
              <div class="tech-name">Amazon Web Services (AWS)</div>
              <div class="tech-tgl">Lead: Ricardo Haro</div>
              <div class="tech-desc">Enterprise machine learning, Amazon Bedrock Generative AI, SageMaker pipelines, and Redshift distributed data warehousing.</div>
            </div>
          </div>

          <!-- Google Cloud -->
          <div class="tech-alliance-card">
            <div class="tech-icon-pill" style="color:#4285F4;">🌐</div>
            <div class="tech-info">
              <div class="tech-name">Google Cloud Platform (GCP)</div>
              <div class="tech-tgl">Lead: Edgardo Martinez</div>
              <div class="tech-desc">Petabyte-scale BigQuery architectures, Vertex AI generative platform, Dataproc, and serverless analytics engineering.</div>
            </div>
          </div>

          <!-- Microsoft Azure -->
          <div class="tech-alliance-card">
            <div class="tech-icon-pill" style="color:#0078D4;">🔷</div>
            <div class="tech-info">
              <div class="tech-name">Microsoft Azure & Fabric</div>
              <div class="tech-tgl">Lead: Jorge Aguilera</div>
              <div class="tech-desc">Azure OpenAI cognitive services, Microsoft Fabric unified analytics, Synapse pipelines, and scalable enterprise data factories.</div>
            </div>
          </div>

          <!-- Snowflake -->
          <div class="tech-alliance-card">
            <div class="tech-icon-pill" style="color:#29B5E8;">❄️</div>
            <div class="tech-info">
              <div class="tech-name">Snowflake Data Cloud</div>
              <div class="tech-tgl">Lead: Elias Hernandez</div>
              <div class="tech-desc">Zero-management cloud data platforms, Snowpark Python, Cortex AI, Data Clean Rooms, and cross-cloud data sharing.</div>
            </div>
          </div>

          <!-- Oracle -->
          <div class="tech-alliance-card">
            <div class="tech-icon-pill" style="color:#F80000;">🔴</div>
            <div class="tech-info">
              <div class="tech-name">Oracle Analytics & Cloud</div>
              <div class="tech-tgl">Lead: Omar Sanchez</div>
              <div class="tech-desc">Oracle Autonomous Database, Oracle Analytics Cloud (OAC), GoldenGate data streaming, and mission-critical operations.</div>
            </div>
          </div>
        </div>

      </div>
    </section>

  </div>

  <!-- RIGHT-HAND DETAIL DRAWER -->
  <aside id="node-detail-drawer">
    <div class="drawer-header">
      <div class="drawer-avatar-badge-wrap">
        <div id="drawer-avatar" class="drawer-avatar" style="background:#00F0FF;">LM</div>
        <div class="drawer-title-box">
          <div id="drawer-name" class="drawer-name">Luis Martinez</div>
          <div id="drawer-role" class="drawer-role">MOL AI & Insights</div>
        </div>
      </div>
      <button class="drawer-close-btn" onclick="window.solarApp.closeDrawer()">✕</button>
    </div>

    <div class="drawer-quick-actions">
      <button id="drawer-btn-focus" class="drawer-action-btn" onclick="window.solarApp.flyToCurrentDrawerNode()">
        <span>🎯</span> Fly to in 3D
      </button>
      <button id="drawer-btn-copy-email" class="drawer-action-btn" onclick="window.solarApp.copyCurrentEmail()">
        <span>✉️</span> Copy Email
      </button>
    </div>

    <div class="drawer-content">
      <div class="drawer-section-title">Assignment & Overview</div>
      <div class="drawer-grid-props">
        <div class="drawer-prop-card">
          <span class="drawer-prop-label">Pillar</span>
          <span id="drawer-pillar" class="drawer-prop-val">AI & Insights</span>
        </div>
        <div class="drawer-prop-card">
          <span class="drawer-prop-label">SAP Grade</span>
          <span id="drawer-sap" class="drawer-prop-val">Partner / MOL</span>
        </div>
        <div class="drawer-prop-card">
          <span class="drawer-prop-label">Location</span>
          <span id="drawer-location" class="drawer-prop-val">Mexico City, MX</span>
        </div>
        <div class="drawer-prop-card">
          <span class="drawer-prop-label">Reports To / Evaluator</span>
          <span id="drawer-evaluator" class="drawer-prop-val">Ivan Velazco</span>
        </div>
      </div>

      <div class="drawer-section-title">Professional Scope</div>
      <div id="drawer-bio" style="font-size:12px; color:var(--text-secondary); line-height:1.6;">
        Leads the AI & Insights practice across Deloitte ADMX.
      </div>

      <div class="drawer-section-title">Core Responsibilities & Deliverables</div>
      <ul id="drawer-responsibilities" class="drawer-bullets-list">
        <li>Strategic offering steering</li>
        <li>Talent development and mentoring</li>
      </ul>

      <div class="drawer-section-title">Technologies & Competencies</div>
      <div id="drawer-tech-tags" class="drawer-tags-wrap"></div>

      <div id="drawer-team-section" style="display:none;">
        <div class="drawer-section-title">Direct Team & Reporting Hierarchy (<span id="drawer-team-count">0</span>)</div>
        <div id="drawer-team-list" class="drawer-tags-wrap" style="margin-top:6px;"></div>
      </div>
    </div>
  </aside>

  <!-- MODALS -->
  <div id="modal-roles-vacancies" class="modal-overlay">
    <div class="modal-card">
      <div class="modal-header">
        <div class="modal-title">
          <span>📋</span> PY27 Contribution Roles & Open Opportunities
        </div>
        <button class="drawer-close-btn" onclick="window.solarApp.closeRolesModal()">✕</button>
      </div>
      <div class="modal-content">
        <div style="display:flex; gap:10px; margin-bottom:16px;">
          <button id="btn-tab-open-roles" class="dock-btn" onclick="window.solarApp.switchRolesTab('vacancies')" style="border-color:var(--deloitte-green); color:#fff;">
            Open Opportunities (15)
          </button>
          <button id="btn-tab-descriptions" class="dock-btn" onclick="window.solarApp.switchRolesTab('descriptions')">
            Role Catalog Descriptions (25)
          </button>
        </div>

        <div id="roles-modal-vacancies-view">
          <div style="display:grid; grid-template-columns:repeat(auto-fill, minmax(260px, 1fr)); gap:14px;" id="open-roles-target"></div>
        </div>

        <div id="roles-modal-descriptions-view" style="display:none;">
          <div style="display:flex; flex-direction:column; gap:14px;" id="descriptions-target"></div>
        </div>
      </div>
    </div>
  </div>

  <div id="modal-analytics" class="modal-overlay">
    <div class="modal-card" style="width:700px;">
      <div class="modal-header">
        <div class="modal-title"><span>📊</span> AI & DATA Offering Metrics</div>
        <button class="drawer-close-btn" onclick="window.solarApp.closeStatsModal()">✕</button>
      </div>
      <div class="modal-content">
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:16px; margin-bottom:20px;">
          <div class="dir-metric-card">
            <div class="dir-metric-content">
              <span class="dir-metric-value">254</span>
              <span class="dir-metric-label">Total Active Practitioners</span>
            </div>
          </div>
          <div class="dir-metric-card">
            <div class="dir-metric-content">
              <span class="dir-metric-value">53.5%</span>
              <span class="dir-metric-label">Contribution Role Coverage</span>
            </div>
          </div>
          <div class="dir-metric-card">
            <div class="dir-metric-content">
              <span class="dir-metric-value">3</span>
              <span class="dir-metric-label">Marketing Offering Groups (MOLs)</span>
            </div>
          </div>
          <div class="dir-metric-card">
            <div class="dir-metric-content">
              <span class="dir-metric-value">6</span>
              <span class="dir-metric-label">Strategic Cloud Alliances</span>
            </div>
          </div>
        </div>

        <div class="drawer-section-title">Headcount by SAP Grade</div>
        <div style="display:flex; flex-direction:column; gap:8px; margin-top:10px;">
          <div style="display:flex; justify-content:space-between; font-size:12px; color:var(--text-secondary);">
            <span>Consultant / Senior Consultant</span>
            <span style="font-weight:700; color:#fff;">142 (55.9%)</span>
          </div>
          <div style="display:flex; justify-content:space-between; font-size:12px; color:var(--text-secondary);">
            <span>Business Analyst & Trainee</span>
            <span style="font-weight:700; color:#fff;">84 (33.1%)</span>
          </div>
          <div style="display:flex; justify-content:space-between; font-size:12px; color:var(--text-secondary);">
            <span>Manager & Senior Manager</span>
            <span style="font-weight:700; color:#fff;">24 (9.4%)</span>
          </div>
          <div style="display:flex; justify-content:space-between; font-size:12px; color:var(--text-secondary);">
            <span>Partner / Offering Leadership</span>
            <span style="font-weight:700; color:#fff;">4 (1.6%)</span>
          </div>
        </div>
      </div>
    </div>
  </div>

  <div id="modal-excel" class="modal-overlay">
    <div class="modal-card" style="width:680px;">
      <div class="modal-header">
        <div class="modal-title"><span>📁</span> Excel Master DB Synchronizer</div>
        <button class="drawer-close-btn" onclick="window.solarApp.closeExcelModal()">✕</button>
      </div>
      <div class="modal-content">
        <p style="font-size:13px; color:var(--text-secondary); line-height:1.6; margin-bottom:16px;">
          This application natively synchronizes with the official Deloitte Master workbook:
          <br><strong style="color:#fff;">ADMX_AI&DATA_PY27_Contribution_Roles_MASTER.xlsx</strong>.
        </p>

        <div style="background:rgba(255,255,255,0.04); border:1px solid rgba(255,255,255,0.08); border-radius:var(--radius-md); padding:16px; margin-bottom:18px;">
          <div style="font-size:11px; font-weight:700; color:var(--deloitte-green); text-transform:uppercase; margin-bottom:6px;">Current Active Snapshot</div>
          <div style="font-size:12px; color:var(--text-secondary);">
            • Total Practitioners: <strong>254</strong><br>
            • With Assigned PY27 Contribution Role: <strong>136</strong><br>
            • Available in Talent Pool: <strong>118</strong><br>
            • Open Role Vacancies: <strong>15</strong>
          </div>
        </div>

        <div style="display:flex; gap:10px;">
          <button class="dock-btn" onclick="window.solarApp.directoryView.exportCSV()" style="flex:1; justify-content:center;">
            📥 Download Master CSV
          </button>
          <button class="dock-btn" onclick="window.solarApp.resetToDefaultData()" style="flex:1; justify-content:center;">
            🔄 Refresh Default Data
          </button>
        </div>
      </div>
    </div>
  </div>

  <!-- SCRIPT BLOCK -->
  <script>
    // DATA INJECTION
    ''' + compiled_js_data + '''

    const NODE_MAP = {};
    window.SOLAR_SYSTEM_DATA.forEach(n => NODE_MAP[n.id] = n);

    // AUDIO SYNTHESIZER
    class SpaceAudio {
      constructor() {
        this.ctx = null;
        this.muted = true;
      }
      init() {
        if (!this.ctx) {
          const AudioContext = window.AudioContext || window.webkitAudioContext;
          this.ctx = new AudioContext();
        }
        if (this.ctx.state === "suspended") {
          this.ctx.resume();
        }
      }
      playHover() {
        if (this.muted) return;
        this.init();
        try {
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = "sine";
          osc.frequency.setValueAtTime(520, this.ctx.currentTime);
          osc.frequency.exponentialRampToValueAtTime(760, this.ctx.currentTime + 0.04);
          gain.gain.setValueAtTime(0.015, this.ctx.currentTime);
          gain.gain.exponentialRampToValueAtTime(0.001, this.ctx.currentTime + 0.04);
          osc.connect(gain);
          gain.connect(this.ctx.destination);
          osc.start();
          osc.stop(this.ctx.currentTime + 0.04);
        } catch(e) {}
      }
      playSelect() {
        if (this.muted) return;
        this.init();
        try {
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = "triangle";
          osc.frequency.setValueAtTime(320, this.ctx.currentTime);
          osc.frequency.exponentialRampToValueAtTime(920, this.ctx.currentTime + 0.12);
          gain.gain.setValueAtTime(0.04, this.ctx.currentTime);
          gain.gain.exponentialRampToValueAtTime(0.001, this.ctx.currentTime + 0.12);
          osc.connect(gain);
          gain.connect(this.ctx.destination);
          osc.start();
          osc.stop(this.ctx.currentTime + 0.12);
        } catch(e) {}
      }
      playWarp() {
        if (this.muted) return;
        this.init();
        try {
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = "sine";
          osc.frequency.setValueAtTime(140, this.ctx.currentTime);
          osc.frequency.exponentialRampToValueAtTime(1200, this.ctx.currentTime + 0.35);
          gain.gain.setValueAtTime(0.06, this.ctx.currentTime);
          gain.gain.exponentialRampToValueAtTime(0.001, this.ctx.currentTime + 0.35);
          osc.connect(gain);
          gain.connect(this.ctx.destination);
          osc.start();
          osc.stop(this.ctx.currentTime + 0.35);
        } catch(e) {}
      }
    }
    window.spaceAudio = new SpaceAudio();

    // ==========================================
    // 3D SOLAR SYSTEM ENGINE (THREE.JS)
    // Upgraded with visible sub-orbits and satellites for all Giant MOL Planets
    // ==========================================
    class SolarSystem3D {
      constructor(containerId) {
        this.container = document.getElementById(containerId);
        this.scene = null;
        this.camera = null;
        this.renderer = null;
        this.controls = null;
        this.celestialObjects = [];
        this.speedMultiplier = 0.4;
        this.isPaused = false;
        this.showLabels = true;
        this.showOrbits = true;
        this.raycaster = new THREE.Raycaster();
        this.mouse = new THREE.Vector2();
        this.hoveredObject = null;
        this.orbitGroup = new THREE.Group();
        this.labelsGroup = new THREE.Group();
        this.subOrbitGroup = new THREE.Group();
        this.simTime = 0;
        this.cometGroup = null;
        this.cometState = { active: false, progress: 0, duration: 14, nextPassTimer: 10 };
        this.isInitialized = false;

        this.animate = this.animate.bind(this);
        this.onPointerMove = this.onPointerMove.bind(this);
        this.onPointerDown = this.onPointerDown.bind(this);
        this.onWindowResize = this.onWindowResize.bind(this);
      }

      init() {
        if (this.isInitialized) return;
        this.isInitialized = true;

        const width = this.container.clientWidth || window.innerWidth;
        const height = this.container.clientHeight || window.innerHeight;

        this.scene = new THREE.Scene();
        this.scene.fog = null;

        this.camera = new THREE.PerspectiveCamera(45, width / height, 1, 15000);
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
        this.controls.maxDistance = 12000;
        this.controls.minDistance = 25;
        this.controls.maxPolarAngle = Math.PI / 2 + 0.05;

        const ambient = new THREE.AmbientLight(0xffffff, 0.5);
        this.scene.add(ambient);

        const sunLight = new THREE.PointLight(0xffb800, 3.5, 5000, 0.6);
        sunLight.position.set(0, 0, 0);
        this.scene.add(sunLight);

        this.scene.add(this.orbitGroup);
        this.scene.add(this.subOrbitGroup);
        this.scene.add(this.labelsGroup);

        this.createStarfield();
        this.createSolarHierarchy();
        this.createAsteroidBelt();
        this.setupComet();

        window.addEventListener("resize", this.onWindowResize);
        this.container.addEventListener("pointermove", this.onPointerMove);
        this.container.addEventListener("pointerdown", this.onPointerDown);

        this.animate();
        console.log("🌌 3D Solar Universe online with all derivative systems.");
      }

      createNoiseTexture(colorA, colorB) {
        const canvas = document.createElement("canvas");
        canvas.width = 512;
        canvas.height = 512;
        const ctx = canvas.getContext("2d");

        const grad = ctx.createLinearGradient(0, 0, 512, 512);
        grad.addColorStop(0, colorA);
        grad.addColorStop(1, colorB);
        ctx.fillStyle = grad;
        ctx.fillRect(0, 0, 512, 512);

        for (let i = 0; i < 40; i++) {
          ctx.fillStyle = `rgba(255, 255, 255, ${Math.random() * 0.08})`;
          ctx.fillRect(0, Math.random() * 512, 512, Math.random() * 18);
        }

        const texture = new THREE.CanvasTexture(canvas);
        texture.wrapS = THREE.RepeatWrapping;
        texture.wrapT = THREE.RepeatWrapping;
        return texture;
      }

      createStarfield() {
        const starCount = 3800;
        const starGeo = new THREE.BufferGeometry();
        const positions = new Float32Array(starCount * 3);
        const colors = new Float32Array(starCount * 3);

        const palette = [
          new THREE.Color("#00F0FF"),
          new THREE.Color("#86BC25"),
          new THREE.Color("#FFB800"),
          new THREE.Color("#FFFFFF"),
          new THREE.Color("#38BDF8")
        ];

        for (let i = 0; i < starCount; i++) {
          const r = 2000 + Math.random() * 6000;
          const theta = Math.random() * Math.PI * 2;
          const phi = Math.acos((Math.random() * 2) - 1);

          positions[i * 3] = r * Math.sin(phi) * Math.cos(theta);
          positions[i * 3 + 1] = r * Math.sin(phi) * Math.sin(theta);
          positions[i * 3 + 2] = r * Math.cos(phi);

          const c = palette[Math.floor(Math.random() * palette.length)];
          colors[i * 3] = c.r;
          colors[i * 3 + 1] = c.g;
          colors[i * 3 + 2] = c.b;
        }

        starGeo.setAttribute("position", new THREE.BufferAttribute(positions, 3));
        starGeo.setAttribute("color", new THREE.BufferAttribute(colors, 3));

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

        // 1. First pass: Sun and Level 1 Planets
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

          } else if (node.tier === 1) {
            // Giant & Intermediate Planets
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

            if (node.hasRings) {
              const ringGeo = new THREE.RingGeometry(node.size * 1.5, node.size * 2.3, 64);
              const ringMat = new THREE.MeshBasicMaterial({
                color: new THREE.Color(node.ringColor || node.color),
                side: THREE.DoubleSide,
                transparent: true,
                opacity: 0.55
              });
              const ringMesh = new THREE.Mesh(ringGeo, ringMat);
              ringMesh.rotation.x = Math.PI / 2.3;
              ringMesh.rotation.y = Math.PI / 8;
              pMesh.add(ringMesh);
            }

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
          }
        });

        // 2. Second pass: Level 2 (TGLs, Managers)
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
        const cometNode = window.SOLAR_SYSTEM_DATA.find(n => n.id === "comet-pamela-esquivel");
        if (!cometNode) return;

        this.cometGroup = new THREE.Group();

        const nucGeo = new THREE.SphereGeometry(3.6, 24, 24);
        const nucMat = new THREE.MeshStandardMaterial({
          color: 0xff0088,
          emissive: 0xff0066,
          emissiveIntensity: 1.8,
          roughness: 0.2
        });
        const nucMesh = new THREE.Mesh(nucGeo, nucMat);
        this.cometGroup.add(nucMesh);

        const haloGeo = new THREE.SphereGeometry(6.5, 20, 20);
        const haloMat = new THREE.MeshBasicMaterial({
          color: 0x00f0ff,
          transparent: true,
          opacity: 0.45,
          blending: THREE.AdditiveBlending
        });
        this.cometGroup.add(new THREE.Mesh(haloGeo, haloMat));

        const cLight = new THREE.PointLight(0xff0088, 3.5, 160, 0.7);
        this.cometGroup.add(cLight);

        const tailCount = 220;
        const pos = new Float32Array(tailCount * 3);
        const col = new Float32Array(tailCount * 3);
        const cHead = new THREE.Color(0x00f0ff);
        const cTail = new THREE.Color(0xff0077);

        for (let i = 0; i < tailCount; i++) {
          pos[i * 3] = (Math.random() - 0.5) * (i * 0.12);
          pos[i * 3 + 1] = (Math.random() - 0.5) * (i * 0.12);
          pos[i * 3 + 2] = -i * 1.9;
          const t = i / tailCount;
          const c = cHead.clone().lerp(cTail, t);
          col[i * 3] = c.r;
          col[i * 3 + 1] = c.g;
          col[i * 3 + 2] = c.b;
        }

        const tailGeo = new THREE.BufferGeometry();
        tailGeo.setAttribute("position", new THREE.BufferAttribute(pos, 3));
        tailGeo.setAttribute("color", new THREE.BufferAttribute(col, 3));

        const tailMat = new THREE.PointsMaterial({
          size: 4.5,
          vertexColors: true,
          transparent: true,
          opacity: 0.85,
          blending: THREE.AdditiveBlending
        });
        this.cometTail = new THREE.Points(tailGeo, tailMat);
        this.cometGroup.add(this.cometTail);

        this.scene.add(this.cometGroup);
        this.cometGroup.visible = false;

        const cometRef = {
          id: cometNode.id,
          mesh: this.cometGroup,
          nodeData: cometNode,
          type: "comet",
          parentObj: null,
          orbitRadius: 0,
          orbitSpeed: 0,
          angle: 0
        };

        this.celestialObjects.push(cometRef);
        nucMesh.userData = cometRef;
        this.cometGroup.userData = cometRef;

        this.cometState = {
          active: false,
          progress: 0,
          duration: 14,
          nextPassTimer: 10,
          startPos: new THREE.Vector3(-750, 240, -650),
          midPos: new THREE.Vector3(70, 50, -40),
          endPos: new THREE.Vector3(820, -200, 720)
        };
      }

      triggerComet() {
        if (!this.cometGroup) return;
        this.cometState.active = true;
        this.cometState.progress = 0;

        const angle = Math.random() * Math.PI * 2;
        const dist = 780 + Math.random() * 120;
        this.cometState.startPos.set(Math.cos(angle) * dist, 220 + (Math.random() - 0.5) * 100, Math.sin(angle) * dist);
        this.cometState.midPos.set((Math.random() - 0.5) * 140, (Math.random() - 0.5) * 60, (Math.random() - 0.5) * 140);
        this.cometState.endPos.set(-Math.cos(angle) * dist, -180 + (Math.random() - 0.5) * 100, -Math.sin(angle) * dist);

        this.cometGroup.position.copy(this.cometState.startPos);
        this.cometGroup.visible = true;

        if (window.spaceAudio) window.spaceAudio.playWarp();
      }

      updateComet(delta) {
        if (!this.cometGroup) return;

        if (!this.cometState.active) {
          this.cometState.nextPassTimer -= delta;
          if (this.cometState.nextPassTimer <= 0) {
            this.triggerComet();
          }
          return;
        }

        this.cometState.progress += delta / this.cometState.duration;
        const t = this.cometState.progress;

        if (t >= 1) {
          this.cometState.active = false;
          this.cometGroup.visible = false;
          this.cometState.nextPassTimer = 18 + Math.random() * 12;
          return;
        }

        const p0 = this.cometState.startPos;
        const p1 = this.cometState.midPos;
        const p2 = this.cometState.endPos;

        const currPos = new THREE.Vector3(
          Math.pow(1 - t, 2) * p0.x + 2 * (1 - t) * t * p1.x + Math.pow(t, 2) * p2.x,
          Math.pow(1 - t, 2) * p0.y + 2 * (1 - t) * t * p1.y + Math.pow(t, 2) * p2.y,
          Math.pow(1 - t, 2) * p0.z + 2 * (1 - t) * t * p1.z + Math.pow(t, 2) * p2.z
        );

        const deltaT = 0.01;
        const tNext = Math.min(1, t + deltaT);
        const nextPos = new THREE.Vector3(
          Math.pow(1 - tNext, 2) * p0.x + 2 * (1 - tNext) * tNext * p1.x + Math.pow(tNext, 2) * p2.x,
          Math.pow(1 - tNext, 2) * p0.y + 2 * (1 - tNext) * tNext * p1.y + Math.pow(tNext, 2) * p2.y,
          Math.pow(1 - tNext, 2) * p0.z + 2 * (1 - tNext) * tNext * p1.z + Math.pow(tNext, 2) * p2.z
        );

        this.cometGroup.position.copy(currPos);
        this.cometGroup.lookAt(nextPos);
      }

      animate() {
        requestAnimationFrame(this.animate);

        const delta = this.isPaused ? 0 : 0.016 * this.speedMultiplier;
        this.simTime += delta;

        // Animate all hierarchical levels in correct world space
        this.celestialObjects.forEach(obj => {
          if (obj.type === "planet") {
            obj.angle += obj.orbitSpeed * delta * 15;
            obj.mesh.position.x = Math.cos(obj.angle) * obj.orbitRadius;
            obj.mesh.position.z = Math.sin(obj.angle) * obj.orbitRadius;
            obj.mesh.rotation.y += 0.012;
          } else if (obj.type === "tgl" && obj.parentObj) {
            obj.angle += obj.orbitSpeed * delta * 15;
            obj.mesh.position.x = obj.parentObj.mesh.position.x + Math.cos(obj.angle) * obj.orbitRadius;
            obj.mesh.position.z = obj.parentObj.mesh.position.z + Math.sin(obj.angle) * obj.orbitRadius;
            obj.mesh.position.y = obj.parentObj.mesh.position.y + Math.sin(obj.angle * 2) * 4;
            obj.mesh.rotation.y += 0.018;
          } else if (obj.type === "moon" && obj.parentObj) {
            obj.angle += obj.orbitSpeed * delta * 15;
            obj.mesh.position.x = obj.parentObj.mesh.position.x + Math.cos(obj.angle) * obj.orbitRadius;
            obj.mesh.position.z = obj.parentObj.mesh.position.z + Math.sin(obj.angle) * obj.orbitRadius;
            obj.mesh.position.y = obj.parentObj.mesh.position.y + Math.sin(obj.angle * 2) * 2;
            obj.mesh.rotation.y += 0.02;
          } else if (obj.type === "asteroid") {
            obj.angle += obj.orbitSpeed * delta * 15;
            obj.mesh.position.x = Math.cos(obj.angle) * obj.orbitRadius;
            obj.mesh.position.z = Math.sin(obj.angle) * obj.orbitRadius;
            obj.mesh.rotation.y += 0.01;
          }
        });

        this.updateComet(delta);
        this.controls.update();
        this.renderer.render(this.scene, this.camera);
      }

      onPointerMove(e) {
        const rect = this.renderer.domElement.getBoundingClientRect();
        this.mouse.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
        this.mouse.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;

        this.raycaster.setFromCamera(this.mouse, this.camera);
        const meshes = this.celestialObjects.map(o => o.mesh);
        const intersects = this.raycaster.intersectObjects(meshes, true);

        if (intersects.length > 0) {
          let hit = intersects[0].object;
          let hitObj = hit.userData || (hit.parent ? hit.parent.userData : null);
          if (hitObj && this.hoveredObject !== hitObj) {
            this.hoveredObject = hitObj;
            this.container.style.cursor = "pointer";
            if (window.spaceAudio) window.spaceAudio.playHover();
          }
        } else {
          if (this.hoveredObject) {
            this.hoveredObject = null;
            this.container.style.cursor = "default";
          }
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
          let hit = intersects[0].object;
          let hitObj = hit.userData || (hit.parent ? hit.parent.userData : null);
          if (hitObj && hitObj.nodeData) {
            if (window.spaceAudio) window.spaceAudio.playSelect();
            window.solarApp.openDrawer(hitObj.nodeData);
            this.flyCameraToObject(hitObj);
          }
        }
      }

      flyCameraToObject(obj) {
        if (!obj || !obj.mesh) return;
        const targetPos = new THREE.Vector3();
        obj.mesh.getWorldPosition(targetPos);

        const dist = obj.type === "sun" ? 120 : (obj.type === "planet" ? 75 : 40);
        const endCamPos = targetPos.clone().add(new THREE.Vector3(dist * 0.7, dist * 0.5, dist));

        const startPos = this.camera.position.clone();
        const startTarget = this.controls.target.clone();
        const startTime = performance.now();
        const duration = 1200;

        const animateFly = (now) => {
          const elapsed = now - startTime;
          const progress = Math.min(1, elapsed / duration);
          const ease = 1 - Math.pow(1 - progress, 3);

          this.camera.position.lerpVectors(startPos, endCamPos, ease);
          this.controls.target.lerpVectors(startTarget, targetPos, ease);

          if (progress < 1) {
            requestAnimationFrame(animateFly);
          }
        };
        requestAnimationFrame(animateFly);
      }

      focusNodeById(nodeId) {
        const obj = this.celestialObjects.find(o => o.id === nodeId);
        if (obj) {
          this.flyCameraToObject(obj);
          window.solarApp.openDrawer(obj.nodeData);
        }
      }

      focusAsteroids() {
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
    // INTERACTIVE SOLAR SYSTEM INFOGRAPHIC & ORG TREE ENGINE (D3.JS)
    // Supports:
    // 1. Concentric Interactive Solar Infographic (Radial Astrolabe)
    // 2. Horizontal Hierarchical Org Tree
    // ==========================================
    class UnifiedDiagramView {
      constructor(containerId) {
        this.container = document.getElementById(containerId);
        this.svg = d3.select("#diagram-svg");
        this.g = null;
        this.zoom = null;
        this.mode = "solar"; // "solar" or "tree"
        this.pillarFilter = "ALL";
        this.rootData = null;
        this.collapsedSet = new Set();
        this.isInitialized = false;
      }

      init() {
        if (this.isInitialized) return;
        this.isInitialized = true;

        this.g = this.svg.append("g").attr("class", "diagram-main-group");

        this.zoom = d3.zoom()
          .scaleExtent([0.15, 3.5])
          .on("zoom", (event) => {
            this.g.attr("transform", event.transform);
          });

        this.svg.call(this.zoom);

        this.buildHierarchyTree();
        this.render();
        this.zoomFit();
      }

      buildHierarchyTree() {
        const allNodes = window.SOLAR_SYSTEM_DATA || [];
        const root = allNodes.find(n => n.tier === 0) || allNodes[0];

        const nodeMap = {};
        allNodes.forEach(n => {
          nodeMap[n.id] = { ...n, children: [] };
        });

        allNodes.forEach(n => {
          if (n.parentId && nodeMap[n.parentId]) {
            nodeMap[n.parentId].children.push(nodeMap[n.id]);
          }
        });

        this.rootData = nodeMap[root.id];
      }

      render() {
        this.g.selectAll("*").remove();

        if (this.mode === "solar") {
          this.renderSolarInfographic();
        } else {
          this.renderHorizontalTree();
        }
      }

      // ----------------------------------------------------
      // RADIAL SOLAR INFOGRAPHIC (CONCENTRIC CELESTIAL ORG CHART)
      // ----------------------------------------------------
      renderSolarInfographic() {
        // Draw concentric orbit guidelines
        const orbitRadii = [180, 320, 460, 600];
        orbitRadii.forEach((r, idx) => {
          this.g.append("circle")
            .attr("class", "orbit-guide-circle")
            .attr("cx", 0)
            .attr("cy", 0)
            .attr("r", r);

          this.g.append("text")
            .attr("x", 0)
            .attr("y", -r + 14)
            .attr("fill", "rgba(255,255,255,0.2)")
            .attr("font-size", "10px")
            .attr("font-weight", "700")
            .attr("text-anchor", "middle")
            .text(idx === 0 ? "ORBIT I: MARKETING OFFERING LEADERS (MOLs)" : (idx === 1 ? "ORBIT II: TECHNOLOGY GROWTH LEADERS (TGLs)" : (idx === 2 ? "ORBIT III: CONTRIBUTION ROLES & COORDINATORS" : "ORBIT IV: TALENT SPECIALISTS")));
        });

        // Compute polar layout for filtered tree
        const filteredHierarchy = this.getFilteredHierarchy();
        const root = d3.hierarchy(filteredHierarchy);

        // Radial cluster layout
        const cluster = d3.cluster()
          .size([2 * Math.PI, 600])
          .separation((a, b) => (a.parent === b.parent ? 1 : 2) / a.depth);

        cluster(root);

        // Override radii for clear concentric orbits
        root.each(d => {
          if (d.depth === 0) d.y = 0;
          else if (d.depth === 1) d.y = 180;
          else if (d.depth === 2) d.y = 320;
          else if (d.depth === 3) d.y = 460;
          else d.y = 600;
        });

        // Connecting curved orbital links
        this.g.selectAll(".solar-arc-link")
          .data(root.links())
          .join("path")
          .attr("class", "solar-arc-link")
          .attr("stroke", d => d.target.data.color || "#86BC25")
          .attr("stroke-opacity", 0.45)
          .attr("stroke-width", d => Math.max(1.5, 4 - d.target.depth * 0.8))
          .attr("d", d3.linkRadial()
            .angle(d => d.x)
            .radius(d => d.y)
          );

        // Nodes
        const node = this.g.selectAll(".solar-infographic-node")
          .data(root.descendants())
          .join("g")
          .attr("class", "solar-infographic-node")
          .attr("transform", d => `
            rotate(${(d.x * 180 / Math.PI - 90)})
            translate(${d.y},0)
          `)
          .on("click", (event, d) => {
            event.stopPropagation();
            if (d.depth > 0 && d.data.children && d.data.children.length > 0) {
              this.toggleNodeCollapse(d.data.id);
            }
            if (window.solarApp) window.solarApp.openDrawer(d.data);
          });

        // Center Sun (Level 0)
        node.filter(d => d.depth === 0).each(function(d) {
          const g = d3.select(this);
          // Solar glow
          g.append("circle")
            .attr("r", 48)
            .attr("fill", "rgba(255, 184, 0, 0.2)")
            .attr("filter", "drop-shadow(0 0 24px rgba(255,184,0,0.8))");
          
          g.append("circle")
            .attr("r", 36)
            .attr("fill", "#FFB800");

          g.append("text")
            .attr("text-anchor", "middle")
            .attr("dy", -6)
            .attr("fill", "#000")
            .attr("font-size", "12px")
            .attr("font-weight", "800")
            .text("IVAN VELAZCO");

          g.append("text")
            .attr("text-anchor", "middle")
            .attr("dy", 12)
            .attr("fill", "#332200")
            .attr("font-size", "9.5px")
            .attr("font-weight", "700")
            .text("OFFERING LEAD");
        });

        // Planets & Moons (Level > 0)
        node.filter(d => d.depth > 0).each(function(d) {
          const g = d3.select(this);
          const isRight = d.x < Math.PI;
          const nodeColor = d.data.color || "#86BC25";
          const radius = d.depth === 1 ? 16 : (d.depth === 2 ? 11 : 7);

          // Glowing Node Circle
          g.append("circle")
            .attr("r", radius)
            .attr("fill", nodeColor)
            .attr("stroke", "rgba(255,255,255,0.4)")
            .attr("stroke-width", 1.5)
            .attr("filter", `drop-shadow(0 0 8px ${nodeColor})`);

          // Expand / Collapse Badge if node has children
          const childCount = (d.data.children || []).length;
          if (childCount > 0) {
            const isCollapsed = window.solarApp.diagramView.collapsedSet.has(d.data.id);
            g.append("circle")
              .attr("cx", isRight ? -radius - 8 : radius + 8)
              .attr("cy", 0)
              .attr("r", 7)
              .attr("fill", isCollapsed ? "#FFB800" : "rgba(255,255,255,0.2)")
              .attr("stroke", "#fff")
              .attr("stroke-width", 1);

            g.append("text")
              .attr("x", isRight ? -radius - 8 : radius + 8)
              .attr("y", 3)
              .attr("text-anchor", "middle")
              .attr("fill", isCollapsed ? "#000" : "#fff")
              .attr("font-size", "8.5px")
              .attr("font-weight", "800")
              .text(isCollapsed ? `+${childCount}` : "-");
          }

          // Text Label Container (Auto-rotated for readability)
          const textGroup = g.append("g")
            .attr("transform", isRight ? `translate(${radius + 10}, 0)` : `rotate(180) translate(${-radius - 10}, 0)`);

          textGroup.append("text")
            .attr("x", isRight ? 0 : 0)
            .attr("y", -3)
            .attr("text-anchor", isRight ? "start" : "end")
            .attr("fill", "#fff")
            .attr("font-size", d.depth === 1 ? "12px" : (d.depth === 2 ? "10.5px" : "9px"))
            .attr("font-weight", d.depth <= 2 ? "700" : "500")
            .attr("font-family", "Inter, sans-serif")
            .text(d.data.name);

          textGroup.append("text")
            .attr("x", isRight ? 0 : 0)
            .attr("y", 10)
            .attr("text-anchor", isRight ? "start" : "end")
            .attr("fill", "#94A3B8")
            .attr("font-size", "8.5px")
            .attr("font-family", "Inter, sans-serif")
            .text(d.data.role.length > 32 ? d.data.role.substring(0, 30) + "..." : d.data.role);
        });
      }

      // ----------------------------------------------------
      // HORIZONTAL ORG TREE
      // ----------------------------------------------------
      renderHorizontalTree() {
        const filteredHierarchy = this.getFilteredHierarchy();
        const root = d3.hierarchy(filteredHierarchy);

        const treeLayout = d3.tree().nodeSize([70, 300]);
        treeLayout(root);

        // Links
        this.g.selectAll(".tree-link")
          .data(root.links())
          .join("path")
          .attr("class", "tree-link")
          .attr("fill", "none")
          .attr("stroke", d => d.target.data.color || "#86BC25")
          .attr("stroke-opacity", 0.45)
          .attr("stroke-width", 2)
          .attr("d", d3.linkHorizontal()
            .x(d => d.y)
            .y(d => d.x)
          );

        // Nodes
        const node = this.g.selectAll(".tree-node")
          .data(root.descendants())
          .join("g")
          .attr("class", "tree-node")
          .attr("transform", d => `translate(${d.y},${d.x})`)
          .on("click", (event, d) => {
            event.stopPropagation();
            if (window.solarApp) window.solarApp.openDrawer(d.data);
          });

        node.append("rect")
          .attr("x", -10)
          .attr("y", -24)
          .attr("width", 250)
          .attr("height", 48)
          .attr("rx", 8)
          .attr("fill", "rgba(8, 16, 36, 0.9)")
          .attr("stroke", d => d.data.color || "#86BC25")
          .attr("stroke-width", 1.5)
          .attr("filter", "drop-shadow(0 4px 12px rgba(0,0,0,0.6))");

        node.append("circle")
          .attr("cx", 14)
          .attr("cy", 0)
          .attr("r", 14)
          .attr("fill", d => d.data.color || "#86BC25");

        node.append("text")
          .attr("x", 14)
          .attr("y", 4)
          .attr("text-anchor", "middle")
          .attr("fill", "#fff")
          .attr("font-size", "10px")
          .attr("font-weight", "800")
          .text(d => d.data.acronym || "TM");

        node.append("text")
          .attr("x", 36)
          .attr("y", -4)
          .attr("fill", "#fff")
          .attr("font-size", "11px")
          .attr("font-weight", "700")
          .text(d => {
            const n = d.data.name || "";
            return n.length > 25 ? n.substring(0, 23) + "..." : n;
          });

        node.append("text")
          .attr("x", 36)
          .attr("y", 11)
          .attr("fill", "#94A3B8")
          .attr("font-size", "9.5px")
          .text(d => {
            const r = d.data.role || "";
            return r.length > 28 ? r.substring(0, 26) + "..." : r;
          });
      }

      getFilteredHierarchy() {
        if (!this.rootData) return null;

        const cloneNode = (node) => {
          // If collapsed, don't include children
          const isCollapsed = this.collapsedSet.has(node.id);
          const children = isCollapsed ? [] : (node.children || []).map(cloneNode);

          return {
            ...node,
            children: children
          };
        };

        const clonedRoot = cloneNode(this.rootData);

        if (this.pillarFilter !== "ALL") {
          clonedRoot.children = clonedRoot.children.filter(c => c.pillarId === this.pillarFilter);
        }

        return clonedRoot;
      }

      toggleNodeCollapse(nodeId) {
        if (this.collapsedSet.has(nodeId)) {
          this.collapsedSet.delete(nodeId);
        } else {
          this.collapsedSet.add(nodeId);
        }
        this.render();
      }

      setMode(mode) {
        this.mode = mode;
        this.render();
        this.zoomFit();
      }

      setFilter(pillarId) {
        this.pillarFilter = pillarId;
        this.render();
        this.zoomFit();
      }

      expandAll() {
        this.collapsedSet.clear();
        this.render();
        this.zoomFit();
      }

      collapseAll() {
        // Collapse all nodes at level 1 & 2
        this.collapsedSet.clear();
        if (this.rootData && this.rootData.children) {
          this.rootData.children.forEach(c => {
            this.collapsedSet.add(c.id);
            if (c.children) c.children.forEach(gc => this.collapsedSet.add(gc.id));
          });
        }
        this.render();
        this.zoomFit();
      }

      zoomFit() {
        const bounds = this.g.node().getBBox();
        const fullWidth = window.innerWidth;
        const fullHeight = window.innerHeight;
        const width = bounds.width;
        const height = bounds.height;
        const midX = bounds.x + width / 2;
        const midY = bounds.y + height / 2;

        if (width === 0 || height === 0) return;

        const scale = 0.85 / Math.max(width / fullWidth, height / fullHeight);
        const translate = [fullWidth / 2 - scale * midX, fullHeight / 2 - scale * midY];

        this.svg.transition().duration(750).call(
          this.zoom.transform,
          d3.zoomIdentity.translate(translate[0], translate[1]).scale(scale)
        );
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
                <td style="font-family:monospace; font-size:11px;">${p.email}</td>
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

        const csvContent = "\\uFEFF" + [headers.join(",")].concat(rows.map(r => r.join(","))).join("\\r\\n");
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
            this.closeRolesModal();
            this.closeStatsModal();
            this.closeExcelModal();
          }
        });

        this.populateRolesModal();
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
            this.diagramView = new UnifiedDiagramView("diagram-container");
            this.diagramView.init();
          } else {
            setTimeout(() => this.diagramView.zoomFit(), 60);
          }
        }

        if (viewMode === "directory") {
          if (this.directoryView) {
            this.directoryView.renderContent();
          }
        }
      }

      // Diagram View Helpers
      setDiagramMode(mode) {
        document.getElementById("btn-diag-solar").classList.toggle("active", mode === "solar");
        document.getElementById("btn-diag-tree").classList.toggle("active", mode === "tree");
        if (this.diagramView) this.diagramView.setMode(mode);
      }

      onDiagramPillarFilter(pillarId) {
        if (this.diagramView) this.diagramView.setFilter(pillarId);
      }

      diagramZoomFit() {
        if (this.diagramView) this.diagramView.zoomFit();
      }
      diagramExpandAll() {
        if (this.diagramView) this.diagramView.expandAll();
      }
      diagramCollapseAll() {
        if (this.diagramView) this.diagramView.collapseAll();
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

          const matches = window.MASTER_ALL_PEOPLE.filter(p => 
            p.name.toLowerCase().includes(q) ||
            p.primaryRole.toLowerCase().includes(q) ||
            (p.talentGroup || "").toLowerCase().includes(q)
          ).slice(0, 8);

          if (matches.length === 0) {
            dropdown.innerHTML = `<div class="search-item empty">No results matching "${q}"</div>`;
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

      openDrawerById(id) {
        const node = NODE_MAP[id];
        if (node) this.openDrawer(node);
      }

      openDrawer(nodeData) {
        this.selectedNode = nodeData;
        const drawer = document.getElementById("node-detail-drawer");
        if (!drawer) return;

        const color = nodeData.color || (nodeData.hasRole === "YES" ? "var(--deloitte-green)" : "#94A3B8");
        const initials = nodeData.acronym || (nodeData.name || "").split(" ").slice(0, 2).map(w => w[0]).join("").toUpperCase() || "TM";

        document.getElementById("drawer-avatar").innerText = initials;
        document.getElementById("drawer-avatar").style.background = color;
        document.getElementById("drawer-name").innerText = nodeData.name || "Practitioner";
        document.getElementById("drawer-role").innerText = nodeData.role || nodeData.primaryRole || "Offering Member";
        document.getElementById("drawer-pillar").innerText = nodeData.pillarName || nodeData.molGroup || "AI & DATA";
        document.getElementById("drawer-sap").innerText = nodeData.sap || "Consultant";
        document.getElementById("drawer-location").innerText = nodeData.location || "Mexico";
        document.getElementById("drawer-evaluator").innerText = nodeData.evaluator || "Practice Leadership";
        document.getElementById("drawer-bio").innerText = nodeData.bio || `${nodeData.name} is an active contributor to the Deloitte AI&DATA Offering.`;

        const respList = document.getElementById("drawer-responsibilities");
        respList.innerHTML = "";
        const resps = nodeData.responsibilities || [
          "Client project delivery and agile sprints",
          "Contribution to technology practice growth",
          "Continuous learning and cloud certifications"
        ];
        resps.forEach(r => {
          const li = document.createElement("li");
          li.innerText = r;
          respList.appendChild(li);
        });

        const tagsContainer = document.getElementById("drawer-tech-tags");
        tagsContainer.innerHTML = "";
        const techs = nodeData.tech || [nodeData.sap, nodeData.location, "AI&DATA"];
        techs.forEach(t => {
          const span = document.createElement("span");
          span.className = "dir-pill-tag";
          span.innerText = t;
          tagsContainer.appendChild(span);
        });

        // Direct Reports
        const teamSec = document.getElementById("drawer-team-section");
        const teamList = document.getElementById("drawer-team-list");
        const reports = window.SOLAR_SYSTEM_DATA.filter(n => n.parentId === nodeData.id);

        if (reports.length > 0) {
          teamSec.style.display = "block";
          document.getElementById("drawer-team-count").innerText = reports.length;
          teamList.innerHTML = "";
          reports.slice(0, 18).forEach(rep => {
            const btn = document.createElement("button");
            btn.className = "dir-pill-tag";
            btn.style.cursor = "pointer";
            btn.style.background = "rgba(255, 255, 255, 0.08)";
            btn.style.color = "#fff";
            btn.innerText = rep.name;
            btn.onclick = () => this.openDrawer(rep);
            teamList.appendChild(btn);
          });
        } else {
          teamSec.style.display = "none";
        }

        drawer.classList.add("open");
      }

      openDrawerByPersonName(encodedName) {
        const name = decodeURIComponent(encodedName);
        const node = window.SOLAR_SYSTEM_DATA.find(n => n.name.toLowerCase() === name.toLowerCase());
        if (node) {
          this.openDrawer(node);
        } else {
          const p = window.MASTER_ALL_PEOPLE.find(x => x.name.toLowerCase() === name.toLowerCase());
          if (p) {
            this.openDrawer({
              name: p.name,
              role: p.primaryRole,
              sap: p.sap,
              email: p.email,
              location: p.location,
              pillarName: p.molGroup || "Offering",
              evaluator: p.evaluator,
              bio: `${p.name} is an active member of the ${p.molGroup || 'AI&DATA'} offering.`,
              tech: [p.sap, p.location, p.talentGroup].filter(Boolean),
              hasRole: p.hasRole
            });
          }
        }
      }

      closeDrawer() {
        const drawer = document.getElementById("node-detail-drawer");
        if (drawer) drawer.classList.remove("open");
      }

      flyToCurrentDrawerNode() {
        if (!this.selectedNode) return;
        this.switchView("solar-3d");
        if (this.selectedNode.id && this.solar3D) {
          this.solar3D.focusNodeById(this.selectedNode.id);
        }
      }

      copyCurrentEmail() {
        if (!this.selectedNode || !this.selectedNode.email) return;
        navigator.clipboard.writeText(this.selectedNode.email);
        const btn = document.getElementById("drawer-btn-copy-email");
        if (btn) {
          const orig = btn.innerHTML;
          btn.innerHTML = "<span>✓</span> Copied!";
          setTimeout(() => btn.innerHTML = orig, 1800);
        }
      }

      focusNode(nodeId) {
        this.switchView("solar-3d");
        if (this.solar3D) {
          this.solar3D.focusNodeById(nodeId);
        }
      }

      focusAsteroids() {
        this.switchView("solar-3d");
        if (this.solar3D) {
          this.solar3D.focusAsteroids();
        }
      }

      resetCamera() {
        if (this.solar3D) this.solar3D.resetCamera();
      }

      setOrbitSpeed(val) {
        if (this.solar3D) this.solar3D.setSpeed(val);
        const label = document.getElementById("speed-val-label");
        if (label) label.innerText = `${parseFloat(val).toFixed(1)}x`;
      }

      togglePause() {
        if (!this.solar3D) return;
        const paused = this.solar3D.togglePause();
        const btn = document.getElementById("btn-pause-orbit");
        if (btn) btn.innerText = paused ? "▶ Resume" : "⏸ Pause";
      }

      toggleLabels() {
        if (this.solar3D) this.solar3D.toggleLabels();
      }

      toggleOrbits() {
        if (this.solar3D) this.solar3D.toggleOrbits();
      }

      triggerComet() {
        if (this.solar3D) this.solar3D.triggerComet();
      }

      toggleAudio() {
        if (!window.spaceAudio) return;
        window.spaceAudio.muted = !window.spaceAudio.muted;
        const btn = document.getElementById("btn-audio-toggle");
        if (btn) {
          btn.innerText = window.spaceAudio.muted ? "🔇 Audio" : "🔊 Audio On";
          btn.classList.toggle("audible", !window.spaceAudio.muted);
        }
        if (!window.spaceAudio.muted) window.spaceAudio.playWarp();
      }

      openRolesModal() {
        const modal = document.getElementById("modal-roles-vacancies");
        if (modal) modal.classList.add("open");
      }
      closeRolesModal() {
        const modal = document.getElementById("modal-roles-vacancies");
        if (modal) modal.classList.remove("open");
      }
      switchRolesTab(tab) {
        document.getElementById("btn-tab-open-roles").style.borderColor = tab === "vacancies" ? "var(--deloitte-green)" : "rgba(255,255,255,0.08)";
        document.getElementById("btn-tab-descriptions").style.borderColor = tab === "descriptions" ? "var(--deloitte-green)" : "rgba(255,255,255,0.08)";
        document.getElementById("roles-modal-vacancies-view").style.display = tab === "vacancies" ? "block" : "none";
        document.getElementById("roles-modal-descriptions-view").style.display = tab === "descriptions" ? "block" : "none";
      }
      populateRolesModal() {
        const vTarget = document.getElementById("open-roles-target");
        if (vTarget && window.OPEN_ROLES_DATA) {
          let html = "";
          window.OPEN_ROLES_DATA.forEach(r => {
            const isOpen = r.status.toLowerCase() === "open";
            html += `
              <div class="dir-talent-card" style="--card-accent: ${isOpen ? 'var(--deloitte-green)' : '#64748B'};">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
                  <span class="dir-pill-tag" style="background:${isOpen ? 'rgba(134,188,37,0.2); color:var(--deloitte-green);' : 'rgba(100,116,139,0.2); color:#94A3B8;'}">
                    ${r.status.toUpperCase()}
                  </span>
                  <span style="font-size:11px; color:var(--text-muted);">Vacancies: <strong>${r.vacancies}</strong></span>
                </div>
                <div style="font-family:var(--font-heading); font-size:14px; font-weight:700; color:#fff; margin-bottom:4px;">
                  ${r.role}
                </div>
                <div style="font-size:12px; color:var(--text-secondary); margin-bottom:8px;">
                  Evaluator: <strong>${r.evaluator}</strong>
                </div>
                ${r.comments ? `<div style="font-size:11px; color:var(--text-muted); font-style:italic;">"${r.comments}"</div>` : ''}
              </div>`;
          });
          vTarget.innerHTML = html;
        }

        const dTarget = document.getElementById("descriptions-target");
        if (dTarget && window.ROLE_DESCRIPTIONS) {
          let html = "";
          Object.keys(window.ROLE_DESCRIPTIONS).forEach(grp => {
            html += `
              <div class="dir-metric-card" style="flex-direction:column; align-items:flex-start;">
                <div style="font-family:var(--font-heading); font-size:15px; font-weight:700; color:var(--deloitte-green); margin-bottom:6px;">
                  ${grp}
                </div>
                <div style="font-size:12.5px; color:var(--text-secondary); line-height:1.6; white-space:pre-line;">
                  ${window.ROLE_DESCRIPTIONS[grp]}
                </div>
              </div>`;
          });
          dTarget.innerHTML = html;
        }
      }

      openStatsModal() {
        const modal = document.getElementById("modal-analytics");
        if (modal) modal.classList.add("open");
      }
      closeStatsModal() {
        const modal = document.getElementById("modal-analytics");
        if (modal) modal.classList.remove("open");
      }

      openExcelModal() {
        const modal = document.getElementById("modal-excel");
        if (modal) modal.classList.add("open");
      }
      closeExcelModal() {
        const modal = document.getElementById("modal-excel");
        if (modal) modal.classList.remove("open");
      }

      resetToDefaultData() {
        localStorage.clear();
        location.reload();
      }

      takeScreenshot() {
        if (!this.solar3D || !this.solar3D.renderer) return;
        this.solar3D.renderer.render(this.solar3D.scene, this.solar3D.camera);
        const dataUrl = this.solar3D.renderer.domElement.toDataURL("image/png");
        const a = document.createElement("a");
        a.download = "Deloitte_KEI_Solar_System_Snapshot.png";
        a.href = dataUrl;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
      }
    }

    window.solarApp = new SolarApp();

    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", () => window.solarApp.init());
    } else {
      window.solarApp.init();
    }
  </script>
</body>
</html>
'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_template)

print(f"Generated index.html with size: {len(html_template)} bytes.")
