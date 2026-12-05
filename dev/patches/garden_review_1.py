"""Whole-Garden review 1 corrections (approved by Justin, 6 Dec 2026 00:27: "approve all").
Register: dev/tests/reports/spec-garden-review/REVIEW-1-register.md.

Batch A
  K1/4.3  Map shortcuts no longer fire inside text boxes: the global keydown and the Shift (trace) handlers
          skipped <input> only, so `/`, arrows, + and - hijacked journey notes, task prompts and Nursery notes.
  6.1     Guide: storeys are as tall as the music they hold, not drawn to one scale of years.
  6.2/K4  Guide: what a lantern's date means (the card's rule) and that lanterns are forms, genres and styles (2.4/K2).
  2.7     Card: "Borrowed from" -> "Influenced by" (the Guide's word for a dotted link).
  3.2     README: search opens the card straight away.
Batch B (preview first)
  5.1     Card: a "Hear this first" line (the first core work with a recording) right after the title and notices.
  4.5     Green links from the commons get a dash-dot pattern (red is already dashed), named in the Guide.
  4.4     Trail: the remove x is its own button (keyboard and screen reader), not an <i> inside a button.
  1.5     Phone rail labels 7px -> 10px, buttons keep a usable width and the rail scrolls; title 10.5px -> 11.5px.

Targeted string edits; idempotent. Run with --base when replaying on the pre-Nursery base (nurserytest):
there, edits whose target text did not exist yet are skipped.
"""
import pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
BASE = '--base' in sys.argv
MARK = '/* garden_review_1:applied */'

def patch(rel, edits, mark=True):
    p = R / rel; s = p.read_text(encoding='utf-8')
    if mark and MARK in s: print(f'garden_review_1: {rel} already patched'); return
    for old, new in edits:
        if new and new in s: continue      # already applied (also when new contains old)
        n = s.count(old)
        if n == 0 and BASE: print(f'  skip (not in base): {old[:70]!r}'); continue
        assert n == 1, (rel, 'not unique / missing', old[:120], n)
        s = s.replace(old, new)
    if mark: s = s.rstrip('\n') + '\n' + MARK + '\n'
    p.write_text(s, encoding='utf-8'); print(f'garden_review_1: {rel} patched')

TEXT = "'input,textarea,select,[contenteditable]'"
patch('src/template.html', [
    # K1
    ("if (e.target.closest('input')) return; if (NZS", f"if (e.target.closest({TEXT})) return; if (NZS"),
    ("e.repeat || (e.target.closest && e.target.closest('input'))) return;", f"e.repeat || (e.target.closest && e.target.closest({TEXT}))) return;"),
    ("!shiftAt || (e.target.closest && e.target.closest('input'))) return;", f"!shiftAt || (e.target.closest && e.target.closest({TEXT}))) return;"),
    # 6.1
    ("the period names and dates are conventions, not walls, and forms grow across them.'",
     "the period names and dates are conventions, not walls, and forms grow across them. Storeys are not drawn to one scale of years: each is as tall as the music it holds, so a crowded century takes more room than a quiet one. Read the dates on the left, not the distances.'"),
    # 6.2 / 2.4
    ("blooms where its oldest form begins.", "blooms at its oldest lantern."),
    ("['Lanterns are the forms.', ' A small gold point with its name. Click one to light its links and open its card.']",
     "['Lanterns are the forms, genres and styles.', ' A small gold point with its name; its card says which kind it is. A lantern stands at the year at least two composers were working in it; the first experiments usually come a little earlier. Click one to light its links and open its card.']"),
    # 4.5
    ("red = reacted against, green = from the commons.'", "red dashes = reacted against, green dash-dots = from the commons.'"),
    # 5.1
    ("$('#hint').onclick = () => openPinned();",
     "$('#hint').onclick = () => openPinned();\n{ const r = document.querySelector('.rail'), f = () => r.classList.toggle('end', r.scrollLeft + r.clientWidth >= r.scrollWidth - 2); r.addEventListener('scroll', f, {passive: true}); addEventListener('resize', f); f(); }      /* phone rail: fade the edge only while more buttons lie beyond it */"),
    ("aside .brief{margin-top:10px}",
     "aside .brief{margin-top:10px}\naside .hearfirst{margin:12px 0 2px;font-size:14px;line-height:1.45} aside .hearfirst small{display:block;font-size:10.5px;letter-spacing:2px;text-transform:uppercase;color:var(--gold);margin-bottom:1px} aside .hearfirst a{color:var(--goldhi);text-decoration:none;border-bottom:1px solid #5d5546} aside .hearfirst a:hover{border-color:var(--gold)} aside .hearfirst .by{display:block;color:var(--muted);font-size:12.5px}"),
    # 4.4
    ("#trail .tc{all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:5px;white-space:nowrap;font-size:12.5px;color:var(--ivory);border:1px solid #3a3222;border-radius:12px;padding:2px 4px 2px 8px}",
     "#trail .tcw{display:inline-flex;align-items:center;white-space:nowrap;border:1px solid #3a3222;border-radius:12px} #trail .tcw:hover{border-color:var(--gold)} #trail .tcw.new{border-color:var(--goldhi);box-shadow:0 0 0 2px #f0d48a44}\n#trail .tc{all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:5px;white-space:nowrap;font-size:12.5px;color:var(--ivory);border-radius:12px;padding:2px 4px 2px 8px} #trail .tcw.shared .tc{padding-right:8px}\n#trail .tx{all:unset;cursor:pointer;color:var(--muted);font-size:12.5px;line-height:1;padding:3px 8px 3px 3px;border-radius:12px} #trail .tx:hover{color:var(--goldhi)} #trail .tx:focus-visible{outline:2px solid var(--goldhi);outline-offset:-1px}"),
    ("#trail .tc:hover{border-color:var(--gold)} ", ""),
    (" #trail .tc.new{border-color:var(--goldhi);box-shadow:0 0 0 2px #f0d48a44}", ""),
    ("#trail .tc i{font-style:normal;color:var(--muted);padding:0 3px;border-radius:50%} #trail .tc i:hover{color:var(--goldhi)} ", ""),
    ("T.forEach((id, i) => { if (i) el('span', 'tsep', box, '›'); const c = el('button', 'tc' + (id === fresh ? ' new' : ''), box); el('em', '', c, String(i + 1)); c.append(N[id].t); c.title = 'Pin this lantern';\n    if (!shared) { const x = el('i', '', c, '×'); x.title = 'Take it out of the trail'; x.setAttribute('role', 'button'); x.setAttribute('aria-label', 'Take ' + N[id].t + ' out of the trail'); x.onclick = ev => { ev.stopPropagation(); trail = trail.filter(j => j !== id); saveTrail(); }; }",
     "T.forEach((id, i) => { if (i) el('span', 'tsep', box, '›'); const cw = el('span', 'tcw' + (id === fresh ? ' new' : '') + (shared ? ' shared' : ''), box), c = el('button', 'tc', cw); el('em', '', c, String(i + 1)); c.append(N[id].t); c.title = 'Pin this lantern';\n    if (!shared) { const x = el('button', 'tx', cw, '×'); x.type = 'button'; x.title = 'Take it out of the trail'; x.setAttribute('aria-label', 'Take ' + N[id].t + ' out of the trail'); x.onclick = ev => { ev.stopPropagation(); trail = trail.filter(j => j !== id); saveTrail(); }; }"),
    # 1.5
    (".rail button{width:auto;min-width:0;padding:8px 0 6px;font-size:15px;flex:1 1 0} .rail button small{font-size:7px;letter-spacing:.1px}",
     ".rail button{width:auto;min-width:56px;padding:7px 4px 6px;font-size:15px;flex:1 0 auto} .rail button small{font-size:10px;letter-spacing:.2px;white-space:nowrap}\n  .rail{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 22px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 22px),transparent)} .rail.end{-webkit-mask-image:none;mask-image:none}"),
    (".top .t{font-size:10.5px;letter-spacing:1.6px;white-space:normal;width:84px;line-height:1.2}",
     ".top .t{font-size:11.5px;letter-spacing:1.2px;white-space:normal;width:92px;line-height:1.2}"),
])

patch('card.js', [
    ("['Borrowed from', k.if, 'n']", "['Influenced by', k.if, 'n']"),
    ("(label === 'Borrowed from' && N[z].y > N[id].y)", "(label === 'Influenced by' && N[z].y > N[id].y)"),
    # 5.1: after the notices, before the brief
    ("  if (n.brief) rich(h('p', 'brief', panel), n.brief); else if (F.note) h('p', 'brief', panel, F.note);",
     "  { const ci = (n.works || []).findIndex((w, i) => w[3] && ((F.media || [])[i] || [])[0]);      /* G2b: the first core work with a recording, before any reading */\n"
     "    if (ci >= 0) { const w = n.works[ci], hf = h('p', 'hearfirst', panel); h('small', '', hf, 'Hear this first'); ext(hf, F.media[ci][0], w[0] + ' ↗').title = 'Opens the recording in a new tab'; if (w[1]) h('span', 'by', hf, w[1]); } }\n"
     "  if (n.brief) rich(h('p', 'brief', panel), n.brief); else if (F.note) h('p', 'brief', panel, F.note);"),
], mark=False)

patch('src/build.py', [
    ("    kind = 'c' if 'commons' in (a, b) else t\n",
     "    kind = 'c' if 'commons' in (a, b) else t\n    if kind == 'c' and t != 'i': dash = ' stroke-dasharray=\"2.4 1.1 .5 1.1\"'      # from the commons: dash-dot, so the meaning never rests on green alone (review 4.5)\n"),
], mark=False)

if not BASE:
    patch('README.md', [("- **Search:** find a lantern, see its whole web of links, then click it to open its card.",
                         "- **Search:** find a lantern, composer, work, event, route, dance or glossary term; choosing a result opens it straight away (a lantern's card, with its web lit).")], mark=False)
