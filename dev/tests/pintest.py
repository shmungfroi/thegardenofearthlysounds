import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); from _env import REPO, SERVE, SHOTS, CHROME
from _check import want, check, gt, starts, has, ne
import asyncio, subprocess, time, json
from playwright.async_api import async_playwright
srv = subprocess.Popen(['python3',SERVE,'8913',REPO], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
O=SHOTS + '/pin'
import os; os.makedirs(O, exist_ok=True)
ST="JSON.stringify({tkey:__map.tkey(), spot:__map.spot&&__map.spot(), pan:document.body.classList.contains('pan'), h1:(document.querySelector('#panel h1')||{}).textContent||'', pill:getComputedStyle(document.getElementById('hint')).display!=='none'?document.getElementById('hint').textContent:'', on:document.querySelectorAll('#map .fm.on').length, trail:[...document.querySelectorAll('#trail .tc')].map(c=>c.textContent.replace('×','')), traced:[...document.querySelectorAll('#map .fm.traced')].map(g=>g.dataset.id), tip:document.getElementById('tip').style.display==='block'?document.getElementById('tip').textContent:''})"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); pg = await b.new_page(viewport={'width':1600,'height':1000}); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type=='error' and errs.append(m.text))
        await pg.goto('http://localhost:8913/index.html'); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(1500)
        async def st(label, shot=None):
            await pg.wait_for_timeout(600); s = json.loads(await pg.evaluate(ST)); print(label.ljust(24), json.dumps(s, ensure_ascii=False))
            if shot: await pg.screenshot(path=f'{O}/{shot}.png')
            return s
        name = lambda i: pg.evaluate(f"(window.GX.DATA.nodes.find(x=>x.id==={i!r})||{{}}).t||''")
        PIN = 'Pinned · Esc to release'
        def released(tag, s): want(errs, tag, s, spot=None, tkey=None, pan=False, pill='', on=0)
        seed = await pg.evaluate("(()=>{const c=document.querySelector('#map .fm.soil circle.hit').getBoundingClientRect();return [c.left+c.width/2,c.top+c.height/2]})()")
        # 1 click pins
        await pg.mouse.click(*seed); s = await st('click seed (pin)', '1_pinned')
        want(errs, 'click pins the seed', s, spot='commons', pan=False, tkey=None, pill=starts('The commons: folk song, dance & work song · '), on=gt(1), trail=[], traced=[])
        check(errs, 'pinned pill says how to release', PIN in s['pill'], repr(s['pill']))
        # 2 move off: web stays; trace along a link to its far end
        path = await pg.evaluate("""(()=>{const p=[...document.querySelectorAll('#map .lk')].find(p=>(p.dataset.a==='commons'||p.dataset.b==='commons')&&p.classList.contains('on')&&(p.dataset.b==='zarzuela'||p.dataset.a==='zarzuela'))||[...document.querySelectorAll('#map .lk.on')][5];const L=p.getTotalLength(),m=p.getScreenCTM();const pts=[];for(let i=0;i<=20;i++){const q=p.getPointAtLength(L*i/20);pts.push([m.a*q.x+m.c*q.y+m.e,m.b*q.x+m.d*q.y+m.f])}return {to:p.dataset.a==='commons'?p.dataset.b:p.dataset.a,pts}})()""")
        print('tracing toward', path['to'])
        for x,y in path['pts'][3:19]: await pg.mouse.move(x,y,steps=2)
        s = await st('traced to end', '2_trace'); to = path['to']; tn = await name(to)
        want(errs, 'tracing a line to its end picks up the lantern', s, spot='commons', pan=False, traced=[to], trail=['1' + tn], tip=has('in your trail · click to travel there'))
        # 3 click on line travels
        mid = path['pts'][10]; await pg.mouse.move(*mid); await pg.wait_for_timeout(200); await pg.mouse.click(*mid); s = await st('click line = travel', '3_travel')
        want(errs, 'click on the line travels and pins the far end', s, spot=to, pan=False, pill=starts(tn + ' · '), traced=[], trail=['1' + tn])
        # 4 click pinned lantern again opens card
        xy = await pg.evaluate("(()=>{const g=document.querySelector('#map .fm[data-id=\"'+__map.spot()+'\"] circle')||document.querySelector('#map .fm[data-id=\"'+__map.spot()+'\"]');const r=g.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
        await pg.mouse.click(*xy); s = await st('second click = card', '4_card')
        want(errs, 'second click on the pinned lantern opens its card', s, pan=True, h1=tn, spot=None, pill='')
        await pg.keyboard.press('Escape'); s = await st('Esc: back to pin')
        want(errs, 'Esc closes the card back to the pin', s, pan=False, spot=to, pill=starts(tn + ' · '))
        await pg.keyboard.press('Escape'); s = await st('Esc: released'); released('Esc releases the pin', s)
        # 5 shift hold quasimode
        g = await pg.evaluate("(()=>{const g=document.querySelector('#map .fm[data-id=\"opera\"]');const r=g.querySelector('circle').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
        await pg.mouse.move(*g); await pg.wait_for_timeout(300); await pg.keyboard.down('Shift'); await pg.wait_for_timeout(500)
        await pg.mouse.move(g[0]+60, g[1]-40, steps=6); s = await st('shift held, moved off')
        want(errs, 'Shift held keeps the hovered web', s, spot='opera', pan=False, pill=starts('Opera · '), on=gt(1))
        await pg.keyboard.up('Shift'); s = await st('shift released'); released('Shift released lets it go', s)
        # 6 tap toggle
        await pg.mouse.move(*g); await pg.wait_for_timeout(300); await pg.keyboard.press('Shift'); await pg.mouse.move(g[0]+60, g[1]-40, steps=4); s = await st('shift tapped: pinned')
        want(errs, 'Shift tap pins the hovered web', s, spot='opera', pan=False, pill=starts('Opera · '))
        await pg.keyboard.press('Shift'); s = await st('tapped again: released'); released('Shift tap again releases', s)
        # 7 shift-click collect
        await pg.keyboard.down('Shift'); await pg.mouse.click(*g); await pg.keyboard.up('Shift'); s = await st('shift-click opera', '5_trail')
        want(errs, 'Shift-click collects into the trail without pinning', s, trail=['1' + tn, '2Opera'], spot=None, pan=False); tr = s['trail']
        # 8 star pin then open
        await pg.keyboard.press('Escape'); 
        await pg.evaluate("__map.goEra(null,'contemporary')"); await pg.wait_for_timeout(1300)      # the stars are in the Now storey; go where they can be seen
        sv = await pg.evaluate("(()=>{for(const k of Object.keys(__map.STAR)){const g=__map.STAR[k];const r=g.querySelector('path').getBoundingClientRect();const x=r.left+r.width/2,y=r.top+r.height/2;if(x>300&&x<1100&&y>120&&y<900){const t=document.elementFromPoint(x,y);if(t&&g.contains(t))return {k,name:g._V.name,xy:[x,y]}}}return null})()")
        check(errs, 'a star on screen in the Now storey', sv is not None)
        if sv:
            sxy = sv['xy']; print('star', sv['k'], sv['name'])
            await pg.mouse.click(*sxy); s = await st('star click: thread pinned')
            want(errs, 'star click pins the composer thread', s, tkey=sv['k'], pan=False, pill=starts(sv['name'] + ' · '), on=gt(0))
            await pg.mouse.click(*sxy); s = await st('star again: card')
            want(errs, 'star clicked again opens the composer card', s, tkey=sv['k'], pan=True, h1=sv['name'])
        # 9 persistence
        await pg.reload(); await pg.wait_for_timeout(1500); s = await st('after reload (trail kept)')
        want(errs, 'the trail is kept across a reload', s, trail=tr)
        # 10 search still opens card directly
        await pg.click('#q'); await pg.keyboard.type('sonata form', delay=15); await pg.keyboard.press('Enter'); s = await st('search Enter')
        want(errs, 'search Enter opens the card directly', s, pan=True, h1='Sonata form', pill='')
        print('errors', errs); await b.close()
try: asyncio.run(main())
finally: srv.kill()
