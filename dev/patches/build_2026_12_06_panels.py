"""Rail panels (Justin, 6 Dec 2026 13:47: "proposalas approved and lenses should stay open when clicking around, but include a close x").
1. Every open rail panel carries a Close x at its top right (the same x the glossary term pages use).
2. A click or tap on the map closes an open panel (a drag to pan does not). The Lenses panel stays open.
Idempotent: asserts its anchor once; skips if already applied."""
import sys, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / 'src/template.html'
t = open(P, encoding='utf-8').read()
MARK = '/* panels-x-and-map-close (6 Dec 2026) */'
if MARK in t:
    print('build_2026_12_06_panels: already applied'); sys.exit(0)
OLD = "function closeSheet() { sheet.classList.remove('open'); document.querySelectorAll('.rail button').forEach(b => b.classList.remove('on')); }"
assert t.count(OLD) == 1, ('closeSheet anchor', t.count(OLD))
NEW = OLD + "\n" + MARK + """
(() => {      /* every open panel keeps a Close x as its first child, however its builder redraws it */
  const addX = () => { if (!sheet.classList.contains('open') || sheet.querySelector(':scope > .tp-x')) return;
    const x = document.createElement('button'); x.className = 'tp-x'; x.type = 'button'; x.textContent = '\\u00d7'; x.setAttribute('aria-label', 'Close'); x.title = 'Close';
    x.onclick = ev => { ev.stopPropagation(); const k = sheet.dataset.kind; closeSheet(); const b = k && document.querySelector('.rail button[data-sheet="' + k + '"]'); if (b) b.focus({preventScroll: true}); };
    sheet.insertBefore(x, sheet.firstChild); };
  new MutationObserver(addX).observe(sheet, {childList: true, attributes: true, attributeFilter: ['class']});
  /* a click or tap on the map (not a drag) closes an open panel; Lenses stays open so lenses can be compared while exploring */
  svg.addEventListener('click', () => { if (moved) return; if (sheet.classList.contains('open') && sheet.dataset.kind !== 'lenses') closeSheet(); }, true);
})();"""
t = t.replace(OLD, NEW)
CSS_OLD = ".sheet .nz-jump:hover{border-color:#3d5a2c;color:#c4ebad;background:none}"
if t.count(CSS_OLD) == 1:      # the Nursery's jump button exists only after nursery.py; the nurserytest base has none
  t = t.replace(CSS_OLD, CSS_OLD + "\n.sheet .nz-jump{right:46px} /* clear of the panel's Close x */")
open(P, 'w', encoding='utf-8').write(t)
print('build_2026_12_06_panels: applied')
