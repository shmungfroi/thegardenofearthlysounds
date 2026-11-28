"""Later influence (29 Nov 2026, Justin "Go 1-4", item 2; from ChatGPT review M01).

An 'influenced' link whose source lantern is dated LATER than its target describes a younger form shaping an
older one as the older one went on (e.g. fugue, 1655, shaping the chorale prelude, 1624). Until now it looked
exactly like ordinary influence, so a learner could read it as impossible. This patch:
- map (src/build.py): such links get the class 'late' and, when lit, a paired-dot dash;
- words (src/template.html): tooltips, keyboard tour and screen-reader text say "later influenced" /
  "was later influenced by"; the Guide's Links line explains the paired dots;
- card (card.js): in Connections, "Borrowed from" and "Influenced" entries that are later influences are marked "later".
Which links count is computed from the lantern years every build, so it follows any date correction.
Idempotent: run before ./build.sh.
"""
import pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]


def edit(path, pairs, marker):
    p = R / path; s = p.read_text(encoding='utf-8')
    if marker in s:
        print(f'later_links.py: {path} already patched'); return
    for old, new in pairs:
        assert s.count(old) == 1, (path, 'not unique / missing', old[:90], s.count(old))
        s = s.replace(old, new)
    p.write_text(s, encoding='utf-8'); print(f'later_links.py: {path} patched')


edit('src/build.py', [
    ("    kind = 'c' if 'commons' in (a, b) else t\n",
     "    kind = 'c' if 'commons' in (a, b) else t\n"
     "    if t == 'i' and kind == 'i' and N[a]['y'] > N[b]['y']: kind += ' late'      # later influence: a younger form shaping an older one\n"),
], "kind += ' late'")

edit('src/template.html', [
    ("aside .conn-g li{margin:0 0 8px}", "aside .conn-g li{margin:0 0 8px} aside .conn-g .late{font-size:12px;font-style:italic;color:var(--muted)}"),
    ("#map .lk.on.i{stroke-width:.55;stroke-dasharray:.6 2.4}\n",
     "#map .lk.on.i{stroke-width:.55;stroke-dasharray:.6 2.4}\n#map .lk.on.i.late{stroke-dasharray:.6 1 .6 3.4}\n"),
    ("const VERB = {p: ['grew into', 'grew from'], i: ['influenced', 'was influenced by'], r: ['provoked a reaction in', 'reacted against'], c: ['fed', 'branches from']};",
     "const VERB = {p: ['grew into', 'grew from'], i: ['influenced', 'was influenced by'], r: ['provoked a reaction in', 'reacted against'], c: ['fed', 'branches from']};\n"
     "const VB = (p, t) => p.classList.contains('late') ? ['later influenced', 'was later influenced by'] : VERB[t];      /* later influence: a younger form shaping an older one */"),
    ("${N[here].t}</b> ${VERB[t][fwd ? 0 : 1]} <b>${N[to].t}</b><small>click to travel there</small>",
     "${N[here].t}</b> ${VB(p, t)[fwd ? 0 : 1]} <b>${N[to].t}</b><small>click to travel there</small>"),
    ("${N[here].t}</b> ${VERB[t][fwd ? 0 : 1]} <b>${N[to].t}</b><small>${N[to].d || ''}</small><small>${trail.includes(to)",
     "${N[here].t}</b> ${VB(p, t)[fwd ? 0 : 1]} <b>${N[to].t}</b><small>${N[to].d || ''}</small><small>${trail.includes(to)"),
    ("${N[here].t}</b> ${VERB[t][fwd ? 0 : 1]} <b>${N[to].t}</b><small>${N[to].d || ''}</small><small>${kIdx + 1}",
     "${N[here].t}</b> ${VB(p, t)[fwd ? 0 : 1]} <b>${N[to].t}</b><small>${N[to].d || ''}</small><small>${kIdx + 1}"),
    ("say(`${kIdx + 1} of ${ls.length}: ${N[here].t} ${VERB[t][fwd ? 0 : 1]} ${N[to].t}",
     "say(`${kIdx + 1} of ${ls.length}: ${N[here].t} ${VB(p, t)[fwd ? 0 : 1]} ${N[to].t}"),
    ("return `${N[a].t} ${VERB[t][p.dataset.a === a ? 0 : 1]} ${N[b].t}`; }",
     "return `${N[a].t} ${VB(p, t)[p.dataset.a === a ? 0 : 1]} ${N[b].t}`; }"),
    ("['Links:', ' solid gold = grew from, dotted gold = influenced, red = reacted against, green = from the commons.'],",
     "['Links:', ' solid gold = grew from, dotted gold = influenced, paired dots = a later influence (a younger form shaping an older one as it went on), red = reacted against, green = from the commons.'],"),
], 'const VB = ')

edit('card.js', [
    ("      ids.forEach(z => { const li = h('li', '', ul); if (kind === 'n') nav(li, z, N[z].t); else",
     "      ids.forEach(z => { const li = h('li', '', ul); if (kind === 'n') nav(li, z, N[z].t);\n"
     "        if (kind === 'n' && ((label === 'Borrowed from' && N[z].y > N[id].y) || (label === 'Influenced' && N[id].y > N[z].y))) h('span', 'late', li, ' · later');      /* a younger form shaping an older one */\n"
     "        if (kind === 'n') { /* name already placed above */ } else"),
], "h('span', 'late', li")
