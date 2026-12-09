"""Art pass, 10 Dec 2026: the garden wall stays clear of the zoom box at the home view, lit names stay inside the map's edges, and a framed
lantern leaves the spire-name strip clear. Replays those map changes on the nurserytest's pre-Nursery base (a non-Nursery map change must be
replayed there). The text below is copied from src/template.html. Idempotent: skips if already applied. Run after art_pass_phone.py."""
import sys, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / 'src/template.html'
t = open(P, encoding='utf-8').read()
if 'function ladderTop' in t:
    print('art_pass_fit: already applied'); sys.exit(0)
def swap(old, new):
    global t
    assert t.count(old) == 1, ('anchor', old[:70], t.count(old))
    t = t.replace(old, new)
WL = "/* a lantern name near the wall steps left so it never runs over the wall or a gate, however much a lit name is enlarged (art pass, 9 Dec 2026) */\nlet WL = null;\nfunction wallLabels(s) { try { if (!WL) { WL = []; document.querySelectorAll('#map .fm').forEach(g => { const p = LAY.nodes[g.dataset.id], ts = [...g.querySelectorAll('text')]; if (!p || !ts.length || (p.x < ENCX - 300 && p.x > B[0] + 300)) return; let r = -1e9, l = 1e9; ts.forEach(t => { const q = t.getBBox(); r = Math.max(r, q.x + q.width); l = Math.min(l, q.x); }); WL.push({g, p, ts, r, l}); }); }\n  const k = view.k, m = innerWidth < 760 ? Math.max(1.3, Math.min(1.5, k / .6)) : Math.max(.6, Math.min(1.15, k / .6)), room = ENCX - 7.5 * m / k - 4;\n  WL.forEach(o => { const lit = o.g.classList.contains('on') || o.g.classList.contains('me') || o.g.classList.contains('rtn') ? s : 1, over = o.p.x + (o.r - o.p.x) * lit - room, under = B[0] + 3 / k - (o.p.x + (o.l - o.p.x) * lit); const tr = over > 0 ? 'translate(' + (-over / lit).toFixed(2) + ',0)' : under > 0 ? 'translate(' + (under / lit).toFixed(2) + ',0)' : ''; if (o.tr === tr) return; o.tr = tr; o.ts.forEach(t => { if (tr) t.setAttribute('transform', tr); else t.removeAttribute('transform'); }); }); } catch (e) { /* labels stay where the map put them */ } }\n"
ZR = "/* when zoomed in, the right-hand edge of the map (the garden wall) can be brought clear of the zoom box (art pass, 9 Dec 2026) */\nfunction zoomRoom() { const z = document.getElementById('zin'), b = z && z.closest('.pm'), r = svg.getBoundingClientRect(); const q = b && (b.parentElement || b).getBoundingClientRect(); return q && q.width && q.left > r.left ? Math.max(0, Math.round(r.right - q.left + 8)) : 0; }\nfunction ladderTop() { const l = document.querySelector('.ladder'), r = svg.getBoundingClientRect(); return l && l.getClientRects().length ? l.getBoundingClientRect().top - r.top - 8 : Infinity; }\n"
CLAMP = "function clamp(v) {\n  v.k = Math.max(KMIN(), Math.min(KMAX, v.k));\n  const mw = (B[2] - B[0]) * v.k, mh = (B[3] - B[1]) * v.k;\n  v.ty = mh <= ah ? (ah - mh) / 2 - B[1] * v.k : Math.min(-B[1] * v.k, Math.max(ah - B[3] * v.k, v.ty));\n  if (mw <= aw) { const c = (aw - mw) / 2 - B[0] * v.k, zr = innerWidth < 760 ? 0 : zoomRoom(); v.tx = zr && c + B[2] * v.k > aw - zr && v.ty + LAY.ground * v.k > ladderTop() ? Math.max(-B[0] * v.k, aw - zr - B[2] * v.k) : c; }      /* the wall's foot stays clear of the zoom box */\n  else v.tx = Math.min(-B[0] * v.k, Math.max(aw - B[2] * v.k - zoomRoom(), v.tx));\n  return v; }\n"
MEASURE = "function measure() { const r = svg.getBoundingClientRect(); aw = r.width; ah = r.height; const W = B[2] - B[0], H = B[3] - B[1]; fitK = Math.min(aw / W, ah / H);\n  const zr = innerWidth < 760 ? 0 : zoomRoom(); if (zr && (aw + W * fitK) / 2 > aw - zr && (ah - H * fitK) / 2 - B[1] * fitK + LAY.ground * fitK > ladderTop()) fitK = Math.min(fitK, (aw - zr) / W); }      /* the wall's foot would stand behind the zoom box: the garden fits to the left of it (art pass, 10 Dec 2026) */\n"
FRAME = 'function frameNet(id, withPanel) {           // the form with every form it connects to, as large as fits\n  const ids = web(id), pr = reachPts(id), xs = ids.map(j => LAY.nodes[j].x).concat(pr.map(p => p[0])), ys = ids.map(j => LAY.nodes[j].y).concat(pr.map(p => p[1]));\n  let x0 = Math.min(...xs) - 45, x1 = Math.max(...xs) + 45; const y0 = Math.min(...ys) - 18, y1 = Math.max(...ys) + 14;\n  const avail = withPanel ? aw : aw, STRIP = 30, K = (a, b) => Math.max(KMIN(), Math.min(6, avail / (b - a), (ah - 60 - STRIP) / (y1 - y0))); let k = K(x0, x1);\n  const bx0 = x0, bx1 = x1; for (let i = 0; i < 2; i++) { const ex = Math.min(90, Math.max(0, 70 / k - 45)); x0 = bx0 - ex; x1 = bx1 + ex; k = K(x0, x1); }      /* a lit name reaches about 70 px either side: far out, 45 map units is less than that; the spire-name strip covers the top 28 px of the map */\n  flyTo(k, (x0 + x1) / 2, (y0 + y1) / 2 + 6 - STRIP / (2 * k)); }\n'
OLD_MEASURE = "function measure() { const r = svg.getBoundingClientRect(); aw = r.width; ah = r.height; fitK = Math.min(aw / (B[2] - B[0]), ah / (B[3] - B[1])); }\n"
i = t.index('function clamp(v) {'); j = t.index('\n  return v; }', i) + len('\n  return v; }')
OLD_CLAMP = t[i:j]
i = t.index('function frameNet(id, withPanel) {'); j = t.index('function spotlight(id)', i)
OLD_FRAME = t[i:j]
swap(OLD_MEASURE, MEASURE)
swap('const KMAX = 14, KMIN = () => fitK * .9;', WL + 'const KMAX = 14, KMIN = () => fitK * .9;')
swap(OLD_CLAMP, ZR + CLAMP.rstrip('\n'))
swap(OLD_FRAME, FRAME)
swap("g.setAttribute('transform', s > 1 ? `translate(${p.x},${p.y}) scale(${s}) translate(${-p.x},${-p.y})` : ''); });\n  const sb = ",
     "g.setAttribute('transform', s > 1 ? `translate(${p.x},${p.y}) scale(${s}) translate(${-p.x},${-p.y})` : ''); });\n  wallLabels(s);\n  const sb = ")
open(P, 'w', encoding='utf-8').write(t)
print('art_pass_fit: applied')
