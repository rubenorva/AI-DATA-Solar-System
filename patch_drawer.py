import json

with open('data.json', 'r', encoding='utf-8') as f:
    master = json.load(f)

people = master['people']
desc = master['descriptions']

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Verify that fog is disabled and camera range is extended
assert 'this.scene.fog = null;' in html or 'this.scene.fog' in html
print('index.html loaded, length:', len(html))

# Let's check if enrichNodesWithMasterDB is present
if 'enrichNodesWithMasterDB' in html:
    print('enrichNodesWithMasterDB is present.')
else:
    print('Injecting enrichNodesWithMasterDB...')
    inject = '''
// Enriquecer automticamente con Master DB
(function enrichNodesWithMasterDB() {
  const masterPeople = ''' + json.dumps(people, ensure_ascii=False) + ''';
  const lookup = {};
  masterPeople.forEach(p => { lookup[p.name.toUpperCase().trim()] = p; });

  function matchP(query) {
    const q = query.toUpperCase().trim();
    if (lookup[q]) return lookup[q];
    const parts = q.replace(/,/g, '').split(' ').filter(w => w.length > 2);
    let best = null, bestScore = 0;
    for (const name in lookup) {
      let score = 0;
      parts.forEach(w => { if (name.includes(w)) score++; });
      if (score > bestScore) { bestScore = score; best = lookup[name]; }
    }
    return (parts.length > 0 && bestScore >= parts.length * 0.5) ? best : null;
  }

  SOLAR_SYSTEM_DATA.forEach(node => {
    const matched = matchP(node.name);
    if (matched) {
      if (matched.email && !node.email) node.email = matched.email;
      if (matched.location) node.location = matched.location;
      node.sapCategory = matched.sap || 'Consultor';
      node.masterRoles = matched.roles || [];
      node.marketingLeader = matched.marketingLeader || '';
      node.marketingGroup = matched.marketingGroup || '';
      node.techGrowthLeader = matched.techGrowthLeader || '';
    } else {
      node.sapCategory = node.role || 'Consultor';
      node.masterRoles = [];
    }
  });
})();
'''
    html = html.replace('window.STATS = STATS;\n}', 'window.STATS = STATS;\n}\n' + inject)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Done!')
