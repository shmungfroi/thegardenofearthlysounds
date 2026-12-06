"""Encounters: fixes from the independent check of 6 Dec 2026 (CHECK-encounters.md). Must 1; Shoulds 1-3. Idempotent; asserts every old string."""
import sys, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
P = R / 'gx_data.js'; t = P.read_text(encoding='utf-8')
E = [
 ('The earliest evidence of the lute in Spain is from the 800s.', 'The earliest evidence of the ʿūd in Spain is from the 800s.'),
 ('Al-Andalus was the part of medieval Spain and Portugal under Muslim rule.', 'Al-Andalus was the part of the Iberian Peninsula (today’s Spain and Portugal) under Muslim rule, from 711 to 1492; its borders moved many times over those centuries.'),
 ('Bartók argued in 1931 that Romani musicians had only adapted Hungarian material.', 'Bartók answered him in 1931 with an essay, “Gypsy Music or Hungarian Music?”, arguing against Liszt’s view.'),
 ('Riley, In C, first performed 1964: before either contact.', 'Riley, In C, first performed 1964: before Riley met Pran Nath.'),
 ('These teachers shaped how it developed, not how it started.', 'These meetings came after it had begun.'),
]
DATA_DONE = all(n in t and o not in t for o, n in E)
for o, n in ([] if DATA_DONE else E):
    assert t.count(o) == 1, ('anchor', t.count(o), o[:50]); t = t.replace(o, n)
P.write_text(t, encoding='utf-8'); print('encounters_fixes: data', 'already applied' if DATA_DONE else 'applied')
# Could 2: two lines the Encounters patch touched still end in a // comment (the known trap); make them /* */
T = R / 'src/template.html'; s = T.read_text(encoding='utf-8')
C = [("/* room for the garden wall and its gates (Encounters) */     // the sheet's edges: the view never leaves them",
      "/* room for the garden wall and its gates (Encounters) */     /* the sheet's edges: the view never leaves them */"),
     ("const i = count[id] = (count[id] || 0) + 1;      // a dashed ring: about this music, made without its people",
      "const i = count[id] = (count[id] || 0) + 1;      /* a dashed ring: about this music, made without its people */")]
for o, n in C:
    if n in s: continue
    assert s.count(o) == 1, ('comment anchor', s.count(o), o[:50]); s = s.replace(o, n)
T.write_text(s, encoding='utf-8')
