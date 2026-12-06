import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); from _env import REPO, SERVE, SHOTS, CHROME
from _check import want, check, gt, ne, starts, ends, nonempty
import asyncio, subprocess, time, json, re
from playwright.async_api import async_playwright
srv = subprocess.Popen(['python3',SERVE,'8895',REPO], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
O=SHOTS + '/f4'
ST="JSON.stringify({lvl:__map.level(), ev:__map.ekey(), crumbs:[...document.querySelectorAll('#crumbs button')].map(b=>b.textContent).join(' > '), panel:document.body.classList.contains('pan'), on:document.querySelectorAll('#map .fm.on').length, links:document.querySelectorAll('#evlayer .ev-link').length, h1:(document.querySelector('#panel h1')||{}).textContent||''})"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); pg = await b.new_page(viewport={'width':1600,'height':1000}); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type=='error' and errs.append(m.text))
        await pg.goto('http://localhost:8895/index.html'); await pg.wait_for_timeout(1200)
        async def st(label, shot=None):
            await pg.wait_for_timeout(1000); s = json.loads(await pg.evaluate(ST)); print(label.ljust(24), json.dumps(s, ensure_ascii=False))
            if shot: await pg.screenshot(path=f'{O}/{shot}.png')
            return s
        def ev_card(tag, s, ev=None):
            want(errs, tag, s, lvl=3, panel=True, h1=nonempty(), crumbs='Garden > Events > ' + s['h1'], links=gt(0), **({'ev': ev} if ev else {'ev': ne(None)}))
            check(errs, tag + ': a link for every lit lantern', s['links'] == s['on'], repr(s))
        vis = await pg.evaluate("[...document.querySelectorAll('#evs .evd')].filter(b=>b.style.display!=='none').length"); print('event marks visible at Garden:', vis)
        check(errs, 'event marks shown at the Garden', vis > 20, str(vis))
        # overlapping marks?
        ov = await pg.evaluate("(()=>{const r=[...document.querySelectorAll('#evs .evd')].filter(b=>b.style.display!=='none').map(b=>{const q=b.getBoundingClientRect();return [q.left+q.width/2,q.top+q.height/2]});let n=0;for(let i=0;i<r.length;i++)for(let j=i+1;j<r.length;j++){if(Math.hypot(r[i][0]-r[j][0],r[i][1]-r[j][1])<9)n++}return n})()"); print('overlapping marks:', ov)
        check(errs, 'event marks overlap', ov == 0, str(ov))
        # time marker on hover over the map
        await pg.mouse.move(900, 420); await pg.wait_for_timeout(300); tm = await pg.evaluate("document.getElementById('tmark').textContent"); print('time marker:', tm)
        check(errs, 'time marker shows a year', re.fullmatch(r'c\.\d{4}', tm or '') is not None, repr(tm))
        await pg.screenshot(path=f'{O}/1_timemarker.png')
        # hover then click an event mark (Petrucci)
        h = await pg.evaluate("(()=>{const b=[...document.querySelectorAll('#evs .evd')].find(x=>x.title.startsWith('Petrucci'));const r=b.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
        await pg.mouse.move(*h); await pg.wait_for_timeout(300); hl = await pg.evaluate("document.getElementById('tmark').textContent"); print('hover label:', hl)
        check(errs, 'event hover label', hl == 'Petrucci prints polyphony · 1501', repr(hl))
        await pg.mouse.click(*h); await pg.wait_for_timeout(300); await pg.mouse.click(*h); s = await st('click Petrucci (pin, open)', '2_petrucci')
        ev_card('click Petrucci (pin, open)', s, 'petrucci'); want(errs, 'click Petrucci', s, h1='Petrucci prints polyphony')
        t = await pg.evaluate("document.querySelector('#panel .evto .lk-b').textContent")
        await pg.click('#panel .evto .lk-b >> nth=0'); s = await st('event > lantern')
        want(errs, 'event > lantern', s, lvl=3, ev=None, panel=True, links=0, on=gt(0), crumbs=ends(' > ' + s['h1']))
        check(errs, 'event > lantern: opens the lantern on the link', s['h1'] and s['h1'] in t, f"h1 {s['h1']!r}, link {t!r}")
        # an event from a lantern's Connections
        await pg.click('#q'); await pg.keyboard.type('opera', delay=25); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(1000); await pg.evaluate("(()=>{const h=document.getElementById('hint');if(getComputedStyle(h).display!=='none')h.click()})()"); await pg.wait_for_timeout(900)
        n = await pg.evaluate("document.querySelectorAll('#panel .ev-b').length"); print('opera card event links:', n)
        check(errs, 'opera card has event links', n > 0, str(n))
        if n:
            t = await pg.evaluate("document.querySelector('#panel .ev-b').textContent")
            await pg.click('#panel .ev-b >> nth=0'); s = await st('card > event', '3_card_event'); ev_card('card > event', s)
            check(errs, 'card > event: opens the event on the link', s['h1'] and s['h1'] in t, f"h1 {s['h1']!r}, link {t!r}")
        e0 = s['ev']; await pg.keyboard.press('Escape'); s = await st('Escape')
        want(errs, 'Escape closes the event card, the event stays pinned', s, panel=False, ev=e0, lvl=3)
        # events sheet and search
        await pg.click('.rail button[data-sheet="events"]'); await pg.wait_for_timeout(300); n = await pg.evaluate("document.querySelectorAll('#sheet button:not(.tp-x)').length"); print('events sheet rows:', n)
        check(errs, 'events sheet lists the events', n > 60, str(n))
        t = await pg.evaluate("document.querySelectorAll('#sheet button:not(.tp-x)')[60].textContent")
        await pg.click('#sheet button:not(.tp-x) >> nth=60'); s = await st('sheet pick', '4_sheet_pick'); ev_card('sheet pick', s)
        check(errs, 'sheet pick: opens the event on the row', s['h1'] and s['h1'] in t, f"h1 {s['h1']!r}, row {t!r}")
        await pg.click('#q'); await pg.keyboard.type('phonograph', delay=30); await pg.wait_for_timeout(400); r = await pg.evaluate("[...document.querySelectorAll('#res .eres')].map(b=>b.textContent)"); print('event results:', r)
        check(errs, 'event search finds the phonograph', any('Edison’s phonograph' in x for x in r), repr(r))
        if r: await pg.click('#res .eres >> nth=0'); s = await st('search event'); ev_card('search event', s, 'phonograph')
        await pg.click('#crumbs button >> nth=0'); s = await st('crumb Garden')
        want(errs, 'crumb Garden: the clean Garden', s, lvl=0, ev=None, crumbs='Garden', panel=False, on=0, links=0)
        print('errors', errs); await b.close()
try: asyncio.run(main())
finally: srv.kill()
