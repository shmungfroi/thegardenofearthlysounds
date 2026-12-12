"""Encounters (6 Dec 2026): the garden wall, its gates, the cards, the lens, the notice. Every expectation is asserted.
Spec: dev/tests/reports/spec-encounters-build/ (framework v2 as amended by REVIEW-1-register) and
spec-build-2026-12-06/DECISIONS.md ("Encounters"). Prints errors [].

1. Data: every built encounter has every field; every work reference is a real lantern and a real work with a link;
   E4 and E14 are held; In C is not ringed; the banned-word scan (protocol 2), outside quotation.
2. The wall: gates sit at their year on the right wall; nothing clashes at rest (six sizes) or zoomed in.
3. Opening a gate draws the year line, the curves and the rings, in the one colour; a crowded gate parts when you come closer.
4. The card: #enc=<id> opens it; four parts, kind, dates, recordings with labels, the teacher fold, the notice.
5. The lens count equals the distinct lanterns holding the works; Search, Events and A-Z find the encounters; the Guide.
6. Back and Forward treat an encounter as a place.
7. A hidden card is absent: gate, card, lens ring, lists (protocol 7)."""
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); from _env import REPO, SERVE, SHOTS, CHROME
import asyncio, json, re, subprocess, time
from playwright.async_api import async_playwright
PORT = 9321
U = f'http://localhost:{PORT}/index.html'
O = SHOTS + '/enc'; _os.makedirs(O, exist_ok=True)
errs = []
def E(*a): errs.append(' '.join(str(x) for x in a))
def ok(cond, *a):
    if not cond: E(*a)

BUILT = ['andalus', 'mehter', 'verbunkos', 'burleigh', 'paris1889', 'jazzhall', 'molihua', 'bali', 'noh', 'gagaku', 'hindustani', 'novembersteps', 'ewe']
FIELDS = ['id', 'n', 't', 'kind', 'y', 'd', 'contact', 'dates', 'trad', 'hear', 'happened', 'crossed', 'today', 'works', 'src', 'inside', 'prot', 'review']
BANNED = [r'exotic', r'primitive', r'oriental', r'\bthe East\b', r'\btribe', r'pygm', r'\bconcepts? of music', r'\bATSI\b', r'Javanese gamelan']
QUOTED = re.compile(r'“[^”]*”|‘[^’]*’|"[^"]*"')

# ---------------------------------------------------------------- 1. data
s = open(REPO + '/gx_data.js', encoding='utf-8').read()
G, _ = json.JSONDecoder().raw_decode(s[s.index('{"DATA"'):])
N = {n['id']: n for n in G['DATA']['nodes']}; FULL = G['ATLAS']['full']
ENC = G['DATA'].get('encounters') or []
ok([e['id'] for e in ENC] == BUILT, 'data: the built encounters are', [e['id'] for e in ENC])
ok(not any(e['n'] in ('E4', 'E14') for e in ENC), 'data: E4 and E14 are held, yet one is built')
T = open(REPO + '/src/template.html', encoding='utf-8').read()
m = re.search(r'const ENC_NOTICE = ("(?:[^"\\]|\\.)*");', T); NOTICE = json.loads(m.group(1)) if m else ''
ok(T.count('const ENC_NOTICE = ') == 1 and NOTICE, 'the notice is one constant in one place')
ok(T.count(NOTICE[:60]) == 1, 'the notice wording is written once in the template', T.count(NOTICE[:60]))
ok('shmungfroi@gmail.com' in NOTICE, 'the notice gives the e-mail address')
RING = set()
for e in ENC:
    for f in FIELDS: ok(f in e and e[f], 'data:', e['id'], 'lacks', f)
    ok('garden' in e and 'find' in e, 'data:', e['id'], 'lacks garden or find')
    ok(e.get('review') == 'not yet', 'data:', e['id'], 'review status', e.get('review'))
    ok(isinstance(e.get('y'), int) and str(e['y'])[:3] in e['d'].replace('c.', '') or str(e['y']) in e['contact'] or e['id'] in ('andalus', 'mehter', 'verbunkos'), 'data:', e['id'], 'gate year', e.get('y'), 'is not in its date', e.get('d'))
    for h in e.get('hear', []):
        ok(all(h.get(k) for k in ('u', 't', 'label', 'note')), 'data:', e['id'], 'recording lacks a field', h.get('t'))
        ok(re.search(r'historical|reconstruction|contemporary', h.get('label', '')), 'data:', e['id'], 'recording label', h.get('label'))
        ok(h.get('u', '').startswith('https://'), 'data:', e['id'], 'recording link', h.get('u'))
    ok(len(e.get('src', [])) >= 3 and all(a for a, u in e['src']) and sum(1 for a, u in e['src'] if u.startswith('https://')) >= 3, 'data:', e['id'], 'needs at least three sources with links')
    for w in e.get('works', []):
        if 'l' in w:
            n = N.get(w['l']); ok(n, 'data:', e['id'], 'lantern is not real:', w['l'])
            if not n: continue
            i = next((k for k, x in enumerate(n['works']) if x[0] == w['w']), -1); ok(i >= 0, 'data:', e['id'], 'work not in', w['l'] + ':', w['w'])
            if i >= 0:
                med = (FULL.get(w['l'], {}).get('media') or [])
                ok(i < len(med) and med[i] and med[i][0], 'data:', e['id'], 'work has no recording link:', w['w'])
                if w.get('ring') is not False: RING.add(w['l'])
        else: ok(all(w.get(k) for k in ('t', 'by', 'd', 'u', 'note')), 'data:', e['id'], 'unlinked work lacks a field', w.get('t'))
    text = json.dumps(e, ensure_ascii=False)
    for part in ('happened', 'crossed'): ok(len(e[part].replace('**', '').split()) <= 115, 'data:', e['id'], part, 'is too long')
    ok('**' in e['crossed'], 'data:', e['id'], 'part 3 names no element of music')
    for field in ('t', 'kind', 'contact', 'dates', 'trad', 'happened', 'crossed', 'today', 'inside', 'prot'):
        bare = QUOTED.sub(' ', str(e[field]))
        for b in BANNED:
            if re.search(b, bare, re.I if b not in (r'\bthe East\b', r'\bATSI\b') else 0): E('banned word outside quotation:', e['id'], field, b)
    for a in [h['t'] + ' ' + h['note'] for h in e.get('hear', [])] + [x['t'] for x in e.get('nohear', [])] + [w.get('note', '') for w in e['works']] + [a for a, u in e['src']]:
        bare = QUOTED.sub(' ', a)
        for b in BANNED[:6]:
            if re.search(b, bare, re.I if b != r'\bthe East\b' else 0): E('banned word outside quotation:', e['id'], a[:60], b)
for b in BANNED[:6]: ok(not re.search(b, QUOTED.sub(' ', NOTICE), re.I if b != r'\bthe East\b' else 0), 'banned word in the notice', b)
hin = next((e for e in ENC if e['id'] == 'hindustani'), None)
if hin:
    inc = next((w for w in hin['works'] if w.get('w') == 'In C'), None)
    ok(inc and inc.get('ring') is False and '1964' in inc.get('note', ''), 'data: In C (1964) must be cross-linked with its date, never ringed', inc)
    ok(any(w.get('l') == 'minimalism' and w.get('ring') is not False and 'Einstein' in w.get('w', '') for w in hin['works']), 'data: minimalism is ringed for Glass’s work')
mol = next((e for e in ENC if e['id'] == 'molihua'), None)
if mol: ok(not any('l' in w and w.get('ring') is not False for w in mol['works']), 'data: Turandot is not put in a lantern that does not fit')
print('data:', len(ENC), 'encounters;', len(RING), 'lanterns hold a work shaped by an encounter:', sorted(RING))

STATE = """(() => ({ek: __map.ekey(), pan: document.body.classList.contains('pan'), h1: (document.querySelector('#panel h1') || {}).textContent || '', hash: location.hash,
  crumbs: [...document.querySelectorAll('#crumbs button')].map(b => b.textContent).join(' > '), cls: document.querySelector('#evlayer').getAttribute('class') || '',
  lines: document.querySelectorAll('#evlayer .ev-line').length, links: document.querySelectorAll('#evlayer .ev-link').length, rings: document.querySelectorAll('#evlayer .ev-ring').length,
  on: document.querySelectorAll('#map .fm.on').length}))()"""
GATES = """(() => { const r = document.getElementById('map').getBoundingClientRect(), v = __map.view, L = __map.LAY;
  const box = z => { const q = z.getBoundingClientRect(); return [q.left, q.top, q.right, q.bottom]; };
  return {svg: [r.left, r.top, r.right, r.bottom], wallX: r.left + v.tx + __enc.X * v.k, orchX: r.left + v.tx + L.fams.orch.x1 * v.k, midX: r.left + v.tx + (L.bounds[0] + L.bounds[2]) / 2 * v.k, k: v.k,
    gates: [...document.querySelectorAll('#encwall .encg')].filter(g => g.style.display !== 'none').map(g => ({id: g.dataset.enc || null, m: g._m ? g._m.map(X => X.slug) : null, box: box(g.querySelector('.enc-arch')), hit: box(g.querySelector('.hitc')),
      focus: g.getAttribute('tabindex') === '0' && g.getAttribute('role') === 'button' && !!g.getAttribute('aria-label')})),
    want: Object.fromEntries(__enc.list.map(X => [X.slug, r.top + v.ty + __enc.yOfYear(X.y) * v.k])),
    ui: [...document.querySelectorAll('.ladder,#zin,#zout,#foot,#fams .fam,.mm,header.top,.rail,#lensbar,#hint,#ret,#skb')].filter(x => x.getClientRects().length && getComputedStyle(x).visibility !== 'hidden' && getComputedStyle(x).opacity !== '0').map(x => [x.id || x.className, box(x)]),
    text: [...document.querySelectorAll('#map .fm text, #stars .stn')].filter(t => { const c = getComputedStyle(t); return c.display !== 'none' && c.visibility !== 'hidden' && +c.opacity > .05 && t.getBoundingClientRect().width; }).map(t => [t.textContent, box(t)])}; })()"""
def hit(a, b): return a[0] < b[2] and a[2] > b[0] and a[1] < b[3] and a[3] > b[1]
SETV = """([k, y]) => { const v = __map.view, r = document.getElementById('map').getBoundingClientRect(); v.k = k; v.tx = r.width - 40 - __enc.X * k; v.ty = r.height * .4 - y * k; window.dispatchEvent(new Event('resize')); }"""


async def page(b, W, H, url=U, route=None):
    mob = W < 700
    ctx = await b.new_context(viewport={'width': W, 'height': H}, is_mobile=mob, has_touch=mob); pg = await ctx.new_page(); pg._errs = []
    pg.on('pageerror', lambda e: pg._errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and pg._errs.append(m.text))
    if route: await pg.route('**/gx_data.js*', route)
    await pg.goto(url); await pg.wait_for_timeout(1300)
    return ctx, pg


async def wall(b):
    for W, H in ((1440, 900), (1024, 768), (390, 844), (1280, 720), (1920, 1080), (768, 1024)):
        tag = f'wall {W}x{H}'; ctx, pg = await page(b, W, H); g = await pg.evaluate(GATES)
        seen = [x['id'] for x in g['gates'] if x['id']] + [i for x in g['gates'] if x['m'] for i in x['m']]
        ok(sorted(seen) == sorted(BUILT), tag, 'every encounter stands in the wall, alone or in a numbered gate', seen)
        ok(g['wallX'] > g['orchX'] and g['wallX'] > g['midX'], tag, 'the wall is on the right, outside the Orchestra spire', g['wallX'], g['orchX'])
        for x in g['gates']:
            cx, cy = (x['box'][0] + x['box'][2]) / 2, (x['hit'][1] + x['hit'][3]) / 2; name = x['id'] or '+'.join(x['m'])
            ok(abs(cx - g['wallX']) < 1.2, tag, name, 'is not on the wall', cx, g['wallX'])
            ok(x['box'][0] >= g['svg'][0] and x['box'][2] <= g['svg'][2] + .6, tag, name, 'is cut off by the edge of the map', x['box'], g['svg'])
            ok(x['focus'], tag, name, 'cannot be reached by keyboard or has no name')
            if x['id']: ok(abs(cy - g['want'][x['id']]) < 1.2, tag, name, 'is not at its year', cy, g['want'][x['id']])
            else:
                ys = [g['want'][i] for i in x['m']]; ok(min(ys) - 1 <= cy <= max(ys) + 1 and max(ys) - min(ys) < 60, tag, name, 'numbered gate is away from its years', cy, ys)
            for n, q in g['ui']: ok(not hit(x['box'], q), tag, name, 'is under', n)
            for n, q in g['text']: ok(not hit(x['box'], q), tag, name, 'touches the name', n)
        for i, a in enumerate(g['gates']):
            for c in g['gates'][i + 1:]: ok(not hit(a['box'], c['box']), tag, 'two gates touch', a['id'] or a['m'], c['id'] or c['m'])
        if (W, H) in ((1440, 900), (1024, 768), (390, 844)):
            await pg.screenshot(path=f'{O}/wall_{W}.png')
            # close up, every gate parts from its neighbours, stands exactly at its year, and touches no lantern name
            for e in ENC:
                y = await pg.evaluate("s => __enc.yOfYear(__enc.list.find(X => X.slug === s).y)", e['id'])
                await pg.evaluate(SETV, [7, y]); await pg.wait_for_timeout(120); g = await pg.evaluate(GATES)
                me = next((x for x in g['gates'] if x['id'] == e['id']), None); ok(me, tag, e['id'], 'does not stand alone close up')
                if me:
                    cy = (me['hit'][1] + me['hit'][3]) / 2; ok(abs(cy - g['want'][e['id']]) < 1.2 and abs((me['box'][0] + me['box'][2]) / 2 - g['wallX']) < 1.2, tag, e['id'], 'close up: not at its year on the wall')
                for x in g['gates']:
                    for n, q in g['text']: ok(not hit(x['box'], q), tag, 'close up:', x['id'] or x['m'], 'touches the name', n)
            for k in (2.4, 4):      # storey and lantern zooms, sweeping the wall
                for era in await pg.evaluate("__map.LAY.eras.map(e => [(e.top + e.bottom) / 2])"):
                    await pg.evaluate(SETV, [k, era[0]]); await pg.wait_for_timeout(100); g = await pg.evaluate(GATES)
                    for x in g['gates']:
                        for n, q in g['text']: ok(not hit(x['box'], q), tag, f'k {k}:', x['id'] or x['m'], 'touches the name', n)
                    for i, a in enumerate(g['gates']):
                        for c in g['gates'][i + 1:]: ok(not hit(a['box'], c['box']), tag, f'k {k}: two gates touch', a['id'] or a['m'], c['id'] or c['m'])
        ok(not pg._errs, tag, 'page errors', pg._errs[:2]); await ctx.close()


async def opening(b):
    for W, H in ((1440, 900), (390, 844)):
        tag = f'open {W}'; ctx, pg = await page(b, W, H); ev = pg.evaluate
        col = (await ev("getComputedStyle(document.documentElement).getPropertyValue('--enc')")).strip(); ok(col, tag, 'no --enc colour')
        for e in ENC:
            to = sorted({w['l'] for w in e['works'] if 'l' in w and w.get('ring') is not False})
            await ev(f"__map.showEvent('enc-{e['id']}', true)"); await pg.wait_for_timeout(250); s = await ev(STATE)
            ok(s['ek'] == 'enc-' + e['id'] and not s['pan'] and s['cls'] == 'enc', tag, e['id'], 'did not open as an encounter', s)
            ok(s['lines'] == 1 and s['links'] == len(to) and s['rings'] == len(to) and s['on'] == len(to), tag, e['id'], f'wanted 1 line, {len(to)} curves and rings', s)
            try: await pg.wait_for_function(f"location.hash === '#encp={e['id']}'", timeout=1500); hok = True      # the address follows on the page's 400 ms tick
            except Exception: hok = False
            ok(hok, tag, e['id'], 'address not #encp=', await ev('location.hash'))
            d = await ev("""(() => { const cs = x => x ? getComputedStyle(x).stroke : ''; const l = document.querySelector('#evlayer .ev-link'), g = document.querySelector('#encwall .encg.on');
              return {line: cs(document.querySelector('#evlayer .ev-line')), link: cs(l), ring: cs(document.querySelector('#evlayer .ev-ring')), d: l ? l.getAttribute('d') : '', X: __enc.X, on: g ? g.dataset.enc : null, n: document.querySelectorAll('#encwall .encg.on').length, pill: document.getElementById('hint').textContent}; })()""")
            ok(d['on'] == e['id'] and d['n'] == 1, tag, e['id'], 'its gate is not shown open', d['on'], d['n'])
            ok('encounter' in d['pill'] and e['t'] in d['pill'], tag, e['id'], 'the pill does not name the encounter', d['pill'])
            if to:
                ok(d['line'] == d['link'] == d['ring'] and d['line'] not in ('', 'none', 'rgb(240, 212, 138)'), tag, e['id'], 'the drawing is not in the one encounter colour', d)
                x0 = float(re.match(r'M([\d.]+),', d['d']).group(1)); ok(abs(x0 - (d['X'] - 4)) < .01, tag, e['id'], 'the curves do not start at the gate', x0, d['X'])
        await ev("__map.home()"); await pg.wait_for_timeout(900)
        # a real click on a gate pins; a second click opens the card
        g = await ev(GATES); me = next((x for x in g['gates'] if x['id'] == 'mehter'), None)
        if not me:      # 13 Dec 2026: on a phone gates closer than 24 px gather into a numbered gate; come closer first
            cl = next(x for x in g['gates'] if x['m'] and any('mehter' in s for s in x['m'])); ccx, ccy = (cl['box'][0] + cl['box'][2]) / 2, (cl['box'][1] + cl['box'][3]) / 2
            if W > 700: await pg.mouse.click(ccx, ccy)
            else: await pg.touchscreen.tap(ccx, ccy)
            await pg.wait_for_timeout(1700); g = await ev(GATES); me = next(x for x in g['gates'] if x['id'] == 'mehter')
        cx, cy = (me['box'][0] + me['box'][2]) / 2, (me['box'][1] + me['box'][3]) / 2
        if W > 700: await pg.mouse.click(cx, cy)
        else: await pg.touchscreen.tap(cx, cy)
        await pg.wait_for_timeout(500); s = await ev(STATE); ok(s['ek'] == 'enc-mehter' and not s['pan'] and s['links'] == 4, tag, 'a click on a gate pins it and draws its curves', s)
        await pg.screenshot(path=f'{O}/open_{W}.png')
        if W > 700: await pg.mouse.click(cx, cy)
        else: await pg.touchscreen.tap(cx, cy)
        await pg.wait_for_timeout(1500); s = await ev(STATE); ok(s['pan'] and s['h1'] == 'Ottoman mehter and Europe’s “Turkish style”' and s['hash'] == '#enc=mehter', tag, 'a second click opens the card', s)
        ok(s['crumbs'] == 'Garden > Encounters > ' + s['h1'], tag, 'crumbs', s['crumbs'])
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(400); await ev("__map.home()"); await pg.wait_for_timeout(900)
        s = await ev(STATE); ok(s['ek'] is None and s['cls'] == '' and s['links'] == 0, tag, 'home clears the open gate', s)
        # a numbered gate parts when you come closer
        g = await ev(GATES); cl = next((x for x in g['gates'] if x['m']), None); ok(cl, tag, 'no numbered gate at rest (the test expects the 1960s gates to stand together)')
        if cl:
            cx, cy = (cl['box'][0] + cl['box'][2]) / 2, (cl['box'][1] + cl['box'][3]) / 2
            for _ in range(4):
                if W > 700: await pg.mouse.click(cx, cy)
                else: await pg.touchscreen.tap(cx, cy)
                await pg.wait_for_timeout(1300); g2 = await ev(GATES); single = [x['id'] for x in g2['gates'] if x['id']]
                if all(i in single for i in cl['m']): break
                nx = next((x for x in g2['gates'] if x['m'] and set(x['m']) & set(cl['m'])), None)
                if not nx: break
                cx, cy = (nx['box'][0] + nx['box'][2]) / 2, (nx['box'][1] + nx['box'][3]) / 2
            ok(all(i in single for i in cl['m']), tag, 'the numbered gate did not part into its gates', cl['m'], single)
            vis = [x for x in g2['gates'] if x['id'] in cl['m'] and x['box'][1] > g2['svg'][1] and x['box'][3] < g2['svg'][3] and x['box'][2] <= g2['svg'][2] + .6]
            ok(len(vis) == len(cl['m']), tag, 'after coming closer, not every gate of the group is in view', len(vis), len(cl['m']))
            s = await ev(STATE); ok(s['ek'] is None and not s['pan'], tag, 'coming closer must not open a card', s)
        # keyboard: Enter on a gate opens its card
        if W > 700:
            await ev("__map.home()"); await pg.wait_for_timeout(900); await ev("document.querySelector('#encwall .encg[data-enc=andalus]').focus()"); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(1300)
            s = await ev(STATE); ok(s['pan'] and s['ek'] == 'enc-andalus', tag, 'Enter on a gate opens its card', s)
        ok(not pg._errs, tag, 'page errors', pg._errs[:2]); await ctx.close()


CARD = """(() => { const p = document.getElementById('panel'), t = x => (x ? x.textContent : ''), all = s => [...p.querySelectorAll(s)];
  return {k: t(p.querySelector('.k')), h1: t(p.querySelector('h1')), trad: t(p.querySelector('.enc-trad')), facts: all('dl.enc-facts dt').map(t), vals: all('dl.enc-facts dd').map(t), parts: all('h3.enc-h').map(t),
    note: t(p.querySelector('.enc-note')), mail: (p.querySelector('.enc-note a') || {}).href || '', order: all('.enc-note,h3.enc-h,details.enc-t').map(x => x.tagName),
    recs: all('.enc-hear').map(d => [(d.querySelector('a') || {}).href || '', t(d.querySelector('.enc-lab')), t(d.querySelector('p')), (d.querySelector('a') || {}).target || '']), none: all('.enc-none').map(t),
    works: all('ul.enc-works li').map(li => [t(li.querySelector('b')), t(li.querySelector('.by')), t(li.querySelector('.acts button')), (li.querySelector('.acts a') || {}).href || '']),
    today: t(p.querySelector('.enc-today')), fold: !!p.querySelector('details.enc-t') && !p.querySelector('details.enc-t').open, src: all('details.enc-t ul.src li').map(li => [t(li), (li.querySelector('a') || {}).href || '']),
    foldText: t(p.querySelector('details.enc-t')), rev: t(p.querySelector('.enc-rev')), audio: document.querySelectorAll('audio,video,iframe').length, text: p.textContent,
    wide: p.scrollWidth > p.clientWidth + 1}; })()"""


async def cards(b):
    for W, H in ((1440, 900), (390, 844)):
        ctx, pg = await page(b, W, H); ev = pg.evaluate
        for e in ENC:
            tag = f'card {W} {e["id"]}'
            await pg.goto('about:blank'); await pg.goto(U + '#enc=' + e['id']); await pg.wait_for_timeout(1300); s = await ev(STATE); c = await ev(CARD)
            ok(s['pan'] and s['ek'] == 'enc-' + e['id'] and s['h1'] == e['t'] and s['hash'] == '#enc=' + e['id'], tag, '#enc= did not open the card', s)
            ok(c['k'].lower().startswith('encounter'), tag, 'kicker', c['k']); ok(c['trad'] == e['trad'], tag, 'tradition line')
            ok(c['facts'] == ['Kind', 'Gate', 'Contact', 'Works'] and c['vals'] == [e['kind'], e['d'], e['contact'], e['dates']], tag, 'kind in words; contact and work dates kept apart', c['facts'])
            ok(c['parts'] == ['1Hear it first', '2What happened', '3What crossed over, and how', '4Then hear'], tag, 'the four parts', c['parts'])
            ok(c['note'] == NOTICE and c['mail'] == 'mailto:shmungfroi@gmail.com', tag, 'the notice is missing or altered', c['note'][:60])
            ok(c['order'][0] == 'P' and c['order'][-1] == 'DETAILS', tag, 'notice first, teacher fold last', c['order'])
            ok(len(c['recs']) == len(e['hear']) and all(r[0] == h['u'] and r[1] == h['label'] and r[2] == h['note'] and r[3] == '_blank' for r, h in zip(c['recs'], e['hear'])), tag, 'recordings, each labelled', c['recs'])
            ok(c['none'] == [x['t'] + (' ' + x['ut'] if x.get('u') else '') for x in e.get('nohear', [])], tag, 'the plain “not located yet” lines', c['none'])
            ok(e['happened'].replace('**', '') in c['text'] and e['crossed'].replace('**', '').replace(' ', '') in c['text'].replace(' ', ''), tag, 'parts 2 and 3 text')
            ws = [w for w in e['works'] if w.get('ring') is not False] + [w for w in e['works'] if w.get('ring') is False]
            ok(len(c['works']) == len(ws), tag, 'then hear: works', len(c['works']), len(ws))
            for row, w in zip(c['works'], ws):
                if 'l' in w: ok(row[0] == w['w'] and row[2] == 'In the lantern: ' + N[w['l']]['t'] + ' ›' and row[3].startswith('https://'), tag, 'work row', row)
                else: ok(row[0] == w['t'] and row[2] == '' and row[3] == w['u'], tag, 'unlinked work row', row)
            ok(e['today'] in c['today'], tag, 'today’s practitioners')
            ok(c['fold'] and len(c['src']) == len(e['src']) and all((u == '' and h == '') or h == u for (_, h), (_, u) in zip(c['src'], e['src'])), tag, 'teacher fold: sources with their links', len(c['src']))
            ok(e['inside'] in c['foldText'] and e['prot'] in c['foldText'] and c['rev'] == 'Specialist review: not yet.', tag, 'teacher fold: inside source, protocol, review', c['rev'])
            ok(c['audio'] == 0, tag, 'the page must not play sound'); ok(not c['wide'], tag, 'the card is wider than its panel')
            if e['id'] == 'bali':
                await pg.screenshot(path=f'{O}/card_{W}.png'); await ev("(() => { const p = document.getElementById('panel'), d = p.querySelector('details.enc-t'); d.open = true; d.scrollIntoView(); })()"); await pg.wait_for_timeout(200); await pg.screenshot(path=f'{O}/fold_{W}.png')
        # Back and Forward: an encounter is a place, like an event
        tag = f'back {W}'
        await pg.goto('about:blank'); await pg.goto(U); await pg.wait_for_timeout(1200); await ev("__map.showEvent('enc-bali')"); await pg.wait_for_timeout(900)
        t = await ev("(document.querySelector('#panel ul.enc-works .acts button') || {}).textContent"); await ev("document.querySelector('#panel ul.enc-works .acts button').click()"); await pg.wait_for_timeout(1300)
        s = await ev(STATE); h = await ev("(() => ({cback: (document.querySelector('#panel .cback') || {}).textContent || '', on: [...document.querySelectorAll('#panel .enc-on .lk-b')].map(b => b.textContent), txt: (document.querySelector('#panel .enc-on') || {}).textContent || ''}))()")
        ok(s['pan'] and s['ek'] is None and s['hash'].startswith('#l=') and s['h1'] and s['h1'] in t, tag, 'then hear > lantern', s, t)
        ok(h['cback'] == '‹ Balinese gamelan and three composers', tag, 'the lantern card offers the way back to the encounter', h['cback'])
        ok(h['on'] == ['∩ Balinese gamelan and three composers'] and 'shaped a work here: Tabuh-Tabuhan' in h['txt'], tag, 'the lantern card names its encounter and the work', h)
        await pg.go_back(); await pg.wait_for_timeout(1300); s = await ev(STATE); ok(s['pan'] and s['ek'] == 'enc-bali' and s['hash'] == '#enc=bali' and s['links'] == 3, tag, 'Back returns to the encounter card', s)
        await pg.go_back(); await pg.wait_for_timeout(1300); s = await ev(STATE); ok(not s['pan'] and s['ek'] is None and s['hash'] == '', tag, 'Back again returns to the Garden', s)
        r = await ev("(() => { const r = document.getElementById('ret'); return getComputedStyle(r).display === 'none' ? '' : r.textContent; })()"); ok('Balinese gamelan' in r or 'Ultramodernism' in r or r == '', tag, 'return pill', r)
        await pg.go_forward(); await pg.wait_for_timeout(1300); s = await ev(STATE); ok(s['pan'] and s['ek'] == 'enc-bali', tag, 'Forward reopens the encounter card', s)
        await pg.go_forward(); await pg.wait_for_timeout(1300); s = await ev(STATE); ok(s['pan'] and s['hash'].startswith('#l='), tag, 'Forward again reopens the lantern', s)
        # the lantern card's own link back
        await ev("document.querySelector('#panel .enc-on .lk-b').click()"); await pg.wait_for_timeout(1300); s = await ev(STATE); ok(s['pan'] and s['ek'] == 'enc-bali', tag, 'the lantern card’s encounter link opens the card', s)
        # a pinned gate is exploring, not a place; a bad id is ignored
        await pg.goto('about:blank'); await pg.goto(U + '#encp=ewe'); await pg.wait_for_timeout(1300); s = await ev(STATE); ok(not s['pan'] and s['ek'] == 'enc-ewe' and s['hash'] == '#encp=ewe' and s['links'] == 1, tag, '#encp= pins the gate', s)
        await pg.goto('about:blank'); await pg.goto(U + '#enc=nonsense'); await pg.wait_for_timeout(1300); s = await ev(STATE); ok(not s['pan'] and s['ek'] is None, tag, 'a bad #enc= is ignored', s)
        await pg.goto('about:blank'); await pg.goto(U + '#e=enc-bali'); await pg.wait_for_timeout(1300); s = await ev(STATE); ok(s['hash'] in ('#enc=bali', '#e=enc-bali') or (await ev('location.hash')) in ('#enc=bali', '#e=enc-bali'), tag, 'old #e= link', s['hash'])
        ok(not pg._errs, tag, 'page errors', pg._errs[:2]); await ctx.close()


async def finding(b):
    for W, H in ((1440, 900), (1024, 768), (390, 844)):
        tag = f'find {W}'; ctx, pg = await page(b, W, H, U + '#lens=x'); ev = pg.evaluate
        # the lens
        L = await ev("""(() => ({rings: document.querySelectorAll('#lens circle').length, ln: [...document.querySelectorAll('#map .fm.ln')].map(g => g.dataset.id).sort(), chip: document.getElementById('lensbar').textContent,
          stroke: [...new Set([...document.querySelectorAll('#lens circle')].map(c => c.getAttribute('stroke')))], dash: [...document.querySelectorAll('#lens circle')].filter(c => c.getAttribute('stroke-dasharray')).length, enc: getComputedStyle(document.documentElement).getPropertyValue('--enc').trim(), set: [...__enc.lanterns].sort()}))()""")
        ok(L['ln'] == sorted(RING) and L['rings'] == len(RING) and L['set'] == sorted(RING), tag, 'the lens rings exactly the lanterns holding a work shaped by an encounter', L['rings'], len(RING), sorted(set(L['ln']) ^ RING))
        ok(L['stroke'] == [L['enc']] and L['dash'] == 0, tag, 'one colour, one ring style', L['stroke'], L['dash'])
        ok('Encounters' in L['chip'] and str(len(RING)) in L['chip'], tag, 'lens chip', L['chip'])
        await ev("document.querySelector('.rail button[data-sheet=lenses]').click()"); await pg.wait_for_timeout(300)
        S = await ev("""(() => { const sh = document.getElementById('sheet'), lz = [...sh.querySelectorAll('.lz')].map(l => [l.textContent, l.title, l.querySelector('input').checked]); return {lz, note: (sh.querySelector('.enc-note') || {}).textContent || '', txt: sh.textContent}; })()""")
        ok(S['lz'][-1][0] == 'Encounters' + str(len(RING)) and S['lz'][-1][1] == f'{len(RING)} lanterns holding a work shaped by an encounter' and S['lz'][-1][2], tag, 'the lens row and its wording', S['lz'][-1])
        ok(len(S['lz']) == 5 and S['lz'][0][0].startswith('Women composers'), tag, 'the four earlier lenses keep their places', [x[0] for x in S['lz']])
        ok(S['note'] == NOTICE and 'not the whole form' in S['txt'], tag, 'the lens carries the notice and says a work, not a form')
        await pg.screenshot(path=f'{O}/lens_{W}.png')
        await ev("document.querySelector('#sheet .lz:last-of-type input').click()"); await pg.wait_for_timeout(300); n = await ev("document.querySelectorAll('#lens circle').length"); ok(n == 0, tag, 'the lens turns off', n)
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
        # Search
        for word, want in (('gamelan', ['Balinese gamelan and three composers', 'Sundanese musicians at the Paris Exposition']), ('Burleigh', ['Spirituals, through Harry T. Burleigh']), ('turandot', ['“Mo Li Hua” in a music box']), ('Alorwoyie', ['Ewe drumming, Gideon Alorwoyie and Steve Reich'])):
            await pg.click('#q'); await pg.keyboard.type(word, delay=15); await pg.wait_for_timeout(350); r = await ev("[...document.querySelectorAll('#res .xres')].map(b => b.firstChild.textContent)")
            ok(all('∩ ' + w in r for w in want), tag, f'search “{word}”', r)
            if word == 'Burleigh':
                await ev("document.querySelector('#res .xres').click()"); await pg.wait_for_timeout(1300); s = await ev(STATE); ok(s['pan'] and s['ek'] == 'enc-burleigh', tag, 'a search result opens the card', s); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
            else: await pg.keyboard.press('Escape'); await pg.wait_for_timeout(150)
        await pg.click('#q'); await pg.keyboard.type('phonograph', delay=15); await pg.wait_for_timeout(350); r = await ev("[document.querySelectorAll('#res .xres').length, document.querySelectorAll('#res .eres').length]"); ok(r == [0, 1], tag, 'events still found, and not as encounters', r)
        await pg.keyboard.press('Escape'); await ev("__map.home()"); await pg.wait_for_timeout(700)
        # Events
        await ev("document.querySelector('.rail button[data-sheet=events]').click()"); await pg.wait_for_timeout(300)
        S = await ev("""(() => { const sh = document.getElementById('sheet'); return {h: [...sh.querySelectorAll('h3')].map(h => h.textContent), enc: [...sh.querySelectorAll('.enc-b')].map(b => b.firstChild.textContent), note: (sh.querySelector('.enc-note') || {}).textContent || '', all: sh.querySelectorAll('button:not(.tp-x)').length}; })()""")
        ok(S['h'][0] == f'ENCOUNTERS · {len(ENC)}' and S['h'][1].startswith('EVENTS IN TIME · 91'), tag, 'Events: encounters listed, events still 91', S['h'])
        ok(S['enc'] == ['∩ ' + e['t'] for e in sorted(ENC, key=lambda e: e['y'])] and S['note'] == NOTICE and S['all'] == 91 + len(ENC), tag, 'Events: every encounter in year order, with the notice', S['enc'][:2], S['all'])
        if W == 1440: await pg.screenshot(path=f'{O}/events_{W}.png')
        await ev("[...document.querySelectorAll('#sheet .enc-b')].find(b => b.textContent.includes('November Steps')).click()"); await pg.wait_for_timeout(1300); s = await ev(STATE); ok(s['pan'] and s['ek'] == 'enc-novembersteps', tag, 'Events: a row opens the card', s)
        await ev("[...document.querySelectorAll('#crumbs button')][1].click()"); await pg.wait_for_timeout(400); k = await ev("document.getElementById('sheet').classList.contains('open') && document.getElementById('sheet').dataset.kind"); ok(k == 'events', tag, 'the Encounters crumb opens the list', k)
        await pg.keyboard.press('Escape'); await ev("__map.home()"); await pg.wait_for_timeout(700)
        # A-Z (the rail shows it on wide screens only)
        if await ev("(() => { const b = document.querySelector('.rail button[data-sheet=az]'); return !!b && b.offsetParent !== null; })()"):
            await ev("document.querySelector('.rail button[data-sheet=az]').click()"); await pg.wait_for_timeout(300)
            S = await ev("""(() => { const sh = document.getElementById('sheet'); return {h: [...sh.querySelectorAll('h3')].map(h => h.textContent), enc: [...sh.querySelectorAll('.enc-b')].map(b => b.firstChild.textContent), lan: sh.querySelectorAll('button:not(.tp-x):not(.enc-b)').length}; })()""")
            ok(S['h'] == ['EVERY LANTERN, A–Z', 'EVERY ENCOUNTER, A–Z'] and len(S['enc']) == len(ENC) and S['lan'] > 200, tag, 'A–Z lists the encounters after the lanterns', S['h'], len(S['enc']))
            await ev("document.querySelector('#sheet .enc-b').click()"); await pg.wait_for_timeout(1300); s = await ev(STATE); ok(s['pan'] and (s['ek'] or '').startswith('enc-'), tag, 'A–Z: a row opens the card', s)
            await pg.keyboard.press('Escape'); await ev("__map.home()"); await pg.wait_for_timeout(700)
        elif W == 1440: E(tag, 'the A–Z button is missing on a desktop screen')
        # the Guide
        await ev("document.querySelector('.rail button[data-sheet=guide]').click()"); await pg.wait_for_timeout(300)
        S = await ev("""(() => { const sh = document.getElementById('sheet'), p = [...sh.querySelectorAll('p')].find(p => p.firstChild && p.firstChild.textContent === 'Gates in the wall ∩:'); return {gate: p ? p.textContent : '', next: p && p.nextElementSibling ? p.nextElementSibling.className + '|' + p.nextElementSibling.textContent : '', n: sh.querySelectorAll('.enc-note').length, lens: sh.textContent.includes('Aboriginal and Torres Strait Islander music, encounters)')}; })()""")
        ok('year of first contact' in S['gate'] and 'not a border between peoples' in S['gate'] and 'shaped a work, not a whole form' in S['gate'], tag, 'the Guide explains the gates and the wall', S['gate'][:80])
        ok(S['next'] == 'enc-note|' + NOTICE and S['n'] == 1 and S['lens'], tag, 'the Guide carries the notice, once, beside the gates', S['next'][:60], S['n'])
        if W in (1440, 390): await ev("document.querySelector('#sheet .enc-note').scrollIntoView({block: 'center'})"); await pg.wait_for_timeout(200); await pg.screenshot(path=f'{O}/guide_{W}.png')
        ok(not pg._errs, tag, 'page errors', pg._errs[:2]); await ctx.close()


async def hidden(b):
    tag = 'hidden'
    async def route(r):
        body = open(REPO + '/gx_data.js', encoding='utf-8').read(); a = '{"id":"paris1889","n":"E6"'; assert body.count(a) == 1
        await r.fulfill(body=body.replace(a, '{"hidden":true,"id":"paris1889","n":"E6"'), content_type='text/javascript; charset=utf-8')
    ctx, pg = await page(b, 1440, 900, U + '#lens=x', route); ev = pg.evaluate
    g = await ev(GATES); seen = [x['id'] for x in g['gates'] if x['id']] + [i for x in g['gates'] if x['m'] for i in x['m']]
    ok('paris1889' not in seen and len(seen) == len(ENC) - 1 and not await ev("!!document.querySelector('#encwall [data-enc=paris1889]')"), tag, 'its gate is gone', seen)
    L = await ev("[...document.querySelectorAll('#map .fm.ln')].map(g => g.dataset.id).sort()"); ok(L == sorted(RING - {'imppiano'}) and 'imppiano' in RING, tag, 'its lens ring is gone', sorted(set(L) ^ RING))
    await ev("document.querySelector('.rail button[data-sheet=events]').click()"); await pg.wait_for_timeout(300); S = await ev("[document.querySelector('#sheet h3').textContent, [...document.querySelectorAll('#sheet .enc-b')].some(b => b.textContent.includes('Sundanese'))]")
    ok(S == [f'ENCOUNTERS · {len(ENC) - 1}', False], tag, 'it is gone from the Events list', S); await pg.keyboard.press('Escape')
    await pg.click('#q'); await pg.keyboard.type('Sundanese', delay=15); await pg.wait_for_timeout(350); r = await ev("document.querySelectorAll('#res .xres').length"); ok(r == 0, tag, 'search does not find it', r); await pg.keyboard.press('Escape')
    await ev("__map.choose('imppiano', true)"); await pg.wait_for_timeout(900); r = await ev("!!document.querySelector('#panel .enc-on')"); ok(not r, tag, 'the lantern card does not name it')
    await pg.goto('about:blank'); await pg.goto(U + '#enc=paris1889'); await pg.wait_for_timeout(1300); s = await ev(STATE); ok(not s['pan'] and s['ek'] is None and 'Sundanese' not in await ev("document.body.textContent"), tag, 'its card cannot be opened by link', s)
    await pg.goto('about:blank'); await pg.goto(U + '#enc=bali'); await pg.wait_for_timeout(1300); s = await ev(STATE); ok(s['pan'] and s['ek'] == 'enc-bali', tag, 'the other cards still open', s)
    ok(not pg._errs, tag, 'page errors', pg._errs[:2]); await ctx.close()


async def main():
    srv = subprocess.Popen(['python3', SERVE, str(PORT), REPO], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=CHROME)
            for part in (wall, opening, cards, finding, hidden):
                try: await part(b)
                except Exception as x: E(part.__name__, 'stopped:', repr(x)[:300])
            await b.close()
    finally: srv.terminate()
    print('errors', errs)
    _sys.exit(1 if errs else 0)

asyncio.run(main())
