"""Back steps back, and the way back to the last card (6 Dec 2026, BACK-PROPOSAL.md). Every expectation is asserted.
Prints errors []."""
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); from _env import REPO, SERVE, SHOTS, CHROME
import asyncio, subprocess, time
from playwright.async_api import async_playwright
PORT = 8941
U = f'http://localhost:{PORT}/index.html'
O = SHOTS + '/back'; _os.makedirs(O, exist_ok=True)
ST = """(() => ({h1: document.body.classList.contains('pan') ? ((document.querySelector('#panel h1,#panel h2') || {}).textContent || '') : '',
  pan: document.body.classList.contains('pan'), hash: location.hash, cback: (document.querySelector('#panel .cback') || {}).textContent || '',
  ret: getComputedStyle(document.getElementById('ret')).display === 'none' ? '' : document.getElementById('ret').textContent, len: history.length,
  nz: !!document.querySelector('aside.nz-read')}))()"""

SEED = "localStorage.setItem('garden.journeys', JSON.stringify([{id: 'bt1', title: 'A back test walk', by: '', made: '6 December 2026', task: null, stops: [{id: 'fugue', how: {k: 'pick'}, w: 0, note: ''}, {id: 'canzona', how: {k: 'trace', from: 'fugue'}, w: 1, note: ''}]}]))"
CLEAR = """(() => { const a = id => { const e = document.getElementById(id); if (!e || getComputedStyle(e).display === 'none') return null; return e.getBoundingClientRect(); };
  const r = a('retw'); if (!r) return 'no pill';      /* the whole capsule, × included (7 Dec 2026) */ const hit = [];
  for (const [n, q] of [['pinned pill', a('hint')], ['zoom +', a('zin')], ['zoom -', a('zout')], ['trail', a('trail')]]) if (q && q.width && !(r.right <= q.left || q.right <= r.left || r.bottom <= q.top || q.bottom <= r.top)) hit.push(n);
  if (r.left < 0 || r.right > innerWidth) hit.push('off screen'); return hit.join(', '); })()"""

async def main():
    srv = subprocess.Popen(['python3', SERVE, str(PORT), REPO], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    errs = []
    def E(*a): errs.append(' '.join(str(x) for x in a))
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=CHROME)
            for W, H in [(1440, 900), (390, 844)]:
                ctx = await b.new_context(viewport={'width': W, 'height': H}, **({'is_mobile': True, 'has_touch': True} if W < 700 else {}))
                pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
                async def st(): await pg.wait_for_timeout(650); return await pg.evaluate(ST)
                def want(tag, s, **k):
                    for key, v in k.items():
                        if (v not in s[key]) if isinstance(v, str) and key in ('h1', 'cback', 'ret', 'hash') else s[key] != v: E(f'{W}: {tag}: {key} = {s[key]!r}, wanted {v!r}')
                await pg.goto(U); await pg.evaluate(SEED); await pg.goto(U + '#'); await pg.reload(); await pg.wait_for_timeout(1800)
                s = await st(); want('fresh Garden', s, pan=False, ret='', cback='')
                if await pg.evaluate("history.state && history.state.gi") != 0: E(f'{W}: the page did not stamp its first entry: {await pg.evaluate("JSON.stringify(history.state)")}')
                await pg.evaluate("location.hash = 'l=sonataform'"); s = await st(); want('open Sonata form', s, pan=True, h1='Sonata form', cback='')
                # a connection inside the card opens another card
                to = await pg.evaluate("(() => { const b = [...document.querySelectorAll('#panel .conn-g .lk-b')][0]; const t = b.textContent; b.click(); return t; })()")
                s = await st(); want('connection opens', s, pan=True, h1=to, cback='‹ Sonata form')
                await pg.screenshot(path=f'{O}/{W}_cback.png')
                await pg.click('#panel .cback'); s = await st(); want('‹ link steps back', s, h1='Sonata form', cback='')
                await pg.go_forward(); s = await st(); want('Forward', s, h1=to, cback='‹ Sonata form')
                # close the card, explore, then the pill
                await pg.evaluate("document.querySelector('#panel .x').click()"); s = await st(); want('close: pinned', s, pan=False, ret='Return to ' + to)
                await pg.evaluate("__map.pin('fugue')"); s = await st(); want('pin another', s, pan=False, ret='Return to ' + to)
                await pg.evaluate("__map.pin('opera')"); s = await st(); want('pin a third', s, pan=False, ret='Return to ' + to)
                await pg.screenshot(path=f'{O}/{W}_ret.png')
                c = await pg.evaluate(CLEAR)
                if c: E(f'{W}: Return pill overlaps: {c}')
                await pg.evaluate("__map.pin('atsistage')"); await pg.wait_for_timeout(500); c = await pg.evaluate(CLEAR)
                if c: E(f'{W}: Return pill overlaps (long pinned name): {c}')
                await pg.go_back(); s = await st(); want('Back after exploring returns to the card', s, pan=True, h1=to)
                await pg.go_forward(); s = await st(); want('Forward to exploring', s, pan=False)
                if W >= 700:
                    await pg.keyboard.press('Backspace'); s = await st(); want('Backspace opens the last card', s, pan=True, h1=to)
                else:
                    await pg.click('#ret'); s = await st(); want('pill opens the last card', s, pan=True, h1=to)
                await pg.go_back(); s = await st(); want('Back from the reopened card', s, pan=False)
                # a different card takes over the pill
                await pg.evaluate("location.hash = 'l=fugue'"); s = await st(); want('open Fugue', s, h1='Fugue')
                await pg.evaluate("document.querySelector('#panel .x').click()"); await pg.keyboard.press('Escape'); s = await st(); want('clean Garden after Fugue', s, pan=False, ret='Return to Fugue')
                # the pill's × and Esc put it away without opening the card (Justin, 7 Dec 2026)
                await pg.screenshot(path=f'{O}/{W}_retx.png')
                await pg.click('#retx'); s = await st(); want('× closes the pill', s, pan=False, ret='')
                await pg.keyboard.press('Backspace'); s = await st(); want('Backspace after × opens nothing', s, pan=False, ret='')
                await pg.evaluate("location.hash = 'l=fugue'"); await st(); await pg.evaluate("document.querySelector('#panel .x').click()"); await pg.keyboard.press('Escape'); s = await st(); want('the pill comes back after a card', s, pan=False, ret='Return to Fugue')
                await pg.keyboard.press('Escape'); s = await st(); want('Esc closes the pill', s, pan=False, ret='')
                await pg.go_back(); s = await st(); want('Back still reaches the card after Esc', s, pan=True, h1='Fugue')
                await pg.go_forward(); s = await st(); want('Forward after the pill check', s, pan=False)
                # walking a journey: no pill, and Backspace does nothing
                await pg.evaluate("document.querySelector('.rail button[data-sheet=journeys]').click()"); await pg.wait_for_timeout(300)
                await pg.evaluate("[...document.querySelectorAll('#sheet .jrow > button')].find(x => x.textContent.startsWith('A back test walk')).click()"); s = await st()
                if s['ret']: E(f'{W}: Return pill shows during a walk: {s["ret"]!r}')
                h1 = s['h1']; await pg.keyboard.press('Backspace'); s = await st()
                if s['h1'] != h1: E(f'{W}: Backspace changed the walk: {h1!r} -> {s["h1"]!r}')
                await pg.keyboard.press('Escape'); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(400)
                # Back walks all the way to the first card
                for _ in range(12):
                    s = await pg.evaluate(ST)
                    if s['hash'] in ('', '#'): break
                    await pg.go_back(); await pg.wait_for_timeout(450)
                s = await st(); want('Back to the start', s, pan=False, ret='', cback='')
                if not isinstance(await pg.evaluate("history.state && history.state.gi"), int): E(f'{W}: an entry is not stamped: {await pg.evaluate("JSON.stringify(history.state)")}')
                # a link that names no place (a lens) must not trap Back
                await pg.evaluate("location.hash = 'l=fugue'"); await st(); await pg.evaluate("location.hash = 'lens=w'"); await st()
                for _ in range(3):
                    await pg.go_back(); await pg.wait_for_timeout(450)
                    if 'fugue' not in (await pg.evaluate("location.hash")): break
                else: E(f'{W}: Back is trapped on Fugue after a lens link')
                # a voice whose key has spaces must not stop history
                k = 's:Robert Burns (words), traditional tune'      # one of the 41 voice keys with spaces and punctuation
                if await pg.evaluate(f"(__map.showThread({k!r}), __map.tkey())") != k: E(f'{W}: voice {k!r} did not open')
                else:
                    await pg.evaluate(f"__map.showThread({k!r})"); await st(); n0 = await pg.evaluate("history.length")
                    await pg.evaluate("__map.choose('opera', true)"); s = await st()
                    if not s['hash'].startswith('#l=opera') or await pg.evaluate("history.length") <= n0: E(f'{W}: history stopped after voice {k!r}: {s["hash"]}')
                    await pg.go_back(); s = await st()
                    if not s['hash'].startswith('#v='): E(f'{W}: Back from a card did not return to voice {k!r}: {s["hash"]}')
                # typing a Backspace in a text box must not reopen anything
                await pg.evaluate("location.hash = 'l=fugue'"); await st(); await pg.evaluate("document.querySelector('#panel .x').click()"); await pg.keyboard.press('Escape'); await st()
                await pg.focus('#q'); await pg.keyboard.type('ab'); await pg.keyboard.press('Backspace'); s = await st()
                v = await pg.evaluate("document.getElementById('q').value")
                if v != 'a': E(f'{W}: Backspace in search: value {v!r}')
                if s['pan']: E(f'{W}: Backspace in search reopened a card')
                await pg.evaluate("document.getElementById('q').value=''; document.getElementById('q').blur()")
                # voices and the Nursery are steps too
                await pg.evaluate("location.hash = 'nursery=sonata&stage=5'"); s = await st()
                if not s['nz']: E(f'{W}: Nursery did not open')
                await pg.evaluate("location.hash = 'l=sonataform'"); s = await st(); want('card after Nursery', s, h1='Sonata form', nz=False)
                await pg.go_back(); s = await st()
                if not s['nz']: E(f'{W}: Back did not return to the Nursery: {s}')
                await ctx.close()
            await b.close()
    finally:
        srv.kill()
    print('errors', errs)
asyncio.run(main())
