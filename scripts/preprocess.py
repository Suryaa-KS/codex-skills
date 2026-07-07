import re
import sys

with open(sys.argv[1], encoding='utf-8') as f:
    text = f.read()

for w in ['uh', 'um', 'okay', 'like', 'you know']:
    text = re.sub(rf'\b{w}\b', '', text, flags=re.I)

# collapse whitespace and stray leading punctuation left behind by removed words
text = re.sub(r'[ \t]{2,}', ' ', text)
lines = [line.strip() for line in text.splitlines()]
lines = [re.sub(r'^[,.…\s]+', '', line) for line in lines]
text = '\n'.join(lines)
text = re.sub(r'\n{3,}', '\n\n', text)

print(text)
