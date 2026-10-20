import sys
sys.stdout.reconfigure(encoding='utf-8')
import base64
import os

print("Generating 100% Self-Contained SharePoint Files...")

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

logos = [
    'logo_aidata_admx.png',
    'logo_services_team.png',
    'logo_operations.png',
    'logo_people_experience.png',
    'logo_growth_development.png'
]

for logo in logos:
    if os.path.exists(logo):
        with open(logo, 'rb') as lf:
            b64_str = base64.b64encode(lf.read()).decode('utf-8')
            data_uri = f'data:image/png;base64,{b64_str}'
            # Replace occurrences
            old_src = f'src="{logo}"'
            new_src = f'src="{data_uri}"'
            if old_src in content:
                content = content.replace(old_src, new_src)
                print(f"Embedded {logo} as Base64 ({len(b64_str)} chars)")

# Write updated index.html
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

# Write kei-solar-system.aspx for SharePoint native execution
with open('kei-solar-system.aspx', 'w', encoding='utf-8') as f:
    f.write(content)

# Also write to Downloads if possible for easy access
downloads_dir = os.path.expanduser('~\\Downloads')
if os.path.exists(downloads_dir):
    with open(os.path.join(downloads_dir, 'kei-solar-system.aspx'), 'w', encoding='utf-8') as f:
        f.write(content)
    with open(os.path.join(downloads_dir, 'kei-solar-system.html'), 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Also copied files to: {downloads_dir}")

print("DONE! File size:", os.path.getsize('index.html'), "bytes")
