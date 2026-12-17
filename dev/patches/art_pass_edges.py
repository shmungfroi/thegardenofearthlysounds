"""Art pass, 18 Dec 2026 (framework items S6, S5 and 15a; Justin, 12 Dec: 'go with recommends and show me previews individually for approval';
18 Dec: '1 push. 2 hide the footer. 3 yes').
S6: the map's left bound (150) cut the keyboard spire, which starts at 123. On a phone its left 7 px were off screen at home; on an upright iPad 12 px;
and at every size the spire's left edge could not be brought into view once zoomed in. The bound now takes in the leftmost spire with 4 screen px to spare.
Spire names in the strip are held on screen: a name that would run off the edge or into its neighbour slides sideways, as long as its middle stays
over its own spire and no name that showed before is lost; otherwise it is hidden as before. Names are 6 px apart and drawn over the next band.
Lit lantern names and event views (time line, event line, links, frame) keep the left limit they had.
S5: on a phone a sheet ends with 24 px of room, so its last line stands clear of the tool bar when scrolled to the end.
15a: the footer rests (fades out) while a sheet is open; the sheet's height is then set by the minimap alone.
Edits src/template.html. Idempotent. The nurserytest replays it with --base (each group of edits all or nothing)."""
import sys, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / 'src/template.html'
BASE = '--base' in sys.argv
EDITS = [
 # the phone's left bound
 ("B[2] += 30 + WROOM;      /* room for the garden wall",
  "B[2] += 30 + WROOM; const BL0 = B[0]; B[0] -= Math.max(0, B[0] - Math.min(...Object.values(LAY.fams).map(q => q.x0))) + Math.round(4 * (B[2] - B[0]) / innerWidth);      /* art pass, 18 Dec 2026: the leftmost spire stands whole on screen and can be reached when zoomed in */      /* room for the garden wall"),
 # lit names keep the left limit they had (the widened phone bound is for the spire, not for names)
 ("(p.x < ENCX - 300 && p.x > B[0] + 300)", "(p.x < ENCX - 300 && p.x > BL0 + 300)"),
 ("under = B[0] + 3 / k - (o.p.x", "under = BL0 + 3 / k - (o.p.x"),
 # the name sits in a span so it can slide inside its band
 ("FAMS.forEach(f => { const d = el('div', 'fam disp', $('#fams'), FN(f)); d.style.color",
  "FAMS.forEach(f => { const d = el('div', 'fam disp', $('#fams')); el('span', '', d, FN(f)); d.style.color"),
 (".fam.n{font-size:9.5px;letter-spacing:.8px}",
  ".fam.n{font-size:9.5px;letter-spacing:.8px} #fams{position:absolute;left:0;top:0;width:0;height:0;z-index:4} #fams .fam{z-index:auto} .fam>span{position:relative;z-index:1}      /* a name that slides past its band is drawn over the next band, not under it */"),
 # the strip: names held on screen
 ("""  let lastR = -1e9; FAMS.forEach(F => { const d = FAMEL[F], a = Math.max(ox, ox + sx(LAY.fams[F].x0)), b = Math.min(right, ox + sx(LAY.fams[F].x1)); if (b - a < 24) { d.style.display = 'none'; return; }
    d.style.display = ''; d.style.left = a + 'px'; d.style.width = (b - a) + 'px'; d.classList.toggle('cur', F === f);
    const mid = (a + b) / 2, fit = n => { const w = famW(F, n); return mid - w / 2 >= ox + 2 && mid + w / 2 <= right - 2 && mid - w / 2 >= lastR + 5 ? mid + w / 2 : null; };      /* art pass, 10 Dec 2026 */
    let n = b - a < 9.5 * FN(F).length, r = fit(n); if (r == null && !n) { n = true; r = fit(true); }
    d.classList.toggle('n', n); if (r == null) { d.style.display = 'none'; return; } lastR = r; });
""",
  """  const fb = {}; FAMS.forEach(F => { const d = FAMEL[F], a = Math.max(ox, ox + sx(LAY.fams[F].x0)), b = Math.min(right, ox + sx(LAY.fams[F].x1)); if (b - a < 24) { d.style.display = 'none'; return; }
    d.style.display = ''; d.style.left = a + 'px'; d.style.width = (b - a) + 'px'; d.classList.toggle('cur', F === f); fb[F] = [a, b]; });
  /* art pass, 10 and 18 Dec 2026: no name touches its neighbour or the screen edge. A name may slide sideways to stay on screen while its middle stays over its own spire;
     the sliding lay-out is used only when it loses no name the centred one shows */
  const strip = slide => { let lastR = -1e9; const out = {}; FAMS.forEach(F => { if (!fb[F]) return; const a = fb[F][0], b = fb[F][1], mid = (a + b) / 2, lo = Math.max(ox + 2, lastR + 6);
    const fit = n => { const w = famW(F, n), c = mid - w / 2, l = slide ? Math.max(lo, Math.min(right - 2 - w, c)) : c; return l >= lo && l + w <= right - 2 && l + w / 2 >= a && l + w / 2 <= b ? [n, l, w, l - c] : null; };
    const n = b - a < 9.5 * FN(F).length, r = fit(n) || (n ? null : fit(true)); if (r) { out[F] = r; lastR = r[1] + r[2]; } }); return out; };
  const S0 = strip(false), S1 = strip(true), SS = Object.keys(S0).every(F => S1[F]) ? S1 : S0;
  FAMS.forEach(F => { if (!fb[F]) return; const d = FAMEL[F], r = SS[F]; if (!r) { d.classList.add('n'); d.style.display = 'none'; return; } d.classList.toggle('n', r[0]); d.firstChild.style.left = r[3] + 'px'; });
"""),
 # the phone sheet's last line
 ("  .sheet{left:0;right:0;top:auto;bottom:var(--bar);width:auto;max-height:72dvh;border-radius:16px 16px 0 0;border:1px solid #3a3222;border-bottom:0}",
  "  .sheet{left:0;right:0;top:auto;bottom:var(--bar);width:auto;max-height:72dvh;border-radius:16px 16px 0 0;border:1px solid #3a3222;border-bottom:0;padding-bottom:24px}"),
 # 15a (Justin, 18 Dec: "hide the footer"): the footer rests while a sheet is open
 (" body.pinned #foot{opacity:0;pointer-events:none}", " body.pinned #foot,body.sheeton #foot{opacity:0;pointer-events:none}"),
 ("function fitSheet() { if (!sheet.classList.contains('open')) return;", "function fitSheet() { document.body.classList.toggle('sheeton', sheet.classList.contains('open')); if (!sheet.classList.contains('open')) return;"),
 ("let low = 20; ['#foot', '.mm'].forEach(q =>", "let low = 20; ['.mm'].forEach(q =>"),
 ("function closeSheet() { sheet.classList.remove('open');", "function closeSheet() { sheet.classList.remove('open'); document.body.classList.remove('sheeton');"),
]
t = open(P, encoding='utf-8').read(); done = 0
if BASE and 'function famW(' not in t:      # the nurserytest base still has the strip as it was before 10 Dec: bring it to the 10 Dec form first, so the base and the build lay the strip out alike
    FAMW = "const FW = {}; function famW(F, n) { const k = F + (n ? 1 : 0); if (FW[k] == null) { const d = FAMEL[F], was = d.classList.contains('n'); d.classList.toggle('n', n); const g = document.createRange(); g.selectNodeContents(d); FW[k] = g.getBoundingClientRect().width; d.classList.toggle('n', was); } return FW[k]; }\nif (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { for (const k in FW) delete FW[k]; chrome(); });\n"
    OLDSTRIP = """  FAMS.forEach(F => { const d = FAMEL[F], a = Math.max(ox, ox + sx(LAY.fams[F].x0)), b = Math.min(right, ox + sx(LAY.fams[F].x1)); if (b - a < 24) { d.style.display = 'none'; return; }
    d.style.display = ''; d.style.left = a + 'px'; d.style.width = (b - a) + 'px'; d.classList.toggle('n', b - a < 9.5 * FN(F).length); d.classList.toggle('cur', F === f); });
"""
    if t.count(OLDSTRIP) == 1 and t.count('\nfunction chrome() {\n') == 1:
        t = t.replace(OLDSTRIP, EDITS[5][0]).replace('\nfunction chrome() {\n', '\n' + FAMW + 'function chrome() {\n')
for name, group in (('the left bound', EDITS[:3]), ('the strip', EDITS[3:6]), ('the phone sheet', EDITS[6:7]), ('the footer', EDITS[7:])):      # each group is all or nothing: its edits lean on each other
    if BASE and any(new not in t and t.count(old) != 1 for old, new in group):
        print('art_pass_edges: %s: an anchor is not in the base, group skipped' % name); continue      # the base keeps its older strip code; the map itself is what the nurserytest compares
    for old, new in group:
        if new in t: continue
        if t.count(old) != 1: raise SystemExit('art_pass_edges: anchor found %d times: %s' % (t.count(old), old[:60]))
        t = t.replace(old, new); done += 1
# event views keep the left limit they had (independent check S2, 18 Dec): the time line, an event's line and links, and its frame
if 'const BL0 = B[0];' in t:
    L = t.split('\n'); starts = ("const gTime = document.createElementNS(SVGNS, 'line');", "  mk('line', {x1: B", "  to.forEach(i => { const p = LAY.nodes[i], mx = (B", "  const xs = to.map(i => LAY.nodes[i].x).concat([B")
    for i, l in enumerate(L):
        if l.startswith(starts) and 'B[0]' in l: L[i] = l.replace('B[0]', 'BL0'); done += 1
    t = '\n'.join(L)
open(P, 'w', encoding='utf-8').write(t)
print('art_pass_edges: %d edit(s) applied' % done if done else 'art_pass_edges: already applied')
