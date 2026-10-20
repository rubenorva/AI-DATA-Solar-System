import json
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('full_hierarchy_en.json', encoding='utf-8') as f:
    nodes = json.load(f)

for n in nodes:
    if n.get('parentId') in ['enabler-marco-pina', 'enabler-ixchel-cabanas', 'enabler-anahi-jimenez', 'enabler-anaid-garcia', 'enabler-alejandra-pina']:
        print(f"Child of {n['parentId']}: {n['name']} ({n['role']})")
