import asyncio, sys
from playwright.async_api import async_playwright
URL='http://127.0.0.1:9233/index.html'
async def main():
    errs=[]; res=[]
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for vw in [(1440,900),(390,844)]:
            pg=await b.new_page(viewport={'width':vw[0],'height':vw[1]}); pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(URL); await pg.wait_for_timeout(2500)
            kinds=await pg.evaluate("[...document.querySelectorAll('.rail button[data-sheet]')].map(b=>b.dataset.sheet).filter(k=>k!=='search')")
            for k in kinds:
                vis=await pg.evaluate(f"(()=>{{const b=document.querySelector('.rail button[data-sheet=\"{k}\"]');return !!(b&&b.offsetParent)}})()")
                if not vis: res.append((vw[0],k,'rail button hidden')); continue
                await pg.click(f'.rail button[data-sheet="{k}"]'); await pg.wait_for_timeout(250)
                hasx=await pg.evaluate("!!document.querySelector('#sheet.open > .tp-x:first-child')")
                await pg.click('#sheet.open > .tp-x'); await pg.wait_for_timeout(150)
                closedx=await pg.evaluate("!document.querySelector('#sheet').classList.contains('open')")
                await pg.click(f'.rail button[data-sheet="{k}"]'); await pg.wait_for_timeout(250)
                box=await pg.evaluate("(()=>{const r=document.querySelector('#sheet').getBoundingClientRect();return [r.right,innerWidth,innerHeight]})()")
                # click empty map far right-bottom
                x=min(box[1]-40, max(box[0]+60, box[1]*0.75)); y=box[2]*0.5
                if vw[0]<500: y=120
                # drag first
                await pg.mouse.move(x,y); await pg.mouse.down(); await pg.mouse.move(x+40,y+30,steps=5); await pg.mouse.up(); await pg.wait_for_timeout(150)
                afterdrag=await pg.evaluate("document.querySelector('#sheet').classList.contains('open')")
                await pg.mouse.click(x,y); await pg.wait_for_timeout(200)
                aftermap=await pg.evaluate("document.querySelector('#sheet').classList.contains('open')")
                await pg.keyboard.press('Escape'); await pg.wait_for_timeout(100)
                if await pg.evaluate("document.querySelector('#sheet').classList.contains('open')"): await pg.click('#sheet.open > .tp-x')
                await pg.evaluate("document.querySelector('.panel .x, #panel .x') && 0")
                res.append((vw[0],k,'x' if hasx else 'NO-X','xcloses' if closedx else 'X-FAIL','drag-keeps' if afterdrag else 'DRAG-CLOSED','map-closes' if not aftermap else 'map-keeps'))
                # close any card opened by the click
                await pg.keyboard.press('Escape'); await pg.wait_for_timeout(100)
        await b.close()
    for r in res: print(r)
    print('errors',errs)
asyncio.run(main())
