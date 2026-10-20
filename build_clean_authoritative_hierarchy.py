import sys
sys.stdout.reconfigure(encoding='utf-8')
import json
import openpyxl

print("Rebuilding authoritative hierarchy matching Visio PDF and Excel...")

# Load Excel to get exact person details (email, SAP, location, evaluator)
wb = openpyxl.load_workbook('ADMX_AI&DATA_PY27_Contribution_Roles_MASTER.xlsx', data_only=True)
ws_main = wb['Main DB']

person_db = {}
for r in range(7, ws_main.max_row + 1):
    name = ws_main.cell(row=r, column=2).value
    if not name:
        continue
    name_clean = str(name).strip()
    status = ws_main.cell(row=r, column=1).value
    has_role = ws_main.cell(row=r, column=3).value
    sap = ws_main.cell(row=r, column=5).value
    mol = ws_main.cell(row=r, column=7).value
    mol_group = ws_main.cell(row=r, column=8).value
    tgl = ws_main.cell(row=r, column=9).value
    talent_group = ws_main.cell(row=r, column=10).value
    email = ws_main.cell(row=r, column=12).value
    location = ws_main.cell(row=r, column=13).value
    primary_role = ws_main.cell(row=r, column=18).value
    evaluator = ws_main.cell(row=r, column=22).value

    # Normalize name key for lookup
    key = name_clean.lower()
    person_db[key] = {
        "rawName": name_clean,
        "status": str(status or "Active").strip(),
        "hasRole": str(has_role or "NO").strip(),
        "sap": str(sap or "Consultant").strip(),
        "mol": str(mol or "").strip(),
        "molGroup": str(mol_group or "").strip(),
        "tgl": str(tgl or "").strip(),
        "talentGroup": str(talent_group or "").strip(),
        "email": str(email or "").strip(),
        "location": str(location or "ADMX Delivery Center").strip(),
        "primaryRole": str(primary_role or "").strip(),
        "evaluator": str(evaluator or "").strip()
    }

def find_person(name_query):
    q = name_query.lower().strip()
    # Direct match
    if q in person_db:
        return person_db[q]
    # Token matching
    q_tokens = set(q.replace(',', '').split())
    best_match = None
    best_overlap = 0
    for k, v in person_db.items():
        k_tokens = set(k.replace(',', '').split())
        overlap = len(q_tokens.intersection(k_tokens))
        if overlap > best_overlap:
            best_overlap = overlap
            best_match = v
    if best_overlap >= 2:
        return best_match
    return None

# Build the exact authoritative nodes list
hierarchy_nodes = []

def add_node(id, name, role, parent_id, tier, pillar_id, pillar_name, color, size, orbit_r, orbit_s, lookup_name=None):
    p = find_person(lookup_name or name)
    sap = p["sap"] if p else ("Partner / Offering Lead" if tier == 0 else ("Director / MOL" if tier == 1 else "Manager / Lead"))
    email = p["email"] if p else f"{id.replace('-', '')}@deloitte.com"
    location = p["location"] if p else "Mexico City, MX"
    evaluator = p["evaluator"] if p else "Ivan Velazco"

    acronym = "".join([w[0] for w in name.split()[:2]]).upper()

    node = {
        "id": id,
        "name": name,
        "role": role,
        "acronym": acronym,
        "tier": tier,
        "parentId": parent_id,
        "pillarId": pillar_id,
        "pillarName": pillar_name,
        "color": color,
        "size": size,
        "orbitRadius": orbit_r,
        "orbitSpeed": orbit_s,
        "sap": sap,
        "email": email,
        "location": location,
        "evaluator": evaluator,
        "hasRole": "YES",
        "tech": [pillar_name, role, sap],
        "bio": f"{name} serves as {role} within the {pillar_name} practice at Deloitte ADMX.",
        "responsibilities": [
            f"Leadership and strategic execution of {role} initiatives",
            "Mentoring and technical coaching for practice practitioners",
            "Aligning deliverables with Deloitte Global and US quality standards"
        ]
    }
    hierarchy_nodes.append(node)
    return node

# ==========================================
# LEVEL 0: SUN
# ==========================================
add_node("ivan-velazco", "Ivan Velazco", "AI&Data Offering Lead", None, 0, "sun", "Offering Leadership", "#FFB800", 24, 0, 0, "VELAZCO CASTILLO RODOLFO IVAN")

# ==========================================
# LEVEL 1: THE 3 MOLS (GIANT PLANETS)
# ==========================================
add_node("mol-luis-martinez", "Luis Martinez", "MOL AI & Insights", "ivan-velazco", 1, "ai-insights", "AI & Insights", "#00F0FF", 16, 95, 0.009, "MARTINEZ ESPINOSA LUIS EDUARDO")
add_node("mol-guillermo-hernandez", "Guillermo Hernandez", "MOL Data Operations", "ivan-velazco", 1, "data-ops", "Data Operations", "#86BC25", 15, 140, 0.0075, "HERNANDEZ ORTEGA GUILLERMO")
add_node("mol-julio-ramirez", "Julio Ramirez", "MOL Data Engineering & Analytics", "ivan-velazco", 1, "data-eng", "Data Engineering & Analytics", "#0066FF", 15, 185, 0.006, "RAMIREZ VEGA JULIO EDUARDO")

# ==========================================
# LEVEL 1: STRATEGY ENABLERS LEADERS (PLANETS)
# ==========================================
add_node("enabler-marco-pina", "Marco Piña", "Business Data Leader", "ivan-velazco", 1, "strategic-enablers", "Business Data", "#F59E0B", 9.5, 230, 0.0048, "PIÑA BERNAL MARCO ANTONIO")
add_node("enabler-anaid-garcia", "Anaid Garcia", "Demand & Supply Leader", "ivan-velazco", 1, "strategic-enablers", "Demand & Supply", "#10B981", 9.5, 270, 0.0042, "GARCIA HURTADO ANAID JIMENA")
add_node("enabler-alejandra-pina", "Alejandra Piña", "Integration & Connection Leader", "ivan-velazco", 1, "strategic-enablers", "Integration & Connection", "#EC4899", 9.5, 310, 0.0036, "PIÑA MORALES ROSARIO ALEJANDRA")
add_node("enabler-anahi-jimenez", "Anahí Jiménez", "Capability & Skill Leader", "ivan-velazco", 1, "strategic-enablers", "Capability & Skill", "#8B5CF6", 9.5, 350, 0.0031, "JIMENEZ ZENDEJAS ANAHI")
add_node("enabler-ixchel-cabanas", "Maria Ix-chel Cabañas", "People Experience Leader", "ivan-velazco", 1, "strategic-enablers", "People Experience", "#F97316", 9.5, 390, 0.0026, "CABAÑAS ALBARRAN MARIA IXCHEL")

# ==========================================
# LEVEL 2 & 3: UNDER LUIS MARTINEZ (MOL AI & INSIGHTS)
# ==========================================
# 1. AWS Line
add_node("tgl-ricardo-haro", "Ricardo Haro", "Tech Growth Leader AWS", "mol-luis-martinez", 2, "ai-insights", "AI & Insights", "#00F0FF", 6.5, 28, 0.022, "RAMIREZ HARO RICARDO")
add_node("kl-tanushree-dutta", "Tanushree Dutta", "KL - AWS", "tgl-ricardo-haro", 3, "ai-insights", "AI & Insights", "#00F0FF", 4.0, 16, 0.035, "DUTTA TANUSHREE")
add_node("kc-sameer-batra", "Sameer Batra", "Knowledge Coordinator - AWS", "kl-tanushree-dutta", 4, "ai-insights", "AI & Insights", "#00F0FF", 3.0, 12, 0.045, "BATRA SAMEER")
add_node("tc-evian-inclan", "Evian Jose Alexis Inclan Laureano", "Talent Coordinator - AWS", "tgl-ricardo-haro", 3, "ai-insights", "AI & Insights", "#00F0FF", 3.5, 22, 0.03, "INCLAN LAUREANO EVIAN JOSE ALEXIS")

# 2. Databricks Line
add_node("tgl-somnath-deshmukh", "Somnath Deshmukh", "Tech Growth Leader Databricks", "mol-luis-martinez", 2, "ai-insights", "AI & Insights", "#00F0FF", 6.5, 40, 0.018, "DESHMUKH SOMNATH")
add_node("kl-shriram-balaji", "Shriram Balaji Govindasamy", "KL - Databricks", "tgl-somnath-deshmukh", 3, "ai-insights", "AI & Insights", "#00F0FF", 4.0, 16, 0.035, "GOVINDASAMY RAJAGOPALAN SHRIRAM BALAJI")
add_node("tc-himanshu-kumar", "Himanshu Kumar", "Talent Coordinator - Databricks", "tgl-somnath-deshmukh", 3, "ai-insights", "AI & Insights", "#00F0FF", 3.5, 22, 0.03, "HIMANSHU KUMAR")
add_node("pc-martin-martinez", "Martin Rodrigo Martinez Rodriguez", "Projects Coordinator - Databricks", "tgl-somnath-deshmukh", 3, "ai-insights", "AI & Insights", "#00F0FF", 3.5, 28, 0.025, "MARTINEZ RODRIGUEZ MARTIN RODRIGO")

# 3. GCP Line
add_node("tgl-edgardo-martinez", "Edgardo Martinez", "Tech Growth Leader GCP", "mol-luis-martinez", 2, "ai-insights", "AI & Insights", "#00F0FF", 6.5, 52, 0.015, "MARTINEZ LUNA EDGARDO")
add_node("kl-nishank-pareek", "Nishank Pareek", "KL - GCP", "tgl-edgardo-martinez", 3, "ai-insights", "AI & Insights", "#00F0FF", 4.0, 16, 0.035, "PAREEK NISHANK")
add_node("kc-david-reyes-gcp", "David Emmanuel Reyes Nuñez", "Knowledge Coordinator - GCP", "kl-nishank-pareek", 4, "ai-insights", "AI & Insights", "#00F0FF", 3.0, 12, 0.045, "REYES NUÑEZ DAVID EMMANUEL")
add_node("pc-sergio-moreno", "Sergio Arturo Moreno Almirudis", "Projects Coordinator - GCP", "tgl-edgardo-martinez", 3, "ai-insights", "AI & Insights", "#00F0FF", 3.5, 22, 0.03, "MORENO ALMIRUDIS SERGIO ARTURO")
add_node("tc-raul-villarreal", "Raul Alonso Villarreal Rangel", "Talent Coordinator - GCP", "tgl-edgardo-martinez", 3, "ai-insights", "AI & Insights", "#00F0FF", 3.5, 28, 0.025, "VILLARREAL RANGEL RAUL ALONSO")

# 4. AI-CAI Manager Line
add_node("mgr-daniel-grimaldo", "Jose Daniel Grimaldo Garcia", "Manager - AI / CAI", "mol-luis-martinez", 2, "ai-insights", "AI & Insights", "#00F0FF", 6.5, 64, 0.012, "GRIMALDO GARCIA JOSE DANIEL")
add_node("kl-hector-duran", "Hector Duran Lopez Velarde", "KL - Agentic AI", "mgr-daniel-grimaldo", 3, "ai-insights", "AI & Insights", "#00F0FF", 4.0, 16, 0.035, "DURAN LOPEZ VELARDE HECTOR")
add_node("kc-david-reyes-ai", "David Reyes Nuñez", "Knowledge Coordinator - AI", "kl-hector-duran", 4, "ai-insights", "AI & Insights", "#00F0FF", 3.0, 12, 0.045, "REYES NUÑEZ DAVID")
add_node("kc-juan-garcia", "Juan Pablo Garcia Rosales", "Knowledge Coordinator - CAI Tech", "kl-hector-duran", 4, "ai-insights", "AI & Insights", "#00F0FF", 3.0, 18, 0.04, "GARCIA ROSALES JUAN PABLO")

add_node("kl-eleazar-martinez", "Eleazar Martinez Martinez", "KL - PAI/CAI", "mgr-daniel-grimaldo", 3, "ai-insights", "AI & Insights", "#00F0FF", 4.0, 24, 0.03, "MARTINEZ MARTINEZ ELEAZAR")
add_node("kc-brandon-cancino", "Brandon Urian Cancino Meyer", "Knowledge Coordinator - CAI Design", "kl-eleazar-martinez", 4, "ai-insights", "AI & Insights", "#00F0FF", 3.0, 12, 0.045, "CANCINO MEYER BRANDON URIAN")
add_node("kc-laura-garcia-nvidia", "Laura Patricia Garcia Tiscareño", "Knowledge Coordinator - NVIDIA Partnership", "kl-eleazar-martinez", 4, "ai-insights", "AI & Insights", "#00F0FF", 3.0, 18, 0.04, "GARCIA TISCAREÑO LAURA PATRICIA")

add_node("kl-felipe-gutierrez", "Felipe de Jesus Gutierrez de Anda", "KL - Deloitte AI Tools", "mgr-daniel-grimaldo", 3, "ai-insights", "AI & Insights", "#00F0FF", 3.8, 32, 0.025, "GUTIERREZ DE ANDA FELIPE DE JESUS")
add_node("kl-kamlesh-gupta", "Kamlesh Gupta", "KL - Cloud Analytics Python", "mgr-daniel-grimaldo", 3, "ai-insights", "AI & Insights", "#00F0FF", 3.8, 40, 0.02, "GUPTA KAMLESH")

# ==========================================
# LEVEL 2 & 3: UNDER GUILLERMO HERNANDEZ (MOL DATA OPS)
# ==========================================
# 1. Oracle Line
add_node("tgl-omar-sanchez", "Omar Sanchez Alfaro", "Tech Growth Leader - Oracle", "mol-guillermo-hernandez", 2, "data-ops", "Data Operations", "#86BC25", 6.5, 28, 0.022, "SANCHEZ ALFARO OMAR")
add_node("kl-fernando-anaya", "Fernando Anaya Villalvazo", "KL - Oracle AIDP", "tgl-omar-sanchez", 3, "data-ops", "Data Operations", "#86BC25", 4.0, 16, 0.035, "ANAYA VILLALVAZO FERNANDO")
add_node("kl-victor-diez", "Victor Manuel Hernandez Diez Canseco", "KL - Oracle FAW", "tgl-omar-sanchez", 3, "data-ops", "Data Operations", "#86BC25", 4.0, 22, 0.03, "HERNANDEZ DIEZ CANSECO VICTOR MANUEL")
add_node("kl-saadid-rubio", "Saadid Ali Martin Rubio Placeres", "KL - Oracle ODI", "tgl-omar-sanchez", 3, "data-ops", "Data Operations", "#86BC25", 4.0, 28, 0.025, "RUBIO PLACERES SAADID ALI MARTIN")
add_node("pc-frida-martinez", "Frida Martinez Flores", "Projects Coordinator - Oracle", "tgl-omar-sanchez", 3, "data-ops", "Data Operations", "#86BC25", 3.5, 34, 0.022, "MARTINEZ FLORES FRIDA")
add_node("tc-erick-barragan", "Erick Barragan Gamboa", "Talent Coordinator - Oracle", "tgl-omar-sanchez", 3, "data-ops", "Data Operations", "#86BC25", 3.5, 40, 0.018, "BARRAGAN GAMBOA ERICK")

# 2. Azure Line
add_node("tgl-jorge-aguilera-azure", "Jorge Luis Aguilera Torregrosa", "Tech Growth Leader - Azure", "mol-guillermo-hernandez", 2, "data-ops", "Data Operations", "#86BC25", 6.5, 42, 0.018, "AGUILERA TORREGROSA JORGE LUIS")
add_node("kl-adrian-avila", "Adrian Avila Olmos", "KL - Azure Data Engineering", "tgl-jorge-aguilera-azure", 3, "data-ops", "Data Operations", "#86BC25", 4.0, 16, 0.035, "AVILA OLMOS ADRIAN")
add_node("kl-carlos-godinez", "Carlos Benjamin Godinez Banuelos", "KL - Azure AI", "tgl-jorge-aguilera-azure", 3, "data-ops", "Data Operations", "#86BC25", 4.0, 22, 0.03, "GODINEZ BANUELOS, CARLOS BENJAMIN")
add_node("pc-daira-vergara", "Daira Yunuen Vergara Celis", "Projects Coordinator - Azure", "tgl-jorge-aguilera-azure", 3, "data-ops", "Data Operations", "#86BC25", 3.5, 28, 0.025, "VERGARA CELIS DAIRA YUNUEN")
add_node("tc-tamara-hernandez", "Tamara Hernandez Alvarado", "Talent Coordinator - Azure", "tgl-jorge-aguilera-azure", 3, "data-ops", "Data Operations", "#86BC25", 3.5, 34, 0.02, "HERNANDEZ ALVARADO TAMARA")

# 3. Data Viz Manager Line
add_node("mgr-data-viz", "Jorge Luis Aguilera Torregrosa", "Data Viz Manager", "mol-guillermo-hernandez", 2, "data-ops", "Data Operations", "#86BC25", 6.5, 56, 0.014, "AGUILERA TORREGROSA JORGE LUIS")
add_node("kl-alfredo-guerrero", "Alfredo Guerrero Gomez", "KL - Fabric AI Analytics & Consumption", "mgr-data-viz", 3, "data-ops", "Data Operations", "#86BC25", 4.0, 16, 0.035, "GUERRERO GOMEZ ALFREDO")
add_node("kc-patricio-solorio", "Patricio Solorio Cabrera", "Knowledge Coordinator - Power BI", "kl-alfredo-guerrero", 4, "data-ops", "Data Operations", "#86BC25", 3.0, 12, 0.045, "SOLORIO CABRERA PATRICIO")

add_node("kl-daniela-carreon", "Daniela Carreon Roiz", "KL - Looker Data Studio", "mgr-data-viz", 3, "data-ops", "Data Operations", "#86BC25", 4.0, 24, 0.03, "CARREON ROIZ DANIELA")
add_node("kc-abigail-perrusquia", "Abigail Perrusquia Ledesma", "Knowledge Coordinator - Data Studio", "kl-daniela-carreon", 4, "data-ops", "Data Operations", "#86BC25", 3.0, 12, 0.045, "PERRUSQUIA LEDESMA ABIGAIL")

add_node("kl-gabriel-castellanos", "Gabriel Castellanos Morales", "KL - Tableau", "mgr-data-viz", 3, "data-ops", "Data Operations", "#86BC25", 4.0, 32, 0.025, "CASTELLANOS MORALES GABRIEL")
add_node("kc-carlos-posada", "Carlos Tomas Posada Bolio", "Knowledge Coordinator - Tableau", "kl-gabriel-castellanos", 4, "data-ops", "Data Operations", "#86BC25", 3.0, 12, 0.045, "POSADA BOLIO CARLOS TOMAS")

# 4. Business Support Line
add_node("lead-erick-chavarria", "Erick Gerardo Chavarria Gonzalez", "Business Support Lead", "mol-guillermo-hernandez", 2, "data-ops", "Data Operations", "#86BC25", 6.0, 68, 0.011, "CHAVARRIA GONZALEZ ERICK GERARDO")
add_node("champ-laura-garcia-biz", "Laura Patricia Garcia Tiscareño", "Business Support Champion", "lead-erick-chavarria", 3, "data-ops", "Data Operations", "#86BC25", 3.8, 16, 0.035, "GARCIA TISCAREÑO LAURA PATRICIA")

# ==========================================
# LEVEL 2 & 3: UNDER JULIO RAMIREZ (MOL DATA ENG & ANALYTICS)
# ==========================================
# 1. Growth & Development Operate Line
add_node("lead-carlos-nakid", "Carlos Nakid Gil", "Growth & Development Operate", "mol-julio-ramirez", 2, "data-eng", "Data Engineering & Analytics", "#0066FF", 6.5, 28, 0.022, "NAKID GIL CARLOS")
add_node("coord-jorge-granados", "Jorge Granados Ortiz", "Operate Data Quality Coordinator", "lead-carlos-nakid", 3, "data-eng", "Data Engineering & Analytics", "#0066FF", 3.8, 16, 0.035, "GRANADOS ORTIZ JORGE")

# 2. SQL Manager Line
add_node("mgr-surya-rajendra", "Surya Prakash Rajendran", "SQL Manager", "mol-julio-ramirez", 2, "data-eng", "Data Engineering & Analytics", "#0066FF", 6.5, 42, 0.018, "RAJENDRAN SURYA PRAKASH")
add_node("coord-prashant-nilayam", "Prashant Nilayam", "SQL Initiative Coordinator", "mgr-surya-rajendra", 3, "data-eng", "Data Engineering & Analytics", "#0066FF", 3.8, 16, 0.035, "PRASHANT NILAYAM")
add_node("coord-adhithya-ramadoss", "Adhithya Ramadoss", "SQL Initiative Coordinator", "mgr-surya-rajendra", 3, "data-eng", "Data Engineering & Analytics", "#0066FF", 3.8, 24, 0.03, "RAMADOSS ADHITHYA")
add_node("kl-leonardo-espinosa", "Leonardo Amaretto Espinosa Jimenez", "KL - SQL", "mgr-surya-rajendra", 3, "data-eng", "Data Engineering & Analytics", "#0066FF", 4.0, 32, 0.025, "ESPINOSA JIMENEZ LEONARDO AMARETTO")

# 3. Snowflake Line
add_node("tgl-elias-hernandez", "Elias Hernandez Casas", "Tech Growth Leader Snowflake", "mol-julio-ramirez", 2, "data-eng", "Data Engineering & Analytics", "#0066FF", 6.5, 56, 0.015, "HERNANDEZ CASAS ELIAS")
add_node("kl-alejandro-reza", "Ramon Alejandro Reza Erivez", "KL - Snowflake", "tgl-elias-hernandez", 3, "data-eng", "Data Engineering & Analytics", "#0066FF", 4.0, 16, 0.035, "REZA ERIVES RAMON ALEJANDRO")
add_node("kc-sonu-sah", "Sonu Kumar Sah", "Knowledge Coordinator - Snowflake", "kl-alejandro-reza", 4, "data-eng", "Data Engineering & Analytics", "#0066FF", 3.0, 12, 0.045, "SAH SONU KUMAR")
add_node("pc-alonso-echavarria", "Alonso Echavarria Zepeda", "Projects Coordinator - Snowflake", "tgl-elias-hernandez", 3, "data-eng", "Data Engineering & Analytics", "#0066FF", 3.5, 24, 0.03, "ECHAVARRIA ZEPEDA ALONSO")
add_node("tc-alberto-macias", "Alberto Macias Alcibar", "Talent Coordinator - Snowflake", "tgl-elias-hernandez", 3, "data-eng", "Data Engineering & Analytics", "#0066FF", 3.5, 32, 0.025, "MACIAS ALCIBAR ALBERTO")

# 4. Informatica Line
add_node("tgl-shashi-ranjan", "Shashi Ranjan", "Tech Growth Leader Informatica", "mol-julio-ramirez", 2, "data-eng", "Data Engineering & Analytics", "#0066FF", 6.5, 70, 0.012, "SHASHI RANJAN")
add_node("kl-erick-carmona", "Erick Carmona Jimenez", "KL - Informatica", "tgl-shashi-ranjan", 3, "data-eng", "Data Engineering & Analytics", "#0066FF", 4.0, 16, 0.035, "CARMONA JIMENEZ ERICK")
add_node("kc-adhithya-informatica", "Adhithya Ramadoss", "Knowledge Coordinator - Informatica", "kl-erick-carmona", 4, "data-eng", "Data Engineering & Analytics", "#0066FF", 3.0, 12, 0.045, "RAMADOSS ADHITHYA")
add_node("pc-rosa-ayala", "Rosa Elena Ayala Fuentes", "Projects Coordinator - Informatica", "tgl-shashi-ranjan", 3, "data-eng", "Data Engineering & Analytics", "#0066FF", 3.5, 24, 0.03, "AYALA FUENTES ROSA ELENA")
add_node("tc-david-castanedo", "David Eduardo Castanedo Varela", "Talent Coordinator - Informatica", "tgl-shashi-ranjan", 3, "data-eng", "Data Engineering & Analytics", "#0066FF", 3.5, 32, 0.025, "CASTANEDO VARELA DAVID EDUARDO")

# ==========================================
# LEVEL 2 & 3: UNDER STRATEGY ENABLERS
# ==========================================
# 1. Under Marco Piña (Business Data)
add_node("coord-gamariel-lopez-bd", "Gamariel Lopez Izazaga", "Business Data Coordinator", "enabler-marco-pina", 2, "strategic-enablers", "Business Data", "#F59E0B", 4.5, 18, 0.03, "LOPEZ IZAZAGA GAMARIEL")

# 2. Under Anaid Garcia (Demand & Supply)
add_node("lead-judy-montero", "Judy Esperanza Montero Zapata", "Finance Leader", "enabler-anaid-garcia", 2, "strategic-enablers", "Demand & Supply", "#10B981", 5.5, 20, 0.028, "MONTERO ZAPATA JUDY ESPERANZA")
add_node("coord-luis-arreola-fin", "Luis Andres Arreola Gonzalez", "Finance Coordinator", "lead-judy-montero", 3, "strategic-enablers", "Demand & Supply", "#10B981", 3.8, 14, 0.04, "ARREOLA GONZÁLEZ LUIS ANDRES")
add_node("champ-tamara-diaz", "Tamara Montserrat Diaz Gomez", "Bench Champion", "enabler-anaid-garcia", 2, "strategic-enablers", "Demand & Supply", "#10B981", 4.5, 30, 0.022, "DIAZ GOMEZ TAMARA MONTSERRAT")

# 3. Under Alejandra Piña (Integration & Connection)
add_node("champ-damaris-flores-ob", "Damaris Flores Albores", "On-boarding Champion", "enabler-alejandra-pina", 2, "strategic-enablers", "Integration & Connection", "#EC4899", 5.5, 20, 0.028, "FLORES ALBORES DAMARIS")
add_node("coord-rafael-hernandez", "Rafael Hernandez Martinez", "On-boarding Coordinator", "champ-damaris-flores-ob", 3, "strategic-enablers", "Integration & Connection", "#EC4899", 3.8, 14, 0.04, "HERNANDEZ MARTINEZ RAFAEL")
add_node("coord-santiago-alvarez", "Santiago Alvarez Valdivia", "On-boarding Coordinator", "champ-damaris-flores-ob", 3, "strategic-enablers", "Integration & Connection", "#EC4899", 3.8, 20, 0.035, "ALVAREZ VALDIVIA SANTIAGO")

add_node("champ-damaris-flores-nl", "Damaris Flores Albores", "Newsletter Champion", "enabler-alejandra-pina", 2, "strategic-enablers", "Integration & Connection", "#EC4899", 4.5, 30, 0.024, "FLORES ALBORES DAMARIS")

add_node("champ-oscar-munoz", "Oscar Muñoz Sanchez", "Hybrid Model Champion", "enabler-alejandra-pina", 2, "strategic-enablers", "Integration & Connection", "#EC4899", 5.5, 40, 0.02, "MUNOZ SANCHEZ OSCAR")
add_node("coord-luis-cardenas", "Luis David Cardenas Cisneros", "Hybrid Model Coordinator", "champ-oscar-munoz", 3, "strategic-enablers", "Integration & Connection", "#EC4899", 3.8, 14, 0.04, "CARDENAS CISNEROS LUIS DAVID")
add_node("coord-javier-pacheco", "Javier Adolfo Pacheco Sanchez", "Hybrid Model Coordinator", "champ-oscar-munoz", 3, "strategic-enablers", "Integration & Connection", "#EC4899", 3.8, 20, 0.035, "PACHECO SANCHEZ JAVIER ADOLFO")
add_node("coord-luis-arreola-hm", "Luis Andres Arreola Gonzalez", "Hybrid Model Coordinator", "champ-oscar-munoz", 3, "strategic-enablers", "Integration & Connection", "#EC4899", 3.8, 26, 0.03, "ARREOLA GONZÁLEZ LUIS ANDRES")

# 4. Under Anahí Jiménez (Capability & Skill)
add_node("champ-alejandra-hernandez", "Alejandra Hernandez Jaramillo", "Growth & Development Champion", "enabler-anahi-jimenez", 2, "strategic-enablers", "Capability & Skill", "#8B5CF6", 5.5, 20, 0.028, "HERNANDEZ JARAMILLO ALEJANDRA")
add_node("coord-fernando-cruz", "Fernando Sebastian Cruz Diaz", "Growth & Development Coordinator", "champ-alejandra-hernandez", 3, "strategic-enablers", "Capability & Skill", "#8B5CF6", 3.8, 14, 0.04, "CRUZ DÍAZ FERNANDO SEBASTIÁN")
add_node("coord-brenda-delgado", "Brenda Alicia Delgado Salcido", "Growth & Development Coordinator", "champ-alejandra-hernandez", 3, "strategic-enablers", "Capability & Skill", "#8B5CF6", 3.8, 20, 0.035, "DELGADO SALCIDO BRENDA ALICIA")
add_node("coord-alberto-solis", "Alberto Solis Rodriguez", "Growth & Development Coordinator", "champ-alejandra-hernandez", 3, "strategic-enablers", "Capability & Skill", "#8B5CF6", 3.8, 26, 0.03, "SOLIS RODRIGUEZ ALBERTO")
add_node("coord-kevin-rodriguez", "Kevin Aaron Rodriguez Banda", "Growth & Development Coordinator", "champ-alejandra-hernandez", 3, "strategic-enablers", "Capability & Skill", "#8B5CF6", 3.8, 32, 0.025, "RODRIGUEZ BANDA KEVIN AARON")

add_node("champ-diego-coglievina", "Diego Coglievina Diaz", "Contribution Roles Champion", "enabler-anahi-jimenez", 2, "strategic-enablers", "Capability & Skill", "#8B5CF6", 5.5, 34, 0.022, "COGLIEVINA DIAZ DIEGO")
add_node("coord-carolina-arciga", "Carolina Arciga Lara", "Contribution Roles Coordinator", "champ-diego-coglievina", 3, "strategic-enablers", "Capability & Skill", "#8B5CF6", 3.8, 14, 0.04, "ARCIGA LARA CAROLINA")
add_node("coord-mario-gonzalez", "Mario Alberto Gonzalez Valdez", "Contribution Roles Coordinator", "champ-diego-coglievina", 3, "strategic-enablers", "Capability & Skill", "#8B5CF6", 3.8, 20, 0.035, "GONZALEZ VALDEZ MARIO ALBERTO")
add_node("coord-oscar-lopez", "Oscar Lopez Acevedo", "Contribution Roles Coordinator", "champ-diego-coglievina", 3, "strategic-enablers", "Capability & Skill", "#8B5CF6", 3.8, 26, 0.03, "LOPEZ ACEVEDO OSCAR")

add_node("lead-karla-trejo", "Karla Daniela Trejo Montoya", "KEI Leader", "enabler-anahi-jimenez", 2, "strategic-enablers", "Capability & Skill", "#8B5CF6", 5.0, 48, 0.018, "TREJO MONTOYA KARLA DANIELA")
add_node("champ-angel-ortega-kei", "Angel Ruben Ortega Vazquez", "KEI Champion", "lead-karla-trejo", 3, "strategic-enablers", "Capability & Skill", "#8B5CF6", 4.0, 16, 0.035, "ORTEGA VAZQUEZ ANGEL RUBEN")
add_node("coord-paola-malagon", "Araceli Paola Malagon Sanchez", "KEI Coordinator", "champ-angel-ortega-kei", 4, "strategic-enablers", "Capability & Skill", "#8B5CF6", 3.5, 12, 0.045, "MALAGON SANCHEZ ARACELI PAOLA")

# 5. Under Maria Ix-chel Cabañas (People Experience)
add_node("champ-angel-ortega-px", "Angel Ruben Ortega Vazquez", "People & Experience Champion", "enabler-ixchel-cabanas", 2, "strategic-enablers", "People Experience", "#F97316", 5.5, 20, 0.028, "ORTEGA VAZQUEZ ANGEL RUBEN")
add_node("coord-cristian-gonzalez", "Cristian Gonzalez Ramirez", "People & Experience Coordinator", "champ-angel-ortega-px", 3, "strategic-enablers", "People Experience", "#F97316", 3.8, 14, 0.04, "GONZALEZ RAMIREZ CRISTIAN")
add_node("coord-alexis-uribe", "Alexis Uribe Trujillo", "People & Experience Coordinator", "champ-angel-ortega-px", 3, "strategic-enablers", "People Experience", "#F97316", 3.8, 19, 0.036, "URIBE TRUJILLO ALEXIS")
add_node("coord-carolina-martin", "Carolina Martin Guzman", "People & Experience Coordinator", "champ-angel-ortega-px", 3, "strategic-enablers", "People Experience", "#F97316", 3.8, 24, 0.032, "MARTIN GUZMAN CAROLINA")
add_node("coord-felipe-escudero", "Felipe Manuel Escudero Juarez", "People & Experience Coordinator", "champ-angel-ortega-px", 3, "strategic-enablers", "People Experience", "#F97316", 3.8, 29, 0.028, "ESCUDERO JUAREZ FELIPE MANUEL")
add_node("coord-mariana-moreno", "Mariana Moreno Martinez", "People & Experience Coordinator", "champ-angel-ortega-px", 3, "strategic-enablers", "People Experience", "#F97316", 3.8, 34, 0.024, "MORENO MARTÍNEZ MARIANA")
add_node("coord-paola-morales", "Paola Jacqueline Morales Santamaria", "People & Experience Coordinator", "champ-angel-ortega-px", 3, "strategic-enablers", "People Experience", "#F97316", 3.8, 39, 0.02, "MORALES SANTAMARIA PAOLA JACQUELINE")

add_node("champ-gamariel-trainees", "Gamariel Lopez Izazaga", "Trainees Champion", "enabler-ixchel-cabanas", 2, "strategic-enablers", "People Experience", "#F97316", 4.5, 32, 0.022, "LOPEZ IZAZAGA GAMARIEL")

add_node("champ-carolina-lucas", "Carolina Lucas Dophe", "Catch Up - Interaction Champion", "enabler-ixchel-cabanas", 2, "strategic-enablers", "People Experience", "#F97316", 5.0, 42, 0.019, "LUCAS DOPHE CAROLINA")
add_node("coord-emmanuel-jimenez", "Emmanuel Jimenez Soriano", "Interaction Coordinator", "champ-carolina-lucas", 3, "strategic-enablers", "People Experience", "#F97316", 3.8, 14, 0.04, "JIMENEZ SORIANO EMMANUEL")

add_node("champ-ernesto-romero", "Ernesto Ulises Romero Delgado", "PX & Hybrid Model Champion - GDL", "enabler-ixchel-cabanas", 2, "strategic-enablers", "People Experience", "#F97316", 5.0, 52, 0.016, "ROMERO DELGADO ERNESTO ULISES")
add_node("coord-miguel-santillan", "Miguel Angel Santillan Ochoa", "PX & Hybrid Model Coordinator - GDL", "champ-ernesto-romero", 3, "strategic-enablers", "People Experience", "#F97316", 3.8, 14, 0.04, "SANTILLAN OCHOA MIGUEL ANGEL")
add_node("coord-tomas-aguilar", "Tomas Aguilar Rodriguez", "PX & Hybrid Model Coordinator - GDL", "champ-ernesto-romero", 3, "strategic-enablers", "People Experience", "#F97316", 3.8, 20, 0.035, "AGUILAR RODRIGUEZ TOMAS")

add_node("champ-aide-rios", "Aide Paola Rios Rivero", "PX Champion - CD/Edo MX", "enabler-ixchel-cabanas", 2, "strategic-enablers", "People Experience", "#F97316", 5.0, 62, 0.013, "RIOS RIVERO AIDE PAOLA")
add_node("coord-arturo-gutierrez", "Arturo David Gutierrez Juarez", "PX Coordinator - CD/Edo MX", "champ-aide-rios", 3, "strategic-enablers", "People Experience", "#F97316", 3.8, 14, 0.04, "GUTIERREZ JUAREZ ARTURO DAVID")
add_node("coord-pablo-lopez", "Pablo Eduardo Lopez Alonso", "PX Coordinator - CD/Edo MX", "champ-aide-rios", 3, "strategic-enablers", "People Experience", "#F97316", 3.8, 20, 0.035, "LOPEZ ALONSO PABLO EDUARDO")

# Comet: Pamela Esquivel
add_node("comet-pamela-esquivel", "Pamela Esquivel", "AI&DATA Offering Coordinator", "ivan-velazco", "comet", "strategic-enablers", "Offering Coordination", "#FF0088", 4.5, 0, 0)

print(f"Total structured hierarchy nodes: {len(hierarchy_nodes)}")

# Save updated full_hierarchy_en.json
with open('full_hierarchy_en.json', 'w', encoding='utf-8') as f:
    json.dump(hierarchy_nodes, f, indent=2, ensure_ascii=False)

print("Saved full_hierarchy_en.json successfully!")
