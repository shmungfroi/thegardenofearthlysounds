"""Art pass, 13 Dec 2026 (decisions 9 p1, 10b, 11a; Justin 'go with recommends, preview each'): the garden wall's gates.
- Arch size: 8.3 x 12 px (scale 1.15) on a phone as on a laptop; one shape, one size.
- Tap area: 44 x 24 px on a phone, 24 x 24 on a laptop, never taller than the gap to the next gate, so no two tap areas overlap.
  On a phone gates closer than 24 px apart gather into one numbered gate (it opens as you come closer), so a finger always has its own lane.
- The + and - pair slides left, clear of the gate lane, while the wall is on the screen (phone).
src/template.html only; the nurserytest replays it on its base after art_pass_phone.py. Idempotent."""
import sys, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / 'src/template.html'
t = open(P, encoding='utf-8').read()
if 'encHit(' in t:
    print('art_pass_gates: already applied'); sys.exit(0)
OLDC = "z._m = null; z.lastChild.textContent = ''; z.removeAttribute('aria-label'); z.removeAttribute('transform'); }"
NEWC = "z._m = null; z.lastChild.textContent = ''; z.removeAttribute('aria-label'); z.removeAttribute('transform'); z.querySelector('.hitc').setAttribute('x', -9); z.querySelector('.hitc').setAttribute('y', -9); z.querySelector('.hitc').setAttribute('width', 18); z.querySelector('.hitc').setAttribute('height', 18); }"
EDITS = [
 ("const k = view.k, m = innerWidth < 760 ? Math.max(1.3, Math.min(1.5, k / .6)) : Math.max(.6, Math.min(1.15, k / .6)), sep = 11.5 * m / k, on = ekey",
  "const k = view.k, ph = innerWidth < 760, m = ph ? 1.15 : Math.max(.6, Math.min(1.15, k / .6)), sep = (ph ? 24 : 11.5 * m) / k, on = ekey"),
 ("const put = (g, y) => g.setAttribute('transform', `translate(${ENCX},${y}) scale(${m / k})`), clear",
  "const put = (g, y) => { g.setAttribute('transform', `translate(${ENCX},${y}) scale(${m / k})`); encHit(g, m, ph, sep * k); }, clear"),
 ("  if (on) { on.g.style.display = ''; on.g.classList.add('on'); put(on.g, on.wy); } }\nfunction encNear(G)",
  "  if (on) { on.g.style.display = ''; on.g.classList.add('on'); put(on.g, on.wy); }\n"
  "  const L = document.querySelector('.ladder'); if (L) { const wx = ENCX * k + view.tx; L.style.right = ph && wx > 0 && wx < aw + 30 ? Math.min(Math.max(8, Math.round(innerWidth - wx + 28)), Math.max(8, innerWidth - L.offsetWidth - 8)) + 'px' : ''; } }      /* the + and - pair slides clear of the gate lane while the wall is on the screen (art pass, 13 Dec 2026) */\n"
  "function encHit(g, m, ph, gap) { const h = g.querySelector('.hitc'); if (!h) return; const w = ph ? 44 : 24, ht = Math.min(24, Math.max(8, gap)); h.setAttribute('x', -w / 2 / m); h.setAttribute('y', -ht / 2 / m); h.setAttribute('width', w / m); h.setAttribute('height', ht / m); }      /* tap area: 44 x 24 px on a phone, 24 x 24 on a laptop, no taller than the gap to the next gate (art pass, 13 Dec 2026) */\nfunction encNear(G)"),
 (OLDC, NEWC),
 ("  .ladder{right:8px;bottom:calc(var(--bar) + 10px);padding:5px;border-radius:12px}", "  .ladder{right:8px;bottom:calc(var(--bar) + 10px);padding:5px;border-radius:12px;transition:right .25s}"),
]
for old, new in EDITS:
    assert t.count(old) == 1, ('anchor', old[:70], t.count(old))
    t = t.replace(old, new)
open(P, 'w', encoding='utf-8').write(t)
print('art_pass_gates: applied')
