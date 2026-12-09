"""Art pass, 9 Dec 2026: nothing may overlap, clip or crowd. Lantern names keep clear of the garden wall and its gates; the Return pill
sits in the header, clear of the spires; the zoom box leaves the wall reachable; gates are a finger's size on a phone. Prints errors []."""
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
                await pg.goto(U + '#'); await pg.reload(); await pg.wait_for_timeout(1800)      # a fresh page: nothing pinned, so a drag pans
                await pg.evaluate("location.hash = 'p=orchestra'"); await pg.wait_for_timeout(1500)
                await pg.evaluate("__map.fitBox(1500, 380, 1700, 480, 6)"); await pg.wait_for_timeout(1800); lw = await pg.evaluate(BOX)      # the view as far right as it will go, close in
                if lw[1] > lw[0] - 4: E(f'{W}: the wall cannot be brought clear of the zoom box (wall right {lw[1]:.0f}, box left {lw[0]:.0f})')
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
