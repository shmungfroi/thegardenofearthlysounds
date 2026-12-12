"""Art pass, 12 Dec 2026 (decision 8b, Justin 'go with recommends', preview to approve): on a laptop and an iPad the zoom ladder has its own
column at the map's right edge. The map is that much narrower, so nothing is drawn behind the ladder. Phones keep the floating pair.
CSS only, in src/template.html. A map-size change, so nurserytest replays it on its base with --base (the base lacks the hint and Return pill
rules, so those edits are skipped there). Under 1050 px with a card open there is no room for a column: the ladder floats as before. Idempotent."""
import sys, pathlib
BASE = '--base' in sys.argv
P = pathlib.Path(__file__).resolve().parents[2] / 'src/template.html'
t = open(P, encoding='utf-8').read()
EDITS = [
 ("--rail:64px;--gut:146px;--top:56px}", "--rail:64px;--gut:146px;--top:56px;--lad:LADPX}"),
 ("#map{position:absolute;left:calc(var(--rail) + var(--gut));top:var(--top);width:calc(100vw - var(--rail) - var(--gut));",
  "#map{position:absolute;left:calc(var(--rail) + var(--gut));top:var(--top);width:calc(100vw - var(--rail) - var(--gut) - var(--lad));"),
 ("body.pan #map{width:calc(100vw - var(--rail) - var(--gut) - 420px)}", "body.pan #map{width:calc(100vw - var(--rail) - var(--gut) - var(--lad) - 420px)} @media (max-width:1049px){body.pan{--lad:0px}}"),
 ("  :root{--rail:0px;--gut:0px;--top:50px;--bar:90px}", "  :root{--rail:0px;--gut:0px;--top:50px;--bar:90px;--lad:0px}"),
 ("#hint{position:absolute;left:calc(50% + (var(--rail) + var(--gut)) / 2 - 80px);", "#hint{position:absolute;left:calc(50% + (var(--rail) + var(--gut) - var(--lad)) / 2);"),
 ("max-width:calc(100vw - var(--rail) - var(--gut) - 290px);text-align:center;background:#15120b", "max-width:calc(100vw - var(--rail) - var(--gut) - var(--lad) - 40px);text-align:center;background:#15120b"),
 ("#retw{position:absolute;left:calc(50% + (var(--rail) + var(--gut)) / 2);", "#retw{position:absolute;left:calc(50% + (var(--rail) + var(--gut) - var(--lad)) / 2);"),
 ("max-width:calc(100vw - 32px - var(--rail) - var(--gut));background:", "max-width:calc(100vw - 32px - var(--rail) - var(--gut) - var(--lad));background:"),
]
LAD = '126px'
if '--lad:' in t:
    print('art_pass_ladder: already applied'); sys.exit(0)
for old, new in EDITS:
    if BASE and t.count(old) == 0: continue
    assert t.count(old) == 1, ('anchor', old[:70], t.count(old))
    t = t.replace(old, new.replace('LADPX', LAD))
open(P, 'w', encoding='utf-8').write(t)
print('art_pass_ladder: applied', LAD)
