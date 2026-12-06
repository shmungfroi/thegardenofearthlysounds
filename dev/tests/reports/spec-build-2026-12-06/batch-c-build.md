# Batch C, test assertions: build report

Branch `batch-c-tests` (pushed), from main 0218cf2. Test code only: `git diff --stat 0218cf2 HEAD` lists 11 suites plus one new helper, `dev/tests/_check.py`. No visitor-facing file changed (index.html, card.js, gx_data.js, nursery_data.js, src/ and dev/patches/ are untouched). Approved 6 Dec 2026 ("approve all", whole-Garden review 1, rows 8.5 and K3).

## How the checks work
- `_check.py` has two helpers. `want(errs, tag, state, key=expected…)` adds one line per wrong field. `check(errs, tag, cond, detail)` adds a line when a condition is false. Small matchers go with them: `has`, `starts`, `ends`, `gt`, `ge`, `ne`, `nonempty`. Every failure lands in the suite's existing `errs` list, so `run_tests.sh` needs no change.
- Each suite still prints its states (now as JSON) and runs the same steps. Expected values are what 0218cf2 actually does. I learnt them from a baseline run (logs in /tmp/bc-base) and from reading the code.
- Where a value depends on content, the check compares it with what the page itself shows: the card title against the button, row or link clicked; chip counts against the lens sheet; the far-end lantern against the tip.

## Per suite: assertions added (call sites; most check several fields)
- **f2test (27)**: `/` focuses search. Symphony card (level, crumbs, no rings). Beethoven thread (level 4, crumbs, a ring for every lit lantern). Thread lantern opens the lantern clicked. Window chip opens that composer. **Esc** closes the thread card and keeps the thread. Glanville-Hicks search (results, thread, crumbs). Women filter narrows the Voices list, and a pick opens that composer. Crumb "Garden" gives the **clean Garden** (level 0, no thread, panel or lit lanterns). Spire rung. New: **arrow keys** (Right/Left move between families and come back; Up/Up/Down move between storeys), and `/ + - [ ]` plus arrows typed in the search box stay in the box (text and focus kept, map unmoved).
- **f3test (16)**: Styles sheet rows. First style card (a sun, a spot and a list entry for every place). Sun tip ("<style> reached …", "click to open the nearest lantern"). Sun click opens a lantern. Fugue band and Sonata form (a ribbon knot for every place). Reach link opens a lantern. Impressionism suns. **Esc** closes the card and the reach stays.
- **f4test (18)**: Event marks shown, none overlapping. Time marker reads `c.NNNN`. Petrucci hover label. Event cards (level 3, crumbs "Garden > Events > title", a link for every lit lantern) from a mark click, a card link, the sheet and search. Event to lantern. **Esc** closes the event card and keeps the event pinned. Crumb "Garden" gives the clean Garden.
- **f5test (23)**: The four lens toggles, and the course groups in the menu. Each lens: lantern count = ring count = the count on the sheet = the chip. Two lenses together. All off (no chips, not lensed). NSW elective. MWAT1 route (a numbered stop for each lantern; the list numbered 1..N; "stop 2 of 11", "stop 3 of 11"; the card matches the row). **Esc** closes the open sheet first, then the card, and the route stays. Chip × turns it off. A lens with a card open. `home()` keeps the lens.
- **f6test (30)**: **Every deep link**: `#l=` with `&lens=`, `#p=`, `#v=`, `#vp=`, `#e=`, `#ep=`, `#n=`, `#lens=w,a`, `#trail=`, `#j=` (a journey packed in the page's own format) and `#task=`. Also a bad `#j=` (message, nothing opens) and a bad `#l=…&lens=zz` (ignored, trail untouched). Card ＋ Trail. Card **Share** copies exactly `…#l=fugue&lens=w`, and trail Share copies exactly `…#trail=…`. Keep the shared trail as yours. Keyboard `] ]` trace ("2 of N: Opera …"), **Enter** travels, **Enter** opens the card. Phone: tap pins, tap again opens, close goes back to the pin, hold-and-trace picks up the far lantern, pinch zooms in (k at least 1.5x), every rail button is on screen, Guide opens. `#nursery=` is not here; nurserytest already asserts it.
- **cardtest (12)**: Four cards (Sonata form, the Aboriginal and Torres Strait Islander composers card, the commons, Generative). Each has the seven core sections in order (Listen, Composer windows, Learning music, Answer like an analyst, Learning about music, Connections, Sources), its own extra sections ("Where this form runs", "How the design adapts", "Where the band runs", "Where this style reached") and no others. Works, Listen links, 3 questions, elements and glossary words are present, with no notices. Element card, glossary definition, question hint and NSW box (with rows) open. A connection opens the card it names. **Esc** closes the card.
- **clicktest (19)**: Opera card. Line hover tip. Clicking a line with the card open opens the far card (the one named in the tip). Cantata card. Walk from card ("stop 6 of 11", MWAT1 chip). Next stop ("stop 7 of 11"). Leave the route. Route search. Thread chip (8 stops, 7 segments). Segment tip "Route step 3 → 4 … to stop 4: X", and a segment click pins X. Event line tip, and a click opens that lantern.
- **nowtest (5)**: One Now-storey **star** per composer writing in a contemporary lantern (178 = 178). Star names hidden at the Garden and shown close up. Star tip (kicker, name, work, lantern, "click to follow their thread"). A star click pins the thread (pill, lit lanterns, no card). Footer.
- **pintest (17)**: Click pins (pill with "Pinned · Esc to release"). Tracing to a line's end picks up the far lantern. A click on the line travels. A second click opens the card. **Esc** goes back to the pin, and **Esc** again releases it. **Shift** held keeps the web, release lets go; a Shift tap pins, a second tap releases. Shift-click collects without pinning. Star click pins the composer thread, and a second click opens the card. The trail is kept across a reload. Search Enter opens the card directly.
- **resettest (10)**: Before the reset: trail, pin and one saved journey; the button names what it clears. After "Start a new journey" (**reset**): the trail is empty, the pin released (no lit lanterns: the clean Garden), the strip hidden, the saved journey kept, the button disabled, and a toast with Undo. Undo restores the trail (in memory and localStorage). The strip's ↺ Clear works, with Undo.
- **starkey (5)**: The **star key** is hidden at the Garden and shown in the Now storey with its text. Hovering a star lights exactly that composer's lanterns. Moving off clears them. Clicking the key opens the Voices sheet ("VOICES · N COMPOSERS", rows listed).

## Test-harness fixes (the old prints hid these)
- **pintest**: the star steps clicked the first star in STAR order. After the earlier steps that star was off screen (y = -357), so "star click" and "star again" did nothing, and the printed states showed it (tkey null). The suite now goes to the Now storey and clicks a star that is on screen and on top.
- **clicktest**: the "hover a link" point on Opera's first line was under the label "FLORENTINE", so the tip was empty and the click pinned Florentine intermedi instead of testing a line. The suite now picks the first line whose midpoint is on top (PICK).
- **f6test**: `#panel .share` matched the "＋ Trail" button, not Share, so the "clipboard:" line was always empty. Both buttons are now clicked and checked.
- **f5test**: the "Escape" step had the lenses sheet still open, so Esc closed the sheet, not the card (correct behaviour). Both steps are now asserted.
- **f2test / starkey**: if `/` or the star key breaks, the suite now carries on and fails by assertion. Before, it crashed on a 30-second timeout.

## Runtime (old → new, same machine)
f2 17.1 → 20 s; f3 12.0 → 11.9; f4 15.5 → 15.4; f5 17.5 → 18.4; f6 21.9 → 29.1 (nine more deep links); cardtest 17.3 → 17.3; clicktest 15.3 → 15.3; nowtest 9.7 → 9.6; pintest 18.1 → 19.5; resettest 7.1 → 7.7; starkey 7.6 → 7.5. The full run was 10m03s on b3c056a.

## Mutations: each suite fails (scratch copy /home/claude/bcmut, never committed; runner /home/claude/bcscratch/mutate.py)
| Suite | Mutation | Result | First error |
|---|---|---|---|
| f2test | delete the `/` key handler | FAIL | `/ key: search box not focused` |
| f3test | sun tip "reached" → "touched" | FAIL | `sun hover: tip names the style and the place it reached` |
| f4test | Escape key handler disabled (`'Escape'` → `'Esc_'`) | FAIL | `Escape closes the event card, the event stays pinned: panel = True` |
| f5test | Escape no longer closes an open sheet first | FAIL | `Escape closes the open sheet first: sheet = True` |
| f6test | deep-link prefix `#vp=` → `#vq=` | FAIL | `#vp=c-tan-dun: tkey = None` |
| cardtest | Sources section dropped from cards (card.js) | FAIL | `core sections present, in order` |
| clicktest | clicking a line with a card open pins instead of opening | FAIL | `opens the card at its far end: pan = False` |
| nowtest | a star click opens the card instead of pinning the thread | FAIL | `star click pins the composer thread` |
| pintest | Shift no longer pins the hovered web | FAIL | `Shift held keeps the hovered web: spot = None` |
| resettest | reset no longer releases the pin | FAIL | `reset releases the pin: the clean Garden: ['canzona', 6]` |
| starkey | star key threshold 2.4 → 240 (never shows) | FAIL | `star key shown in the Now storey` |
All 11 fail through an assertion (exit 0, a non-empty errors line). None fails by a crash.

## Final commit and suite
- Final commit: 484e710 on `batch-c-tests`.
- Summary line: SEE BELOW (filled in when the run ends).

## Suspected defects
- None in the app. Every odd printed state traced back to the test harness (listed above) or to correct behaviour.
- Observation, not asserted, not a defect claim: while you walk a shared journey opened from `#j=`, the trail strip shows the journey's stops headed "Your trail". Justin may want "A shared journey" there, as a shared trail gets "A shared trail".
- Tooling: `dev/resume.sh` does not recognise a git worktree, where `.git` is a file. Run from /home/claude/gbatchc, it fetched and built the other clone at /home/claude/thegardenofearthlysounds instead. No tracked files changed there. I built the worktree with `./build.sh` (0 name clashes). A one-word fix (`-e` for `-d`) could go in a later batch.
- Correction to the register (K3): jtest only catches page errors. Its journey and task steps print without asserting. This batch did not change jtest (it was not one of the 11). f6test now asserts `#j=` and `#task=` links. jtest's own steps (save, share, keep a copy, begin task) still only print. Suggested for a follow-up.

## Spec check, item by item
- Turn printed states into assertions in all 11 suites: **done**, 11/11.
- Deep links `#l= #p= #v= #vp= #e= #ep= #lens= #n= #trail= #j= #task=`: **done in f6test**. `#nursery=`: covered by nurserytest's existing assertions, not duplicated. Gap: `#g=` (shared glossary) is not in the list and not added. The `#j=`/`#task=` links use the compressed ('1') format only, not the uncompressed ('0') fallback.
- Pin and open: **done** (pintest, f6 phone, f4 events, nowtest/pintest stars).
- Keyboard: Esc **done** (f2, f3, f4, f5, pintest, cardtest). Arrow keys **done** (f2). `/` **done** (f2). `] [` and Enter **done** (f6). Shift **done** (pintest). Keys in a text box **done** for the search box (f2). Backspace for Return and "never inside text boxes" are already asserted in backtest (lines 56, 67, 92–97), so they were not duplicated. Gap: `+`/`-` zoom keys and keys in the journey/Nursery text boxes are not asserted here (nurserytest covers the Nursery keys).
- Reset restores the clean Garden: **done** (resettest: trail, pin, lit lanterns, strip, Undo; f2/f4: crumb back to the Garden).
- Now-storey stars and the star key: **done** (nowtest, starkey, pintest).
- Card sections present: **done** (cardtest, four cards, exact section sets).
- Assert live behaviour, don't invent: expected values come from 0218cf2 runs and the code. Content-dependent values are checked against the page's own labels where possible.
- Don't fix the app or encode bugs: no app file changed. No app bug found.
- Runtime about the same: yes, except f6 (+7 s for nine new deep links) and f2 (+3 s for arrow and text-box keys).
- Port rule: suites ran one at a time. The timing and mutation runs never overlapped the full runs.
- Full suite 16/16 on the final commit: see the summary line.
- Mutations bite: **done**, 11/11 (table above).
