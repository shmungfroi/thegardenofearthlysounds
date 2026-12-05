# Independent check: back_steps.py (c284bfe, branch garden-review-1) — 6 Dec 2026
Checker did not build it. Repo untouched (git status clean). Server :8963; Playwright + Chrome; scripts /tmp/cbt/t*.py.

## Verdicts
1. Back/Forward steps (cards, voices, events, Nursery chapters; exploring = one entry; lenses replace; Back from exploring -> card): PASS in normal use.
   card->connection->Back/Fwd; card->voice (from card)->Back->card->Fwd; voice->lantern->Back x3; card->event->Back; close->pin/ep/vp x3->Back->card: all correct.
2. ‹ previous-card link: PASS. <button>, above kicker (after ×), Tab-reachable, Enter steps back. Minor: focus drops to <body> afterwards; name is "‹ Sonata form" (no "Back to" in accessible name; title only). Also appears after a typed/in-page hash change (not only "reached from a card").
3. Return pill + Backspace: FAIL (shows when it shouldn't).
   a) Walking a journey from the Journeys tab in a clean Garden: pill "Return to Italian madrigal ›" stays visible over the walk (walk=true, ret shown; /tmp/cbt/walk_pill.png) and Backspace opens the card mid-walk. Cause: backUI() runs only from syncHash/popstate; walk/openJPanel don't change the hash so the pill is never re-evaluated.
   b) In-session #j= / #task= link: the j=/task= entry is kept as a "place"; Back into it replays the journey/task with the pill shown over the walk/task panel; Back from a card opened in that walk pushes a new entry (Forward lost).
   Backspace in text boxes: PASS (search box tested; keydown guard covers input/textarea/select/contenteditable). Pill Tab-reachable (87th stop), Enter works, name "Return to X ›".
4. Esc: PASS (card -> pin -> Garden unchanged). Deep links at first load (#l #p #v #vp #e #ep #nursery #trail #lens #j #task): PASS (no extra entry, gi 0, Back leaves the site). Share links: unchanged (linkFor uses hashOf). #g= not tested (no pack fixture).
   Behaviour change: an in-session hash change with no place (#lens=w, #trail=...) now closes the open card/voice (goPlace('') -> closePanel/releasePin) instead of just applying the lens/trail as before.
- Voice/event panels: PASS. Nursery open/chapter/Back/Forward: PASS; Esc on overview restores the card as a NEW entry, so Back then re-enters the Nursery (debatable, not a spec breach). Rapid Back/Forward (3 within 20 ms): PASS.
- Journeys/walks: FAIL (3a, 3b). Back from a walk goes to the prior card (OK).
- Rapid clicks: two connections 100 ms apart -> two entries, PASS. Voice then card within 100 ms -> voice entry dropped (showThread/showEvent don't call syncHash; 400 ms interval). Minor.
- Console errors: none in any scenario. TDZ/order: PASS (var for lastHash/PL; only top-level readHash is at the end, line ~2367; walking/jpanel defined before any sync can run).
- Phone 390×844: FAIL. Clean Garden: pill (y 712–742, up to x 45–345) overlaps zoom + button (302–336, 704–738) once the name exceeds ~16 chars (e.g. long voice names; screenshot /tmp/cbt/ph_long.png). Pinned with a long name: the wrapped pinned pill (628–742) sits under the Return pill (646–676) (/tmp/cbt/ph_long_pinned.png). Short names: Return pill touches pinned pill, 0 px gap. Trail: 12 px clear. Desktop: pill partly covers the "living document" footnote (same spot as #hint).
- `//` trap: PASS. node --check on the one inline script of index.html; patch uses /* */.
- nurserytest: FAIL with back_steps; PASS without. Same test file, same base, pre (251665d) errors [] vs post (c284bfe) consistently:
  rest 1440/390 "map #lens=w" and "#trail=..." differ (the behaviour change above), plus listener deep links (#nursery=...&ch=learned / ch=3 / stage=5, 'bad journey id') fail intermittently 1–3 per run, then listener crashes.
  Cause of the deep-link failures (traced by logging pushState/replaceState): the popstate handler for a new-URL fragment nav ("fresh") runs goPlace (~40 ms when closing the Nursery) then replaceState({gi}, '', location.href); when the next fragment navigation is already in flight, that replace lands on the new entry with the old URL ('#'), so a reload opens the clean Garden.
  Adding back_steps to the replay list will NOT work as-is: applied to the base template it patches cleanly but references NZS/nzEnd, which don't exist pre-Nursery (ReferenceError on the first syncHash), and it would not fix the listener race in the build. Suggested: in popstate, for fresh navigations keep the old behaviour (leave it to hashchange -> readHash; no goPlace), and don't pass a URL to replaceState (replaceState({gi}, '')).
- backtest.py itself: errors [] (passes).
- Reload: Back still works, but PL is in memory only, so the pill/‹ link disappear until entries are revisited. Minor.

## Overall: NOT READY
Must fix: pill during walks/task panels (re-run backUI when a walk or journey panel opens/closes, or hide #ret under body.jmode/.walking in CSS); phone pill collision with zoom controls and pinned pill; fresh-navigation popstate path (nurserytest regressions, lens/trail behaviour change, j=/task= entries).

## Note on concurrent changes
While this check ran, someone else committed d264439 (01:22, "never write history inside popstate...; lens and trail links via hash still apply"), and the working tree was edited again at 01:33 (back_steps.py, template, index uncommitted). My verdicts are for c284bfe: nurserytest pre/post ran on `git archive` copies (/tmp/cbt/pre = 251665d, /tmp/cbt/post = c284bfe), and the walk pill, phone overlap and j=/task= failures were re-run on the c284bfe copy and reproduced. d264439 probably fixes the nurserytest/fresh-navigation item. It needs its own check: nurserytest again, and the walk pill and phone layout, which it doesn't seem to touch.

## Re-check aa3dad3 (archive copy /tmp/cbt/aa; index.html identical to repo's)
1. Return pill + Backspace in walk / journey editor / task maker / Nursery: PASS. Pill hidden in all four (also via CSS body.walking/jmode/nzon/pan), Backspace does nothing there, and the pill comes back after closing them.
2. In-session #j= / #task=: PASS. They are no longer places: Back from a walk opened by link goes to the previous card, and Back from a card opened in that walk goes to the clean Garden. Nothing is replayed and no pill shows over the panel.
3. Layout: PASS. The pill is now at the top (phone y 84–114, desktop y 94–124). At 390×844, 320×568, 1440×900 and 1024×768 it touches no control: not the pinned pill, zoom +/−, trail or footnote. Long names truncate with an ellipsis (19–371 at 390; 16–304 at 320; /tmp/cbt/aa_320_long_pinned.png). It covers the top edge of the map only.
4. nurserytest: PASS (`sh dev/run_tests.sh nurserytest` from the archive copy: "1 passed, 0 failed"). In-session #lens=w and #trail= apply without closing the open voice/card: PASS.
Spot-checks: items 1, 2 and 4 pass (voice/event/explore Back/Forward and first-load deep links). The ‹ link now has the name "Back to X". backtest.py: errors []. node --check: OK. No console errors.

NEW FAIL A — Back trap after an in-session link that doesn't name a place (#lens=, #trail=, likely #n= and non-canonical links such as #nursery=nope&l=x):
  SF → #l=fugue → location.hash='lens=w' → Back ×4: the page stays on Fugue every time, gi 4→6→8→10→12, and you can never leave. (/tmp/cbt/t23.py)
  Cause: the link's entry gets no gi stamp, so the next syncHash sees a place change ('' → l=fugue) and PUSHES instead of stamping the entry with replace. Back then reaches the unstamped entry, treats it as a new link, and pushes again.
  Suggested fix: when stamp != null, always replaceState (never push).
NEW FAIL B — history and address stop updating after opening any of the 41 voices whose key has spaces or punctuation (e.g. 's:Robert Burns (words), traditional tune'):
  After that voice, opening two cards and closing one adds no entries, and the address stays on #v=s:Robert%20Burns…; Back jumps straight to the card before the voice. (/tmp/cbt/t21.py)
  Cause: the new guard in syncHash compares location.hash (percent-encoded) with lastHash (raw), so they never match again until a popstate.
  Suggested fix: compare decoded values, or encode the key in hashOf.

## Overall (aa3dad3): NOT READY. The original FAILs are fixed, but A and B are new regressions in history handling.

## Re-check 2 (3bd8f6d; fresh archive /tmp/cbt/r2, its index.html identical to the repo's; port 8963; full suite not run)
- A, Back trap: PASS. SF → Fugue → in-session link, then Back ×4 gives Fugue gi2 → Sonata form gi1 → start gi0 → leaves the site, for all four links: #lens=w, #trail=fugue,canzona,triosonata, #nursery=nope&l=canzona, and #n=m2-wat1 (a real course key, via t26.py; t24's n= variant had an empty value). Lens and trail links still apply without closing the open card (t22).
- B, voice keys with spaces or punctuation: PASS. Tested 's:Robert Burns (words), traditional tune' and 's:Traditional, arr. Thomas Baker'. Each card opened afterwards adds an entry, the address follows, and Back steps card → card → voice → Sonata form; the ‹ link names the voice.
- First-entry stamping: PASS. Loaded with no hash, #l=sonataform and #p=fugue: gi 0 on load; Back to the first entry restores it; reloading on the second entry or the first keeps gi; Forward and Back after reload work; the last Back leaves the site.
- Spot-checks, all PASS:
  - Item 1: voice, event, explore and Nursery Back/Forward.
  - Item 2: ‹ link.
  - Item 3: Return pill and Backspace, including hidden in walk, task maker and Nursery and back after them; #j=/#task= links are not replayed.
  - Item 4: first-load deep links ×11, no extra entry, Back leaves the site.
  - Phone 390 and 320 and desktop 1440: the pill sits at the top and overlaps only the map (long names cut short with an ellipsis).
  - node --check passes. No console errors in any run.
- Not covered by me: the full suite (the builder is running it) and backtest.py (it uses the same port, 8941).

## Overall (3bd8f6d): READY (if the builder's full-suite run passes)
