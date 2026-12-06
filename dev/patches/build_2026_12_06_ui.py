#!/usr/bin/env python3
"""Build of 6 Dec 2026, interface and wording (Justin, 6 Dec 11:06: "All rec").
Spec: dev/tests/reports/spec-build-2026-12-06/ (DECISIONS.md, thresholds-wording.md, small-items.md).

T-1  the Guide's new first line, above the scope line (which is not touched).
T-2  "The Garden's thresholds" at the foot of the Guide, before the footnote.
T-3  the Nursery banner line (nursery/journey-sonata.md line 4; convert.py carries it into nursery_data.js).
T-4  the Commons paragraph of the Guide: its first sentence now says what the commons is.
N-1  the Nursery: one seed sign at the root when the stops are numbered dots (the dot carries the seed).
N-2  the Nursery: a dot is the small size only when the full size cannot be placed clear.
N-3  the Nursery: a stop's name steps off a spire's big name (CHAMBER) when it can.
G-1  My glossary's share toast is two sentences (shareLink takes a full-sentence option; other toasts unchanged).
G-3  phone bar labels at 340 px and under no longer touch; on a short window the rail tightens, then scrolls.
G-4  nothing to change: readHash has decoded safely since glossary_fixes.py (19 Nov); checked again today.
S-1  phones: a small "✦ key" button by the zoom controls opens the same star key the desktop shows (the spec wrote ★; ✦ is the shape of the stars on the map and in the key itself).
D    Dances guide: a dance with a `challenge` shows it under "Challenge", ending with the e-mail link.

Run from the repo root after the other patches (it runs nursery.py itself), then ./build.sh.
Targeted string edits; idempotent (the template marker is an HTML comment; the other files are tested for the new text).
"""
import pathlib, subprocess, sys

R = pathlib.Path(__file__).resolve().parents[2]
MARK = '<!-- build_2026_12_06_ui:applied -->'


def edit(path, pairs):
    """each (old, new): skipped when new is already there, otherwise old must occur exactly once"""
    p = R / path; s = p.read_text(encoding='utf-8'); n = 0
    for old, new in pairs:
        if new in s:
            continue
        assert s.count(old) == 1, (path, 'not unique / missing', old[:90], s.count(old))
        s = s.replace(old, new); n += 1
    if n:
        p.write_text(s, encoding='utf-8')
    print(f'build_2026_12_06_ui: {path}: {n} edit{"" if n == 1 else "s"}' if n else f'build_2026_12_06_ui: {path}: already patched')


# ---- T-3: the Nursery banner ----
edit('dev/patches/nursery/journey-sonata.md', [
    ('*This part of the Garden is still growing, and it grows with you.*',
     '*Listen, write what you hear and send it in: your work can grow into the Garden.*')])

# ---- N-1, N-2, N-3: the Nursery's marks ----
edit('dev/patches/nursery/nz.js', [
    # N-1 (C-15)
    ("  const placeRoot = () => { if (!seen(0)) return; const [px, py] = SP[0]",
     "  const placeRoot = () => { if (allNum || !seen(0)) return;      /* numbered dots: the root's dot carries the seed, so the sign under the root is left out (one seed, not two) */ const [px, py] = SP[0]"),
    # N-2 (C-16)
    ("    for (const fs of forms) { const B2 = nameBlock(i, fs), w = B2.w, h = B2.h, cand = [];",
     "    for (const fs of forms) { if (fs === 'nums' && best && !best.hd) break;      /* the small dot only when the full-size one cannot be placed clear: a dot is never shrunk just to sit a little further from its neighbours */\n"
     "      const B2 = nameBlock(i, fs), w = B2.w, h = B2.h, cand = [];"),
    # N-3 (C-4): the spires' big names are soft ground for the Nursery's marks
    ("  document.querySelectorAll('#stars .stn').forEach(t => { if (vis(t)) add(t.getBoundingClientRect(), 1.5, 'name'); });",
     "  document.querySelectorAll('#stars .stn').forEach(t => { if (vis(t)) add(t.getBoundingClientRect(), 1.5, 'name'); });\n"
     "  document.querySelectorAll('#map .famname').forEach(t => { const cs = getComputedStyle(t); if (cs.display === 'none' || +cs.opacity * +(cs.fillOpacity || 1) < .04) return; add(t.getBoundingClientRect(), 2, 'wm'); });      /* a spire's big name (CHAMBER): a mark steps off it when it can, and is never hidden for it */"),
    ("if (o.tag === 'pt' || (isSoft && isSoft(o))) sf += a;",
     "if (o.tag === 'pt' || o.tag === 'wm' || (isSoft && isSoft(o))) sf += a;"),
])

# ---- G-1: the same edit in My glossary's source, so a fresh build from it agrees with the template ----
edit('dev/patches/myglossary/mg.js', [
    ("shareLink(await mgLink(MG), 'Anyone who opens it can read your glossary.');",
     "shareLink(await mgLink(MG), 'Anyone who opens it can read your glossary.', true);")])

# ---- src/template.html ----
P = R / 'src/template.html'; s = P.read_text(encoding='utf-8')
if MARK in s:
    print('build_2026_12_06_ui: src/template.html: already patched')
else:
    def rep(old, new):
        global s
        assert s.count(old) == 1, ('not unique / missing', old[:100], s.count(old))
        s = s.replace(old, new)

    # T-1: the Guide's first line
    rep("  if (kind === 'guide') { el('h3', '', sheet, 'HOW TO READ THE GARDEN');\n    el('p', 'gscope', sheet,",
        "  if (kind === 'guide') { el('h3', '', sheet, 'HOW TO READ THE GARDEN');\n"
        "    el('p', 'gopen', sheet, 'The Garden is a castle made of plants, trees or living spires: supernature, grown and built at once. Here is how to read it.');\n"
        "    el('p', 'gscope', sheet,")

    # T-4: the Commons paragraph
    rep("['The commons is the central spire.', ' Folk song, dance and work song: ground no one built, that everyone builds on. It stands at the seed",
        "['The commons is the central spire.', ' Folk song, dance and work song, made by ordinary people and passed on by ear. This is ground no one built, that everyone builds on. It stands at the seed")

    # T-2: the thresholds, after the last how-to paragraph and before the footnote
    TH = [('Garden.', 'The whole map. Growing and making meet here, and neither comes first.'),
          ('Seed.', 'The starting point at the foot of the map, and the first of the three levels. It is the moment before a thing is planted or laid.'),
          ('Root.', 'Where a spire or a form begins. A root holds, and it feeds.'),
          ('Spire.', 'One of the eight families of music. Grown upward and built upward: a living wall.'),
          ('Storey.', 'A period of time, drawn as a floor. You stand in one and look through to the others.'),
          ('Lantern.', 'A form, genre or style, shown as a gold point. A room with light inside, and a flower that has closed around it.'),
          ('Link.', 'A line from one lantern to another, showing how they connect. A vine or a beam: something passes along it.'),
          ('Branch.', 'A lantern, seen as part of the tree it grew on. It is how a thing reaches out, and your way through it.'),
          ('Fruit.', 'A piece of music. It is finished, and it still carries seed.'),
          ('Thread.', 'A line you follow, such as one composer’s lanterns or your own trail. The path you walk is the line you draw.'),
          ('The commons.', 'The central spire: folk song, dance and work song. Ground no one built, that everyone builds on.'),
          ('The Nursery.', 'The part of the Journeys tab where you listen, write what you hear and send it in. It is the doorway itself: what you hear and make is tended here before it joins the Garden.')]
    for a, t in TH:
        assert "'" not in a + t and '\\' not in a + t
    rows = ', '.join(f"['{a}', '{t}']" for a, t in TH)
    rep("      .forEach(([b, t]) => { const p = el('p', '', sheet); el('b', '', p, b); p.append(t); });\n    const gf = el('p', 'gfoot', sheet);",
        "      .forEach(([b, t]) => { const p = el('p', '', sheet); el('b', '', p, b); p.append(t); });\n"
        "    /* The Garden’s thresholds (approved 6 Dec 2026): the idea behind the picture, then the twelve words, each with its two sides */\n"
        "    el('h3', 'gth-h', sheet, 'THE GARDEN’S THRESHOLDS');\n"
        "    { const p = el('p', '', sheet); p.append('The Garden is a castle made of plants, trees or living spires. That is the picture. The idea behind it is '); el('b', '', p, 'supernature'); p.append(': nature as an extension of the process of living. It is Maria Montessori’s word for the world people make out of the natural one.'); }\n"
        "    el('p', '', sheet, 'Music is like that. People made every form, and every form grew from an earlier one. So each word in the Garden has two sides, one grown and one built. A threshold is a doorway where you can see both.');\n"
        "    el('p', '', sheet, 'You can use the Garden without any of this. It is here for when you wonder why a map of music is called a garden.');\n"
        "    { const dl = el('dl', 'gth', sheet); [" + rows + "].forEach(([a, t]) => { const d = el('div', '', dl); el('dt', '', d, a); d.append(' '); el('dd', '', d, t); }); }\n"
        "    const gf = el('p', 'gfoot', sheet);")

    # G-1: the share toast can be two full sentences
    rep("async function shareLink(url, what) {",
        "async function shareLink(url, what, full) {      /* full: `what` is a whole sentence, so the toast reads as two sentences (My glossary) */")
    rep("toast(`Link copied · ${what}`); say('Link copied'); }",
        "toast(full ? `Link copied. ${what}` : `Link copied · ${what}`); say('Link copied'); }")
    rep("toast(`Copy this link · ${what}<input readonly",
        "toast(`Copy this link${full ? '.' : ' ·'} ${what}<input readonly")
    rep("shareLink(await mgLink(MG), 'Anyone who opens it can read your glossary.');",
        "shareLink(await mgLink(MG), 'Anyone who opens it can read your glossary.', true);")

    # S-1: one star key, built by one function; phones open it from a button by the zoom controls
    rep("  if (e.id === 'contemporary') { const k = el('button', 'starkey', d); k.innerHTML = '<i>✦</i> each star is a composer with work here since 1980'; k.title = 'Every composer with a work in this storey (1980 to today) is a small star beside their lantern. Hover a star to meet them; click to follow their thread. Click here for the list of composers.';\n"
        "    k.onmouseenter = () => document.body.classList.add('starshow'); k.onmouseleave = () => document.body.classList.remove('starshow');\n"
        "    k.onclick = ev => { ev.stopPropagation(); document.body.classList.remove('starshow'); openSheet('voices', document.querySelector('.rail button[data-sheet=\"voices\"]')); }; } const t = el('div', 'tick', $('#eras'));",
        "  if (e.id === 'contemporary') starKey(d); const t = el('div', 'tick', $('#eras'));")
    rep("/* ---------- F6: deep links and sharing ---------- */",
        "/* ---------- the star key (one component): under the Now storey on a desktop; on a phone, opened by the “✦ key” button beside the zoom controls (6 Dec 2026) ---------- */\n"
        "function starKey(parent) { const k = el('button', 'starkey', parent); k.innerHTML = '<i>✦</i> each star is a composer with work here since 1980'; k.title = 'Every composer with a work in this storey (1980 to today) is a small star beside their lantern. Hover a star to meet them; click to follow their thread. Click here for the list of composers.';\n"
        "  k.onmouseenter = () => document.body.classList.add('starshow'); k.onmouseleave = () => { if (!skOpen()) document.body.classList.remove('starshow'); };\n"
        "  k.onclick = ev => { ev.stopPropagation(); skShut(); document.body.classList.remove('starshow'); openSheet('voices', document.querySelector('.rail button[data-sheet=\"voices\"]')); }; return k; }\n"
        "function skOpen() { const p = $('#skpop'); return !!p && !p.hidden; }\n"
        "function skShut() { if (!skOpen()) return false; $('#skpop').hidden = true; $('#skb').setAttribute('aria-expanded', 'false'); document.body.classList.remove('starshow'); return true; }\n"
        "(() => { const b = $('#skb'), p = $('#skpop'); if (!b || !p) return; starKey(p);\n"
        "  b.onclick = ev => { ev.stopPropagation(); if (skShut()) return; p.hidden = false; b.setAttribute('aria-expanded', 'true'); document.body.classList.add('starshow'); };      /* while the key is open the stars glow, as they do when a desktop pointer rests on it */\n"
        "  document.addEventListener('pointerdown', ev => { if (skOpen() && !ev.target.closest('#skpop,#skb')) skShut(); }, true); })();\n"
        "/* ---------- F6: deep links and sharing ---------- */")
    rep("  if (e.key === 'Escape') { if ($('#sheet').classList.contains('open')) return closeSheet();",
        "  if (e.key === 'Escape') { if (skShut()) return; if ($('#sheet').classList.contains('open')) return closeSheet();")
    rep('<div class="ladder" aria-label="Zoom levels">\n  <div class="pm">',
        '<div class="ladder" aria-label="Zoom levels">\n'
        '  <button id="skb" type="button" aria-expanded="false" aria-controls="skpop" aria-label="Star key: what the stars on the map are"><i aria-hidden="true">✦</i> key</button><div id="skpop" hidden></div>\n'
        '  <div class="pm">')

    # the Dances guide: a challenge line where the data has one
    rep("  var n = 0, openRow = null;\n  var shut = function () {",
        "  /* a listening challenge, where the dance has one (6 Dec 2026): the task, then where to send the answer */\n"
        "  var challenge = function (parent, r) { var t = typeof r.challenge === 'string' ? r.challenge.trim().replace(/[\\s.]+$/, '') : ''; if (!t) return null;\n"
        "    var p = el('p', 'dn-ch', parent); el('small', '', p, 'Challenge'); p.appendChild(document.createTextNode(t + ' and e-mail it to '));\n"
        "    var a = el('a', '', p, 'shmungfroi@gmail.com'); a.href = 'mailto:shmungfroi@gmail.com?subject=' + encodeURIComponent('Dance challenge: ' + r.dance); p.appendChild(document.createTextNode('.')); return p; };\n"
        "  var n = 0, openRow = null;\n  var shut = function () {")
    rep("line(d, 'Tempo', r.tempo); line(d, 'Rhythm', r.feel); line(d, 'Upbeat', r.upbeat);",
        "line(d, 'Tempo', r.tempo); line(d, 'Rhythm', r.feel); challenge(d, r); line(d, 'Upbeat', r.upbeat);")

    # styles: after the Nursery's block, so they are read last
    rep("/* nursery:css:end */\n</style></head>",
        "/* nursery:css:end */\n"
        "/* ---- build of 6 Dec 2026: the Guide's opening and thresholds, the Dances challenge, the phone star key, the rail on short and narrow screens ---- */\n"
        ".sheet .gopen{font-size:14.5px;line-height:1.5;margin:2px 6px 10px}\n"
        ".sheet .gth-h{margin:22px 6px 10px;padding-top:16px;border-top:1px solid #2a2418}\n"
        ".sheet .gth{margin:12px 0 0} .sheet .gth div{margin:0 6px 8px 20px;text-indent:-14px;font-size:13.5px;line-height:1.55} .sheet .gth dt{display:inline;font-weight:700} .sheet .gth dd{display:inline;margin:0}\n"
        ".sheet .dn-d .dn-ch{margin:8px 0 9px;padding:1px 0 2px 11px;border-left:1px solid #6b5f45} .sheet .dn-d .dn-ch small{display:block;margin:0 0 2px}\n"
        ".sheet .dn-d .dn-ch a{color:var(--goldhi);text-decoration:none;border-bottom:1px solid #5d5546;overflow-wrap:anywhere} .sheet .dn-d .dn-ch a:hover{color:var(--ivory);border-color:var(--gold)} .sheet .dn-d .dn-ch a:focus-visible{outline:2px solid var(--goldhi);outline-offset:2px}\n"
        "#skb,#skpop{display:none}\n"
        "@media (max-height:760px) and (min-width:761px){.rail{padding-top:52px;padding-bottom:6px;box-sizing:border-box;overflow-y:auto;scrollbar-width:none} .rail::-webkit-scrollbar{display:none} .rail .logo{top:11px} .rail button{padding:6px 0;gap:3px}}      /* a short window (1280 x 720): every tab stays in reach; shorter still, the rail scrolls */\n"
        "@media (max-width:760px){\n"
        "  #skb{all:unset;box-sizing:border-box;display:block;cursor:pointer;text-align:center;min-height:26px;padding:3px 4px 7px;font-size:11.5px;letter-spacing:.5px;line-height:16px;color:var(--ivory)} #skb i{font-style:normal;color:var(--goldhi);margin-right:2px}\n"
        "  #skb[aria-expanded=true]{color:var(--goldhi)} #skb:focus-visible{outline:2px solid var(--goldhi);outline-offset:-1px;border-radius:8px}\n"
        "  #skpop{display:block;position:absolute;right:0;bottom:calc(100% + 8px);width:max-content;max-width:min(236px,calc(100vw - 16px));background:#15120b;border:1px solid #5d5546;border-radius:12px;padding:9px 13px 10px} #skpop[hidden]{display:none}\n"
        "  #skpop .starkey{all:unset;display:block;cursor:pointer;font-size:13px;line-height:1.4;color:var(--ivory)} #skpop .starkey i{font-style:normal;color:var(--goldhi);margin-right:4px} #skpop .starkey:focus-visible{outline:2px solid var(--goldhi);outline-offset:3px}\n"
        "  body.nzon #skb,body.nzon #skpop,body.walking #skb,body.walking #skpop,body.jmode #skb,body.jmode #skpop{display:none}\n"
        "}\n"
        "@media (max-width:340px){.rail button small{font-size:9px;letter-spacing:0}}      /* 320 px: JOURNEYS and GLOSSARY keep a gap */\n"
        "</style></head>")

    s = s.rstrip('\n') + '\n' + MARK + '\n'
    P.write_text(s, encoding='utf-8'); print('build_2026_12_06_ui: src/template.html: patched')

# ---- the Nursery: its text, styles and code go back into the template (a rerun gives the same bytes) ----
r = subprocess.run([sys.executable, str(R / 'dev/patches/nursery.py')], capture_output=True, text=True)
print((r.stdout.strip() or r.stderr.strip()))
if r.returncode:
    sys.exit('build_2026_12_06_ui: nursery.py failed; fix it and run this patch again')
print('build_2026_12_06_ui: done. Now run ./build.sh')
