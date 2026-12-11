"""Art pass, 12 Dec 2026 (Justin: decisions 1-5 'go with recommends'): every name field asks for a made-up name, not a real one.
The ask is a visible small line under the field (jr-small); the placeholders that invited a first name are emptied; the downloaded
glossary file no longer carries the name. Wording is Justin's [JUSTIN TO WORD]; the starting text is the framework's.
Edits src/template.html and the two patch sources that inline into it (mg.js, nz.js). Idempotent.
The nurserytest replays it on its pre-Nursery base with --base (the base has no Nursery field and no patch sources: those edits are skipped),
so the journey editor and My glossary keep the same element counts on both sides."""
import sys, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
BASE = '--base' in sys.argv
ASK = "Choose a name for yourself. Please don't use your real name."
JR = ("  const by = H('input', 'jr-by', P); by.placeholder = 'Your name (optional; a first name is enough)';",
      "  const by = H('input', 'jr-by', P); by.placeholder = '';")
JR2 = ("by.oninput = () => { j.by = by.value; saveJ(); };",
       "by.oninput = () => { j.by = by.value; saveJ(); }; H('p', 'jr-small jr-nameask', P, \"" + ASK + "\");")
MG1 = ("nm.maxLength = 40; nm.placeholder = 'A first name is enough';", "nm.maxLength = 40; nm.placeholder = '';")
MG2 = ("  el('p', 'lnote mg-namenote', kp, 'Your name goes into links and sheets you share.');",
       "  el('p', 'lnote mg-namenote mg-nameask', kp, \"" + ASK + "\");\n  el('p', 'lnote mg-namenote', kp, 'Your name goes into links and sheets you share.');")
MG3 = ("const fn = ((g.by ? g.by + '-' : '') + 'glossary').replace(", "const fn = ('glossary').replace(")
NZ1 = ("nm.placeholder = 'First name and initial, or a pen name'; nm.autocomplete = 'off';", "nm.placeholder = ''; nm.autocomplete = 'off'; el('p', 'jr-small nz-nameask', box, \"" + ASK + "\");")
FILES = {
  'src/template.html': [JR, JR2, MG1, MG2, MG3, NZ1],
  'dev/patches/myglossary/mg.js': [MG1, MG2, MG3],
  'dev/patches/nursery/nz.js': [NZ1],
}
for f, edits in FILES.items():
    p = R / f
    if BASE and not p.exists(): continue
    t = p.read_text(encoding='utf-8'); n = 0
    for old, new in edits:
        if new in t: continue
        if BASE and t.count(old) == 0: continue
        assert t.count(old) == 1, (f, old[:60], t.count(old))
        t = t.replace(old, new); n += 1
    p.write_text(t, encoding='utf-8'); print(f, 'edits applied:', n)
