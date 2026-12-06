import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); from _env import REPO, SERVE, SHOTS, CHROME
from _check import want, check, gt, ne, starts, has
import asyncio, subprocess, time, json
from playwright.async_api import async_playwright
srv = subprocess.Popen(['python3',SERVE,'8898',REPO], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
O=SHOTS + '/f7'
ST="JSON.stringify({h1:(document.querySelector('#panel h1')||{}).textContent||'', hits:document.querySelectorAll('#hit path').length, route:(document.querySelector('#panel .route small')||{}).textContent||'', also:[...document.querySelectorAll('#panel .rt-b span')].map(s=>s.textContent), chip:[...document.querySelectorAll('#lensbar span')].map(s=>s.textContent.replace('×','').trim()), pan:document.body.classList.contains('pan'), spot:__map.spot(), ev:__map.ekey()})"
# find a screen point on the middle of a hit path
# the first hit path from index i0 whose middle is on screen, clear of the card, and not under a label (a label there takes the click)
PICK="(i0=>{const ps=[...document.querySelectorAll('#hit path')];for(let i=i0;i<ps.length;i++){const z=ps[i];const L=z.getTotalLength(),pt=z.getPointAtLength(L*.5),m=z.getScreenCTM();const x=m.a*pt.x+m.c*pt.y+m.e,y=m.b*pt.x+m.d*pt.y+m.f;if(x>120&&x<1150&&y>70&&y<980&&document.elementFromPoint(x,y)===z)return [x,y]}return null})"
MID="(i=>{const z=document.querySelectorAll('#hit path')[i];const L=z.getTotalLength(),pt=z.getPointAtLength(L*.5),m=z.getScreenCTM();return [m.a*pt.x+m.c*pt.y+m.e, m.b*pt.x+m.d*pt.y+m.f]})"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); pg = await b.new_page(viewport={'width':1600,'height':1000}); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type=='error' and errs.append(m.text))
        await pg.goto('http://localhost:8898/index.html'); await pg.wait_for_timeout(1200)
        async def st(label, shot=None):
            await pg.wait_for_timeout(900); s = json.loads(await pg.evaluate(ST)); print(label.ljust(22), json.dumps(s, ensure_ascii=False))
            if shot: await pg.screenshot(path=f'{O}/{shot}.png')
            return s
        tipt = lambda: pg.evaluate("document.getElementById('tip').style.display==='block'?document.getElementById('tip').textContent:''")
        MW = 'Music 2 · MWAT1 Student Studio Manual, Part I (Baroque)'
        await pg.evaluate("__map.choose('opera', true)"); s = await st('opera')
        want(errs, 'opera card', s, h1='Opera', pan=True, hits=gt(0), route='', also=[MW], chip=[])
        # hover a link mid point
        xy = await pg.evaluate(PICK+"(0)"); check(errs, 'a clear point on one of the card\'s lines', xy is not None)
        await pg.mouse.move(*xy); await pg.wait_for_timeout(300); tip = await tipt(); print('tip:', tip); await pg.screenshot(path=f'{O}/1_link_hover.png')
        check(errs, 'line hover: tip names Opera and offers to travel', tip.startswith('Opera ') and 'click to travel there' in tip, repr(tip))
        await pg.mouse.click(*xy); s = await st('click link', '2_after_link')
        want(errs, 'click a line with the card open: opens the card at its far end', s, pan=True, h1=ne('Opera'), spot=None)
        check(errs, 'click link: the card is the lantern named in the tip', s['h1'] and s['h1'] in tip, f"h1 {s['h1']!r}, tip {tip!r}")
        # routes in card
        await pg.evaluate("__map.choose('cantata', true)"); s = await st('cantata card')
        want(errs, 'cantata card', s, h1='Cantata', pan=True, route='', also=[MW], chip=[])
        await pg.click('#panel .rt-b >> nth=0'); s = await st('walk from card', '3_walk')
        want(errs, 'walk from card: the course route from this stop', s, h1='Cantata', pan=True, route='Course route · stop 6 of 11', also=[], chip=[MW + ' 11'])
        await pg.click('#panel .thread-nav .lk-b >> nth=-1'); s = await st('next stop')
        want(errs, 'next stop', s, h1=ne('Cantata'), pan=True, route='Course route · stop 7 of 11', chip=[MW + ' 11'])
        # click a route segment
        segs = await pg.evaluate("[...document.querySelectorAll('#hit path')].length"); print('hit paths incl route:', segs)
        check(errs, 'route segments are clickable lines', segs > s['hits'] - 1 and segs > 10, str(segs))
        h = s['h1']; await pg.click('#panel .rt-leave'); s = await st('leave route')
        want(errs, 'leave route', s, h1=h, pan=True, route='', chip=[], also=[MW])
        # search a route
        await pg.click('#q'); await pg.keyboard.type('quartet', delay=25); await pg.wait_for_timeout(400); r = await pg.evaluate("[...document.querySelectorAll('#res .rres')].map(b=>b.textContent)"); print('route results:', r)
        check(errs, 'route search finds the string quartet thread', any(x.startswith('⟿ The string quartet') for x in r), repr(r))
        await pg.click('#res .rres >> nth=0'); s = await st('search route', '4_search_route')
        want(errs, 'search route: the thread is shown', s, chip=['Thread: the string quartet, c.1620 to today 8'], route='')
        # route segment hover/click at garden level, nothing selected
        n = await pg.evaluate("document.querySelectorAll('#hit path').length"); print('route segment hits:', n)
        check(errs, 'a segment for every step of the 8-stop thread', n == 7, str(n))
        xy = await pg.evaluate(MID.replace("L*.5", "L*.66")+"(2)")      # two thirds along: clearly nearer stop 4 (the exact midpoint is a tie, and it tipped when the map gained the garden wall, 6 Dec 2026)
        await pg.mouse.move(*xy); await pg.wait_for_timeout(300); tip = await pg.evaluate("document.getElementById('tip').textContent"); print('seg tip:', tip)
        check(errs, 'segment hover: names the step and its stop', tip.startswith('Route step 3 → 4') and 'to stop 4: ' in tip, repr(tip))
        await pg.mouse.click(*xy); s = await st('click segment', '5_seg'); print('DBG', await pg.evaluate("[__map.spot&&__map.spot(), document.body.classList.contains('pan'), document.getElementById('hint').textContent]"))
        nm = await pg.evaluate(f"(window.GX.DATA.nodes.find(x=>x.id==={s['spot']!r})||{{}}).t||''") if s['spot'] else ''
        want(errs, 'click segment: pins the stop it leads to', s, pan=False, spot=ne(None), chip=['Thread: the string quartet, c.1620 to today 8'])
        check(errs, 'click segment: the pinned lantern is the stop in the tip', nm and tip.endswith('to stop 4: ' + nm), f'{nm!r} {tip!r}')
        # event link
        await pg.evaluate("__map.setCourse('')"); await pg.evaluate("__map.showEvent('petrucci')"); await pg.wait_for_timeout(1200)
        xy = await pg.evaluate(MID+"(0)"); await pg.mouse.move(*xy); await pg.wait_for_timeout(300); tip = await pg.evaluate("document.getElementById('tip').textContent"); print('ev tip:', tip)
        check(errs, 'event line hover: names the event and the lantern', tip.startswith('Petrucci prints polyphony made possible ') and tip.endswith('click to travel there'), repr(tip))
        await pg.mouse.click(*xy); s = await st('click event line')
        want(errs, 'click event line: opens the lantern', s, ev=None, chip=[]); check(errs, 'click event line: the lantern in the tip', s['h1'] and s['h1'] in tip, f"h1 {s['h1']!r}")
        print('errors', errs); await b.close()
try: asyncio.run(main())
finally: srv.kill()
