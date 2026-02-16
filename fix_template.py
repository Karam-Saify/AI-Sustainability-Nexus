import re
import os
import sys

if len(sys.argv) < 2:
    print("Usage: python fix_template.py <filepath>")
    sys.exit(1)

filepath = sys.argv[1]

if not os.path.exists(filepath):
    print(f"File not found: {filepath}")
    sys.exit(1)

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Pattern 1: Merge {{ ... }} split by newlines
def merge_tags(match):
    return match.group(0).replace('\n', ' ').replace('\r', ' ')

# Apply to {{ ... }}
content = re.sub(r'\{\{.*?\}\}', merge_tags, content, flags=re.DOTALL)

# Apply to {% ... %}
content = re.sub(r'\{%.*?%\}', merge_tags, content, flags=re.DOTALL)

# Normalize spaces
content = re.sub(r'\{\{\s+', '{{ ', content)
content = re.sub(r'\s+\}\}', ' }}', content)
content = re.sub(r'\{%\s+', '{% ', content)
content = re.sub(r'\s+%\}', ' %}', content)

with open(filepath, 'w', encoding='utf-8', newline='\n') as f:
    f.write(content)

print(f"Successfully merged template tags in {os.path.basename(filepath)}")
