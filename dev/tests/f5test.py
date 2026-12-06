import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); from _env import REPO, SERVE, SHOTS, CHROME
from _check import want, check, gt, starts, nonempty
import asyncio, subprocess, time, json, re
from playwright.async_api import async_playwright
srv = subprocess.Popen(['python3',SERVE,'8896',REPO], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
O=SHOTS + '/f5'
ST="JSON.stringify({ln:document.querySelectorAll('#map .fm.ln').length, rings:document.querySelectorAll('#lens circle:not(.rt-dot)').length, stops:document.querySelectorAll('#lens .rt-n').length, chips:[...document.querySelectorAll('#lensbar span')].map(s=>s.textContent.replace('×','').trim()), lensed:document.getElementById('map').classList.contains('lensed'), h1:(document.querySelector('#panel h1')||{}).textContent||'', route:(document.querySelector('#panel .route small')||{}).textContent||'', pan:document.body.classList.contains('pan'), sheet:document.getElementById('sheet').classList.contains('open')})"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); pg = await b.new_page(viewport={'width':1600,'height':1000}); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type=='error' and errs.append(m.text))
        await pg.goto('http://localhost:8896/index.html'); await pg.wait_for_timeout(1200)
        async def st(label, shot=None):
            await pg.wait_for_timeout(900); s = json.loads(await pg.evaluate(ST)); print(label.ljust(22), json.dumps(s, ensure_ascii=False))
            if shot: await pg.screenshot(path=f'{O}/{shot}.png')
            return s
        def one_lens(tag, s, name, n=None):
            want(errs, tag, s, lensed=True, ln=gt(0) if n is None else n, rings=s['ln'])
            check(errs, tag + ': one chip naming the lens and its count', len(s['chips']) == 1 and s['chips'][0].startswith(name) and s['chips'][0].endswith(' ' + str(s['ln'])), repr(s['chips']))
        def off(tag, s): want(errs, tag, s, ln=0, rings=0, stops=0, chips=[], lensed=False)
        await pg.click('.rail button[data-sheet="lenses"]'); await pg.wait_for_timeout(300)
        tg = await pg.evaluate("[...document.querySelectorAll('#sheet .lz')].map(l=>l.textContent)"); print('sheet toggles:', tg)
        nopt = await pg.evaluate("document.querySelectorAll('#sheet select option').length"); grp = await pg.evaluate("[...document.querySelectorAll('#sheet optgroup')].map(g=>g.label)"); print('options:', nopt, 'groups:', grp)
        names = ['Women composers', 'The Americas & Australia', 'Oral & folk sources', 'Aboriginal and Torres Strait Islander music']
        check(errs, 'lenses sheet: the four lenses, then Encounters (6 Dec 2026)', len(tg) == 5 and all(t.startswith(nm) for t, nm in zip(tg, names)) and tg[4].startswith('Encounters'), repr(tg))
        cnt = [int(re.match(r'\d+', t[len(nm):]).group()) if len(tg) == 5 and re.match(r'\d+', t[len(nm):]) else -1 for t, nm in zip(tg, names)]
        check(errs, 'lenses sheet: course groups', nopt > 10 and 'Course routes' in grp and 'Threads' in grp, f'{nopt} {grp!r}')
        await pg.click('#sheet .lz >> nth=0'); s = await st('women', '1_women'); one_lens('women', s, names[0], cnt[0]); w = s
        await pg.click('#sheet .lz >> nth=3'); s = await st('women + strand', '2_women_strand')
        want(errs, 'women + strand', s, lensed=True, ln=gt(w['ln']), rings=gt(w['rings']))
        check(errs, 'women + strand: two chips', len(s['chips']) == 2 and s['chips'][0] == w['chips'][0] and s['chips'][1].startswith(names[3]), repr(s['chips']))
        await pg.click('#sheet .lz >> nth=0'); await pg.click('#sheet .lz >> nth=3'); s = await st('both off'); off('both off', s)
        await pg.click('#sheet .lz >> nth=2'); s = await st('oral & folk', '3_folk'); one_lens('oral & folk', s, names[2], cnt[2])
        await pg.click('#sheet .lz >> nth=2')
        await pg.select_option('#sheet select', 'm2-el-bar'); s = await st('NSW baroque elective', '4_nsw_baroque'); one_lens('NSW baroque elective', s, 'Elective: music of the Baroque period'); want(errs, 'NSW elective', s, stops=0)
        await pg.select_option('#sheet select', 'r-mwat1'); s = await st('route MWAT1', '5_route'); one_lens('route MWAT1', s, 'Music 2 · MWAT1'); want(errs, 'route MWAT1: a numbered stop for every lantern', s, stops=s['ln']); N = s['stops']
        rl = await pg.evaluate("[...document.querySelectorAll('#sheet .stops button')].map(b=>b.textContent)"); print('route list:', rl[:4])
        check(errs, 'route list: one row per stop, numbered', len(rl) == N and all(r.startswith(f'{i+1} · ') for i, r in enumerate(rl)), repr(rl[:4]))
        await pg.click('#sheet .stops button >> nth=1'); s = await st('route stop 2', '6_route_card')
        want(errs, 'route stop 2', s, pan=True, route=f'Course route · stop 2 of {N}', stops=N); check(errs, 'route stop 2: the card is stop 2', s['h1'] and rl[1].endswith(s['h1']), f"h1 {s['h1']!r}, row {rl[1]!r}")
        await pg.click('#panel .route .thread-nav button >> nth=-1'); s = await st('route next')
        want(errs, 'route next', s, pan=True, route=f'Course route · stop 3 of {N}', stops=N); check(errs, 'route next: the card is stop 3', s['h1'] and rl[2].endswith(s['h1']), f"h1 {s['h1']!r}, row {rl[2]!r}")
        want(errs, 'route next: the lenses sheet is still open', s, sheet=True)
        ch = s['chips']; await pg.keyboard.press('Escape'); s = await st('Escape')
        want(errs, 'Escape closes the open sheet first', s, sheet=False, pan=True, chips=ch, stops=N)
        await pg.keyboard.press('Escape'); s = await st('Escape again')
        want(errs, 'Escape again closes the card, the route stays', s, sheet=False, pan=False, chips=ch, stops=N, lensed=True)
        await pg.click('#lensbar button >> nth=0'); s = await st('chip off'); off('chip off', s)
        # selection still works with a lens on
        await pg.evaluate("__map.setLens('a', true)"); await pg.click('#q'); await pg.keyboard.type('sonata form', delay=20); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(900); await pg.evaluate("(()=>{const h=document.getElementById('hint');if(getComputedStyle(h).display!=='none')h.click()})()"); s = await st('lens + card', '7_lens_card')
        one_lens('lens + card', s, names[1], cnt[1]); want(errs, 'lens + card', s, pan=True, h1='Sonata form'); lc = s
        await pg.evaluate("__map.home()"); s = await st('home keeps lens')
        want(errs, 'home keeps lens', s, ln=lc['ln'], rings=lc['rings'], chips=lc['chips'], lensed=True)
        print('errors', errs); await b.close()
try: asyncio.run(main())
finally: srv.kill()
