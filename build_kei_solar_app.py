import sys
sys.stdout.reconfigure(encoding='utf-8')
import openpyxl
import json
import re
import os

print("🚀 Starting KEI Solar System App Generator...")

# 1. Load Data from Excel Files
excel_path = 'ADMX_AI&DATA_PY27_Contribution_Roles_MASTER.xlsx'
wb = openpyxl.load_workbook(excel_path, data_only=True)
sheet_main = wb['Main DB']

def clean_str(val):
    if val is None:
        return ''
    s = str(val).strip()
    # Normalize accented corruptions
    s = s.replace('Hernndez', 'Hernandez').replace('Martnez', 'Martinez')
    s = s.replace('Ramrez', 'Ramirez').replace('Snchez', 'Sanchez')
    s = s.replace('Muoz', 'Munoz').replace('Pia', 'Pina')
    s = s.replace('Vzquez', 'Vazquez').replace('Garca', 'Garcia')
    s = s.replace('Jimnez', 'Jimenez').replace('Cabaas', 'Cabanas')
    s = s.replace('Pea', 'Pena').replace('Aragn', 'Aragon')
    s = s.replace('Lpez', 'Lopez').replace('Gmez', 'Gomez')
    s = s.replace('Prez', 'Perez').replace('Rodrguez', 'Rodriguez')
    return s

def format_title_name(raw_name):
    clean = clean_str(raw_name)
    if not clean:
        return ''
    # Convert ALL-CAPS or mixed to Title Case cleanly
    words = clean.split()
    formatted = []
    for w in words:
        if w.upper() in ['DE', 'DEL', 'LA', 'LAS', 'LOS', 'Y', 'E']:
            formatted.append(w.lower())
        elif len(w) <= 2 and w.isupper():
            formatted.append(w)
        else:
            formatted.append(w.capitalize())
    return " ".join(formatted)

def translate_sap(sap_raw):
    s = clean_str(sap_raw).upper()
    if 'ANALISTA' in s:
        return 'Business Analyst'
    if 'SNR' in s or 'SENIOR' in s:
        return 'Senior Consultant'
    if 'CONSULTOR' in s:
        return 'Consultant'
    if 'GERENTE' in s or 'MANAGER' in s:
        return 'Manager'
    if 'TRAINEE' in s:
        return 'Analyst Trainee'
    if 'DIRECTOR' in s or 'SOCIO' in s or 'PARTNER' in s:
        return 'Partner'
    return s.title() if s else 'Consultant'

def translate_location(loc_raw):
    l = clean_str(loc_raw).upper()
    if 'QUERETARO' in l or 'QRO' in l:
        return 'Queretaro, MX'
    if 'CDMX' in l or 'MEXICO' in l or 'CIUDAD' in l:
        return 'Mexico City, MX'
    if 'JALISCO' in l or 'GUADALAJARA' in l or 'GDL' in l:
        return 'Guadalajara, MX'
    if 'MONTERREY' in l or 'MTY' in l or 'NUEVO LEON' in l:
        return 'Monterrey, MX'
    return l.title() if l else 'Mexico'

# Extract Practitioners
people = []
for r in range(7, sheet_main.max_row + 1):
    raw_name = sheet_main.cell(r, 2).value
    if not raw_name or str(raw_name).strip() == '':
        continue
    
    status = clean_str(sheet_main.cell(r, 1).value or 'Active')
    has_role = clean_str(sheet_main.cell(r, 3).value or 'NO').upper() == 'YES'
    sap_orig = clean_str(sheet_main.cell(r, 5).value or 'Consultant')
    sap_eng = translate_sap(sap_orig)
    mol = clean_str(sheet_main.cell(r, 7).value)
    mol_group = clean_str(sheet_main.cell(r, 8).value)
    tgl = clean_str(sheet_main.cell(r, 9).value)
    talent_group = clean_str(sheet_main.cell(r, 10).value)
    email = clean_str(sheet_main.cell(r, 12).value)
    location = translate_location(sheet_main.cell(r, 13).value)
    
    # Extract up to 3 contribution roles
    roles = []
    # Role 1
    r1_name = clean_str(sheet_main.cell(r, 18).value)
    if r1_name:
        roles.append({
            'name': r1_name,
            'status': clean_str(sheet_main.cell(r, 15).value or 'Active'),
            'category': clean_str(sheet_main.cell(r, 19).value or 'General'),
            'type': clean_str(sheet_main.cell(r, 20).value or 'Offering'),
            'evaluator': clean_str(sheet_main.cell(r, 22).value)
        })
    # Role 2
    r2_name = clean_str(sheet_main.cell(r, 29).value)
    if r2_name:
        roles.append({
            'name': r2_name,
            'status': clean_str(sheet_main.cell(r, 26).value or 'Active'),
            'category': clean_str(sheet_main.cell(r, 30).value or 'General'),
            'type': clean_str(sheet_main.cell(r, 31).value or 'Offering'),
            'evaluator': clean_str(sheet_main.cell(r, 33).value)
        })
    # Role 3
    r3_name = clean_str(sheet_main.cell(r, 40).value)
    if r3_name:
        roles.append({
            'name': r3_name,
            'status': clean_str(sheet_main.cell(r, 37).value or 'Active'),
            'category': clean_str(sheet_main.cell(r, 41).value or 'General'),
            'type': clean_str(sheet_main.cell(r, 42).value or 'Offering'),
            'evaluator': clean_str(sheet_main.cell(r, 44).value)
        })

    primary_role = roles[0]['name'] if roles else ('Offering Practitioner' if has_role else 'Available in Talent Pool')
    primary_evaluator = roles[0]['evaluator'] if roles else ''

    people.append({
        'id': f"practitioner-{len(people)+1}",
        'name': format_title_name(raw_name),
        'rawName': raw_name,
        'status': status,
        'hasRole': 'YES' if has_role else 'NO',
        'sap': sap_eng,
        'sapOrig': sap_orig,
        'mol': mol,
        'molGroup': mol_group or 'Strategic Enablers',
        'tgl': tgl,
        'talentGroup': talent_group,
        'email': email.lower() if email else '',
        'location': location,
        'primaryRole': primary_role,
        'evaluator': primary_evaluator,
        'roles': roles
    })

print(f"✅ Loaded {len(people)} practitioners. With role: {sum(1 for p in people if p['hasRole']=='YES')}, Pool: {sum(1 for p in people if p['hasRole']=='NO')}")

# Extract Open Roles
sheet_open = wb['Open roles']
open_roles = []
for r in range(2, sheet_open.max_row + 1):
    role_name = clean_str(sheet_open.cell(r, 1).value)
    if not role_name:
        continue
    evaluator = clean_str(sheet_open.cell(r, 2).value or 'TBD / Offering Lead')
    vacancies = sheet_open.cell(r, 3).value or 1
    status = clean_str(sheet_open.cell(r, 4).value or 'Open')
    comments = clean_str(sheet_open.cell(r, 5).value or '')
    open_roles.append({
        'id': f"open-role-{len(open_roles)+1}",
        'role': role_name,
        'evaluator': evaluator,
        'vacancies': vacancies,
        'status': status,
        'comments': comments
    })

print(f"✅ Loaded {len(open_roles)} open role positions.")

# Extract Role Descriptions
wb_desc = openpyxl.load_workbook('PY27 Contribution Role Group Descriptions.xlsx', data_only=True)
sheet_desc = wb_desc.active
descriptions = {}
for r in range(2, sheet_desc.max_row + 1):
    grp = clean_str(sheet_desc.cell(r, 1).value)
    desc = clean_str(sheet_desc.cell(r, 2).value)
    if grp and desc:
        descriptions[grp] = desc

print(f"✅ Loaded {len(descriptions)} role group descriptions.")

# Write intermediate clean JSON
master_clean_export = {
    'people': people,
    'openRoles': open_roles,
    'descriptions': descriptions
}
with open('master_clean_data_en.json', 'w', encoding='utf-8') as f:
    json.dump(master_clean_export, f, indent=2, ensure_ascii=False)

print("✅ Saved master_clean_data_en.json.")
