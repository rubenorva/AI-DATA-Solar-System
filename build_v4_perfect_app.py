import sys
sys.stdout.reconfigure(encoding='utf-8')
import json

print("Compiling Version 4 of KEI Solar & Org Explorer Application...")

with open('app_data_compiled.js', 'r', encoding='utf-8') as f:
    compiled_js_data = f.read()

# Generate the complete index.html
html_content = '''<!DOCTYPE html>
<html lang="en" data-theme="dark">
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
   KEI (KNOWLEDGE EXCHANGE INTRANET) - SOLAR SYSTEM & ORG EXPLORER THEME
   Deloitte ADMX AI & DATA Offering
   ========================================================================== */

:root {
  --kei-deep-space: #020617;
  --kei-navy-dark: #050b1d;
  --kei-navy-card: rgba(8, 16, 36, 0.78);
  --kei-navy-card-hover: rgba(14, 28, 60, 0.9);
  --kei-glass-heavy: rgba(6, 12, 28, 0.94);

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

/* ==========================================================================
   HIGH-CONTRAST LIGHT MODE THEME
   Inspired by Deloitte Official Clean White Identity
   ========================================================================== */
[data-theme="light"] {
  --kei-deep-space: #F8FAFC;
  --kei-navy-dark: #F1F5F9;
  --kei-navy-card: rgba(255, 255, 255, 0.95);
  --kei-navy-card-hover: #FFFFFF;
  --kei-glass-heavy: rgba(255, 255, 255, 0.98);

  --text-primary: #0F172A;
  --text-secondary: #334155;
  --text-muted: #64748B;

  --border-subtle: rgba(15, 23, 42, 0.12);
  --border-glow: rgba(134, 188, 37, 0.5);

  --shadow-hud: 0 8px 30px rgba(0, 0, 0, 0.08), 0 0 16px rgba(134, 188, 37, 0.12);
  --shadow-card: 0 4px 18px rgba(15, 23, 42, 0.07);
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
  transition: background-color 0.3s ease, color 0.3s ease;
}

#app-root {
  position: relative;
  width: 100vw;
  height: 100vh;
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

/* ==========================================================================
   TOP HEADER HUD
   ========================================================================== */
.kei-top-hud {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 68px;
  z-index: 100;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px;
  background: linear-gradient(180deg, rgba(2, 6, 23, 0.94) 0%, rgba(2, 6, 23, 0.75) 75%, transparent 100%);
  backdrop-filter: blur(14px);
  border-bottom: 1px solid var(--border-subtle);
  pointer-events: auto;
  transition: background 0.3s ease;
}

[data-theme="light"] .kei-top-hud {
  background: rgba(255, 255, 255, 0.94);
  border-bottom: 1px solid rgba(15, 23, 42, 0.1);
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
}

.brand-section {
  display: flex;
  align-items: center;
  gap: 16px;
}

.deloitte-logo-wrap {
  display: flex;
  align-items: center;
  gap: 10px;
  cursor: pointer;
}

.deloitte-dot {
  width: 11px;
  height: 11px;
  background-color: var(--deloitte-green);
  border-radius: 50%;
  box-shadow: 0 0 12px var(--deloitte-green-glow);
  animation: pulse-dot 3s infinite ease-in-out;
}

@keyframes pulse-dot {
  0%, 100% { transform: scale(1); opacity: 1; }
  50% { transform: scale(1.25); opacity: 0.8; filter: drop-shadow(0 0 8px var(--deloitte-green)); }
}

.brand-divider {
  width: 1px;
  height: 28px;
  background: rgba(255, 255, 255, 0.15);
}
[data-theme="light"] .brand-divider {
  background: rgba(15, 23, 42, 0.15);
}

.logo-aidata-img {
  height: 32px;
  width: auto;
  object-fit: contain;
  filter: drop-shadow(0 2px 8px rgba(134, 188, 37, 0.25));
}

[data-theme="light"] .logo-aidata-img {
  filter: drop-shadow(0 2px 4px rgba(0, 0, 0, 0.1));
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
  color: var(--text-primary);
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

[data-theme="light"] .brand-title-group h1 span {
  background: linear-gradient(90deg, #558B2F, #0088CC);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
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
  background: rgba(10, 20, 44, 0.75);
  padding: 4px;
  border-radius: var(--radius-full);
  border: 1px solid var(--border-subtle);
  backdrop-filter: blur(12px);
  gap: 2px;
}

[data-theme="light"] .view-nav-tabs {
  background: rgba(241, 245, 249, 0.85);
  border-color: rgba(15, 23, 42, 0.1);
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
  color: var(--text-primary);
  background: rgba(255, 255, 255, 0.08);
}

[data-theme="light"] .nav-tab-btn:hover {
  background: rgba(0, 0, 0, 0.06);
}

.nav-tab-btn.active {
  background: linear-gradient(135deg, var(--deloitte-green), #4d8800);
  color: #fff !important;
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
  gap: 8px;
}

.search-box-container {
  position: relative;
}

.search-input {
  width: 200px;
  padding: 8px 34px 8px 32px;
  background: rgba(14, 25, 52, 0.7);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-full);
  color: var(--text-primary);
  font-size: 12.5px;
  outline: none;
  transition: var(--transition-smooth);
}

[data-theme="light"] .search-input {
  background: #F1F5F9;
  border-color: rgba(15, 23, 42, 0.15);
}

.search-input:focus {
  width: 260px;
  border-color: var(--deloitte-green);
  box-shadow: 0 0 16px var(--deloitte-green-glow);
}

.search-icon-decor {
  position: absolute;
  left: 11px;
  top: 50%;
  transform: translateY(-50%);
  font-size: 12px;
  color: var(--text-muted);
  pointer-events: none;
}

.search-hotkey-badge {
  position: absolute;
  right: 10px;
  top: 50%;
  transform: translateY(-50%);
  font-size: 10px;
  font-weight: 700;
  color: var(--text-muted);
  background: rgba(255, 255, 255, 0.08);
  padding: 1px 5px;
  border-radius: 4px;
  pointer-events: none;
}

.search-dropdown {
  position: absolute;
  top: calc(100% + 8px);
  right: 0;
  width: 340px;
  max-height: 420px;
  overflow-y: auto;
  background: var(--kei-glass-heavy);
  backdrop-filter: blur(20px);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  box-shadow: 0 16px 40px rgba(0, 0, 0, 0.5);
  display: none;
  flex-direction: column;
  padding: 6px;
  z-index: 200;
}

.search-dropdown.visible {
  display: flex;
}

.search-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 8px 12px;
  border-radius: var(--radius-sm);
  cursor: pointer;
  transition: var(--transition-smooth);
}

.search-item:hover {
  background: rgba(255, 255, 255, 0.08);
}
[data-theme="light"] .search-item:hover {
  background: rgba(15, 23, 42, 0.05);
}

.search-acronym {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 10px;
  font-weight: 800;
  color: #fff;
  flex-shrink: 0;
}

.search-info {
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.search-name {
  font-size: 12px;
  font-weight: 700;
  color: var(--text-primary);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.search-role {
  font-size: 10px;
  color: var(--text-muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.btn-hud-icon {
  background: rgba(14, 25, 52, 0.75);
  border: 1px solid var(--border-subtle);
  color: var(--text-secondary);
  padding: 8px 13px;
  border-radius: var(--radius-full);
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 6px;
  transition: var(--transition-smooth);
}

[data-theme="light"] .btn-hud-icon {
  background: #FFFFFF;
  border-color: rgba(15, 23, 42, 0.15);
  color: #334155;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.04);
}

.btn-hud-icon:hover {
  background: rgba(255, 255, 255, 0.12);
  color: var(--text-primary);
  border-color: var(--deloitte-green);
}

[data-theme="light"] .btn-hud-icon:hover {
  background: #F8FAFC;
  color: #0F172A;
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
  opacity: 0;
  transition: opacity 0.3s ease;
}

.view-container.active-view {
  display: block;
  opacity: 1;
}

/* ==========================================================================
   VIEW 1: 3D SOLAR SYSTEM (THREE.JS)
   ========================================================================== */
#solar-3d-canvas-container {
  width: 100%;
  height: 100%;
  outline: none;
}

/* Pinned Camera Orbit Tracking Status Pill */
.tracking-status-pill {
  position: absolute;
  top: 82px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 55;
  background: rgba(6, 14, 34, 0.94);
  backdrop-filter: blur(16px);
  border: 1px solid var(--tech-cyan);
  box-shadow: 0 0 24px rgba(0, 240, 255, 0.35);
  border-radius: var(--radius-full);
  padding: 7px 18px;
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 12.5px;
  font-weight: 600;
  color: #fff;
  animation: pulse-tracking 2.4s infinite ease-in-out;
}

[data-theme="light"] .tracking-status-pill {
  background: rgba(255, 255, 255, 0.96);
  border-color: #0088CC;
  color: #0F172A;
  box-shadow: 0 4px 20px rgba(0, 136, 204, 0.25);
}

@keyframes pulse-tracking {
  0%, 100% { border-color: var(--tech-cyan); box-shadow: 0 0 16px rgba(0, 240, 255, 0.3); }
  50% { border-color: var(--deloitte-green); box-shadow: 0 0 24px rgba(134, 188, 37, 0.5); }
}

.btn-untrack {
  background: rgba(239, 68, 68, 0.2);
  border: 1px solid rgba(239, 68, 68, 0.6);
  border-radius: var(--radius-full);
  color: #fff;
  padding: 3px 12px;
  font-size: 11px;
  font-weight: 700;
  cursor: pointer;
  transition: var(--transition-smooth);
}

[data-theme="light"] .btn-untrack {
  color: #DC2626;
  background: #FEE2E2;
  border-color: #F87171;
}

.btn-untrack:hover {
  background: #ef4444;
  border-color: #ef4444;
  color: #fff !important;
  box-shadow: 0 0 12px rgba(239, 68, 68, 0.6);
}

/* Floating 3D Tooltip */
.solar-3d-tooltip {
  position: absolute;
  z-index: 105;
  pointer-events: none;
  background: rgba(4, 10, 28, 0.94);
  backdrop-filter: blur(16px);
  border: 1px solid var(--deloitte-green);
  border-radius: var(--radius-md);
  padding: 10px 14px;
  box-shadow: 0 12px 32px rgba(0,0,0,0.85), 0 0 18px rgba(134,188,37,0.3);
  color: #fff;
  display: flex;
  flex-direction: column;
  gap: 3px;
  transform: translate(-50%, -125%);
  transition: opacity 0.15s ease;
  min-width: 190px;
  max-width: 280px;
}

.solar-3d-tooltip .tt-name {
  font-weight: 800;
  font-size: 13px;
  color: #fff;
  font-family: var(--font-heading);
}

.solar-3d-tooltip .tt-role {
  font-size: 11px;
  color: var(--tech-cyan);
  font-weight: 600;
}

.solar-3d-tooltip .tt-pillar {
  font-size: 10px;
  color: var(--text-muted);
}

.solar-3d-tooltip .tt-hint {
  font-size: 9.5px;
  color: var(--deloitte-green-bright);
  border-top: 1px solid rgba(255,255,255,0.08);
  padding-top: 4px;
  margin-top: 3px;
  font-weight: 600;
}

/* Floating Fast Jump Bar */
.fast-jump-dock {
  position: absolute;
  top: 84px;
  left: 24px;
  z-index: 50;
  display: flex;
  flex-direction: column;
  gap: 6px;
  background: rgba(6, 12, 28, 0.85);
  backdrop-filter: blur(18px);
  padding: 10px;
  border-radius: var(--radius-md);
  border: 1px solid rgba(255, 255, 255, 0.1);
  box-shadow: var(--shadow-card);
  max-width: 240px;
}

[data-theme="light"] .fast-jump-dock {
  background: rgba(255, 255, 255, 0.94);
  border-color: rgba(15, 23, 42, 0.12);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.08);
}

.fast-jump-dock-header {
  font-size: 10px;
  font-weight: 700;
  text-transform: uppercase;
  color: var(--text-muted);
  letter-spacing: 0.8px;
  margin-bottom: 4px;
  display: flex;
  align-items: center;
  gap: 6px;
}

.fast-jump-btn {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 6px 10px;
  background: rgba(255, 255, 255, 0.04);
  border: 1px solid rgba(255, 255, 255, 0.06);
  border-radius: var(--radius-sm);
  color: var(--text-secondary);
  font-size: 11px;
  font-weight: 600;
  cursor: pointer;
  text-align: left;
  transition: var(--transition-smooth);
}

[data-theme="light"] .fast-jump-btn {
  background: #F8FAFC;
  border-color: rgba(15, 23, 42, 0.08);
  color: #334155;
}

.fast-jump-btn:hover {
  background: rgba(255, 255, 255, 0.12);
  color: var(--text-primary);
  border-color: var(--deloitte-green);
  transform: translateX(4px);
}

[data-theme="light"] .fast-jump-btn:hover {
  background: #FFFFFF;
  color: #0F172A;
}

.fast-jump-dot {
  width: 8px;
  height: 8px;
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
  gap: 10px;
  background: rgba(6, 12, 28, 0.9);
  backdrop-filter: blur(20px);
  padding: 8px 18px;
  border-radius: var(--radius-full);
  border: 1px solid rgba(255, 255, 255, 0.12);
  box-shadow: var(--shadow-hud);
}

[data-theme="light"] .bottom-control-dock {
  background: rgba(255, 255, 255, 0.95);
  border-color: rgba(15, 23, 42, 0.15);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.12);
}

.dock-btn {
  padding: 6px 14px;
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

[data-theme="light"] .dock-btn {
  background: #F1F5F9;
  border-color: rgba(15, 23, 42, 0.12);
  color: #334155;
}

.dock-btn:hover {
  color: var(--text-primary);
  background: rgba(255, 255, 255, 0.14);
  border-color: var(--deloitte-green);
}

[data-theme="light"] .dock-btn:hover {
  background: #FFFFFF;
  color: #0F172A;
}

.dock-divider {
  width: 1px;
  height: 22px;
  background: rgba(255, 255, 255, 0.12);
}
[data-theme="light"] .dock-divider {
  background: rgba(15, 23, 42, 0.15);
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
  background: rgba(6, 12, 28, 0.88);
  backdrop-filter: blur(16px);
  padding: 10px 14px;
  border-radius: var(--radius-md);
  border: 1px solid rgba(255, 255, 255, 0.1);
  box-shadow: var(--shadow-card);
  font-size: 11px;
}

[data-theme="light"] .legend-dock {
  background: rgba(255, 255, 255, 0.95);
  border-color: rgba(15, 23, 42, 0.12);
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
   VIEW 2: COLLAPSIBLE HORIZONTAL ORG EXPLORER (D3.JS)
   ========================================================================== */
#view-diagram {
  overflow: hidden;
  background: radial-gradient(circle at 40% 50%, #071230 0%, #020617 100%);
}

[data-theme="light"] #view-diagram {
  background: radial-gradient(circle at 40% 50%, #F1F5F9 0%, #E2E8F0 100%);
}

.diagram-top-toolbar {
  position: absolute;
  top: 80px;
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
  background: rgba(6, 12, 28, 0.92);
  backdrop-filter: blur(18px);
  padding: 8px 18px;
  border-radius: var(--radius-full);
  border: 1px solid rgba(255, 255, 255, 0.12);
  box-shadow: var(--shadow-card);
}

[data-theme="light"] .diagram-toolbar-card {
  background: rgba(255, 255, 255, 0.95);
  border-color: rgba(15, 23, 42, 0.12);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.08);
}

.diagram-header-tag {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 13px;
  font-weight: 700;
  color: var(--text-primary);
  font-family: var(--font-heading);
}

.diagram-tree-search-box {
  position: relative;
  display: flex;
  align-items: center;
}

.diagram-tree-search-input {
  width: 220px;
  padding: 6px 12px 6px 30px;
  background: rgba(14, 25, 52, 0.85);
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: var(--radius-full);
  color: var(--text-primary);
  font-size: 12px;
  outline: none;
  transition: var(--transition-smooth);
}

[data-theme="light"] .diagram-tree-search-input {
  background: #F1F5F9;
  border-color: rgba(15, 23, 42, 0.15);
}

.diagram-tree-search-input:focus {
  width: 270px;
  border-color: var(--deloitte-green);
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

/* Tree Card Styles */
.tree-link {
  fill: none;
  stroke-linecap: round;
  transition: stroke-width 0.3s ease, stroke-opacity 0.3s ease;
}

.tree-card-node {
  cursor: pointer;
  transition: filter 0.2s ease;
}

.tree-card-node:hover {
  filter: drop-shadow(0 0 16px rgba(134, 188, 37, 0.45));
}

[data-theme="light"] .tree-card-rect {
  fill: #FFFFFF !important;
  stroke: rgba(15, 23, 42, 0.15) !important;
  filter: drop-shadow(0 4px 14px rgba(15, 23, 42, 0.08)) !important;
}

[data-theme="light"] .node-text-name {
  fill: #0F172A !important;
}

/* ==========================================================================
   VIEW 3: TALENT DIRECTORY
   ========================================================================== */
#view-directory {
  overflow-y: auto;
  background: radial-gradient(circle at 50% 20%, #071026 0%, #020617 80%);
  padding-top: 84px;
  padding-bottom: 60px;
}

[data-theme="light"] #view-directory {
  background: #F8FAFC;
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
  flex-direction: column;
  position: relative;
  overflow: hidden;
}

.dir-metric-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 4px;
  height: 100%;
  background: var(--card-accent, var(--deloitte-green));
}

.dir-metric-val {
  font-family: var(--font-heading);
  font-size: 28px;
  font-weight: 800;
  color: var(--text-primary);
  line-height: 1.1;
}

.dir-metric-label {
  font-size: 12px;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.6px;
  font-weight: 600;
  margin-top: 4px;
}

.dir-controls-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: var(--kei-navy-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  padding: 12px 18px;
  margin-bottom: 20px;
  gap: 14px;
  flex-wrap: wrap;
}

.dir-filters-group {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}

.dir-select {
  background: rgba(14, 25, 52, 0.8);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-full);
  color: var(--text-primary);
  padding: 7px 14px;
  font-size: 12px;
  outline: none;
  cursor: pointer;
  transition: var(--transition-smooth);
}

[data-theme="light"] .dir-select {
  background: #FFFFFF;
  border-color: rgba(15, 23, 42, 0.15);
}

.dir-select:focus {
  border-color: var(--deloitte-green);
}

.dir-view-switch {
  display: flex;
  background: rgba(14, 25, 52, 0.8);
  padding: 3px;
  border-radius: var(--radius-full);
  border: 1px solid var(--border-subtle);
}

[data-theme="light"] .dir-view-switch {
  background: #E2E8F0;
}

.dir-view-btn {
  padding: 6px 12px;
  border-radius: var(--radius-full);
  border: none;
  background: transparent;
  color: var(--text-muted);
  font-size: 12px;
  cursor: pointer;
}

.dir-view-btn.active {
  background: var(--deloitte-green);
  color: #fff;
  font-weight: 700;
}

.dir-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(310px, 1fr));
  gap: 16px;
}

.dir-talent-card {
  background: var(--kei-navy-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  padding: 16px;
  display: flex;
  flex-direction: column;
  transition: var(--transition-smooth);
  position: relative;
  overflow: hidden;
  cursor: pointer;
}

.dir-talent-card:hover {
  transform: translateY(-4px);
  border-color: var(--deloitte-green);
  box-shadow: 0 12px 28px rgba(0, 0, 0, 0.4), 0 0 16px var(--deloitte-green-glow);
  background: var(--kei-navy-card-hover);
}

.dir-card-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 12px;
}

.dir-card-avatar {
  width: 42px;
  height: 42px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: var(--font-heading);
  font-weight: 800;
  font-size: 14px;
  color: #fff;
  flex-shrink: 0;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

.dir-card-names {
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.dir-card-name {
  font-family: var(--font-heading);
  font-size: 14px;
  font-weight: 700;
  color: var(--text-primary);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.dir-card-role {
  font-size: 11px;
  color: var(--deloitte-green);
  font-weight: 600;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

[data-theme="light"] .dir-card-role {
  color: #558B2F;
}

.dir-card-tags {
  display: flex;
  align-items: center;
  gap: 6px;
  margin-top: 10px;
  flex-wrap: wrap;
}

.dir-pill-tag {
  font-size: 10px;
  padding: 3px 8px;
  border-radius: var(--radius-full);
  background: rgba(255, 255, 255, 0.06);
  color: var(--text-secondary);
  font-weight: 600;
}

[data-theme="light"] .dir-pill-tag {
  background: #E2E8F0;
  color: #334155;
}

.dir-table-wrap {
  background: var(--kei-navy-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  overflow-x: auto;
}

.dir-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 12px;
  text-align: left;
}

.dir-table th {
  padding: 12px 16px;
  background: rgba(14, 25, 52, 0.9);
  color: var(--text-muted);
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.6px;
  font-size: 11px;
  border-bottom: 1px solid var(--border-subtle);
}

[data-theme="light"] .dir-table th {
  background: #F1F5F9;
}

.dir-table td {
  padding: 12px 16px;
  border-bottom: 1px solid var(--border-subtle);
  color: var(--text-secondary);
}

.dir-table tr:hover td {
  background: rgba(134, 188, 37, 0.08);
  cursor: pointer;
}

.dir-pagination {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  margin-top: 24px;
}

.dir-page-btn {
  padding: 6px 12px;
  border-radius: var(--radius-sm);
  background: rgba(14, 25, 52, 0.8);
  border: 1px solid var(--border-subtle);
  color: var(--text-secondary);
  font-size: 12px;
  cursor: pointer;
}

[data-theme="light"] .dir-page-btn {
  background: #FFFFFF;
}

.dir-page-btn.active {
  background: var(--deloitte-green);
  color: #fff;
  font-weight: 700;
}

/* ==========================================================================
   VIEW 4: STRATEGIC PILLARS & GROWTH TECH (TOP TGLs, BOTTOM 4 PILLARS)
   ========================================================================== */
#view-pillars-tech {
  overflow-y: auto;
  background: radial-gradient(circle at 50% 20%, #071026 0%, #020617 80%);
  padding-top: 84px;
  padding-bottom: 60px;
}

[data-theme="light"] #view-pillars-tech {
  background: #F8FAFC;
}

.section-hero-title {
  font-family: var(--font-heading);
  font-size: 22px;
  font-weight: 800;
  color: var(--text-primary);
  display: flex;
  align-items: center;
  gap: 10px;
}

.section-hero-subtitle {
  font-size: 13px;
  color: var(--text-muted);
  margin-top: 4px;
  margin-bottom: 20px;
}

/* Top: TGL Groups Grid */
.tgl-matrix-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  margin-bottom: 40px;
}

.tgl-mol-card {
  background: var(--kei-navy-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  padding: 22px;
  display: flex;
  flex-direction: column;
  position: relative;
  overflow: hidden;
  box-shadow: var(--shadow-card);
}

.tgl-mol-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: var(--mol-accent, var(--deloitte-green));
}

.tgl-item-row {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 12px;
  background: rgba(255, 255, 255, 0.03);
  border-radius: var(--radius-sm);
  border: 1px solid var(--border-subtle);
  margin-top: 8px;
  cursor: pointer;
  transition: var(--transition-smooth);
}

[data-theme="light"] .tgl-item-row {
  background: #F8FAFC;
}

.tgl-item-row:hover {
  background: rgba(134, 188, 37, 0.1);
  border-color: var(--deloitte-green);
  transform: translateX(4px);
}

/* Bottom: The 4 Strategic Contribution Pillars */
.pillars-quad-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 18px;
  margin-bottom: 30px;
}

.pillar-official-card {
  background: var(--kei-navy-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-lg);
  padding: 24px 20px;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  position: relative;
  overflow: hidden;
  transition: var(--transition-smooth);
  box-shadow: var(--shadow-card);
}

.pillar-official-card:hover {
  transform: translateY(-6px);
  border-color: var(--deloitte-green);
  box-shadow: 0 16px 36px rgba(0, 0, 0, 0.3), 0 0 20px var(--deloitte-green-glow);
}

.pillar-brand-logo-wrap {
  width: 140px;
  height: 100px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 16px;
  background: #FFFFFF;
  border-radius: var(--radius-md);
  padding: 10px;
  box-shadow: 0 4px 16px rgba(0,0,0,0.15);
}

.pillar-brand-logo {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
}

.pillar-card-title {
  font-family: var(--font-heading);
  font-size: 16px;
  font-weight: 800;
  color: var(--text-primary);
  margin-bottom: 6px;
}

.pillar-card-desc {
  font-size: 12px;
  color: var(--text-secondary);
  line-height: 1.5;
  margin-bottom: 14px;
}

/* ==========================================================================
   RIGHT INSPECTION DRAWER (SLIDE-OUT)
   ========================================================================== */
.node-drawer {
  position: fixed;
  top: 68px;
  right: -460px;
  width: 440px;
  height: calc(100vh - 68px);
  background: var(--kei-glass-heavy);
  backdrop-filter: blur(24px);
  border-left: 1px solid var(--border-subtle);
  box-shadow: -12px 0 40px rgba(0, 0, 0, 0.6);
  z-index: 150;
  transition: right 0.35s cubic-bezier(0.16, 1, 0.3, 1);
  display: flex;
  flex-direction: column;
}

.node-drawer.open {
  right: 0;
}

.drawer-header {
  padding: 24px;
  border-bottom: 1px solid var(--border-subtle);
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
}

.drawer-header-left {
  display: flex;
  gap: 16px;
  align-items: center;
}

.drawer-avatar {
  width: 54px;
  height: 54px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: var(--font-heading);
  font-size: 18px;
  font-weight: 800;
  color: #fff;
  flex-shrink: 0;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.3);
}

.drawer-name {
  font-family: var(--font-heading);
  font-size: 17px;
  font-weight: 700;
  color: var(--text-primary);
  line-height: 1.2;
}

.drawer-role {
  font-size: 12px;
  color: var(--deloitte-green);
  font-weight: 600;
  margin-top: 3px;
}

.drawer-close-btn {
  background: rgba(255, 255, 255, 0.08);
  border: none;
  width: 32px;
  height: 32px;
  border-radius: 50%;
  color: var(--text-primary);
  font-size: 14px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: var(--transition-smooth);
}

[data-theme="light"] .drawer-close-btn {
  background: #E2E8F0;
}

.drawer-close-btn:hover {
  background: rgba(239, 68, 68, 0.2);
  color: #EF4444;
}

.drawer-body {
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
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-sm);
  padding: 10px 12px;
  display: flex;
  flex-direction: column;
}

[data-theme="light"] .drawer-prop-card {
  background: #F1F5F9;
}

.drawer-prop-label {
  font-size: 10px;
  color: var(--text-muted);
  font-weight: 600;
  text-transform: uppercase;
}

.drawer-prop-val {
  font-size: 12px;
  color: var(--text-primary);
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
  background: rgba(2, 6, 23, 0.8);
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
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-lg);
  width: 900px;
  max-width: 95vw;
  max-height: 85vh;
  display: flex;
  flex-direction: column;
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.8);
  overflow: hidden;
}

.modal-header {
  padding: 20px 24px;
  border-bottom: 1px solid var(--border-subtle);
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.modal-title {
  font-family: var(--font-heading);
  font-size: 18px;
  font-weight: 700;
  color: var(--text-primary);
  display: flex;
  align-items: center;
  gap: 10px;
}

.modal-body {
  padding: 24px;
  overflow-y: auto;
}

/* Ambient Audio Visualizer */
.audio-visualizer-bar {
  display: flex;
  align-items: flex-end;
  gap: 2px;
  height: 14px;
}

.audio-bar {
  width: 2px;
  background: var(--deloitte-green);
  border-radius: 1px;
  animation: equalize 1s infinite ease-in-out;
}

@keyframes equalize {
  0%, 100% { height: 3px; }
  50% { height: 14px; }
}
  </style>
</head>
<body>
  <div id="app-root">
    
    <!-- ==========================================
         TOP HEADER HUD
         ========================================== -->
    <header class="kei-top-hud">
      <!-- Left: Deloitte + AI&DATA Brand -->
      <div class="brand-section">
        <div class="deloitte-logo-wrap" onclick="window.solarApp.switchView('solar-3d')">
          <div class="deloitte-dot"></div>
          <span style="font-family:var(--font-heading); font-size:16px; font-weight:800; color:var(--text-primary); letter-spacing:-0.5px;">Deloitte<span style="color:var(--deloitte-green);">.</span></span>
        </div>
        <div class="brand-divider"></div>
        <img src="logo_aidata_admx.png" alt="AI & DATA ADMX" class="logo-aidata-img" onerror="this.src='ai_data_admx_logo.png'">
        <div class="brand-title-group">
          <h1><span>AI & DATA</span> Offering • PY27</h1>
          <span class="brand-subtitle">Knowledge Exchange Intranet (KEI)</span>
        </div>
      </div>

      <!-- Center: Navigation Tabs -->
      <nav class="view-nav-tabs">
        <button class="nav-tab-btn active" data-view="solar-3d" onclick="window.solarApp.switchView('solar-3d')">
          <span>🪐</span> 3D Solar System
        </button>
        <button class="nav-tab-btn" data-view="diagram" onclick="window.solarApp.switchView('diagram')">
          <span>🌳</span> Org Explorer
          <span class="tab-badge">Interactive</span>
        </button>
        <button class="nav-tab-btn" data-view="directory" onclick="window.solarApp.switchView('directory')">
          <span>👥</span> Talent Directory
          <span class="tab-badge">254</span>
        </button>
        <button class="nav-tab-btn" data-view="pillars-tech" onclick="window.solarApp.switchView('pillars-tech')">
          <span>🚀</span> Strategic Pillars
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

        <!-- Light / Dark Mode Toggle Button -->
        <button id="btn-theme-toggle" class="btn-hud-icon" onclick="window.solarApp.toggleTheme()" title="Toggle Light / Dark Mode">
          🌙 Dark
        </button>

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

      <!-- Pinned Camera Orbit Tracking Status Pill -->
      <div id="tracking-status-pill" class="tracking-status-pill" style="display:none;">
        <span>🎯 Locked Orbit Tracking:</span>
        <strong id="tracked-object-name" style="color:var(--tech-cyan);">Planet</strong>
        <button onclick="window.solarApp.solar3D.untrack()" class="btn-untrack">Unlock / Free Cam</button>
      </div>

      <!-- Floating 3D Cursor Tooltip -->
      <div id="solar-3d-tooltip" class="solar-3d-tooltip" style="display:none;">
        <div id="tt-name" class="tt-name">Name</div>
        <div id="tt-role" class="tt-role">Role</div>
        <div id="tt-pillar" class="tt-pillar">Strategic Pillar</div>
        <div class="tt-hint">👆 Click to lock camera & view profile</div>
      </div>
      
      <!-- Floating Fast Jump Bar -->
      <div class="fast-jump-dock">
        <div class="fast-jump-dock-header"><span>⚡</span> Quick Focus Systems</div>
        <button class="fast-jump-btn" onclick="window.solarApp.focusNode('ivan-velazco')">
          <div class="fast-jump-dot" style="background: #FFB800;"></div>
          <span>☀️ Ivan Velazco (Offering Lead)</span>
        </button>
        <button class="fast-jump-btn" onclick="window.solarApp.focusNode('mol-luis-martinez')">
          <div class="fast-jump-dot" style="background: #00F0FF;"></div>
          <span>🪐 Luis Martinez (AI & Insights)</span>
        </button>
        <button class="fast-jump-btn" onclick="window.solarApp.focusNode('mol-guillermo-hernandez')">
          <div class="fast-jump-dot" style="background: #86BC25;"></div>
          <span>🪐 Guillermo Hernandez (Data Ops)</span>
        </button>
        <button class="fast-jump-btn" onclick="window.solarApp.focusNode('mol-julio-ramirez')">
          <div class="fast-jump-dot" style="background: #0066FF;"></div>
          <span>🪐 Julio Ramirez (Data Eng)</span>
        </button>
        <button class="fast-jump-btn" onclick="window.solarApp.focusNode('enabler-marco-pina')">
          <div class="fast-jump-dot" style="background: #F59E0B;"></div>
          <span>🛡️ Marco Pina (Business Data)</span>
        </button>
        <button class="fast-jump-btn" onclick="window.solarApp.focusNode('enabler-anaid-garcia')">
          <div class="fast-jump-dot" style="background: #10B981;"></div>
          <span>🛡️ Anaid Garcia (Demand & Supply)</span>
        </button>
        <button class="fast-jump-btn" onclick="window.solarApp.focusNode('enabler-alejandra-pina')">
          <div class="fast-jump-dot" style="background: #EC4899;"></div>
          <span>🛡️ Alejandra Pina (Integration)</span>
        </button>
        <button class="fast-jump-btn" onclick="window.solarApp.focusNode('enabler-anahi-jimenez')">
          <div class="fast-jump-dot" style="background: #8B5CF6;"></div>
          <span>🛡️ Anahi Jimenez (Capability & Skill)</span>
        </button>
        <button class="fast-jump-btn" onclick="window.solarApp.focusNode('enabler-ixchel-cabanas')">
          <div class="fast-jump-dot" style="background: #F97316;"></div>
          <span>🛡️ Ix-chel Cabanas (People Exp)</span>
        </button>
        <button class="fast-jump-btn" onclick="window.solarApp.focusNode('comet-pamela-esquivel')">
          <div class="fast-jump-dot" style="background: #FF0088;"></div>
          <span>☄️ Pamela Esquivel (Coordinator)</span>
        </button>
        <button class="fast-jump-btn" onclick="window.solarApp.focusAsteroids()">
          <div class="fast-jump-dot" style="background: #94A3B8;"></div>
          <span>🪨 Asteroid Belt (Talent Pool - 118)</span>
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
          <span>Speed:</span>
          <input type="range" id="orbit-speed-slider" class="speed-slider" min="0" max="3" step="0.1" value="0.35" oninput="window.solarApp.setOrbitSpeed(this.value)">
          <span id="speed-val-label">0.35x</span>
        </div>
        <div class="dock-divider"></div>
        <button class="dock-btn" onclick="window.solarApp.toggleLabels()">
          🏷️ Planet Labels
        </button>
        <button class="dock-btn" onclick="window.solarApp.toggleOrbits()">
          ⭕ Orbit Paths
        </button>
        <button class="dock-btn" onclick="window.solarApp.triggerComet()">
          ☄️ Track Comet
        </button>
      </div>

      <!-- Collapsible 3D Legend -->
      <div class="legend-dock">
        <div class="legend-title">Celestial System Guide</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#FFB800"></div> Sun: Ivan Velazco</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#00F0FF"></div> Giant Planet: AI & Insights (Luis Martinez)</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#86BC25"></div> Giant Planet: Data Ops (Guillermo Hernandez)</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#0066FF"></div> Giant Planet: Data Eng (Julio Ramirez)</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#F59E0B"></div> Enabler: Business Data (Marco Pina)</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#10B981"></div> Enabler: Demand & Supply (Anaid Garcia)</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#EC4899"></div> Enabler: Integration & Connection (Alejandra Pina)</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#8B5CF6"></div> Enabler: Capability & Skill (Anahi Jimenez)</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#F97316"></div> Enabler: People Experience (Ix-chel Cabanas)</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#FF0088"></div> Comet: Pamela Esquivel (Dust Trail)</div>
        <div class="legend-item"><div class="legend-color-dot" style="background:#94A3B8"></div> Asteroids: Talent Pool (118)</div>
      </div>
    </main>

    <!-- ==========================================
         VIEW 2: COLLAPSIBLE HORIZONTAL ORG EXPLORER
         Auto-centering, Breathable, Zero Overlap
         ========================================== -->
    <section id="view-diagram" class="view-container">
      <div class="diagram-top-toolbar">
        <!-- Title & Filter -->
        <div class="diagram-toolbar-card">
          <div class="diagram-header-tag">
            <span>🌳</span> Org Hierarchy Explorer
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
          <div class="dock-divider"></div>
          <!-- Search within Tree -->
          <div class="diagram-tree-search-box">
            <span style="position:absolute; left:10px; font-size:11px; color:var(--text-muted);">🔍</span>
            <input type="text" id="diagram-tree-search-input" class="diagram-tree-search-input" placeholder="Search person in tree..." oninput="window.solarApp.onDiagramSearch(this.value)">
          </div>
        </div>

        <!-- Controls (Expand Branch by Branch, Fit, Zoom) -->
        <div class="diagram-toolbar-card">
          <button class="dock-btn" onclick="window.solarApp.diagramCollapseToCore()" title="Collapse all branches to Core Leadership">🌿 Collapse to Core</button>
          <button class="dock-btn" onclick="window.solarApp.diagramExpandMOLs()" title="Expand MOLs and their TGLs">📂 Expand TGLs</button>
          <button class="dock-btn" onclick="window.solarApp.diagramExpandAll()" title="Expand complete hierarchy">🚀 Expand All</button>
          <div class="dock-divider"></div>
          <button class="dock-btn" onclick="window.solarApp.diagramZoomFit()">🔍 Fit Screen</button>
          <button class="dock-btn" onclick="window.solarApp.diagramZoomIn()">➕</button>
          <button class="dock-btn" onclick="window.solarApp.diagramZoomOut()">➖</button>
        </div>
      </div>

      <!-- Diagram SVG Canvas Container -->
      <div id="diagram-container" class="diagram-container">
        <svg id="diagram-svg" style="width:100%; height:100%;"></svg>
      </div>
    </section>

    <!-- ==========================================
         VIEW 3: TALENT DIRECTORY
         ========================================== -->
    <section id="view-directory" class="view-container">
      <div class="dir-container">
        <!-- 4 Key Metrics Cards -->
        <div class="dir-metrics-grid">
          <div class="dir-metric-card" style="--card-accent: var(--deloitte-green);">
            <div class="dir-metric-val">254</div>
            <div class="dir-metric-label">Total AI&DATA Talent Pool</div>
          </div>
          <div class="dir-metric-card" style="--card-accent: var(--tech-cyan);">
            <div class="dir-metric-val">136</div>
            <div class="dir-metric-label">Practitioners with Assigned Role</div>
          </div>
          <div class="dir-metric-card" style="--card-accent: #94A3B8;">
            <div class="dir-metric-val">118</div>
            <div class="dir-metric-label">Talent Pool (Asteroid Belt)</div>
          </div>
          <div class="dir-metric-card" style="--card-accent: var(--accent-amber);">
            <div class="dir-metric-val">15</div>
            <div class="dir-metric-label">Open Contribution Opportunities</div>
          </div>
        </div>

        <!-- Directory Controls & Filters Bar -->
        <div class="dir-controls-bar">
          <div class="dir-filters-group">
            <select id="dir-status-filter" class="dir-select" onchange="window.solarApp.directoryView.onFilterChange()">
              <option value="ALL">All Talent Statuses</option>
              <option value="WITH_ROLE">Assigned Contribution Role (136)</option>
              <option value="POOL">Talent Pool / Asteroid Belt (118)</option>
            </select>

            <select id="dir-sap-filter" class="dir-select" onchange="window.solarApp.directoryView.onFilterChange()">
              <option value="ALL">All SAP Grades</option>
              <option value="Partner / Offering Lead">Partner / Offering Lead</option>
              <option value="Director / MOL">Director / MOL</option>
              <option value="Senior Manager">Senior Manager</option>
              <option value="Manager">Manager</option>
              <option value="Senior Consultant">Senior Consultant</option>
              <option value="Consultant">Consultant</option>
              <option value="Business Analyst">Business Analyst</option>
            </select>

            <select id="dir-location-filter" class="dir-select" onchange="window.solarApp.directoryView.onFilterChange()">
              <option value="ALL">All Delivery Centers</option>
              <option value="Mexico City">Mexico City</option>
              <option value="Queretaro">Queretaro</option>
              <option value="Monterrey">Monterrey</option>
              <option value="Guadalajara">Guadalajara</option>
            </select>
          </div>

          <div style="display:flex; align-items:center; gap:10px;">
            <div class="dir-view-switch">
              <button id="btn-view-grid" class="dir-view-btn active" onclick="window.solarApp.directoryView.setViewMode('grid')">▦ Grid</button>
              <button id="btn-view-table" class="dir-view-btn" onclick="window.solarApp.directoryView.setViewMode('table')">☰ Table</button>
            </div>

            <button class="dock-btn" onclick="window.solarApp.directoryView.exportCSV()">
              📥 Export CSV
            </button>
          </div>
        </div>

        <!-- Directory Target Content -->
        <div id="directory-content-target"></div>

        <!-- Pagination Controls -->
        <div id="dir-pagination-target" class="dir-pagination"></div>
      </div>
    </section>

    <!-- ==========================================
         VIEW 4: STRATEGIC PILLARS & GROWTH TECH
         ========================================== -->
    <section id="view-pillars-tech" class="view-container">
      <div class="dir-container">
        
        <!-- SECTION 1 (ARRIBA): GROWTH TECH LEADERS & ALLIANCES -->
        <div style="margin-bottom: 28px;">
          <div class="section-hero-title">
            <span>🚀</span> Growth Technology Leaders (TGLs) & Marketing Offering Lines
          </div>
          <div class="section-hero-subtitle">
            Executive leadership structure driving technology alliances, competency scaling, and client delivery across AI & DATA ADMX.
          </div>

          <div class="tgl-matrix-grid">
            <!-- Line 1: AI & Insights -->
            <div class="tgl-mol-card" style="--mol-accent: #00F0FF;">
              <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:12px;">
                <span style="font-size:11px; font-weight:800; color:#00F0FF; text-transform:uppercase; letter-spacing:0.8px;">Marketing Offering Line</span>
                <span class="tab-badge" style="background:rgba(0,240,255,0.2); color:#00F0FF;">MOL: Luis Martinez</span>
              </div>
              <h3 style="font-family:var(--font-heading); font-size:17px; font-weight:800; color:var(--text-primary); margin-bottom:6px;">AI & Insights / Data Mod</h3>
              <p style="font-size:12px; color:var(--text-secondary); line-height:1.5; margin-bottom:14px;">
                Advanced analytics, cognitive architectures, Databricks Lakehouse, and Generative AI platforms.
              </p>

              <div class="drawer-section-title">Growth Tech Leaders (TGLs)</div>
              <div class="tgl-item-row" onclick="window.solarApp.focusNode('tgl-ricardo-haro')">
                <div class="dir-card-avatar" style="background:#00F0FF; width:34px; height:34px; font-size:11px;">RH</div>
                <div style="display:flex; flex-direction:column;">
                  <span style="font-size:12px; font-weight:700; color:var(--text-primary);">Ricardo Haro</span>
                  <span style="font-size:10.5px; color:#00F0FF;">TGL AWS Cloud Analytics</span>
                </div>
              </div>
              <div class="tgl-item-row" onclick="window.solarApp.focusNode('tgl-somnath-deshmukh')">
                <div class="dir-card-avatar" style="background:#00F0FF; width:34px; height:34px; font-size:11px;">SD</div>
                <div style="display:flex; flex-direction:column;">
                  <span style="font-size:12px; font-weight:700; color:var(--text-primary);">Somnath Deshmukh</span>
                  <span style="font-size:10.5px; color:#00F0FF;">TGL Databricks Architecture</span>
                </div>
              </div>
              <div class="tgl-item-row" onclick="window.solarApp.focusNode('tgl-edgardo-martinez')">
                <div class="dir-card-avatar" style="background:#00F0FF; width:34px; height:34px; font-size:11px;">EM</div>
                <div style="display:flex; flex-direction:column;">
                  <span style="font-size:12px; font-weight:700; color:var(--text-primary);">Edgardo Martinez</span>
                  <span style="font-size:10.5px; color:#00F0FF;">TGL Google Cloud Platform (GCP)</span>
                </div>
              </div>
              <div class="tgl-item-row" onclick="window.solarApp.focusNode('mgr-daniel-grimaldo')">
                <div class="dir-card-avatar" style="background:#00F0FF; width:34px; height:34px; font-size:11px;">DG</div>
                <div style="display:flex; flex-direction:column;">
                  <span style="font-size:12px; font-weight:700; color:var(--text-primary);">Daniel Grimaldo</span>
                  <span style="font-size:10.5px; color:#00F0FF;">Manager AI / Conversational AI</span>
                </div>
              </div>
            </div>

            <!-- Line 2: Data Operations -->
            <div class="tgl-mol-card" style="--mol-accent: #86BC25;">
              <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:12px;">
                <span style="font-size:11px; font-weight:800; color:#86BC25; text-transform:uppercase; letter-spacing:0.8px;">Marketing Offering Line</span>
                <span class="tab-badge" style="background:rgba(134,188,37,0.2); color:#86BC25;">MOL: Guillermo Hernandez</span>
              </div>
              <h3 style="font-family:var(--font-heading); font-size:17px; font-weight:800; color:var(--text-primary); margin-bottom:6px;">Data Operations & Automation</h3>
              <p style="font-size:12px; color:var(--text-secondary); line-height:1.5; margin-bottom:14px;">
                Enterprise data governance, Microsoft Fabric analytics, Oracle Cloud, and continuous pipeline operations.
              </p>

              <div class="drawer-section-title">Growth Tech Leaders (TGLs)</div>
              <div class="tgl-item-row" onclick="window.solarApp.focusNode('tgl-omar-sanchez')">
                <div class="dir-card-avatar" style="background:#86BC25; width:34px; height:34px; font-size:11px;">OS</div>
                <div style="display:flex; flex-direction:column;">
                  <span style="font-size:12px; font-weight:700; color:var(--text-primary);">Omar Sanchez</span>
                  <span style="font-size:10.5px; color:#86BC25;">TGL Oracle (AIDP, FAW, ODI)</span>
                </div>
              </div>
              <div class="tgl-item-row" onclick="window.solarApp.focusNode('tgl-jorge-aguilera-azure')">
                <div class="dir-card-avatar" style="background:#86BC25; width:34px; height:34px; font-size:11px;">JA</div>
                <div style="display:flex; flex-direction:column;">
                  <span style="font-size:12px; font-weight:700; color:var(--text-primary);">Jorge Aguilera</span>
                  <span style="font-size:10.5px; color:#86BC25;">TGL Microsoft Azure (Fabric & AI)</span>
                </div>
              </div>
              <div class="tgl-item-row" onclick="window.solarApp.focusNode('mgr-data-viz')">
                <div class="dir-card-avatar" style="background:#86BC25; width:34px; height:34px; font-size:11px;">JA</div>
                <div style="display:flex; flex-direction:column;">
                  <span style="font-size:12px; font-weight:700; color:var(--text-primary);">Jorge Aguilera</span>
                  <span style="font-size:10.5px; color:#86BC25;">Manager Data Visualization (Power BI, Looker, Tableau)</span>
                </div>
              </div>
              <div class="tgl-item-row" onclick="window.solarApp.focusNode('lead-erick-chavarria')">
                <div class="dir-card-avatar" style="background:#86BC25; width:34px; height:34px; font-size:11px;">EC</div>
                <div style="display:flex; flex-direction:column;">
                  <span style="font-size:12px; font-weight:700; color:var(--text-primary);">Erick Chavarria</span>
                  <span style="font-size:10.5px; color:#86BC25;">Business Support Lead</span>
                </div>
              </div>
            </div>

            <!-- Line 3: Data Engineering & Analytics -->
            <div class="tgl-mol-card" style="--mol-accent: #0066FF;">
              <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:12px;">
                <span style="font-size:11px; font-weight:800; color:#0066FF; text-transform:uppercase; letter-spacing:0.8px;">Marketing Offering Line</span>
                <span class="tab-badge" style="background:rgba(0,102,255,0.2); color:#0066FF;">MOL: Julio Ramirez</span>
              </div>
              <h3 style="font-family:var(--font-heading); font-size:17px; font-weight:800; color:var(--text-primary); margin-bottom:6px;">Data Engineering & Analytics</h3>
              <p style="font-size:12px; color:var(--text-secondary); line-height:1.5; margin-bottom:14px;">
                Enterprise SQL engineering, Snowflake Data Cloud, Informatica cloud integration, and operate quality.
              </p>

              <div class="drawer-section-title">Growth Tech Leaders (TGLs)</div>
              <div class="tgl-item-row" onclick="window.solarApp.focusNode('tgl-elias-hernandez')">
                <div class="dir-card-avatar" style="background:#0066FF; width:34px; height:34px; font-size:11px;">EH</div>
                <div style="display:flex; flex-direction:column;">
                  <span style="font-size:12px; font-weight:700; color:var(--text-primary);">Elias Hernandez</span>
                  <span style="font-size:10.5px; color:#0066FF;">TGL Snowflake Architecture</span>
                </div>
              </div>
              <div class="tgl-item-row" onclick="window.solarApp.focusNode('tgl-shashi-ranjan')">
                <div class="dir-card-avatar" style="background:#0066FF; width:34px; height:34px; font-size:11px;">SR</div>
                <div style="display:flex; flex-direction:column;">
                  <span style="font-size:12px; font-weight:700; color:var(--text-primary);">Shashi Ranjan</span>
                  <span style="font-size:10.5px; color:#0066FF;">TGL Informatica Cloud Data</span>
                </div>
              </div>
              <div class="tgl-item-row" onclick="window.solarApp.focusNode('mgr-surya-rajendra')">
                <div class="dir-card-avatar" style="background:#0066FF; width:34px; height:34px; font-size:11px;">SR</div>
                <div style="display:flex; flex-direction:column;">
                  <span style="font-size:12px; font-weight:700; color:var(--text-primary);">Surya Rajendra</span>
                  <span style="font-size:10.5px; color:#0066FF;">Manager SQL Initiative</span>
                </div>
              </div>
              <div class="tgl-item-row" onclick="window.solarApp.focusNode('lead-carlos-nakid')">
                <div class="dir-card-avatar" style="background:#0066FF; width:34px; height:34px; font-size:11px;">CN</div>
                <div style="display:flex; flex-direction:column;">
                  <span style="font-size:12px; font-weight:700; color:var(--text-primary);">Carlos Nakid</span>
                  <span style="font-size:10.5px; color:#0066FF;">Growth & Development Operate</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- SECTION 2 (ABAJO): THE 4 STRATEGIC CONTRIBUTION PILLARS -->
        <div style="margin-top: 10px;">
          <div class="section-hero-title">
            <span>🌟</span> The 4 Strategic Contribution Pillars
          </div>
          <div class="section-hero-subtitle">
            Core contribution areas shaping practitioner engagement, professional growth, operations, and cultural community.
          </div>

          <div class="pillars-quad-grid">
            <!-- Pillar 1: Services Team -->
            <div class="pillar-official-card" onclick="window.solarApp.switchView('diagram')">
              <div class="pillar-brand-logo-wrap">
                <img src="logo_services_team.png" alt="Services Team" class="pillar-brand-logo">
              </div>
              <div class="pillar-card-title">Services Team</div>
              <div class="pillar-card-desc">
                Core client delivery, cloud architectures, solution design, technical excellence, and alliance acceleration across ADMX.
              </div>
              <div class="dir-pill-tag" style="background:rgba(0,102,255,0.15); color:#0066FF; font-weight:700;">
                MOLs: Luis, Guillermo, Julio
              </div>
            </div>

            <!-- Pillar 2: Operations -->
            <div class="pillar-official-card" onclick="window.solarApp.switchView('diagram')">
              <div class="pillar-brand-logo-wrap">
                <img src="logo_operations.png" alt="Operations" class="pillar-brand-logo">
              </div>
              <div class="pillar-card-title">Operations</div>
              <div class="pillar-card-desc">
                Business intelligence, delivery metrics, staffing demand & supply management, financial reporting, and operational rigor.
              </div>
              <div class="dir-pill-tag" style="background:rgba(245,158,11,0.15); color:#F59E0B; font-weight:700;">
                Leaders: Marco, Anaid, Alejandra
              </div>
            </div>

            <!-- Pillar 3: People & Experience -->
            <div class="pillar-official-card" onclick="window.solarApp.switchView('diagram')">
              <div class="pillar-brand-logo-wrap">
                <img src="logo_people_experience.png" alt="People & Experience" class="pillar-brand-logo">
              </div>
              <div class="pillar-card-title">People & Experience</div>
              <div class="pillar-card-desc">
                Hybrid model leadership, talent onboarding, community engagement, wellness initiatives, and regional hub culture.
              </div>
              <div class="dir-pill-tag" style="background:rgba(249,115,22,0.15); color:#F97316; font-weight:700;">
                Leader: Maria Ix-chel Cabañas
              </div>
            </div>

            <!-- Pillar 4: Growth & Development -->
            <div class="pillar-official-card" onclick="window.solarApp.switchView('diagram')">
              <div class="pillar-brand-logo-wrap">
                <img src="logo_growth_development.png" alt="Growth & Development" class="pillar-brand-logo">
              </div>
              <div class="pillar-card-title">Growth & Development</div>
              <div class="pillar-card-desc">
                Professional certifications, capability progression, contribution role allocation, and the Knowledge Exchange Intranet (KEI).
              </div>
              <div class="dir-pill-tag" style="background:rgba(139,92,246,0.15); color:#8B5CF6; font-weight:700;">
                Leader: Anahí Jiménez
              </div>
            </div>
          </div>
        </div>

      </div>
    </section>

    <!-- ==========================================
         RIGHT INSPECTION DRAWER (SLIDE-OUT)
         ========================================== -->
    <aside id="node-detail-drawer" class="node-drawer">
      <div class="drawer-header">
        <div class="drawer-header-left">
          <div id="drawer-avatar" class="drawer-avatar">IV</div>
          <div style="display:flex; flex-direction:column;">
            <div id="drawer-name" class="drawer-name">Ivan Velazco</div>
            <div id="drawer-role" class="drawer-role">AI&DATA Offering Lead</div>
          </div>
        </div>
        <button class="drawer-close-btn" onclick="window.solarApp.closeDrawer()">✕</button>
      </div>

      <div class="drawer-body">
        <!-- Quick Actions Row -->
        <div style="display:flex; gap:8px;">
          <button id="drawer-btn-fly" class="dock-btn" style="flex:1; justify-content:center;" onclick="window.solarApp.flyToCurrentDrawerNode()">
            🪐 Fly & Track in 3D
          </button>
          <button id="drawer-btn-copy-email" class="dock-btn" style="justify-content:center;" onclick="window.solarApp.copyCurrentEmail()">
            📋 Copy Email
          </button>
        </div>

        <!-- Properties Grid -->
        <div class="drawer-section-title">Talent Metadata</div>
        <div class="drawer-grid-props">
          <div class="drawer-prop-card">
            <span class="drawer-prop-label">SAP Grade</span>
            <span id="drawer-sap" class="drawer-prop-val">-</span>
          </div>
          <div class="drawer-prop-card">
            <span class="drawer-prop-label">Offering Pillar</span>
            <span id="drawer-pillar" class="drawer-prop-val">-</span>
          </div>
          <div class="drawer-prop-card">
            <span class="drawer-prop-label">Delivery Location</span>
            <span id="drawer-location" class="drawer-prop-val">-</span>
          </div>
          <div class="drawer-prop-card">
            <span class="drawer-prop-label">Evaluator / Leader</span>
            <span id="drawer-evaluator" class="drawer-prop-val">-</span>
          </div>
        </div>

        <!-- Biography / Role Summary -->
        <div class="drawer-section-title">Strategic Profile</div>
        <p id="drawer-bio" style="font-size:12px; color:var(--text-secondary); line-height:1.6;"></p>

        <!-- Responsibilities -->
        <div class="drawer-section-title">Key Contribution Responsibilities</div>
        <ul id="drawer-responsibilities" class="drawer-bullets-list"></ul>

        <!-- Technology Stack & Alliances -->
        <div class="drawer-section-title">Technology Stack & Focus Areas</div>
        <div id="drawer-tech-tags" class="drawer-tags-wrap"></div>
      </div>
    </aside>

    <!-- ==========================================
         MODAL: OFFERING KEY METRICS & ANALYTICS
         ========================================== -->
    <div id="modal-stats" class="modal-overlay" onclick="if(event.target===this) window.solarApp.closeStatsModal()">
      <div class="modal-card">
        <div class="modal-header">
          <div class="modal-title"><span>📊</span> AI & DATA Offering Executive Analytics (PY27)</div>
          <button class="drawer-close-btn" onclick="window.solarApp.closeStatsModal()">✕</button>
        </div>
        <div class="modal-body">
          <div class="dir-metrics-grid" style="margin-bottom:20px;">
            <div class="dir-metric-card" style="--card-accent: #FFB800;">
              <div class="dir-metric-val">254</div>
              <div class="dir-metric-label">Headcount (Main DB)</div>
            </div>
            <div class="dir-metric-card" style="--card-accent: var(--deloitte-green);">
              <div class="dir-metric-val">136</div>
              <div class="dir-metric-label">With Contribution Role (53.5%)</div>
            </div>
            <div class="dir-metric-card" style="--card-accent: #94A3B8;">
              <div class="dir-metric-val">118</div>
              <div class="dir-metric-label">Talent Pool (46.5%)</div>
            </div>
            <div class="dir-metric-card" style="--card-accent: var(--tech-cyan);">
              <div class="dir-metric-val">15</div>
              <div class="dir-metric-label">Open Key Roles</div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- ==========================================
         MODAL: EXCEL DATA SYNC
         ========================================== -->
    <div id="modal-excel" class="modal-overlay" onclick="if(event.target===this) window.solarApp.closeExcelModal()">
      <div class="modal-card">
        <div class="modal-header">
          <div class="modal-title"><span>📁</span> Excel Master Data Source Synchronization</div>
          <button class="drawer-close-btn" onclick="window.solarApp.closeExcelModal()">✕</button>
        </div>
        <div class="modal-body">
          <p style="font-size:13px; color:var(--text-secondary); line-height:1.6; margin-bottom:16px;">
            This interactive intranet application is powered by the authoritative master file 
            <code style="background:rgba(255,255,255,0.1); padding:2px 6px; border-radius:4px;">ADMX_AI&DATA_PY27_Contribution_Roles_MASTER.xlsx</code> 
            cross-referenced with the executive organizational PDF charts.
          </p>
          <div style="display:flex; gap:12px; margin-top:20px;">
            <button class="dock-btn" onclick="window.solarApp.directoryView.exportCSV()">📥 Download Export (.CSV)</button>
            <button class="dock-btn" onclick="window.solarApp.resetToDefaultData()">🔄 Reload Default Dataset</button>
          </div>
        </div>
      </div>
    </div>

  </div> <!-- End #app-root -->

  <!-- Embedded Data Script -->
  <script>
'''

print("Writing HTML scaffold...")
