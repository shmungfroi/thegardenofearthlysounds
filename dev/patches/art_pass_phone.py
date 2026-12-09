"""Art pass, 9 Dec 2026: on a phone the garden wall's gates are a finger's size and the wall stands clear of the screen edge.
The change itself is already in src/template.html on main; this script exists so the nurserytest can replay it on its pre-Nursery base
(a map change that is not the Nursery's must be replayed there, or the phone's rest map differs). Idempotent: skips if already applied.
Run it after encounters.py --base, which draws the wall."""
import sys, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / 'src/template.html'
t = open(P, encoding='utf-8').read()
EDITS = [
    ("const B = LAY.bounds; B[2] += 30;      /* room for the garden wall and its gates (Encounters) */",
     "const B = LAY.bounds, WROOM = innerWidth < 760 ? Math.round(26 * (B[2] + 30 - B[0]) / innerWidth) : 0; B[2] += 30 + WROOM;      /* room for the garden wall and its gates (Encounters); on a phone, a gate's width in screen pixels (art pass, 9 Dec 2026) */"),
    ("const ENCX = B[2] - 16,", "const ENCX = B[2] - 16 - WROOM,"),
    ("m = Math.max(.6, Math.min(1.15, k / .6)), sep = 11.5 * m / k,",
     "m = innerWidth < 760 ? Math.max(1.3, Math.min(1.5, k / .6)) : Math.max(.6, Math.min(1.15, k / .6)), sep = 11.5 * m / k,"),
]
if 'WROOM' in t:
    print('art_pass_phone: already applied'); sys.exit(0)
for old, new in EDITS:
    assert t.count(old) == 1, ('anchor', old[:60], t.count(old))
    t = t.replace(old, new)
open(P, 'w', encoding='utf-8').write(t)
print('art_pass_phone: applied')
