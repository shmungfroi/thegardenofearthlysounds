import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); from _env import REPO, SERVE, SHOTS, CHROME
from _check import want, check, has, gt, ends
import asyncio, subprocess, time, json
from playwright.async_api import async_playwright
srv = subprocess.Popen(['python3',SERVE,'8894',REPO], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
O=SHOTS + '/f2'
ST="JSON.stringify({lvl:__map.level(), thread:__map.tkey(), crumbs:[...document.querySelectorAll('#crumbs button')].map(b=>b.textContent).join(' > '), panel:document.body.classList.contains('pan'), on:document.querySelectorAll('#map .fm.on').length, rings:document.querySelectorAll('#thread circle').length, h1:(document.querySelector('#panel h1')||{}).textContent||'', rung4:!document.querySelector('.rung[data-l=\"4\"]').hidden})"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); pg = await b.new_page(viewport={'width':1600,'height':1000}); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type=='error' and errs.append(m.text))
        await pg.goto('http://localhost:8894/index.html'); await pg.wait_for_timeout(1200)
        async def st(label, shot=None, wait=1000):
            await pg.wait_for_timeout(wait); s = json.loads(await pg.evaluate(ST)); print(label.ljust(24), json.dumps(s, ensure_ascii=False))
            if shot: await pg.screenshot(path=f'{O}/{shot}.png')
            return s
        # 1. / focuses search; search a form, open it, follow a composer name in Listen
        await pg.keyboard.press('/'); a = await pg.evaluate("document.activeElement.id"); print('/ focuses:', a); check(errs, '/ key: search box not focused', a == 'q', repr(a))
        if a != 'q': await pg.click('#q')      # carry on with the rest of the suite
        await pg.keyboard.type('symphony', delay=25); await pg.wait_for_timeout(300)
        await pg.click('#res button:not(.vres) >> text=Symphony'); await pg.wait_for_timeout(1000); await pg.evaluate("(()=>{const h=document.getElementById('hint');if(getComputedStyle(h).display!=='none')h.click()})()"); s = await st('card: Symphony')
        want(errs, 'card: Symphony', s, lvl=3, thread=None, panel=True, h1='Symphony', crumbs=ends(' > Symphony'), on=gt(0), rings=0, rung4=False)
        await pg.click('#panel .plist .voice-b >> text=Beethoven'); s = await st('thread: Beethoven', '1_beethoven')
        want(errs, 'thread: Beethoven', s, lvl=4, thread='beethoven', panel=True, h1='Ludwig van Beethoven', crumbs='Garden > Voices > Ludwig van Beethoven', on=gt(1), rung4=True)
        check(errs, 'thread: Beethoven: a ring for every lit lantern', s['rings'] == s['on'], f"rings {s['rings']} on {s['on']}")
        # 2. follow the thread to one of its lanterns
        t = await pg.evaluate("[...document.querySelectorAll('#panel .thr .lk-b')][2].textContent")
        await pg.click('#panel .thr .lk-b >> nth=2'); s = await st('thread lantern clicked')
        want(errs, 'thread lantern clicked', s, lvl=3, thread=None, panel=True, rings=0, rung4=False, on=gt(0))
        check(errs, 'thread lantern clicked: card is the lantern clicked', s['h1'] and s['h1'] in t, f"h1 {s['h1']!r}, button {t!r}")
        # 3. composer window chip
        t = await pg.evaluate("document.querySelector('#panel .wins .win-b').textContent")
        await pg.click('#panel .wins .win-b >> nth=0'); s = await st('window chip'); chip = s
        want(errs, 'window chip', s, lvl=4, panel=True, rung4=True, on=gt(0), crumbs=ends(' > ' + s['h1']))
        check(errs, 'window chip: opens a thread', s['thread'] is not None)
        check(errs, 'window chip: card is the composer on the chip', s['h1'] and (s['h1'] in t or s['h1'].split()[-1] in t), f"h1 {s['h1']!r}, chip {t!r}")
        await pg.keyboard.press('Escape'); s = await st('Escape')
        want(errs, 'Escape on a thread card', s, panel=False, thread=chip['thread'], lvl=4, rings=chip['rings'])
        # 4. composer search
        await pg.click('#q'); await pg.keyboard.type('Peggy', delay=30); await pg.wait_for_timeout(400)
        r = await pg.evaluate("[...document.querySelectorAll('#res .vres')].map(b=>b.textContent)"); print('composer results:', r)
        check(errs, 'composer search: Peggy Glanville-Hicks found', any('Peggy Glanville-Hicks' in x for x in r), repr(r))
        await pg.click('#res .vres >> nth=0'); s = await st('search: Glanville-Hicks', '2_glanville')
        want(errs, 'search: Glanville-Hicks', s, lvl=4, thread='glanville-hicks', panel=True, h1='Peggy Glanville-Hicks', crumbs='Garden > Voices > Peggy Glanville-Hicks', on=gt(0))
        # 5. Voices sheet, women filter
        await pg.click('.rail button[data-sheet="voices"]'); await pg.wait_for_timeout(300)
        n0 = await pg.evaluate("document.querySelectorAll('#sheet .vlist button').length")
        await pg.click('#sheet .vopts label >> nth=0'); await pg.wait_for_timeout(200)
        n1 = await pg.evaluate("document.querySelectorAll('#sheet .vlist button').length"); print('voices list (2+ lanterns):', n0, '| women only:', n1)
        check(errs, 'voices sheet: women filter narrows the list', 0 < n1 < n0, f'{n0} -> {n1}')
        await pg.screenshot(path=f'{O}/3_voices_sheet.png')
        t = await pg.evaluate("document.querySelector('#sheet .vlist button').textContent")
        await pg.click('#sheet .vlist button >> nth=0'); s = await st('voices sheet pick')
        want(errs, 'voices sheet pick', s, lvl=4, panel=True, on=gt(0))
        check(errs, 'voices sheet pick: opens that composer', s['thread'] and s['h1'] and s['h1'].split()[-1] in t, f"h1 {s['h1']!r}, row {t!r}")
        # 6. breadcrumb back to Garden; ladder
        await pg.click('#crumbs button >> nth=0'); s = await st('crumb Garden')
        want(errs, 'crumb Garden: the clean Garden', s, lvl=0, thread=None, crumbs='Garden', panel=False, on=0, rings=0, rung4=False)
        await pg.click('.rung[data-l="1"]'); s = await st('rung Spire')
        want(errs, 'rung Spire', s, lvl=1, thread=None, panel=False, crumbs=has('Garden > '))
        # 7. arrow keys move across the families and up the storeys; - steps out
        c0 = s['crumbs']; await pg.keyboard.press('ArrowRight'); s = await st('ArrowRight', wait=600)
        want(errs, 'ArrowRight', s, lvl=1, panel=False); check(errs, 'ArrowRight: moves to the next family', s['crumbs'] != c0, repr(s['crumbs']))
        c1 = s['crumbs']; await pg.keyboard.press('ArrowLeft'); s = await st('ArrowLeft', wait=600)
        want(errs, 'ArrowLeft: back to the first family', s, crumbs=c0, lvl=1)
        await pg.keyboard.press('ArrowUp'); s = await st('ArrowUp', wait=600)
        want(errs, 'ArrowUp: into a storey', s, lvl=2, panel=False, crumbs=has(c0 + ' > '))
        e0 = s['crumbs']; await pg.keyboard.press('ArrowUp'); s = await st('ArrowUp again', wait=600)
        want(errs, 'ArrowUp again', s, lvl=2); check(errs, 'ArrowUp again: moves to the next storey', s['crumbs'] != e0 and s['crumbs'].startswith(c0), repr(s['crumbs']))
        await pg.keyboard.press('ArrowDown'); s = await st('ArrowDown', wait=600)
        want(errs, 'ArrowDown: back down a storey', s, crumbs=e0, lvl=2)
        # 8. keys typed in the search box stay in the box
        await pg.click('#q'); await pg.keyboard.type('a/+-[]', delay=20); await pg.keyboard.press('ArrowLeft'); await pg.keyboard.press('ArrowRight'); s2 = await st('keys in search box', wait=300)
        v = await pg.evaluate("document.getElementById('q').value"); a = await pg.evaluate("document.activeElement.id")
        check(errs, 'keys in search box: typed text kept', v == 'a/+-[]', repr(v)); check(errs, 'keys in search box: focus kept', a == 'q', repr(a))
        want(errs, 'keys in search box: the map did not move', s2, lvl=2, crumbs=e0)
        await pg.keyboard.press('Escape')
        print('errors', errs); await b.close()
try: asyncio.run(main())
finally: srv.kill()
