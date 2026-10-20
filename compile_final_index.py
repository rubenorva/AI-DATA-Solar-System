import sys
sys.stdout.reconfigure(encoding='utf-8')

print("Assembling final index.html...")

with open('build_v3_experience.py', 'r', encoding='utf-8') as f:
    v3_content = f.read()

# Extract head_and_styles string from build_v3_experience.py
# Look between head_and_styles = ''' and '''
start_marker = "head_and_styles = '''"
end_marker = "print(\"Head and styles ready.\")"

start_idx = v3_content.find(start_marker) + len(start_marker)
end_idx = v3_content.rfind("'''", 0, v3_content.find(end_marker))
head_and_styles = v3_content[start_idx:end_idx]

with open('app_data_compiled.js', 'r', encoding='utf-8') as f:
    compiled_js = f.read()

with open('app_logic_v3.js', 'r', encoding='utf-8') as f:
    logic_js = f.read()

closing_html = '''
  </script>
</body>
</html>
'''

full_html = head_and_styles + "\n" + compiled_js + "\n\n" + logic_js + "\n" + closing_html

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(full_html)

print(f"Successfully generated index.html! File size: {len(full_html)} bytes.")
