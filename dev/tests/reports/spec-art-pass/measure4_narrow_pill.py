import sys,asyncio,subprocess,time,json
sys.path.insert(0,'/home/claude/thegardenofearthlysounds/dev/tests/reports/spec-art-pass')
import measure
from measure import *
measure.URL='http://localhost:8934/index.html'
async def main():
    srv=subprocess.Popen(['python3',SERVE,'8934',REPO],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for W,H in [(1280,800),(1024,768),(800,700),(761,700)]:
            ctx=await b.new_context(viewport={'width':W,'height':H});pg=await ctx.new_page()
            await pg.goto(measure.URL);await pg.evaluate('localStorage.clear()');await pg.reload();await pg.wait_for_timeout(1500)
            nid=await pg.evaluate("GX.DATA.nodes.map(n=>[n.id,n.t]).sort((a,b)=>b[1].length-a[1].length)[0][0]")
            await pg.evaluate(f"__map.choose({nid!r},true)");await pg.wait_for_timeout(1400);await pg.keyboard.press('Escape');await pg.wait_for_timeout(1400)
            r=await pg.evaluate("(()=>{const r=document.querySelector('#retw').getBoundingClientRect(),x=document.querySelector('#retx').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom,x.left,x.right,innerWidth]})()")
            print(W,H,[round(v,1) for v in r],'overflow_right',round(max(0,r[2]-W),1))
            if W==1024: await pg.screenshot(path=str(SH/'5-return-pill-desktop-1024-long-name.png'))
            await ctx.close()
        await b.close()
    srv.kill()
asyncio.run(main())
