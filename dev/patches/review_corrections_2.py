"""Fixes from the independent check of the approved corrections (CHECK2.md, 29 Nov 2026; run after review_corrections.py).

C-1 (Must): register row A-7 put the 1581 date on the wrong lantern. The Garden's 1581 ballet de cour is `balletcour`
  (Balet comique de la Royne); `comedieballet` is the Baroque court ballet and comédie-ballet (Guédron and Boësset
  c.1610, Lully from 1653). So: restore comedieballet to y 1617 / d "c.1610", and carry out A-7's intent at the link:
  comedieballet -> masque becomes balletcour -> masque (influenced, 1581 -> 1607, A-7's why unchanged).
  Also intermedi -> comedieballet becomes intermedi -> balletcour: its why is about the 1581 Balet comique.
C-7 (Could): the twelve-tone method orders pitch only: "control of every note" -> "ordering of every pitch".
Targeted string edits; idempotent.
"""
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
P = R / 'gx_data.js'; s = P.read_text(encoding='utf-8')
J = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
if 'review_corrections_2:applied' in s:
    print('review_corrections_2.py: already patched')
else:
    def rep(old, new, where=None):
        global s
        a, b = where if where else (0, len(s))
        assert s.count(old, a, b) == 1, ('not unique / missing', old[:100], s.count(old, a, b))
        i = s.index(old, a, b); s = s[:i] + new + s[i + len(old):]
    i = s.index('{"id":"comedieballet",'); span = (i, s.index('{"id":"', i + 5))
    rep('"y":1581', '"y":1617', span); rep('"d":"1581"', '"d":"c.1610"', span)
    rep(J(['comedieballet', 'masque', 'i']), J(['balletcour', 'masque', 'i']))
    rep('"comedieballet>masque":', '"balletcour>masque":')
    rep(J(['intermedi', 'comedieballet', 'i']), J(['intermedi', 'balletcour', 'i']))
    rep('"intermedi>comedieballet":', '"intermedi>balletcour":')
    rep('New complexity’s control of every note goes back', 'New complexity’s ordering of every pitch goes back')
    s = s.rstrip('\n') + '\n/* review_corrections_2:applied 29 Nov 2026 */\n'
    o, _ = json.JSONDecoder().raw_decode(s[s.index('{"DATA"'):])
    keys = {(a, b) for a, b, t in o['DATA']['links']}
    assert len(keys) == len(o['DATA']['links']), 'duplicate link'
    assert all(tuple(k.split('>')) in keys for k in o['ATLAS']['why']), 'why without link'
    P.write_text(s, encoding='utf-8'); print('review_corrections_2.py: patched')
