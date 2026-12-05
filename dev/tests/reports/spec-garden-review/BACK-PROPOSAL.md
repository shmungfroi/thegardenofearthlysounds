# Proposal: Back steps back, and a way back to the last card (6 Dec 2026)
From register row 3.8. Justin, 6 Dec 00:27: "step back, we should also make this explicit as i've found when i click on a carad and then explore it's hard to go back to that card which i think would be useful, assess and feeddbakc for approval".
Status: **approved 6 Dec 00:59 ("yes!") and built** in `dev/patches/back_steps.py`; suite `dev/tests/backtest.py` (asserted). Live since 2026.12.06.2 (6 Dec 02:39, "push").

## Now
`syncHash()` (template ~1424) rewrites the address with `history.replaceState` every 400 ms and never adds an entry, so the browser's Back leaves the Garden. Esc steps back one layer (card → pin → Garden). Nothing remembers the card you were reading before you explored.

## Proposed
1. **Back and Forward step through the Garden.** Opening a card, a voice thread, an event or a Nursery chapter adds one history entry (`pushState`); pinning lanterns while exploring is one entry however many you pin (consecutive pins replace each other); lens changes replace. `popstate` replays the entry through the existing `readHash`. Works with the Back button, Alt+←, trackpad swipe and the phone's back gesture.
2. **Visible on the page:**
   - In a card reached from another card (a connection, voice or route): a small "‹ Sonata form" link above the title, back to the card you came from.
   - While exploring after closing a card: a quiet "Return to Sonata form ›" pill in the existing open-card pill place; Backspace does the same. It disappears once you open a different card.
3. Esc keeps its meaning (card → pin → Garden).

Left out: a recent-cards list (another control; Back and the pill cover the need).

## Checks if approved
New behaviour → full independent check; extend `f6test` with asserted Back/Forward and pill states; deep links and shared links unchanged.

## As built (6 Dec 2026)
- A place = a card (`l=`), voice (`v=`), event (`e=`) or Nursery chapter; exploring (`p=`, `vp=`, `ep=`) is one place; lenses, courses, trails, the clean Garden, journey (`j=`), task (`task=`) and shared glossary (`g=`) links are not places. A new place pushes; anything else replaces, except that leaving a card always pushes, so the card is never lost.
- Back/Forward (popstate) clears what is open and replays the place; a link opened by changing the hash behaves exactly as before. History is never written inside popstate or over an address change not yet handled (this caused lost deep links under fast navigation).
- "‹ <previous card>" (accessible name "Back to …") steps Back and returns focus to the card's title. "Return to <card> ›" sits at the top of the map, clear of the pinned pill, zoom and trail; hidden while a card, a journey walk or panel, or the Nursery is open; Backspace does the same, never in a text box.
- Guide: "Your browser's Back button steps back through the cards you opened…".
- Known limits: the list of places is kept in memory, so after a reload Back still works but the ‹ link and pill reappear only for places visited since; a voice or event opened and left within 0.4 s may not get its own step.
- Independent check (Opus agent): first pass NOT READY (pill in walks, phone overlap, hash-link race); all fixed with tests.
