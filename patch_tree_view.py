import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Implement Horizontal Tree View Class
horizontal_tree_class_js = '''
// ==========================================
// VIEW: ORGANIGRAMA HORIZONTAL INTERACTIVO
// ==========================================
class HorizontalTreeView {
  constructor(containerId) {
    this.container = document.getElementById(containerId);
    this.svg = d3.select("#horizontal-tree-svg");
    this.g = null;
    this.zoom = null;
    this.root = null;
    this.treeLayout = null;
    this.isInitialized = false;
  }

  init() {
    if (this.isInitialized) return;
    this.isInitialized = true;

    const width = window.innerWidth;
    const height = window.innerHeight;

    this.g = this.svg.append("g").attr("class", "tree-main-group");

    this.zoom = d3.zoom()
      .scaleExtent([0.15, 3.5])
      .on("zoom", (event) => {
        this.g.attr("transform", event.transform);
      });

    this.svg.call(this.zoom);

    // Build hierarchy data from SOLAR_SYSTEM_DATA
    this.buildHierarchy();
    this.render();
    this.zoomFit();
  }

  buildHierarchy() {
    // Group children by parentId
    const nodeMap = {};
    const rootNode = SOLAR_SYSTEM_DATA.find(n => n.tier === 0) || SOLAR_SYSTEM_DATA[0];

    const hierarchyData = {
      id: rootNode.id,
      name: rootNode.name,
      role: rootNode.role,
      acronym: rootNode.acronym,
      color: rootNode.color,
      tier: rootNode.tier,
      nodeData: rootNode,
      children: []
    };

    nodeMap[rootNode.id] = hierarchyData;

    // Add children recursively
    const addChildren = (parentItem, parentObj) => {
      const children = SOLAR_SYSTEM_DATA.filter(n => n.parentId === parentItem.id && n.tier !== "comet" && n.tier !== "asteroid");
      children.forEach(child => {
        const childObj = {
          id: child.id,
          name: child.name,
          role: child.role,
          acronym: child.acronym,
          color: child.color,
          tier: child.tier,
          nodeData: child,
          children: []
        };
        parentObj.children.push(childObj);
        addChildren(child, childObj);
      });
    };

    addChildren(rootNode, hierarchyData);

    this.root = d3.hierarchy(hierarchyData);
  }

  render() {
    const width = window.innerWidth;
    const height = window.innerHeight;

    // Node separation and horizontal tree layout
    this.treeLayout = d3.tree()
      .nodeSize([54, 280])
      .separation((a, b) => (a.parent === b.parent ? 1.2 : 1.8));

    this.treeLayout(this.root);

    // Clear previous
    this.g.selectAll("*").remove();

    // Links (Curvas Bezier horizontales suaves)
    this.g.selectAll(".tree-link")
      .data(this.root.links())
      .enter()
      .append("path")
      .attr("class", "tree-link")
      .attr("fill", "none")
      .attr("stroke", d => d.target.data.color || "#00F0FF")
      .attr("stroke-width", d => Math.max(1.5, 4 - d.target.depth * 0.8))
      .attr("stroke-opacity", 0.65)
      .attr("d", d3.linkHorizontal()
        .x(d => d.y)
        .y(d => d.x)
      );

    // Nodes (Grupos G)
    const nodes = this.g.selectAll(".tree-node-group")
      .data(this.root.descendants())
      .enter()
      .append("g")
      .attr("class", "tree-node-group")
      .attr("transform", d => `translate(${d.y}, ${d.x})`)
      .style("cursor", "pointer")
      .on("click", (event, d) => {
        event.stopPropagation();
        if (window.solarApp && d.data.nodeData) {
          window.solarApp.openDrawer(d.data.nodeData);
        }
      });

    // Pill Card Background
    nodes.append("rect")
      .attr("x", -12)
      .attr("y", -24)
      .attr("width", 250)
      .attr("height", 48)
      .attr("rx", 10)
      .attr("fill", "rgba(11, 20, 44, 0.88)")
      .attr("stroke", d => d.data.color || "#38bdf8")
      .attr("stroke-width", 1.8)
      .attr("filter", "drop-shadow(0 4px 12px rgba(0,0,0,0.6))");

    // Avatar Circle Badge
    nodes.append("circle")
      .attr("cx", 14)
      .attr("cy", 0)
      .attr("r", 15)
      .attr("fill", d => d.data.color || "#00F0FF")
      .attr("stroke", "#ffffff")
      .attr("stroke-width", 1.5);

    // Acronym text
    nodes.append("text")
      .attr("x", 14)
      .attr("y", 4.5)
      .attr("text-anchor", "middle")
      .attr("fill", "#000000")
      .attr("font-family", "'Space Grotesk', monospace")
      .attr("font-weight", "800")
      .attr("font-size", "10px")
      .text(d => d.data.acronym || "RO");

    // Name Text
    nodes.append("text")
      .attr("x", 38)
      .attr("y", -5)
      .attr("fill", "#ffffff")
      .attr("font-family", "'Plus Jakarta Sans', sans-serif")
      .attr("font-weight", "700")
      .attr("font-size", "12px")
      .text(d => {
        const name = d.data.name || "";
        return name.length > 22 ? name.substring(0, 20) + "..." : name;
      });

    // Role Subtitle Text
    nodes.append("text")
      .attr("x", 38)
      .attr("y", 12)
      .attr("fill", "#94a3b8")
      .attr("font-family", "'Plus Jakarta Sans', sans-serif")
      .attr("font-weight", "500")
      .attr("font-size", "10px")
      .text(d => {
        const role = d.data.role || "";
        return role.length > 26 ? role.substring(0, 24) + "..." : role;
      });
  }

  zoomFit() {
    if (!this.svg || !this.g) return;
    const width = window.innerWidth;
    const height = window.innerHeight;
    this.svg.transition().duration(750).call(
      this.zoom.transform,
      d3.zoomIdentity.translate(120, height / 2).scale(0.85)
    );
  }

  expandAll() {
    const expand = (d) => {
      if (d._children) {
        d.children = d._children;
        d._children = null;
      }
      if (d.children) d.children.forEach(expand);
    };
    if (this.root) expand(this.root);
    this.render();
  }

  collapseAll() {
    const collapse = (d) => {
      if (d.children && d.depth > 1) {
        d._children = d.children;
        d.children = null;
      }
      if (d.children) d.children.forEach(collapse);
    };
    if (this.root) collapse(this.root);
    this.render();
  }
}
'''

# Check if HorizontalTreeView already in html
if 'class HorizontalTreeView' not in html:
    html = html.replace('class TalentDirectory', horizontal_tree_class_js + '\n\nclass TalentDirectory')
    print("HorizontalTreeView class injected!")

# Update SolarApp switchView method to support horizontal-tree
switch_patch = '''    // Update Container Visibilities
    const views = {
      "solar-3d": document.getElementById("view-solar-3d"),
      "horizontal-tree": document.getElementById("view-horizontal-tree"),
      "radar-2d": document.getElementById("view-radar-2d"),
      "constellation": document.getElementById("view-constellation"),
      "directory": document.getElementById("view-directory")
    };

    Object.keys(views).forEach(key => {
      if (views[key]) {
        views[key].style.display = (key === viewMode) ? "block" : "none";
      }
    });

    if (viewMode === "horizontal-tree") {
      if (!this.horizontalTree) {
        this.horizontalTree = new HorizontalTreeView("horizontal-tree-container");
      }
      this.horizontalTree.init();
    }
'''

# Find switchView definition
pos_sw = html.find('switchView(viewMode) {')
if pos_sw != -1:
    pos_views_dict = html.find('const views = {', pos_sw)
    pos_views_end = html.find('if (this.directoryView && viewMode === "directory")', pos_sw)
    if pos_views_dict != -1 and pos_views_end != -1:
        html = html[:pos_views_dict] + switch_patch + html[pos_views_end:]
        print("switchView updated for horizontal-tree!")

# Add helper methods to SolarApp for Tree controls
tree_helpers_js = '''
  treeViewZoomFit() {
    if (this.horizontalTree) this.horizontalTree.zoomFit();
  }

  treeViewExpandAll() {
    if (this.horizontalTree) this.horizontalTree.expandAll();
  }

  treeViewCollapseAll() {
    if (this.horizontalTree) this.horizontalTree.collapseAll();
  }
'''

if 'treeViewZoomFit()' not in html:
    html = html.replace('openExcelModal() {', tree_helpers_js + '\n  openExcelModal() {')
    print("Tree helpers added to SolarApp!")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Horizontal Tree View successfully wired up!")
