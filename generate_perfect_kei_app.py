import sys
sys.stdout.reconfigure(encoding='utf-8')
import json

print("Compiling Enhanced KEI Enterprise Solar & Org Explorer Application...")

with open('app_data_compiled.js', 'r', encoding='utf-8') as f:
    compiled_js_data = f.read()

# Build index.html
with open('build_complete_app.py', 'r', encoding='utf-8') as f:
    full_source = f.read()

print("Loaded existing source, length:", len(full_source))
