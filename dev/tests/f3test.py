import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); from _env import REPO, SERVE, SHOTS, CHROME
from _check import want, check, gt, ge, ne, starts, nonempty
import asyncio, subprocess, time, json
from playwright.async_api import async_playwright
srv = subprocess.Popen(['python3',SERVE,'8905',REPO], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
O=SHOTS + '/f3'
ST="JSON.stringify({h1:(document.querySelector('#panel h1')||{}).textContent||'', glows:document.querySelectorAll('#reach .rl-glow').length, spots:document.querySelectorAll('#reachspots .spot').length, rib:document.querySelectorAll('#reach .rb-rib').length, list:document.querySelectorAll('#panel .reach li').length, pan:document.body.classList.contains('pan')})"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); pg = await b.new_page(viewport={'width':1600,'height':1000}); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type=='error' and errs.append(m.text))
        await pg.goto('http://localhost:8905/index.html'); await pg.wait_for_timeout(1200)
        async def st(label, shot=None):
            await pg.wait_for_timeout(1000); s = json.loads(await pg.evaluate(ST)); print(label.ljust(22), json.dumps(s, ensure_ascii=False))
            if shot: await pg.screenshot(path=f'{O}/{shot}.png')
            return s
        await pg.click('.rail button[data-sheet="styles"]'); await pg.wait_for_timeout(300)
        n = await pg.evaluate("document.querySelectorAll('#sheet button:not(.tp-x)').length"); rows = await pg.evaluate("[...document.querySelectorAll('#sheet button:not(.tp-x)')].slice(0,3).map(b=>b.textContent)"); print('sheet rows', n, rows)
        check(errs, 'styles sheet: lists the styles', n > 20 and all(r.startswith('☼') for r in rows), f'{n} {rows!r}')
        await pg.click('#sheet button:not(.tp-x) >> nth=0'); s = await st('first style', '1_style'); style = s['h1']
        want(errs, 'first style', s, pan=True, h1=nonempty(), glows=gt(0), rib=0)
        check(errs, 'first style: card is the first row', rows[0].startswith('☼ ' + s['h1']), f"h1 {s['h1']!r}, row {rows[0]!r}")
        check(errs, 'first style: a sun and a list entry for every place reached', s['glows'] == s['spots'] == s['list'], repr(s))
        # hover a sun
        xy = await pg.evaluate("(()=>{const z=document.querySelector('#reachspots .spot .hitc');const r=z.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
        await pg.mouse.move(*xy); await pg.wait_for_timeout(300); tip = await pg.evaluate("document.getElementById('tip').textContent"); print('tip:', tip[:160]); await pg.screenshot(path=f'{O}/2_sun_hover.png')
        check(errs, 'sun hover: tip names the style and the place it reached', tip.startswith(style + ' reached ') and tip.endswith('click to open the nearest lantern'), repr(tip[:200]))
        await pg.mouse.click(*xy); s = await st('click sun')
        want(errs, 'click sun: opens the nearest lantern', s, pan=True, h1=ne(style), spots=0)
        check(errs, 'click sun: a lantern card opened', bool(s['h1']))
        await pg.evaluate("__map.choose('fugue', true)"); s = await st('fugue band', '3_fugue')
        want(errs, 'fugue band', s, pan=True, h1='Fugue', glows=0, spots=gt(0))
        check(errs, 'fugue band: a ribbon knot and a list entry for every place', s['rib'] == s['spots'] == s['list'], repr(s))
        t = await pg.evaluate("[...document.querySelectorAll('#panel .reach .lk-b')][1].textContent")
        await pg.click('#panel .reach .lk-b >> nth=1'); s = await st('card reach link')
        want(errs, 'card reach link: opens a lantern in the place named on the link', s, pan=True, h1=ne('Fugue'), spots=0); check(errs, 'card reach link: a card opened', bool(s['h1']), repr(t))
        await pg.evaluate("__map.choose('sonataform', true)"); s = await st('sonata form', '4_sonata')
        want(errs, 'sonata form', s, pan=True, h1='Sonata form', glows=0, spots=gt(0), list=ge(s['spots']))
        check(errs, 'sonata form: a ribbon knot for every place', s['rib'] == s['spots'], repr(s))
        await pg.evaluate("__map.choose('impressionism', true)"); s = await st('impressionism', '5_impress'); im = s
        want(errs, 'impressionism', s, pan=True, h1='Impressionism', rib=0, glows=gt(0))
        check(errs, 'impressionism: a sun and a list entry for every place', s['glows'] == s['spots'] == s['list'], repr(s))
        await pg.keyboard.press('Escape'); s = await st('escape')
        want(errs, 'Escape closes the style card, its reach stays', s, pan=False, glows=im['glows'], spots=im['spots'])
        print('errors', errs); await b.close()
try: asyncio.run(main())
finally: srv.kill()
