# Self-contained prompt for ChatGPT: Garden art pass, framework v1 (9 Dec 2026)
Paste everything below the line into ChatGPT. Keep in step with framework-v1.md.

---
You are reviewing a plan for my educational website, The Garden of Earthly Sounds (https://shmungfroi.github.io/thegardenofearthlysounds/). It is an interactive map of Western art music history for secondary students. Time rises from the year 800 at the ground to today at the top. Nothing below is built; it is a plan awaiting my approval. Review it critically. Do not rewrite it, and do not draft any wording for me: all prose on the site is mine to write.

CONTEXT
- The page: seven spires and "the commons" stand side by side. Lanterns (forms, genres, styles) sit in the spires at their year, each with a name. A dashed garden wall on the right carries small arch-shaped gates (encounters with other traditions). A zoom "ladder" (+, −, and the levels Garden / Spire / Storey / Lantern / Voice) sits at the bottom right. Cards open in a 420 px panel on the right (on phones, in the lower 60% of the screen). Sheets (Spires, Events, Journeys, Guide and so on) open on the left. After a card is closed, a "Return to <card> ›" pill with an × appears.
- My rule (7 Dec 2026): no label, line or element may overlap, clip or crowd another.
- My decision (9 Dec 2026): name fields must ask contributors to give themselves a made-up name, for student privacy. Students are never named anywhere.
- Standards: accuracy and honest gaps over polish; design that is crafted and does not look AI-generated; black, ivory and gold; Poiret One and Outfit; built mainly for iPad and laptop, usable on a phone.

WHAT WAS MEASURED (headless Chromium; 1440 × 900 laptop, 390 × 844 and 360 × 740 phones; iPad sizes not yet measured)
1. Names over the wall with a card open. Opening a card squeezes the map, so the zoom k drops, and every lit name is enlarged by max(1, 2.3 / k) about its own lantern point with no knowledge of the wall, the card or the screen edge. Laptop: 20 of 30 orchestra cards, worst 50 px past the wall and 35 px under the card. Phone: 26 of 30, worst 60 px past the wall and 45 px off the screen. Names also touch the ORCHESTRA header label and cross two gates.
2. The zoom ladder over the wall. The ladder is fixed bottom right above the map. The wall can only appear in the strip the ladder occupies. Laptop, orchestra spire, storey and star views: the wall runs through the ladder; 3 to 5 gates are under it and cannot be clicked. Phone, orchestra spire: wall 2.6 px from the ladder, one gate partly under it.
3. Gates on phones. Arch 4.3 × 6.2 px; tap area about 10 × 11 px; 1 to 3 px from the right edge; at spire zoom the tap area runs 3.8 px off the screen. Laptop: arch 8.3 × 12 px, tap area 18 × 21 px.
4. The Return pill over the domes. Laptop, Garden level only: the pill (y 94 to 124) sits on the dome tops: Sacred and Song for every name, Chamber and Stage too for long names. Not on phones.
5. The pill's tooltip. It is the browser's own title tooltip, so it cannot be measured or kept in the window. But the pill itself runs 15.6 px off the right edge at a 761 px wide window (its width limit comes from the whole window while its centre is shifted 105 px right).
Sweep extras: S1 an open sheet covers part of the KEYBOARD header label and cuts the KEYBOARD spire name; S2 the footer line runs under the sheet and into its last lines; S3, S4 phone names touching header labels and gates (same cause as 1); S5 a sheet's last line is cut at the phone's bottom bar while scrolling; S6 header labels cut by a phone's screen edges, and names cut by the frame when the map is dragged (seen in screenshots, not measured); S7 a name cut at the left of the map with a card open (seen, not measured).

THE PLAN
Item 0, privacy (first). Three fields ask for a name: Journeys ("Your name (optional; a first name is enough)"), My glossary ("A first name is enough") and the Nursery's send box ("First name and initial, or a pen name"). A journey or glossary name is saved in the browser, packed (not encrypted) into the shared link, shown on screen, put in the copied text and printed on the sheet; the glossary's downloaded file is named after the person. The Nursery name is e-mailed to me only if a box is ticked. The site has no server. Plan: replace all three prompts with my wording (placeholder for now), in a line under the field that stays visible; drop the name from the file name; leave names already saved, since the page cannot tell real from made-up.

One shared mechanism, "the safe box": the part of the map's frame that is really free (minus header band, open sheet, open card, the ladder's column, and on phones the gate lane and bottom bar). Enlarged names stay inside it; the camera fits and centres inside it; the new test asserts against it.

Fix 1. Options: (a) names lean in: an enlarged name that leaves the safe box slides back by the overshoot, then the existing tidy-up hides any name that would touch another [recommended]; (b) the wall and gates fade while a card is open; (c) opening a card frames the lit web more closely.
Fix 2. Options: (a) the camera leaves room so the wall lands clear of the ladder; (b) the ladder gets its own quiet column on the right, about 130 px, mirroring the left gutter, so nothing can ever be under it [recommended on laptop and iPad]; (c) the ladder folds to + and − and the current level. Phones: the + and − pair slides clear of the gates while the wall is in view [recommended], or moves to the bottom left.
Fix 3. A 30 px gate lane on the right on touch screens (the garden draws about 7% narrower on a phone); the arch never smaller than 8.3 × 12 px, its laptop size; the tap area set in screen pixels apart from the drawing. Tap area options: (a) 44 × 44 px, gates closer than 44 px stand as one numbered gate (about 3 marks on a 390 px phone); (b) 44 wide × 24 tall, grouping at 24 px (about 5 marks) [recommended]; (c) tap the wall for a list of encounters. Laptop: tap area to 24 × 24 px.
Fix 4. Options: (a) the pill moves into the top bar after the breadcrumb on laptop and iPad, shortened with "…" when long [recommended]; (b) lower the garden 44 px; (c) a short chip in the left gutter. Phones unchanged.
Fix 5. The pill's overflow goes with 4a. Tooltip: (a) the page's own styled tooltip with the same words [recommended]; (b) no tooltip.
S1. (a) while a sheet is open the garden fits and centres in the space beside it [recommended]; (b) the sheet pushes the map; (c) leave it. S2. (a) the footer rests while a sheet is open, since the Guide carries the same line [recommended]; (b) it moves right of the sheet. S6, names cut by the frame while dragging: (a) accept, test only the views the page goes to itself [recommended]; (b) fade the map's edges; (c) hide partly-cut names.
"Crowding" is proposed as closer than 6 px.

TEST PLAN
All 17 existing suites, plus a new bounding-box suite, overlaptest, at 1440 × 900, 1024 × 768, 761 × 700, 390 × 844, 360 × 740 (and iPad sizes once measured): A1 all 30 orchestra cards and the keyboard lane's cards: no lit name crosses the wall, a gate, the card, a header label or the screen edge. A2 home, every spire, orchestra × every storey, three stars: the ladder touches no wall, gate, footer or mini-map, and every gate on screen can be clicked. A3 gates: tap area at least 44 × 24 px by probing, arch at least 8.3 × 12 px, no two tap areas meet, all on screen. A4 the pill touches no dome, label or breadcrumb. A5 the pill and its × inside the window at 761 to 1440 px. A6 each of 11 sheets: no label or footer partly under the sheet. A7 header labels fully on screen. A8 the name fields no longer say "first name" or "your name", and a typed name is absent from the file name. The new suite is written first and must fail on today's build in the measured places. One full run at the end.

DECISIONS I HAVE TO MAKE
1 my wording for the name ask. 2 ask in a visible line (rec.) or placeholder only. 3 Nursery field included (rec.) or not. 4 saved names: leave (rec.), one-time note, or clear. 5 file name without the name (rec.). 6 crowding = 6 px (rec.), 4 or 8. 7 fix 1: a (rec.), b, c. 8 does a floating control over the map count as an overlap: b own column (rec.), a, c. 9 phone ladder: slide clear (rec.) or bottom left. 10 tap area: 44 × 44, 44 × 24 (rec.), or wall list. 11 arch on phones: 8.3 × 12 (rec.), 10 × 14.5, or unchanged. 12 pill: top bar (rec.), lower garden, gutter chip. 13 tooltip: own (rec.) or none. 14 sheets: garden makes room (rec.), push, leave. 15 footer: rests (rec.) or moves. 16 frame edges: accept (rec.), fade, hide. 17 measure iPad sizes first (rec.). 18 which wording-consistency issues join this pass.

PLEASE CHECK
1. Privacy: any place a name is asked for, stored, shared or printed that the plan misses? Is "leave saved names, ask from now on" defensible in a school setting?
2. Each fix: does the cause follow from the measurements? Would the recommended option clear every measured state? What could it break?
3. The safe box: sound as one mechanism, or a hidden risk (speed, camera jumps, names far from their lanterns)?
4. Touch targets: 44 × 24 px or 44 × 44 px for the gates? Is a 30 px lane enough beside a phone's edge-swipe zone?
5. Decision 8: should a floating control over a draggable map count as an overlap? Is its own column right?
6. Would overlaptest catch each overlap coming back? Any state or screen size missing?
7. Anything else that breaks my rule, especially on an iPad.

REPORT AS
A table: item, PASS / FAIL / QUERY, finding, evidence, suggested change. Then your recommendation on each of decisions 1 to 18 with a one-line reason, and a short verdict. The reply will be saved as REVIEW-1-chatgpt.md.
