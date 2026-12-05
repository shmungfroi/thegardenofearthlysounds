import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); from _env import REPO, SERVE, SHOTS, CHROME
from _check import check
import asyncio, subprocess, time
from playwright.async_api import async_playwright
srv = subprocess.Popen(['python3',SERVE,'8919',REPO], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); pg = await b.new_page(viewport={'width':1600,'height':1000}); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8919/index.html'); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(1500)
        await pg.evaluate("__map.pin('fugue'); __map.travel('ricercar'); __map.travel('canzona')"); await pg.wait_for_timeout(400)
        await pg.click('.rail button[data-sheet="journeys"]'); await pg.wait_for_timeout(300)
        await pg.click('.sheet .jbig >> text=Save your trail'); await pg.wait_for_timeout(300); await pg.keyboard.press('Escape')
        await pg.click('.rail button[data-sheet="journeys"]'); await pg.wait_for_timeout(300)
        await pg.evaluate("__map.pin('canzona')"); await pg.wait_for_timeout(300)      # a pinned web, for reset to clear
        v = await pg.evaluate("[__map.trail(), document.querySelector('.sheet .jreset').textContent, __map.spot(), JSON.parse(localStorage.getItem('garden.journeys')).length]"); print('before', v)
        check(errs, 'before reset: the trail, the pin and one saved journey', v[0] == ['ricercar', 'canzona'] and v[2] == 'canzona' and v[3] == 1, repr(v))
        check(errs, 'reset button names what it clears', v[1] == '↺ Start a new journeyclears your trail (2); saved journeys stay', repr(v[1]))
        await pg.screenshot(path=SHOTS + '/journey/9_reset_btn.png')
        await pg.click('.sheet .jreset'); await pg.wait_for_timeout(400)
        v = await pg.evaluate("[__map.trail(), document.getElementById('toast').textContent, JSON.parse(localStorage.getItem('garden.journeys')).length, document.querySelector('.sheet .jreset').disabled, __map.spot(), document.querySelectorAll('#map .fm.on').length, getComputedStyle(document.getElementById('trail')).display]"); print('after', v)
        check(errs, 'reset clears the trail', v[0] == [], repr(v[0]))
        check(errs, 'reset says so, with Undo', v[1] == 'Trail cleared · ready for a new journey Undo', repr(v[1]))
        check(errs, 'reset keeps the saved journeys', v[2] == 1, repr(v[2]))
        check(errs, 'reset button disabled once there is nothing to reset', v[3] is True, repr(v[3]))
        check(errs, 'reset releases the pin: the clean Garden', v[4] is None and v[5] == 0, repr(v[4:6]))
        check(errs, 'reset hides the trail strip', v[6] == 'none', repr(v[6]))
        await pg.screenshot(path=SHOTS + '/journey/10_reset_done.png')
        await pg.click('#toast .undo'); await pg.wait_for_timeout(300); v = await pg.evaluate("[__map.trail(), JSON.parse(localStorage.getItem('garden.trail')||'null')]"); print('undo', v)
        check(errs, 'Undo restores the trail', v[0] == ['ricercar', 'canzona'], repr(v))
        await pg.keyboard.press('Escape'); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300); await pg.click('#trail .tclr'); await pg.wait_for_timeout(300); v = await pg.evaluate("[__map.trail(), !!document.querySelector('#toast .undo')]"); print('strip clear', v)
        check(errs, 'the strip ↺ Clear clears the trail, with Undo', v == [[], True], repr(v))
        print('errors', errs); await b.close()
try: asyncio.run(main())
finally: srv.kill()
