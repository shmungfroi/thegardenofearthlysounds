# Proposal: Back steps back, and a way back to the last card (6 Dec 2026)
From register row 3.8. Justin, 6 Dec 00:27: "step back, we should also make this explicit as i've found when i click on a carad and then explore it's hard to go back to that card which i think would be useful, assess and feeddbakc for approval".
Status: **awaiting Justin's yes.** Nothing built.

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
