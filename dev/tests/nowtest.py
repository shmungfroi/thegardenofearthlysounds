import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); from _env import REPO, SERVE, SHOTS, CHROME
from _check import check
import asyncio, subprocess, time
from playwright.async_api import async_playwright
srv = subprocess.Popen(['python3',SERVE,'8908',REPO], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
O=SHOTS + '/now'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); pg = await b.new_page(viewport={'width':1600,'height':1000}, device_scale_factor=1); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type=='error' and errs.append(m.text))
        await pg.goto('http://localhost:8908/index.html'); await pg.wait_for_timeout(1500)
        ns = await pg.evaluate("document.querySelectorAll('#stars .st').length"); nm = await pg.evaluate("Object.values(window.GardenCard.VOICES).filter(V=>V.forms.some(f=>{const n=window.GX.DATA.nodes.find(x=>x.id===f.id);return n&&n.period==='contemporary'})).length"); print('stars', ns, 'makers', nm)
        check(errs, 'Now storey: one star for every composer writing in a contemporary lantern', ns == nm and ns > 100, f'{ns} stars, {nm} makers')
        v0 = await pg.evaluate("[...document.querySelectorAll('#stars .stn')].filter(t=>getComputedStyle(t).display!=='none'&&t.getBoundingClientRect().width).length"); print('visible names at the Garden', v0)
        await pg.screenshot(path=f'{O}/0_garden.png')
        await pg.evaluate("__map.fitBox(150,40,900,190,20)"); await pg.wait_for_timeout(1300); await pg.screenshot(path=f'{O}/1_now_left.png')
        await pg.evaluate("__map.fitBox(880,40,1560,190,20)"); await pg.wait_for_timeout(1300); await pg.screenshot(path=f'{O}/2_now_right.png')
        # zoom close on concerto now
        await pg.evaluate("(()=>{const p=__map.LAY.nodes.concertonow;__map.fitBox(p.x-30,p.y-20,p.x+30,p.y+20,20)})()"); await pg.wait_for_timeout(1300); await pg.screenshot(path=f'{O}/3_close.png')
        v1 = await pg.evaluate("[...document.querySelectorAll('#stars .stn')].filter(t=>getComputedStyle(t).display!=='none'&&t.getBoundingClientRect().width).length"); print('visible names', v1)
        check(errs, 'star names appear close up', v1 > v0 and v1 > ns // 2, f'{v0} at the Garden, {v1} close up, of {ns}')
        xy = await pg.evaluate("(()=>{const g=__map.STAR[Object.keys(__map.STAR).find(k=>__map.STAR[k]._V.name==='Tan Dun')];const r=g.querySelector('path').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
        await pg.mouse.move(*xy); await pg.wait_for_timeout(300); tip = await pg.evaluate("document.getElementById('tip').textContent"); print('tip:', tip)
        check(errs, 'star hover: names the composer, the work and the lantern', tip.startswith('✦ Composer · work since 1980Tan Dun') and 'Concerto now' in tip and tip.endswith('click to follow their thread'), repr(tip))
        await pg.mouse.click(*xy); await pg.wait_for_timeout(1300); tk = await pg.evaluate("__map.tkey()"); print('thread', tk, await pg.evaluate("(document.querySelector('#panel h1')||{}).textContent"))
        pin = await pg.evaluate("[document.body.classList.contains('pan'), getComputedStyle(document.getElementById('hint')).display!=='none'?document.getElementById('hint').textContent:'', document.querySelectorAll('#map .fm.on').length]"); print('pinned', pin)
        check(errs, 'star click pins the composer thread', tk == 'c-tan-dun' and not pin[0] and pin[1].startswith('Tan Dun · ') and pin[2] > 0, repr((tk, pin)))
        await pg.screenshot(path=f'{O}/4_thread.png')
        ft = await pg.evaluate("document.getElementById('foot').textContent"); print('foot', ft)
        check(errs, 'footer invites corrections', 'living document' in ft and 'shmungfroi@gmail.com' in ft, repr(ft))
        print('errors', errs); await b.close()
try: asyncio.run(main())
finally: srv.kill()
