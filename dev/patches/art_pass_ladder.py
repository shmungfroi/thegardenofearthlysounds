"""Art pass, 13 Dec 2026 (decision 8, Justin: 'I don't want to sacrifice width ... the ladder is a floating box that disappears when slightly static'):
on a laptop and an iPad (761 px and wider) the zoom ladder rests out of sight. It appears when the pointer moves over the map or the ladder,
on a click, tap, wheel or key press, and while it has focus or the pointer is on it; it fades after 2.6 s of stillness.
No width is reserved for it any more: zoomRoom() returns 0 (except under 1050 px), so the garden and the wall use the whole map. Phones keep their floating pair.
src/template.html only. nurserytest replays it on its base (zoomRoom is absent there: skipped with --base). Idempotent."""
import sys, pathlib
BASE = '--base' in sys.argv
P = pathlib.Path(__file__).resolve().parents[2] / 'src/template.html'
t = open(P, encoding='utf-8').read()
if 'ladder-rest' in t:
    print('art_pass_ladder: already applied'); sys.exit(0)
ZOLD = "function zoomRoom() { const z = document.getElementById('zin'), b = z && z.closest('.pm'), r = svg.getBoundingClientRect(); const q = b && (b.parentElement || b).getBoundingClientRect(); return q && q.width && q.left > r.left ? Math.max(0, Math.round(r.right - q.left + 8)) : 0; }"
ZNEW = ZOLD.replace("function zoomRoom() { const z", "function zoomRoom() { if (innerWidth >= 1050) return 0; const z") + "      /* the ladder rests out of sight, so the map keeps its whole width; under 1050 px keeps the old room (art pass, 13 Dec 2026) */"
CSS_OLD = "border-radius:14px;padding:8px;z-index:5}\nbody.pan .ladder{right:438px}"
CSS_NEW = CSS_OLD + "\n@media (min-width:761px){.ladder{transition:opacity .35s} .ladder:not(.on):not(:focus-within){opacity:0;pointer-events:none}}      /* ladder-rest: out of sight when still (art pass, 13 Dec 2026) */"
JS_OLD = "$('#zin').onclick = () => goLevel(level() + 1);"
JS_NEW = ("/* the ladder rests out of sight on a laptop or iPad: it shows on any movement over the map, a click, tap, wheel or key, and fades after 2.6 s of stillness (art pass, 13 Dec 2026) */\n"
 "(() => { const L = document.querySelector('.ladder'); if (!L) return; let tm = 0; const rest = () => { if (L.matches(':hover') || L.contains(document.activeElement)) { tm = setTimeout(rest, 1200); return; } L.classList.remove('on'); };\n"
 "  const show = () => { if (innerWidth < 761) return; L.classList.add('on'); clearTimeout(tm); tm = setTimeout(rest, 2600); };\n"
 "  document.addEventListener('pointermove', e => { if (e.target.closest && e.target.closest('#map,.ladder')) show(); }, {passive: true});\n"
 "  document.addEventListener('pointerdown', show, {passive: true}); document.addEventListener('wheel', show, {passive: true}); document.addEventListener('keydown', show); })();\n" + JS_OLD)
for old, new in ((CSS_OLD, CSS_NEW), (JS_OLD, JS_NEW), (ZOLD, ZNEW)):
    if BASE and t.count(old) == 0: continue
    assert t.count(old) == 1, ('anchor', old[:70], t.count(old))
    t = t.replace(old, new)
open(P, 'w', encoding='utf-8').write(t)
print('art_pass_ladder: applied')
