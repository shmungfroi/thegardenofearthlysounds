import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); from _env import REPO, SERVE, SHOTS, CHROME
from _check import check
import asyncio, subprocess, time, re
from playwright.async_api import async_playwright
srv = subprocess.Popen(['python3',SERVE,'8921',REPO], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
O=SHOTS + '/stars'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); pg = await b.new_page(viewport={'width':1600,'height':1000}); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8921/index.html'); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(1500)
        k0 = await pg.evaluate("[document.body.classList.contains('starnear'), getComputedStyle(document.querySelector('.era .starkey')).visibility]"); print('key at the Garden', k0)
        check(errs, 'star key hidden at the Garden', k0 == [False, 'hidden'], repr(k0))
        await pg.evaluate("__map.goEra(null,'contemporary')"); await pg.wait_for_timeout(1300)
        k1 = await pg.evaluate("[document.body.classList.contains('starnear'), getComputedStyle(document.querySelector('.era .starkey')).visibility, document.querySelector('.era .starkey').textContent]"); print('key in the Now storey', k1)
        check(errs, 'star key shown in the Now storey', k1 == [True, 'visible', '✦ each star is a composer with work here since 1980'], repr(k1))
        shown = k1[:2] == [True, 'visible']      # a hidden key cannot be hovered or clicked; the check above has already failed
        if shown: await pg.hover('.era .starkey'); await pg.wait_for_timeout(500); await pg.screenshot(path=f'{O}/1_key_hover.png')
        xy = await pg.evaluate("(()=>{const g=Object.values(__map.STAR).find(g=>{const r=g.getBoundingClientRect();return r.left>300&&r.right<1400&&r.top>100&&r.bottom<900&&g._V.name.includes('recki')})||Object.values(__map.STAR).find(g=>{const r=g.getBoundingClientRect();return r.left>300&&r.right<1400&&r.top>100&&r.bottom<900});const r=g.querySelector('path').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
        await pg.mouse.move(0,0); await pg.mouse.move(*xy, steps=4); await pg.wait_for_timeout(500); await pg.screenshot(path=f'{O}/2_star_hover.png')
        lit = await pg.evaluate("document.querySelectorAll('#map .fm.stpre').length"); print('lit', lit)
        want_lit = await pg.evaluate(f"(()=>{{const g=[...document.elementsFromPoint({xy[0]},{xy[1]})].map(e=>e.closest('#stars g')).find(Boolean);return g&&g._V?[g._V.name,[...new Set(g._V.forms.map(f=>f.id))].filter(i=>document.querySelector('#map .fm[data-id=\"'+i+'\"]')).length]:null}})()"); print('star under pointer', want_lit)
        check(errs, 'star hover lights every lantern the composer writes in', want_lit is not None and lit == want_lit[1] and lit > 0, f'{lit} lit, star {want_lit!r}')
        await pg.mouse.move(xy[0]+200, xy[1]+200); await pg.wait_for_timeout(300); cl = await pg.evaluate("document.querySelectorAll('#map .fm.stpre').length"); print('cleared', cl)
        check(errs, 'moving off the star clears the lit lanterns', cl == 0, str(cl))
        if shown: await pg.click('.era .starkey')
        await pg.wait_for_timeout(500); sh = await pg.evaluate("[document.getElementById('sheet').classList.contains('open'), document.getElementById('sheet').dataset.kind, (document.querySelector('#sheet h3')||{}).textContent, document.querySelectorAll('#sheet .vlist button').length]"); print('sheet', sh)
        check(errs, 'star key opens the Voices sheet', sh[0] and sh[1] == 'voices' and re.fullmatch(r'VOICES · \d+ COMPOSERS', sh[2] or '') is not None and sh[3] > 0, repr(sh))
        print('errors', errs); await b.close()
try: asyncio.run(main())
finally: srv.kill()
