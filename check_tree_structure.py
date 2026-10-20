import json
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('full_hierarchy_en.json', encoding='utf-8') as f:
    h = json.load(f)

print("--- Level 0 (Sun) ---")
for n in h:
    if n['tier'] == 0:
        print(f"Sun: {n['id']} - {n['name']} ({n['role']})")

print("\n--- Level 1 (Planets) ---")
for n in h:
    if n['tier'] == 1:
        print(f"L1: {n['id']} - {n['name']} ({n['role']}) [parent: {n['parentId']}]")

print("\n--- Level 2 (TGLs / Managers) ---")
for n in h:
    if n['tier'] == 2:
        print(f"L2: {n['id']} - {n['name']} ({n['role']}) [parent: {n['parentId']}]")
