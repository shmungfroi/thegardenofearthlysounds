"""Panel-open sweep only (re-runnable on its own; measure2.py also contains gates, pill and sweep). Changes no app code.
Run: python3 -I dev/tests/reports/spec-art-pass/measure2.py"""
import json, asyncio, subprocess, time, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from measure import *
import measure
measure.PORT = '8935'; measure.URL = 'http://localhost:8935/index.html'
GATES = """()=>{const out=[];document.querySelectorAll('#encwall .encg').forEach(g=>{if(g.style.display==='none')return;const a=g.querySelector('.enc-arch').getBoundingClientRect(),h=g.querySelector('.hitc').getBoundingClientRect();
 const cx=(h.left+h.right)/2,cy=(h.top+h.bottom)/2;if(cx<0||cx>innerWidth||cy<0||cy>innerHeight)return;
 const own=(x,y)=>{const e=document.elementFromPoint(x,y);return !!(e&&e.closest&&e.closest('.encg')===g)};
 let l=0,r=0,u=0,d=0;while(l<40&&own(cx-l-1,cy))l++;while(r<40&&own(cx+r+1,cy))r++;while(u<40&&own(cx,cy-u-1))u++;while(d<40&&own(cx,cy+d+1))d++;
 out.push({gate:g.classList.contains('encc')?'cluster '+g.textContent:g.dataset.enc,arch_w:+(a.right-a.left).toFixed(1),arch_h:+(a.bottom-a.top).toFixed(1),hit_rect_w:+(h.right-h.left).toFixed(1),hit_rect_h:+(h.bottom-h.top).toFixed(1),
  probed_hit_w:l+r+1,probed_hit_h:u+d+1,cx:+cx.toFixed(1),cy:+cy.toFixed(1),edge_right_from_arch:+(innerWidth-a.right).toFixed(1),edge_right_from_hit:+(innerWidth-h.right).toFixed(1)})});return out}"""
CROWNS = """()=>[...document.querySelectorAll('#map g.crown')].map(c=>{const r=c.getBoundingClientRect(),cp=c.querySelector('clipPath');return {fam:cp?cp.id.replace('cc-',''):'?',box:[r.left,r.top,r.right,r.bottom]}}).filter(c=>c.box[2]>0&&c.box[0]<innerWidth&&c.box[3]>0&&c.box[1]<innerHeight)"""
async def pill(pg, openid):
    await pg.evaluate(f"__map.choose({openid!r},true)"); await pg.wait_for_timeout(1400)
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(1400)
SWEEP = open(HERE / 'sweep.js').read()
async def main():
    srv = subprocess.Popen(['python3', SERVE, measure.PORT, REPO], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    out = {}
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=CHROME)
            # ---- sweep
            osw = {}
            for vp in ['desktop', 'phone390']:
                ctx, pg = await newpage(b, vp); res = {}
                sheets = await pg.evaluate("[...document.querySelectorAll('.rail button')].map(b=>b.dataset.sheet).filter(s=>s!=='search'&&getComputedStyle(document.querySelector('.rail button[data-sheet='+s+']')).display!=='none')")
                for s in sheets:
                    await pg.evaluate("__map.home()"); await pg.keyboard.press('Escape')
                    await pg.click(f'.rail button[data-sheet={s}]'); await pg.wait_for_timeout(900)
                    res['sheet:' + s] = await pg.evaluate(SWEEP)
                    if s in ('families', 'events', 'journeys'): await shot(pg, f'sweep-{vp}-{s}')
                    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
                await pg.evaluate("__map.home()"); await pg.wait_for_timeout(800)
                await pg.evaluate("__map.choose('nationalorch',true)"); await pg.wait_for_timeout(1700)
                res['card:nationalorch'] = await pg.evaluate(SWEEP); await shot(pg, f'sweep-{vp}-card-nationalorch')
                osw[vp] = res; await ctx.close()
            out['sweep'] = osw
            await b.close()
    finally:
        srv.kill()
    (HERE / 'measurements-sweep.json').write_text(json.dumps(out, indent=1))
asyncio.run(main())
