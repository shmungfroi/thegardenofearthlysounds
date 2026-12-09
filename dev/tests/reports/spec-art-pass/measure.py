"""Read-only measurement of the five known layout overlaps (art pass, 9 Dec 2026). Changes no app code.
Run: python3 -I dev/tests/reports/spec-art-pass/measure.py   (writes shots/ and measurements.json beside this file)
Uses the same Playwright + serve.py setup as the suites (dev/tests/_env.py)."""
import os, sys, json, asyncio, subprocess, time, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from _env import REPO, SERVE, CHROME
from playwright.async_api import async_playwright
SH = HERE / 'shots'; SH.mkdir(exist_ok=True)
PORT = '8932'; URL = f'http://localhost:{PORT}/index.html'
VPS = {'desktop': (1440, 900, False), 'phone390': (390, 844, True), 'phone360': (360, 740, True)}
OUT = {}
HL = """(boxes)=>{document.querySelectorAll('.__hl').forEach(e=>e.remove());boxes.forEach(b=>{const d=document.createElement('div');d.className='__hl';d.style.cssText=`position:fixed;left:${b[0]}px;top:${b[1]}px;width:${b[2]-b[0]}px;height:${b[3]-b[1]}px;border:1.5px solid #ff2d55;box-shadow:0 0 0 1px #000;z-index:99999;pointer-events:none;box-sizing:border-box`;document.body.appendChild(d)})}"""
async def newpage(b, vp):
    W, H, mob = VPS[vp]
    ctx = await b.new_context(viewport={'width': W, 'height': H}, is_mobile=mob, has_touch=mob)
    pg = await ctx.new_page(); pg.on('pageerror', lambda e: print('PAGEERR', e))
    await pg.goto(URL); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(1500)
    return ctx, pg
async def shot(pg, name, boxes=None):
    await pg.evaluate(HL, boxes or []); await pg.wait_for_timeout(250)
    await pg.screenshot(path=str(SH / f'{name}.png')); await pg.evaluate(HL, [])
R = lambda e: [round(e[0], 1), round(e[1], 1), round(e[2], 1), round(e[3], 1)]
def inter(a, b):
    w = min(a[2], b[2]) - max(a[0], b[0]); h = min(a[3], b[3]) - max(a[1], b[1]); return (round(w, 1), round(h, 1)) if w > 0 and h > 0 else None
GEO = """(sel)=>{const e=document.querySelector(sel);if(!e)return null;const r=e.getBoundingClientRect(),cs=getComputedStyle(e);return {rect:[r.left,r.top,r.right,r.bottom],z:cs.zIndex,pos:cs.position,disp:cs.display}}"""
# the wall line and gates, in screen px
WALL = """()=>{const l=document.querySelector('#encwall .enc-wall').getBoundingClientRect();const gs=[...document.querySelectorAll('#encwall .encg')].filter(g=>g.style.display!=='none').map(g=>{const a=g.querySelector('.enc-arch').getBoundingClientRect(),h=g.querySelector('.hitc').getBoundingClientRect();return {n:g.textContent.trim()||g.dataset.enc,arch:[a.left,a.top,a.right,a.bottom],hit:[h.left,h.top,h.right,h.bottom]}});return {line:[l.left,l.top,l.right,l.bottom],gates:gs,view:__map.view,iw:innerWidth,ih:innerHeight}}"""
# every drawn lantern name (SVG text) that crosses a given screen x, with the lantern id and lane
LABELS = """(x)=>{const out=[];document.querySelectorAll('#map g.fm:not(.soil)').forEach(g=>{const ts=[...g.querySelectorAll('text')];if(!ts.length)return;let l=1e9,t=1e9,r=-1e9,b=-1e9,vis=false;ts.forEach(q=>{const cs=getComputedStyle(q);const rr=q.getBoundingClientRect();if(+cs.opacity>0&&+cs.fillOpacity>0&&cs.display!=='none'&&!g.classList.contains('hid'))vis=true;l=Math.min(l,rr.left);t=Math.min(t,rr.top);r=Math.max(r,rr.right);b=Math.max(b,rr.bottom)});if(vis&&l<x&&r>x)out.push({id:g.dataset.id,text:ts.map(q=>q.textContent).join(' '),box:[l,t,r,b],lane:(LAYNODE[g.dataset.id]||{}).f})});return out}"""
async def main():
    srv = subprocess.Popen(['python3', SERVE, PORT, REPO], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=CHROME)
            # ---------- 1. orchestra labels over the wall ----------
            o1 = {}
            ctx, pg = await newpage(b, 'desktop')
            o1['static'] = await pg.evaluate("""()=>{const ex=document.querySelector('#encwall .enc-wall');const ENCX=+ex.getAttribute('x1');const out=[];document.querySelectorAll('#map g.fm:not(.soil)').forEach(g=>{const ts=[...g.querySelectorAll('text')];if(!ts.length)return;const m=document.querySelector('#map').getScreenCTM();let r=-1e9,l=1e9;ts.forEach(t=>{const bb=t.getBBox();r=Math.max(r,bb.x+bb.width);l=Math.min(l,bb.x)});if(r>ENCX-1&&l<ENCX+1)out.push({id:g.dataset.id,text:ts.map(t=>t.textContent).join(' '),left:+l.toFixed(1),right:+r.toFixed(1),crossesBy:+(r-ENCX).toFixed(1)})});return {ENCX,labels:out}}""")
            await ctx.close()
            for vp in ['desktop', 'phone390']:
                ctx, pg = await newpage(b, vp); res = []
                ids = await pg.evaluate("[...document.querySelectorAll('#map g.fm:not(.soil)')].map(g=>g.dataset.id).filter(id=>(window.GX.DATA.nodes.find(n=>n.id===id)||{}).lane==='orch')")
                for i in ids:
                    await pg.evaluate(f"__map.choose({i!r},true)"); await pg.wait_for_timeout(1700)
                    w = await pg.evaluate(WALL); x = w['line'][0]
                    labs = await pg.evaluate("""(x)=>{const out=[];document.querySelectorAll('#map g.fm:not(.soil)').forEach(g=>{const ts=[...g.querySelectorAll('text')];if(!ts.length)return;let l=1e9,t=1e9,r=-1e9,b=-1e9,vis=false;ts.forEach(q=>{const cs=getComputedStyle(q);const rr=q.getBoundingClientRect();if(+cs.opacity>0&&+cs.fillOpacity>0&&cs.display!=='none'&&!g.classList.contains('hid'))vis=true;l=Math.min(l,rr.left);t=Math.min(t,rr.top);r=Math.max(r,rr.right);b=Math.max(b,rr.bottom)});if(vis&&l<x+1&&r>x-1&&b>0&&t<innerHeight)out.push({id:g.dataset.id,text:ts.map(q=>q.textContent).join(' '),box:[l,t,r,b]})});return out}""", x)
                    pn = await pg.evaluate(GEO, '#panel')
                    res.append({'open': i, 'wallx': round(x, 1), 'panel': pn['rect'] if pn else None, 'panel_z': pn and pn['z'], 'labels_over_wall': labs, 'wall_under_panel': bool(pn and pn['rect'][2] > pn['rect'][0] and x > pn['rect'][0])})
                    if i == 'nationalorch':
                        boxes = [l['box'] for l in labs] + [[x - 1, w['line'][1], x + 1, w['line'][3]]]
                        await shot(pg, f'1-orch-label-over-wall-{vp}-card-nationalorch', boxes)
                o1[vp] = res; await ctx.close()
            # sheet open (not a card) at desktop with spire view of the orchestra
            ctx, pg = await newpage(b, 'desktop')
            for sh in ['families', 'events']:
                await pg.click(f'.rail button[data-sheet={sh}]'); await pg.wait_for_timeout(600)
                await pg.evaluate("__map.goFamily('orch')"); await pg.wait_for_timeout(1800)
                w = await pg.evaluate(WALL); labs = await pg.evaluate(LABELS.replace('LAYNODE[g.dataset.id]', '{}'), w['line'][0])
                sg = await pg.evaluate(GEO, '#sheet'); o1.setdefault('sheet_cases', []).append({'sheet': sh, 'wall': R(w['line']), 'sheet_rect': R(sg['rect']), 'labels_over_wall': labs})
                await shot(pg, f'1-orch-spire-view-sheet-{sh}-desktop'); await pg.keyboard.press('Escape'); await pg.evaluate("__map.home()"); await pg.wait_for_timeout(1200)
            await ctx.close(); OUT['1'] = o1
            # ---------- 2. zoom controls over the wall ----------
            o2 = {}
            for vp in ['desktop', 'phone390']:
                ctx, pg = await newpage(b, vp); rows = []
                async def probe(label, shotname=None):
                    await pg.wait_for_timeout(1700)
                    w = await pg.evaluate(WALL); lad = await pg.evaluate(GEO, '.ladder'); pm = await pg.evaluate(GEO, '.pm'); mm = await pg.evaluate(GEO, '.mm'); sk = await pg.evaluate(GEO, '#skb')
                    iw, ih = w['iw'], w['ih']; line = w['line']
                    lv = [max(0, line[1]), min(ih, line[3])]
                    lineon = line[0] > 0 and line[0] < iw
                    hit = {}
                    for nm, g in [('ladder', lad), ('pm', pm), ('minimap', mm), ('star_key', sk)]:
                        if g and g['disp'] != 'none' and g['rect'][2] > g['rect'][0]:
                            r = g['rect']; hit[nm] = {'rect': R(r), 'z': g['z'], 'covers_wall_line': bool(lineon and r[0] <= line[0] <= r[2] and r[1] < lv[1] and r[3] > lv[0]),
                                                      'line_dx_from_rect': round(line[0] - r[0], 1)}
                    gh = []
                    for g in w['gates']:
                        for nm, gg in [('ladder', lad), ('pm', pm)]:
                            if gg and gg['disp'] != 'none' and gg['rect'][2] > gg['rect'][0]:
                                x = inter(g['hit'], gg['rect'])
                                if x: gh.append({'gate': g['n'], 'with': nm, 'intersection_px': x})
                    rows.append({'state': label, 'view': {k: round(v, 3) for k, v in w['view'].items()}, 'wall_line_screen': R(line), 'wall_visible': lineon, 'hits': hit, 'gates_under_controls': gh})
                    if shotname:
                        bx = [r['rect'] for r in hit.values() if r['covers_wall_line']] + [[line[0] - 1, max(0, line[1]), line[0] + 1, min(ih, line[3])]]
                        await shot(pg, shotname, bx)
                await probe('home (Garden level)')
                for f in ['orch', 'stage', 'song']:
                    await pg.evaluate(f"__map.goFamily({f!r})"); await probe(f'spire zoom: {f}', f'2-zoom-controls-{vp}-spire-{f}')
                    await pg.evaluate(f"__map.goEra({f!r},'romantic')"); await probe(f'storey zoom: {f} / romantic', f'2-zoom-controls-{vp}-storey-{f}-romantic')
                    await pg.evaluate(f"__map.goEra({f!r},'contemporary')"); await probe(f'storey zoom: {f} / contemporary(Now)', f'2-zoom-controls-{vp}-storey-{f}-now')
                keys = await pg.evaluate("Object.keys(__map.STAR)")
                # star zoom: composer windows; take the first three and the one whose lantern set reaches furthest right
                for kx in keys[:3]:
                    await pg.evaluate(f"__map.showThread({kx!r})"); await probe(f'star zoom: {kx}', f'2-zoom-controls-{vp}-star-{kx}')
                    await pg.keyboard.press('Escape'); await pg.evaluate("__map.home()"); await pg.wait_for_timeout(500)
                o2[vp] = rows; await ctx.close()
            OUT['2'] = o2
            await b.close()
    finally:
        srv.kill()
    (HERE / 'measurements-part1.json').write_text(json.dumps(OUT, indent=1))
if __name__ == '__main__':
    asyncio.run(main())
