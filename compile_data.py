import sys
sys.stdout.reconfigure(encoding='utf-8')
import json

print("🚀 Preparing complete KEI Solar System & Interactive Solar Infographic...")

# Load full official hierarchy
with open('full_hierarchy_en.json', 'r', encoding='utf-8') as f:
    solar_nodes = json.load(f)

# Load master clean data
with open('master_clean_data_en.json', 'r', encoding='utf-8') as f:
    master_data = json.load(f)

people = master_data['people']
open_roles = master_data['openRoles']
descriptions = master_data['descriptions']
without_role_people = [p for p in people if p['hasRole'] == 'NO']

print(f"Loaded {len(solar_nodes)} hierarchical nodes, {len(people)} master practitioners.")

# Serialize to JSON strings
solar_nodes_json = json.dumps(solar_nodes, ensure_ascii=False)
all_people_json = json.dumps(people, ensure_ascii=False)
without_role_json = json.dumps(without_role_people, ensure_ascii=False)
open_roles_json = json.dumps(open_roles, ensure_ascii=False)
descriptions_json = json.dumps(descriptions, ensure_ascii=False)

# Write test script to verify data serialization
with open('app_data_compiled.js', 'w', encoding='utf-8') as f:
    f.write(f"window.SOLAR_SYSTEM_DATA = {solar_nodes_json};\n")
    f.write(f"window.MASTER_ALL_PEOPLE = {all_people_json};\n")
    f.write(f"window.MASTER_WITHOUT_ROLE = {without_role_json};\n")
    f.write(f"window.OPEN_ROLES_DATA = {open_roles_json};\n")
    f.write(f"window.ROLE_DESCRIPTIONS = {descriptions_json};\n")

print("Compiled app_data_compiled.js successfully.")
