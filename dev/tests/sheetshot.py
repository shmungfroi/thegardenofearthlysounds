import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); from _env import REPO, SERVE, SHOTS, CHROME
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); pg = await b.new_page(viewport={'width':900,'height':1300})
        html=open(SHOTS + '/journey/sheet.html').read().replace('https://shmungfroi.github.io/gardenofearthlysound/fonts/','file://' + REPO + '/fonts/').replace('http://localhost:8918/fonts/','file://' + REPO + '/fonts/')
        open('/tmp/sheet_local.html','w').write(html); await pg.goto('file:///tmp/sheet_local.html'); await pg.wait_for_timeout(800)
        await pg.screenshot(path=SHOTS + '/journey/8_sheet.png', full_page=True)
        await pg.pdf(path=SHOTS + '/journey/journey_sheet.pdf', format='A4', print_background=True); await b.close()
asyncio.run(main())
