#!/usr/bin/env python3
"""Release identity (29 Nov 2026, ChatGPT review T04). Run by build.sh after vtag.py.
Writes <meta name="garden-version" content="<VERSION file> · build <hash>"> into index.html.
The build hash is the first 7 characters of the sha256 of index.html with this meta blanked; index.html already
carries a content hash of every local script (vtag.py), so the hash changes whenever the page or its data changes,
and the same files always give the same hash. Bump VERSION (YYYY.MM.DD) on each push to main."""
import hashlib, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
p = os.path.join(ROOT, 'index.html')
rel = open(os.path.join(ROOT, 'VERSION'), encoding='utf-8').read().strip()
s = open(p, encoding='utf-8').read()
META = re.compile(r'<meta name="garden-version" content="[^"]*">')
blank = '<meta name="garden-version" content="">'
s = META.sub(blank, s) if META.search(s) else s.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + blank, 1)
h = hashlib.sha256(s.encode('utf-8')).hexdigest()[:7]
s = s.replace(blank, f'<meta name="garden-version" content="{rel} · build {h}">', 1)
open(p, 'w', encoding='utf-8').write(s)
print(f'version: {rel} · build {h}')
