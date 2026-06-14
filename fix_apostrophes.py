#!/usr/bin/env python3
import re

with open('sdi_market/marketplace/views.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix escaped apostrophes - replace \\' with ' inside strings
# Pattern: \\\' -> \'  (which means \\' in the actual file becomes ')

# Use regex to find and fix the patterns
# This pattern matches single-quoted f-strings with escaped apostrophes
content = re.sub(r"f'([^']*)\\\\'([^']*)'", r"f'\1\\\\\2'", content)

# More reliable approach: just replace the specific problematic strings
replacements = [
    ("l\\'administration", "l'administration"),
    ("n\\'a plus", "n'a plus"),
    ("d\\'administration", "d'administration"),
]

for old, new in replacements:
    content = content.replace(old, new)

with open('sdi_market/marketplace/views.py', 'w', encoding='utf-8') as f:
    f.write(content)

print('Fixed apostrophes in views.py')
