#!/bin/sh
# Verify determinism: run twice, outputs must be byte-identical, and the
# entry must be 1-240 chars.
set -e
cd "$(dirname "$0")"
python3 main.py /tmp/entry-a.txt
python3 main.py /tmp/entry-b.txt
cmp /tmp/entry-a.txt /tmp/entry-b.txt
python3 -c "
text = open('/tmp/entry-a.txt', encoding='utf-8').read()
assert 1 <= len(text) <= 240, len(text)
assert text.strip()
print(f'OK: {len(text)} chars')
print(text)
"
