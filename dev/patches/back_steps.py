"""Back steps back, and a way back to the last card (approved by Justin, 6 Dec 2026 01:00: "yes!").
Proposal: dev/tests/reports/spec-garden-review/BACK-PROPOSAL.md (register row 3.8).

1. History: opening a card, voice thread, event or Nursery chapter adds one browser-history entry (pushState);
   exploring (pinned webs, quiet threads and events) is one entry however many pins; lenses and the clean Garden
   replace. Back / Forward (button, Alt+Left, swipe, phone gesture) replay the entry (popstate -> goPlace).
2. In a card reached from another card: "‹ <previous card>" above the kicker; it steps Back.
3. After closing a card and exploring: a "Return to <card> ›" pill; Backspace does the same. It names the most
   recent card behind you, so it changes once you open a different card.
Esc keeps its meaning (card -> pin -> Garden).
Targeted string edits; idempotent (marker is an HTML comment).
"""
import pathlib
R = pathlib.Path(__file__).resolve().parents[2]
MARK = '<!-- back_steps:applied -->'
P = R / 'src/template.html'; s = P.read_text(encoding='utf-8')
if MARK in s:
    print('back_steps.py: already patched')
else:
    def rep(old, new):
        global s
        assert s.count(old) == 1, ('not unique / missing', old[:100], s.count(old))
        s = s.replace(old, new)
    # 1. history entries
    rep("let lastHash = null;\nfunction syncHash() { const h = hashOf(); if (h === lastHash) return; lastHash = h; try { history.replaceState(null, '', h ? '#' + h : location.pathname + location.search); } catch (err) {} }",
        "var lastHash = null, lastPlace = null, PL = [], curGi = history.state && typeof history.state.gi === 'number' ? history.state.gi : 0, inPop = false, stamp = null;      /* var, not let: choose() may sync before this line has run */\n"
        "function placeOf(h) { const f = (h || '').split('&')[0]; if (!f || /^(lens|n|trail|j|task|g)=/.test(f)) return '';      /* journeys, tasks and shared glossaries are links, not places */ if (/^(p|vp|ep)=/.test(f)) return 'explore';\n"
        "  return f.startsWith('nursery=') ? h.split('&').filter(x => /^(nursery|stage|ch)=/.test(x)).join('&') : f; }\n"
        "function placeName(pl) { const [k, v] = (pl || '').split('='); if (k === 'l' && N[v]) return N[v].t; if (k === 'v' && VOICES[v]) return VOICES[v].name; if (k === 'e' && EVENTS[v]) return EVENTS[v].t; return ''; }\n"
        "function isCard(pl) { return /^(l|v|e)=/.test(pl || ''); }\n"
        "function hnorm(x) { x = (x || '').replace(/^#/, ''); try { return decodeURIComponent(x); } catch (err) { return x; } }      /* the address bar percent-encodes voice keys with spaces */\n"
        "function histI() { return history.state && typeof history.state.gi === 'number' ? history.state.gi : null; }\n"
        "function syncHash() { if (inPop || (lastHash != null && hnorm(location.hash) !== hnorm(lastHash))) return;      /* inside Back/Forward, or the address changed and popstate has not handled it yet: never write over it */\n  const h = hashOf(); if (lastHash != null && hnorm(h) === hnorm(lastHash) && stamp == null) return;      /* the first run always stamps the entry the page loaded into */ const pl = placeOf(h), push = stamp == null && lastHash != null && pl !== lastPlace && (!!pl || isCard(lastPlace));      /* a new place is a step; pins, lenses and the clean Garden replace, but never replace a card */\n"
        "  lastHash = h; lastPlace = pl; let i = curGi; if (push) { i++; PL.length = i; } PL[i] = pl; curGi = i; stamp = null;\n"
        "  try { history[push ? 'pushState' : 'replaceState']({gi: i}, '', h ? '#' + h : location.pathname + location.search); } catch (err) {} backUI(); }")
    rep("addEventListener('hashchange', () => { if (location.hash.replace(/^#/, '') !== lastHash) readHash(location.hash); });",
        "addEventListener('hashchange', () => { if (location.hash.replace(/^#/, '') !== lastHash) readHash(location.hash); });\n"
        "/* ---------- Back steps back (6 Dec 2026) ---------- */\n"
        "function goPlace(h) { const pl = placeOf(h); if (NZS && !pl.startsWith('nursery=')) nzEnd(false); if (walking || jpanel) endJourneyPanel();\n"
        "  if (!pl) { closePanel(); releasePin(); apply(); h = h.split('&').filter(x => /^(lens|n|trail)=/.test(x)).join('&'); } if (h) readHash('#' + h); }      /* lens, course and trail still apply; a journey or task is never replayed */\n"
        "addEventListener('popstate', () => { const raw = location.hash.replace(/^#/, ''), h = hnorm(raw), g = histI(), fresh = g == null;      /* fresh: a link or typed address, not Back/Forward; its entry is stamped by the next syncHash */\n"
        "  const i = fresh ? curGi + 1 : g; if (fresh) { PL.length = i; stamp = i; } curGi = i; lastHash = h; lastPlace = placeOf(h); PL[i] = lastPlace;\n"
        "  inPop = true; try { if (fresh) readHash('#' + raw); else goPlace(raw); } finally { inPop = false; }      /* a link behaves as it always has; only Back/Forward clear what is open */ PL[i] = placeOf(hashOf()); backUI(); });\n"
        "function lastCard() { for (let j = curGi - 1; j >= 0; j--) if (isCard(PL[j]) && placeName(PL[j])) return PL[j]; return null; }\n"
        "function openPlace(pl) { const [k, v] = pl.split('='); if (k === 'l') choose(v, true); else if (k === 'v') showThread(v); else if (k === 'e') showEvent(v); }\n"
        "function backUI() { const pan = document.body.classList.contains('pan'), i = curGi;\n"
        "  panel.querySelectorAll('.cback').forEach(x => x.remove());\n"
        "  if (pan && !NZS && isCard(PL[i]) && i > 0 && isCard(PL[i - 1]) && PL[i - 1] !== PL[i] && placeName(PL[i - 1])) { const b = el('button', 'cback', null, '‹ ' + placeName(PL[i - 1])); b.type = 'button'; b.title = 'Back to the card you came from'; b.setAttribute('aria-label', 'Back to ' + placeName(PL[i - 1])); b.onclick = () => { history.back(); setTimeout(() => { const t = panel.querySelector('h1,h2'); if (t) { t.tabIndex = -1; t.focus(); } }, 350); };\n"
        "    const at = [...panel.children].find(c => !c.classList.contains('cact') && !c.classList.contains('x')); panel.insertBefore(b, at || null); }\n"
        "  const r = $('#ret'), pc = !pan && !NZS && !walking && !jpanel ? lastCard() : null; if (!pc) { r.style.display = 'none'; return; }\n"
        "  r.innerHTML = ''; r.append('Return to '); el('b', '', r, placeName(pc)); r.append(' ›'); r.dataset.pl = pc; r.style.display = 'block'; }\n"
        "function retGo() { const r = $('#ret'); if (r.style.display !== 'block' || !r.dataset.pl || NZS || walking || jpanel || document.body.classList.contains('pan')) return false; openPlace(r.dataset.pl); return true; }\n"
        "$('#ret').onclick = () => retGo();")
    rep("light(id); card(id); addShare(); document.body.classList.add('pan'); measure(); clamp(view); if (frame) frameNet(id, true); else apply(); }",
        "light(id); card(id); addShare(); document.body.classList.add('pan'); measure(); clamp(view); if (frame) frameNet(id, true); else apply(); syncHash(); }")
    # 3. Backspace returns to the last card (text boxes are already excluded above)
    rep("  if (e.key === '/') { e.preventDefault(); $('#q').focus(); return; }",
        "  if (e.key === '/') { e.preventDefault(); $('#q').focus(); return; }\n  if (e.key === 'Backspace' && !e.metaKey && !e.ctrlKey && !e.altKey) { if (retGo()) e.preventDefault(); return; }")
    rep('<div id="hint" role="status"></div>', '<div id="hint" role="status"></div><button id="ret" type="button" style="display:none" title="Open the card you were reading (Backspace)"></button>')
    rep("#hint b{color:var(--goldhi);font-weight:500} #hint:hover{background:#221d13}",
        "#hint b{color:var(--goldhi);font-weight:500} #hint:hover{background:#221d13}\n"
        "#ret{all:unset;box-sizing:border-box;position:absolute;left:calc(50% + (var(--rail) + var(--gut)) / 2);top:calc(var(--top) + 38px);transform:translateX(-50%);z-index:6;cursor:pointer;white-space:nowrap;background:#0b0906e6;border:1px solid #5d5546;border-radius:18px;padding:6px 15px;font-size:13px;color:var(--ivory)}\n"
        "#ret b{color:var(--goldhi);font-weight:500} #ret:hover{border-color:var(--gold);background:#15120b} #ret:focus-visible{outline:2px solid var(--goldhi);outline-offset:2px}\n"
        "body.walking #ret,body.jmode #ret,body.nzon #ret,body.pan #ret{display:none!important}\n"
        "aside .cback{all:unset;cursor:pointer;display:inline-block;margin:0 0 10px;font-size:12.5px;color:var(--goldhi);border-bottom:1px solid #5d5546} aside .cback:hover{border-color:var(--gold)} aside .cback:focus-visible{outline:2px solid var(--goldhi);outline-offset:2px}")
    rep("  #hint .esc{display:block;border:0;margin:3px 0 0;padding:0}",
        "  #hint .esc{display:block;border:0;margin:3px 0 0;padding:0}\n  #ret{top:calc(var(--top) + 34px);max-width:calc(100vw - 32px);overflow:hidden;text-overflow:ellipsis}")
    rep("Esc steps back: card, then pin, then the Garden.'", "Esc steps back: card, then pin, then the Garden. Your browser’s Back button steps back through the cards you opened, and a card you reached from another card shows a ‹ link to it; after exploring, “Return to …” (or Backspace) reopens the last card.'")
    s = s.rstrip('\n') + '\n' + MARK + '\n'
    P.write_text(s, encoding='utf-8'); print('back_steps.py: patched')
