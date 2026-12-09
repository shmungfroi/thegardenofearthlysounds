"""Art pass, 10 Dec 2026: the left sheet starts below the spire-name strip (the sheet's runtime max-height is set in JS and is not replayed).
The change itself is already in src/template.html; this script exists so the nurserytest can replay it on its pre-Nursery base. Idempotent."""
import sys, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / 'src/template.html'
t = open(P, encoding='utf-8').read()
OLD = ".sheet{position:absolute;left:var(--rail);top:var(--top);width:300px;max-height:calc(100% - var(--top) - 20px);"
NEW = ".sheet{position:absolute;left:var(--rail);top:calc(var(--top) + 34px);width:300px;max-height:calc(100% - var(--top) - 54px);"
if NEW in t:
    print('art_pass_sheet: already applied'); sys.exit(0)
assert t.count(OLD) == 1, ('anchor', t.count(OLD))
open(P, 'w', encoding='utf-8').write(t.replace(OLD, NEW))
print('art_pass_sheet: applied')
