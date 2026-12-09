"""Part 2 of the read-only art-pass measurements: gates (3), Return pill vs domes (4), pill overflow (5), panel-open sweep. Changes no app code.
Run: python3 -I dev/tests/reports/spec-art-pass/measure2.py"""
import json, asyncio, subprocess, time, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from measure import *
import measure
measure.PORT = '8933'; measure.URL = 'http://localhost:8933/index.html'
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
            # ---- 3 gates
            o3 = {}
            for vp in ['desktop', 'phone390', 'phone360']:
                ctx, pg = await newpage(b, vp); st = {}
                st['home'] = await pg.evaluate(GATES); st['home_view'] = await pg.evaluate("({k:__map.view.k,m:Math.max(.6,Math.min(1.15,__map.view.k/.6))})")
                bx = [[g['cx'] - 9, g['cy'] - 9, g['cx'] + 9, g['cy'] + 9] for g in st['home']]
                await shot(pg, f'3-gates-{vp}-home', [[g['cx'] - g['probed_hit_w'] / 2, g['cy'] - g['probed_hit_h'] / 2, g['cx'] + g['probed_hit_w'] / 2, g['cy'] + g['probed_hit_h'] / 2] for g in st['home']])
                await pg.evaluate("__map.goFamily('orch')"); await pg.wait_for_timeout(1800); st['orch_spire'] = await pg.evaluate(GATES); st['orch_spire_view'] = await pg.evaluate("({k:__map.view.k,m:Math.max(.6,Math.min(1.15,__map.view.k/.6))})")
                await shot(pg, f'3-gates-{vp}-orch-spire')
                o3[vp] = st; await ctx.close()
            out['3'] = o3
            # ---- 4 + 5 pill
            o4 = {}
            lens = await (await (await b.new_context()).new_page()).evaluate("1")
            for vp in ['desktop', 'phone390', 'phone360']:
                ctx, pg = await newpage(b, vp); rows = []
                names = await pg.evaluate("GX.DATA.nodes.map(n=>[n.id,n.t]).sort((a,b)=>b[1].length-a[1].length).slice(0,2).concat([['symphony','Symphony']])")
                for nid, nm in names:
                    await pg.evaluate("__map.home()"); await pg.wait_for_timeout(900)
                    await pill(pg, nid)
                    pr = await pg.evaluate(GEO, '#retw'); txt = await pg.evaluate("document.querySelector('#ret').textContent")
                    iw = await pg.evaluate("innerWidth"); row = {'name': nm, 'pill_text': txt, 'pill': R(pr['rect']) if pr and pr['disp'] != 'none' else None, 'z': pr and pr['z'], 'viewport_w': iw}
                    if row['pill']:
                        row['overflow_right_px'] = round(max(0, row['pill'][2] - iw), 1); row['overflow_left_px'] = round(max(0, -row['pill'][0]), 1)
                        row['ret_scroll_vs_client'] = await pg.evaluate("[document.querySelector('#ret').scrollWidth,document.querySelector('#ret').clientWidth]")
                        row['levels'] = []
                        async def lvl(label, js):
                            await pg.evaluate(js); await pg.wait_for_timeout(1500)
                            pr2 = await pg.evaluate(GEO, '#retw')
                            if not pr2 or pr2['disp'] == 'none': row['levels'].append({'level': label, 'pill': 'hidden'}); return
                            cr = await pg.evaluate(CROWNS); hits = [{'dome': c['fam'], 'crown_box': R(c['box']), 'intersection_px': inter(pr2['rect'], c['box'])} for c in cr if inter(pr2['rect'], c['box'])]
                            row['levels'].append({'level': label, 'pill': R(pr2['rect']), 'domes_hit': hits})
                            if hits and nid == names[2][0]: pass
                            return hits, pr2, cr
                        await lvl('Garden (home)', "__map.home()")
                        h = await lvl('Garden (home)', "__map.home()")
                        if nid == 'symphony' or nm == names[0][1]:
                            hh = h
                            await shot(pg, f'4-return-pill-{vp}-{nid}-home', [x['crown_box'] for x in (hh[0] if hh else [])] and ([d['crown_box'] for d in row['levels'][-1]['domes_hit']] + [row['levels'][-1]['pill']]))
                        for f in ['keyboard', 'chamber', 'concerto', 'sacred', 'song', 'stage', 'orch']:
                            await lvl(f'Spire zoom: {f}', f"__map.goFamily({f!r})")
                        await lvl('Storey zoom: sacred/baroque', "__map.goEra('sacred','baroque')")
                        await pg.evaluate("__map.home()")
                    rows.append(row)
                # hover tooltip check: does the app show its own #tip on the pill?
                tip = None
                if rows and rows[0].get('pill'):
                    await pg.evaluate("__map.home()"); await pg.wait_for_timeout(800)
                    r = await pg.evaluate("(()=>{const r=document.querySelector('#ret').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
                    await pg.mouse.move(*r); await pg.wait_for_timeout(1500)
                    tip = await pg.evaluate("({tip:getComputedStyle(document.getElementById('tip')).display,title:document.querySelector('#ret').title,titleX:document.querySelector('#retx').title})")
                o4[vp] = {'rows': rows, 'hover': tip}; await ctx.close()
            out['4_5'] = o4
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
    (HERE / 'measurements-part2.json').write_text(json.dumps(out, indent=1))
asyncio.run(main())
