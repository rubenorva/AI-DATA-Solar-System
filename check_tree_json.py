import json
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('full_hierarchy_en.json', encoding='utf-8') as f:
    nodes = json.load(f)

node_map = {}
for n in nodes:
    node_map[n['id']] = dict(n)
    node_map[n['id']]['children'] = []

root = None
for n in nodes:
    pid = n.get('parentId')
    if not pid:
        root = node_map[n['id']]
    elif pid in node_map:
        node_map[pid]['children'].append(node_map[n['id']])
    else:
        print('Missing parent:', pid, 'for node', n['id'])

print('Root:', root['name'])
print('Direct children of Root (Level 1):')
for c in root['children']:
    print(f" - {c['name']} ({c['role']}) | sub-children: {len(c['children'])}")
