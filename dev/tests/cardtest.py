import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); from _env import REPO, SERVE, SHOTS, CHROME
from _check import want, check, gt
import asyncio, subprocess, time
from playwright.async_api import async_playwright
srv = subprocess.Popen(['python3',SERVE,'8892',REPO], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
O=SHOTS + '/card'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); pg = await b.new_page(viewport={'width':1600,'height':1000}); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type=='error' and errs.append(m.text))
        await pg.goto('http://localhost:8892/index.html'); await pg.wait_for_timeout(1200)
        S = "(()=>{const a=document.getElementById('panel');return {h3:[...a.querySelectorAll('h3,details.sec>summary')].map(x=>x.textContent),works:a.querySelectorAll('.plist li').length,listen:a.querySelectorAll('.acts a').length,qs:a.querySelectorAll('.qs>li').length,notices:a.querySelectorAll('.cnotice,.pnotice').length,els:a.querySelectorAll('.els>button').length,kw:a.querySelectorAll('button.kw').length,title:a.querySelector('h1').textContent}})()"
        CORE = ['Listen', 'Composer windows', 'Learning music', 'Answer like an analyst', 'Learning about music', 'Connections', 'Sources']      # every lantern card, in this order
        async def open_(q, shot, title, extra=()):
            await pg.click('#q'); await pg.keyboard.type(q, delay=25); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(1100); await pg.evaluate("(()=>{const h=document.getElementById('hint');if(getComputedStyle(h).display!=='none')h.click()})()"); await pg.wait_for_timeout(900)
            s = await pg.evaluate(S); print(q.ljust(18), s); await pg.screenshot(path=f'{O}/{shot}.png')
            want(errs, f'card {q!r}', s, title=title, works=gt(0), listen=gt(0), qs=3, els=gt(0), kw=gt(0), notices=0)
            core = [h for h in s['h3'] if h in CORE]
            check(errs, f'card {q!r}: core sections present, in order', core == CORE, repr(s['h3']))
            for x in extra: check(errs, f'card {q!r}: section {x!r} present', x in s['h3'], repr(s['h3']))
            check(errs, f'card {q!r}: no other sections', set(s['h3']) == set(CORE) | set(extra), repr(s['h3']))
            return s
        import os; os.makedirs(O, exist_ok=True)
        await open_('sonata form', '1_sonata', 'Sonata form', ('Where this form runs', 'How the design adapts', 'Where the band runs'))
        await pg.click('#panel .els>button >> nth=0'); await pg.wait_for_timeout(300); v = await pg.evaluate("!!document.querySelector('#panel .ecard')"); print('element card open:', v); check(errs, 'element button opens its element card', v)
        await pg.evaluate("document.querySelector('#panel .ecard').scrollIntoView({block:'center'})"); await pg.screenshot(path=f'{O}/2_element.png')
        kw = await pg.query_selector('#panel .brief button.kw')
        check(errs, 'a glossary word in the brief', kw is not None)
        if kw: await kw.click(); await pg.wait_for_timeout(300); v = await pg.evaluate("!!document.querySelector('#panel .gdef')"); print('glossary open:', v); check(errs, 'glossary word opens its definition', v)
        await pg.click('#panel .qs details summary >> nth=0'); v = await pg.evaluate("document.querySelector('#panel .qs details').open"); print('hint open:', v); check(errs, 'question hint opens', v)
        await pg.click('#panel details.nsw summary'); await pg.wait_for_timeout(200); await pg.evaluate("document.querySelector('#panel details.nsw').scrollIntoView({block:'start'})"); await pg.screenshot(path=f'{O}/3_nsw.png')
        v = await pg.evaluate("[document.querySelector('#panel details.nsw').open, document.querySelectorAll('#panel .nsw-in > p').length]"); print('nsw rows:', v[1]); check(errs, 'NSW syllabus box opens with rows', v[0] and v[1] > 0, repr(v))
        t = await pg.evaluate("document.querySelector('#panel .conn-g .lk-b').textContent")
        await pg.click('#panel .conn-g .lk-b >> nth=0'); await pg.wait_for_timeout(1000); h = await pg.evaluate("document.querySelector('#panel h1').textContent"); print('followed to:', h)
        check(errs, 'connection opens the card it names', h and h != 'Sonata form' and h in t, f'h1 {h!r}, link {t!r}')
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300); check(errs, 'Escape closes the card', not await pg.evaluate("document.body.classList.contains('pan')"))
        await open_('Aboriginal and Torres Strait Islander composers', '4_atsi', 'Aboriginal and Torres Strait Islander composers in art music')
        await open_('the commons', '5_commons', 'The commons: folk song, dance & work song')
        await open_('generative', '6_modern', 'Generative, algorithmic and AI music', ('Where this style reached',))
        check(errs, 'modern card has an NSW syllabus box', await pg.evaluate("!!document.querySelector('#panel details.nsw')"))
        await pg.evaluate("document.querySelector('#panel details.nsw').open=true; document.querySelector('#panel details.nsw').scrollIntoView({block:'start'})"); await pg.screenshot(path=f'{O}/7_modern_nsw.png')
        print('errors', errs); await b.close()
try: asyncio.run(main())
finally: srv.kill()
