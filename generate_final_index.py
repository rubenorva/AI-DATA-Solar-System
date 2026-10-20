import sys
sys.stdout.reconfigure(encoding='utf-8')
import json
import os

print("Building complete KEI Solar System application...")

# Load cleaned English master data
with open('master_clean_data_en.json', 'r', encoding='utf-8') as f:
    master_data = json.load(f)

people = master_data['people']
open_roles = master_data['openRoles']
descriptions = master_data['descriptions']

with_role_people = [p for p in people if p['hasRole'] == 'YES']
without_role_people = [p for p in people if p['hasRole'] == 'NO']

print(f"Total people: {len(people)}, With Role: {len(with_role_people)}, Pool: {len(without_role_people)}")

# Build Solar System hierarchy dataset in English
# 1. Sun: Ivan Velazco
# 2. MOLs: Luis Martinez, Guillermo Hernandez, Julio Ramirez
# 3. Enabler Leaders: Marco Pina, Anaid Garcia, Alejandra Pina, Anahi Jimenez, Maria Ix-chel Cabanas
# 4. Comet: Pamela Esquivel
# 5. TGLs & Practice Moons
# 6. Asteroid Belt: 118 practitioners

solar_nodes = [
    {
        "id": "ivan-velazco",
        "name": "Ivan Velazco",
        "role": "AI&DATA Offering Lead",
        "acronym": "IV",
        "pillarId": "sun",
        "pillarName": "Offering Leadership",
        "tier": 0,
        "parentId": None,
        "color": "#FFB800",
        "size": 24,
        "orbitRadius": 0,
        "orbitSpeed": 0,
        "sap": "Partner / Offering Lead",
        "email": "ivelazco@deloitte.com",
        "location": "Mexico City / Regional Lead",
        "tech": ["Executive Leadership", "Strategic Vision", "AI & Data Alliances", "Enterprise Architecture", "Talent Transformation"],
        "bio": "Offering Lead for AI & DATA at Deloitte ADMX. Defines the strategic direction, client market positioning, cross-alliance synergies, and high-performance talent culture across all practices.",
        "responsibilities": [
            "Executive leadership and strategic direction for the AI&DATA Offering across ADMX",
            "Growth strategy, market positioning, revenue targets, and cross-portfolio alliance scaling",
            "Sponsorship of talent programs, career progression, and leadership alignment with US & Global partners"
        ]
    },
    {
        "id": "mol-luis-martinez",
        "name": "Luis Martinez",
        "role": "MOL AI & Insights",
        "acronym": "LM",
        "pillarId": "ai-insights",
        "pillarName": "AI & Insights",
        "tier": 1,
        "parentId": "ivan-velazco",
        "color": "#00F0FF",
        "size": 13.5,
        "orbitRadius": 130,
        "orbitSpeed": 0.0075,
        "hasRings": True,
        "ringColor": "#00F0FF",
        "sap": "Partner / MOL",
        "email": "luismartinez@deloitte.com",
        "location": "Mexico City, MX",
        "tech": ["Generative AI", "Cognitive Agents", "Data Science", "Machine Learning", "AWS AI", "Google Cloud Vertex AI", "Databricks"],
        "bio": "Marketing Offering Lead (MOL) for AI & Insights. Drives Generative AI accelerators, cognitive applications, agentic platforms, and enterprise data science delivery across cloud environments.",
        "responsibilities": [
            "Pillar strategy, client demand shaping, and go-to-market execution for AI & Insights",
            "Delivery oversight for GenAI, cognitive automation, computer vision, and predictive modeling",
            "Sponsorship of Technology Growth Leads and strategic cloud AI ecosystem relationships"
        ]
    },
    {
        "id": "mol-guillermo-hernandez",
        "name": "Guillermo Hernandez",
        "role": "MOL Data Operations",
        "acronym": "GH",
        "pillarId": "data-ops",
        "pillarName": "Data Operations",
        "tier": 1,
        "parentId": "ivan-velazco",
        "color": "#86BC25",
        "size": 13.0,
        "orbitRadius": 195,
        "orbitSpeed": 0.0058,
        "hasRings": True,
        "ringColor": "#86BC25",
        "sap": "Partner / MOL",
        "email": "ghernandez@deloitte.com",
        "location": "Queretaro, MX",
        "tech": ["DataOps", "MLOps", "Oracle Analytics", "Database Modernization", "Continuous Delivery", "Platform Reliability"],
        "bio": "Marketing Offering Lead (MOL) for Data Operations. Guarantees 24/7 enterprise reliability, database migration, automated pipelines, DataOps/MLOps lifecycle, and Oracle platform operations.",
        "responsibilities": [
            "Operational excellence, continuous pipeline automation, and multi-cloud database reliability",
            "Talent development, staffing management, and quality governance for Data Operations teams",
            "Client escalation management, contract SLA attainment, and nearshore delivery scaling"
        ]
    },
    {
        "id": "mol-julio-ramirez",
        "name": "Julio Ramirez",
        "role": "MOL Data Engineering & Analytics",
        "acronym": "JR",
        "pillarId": "data-eng",
        "pillarName": "Data Engineering & Analytics",
        "tier": 1,
        "parentId": "ivan-velazco",
        "color": "#0066FF",
        "size": 12.5,
        "orbitRadius": 260,
        "orbitSpeed": 0.0044,
        "hasRings": True,
        "ringColor": "#0066FF",
        "sap": "Partner / MOL",
        "email": "jramirez@deloitte.com",
        "location": "Mexico City, MX",
        "tech": ["Cloud Data Lakes", "Snowflake", "Databricks Lakehouse", "Microsoft Fabric", "Azure Synapse", "Real-Time Streaming", "dbt"],
        "bio": "Marketing Offering Lead (MOL) for Data Engineering & Analytics. Directs high-throughput distributed data architectures, data warehousing modernizations, and cloud analytics engineering.",
        "responsibilities": [
            "Delivery leadership for data engineering modernizations, ETL/ELT pipelines, and BI platforms",
            "Alliance scaling and technical credentials across Snowflake, Databricks, AWS, and Microsoft Azure",
            "Operational discipline, bench utilization, and talent progression across engineering cohorts"
        ]
    },
    {
        "id": "enabler-marco-pina",
        "name": "Marco Pina",
        "role": "Operations & Demand Lead",
        "acronym": "MP",
        "pillarId": "strategic-enablers",
        "pillarName": "Strategic Enablers",
        "tier": 1,
        "parentId": "ivan-velazco",
        "color": "#F59E0B",
        "size": 8.5,
        "orbitRadius": 315,
        "orbitSpeed": 0.0036,
        "sap": "Senior Manager",
        "email": "mpina@deloitte.com",
        "location": "Mexico City, MX",
        "tech": ["Portfolio Operations", "Staffing Demand", "MySource Reconciliation", "DTE Tracking", "Resource Planning"],
        "bio": "Strategic Enabler for Operations & Demand. Orchestrates weekly portfolio operations, staffing forecasts, practitioner-project assignments, and master utilization tracking.",
        "responsibilities": [
            "Weekly portfolio operations cadence, leadership decks, and demand forecast alignment with US leadership",
            "Governance of the Master DB, Talent Map, and MySource project assignments",
            "Utilization optimization and time-charging compliance tracking"
        ]
    },
    {
        "id": "enabler-anaid-garcia",
        "name": "Anaid Garcia",
        "role": "Talent & People Experience Lead (PX)",
        "acronym": "AG",
        "pillarId": "strategic-enablers",
        "pillarName": "Strategic Enablers",
        "tier": 1,
        "parentId": "ivan-velazco",
        "color": "#EC4899",
        "size": 8.2,
        "orbitRadius": 338,
        "orbitSpeed": 0.0033,
        "sap": "Senior Manager",
        "email": "anaidgarcia@deloitte.com",
        "location": "Mexico City, MX",
        "tech": ["People & Culture", "Talent Engagement", "Wellness Programs", "Onboarding", "Career Progression"],
        "bio": "Leads the People & Experience (PX) strategic pillar. Drives belonging, continuous learning, practitioner check-ins, leadership connect sessions, and cultural integration.",
        "responsibilities": [
            "Drives People & Culture integration through planning, initiative tracking, and engagement programs",
            "Coordinates talent wellness, social responsibility, onboarding, and Leadership Connect sessions",
            "Retention risk identification, check-in completion tracking, and talent satisfaction monitoring"
        ]
    },
    {
        "id": "enabler-alejandra-pina",
        "name": "Alejandra Pina",
        "role": "Quality & Delivery Excellence Lead (ST)",
        "acronym": "AP",
        "pillarId": "strategic-enablers",
        "pillarName": "Strategic Enablers",
        "tier": 1,
        "parentId": "ivan-velazco",
        "color": "#8B5CF6",
        "size": 8.0,
        "orbitRadius": 358,
        "orbitSpeed": 0.0030,
        "sap": "Senior Manager",
        "email": "apina@deloitte.com",
        "location": "Queretaro, MX",
        "tech": ["Delivery Assurance", "Quality Standards", "Service Team Enablement", "Risk Audits", "Process Optimization"],
        "bio": "Leads Quality & Delivery Excellence (Service Team pillar). Champions delivery best practices, peer reviews, quality gates, and technical standards across all active accounts.",
        "responsibilities": [
            "Delivery governance, client deliverable quality gates, and risk reviews",
            "Coaching and mentoring for Service Team coordinators and project delivery leads",
            "Post-implementation reviews and continuous improvement feedback loops"
        ]
    },
    {
        "id": "enabler-anahi-jimenez",
        "name": "Anahi Jimenez",
        "role": "Risk, Ethics & Integrity Lead (GD)",
        "acronym": "AJ",
        "pillarId": "strategic-enablers",
        "pillarName": "Strategic Enablers",
        "tier": 1,
        "parentId": "ivan-velazco",
        "color": "#10B981",
        "size": 7.8,
        "orbitRadius": 378,
        "orbitSpeed": 0.0028,
        "sap": "Manager",
        "email": "ajimenez@deloitte.com",
        "location": "Mexico City, MX",
        "tech": ["Risk Management", "Independence Compliance", "Ethics & Integrity", "Regulatory Standards", "Audit"],
        "bio": "Leads Growth & Development (GD) with focus on Risk, Ethics & Professional Integrity. Upholds the highest standards of professional conduct, compliance, and independence.",
        "responsibilities": [
            "Independence compliance, mandatory certifications, and audit tracking across all practitioners",
            "Ethics advocacy, conflict-of-interest assessments, and confidential guidance",
            "Alignment with Deloitte Global Risk and professional conduct standards"
        ]
    },
    {
        "id": "enabler-maria-cabanas",
        "name": "Maria Ix-chel Cabanas",
        "role": "Methodology & Architecture Lead",
        "acronym": "MC",
        "pillarId": "strategic-enablers",
        "pillarName": "Strategic Enablers",
        "tier": 1,
        "parentId": "ivan-velazco",
        "color": "#06B6D4",
        "size": 7.5,
        "orbitRadius": 398,
        "orbitSpeed": 0.0025,
        "sap": "Manager",
        "email": "mcabanas@deloitte.com",
        "location": "Mexico City, MX",
        "tech": ["Enterprise Architecture", "Reusable Assets", "Delivery Methodology", "Technical Governance"],
        "bio": "Leads Methodology & Architecture Enablement. Establishes standardized solution blueprints, reusable code libraries, and architectural review standards.",
        "responsibilities": [
            "Creation and curation of reusable technical assets, blueprints, and delivery accelerators",
            "Standardization of methodologies and architecture patterns across practice groups",
            "Alignment with Knowledge Leads and cloud alliance reference architectures"
        ]
    },
    {
        "id": "comet-pamela-esquivel",
        "name": "Pamela Esquivel",
        "role": "AI&DATA Offering Coordinator",
        "acronym": "PE",
        "pillarId": "offering-coordination",
        "pillarName": "Offering Coordination",
        "tier": "comet",
        "parentId": "ivan-velazco",
        "color": "#FF0088",
        "size": 6.0,
        "sap": "Offering Coordinator",
        "email": "pesquivel@deloitte.com",
        "location": "Mexico City, MX",
        "tech": ["Offering PMO", "Executive Cadence", "Cross-Pillar Alignment", "Strategic Communications", "Initiative Tracking"],
        "bio": "Cross-Pillar Offering Coordinator. Sweeps across all practices connecting leadership, tracking major milestones, orchestrating executive forums, and ensuring agile alignment.",
        "responsibilities": [
            "Cross-pillar coordination and strategic PMO oversight for the AI&DATA offering",
            "Orchestration of executive leadership cadence, town halls, and communication channels",
            "Liaison between offering leadership, marketing leads, and talent groups"
        ]
    }
]

# Add Technology Growth Leads (TGLs) and Practice Moons
tgl_configs = [
    {
        "id": "tgl-edgardo-martinez",
        "name": "Edgardo Martinez",
        "role": "TGL AI & Data Science",
        "acronym": "EM",
        "pillarId": "ai-insights",
        "pillarName": "AI & Insights",
        "parentId": "mol-luis-martinez",
        "color": "#00F0FF",
        "size": 5.2,
        "orbitRadius": 22,
        "orbitSpeed": 0.025,
        "sap": "Senior Manager",
        "email": "edmartinez@deloitte.com",
        "location": "Mexico City, MX",
        "tech": ["Machine Learning", "Data Science", "Python", "Predictive Analytics", "Deep Learning"],
        "bio": "Technology Growth Lead for AI & Data Science. Mentors data scientists, drives capability roadmaps, and accelerates model deployments for client engagements.",
        "responsibilities": ["AI & Data Science talent mentoring", "Reviewing machine learning model architectures", "Community of practice leadership"]
    },
    {
        "id": "tgl-ricardo-haro",
        "name": "Ricardo Haro",
        "role": "TGL Intelligent Automation & GenAI",
        "acronym": "RH",
        "pillarId": "ai-insights",
        "pillarName": "AI & Insights",
        "parentId": "mol-luis-martinez",
        "color": "#00F0FF",
        "size": 5.0,
        "orbitRadius": 30,
        "orbitSpeed": 0.021,
        "sap": "Senior Manager",
        "email": "rharo@deloitte.com",
        "location": "Mexico City, MX",
        "tech": ["Generative AI", "Agentic Systems", "LLMs", "RAG Pipelines", "Automation"],
        "bio": "Technology Growth Lead for GenAI & Cognitive Solutions. Directs LLM fine-tuning, RAG frameworks, and prompt engineering best practices.",
        "responsibilities": ["Leading GenAI prototypes and accelerators", "Training practitioners in agentic workflows", "Solution architecture for cognitive apps"]
    },
    {
        "id": "tgl-jorge-aguilera",
        "name": "Jorge Aguilera",
        "role": "TGL Advanced Analytics",
        "acronym": "JA",
        "pillarId": "ai-insights",
        "pillarName": "AI & Insights",
        "parentId": "mol-luis-martinez",
        "color": "#00F0FF",
        "size": 4.8,
        "orbitRadius": 38,
        "orbitSpeed": 0.018,
        "sap": "Manager",
        "email": "jaguilera@deloitte.com",
        "location": "Guadalajara, MX",
        "tech": ["Advanced Analytics", "Statistical Modeling", "Power BI", "Data Mining", "Forecasting"],
        "bio": "Technology Growth Lead for Advanced Analytics. Bridges business intelligence with statistical discovery to deliver strategic decision support.",
        "responsibilities": ["Analytics roadmaps and methodology", "Supervising analytics delivery tracks", "Knowledge sharing and certification programs"]
    },
    {
        "id": "tgl-omar-sanchez",
        "name": "Omar Sanchez",
        "role": "TGL Oracle Analytics & Operations",
        "acronym": "OS",
        "pillarId": "data-ops",
        "pillarName": "Data Operations",
        "parentId": "mol-guillermo-hernandez",
        "color": "#86BC25",
        "size": 5.2,
        "orbitRadius": 22,
        "orbitSpeed": 0.024,
        "sap": "Senior Manager",
        "email": "osanchez@deloitte.com",
        "location": "Queretaro, MX",
        "tech": ["Oracle Autonomous Database", "Oracle Analytics Cloud", "DataOps", "GoldenGate", "OCI"],
        "bio": "Technology Growth Lead for Oracle Analytics. Directs enterprise database reliability, high-availability replication, and modern cloud operations.",
        "responsibilities": ["Oracle database migrations and tuning", "Guiding DataOps operational standards", "Talent coaching and certifications"]
    },
    {
        "id": "tgl-carlos-morales",
        "name": "Carlos Morales",
        "role": "TGL Platform Operations",
        "acronym": "CM",
        "pillarId": "data-ops",
        "pillarName": "Data Operations",
        "parentId": "mol-guillermo-hernandez",
        "color": "#86BC25",
        "size": 5.0,
        "orbitRadius": 32,
        "orbitSpeed": 0.020,
        "sap": "Manager",
        "email": "cmorales@deloitte.com",
        "location": "Queretaro, MX",
        "tech": ["Cloud Operations", "Infrastructure as Code", "Terraform", "Kubernetes", "Monitoring"],
        "bio": "Technology Growth Lead for Cloud Platform Operations. Oversees multi-cloud infrastructure reliability and proactive system monitoring.",
        "responsibilities": ["Platform uptime and monitoring frameworks", "Automating deployment scripts and rollbacks", "Coordinating offshore/nearshore shifts"]
    },
    {
        "id": "tgl-somnath-roy",
        "name": "Somnath Roy",
        "role": "TGL Azure & Snowflake Cloud",
        "acronym": "SR",
        "pillarId": "data-eng",
        "pillarName": "Data Engineering & Analytics",
        "parentId": "mol-julio-ramirez",
        "color": "#0066FF",
        "size": 5.2,
        "orbitRadius": 24,
        "orbitSpeed": 0.023,
        "sap": "Senior Manager",
        "email": "sroy@deloitte.com",
        "location": "Mexico City, MX",
        "tech": ["Microsoft Azure", "Snowflake", "Azure Data Factory", "Synapse", "Data Lakehouse"],
        "bio": "Technology Growth Lead for Azure & Snowflake. Directs large-scale data lakehouse migrations, secure sharing, and high-performance querying.",
        "responsibilities": ["Azure and Snowflake alliance enablement", "Architectural reviews for enterprise pipelines", "Career guidance and learning paths"]
    },
    {
        "id": "tgl-jaime-rivas",
        "name": "Jaime Rivas",
        "role": "TGL GCP Cloud Data Platform",
        "acronym": "JR",
        "pillarId": "data-eng",
        "pillarName": "Data Engineering & Analytics",
        "parentId": "mol-julio-ramirez",
        "color": "#0066FF",
        "size": 5.0,
        "orbitRadius": 34,
        "orbitSpeed": 0.019,
        "sap": "Manager",
        "email": "jrivas@deloitte.com",
        "location": "Mexico City, MX",
        "tech": ["Google Cloud", "BigQuery", "Dataflow", "Dataproc", "Cloud Composer", "Pub/Sub"],
        "bio": "Technology Growth Lead for Google Cloud Platform. Specializes in streaming pipelines, petabyte-scale BigQuery architectures, and serverless analytics.",
        "responsibilities": ["Google Cloud architecture standards", "Leading GCP certification bootcamps", "Technical delivery assurance"]
    },
    {
        "id": "tgl-paul-rodriguez",
        "name": "Paul Rodriguez",
        "role": "TGL Databricks & Spark",
        "acronym": "PR",
        "pillarId": "data-eng",
        "pillarName": "Data Engineering & Analytics",
        "parentId": "mol-julio-ramirez",
        "color": "#0066FF",
        "size": 4.8,
        "orbitRadius": 42,
        "orbitSpeed": 0.016,
        "sap": "Manager",
        "email": "prodriguez@deloitte.com",
        "location": "Monterrey, MX",
        "tech": ["Databricks", "Apache Spark", "Delta Lake", "Unity Catalog", "Data Governance"],
        "bio": "Technology Growth Lead for Databricks. Leads lakehouse governance, high-concurrency ingestion, and Unity Catalog metadata management.",
        "responsibilities": ["Databricks alliance scaling", "Code reviews and pipeline optimization", "Authoring reference design patterns"]
    }
]

solar_nodes.extend(tgl_configs)

# Map remaining practitioners with roles to their corresponding parent
existing_node_ids = set(n['id'] for n in solar_nodes)
registered_names = set(n['name'].lower() for n in solar_nodes)

def find_best_parent(p):
    mol_str = (p.get('mol') or '').lower()
    tgl_str = (p.get('tgl') or '').lower()
    
    # Check TGL first
    for t in tgl_configs:
        t_name = t['name'].lower()
        if t_name in tgl_str or (tgl_str and any(part in t_name for part in tgl_str.split())):
            return t['id'], t['color'], t['pillarId'], t['pillarName']
            
    # Check MOL
    if 'luis' in mol_str or 'insights' in (p.get('molGroup') or '').lower():
        return 'mol-luis-martinez', '#00F0FF', 'ai-insights', 'AI & Insights'
    if 'guillermo' in mol_str or 'ops' in (p.get('molGroup') or '').lower():
        return 'mol-guillermo-hernandez', '#86BC25', 'data-ops', 'Data Operations'
    if 'julio' in mol_str or 'eng' in (p.get('molGroup') or '').lower():
        return 'mol-julio-ramirez', '#0066FF', 'data-eng', 'Data Engineering & Analytics'
        
    return 'enabler-marco-pina', '#F59E0B', 'strategic-enablers', 'Strategic Enablers'

# Add practitioners with active roles
moon_idx = 0
for p in with_role_people:
    p_name = p['name']
    if p_name.lower() in registered_names:
        continue
    
    parent_id, p_color, pillar_id, pillar_name = find_best_parent(p)
    moon_idx += 1
    
    # Sub-moon orbital calculation
    orbit_r = 15 + (moon_idx % 6) * 7.5
    orbit_spd = 0.02 + ((moon_idx % 5) * 0.005)
    
    initials = "".join([w[0] for w in p_name.split()[:2]]).upper() or "TM"
    
    node = {
        "id": p['id'],
        "name": p_name,
        "role": p['primaryRole'] or "Offering Practitioner",
        "acronym": initials,
        "pillarId": pillar_id,
        "pillarName": pillar_name,
        "tier": 3,
        "parentId": parent_id,
        "color": p_color,
        "size": 3.2,
        "orbitRadius": orbit_r,
        "orbitSpeed": orbit_spd,
        "sap": p['sap'],
        "email": p['email'],
        "location": p['location'],
        "tech": [p['talentGroup'], p['sap'], pillar_name].filter(None) if hasattr([p['talentGroup']], 'filter') else [x for x in [p['talentGroup'], p['sap'], pillar_name] if x],
        "bio": f"{p_name} is an active practitioner in the {pillar_name} practice. Talent Group: {p['talentGroup'] or 'Core Delivery'}.",
        "responsibilities": [
            f"Active contribution role: {p['primaryRole']}",
            f"Evaluator: {p['evaluator'] or 'Practice Leadership'}",
            f"Client project delivery, agile ceremonies, and talent upskilling"
        ],
        "hasRole": "YES"
    }
    solar_nodes.append(node)
    registered_names.add(p_name.lower())

print(f"Total hierarchical nodes in Solar System: {len(solar_nodes)}")

# Pillars Configuration for App
pillars_config = {
    "sun": {
        "id": "sun",
        "name": "Offering Leadership",
        "leadName": "Ivan Velazco",
        "leadRole": "AI&DATA Offering Lead",
        "color": "#FFB800",
        "orbitRadius": 0,
        "size": 24,
        "desc": "Executive steering, strategy, and vision for the entire AI&DATA Offering across Deloitte ADMX."
    },
    "ai-insights": {
        "id": "ai-insights",
        "name": "AI & Insights",
        "leadName": "Luis Martinez",
        "leadRole": "MOL AI & Insights",
        "color": "#00F0FF",
        "orbitRadius": 130,
        "size": 13.5,
        "hasRings": True,
        "ringColor": "#00F0FF",
        "desc": "Generative AI, cognitive workflows, agentic architectures, and advanced data science platforms on AWS, GCP, and Databricks."
    },
    "data-ops": {
        "id": "data-ops",
        "name": "Data Operations",
        "leadName": "Guillermo Hernandez",
        "leadRole": "MOL Data Operations",
        "color": "#86BC25",
        "orbitRadius": 195,
        "size": 13.0,
        "hasRings": True,
        "ringColor": "#86BC25",
        "desc": "Enterprise database modernization, DataOps reliability, MLOps, Oracle Analytics Cloud, and 24/7 continuous operations."
    },
    "data-eng": {
        "id": "data-eng",
        "name": "Data Engineering & Analytics",
        "leadName": "Julio Ramirez",
        "leadRole": "MOL Data Engineering & Analytics",
        "color": "#0066FF",
        "orbitRadius": 260,
        "size": 12.5,
        "hasRings": True,
        "ringColor": "#0066FF",
        "desc": "High-throughput cloud data lakes, distributed streaming, Snowflake, Microsoft Fabric, Databricks, and modern data warehousing."
    },
    "strategic-enablers": {
        "id": "strategic-enablers",
        "name": "Strategic Enablers",
        "leadName": "Enabler Leadership Team",
        "leadRole": "Operations, Talent (PX), Quality (ST), Risk (GD) & Methodology",
        "color": "#F59E0B",
        "orbitRadius": 340,
        "size": 9.0,
        "desc": "Cross-practice enablement: Portfolio Operations, People & Experience (PX), Quality & Delivery Excellence (ST), Risk & Integrity (GD), and Architecture Standards."
    },
    "offering-coordination": {
        "id": "offering-coordination",
        "name": "Offering Coordination",
        "leadName": "Pamela Esquivel",
        "leadRole": "Offering Coordinator",
        "color": "#FF0088",
        "orbitRadius": 0,
        "size": 6.0,
        "desc": "Cross-pillar coordination, strategic initiative tracking, and executive forum management."
    },
    "asteroid-belt": {
        "id": "asteroid-belt",
        "name": "Talent Pool (Asteroid Belt)",
        "leadName": "Talent Pool Practitioners",
        "leadRole": "Available for PY27 Role Assignment",
        "color": "#94A3B8",
        "orbitRadius": 490,
        "size": 2.2,
        "desc": "Practitioners available in the talent pool for client delivery, certifications, and upcoming contribution role assignments."
    }
}

# Export clean JSON for client-side embedding
solar_nodes_json = json.dumps(solar_nodes, ensure_ascii=False)
pillars_config_json = json.dumps(pillars_config, ensure_ascii=False)
all_people_json = json.dumps(people, ensure_ascii=False)
without_role_json = json.dumps(without_role_people, ensure_ascii=False)
open_roles_json = json.dumps(open_roles, ensure_ascii=False)
descriptions_json = json.dumps(descriptions, ensure_ascii=False)

print("Generated clean JSON models. Now writing index.html...")
