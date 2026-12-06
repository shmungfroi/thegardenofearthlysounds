"""Fixes from the independent check of 6 Dec 2026 (Should 4): the phone star key shows only near the Now storey, as the desktop key does. Idempotent."""
import sys, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / 'src/template.html'
t = open(P, encoding='utf-8').read()
MARK = '/* phone star key near the Now storey only (6 Dec 2026) */'
if MARK in t: print('build_2026_12_06_fixes: already applied'); sys.exit(0)
OLD = "body.nzon #skb,body.nzon #skpop,body.walking #skb,body.walking #skpop,body.jmode #skb,body.jmode #skpop{display:none}"
assert t.count(OLD) == 1, ('skb anchor', t.count(OLD))
t = t.replace(OLD, OLD + " " + MARK + " body:not(.starnear) #skb,body:not(.starnear) #skpop{display:none}")
O2 = "document.body.classList.toggle('starnear', view.k >= 2.4);"
assert t.count(O2) == 1, ('starnear anchor', t.count(O2))
t = t.replace(O2, O2 + " if (view.k < 2.4) skShut();")
open(P, 'w', encoding='utf-8').write(t); print('build_2026_12_06_fixes: applied')
