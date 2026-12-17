"""Art pass, 9-10 Dec 2026: nothing may overlap, clip or crowd. Lantern names keep clear of the garden wall and its gates; the Return pill
sits in the header, clear of the spires; the zoom box leaves the wall reachable; gates are a finger's size on a phone.
10 Dec: the same at tablet, narrow-desktop and phone sizes: header (title, crumbs, search), spire-name strip, storey names, left sheet against the
strip, footer and minimap, the home view's wall against the zoom box, lit names against the gates and the strip, the pill's width.
18 Dec: every spire whole on screen at home, spire names over their own spires and 6 px apart, phone sheets end clear of the tool bar,
the footer rests under an open sheet, the keyboard spire's left edge can be reached when zoomed in. Prints errors []."""
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); from _env import REPO, SERVE, SHOTS, CHROME
import asyncio, subprocess, time
from playwright.async_api import async_playwright
PORT = 8951
U = f'http://localhost:{PORT}/index.html'

LABELS = """(() => { const hits = [];
  const gates = [...document.querySelectorAll('#encwall .encg')].filter(g => g.style.display !== 'none' && g.getClientRects().length).map(g => g.getBoundingClientRect());
  const wall = document.querySelector('#encwall .enc-wall').getBoundingClientRect();
  document.querySelectorAll('#map .fm text').forEach(t => { if (+getComputedStyle(t).opacity === 0 || !t.getClientRects().length) return; const r = t.getBoundingClientRect(); if (!r.width) return;
    if (!(r.right < wall.left - 1 || r.left > wall.right + 1 || r.bottom < wall.top || r.top > wall.bottom)) hits.push('wall: ' + t.textContent);
    gates.forEach(q => { if (!(r.right < q.left || r.left > q.right || r.bottom < q.top || r.top > q.bottom)) hits.push('gate: ' + t.textContent); }); });
  return hits.join('; '); })()"""
PILL = """(() => { const w = document.getElementById('retw'); if (getComputedStyle(w).display === 'none') return 'no pill'; const r = w.getBoundingClientRect(), top = document.querySelector('.top').getBoundingClientRect();
  const hit = []; if (r.bottom > top.bottom || r.top < top.top) hit.push('outside the header'); const q = document.querySelector('.search').getBoundingClientRect(); if (r.right > q.left) hit.push('over the search box');
  const c = document.getElementById('crumbs').lastElementChild; if (c && r.left < c.getBoundingClientRect().right) hit.push('over the breadcrumbs');
  const e = document.elementFromPoint(r.left + 20, r.top + r.height / 2); if (!e || !e.closest('#retw')) hit.push('covered by ' + (e && (e.id || e.className || e.tagName)));
  return hit.join(', '); })()"""
BOX = """(() => { const l = document.querySelector('.ladder').getBoundingClientRect(), w = document.querySelector('#encwall .enc-wall').getBoundingClientRect(); return [l.left, w.right]; })()"""


HDR = """(() => { const bad = [], q = document.querySelector('.search').getBoundingClientRect(), cr = document.getElementById('crumbs'), t = document.querySelector('.top .t').getBoundingClientRect();
  if (innerWidth >= 761 && t.right > q.left + .5) bad.push('title over the search box');
  if (getComputedStyle(cr).display !== 'none') { const c = cr.getBoundingClientRect(); if (c.right > q.left + .5) bad.push('crumbs run into the search box'); if (c.left < t.right - .5) bad.push('crumbs over the title');
    [...cr.children].filter(k => k.style.display !== 'none').forEach(k => { const r = k.getBoundingClientRect(); if (r.right > c.right + 1) bad.push('a crumb runs past its box: ' + k.textContent); }); }
  const fl = [...document.querySelectorAll('#fams .fam')].filter(f => f.style.display !== 'none' && f.getClientRects().length).map(f => { const g = document.createRange(); g.selectNodeContents(f); const r = g.getBoundingClientRect(); return [f.textContent, r.left, r.right]; }).sort((a, b) => a[1] - b[1]);
  fl.forEach((a, i) => { if (a[1] < -.5 || a[2] > innerWidth + .5) bad.push('spire name off screen: ' + a[0]); if (i && a[1] < fl[i - 1][2] - .5) bad.push('spire names touch: ' + fl[i - 1][0] + ' / ' + a[0]); });
  const el = [...document.querySelectorAll('#eras .era')].filter(e => e.style.display !== 'none' && e.getClientRects().length).map(e => [e.firstChild.textContent, e.getBoundingClientRect()]).sort((a, b) => a[1].top - b[1].top);
  el.forEach((a, i) => { if (i && a[1].top < el[i - 1][1].bottom - .5) bad.push('storey names on each other: ' + el[i - 1][0] + ' / ' + a[0]); });
  return bad.join('; '); })()"""
EDGES = """(() => { const bad = [], v = __map.view, ox = document.querySelector('#map').getBoundingClientRect().left;      /* 18 Dec 2026: every spire whole on screen at home; a name stays over its own spire, 6 px from the next, and is not painted over */
  for (const F in __map.LAY.fams) { const q = __map.LAY.fams[F], a = ox + v.tx + q.x0 * v.k, b = ox + v.tx + q.x1 * v.k; if (a < ox - .5 || b > innerWidth + .5) bad.push('spire cut by the map or screen edge: ' + F + ' ' + Math.round(a) + '..' + Math.round(b)); }
  const fl = [...document.querySelectorAll('#fams .fam')].filter(f => f.style.display !== 'none' && f.getClientRects().length).map(f => { const g = document.createRange(); g.selectNodeContents(f); return [f, g.getBoundingClientRect(), f.getBoundingClientRect()]; }).sort((a, b) => a[1].left - b[1].left);
  fl.forEach((a, i) => { const r = a[1], band = a[2], mid = (r.left + r.right) / 2, name = a[0].textContent; if (mid < band.left - .5 || mid > band.right + .5) bad.push('spire name off its spire: ' + name); if (r.left < ox + 1.5 || r.right > innerWidth - 1.5) bad.push('spire name at the edge: ' + name + ' ' + r.left.toFixed(1) + '..' + r.right.toFixed(1));
    if (i && r.left - fl[i - 1][1].right < 5.5) bad.push('spire names crowd: ' + fl[i - 1][0].textContent + ' / ' + name + ' ' + (r.left - fl[i - 1][1].right).toFixed(1) + 'px');
    [r.left + 1.5, r.right - 1.5].forEach(x => { const e = document.elementFromPoint(x, (r.top + r.bottom) / 2); if (!e || e.closest('.fam') !== a[0]) bad.push('spire name painted over: ' + name); }); });
  return bad.join('; '); })()"""
FOOTREST = """(() => { const f = document.getElementById('foot'), cs = getComputedStyle(f), open = document.getElementById('sheet').classList.contains('open');      /* 18 Dec 2026 (15a): the footer rests while a sheet is open */
  const seen = f.getClientRects().length && cs.display !== 'none' && +cs.opacity > .05; return !open ? 'the sheet is not open' : seen ? 'the footer shows beside an open sheet' : cs.display !== 'none' && cs.pointerEvents !== 'none' ? 'the resting footer can still be clicked' : !document.body.classList.contains('sheeton') ? 'body.sheeton missing' : ''; })()"""
REACH = """(() => { const v = __map.view, q = __map.LAY.fams.keyboard, r = document.querySelector('#map').getBoundingClientRect(), x = r.left + v.tx + q.x0 * v.k;      /* 18 Dec 2026: zoomed in and dragged fully right, the keyboard spire's left edge is in view */
  return v.k < 3 ? 'did not zoom in (k ' + v.k.toFixed(2) + ')' : x < r.left - .5 ? 'the left edge of the keyboard spire is ' + Math.round(r.left - x) + 'px out of reach' : ''; })()"""
SHEETEND = """(() => { const s = document.getElementById('sheet'); s.scrollTop = 1e6; const sr = s.getBoundingClientRect(); let low = 0; s.querySelectorAll('*').forEach(e => { if (!e.getClientRects().length || e.children.length) return; const r = e.getBoundingClientRect(); if (r.height && r.bottom > low) low = r.bottom; });
  const gap = sr.bottom - low; s.scrollTop = 0; return gap < 20 ? 'the last line ends ' + gap.toFixed(1) + 'px above the tool bar (under 20)' : ''; })()"""
HOMEGATES = """(() => { const l = document.querySelector('.ladder'); if (!l.getClientRects().length || +getComputedStyle(l).opacity < .05) return '';      /* a ladder at rest out of sight (13 Dec 2026) covers nothing */ const q = l.getBoundingClientRect(), bad = [];
  document.querySelectorAll('#encwall .encg').forEach(g => { if (g.style.display === 'none') return; const r = g.querySelector('.hitc').getBoundingClientRect(); if (!(r.right < q.left || r.left > q.right || r.bottom < q.top || r.top > q.bottom)) bad.push(g.dataset.enc || 'cluster'); });
  return bad.length ? 'gate behind the zoom box: ' + bad.join(',') : ''; })()"""
SHEETBOX = """(() => { const s = document.getElementById('sheet').getBoundingClientRect(), bad = [], hit = (a, b) => !(a.right <= b.left || a.left >= b.right || a.bottom <= b.top || a.top >= b.bottom);
  if (innerWidth >= 760) { document.querySelectorAll('#fams .fam,#foot,.mm').forEach(e => { if (!e.getClientRects().length || getComputedStyle(e).display === 'none') return; if (hit(s, e.getBoundingClientRect())) bad.push('sheet over ' + (e.id || e.className)); }); }
  else { const r = document.querySelector('.rail').getBoundingClientRect(); if (s.bottom > r.top + 1) bad.push('sheet runs under the tool bar'); }
  if (s.bottom > innerHeight + .5) bad.push('sheet off the bottom'); return bad.join('; '); })()"""
LITLABELS = """(() => { const bad = [], gs = [...document.querySelectorAll('#encwall .encg')].filter(g => g.style.display !== 'none' && g.getClientRects().length).map(g => g.querySelector('.enc-arch').getBoundingClientRect());
  const wall = document.querySelector('#encwall .enc-wall').getBoundingClientRect(), strip = [...document.querySelectorAll('#fams .fam')].filter(f => f.style.display !== 'none' && f.getClientRects().length).map(f => f.getBoundingClientRect()), pan = document.getElementById('panel'), pr = getComputedStyle(pan).display !== 'none' ? pan.getBoundingClientRect() : null;
  const hit = (r, q) => !(r.right < q.left || r.left > q.right || r.bottom < q.top || r.top > q.bottom);
  document.querySelectorAll('#map .fm text').forEach(t => { if (+getComputedStyle(t).opacity === 0 || !t.getClientRects().length) return; const r = t.getBoundingClientRect(); if (!r.width || r.right < 0 || r.left > innerWidth) return;
    if (gs.some(q => hit(r, q))) bad.push('gate: ' + t.textContent); else if (r.left < wall.left && r.right > wall.left - 1 && r.bottom > wall.top && r.top < wall.bottom) bad.push('wall: ' + t.textContent);
    if (!t.closest('.fm.on,.fm.me,.fm.rtn')) return;      /* the lit names are the subject of the frame; the rest of the map may run under a card or off the screen */
    if (strip.some(q => hit(r, q))) bad.push('strip: ' + t.textContent); if (r.left < -.5 || r.right > innerWidth + .5) bad.push('screen edge: ' + t.textContent);
    if (pr && pr.left > 0 && r.right > pr.left + 1 && r.left < pr.left) bad.push('card edge: ' + t.textContent); if (pr && pr.left <= 0 && pr.top > 0 && r.bottom > pr.top + 1 && r.top < pr.top) bad.push('card top: ' + t.textContent); });
  return bad.join('; '); })()"""
PILLFIT = """(() => { const w = document.getElementById('retw'); if (getComputedStyle(w).display === 'none') return 'no pill'; const r = w.getBoundingClientRect(), bad = [];
  if (r.right > innerWidth + .5 || r.left < -.5) bad.push('off the screen (' + Math.round(r.left) + ' to ' + Math.round(r.right) + ')'); const x = document.getElementById('retx').getBoundingClientRect(); if (x.right > innerWidth + .5) bad.push('the x is off the screen');
  const top = document.querySelector('.top').getBoundingClientRect(); if (r.top >= top.top - 1 && r.bottom <= top.bottom + 1) { const q = document.querySelector('.search').getBoundingClientRect(); if (r.right > q.left) bad.push('over the search box'); const c = document.getElementById('crumbs').lastElementChild; if (c && c.style.display !== 'none' && r.left < c.getBoundingClientRect().right) bad.push('over the crumbs'); }
  const e = document.elementFromPoint(Math.min(innerWidth - 2, r.left + 20), r.top + r.height / 2); if (!e || !e.closest('#retw')) bad.push('covered by ' + (e && (e.id || e.className || e.tagName)));
  return bad.join(', '); })()"""
HINT = """(() => { const h = document.getElementById('hint'); if (getComputedStyle(h).display === 'none') return ''; const r = h.getBoundingClientRect(), bad = [], hit = (a, b) => !(a.right <= b.left || a.left >= b.right || a.bottom <= b.top || a.top >= b.bottom);
  document.querySelectorAll('.mm,.ladder,.rail,#foot,#trail').forEach(e => { if (e.getClientRects().length && getComputedStyle(e).display !== 'none' && hit(r, e.getBoundingClientRect())) bad.push('hint over ' + (e.id || e.className)); });
  if (r.left < 0 || r.right > innerWidth) bad.push('hint off the screen'); return bad.join('; '); })()"""
SIZES = [(761, 700, False), (768, 1024, True), (820, 1180, True), (1024, 768, True), (1180, 820, True), (1194, 834, True), (1366, 1024, True), (390, 844, True), (360, 740, True), (430, 932, True)]

async def main():
    srv = subprocess.Popen(['python3', SERVE, str(PORT), REPO], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    errs = []
    def E(*a): errs.append(' '.join(str(x) for x in a))
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=CHROME)
            for W, H in [(1280, 720), (1440, 900), (1920, 1080)]:
                pg = await (await b.new_context(viewport={'width': W, 'height': H})).new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
                await pg.goto(U); await pg.wait_for_timeout(1800)
                for tag, hash_ in [('Symphony card', 'l=symphony'), ('Orchestra spire', 'p=orchestra')]:
                    if tag == 'Orchestra spire': await pg.evaluate("document.querySelector('#panel .x').click()"); await pg.wait_for_timeout(400)
                    await pg.evaluate(f"location.hash = '{hash_}'"); await pg.wait_for_timeout(1400)
                    c = await pg.evaluate(LABELS)
                    if c: E(f'{W}: names over the wall at {tag}: {c}')
                await pg.evaluate("location.hash = ''"); await pg.wait_for_timeout(600)
                await pg.evaluate("location.hash = 'l=sonataform'"); await pg.wait_for_timeout(900)
                await pg.evaluate("document.querySelector('#panel .x').click()"); await pg.wait_for_timeout(700)
                c = await pg.evaluate(PILL)
                if c: E(f'{W}: Return pill: {c}')
                await pg.evaluate("location.hash = ''"); await pg.evaluate("__map.home()"); await pg.wait_for_timeout(900)      # 18 Dec 2026: the left edge can be reached
                r = await pg.evaluate("(() => { const r = document.querySelector('#map').getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; })()"); cy = r[1] + r[3] * .5
                await pg.mouse.move(r[0] + r[2] * .3, cy)
                for _ in range(6): await pg.mouse.wheel(0, -300); await pg.wait_for_timeout(120)
                for _ in range(8):
                    await pg.mouse.move(r[0] + 40, cy); await pg.mouse.down(); await pg.mouse.move(r[0] + r[2] - 40, cy, steps=6); await pg.mouse.up(); await pg.wait_for_timeout(120)
                await pg.wait_for_timeout(500); c = await pg.evaluate(REACH)
                if c: E(f'{W}: left edge: {c}')
                await pg.goto(U + '#'); await pg.reload(); await pg.wait_for_timeout(1800)      # a fresh page: nothing pinned, so a drag pans
                await pg.evaluate("location.hash = 'p=orchestra'"); await pg.wait_for_timeout(1500)
                await pg.evaluate("__map.fitBox(1500, 380, 1700, 480, 6)"); await pg.wait_for_timeout(1800); lw = await pg.evaluate(BOX)      # the view as far right as it will go, close in
                OP = "+getComputedStyle(document.querySelector('.ladder')).opacity"      # 13 Dec 2026: the ladder rests out of sight when still and shows on movement, so it takes no width
                await pg.mouse.move(5, 5); await pg.wait_for_timeout(3400); op = await pg.evaluate(OP)
                if op > .05: E(f'{W}: the ladder does not rest out of sight when still (opacity {op})')
                await pg.mouse.move(W / 2, H / 2); await pg.mouse.move(W / 2 + 6, H / 2 + 6); await pg.wait_for_timeout(700); op = await pg.evaluate(OP)
                if op < .95: E(f'{W}: the ladder does not appear when the pointer moves over the map (opacity {op})')
                await pg.click('#zin'); await pg.mouse.move(5, 5); await pg.wait_for_timeout(3400); op = await pg.evaluate(OP)      # a mouse click must not hold it open
                if op > .05: E(f'{W}: the ladder stays up after a click on its button (opacity {op})')
            for W, H, mob in SIZES:                                  # tablet, narrow desktop and phone sizes (10 Dec 2026)
                ctx = await b.new_context(viewport={'width': W, 'height': H}, is_mobile=mob, has_touch=mob); pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
                await pg.goto(U); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(1500); T = f'{W}x{H}'
                await pg.evaluate('__map.home()'); await pg.wait_for_timeout(900)
                for tag, js in [('header', HDR), ('home view', HOMEGATES), ('edges', EDGES)]:
                    c = await pg.evaluate(js)
                    if c: E(f'{T}: {tag}: {c}')
                for kind in ('families', 'events', 'voices'):
                    await pg.click(f'.rail button[data-sheet={kind}]'); await pg.wait_for_timeout(700)
                    c = await pg.evaluate(SHEETBOX)
                    if c: E(f'{T}: {kind} sheet: {c}')
                    c = await pg.evaluate(FOOTREST)
                    if c: E(f'{T}: {kind} sheet: {c}')
                    c = await pg.evaluate(HDR)
                    if c: E(f'{T}: header with the {kind} sheet open: {c}')
                    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(250)
                    c = await pg.evaluate("(() => { const open = document.getElementById('sheet').classList.contains('open'), on = document.body.classList.contains('sheeton'), f = document.getElementById('foot'), cs = getComputedStyle(f); return open !== on ? 'body.sheeton does not follow the sheet (sheet open: ' + open + ')' : !open && cs.display !== 'none' && !document.body.classList.contains('pinned') && (+cs.opacity < .95 || cs.pointerEvents === 'none') ? 'the footer did not come back when the sheet closed' : ''; })()")
                    if c: E(f'{T}: {kind} sheet closed: {c}')
                await pg.evaluate("__map.choose('nationalorch', true)"); await pg.wait_for_timeout(1700)
                for tag, js in [('header with a card open', HDR), ('lit names with a card open', LITLABELS)]:
                    c = await pg.evaluate(js)
                    if c: E(f'{T}: {tag}: {c}')
                await pg.evaluate("document.querySelector('#panel .x').click()"); await pg.wait_for_timeout(500)
                await pg.evaluate("__map.home()"); await pg.wait_for_timeout(600)
                lid = await pg.evaluate("[...document.querySelectorAll('#map .fm')].sort((a, b) => b.textContent.length - a.textContent.length)[0].dataset.id")      # the longest name makes the widest pill
                await pg.evaluate(f"__map.choose({lid!r}, true)"); await pg.wait_for_timeout(1400); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(1300)
                c = await pg.evaluate(PILLFIT)
                if c not in ('', 'no pill'): E(f'{T}: Return pill with the longest name: {c}')
                c = await pg.evaluate(HINT)
                if c: E(f'{T}: pinned-lantern bar: {c}')
                if W < 760:                                          # 18 Dec 2026 (S5): a phone sheet scrolled to its end leaves room above the tool bar
                    for kind in ('families', 'eras', 'voices', 'events', 'lenses', 'styles', 'dances', 'journeys', 'glossary', 'az', 'guide'):
                        await pg.evaluate(f"document.querySelector('.rail button[data-sheet={kind}]').click()"); await pg.wait_for_timeout(500)
                        c = await pg.evaluate(SHEETEND)
                        if c: E(f'{T}: {kind} sheet: {c}')
                        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
                await ctx.close()
            for W, H, mob in [(1440, 900, False), (390, 844, True)]:      # a spread of lantern cards: names clear of the gates, the strip and the card edge
                ctx = await b.new_context(viewport={'width': W, 'height': H}, is_mobile=mob, has_touch=mob); pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
                await pg.goto(U); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(1500)
                ids = await pg.evaluate("(() => { const k = Object.keys(__map.LAY.nodes); return Array.from({length: 24}, (_, i) => k[Math.floor(i * k.length / 24)]); })()")
                for lid in ids:
                    await pg.evaluate(f"__map.choose({lid!r}, true)"); await pg.wait_for_timeout(1300)
                    c = await pg.evaluate(LITLABELS)
                    if c: E(f'{W}: card {lid}: {c}')
                    await pg.evaluate("(() => { const x = document.querySelector('#panel .x'); if (x) x.click(); })()"); await pg.wait_for_timeout(350)
                await ctx.close()
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True); pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(U); await pg.wait_for_timeout(1800)
            g = await pg.evaluate("(() => [...document.querySelectorAll('#encwall .encg')].filter(g => g.style.display !== 'none').map(g => { const r = g.querySelector('.hitc').getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height), Math.round(r.right)]; }))()")
            if not g: E('390: no gates drawn')
            for w, h, right in g:
                if w < 20 or h < 20: E(f'390: a gate is {w}x{h}px, under a finger'); break
                if right > 390: E(f'390: a gate runs off the screen (right edge {right}px)'); break
            await b.close()
    finally:
        srv.kill()
    print('errors', errs)
asyncio.run(main())
