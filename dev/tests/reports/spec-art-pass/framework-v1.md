# Garden art pass: framework v1, for Justin's approval (9 Dec 2026)

```
STEP 1 · Garden art pass · framework v1 · 9 Dec 2026
Read: CLAUDE.md ✓ art-pass handover ✓ measurements.md ✓ (branch art-pass-measure, 1dff3b4) · Gate: framework → approval
Approved by: nothing yet. Rule in force: Justin, 7 Dec; name decision: Justin, 9 Dec
Routing: design Fable · camera and label logic Opus · CSS moves, tests and suite runs Sonnet · independent check a separate Fable agent · unavailable: none known
Open questions touching this step: decisions 1 to 18 below
```

Nothing here is built. No app code, data or prose was changed to write it. Every number comes from `measurements.md` in this folder (main 891a87b, release 2026.12.07.2) unless it says "seen in the shot, not measured". Line numbers are `src/template.html`.

## Aim

Make the Garden obey one rule everywhere it can be tested: **no label, line or element may overlap, clip or crowd another** (Justin, 7 Dec). Fix the five known overlaps and the extras the sweep found, close the name-field privacy gap first, and leave behind a test that fails if an overlap comes back.

## Scope

In:
- Item 0, the name fields (privacy). First.
- Overlaps 1 to 5 and sweep extras S1 to S7: layout, camera and control placement only.
- A new regression suite, `overlaptest`.
- Placeholders where Justin's wording is needed, marked `[JUSTIN TO WORD]`.

Out:
- **No prose rewording.** All prose is Justin's. Claude marks the place and waits.
- No content changes (cards, works, dates, links, data files), no new features, no palette or type changes. Garden black, ivory and gold, Poiret One and Outfit stay as they are.
- The consistency list (C1 to C10 below) is listed for decisions only. Nothing on it is fixed unless Justin picks it.
- No sound, no change to what any control does. Controls may move; their behaviour stays.

## What "overlap, clip or crowd" means in the tests (proposed)

- **Overlap:** two boxes intersect.
- **Clip:** a label or control is partly hidden by another layer or by the screen edge.
- **Crowd:** two separate labels or controls sit closer than **6 px** (the distance the sweep used). Decision 6.
- Checked in the states the Garden itself goes to (home, spire, storey, lantern card, star, each sheet, gate open, Return pill showing). A map you can drag will always be cut by its own frame somewhere; that case is decision 16, not silently exempted.

## One mechanism behind most of the fixes: the safe box

Most of the overlaps have one cause. The map is drawn as if it had the whole window, and then cards, sheets, the ladder, the wall and the header are laid over or beside it without the map being told.

Proposed: one function, `safeBox()`, returns the part of the map's frame that is really free: the frame minus the header band, the open sheet, the open card, the ladder's column and, on phones, the gate lane and the bottom bar. Three things read it:
1. **Enlarged names** (overlap 1, S3, S4, S7) stay inside it.
2. **The camera** (overlaps 2 and 3, S1) centres and fits inside it.
3. **`overlaptest`** asserts against it.

The Nursery already gathers these same rectangles for its own layout (`:2400`, `:2435`), so this reuses a pattern that is live and tested and adds no new idea to the code. See `mockups/mock-1-safe-box-desktop.png` and `mock-1-safe-box-phone.png`.

---

## Item 0 (first): names and student privacy

**Decision given (Justin, 9 Dec):** "for names, ask contributors to assign themselves a name for privacy". So every name prompt asks for a made-up name, not a real one.

### Where the Garden asks for a name today (three places, not two)

| # | Where | Words on screen now | Line |
|---|---|---|---|
| N1 | Journeys: journey editor | placeholder "Your name (optional; a first name is enough)"; screen-reader label "Your name" | `:1767` |
| N2 | My glossary | label "Your name (optional)"; placeholder "A first name is enough" | `:2045` (source `dev/patches/myglossary/mg.js:123`) |
| N3 | The Nursery: "Send it to the Garden" | label "Your chosen name"; placeholder "First name and initial, or a pen name"; tick box "I agree to this name being shown with my finding" | `:2315` to `:2317` (source `dev/patches/nursery/nz.js:198`) |

N3 was not on the handover list. It already says "chosen name", but its placeholder still invites a first name and initial, so it conflicts with the 9 Dec decision in the same way. Decision 3.

### Where a typed name lands

| Name | Kept in this browser | In the shared link | On screen | In copied text | On the printed sheet | Elsewhere |
|---|---|---|---|---|---|---|
| N1 journey | `garden.journeys` (`:1705`) | yes: `#j=` link, field `b` (`:1739`, `:1742`) | walk header "by …" (`:1797`); under every quoted note (`:1803`); journeys list (`:1859`) | yes, first line (`:1869`) | yes, under the title (`:1911`) | the sheet's own link line repeats the `#j=` link (`:1913`) |
| N2 glossary | `garden.glossary` (`:1926`, `:1934`) | yes: `#g=` link, field `b` (`:2066`, `:2067`) | shared view heading, in capitals (`:2105`) | yes, first line (`:2072`) | yes: title and the "own words" line (`:2080`, `:2088`) | **downloaded file name** starts with the name (`:2096`) |
| N3 Nursery | `garden.nursery` (`:2124`, `:2316`) | no link | the field only | no | no | e-mail body to shmungfroi@gmail.com, only if the box is ticked (`:2333`); later shown in the Garden with the finding once approved |

Facts that matter:
- A shared link is not private. The name is packed (compressed, base64) into the link itself (`:1731`), not encrypted. Anyone who has the link can read the name.
- The Garden has no server. No `fetch`, beacon or upload was found in `src/template.html`. Names live only in the contributor's own browser, in links they have sent, in sheets they have printed or saved, and in e-mails sent to Justin.

### Could copies already carry real first names? Yes.

1. **Browsers:** anyone who typed a real first name since these features went live still has it saved, and it will go into the next link or sheet they make.
2. **Links already sent** (messages, e-mail, a learning platform): the name is inside the link. It cannot be recalled or changed from here.
3. **Printed or saved sheets and downloaded glossary files** (file name included).
4. **Nursery e-mails** already in Justin's inbox, which also show the sender's own e-mail address. That is outside the page's control.
5. **The repo:** no student name found. The one name in the tests (`dev/tests/myglossarytest.py:140`) is a made-up test value. `nursery_data.js` was searched for contributor credits; none found.

Not traced: whether a journey opened from someone else's link can be saved into the opener's own list with the sender's name attached. The builder checks this and reports.

### Proposed change

1. Replace the three prompts with Justin's wording. Placeholder only until he supplies it: **`[JUSTIN TO WORD]`**. Starting point he may keep or change: "Choose a name for yourself. Please don't use your real name."
2. Put the ask where it stays visible. A placeholder vanishes at the first keystroke, so the ask goes in a short line under the field, in the existing small-print style (`jr-small`), and the placeholder becomes a short cue or is left empty. Decision 2.
3. Screen-reader labels follow the same wording (`:1767` "Your name").
4. Drop the name from the downloaded glossary file name (`:2096`). Decision 5.
5. Names already stored: leave them (the page cannot tell a real name from a made-up one) and let the new line do the asking. Decision 4.
6. New test: no on-screen string in these three places contains "first name" or "your name" after the change, and the link, text, sheet and file-name paths carry exactly what was typed and nothing more.

What it could disturb: `myglossarytest`, `jtest` and `nurserytest` read these fields; any test that matches the old placeholder text needs its expected string updated in the same commit. The Nursery tick-box sentence is prose and stays unless Justin rewords it.

---

## Fix 1. Names run over the right-hand wall when a card is open

**Cause.** When a card opens the map is squeezed (420 px narrower on a laptop, `:16`; cut to 40% of the height on a phone, `:368`), so the zoom `k` drops. Every lit name is then enlarged by `max(1, 2.3 / k)` about its own lantern point (`:857` to `:858`) so it stays readable. Nothing tells it where the wall, the card or the screen edge is. Measured: laptop 20 of 30 orchestra cards, worst 50.4 px past the wall and 35 px under the card; phone 26 of 30, worst 60 px past the wall and 45 px off the screen. The same happens on the left: "…ONAL DANCE FOR PIANO" is cut by the frame in `shots/1-orch-label-over-wall-desktop-card-nationalorch.png` (seen in the shot, not measured; S7).

| Option | What changes | Trade-off |
|---|---|---|
| **a. Names lean in (recommended)** | After a name is enlarged, if its box leaves the safe box it slides back in by exactly the overshoot (left, right or down from the header). The existing tidy-up (`declutter`, `:865`) then runs on the new positions, so a name that would touch another is hidden until there is room, as it is today. | Names keep their size and the wall and gates stay in view. A name may sit up to about 60 px from its lantern point on a phone; the chosen lantern's own name is placed first so it always shows. |
| b. The wall steps back | The wall and gates fade out while a lantern card is open; names are held only at the screen and card edges. | Simplest. But the gates vanish exactly when a student is reading about a style an encounter shaped, and names still crowd the card edge. |
| c. Closer framing | Opening a card frames the lit web, not the whole Garden, so `k` is larger and names are barely enlarged. | Cleanest picture, but it changes an approved behaviour (the whole Garden stays in view beside a card) and touches the most tests. |

Recommended: **a**. It also clears S3 (a name touching the ORCHESTRA and STAGE header labels on a phone), S4 (names over gates 2 and 3) and the laptop case where a name sits 3.5 px from the card's text.

What it could disturb: `declutter` may hide one or two more names in the orchestra lane than today when a card is open (to be counted in the build report, per card); `nurserytest` (the Nursery lights names too, and its replay list must include this patch); `cardtest`, `clicktest`, `pintest`.

## Fix 2. The zoom ladder sits over the wall

**Cause.** The ladder is fixed to the bottom right corner above the map (`:71`; with a card open `:72`; phone `:371`). The wall can only ever appear within 16 map units of the map's right bound (`:838`, `:1012`), and the camera may not go past that bound (`clamp`, `:847`), so whenever the wall is on screen while zoomed in it is in the strip the ladder occupies. Measured: laptop spire, storey and star views of the orchestra (the wall runs through the ladder 21 to 65 px in from its left edge; three to five gates are under it and cannot be clicked); phone spire view (2.6 px from the box, one gate 6.6 × 6.4 px under it).

A wider point Justin should rule on: the ladder floats over the map everywhere, not only at the wall. When zoomed in it can sit over lantern names in any spire, and with a card open it covers the foot of the orchestra spire (seen in the shots, not measured). The footer line does the same (it has its own dark backing when zoomed). Decision 8 asks whether a floating control over the map counts as an overlap. The answer chooses between a and b.

| Option | What changes | Trade-off |
|---|---|---|
| a. The camera steps aside | Views of the orchestra spire, its storeys and stars leave room on the right, so the wall and gates land clear of the ladder. The pan limit is widened by the same amount so the wall can always be brought clear. | Smallest change. But the ladder still floats over the map, and a drag can still put the wall or a name under it. Passes the test only for the views the Garden goes to itself. |
| **b. The ladder gets its own column (recommended for laptop and iPad)** | The map's frame ends where the ladder begins: a quiet dark column on the right, the width of the ladder plus its margin (about 130 px), mirroring the gutter on the left that already holds the storey names and the mini-map. The wall becomes the visible right edge of the garden beside it. | Nothing can ever be under the ladder, at any zoom or drag. At 1440 × 900 it costs nothing at Garden level (the garden is fitted by height and has about 95 px spare on each side). In narrower windows (about 1024 px) the garden draws a little smaller. |
| c. The ladder folds away | Only + and − and the current level show; the other levels open on hover or tap. | Smaller, but it is still over the wall on the orchestra spire, so it does not meet the rule on its own. |

Recommended: **b** on laptop and iPad landscape. See `mockups/mock-2-ladder-column-desktop.png`.

**Phones** cannot spare a column (the + and − pair is 86 px of 390). Two options (decision 9):
- **p1 (recommended):** the pair slides left, clear of the gate lane, while the wall is on screen, and sits where it does now the rest of the time.
- p2: the pair moves to the bottom left for good. It then has to share that corner with the trail strip (`:376`), which needs its own check.

What it could disturb: every test that clicks the ladder or reads the map's width (`f2test` to `f6test`, `clicktest`, `starkey`, `nowtest`); the card-open position rule (`:72`); the footer's width rule (`:292`); the mini-map's view rectangle; `nurserytest`.

## Fix 3. Gates are too small on phones

**Cause.** A gate is drawn at `m / k` where `m` is held between 0.6 and 1.15 (`:1025`). On a phone at Garden level `k` is about 0.27, so `m` is at its floor: the arch is 4.3 × 6.2 px and the tap area about 10 × 11 px (`:1021`, `:1024`). The wall stands 16 map units inside the map's bound, which is 4 px from the edge of a phone, so the tap area ends 1 to 3 px from the screen edge, and at spire zoom it runs 3.8 px off the screen. ChatGPT's partial R008 reply makes the same point: legibility and touch targets first.

Proposed, in three parts:

1. **A gate lane on phones.** The fit and the pan limit leave 30 px on the right on touch screens (`COARSE()`, `:839`), so the wall stands 30 px in from the edge at every zoom. The garden draws about 7% narrower on a phone to pay for it.
2. **The arch at a size that reads.** On touch screens the floor for `m` rises so the arch is never under 8.3 × 12 px, the size it already has on a laptop at Garden level. One shape, one size, both devices. Decision 11.
3. **The tap area set in screen pixels, apart from the drawing.** The invisible tap box no longer shrinks with the arch.

| Option | Tap area | Trade-off |
|---|---|---|
| a. 44 × 44 px | Apple's and WCAG 2.2's (2.5.5) full size. Gates closer than 44 px stand as one numbered gate. | Biggest targets. On a 390 px phone the 14 gates show as about 3 marks, so most gates need one or two "come closer" taps first. |
| **b. 44 wide × 24 px tall (recommended)** | Full 44 px across, where the lane has room; 24 px tall, WCAG 2.2's minimum (2.5.8). Gates closer than 24 px stand as one numbered gate. | About 5 marks on a 390 px phone, close to today's 7, each about ten times today’s tap area. The tight direction meets the minimum, not the ideal. |
| c. Tap the wall for a list | The whole wall is one 44 px wide target on phones and opens a list of the encounters by year. | Never a missed tap, but it adds a new piece of interface and repeats what Events already lists. |

Recommended: **b**. Why 44 and 24: 44 px is the size a thumb hits reliably; 24 px is the published floor below which neighbouring targets get mis-tapped; the wall is tall and thin, so width is cheap and height is dear. See `mockups/mock-3-gates-phone.png`.

Laptop: the mouse tap area is 18.4 × 20.7 px today. Proposed Should: lift it to 24 × 24 px with the arch unchanged.

What it could disturb: the tap box reaches 22 px inward, over the right edge of the orchestra spire; lanterns are drawn above the wall (`:1017`) so a lantern still wins a tap on itself, and the test must prove it. Gate grouping (`sep`, `:1025`) changes on phones, so `encountertest`'s grouping checks need phone values. The numbered-gate "come closer" flight (`encNear`) aims at the wall and must now aim inside the safe box. The 30 px lane sits beside the phone's edge-swipe zone; the builder tries it on a real phone and says so in the report.

## Fix 4. The Return pill covers the domes

**Cause.** The pill is pinned 38 px under the top bar, centred on the map (`:82`), at y 94 to 124. At Garden level on a laptop the domes begin at about y 85 to 90, so it sits on them: Sacred and Song for every name, Chamber and Stage as well for long names. Not reproduced on phones (the domes are lower there) or at any zoomed level.

| Option | What changes | Trade-off |
|---|---|---|
| **a. Into the top bar (recommended)** | On laptop and iPad the pill sits in the top bar straight after the breadcrumb, where "where am I" already lives. It can never touch the map. A long name is shortened with "…" exactly as it is on phones today (`:83`). | The right home for a way back, and it also removes the overflow in fix 5. The bar gets busier while the pill shows; the pill only shows when no card is open, when the breadcrumb is at its shortest. |
| b. Lower the garden | The Garden-level fit leaves 44 px at the top so the domes begin under the pill. | Nothing moves, but the whole garden draws about 5% smaller all the time to make room for something that is usually not there. |
| c. A chip in the left gutter | A short chip above the storey names. | Out of the way, but only about 134 px wide, so nearly every name is cut short, and storey names pass through that spot when zoomed. |

Recommended: **a**; phones keep today's place, which measured clean. See `mockups/mock-4-return-pill-header.png`.

What it could disturb: `backtest` (it finds the pill and may check where it is); Backspace and Esc handling is untouched; the breadcrumb's own shortening (`:51`); the search box at narrow widths (test at 1024 and 761 px); the hide rules for walks, journeys and the Nursery (`:86`) carry over unchanged.

## Fix 5. The pill's tooltip, and the pill at narrow widths

**What was found.** The tooltip is the browser's own (`title`, `:814`), drawn by the operating system outside the page, so it cannot be measured or kept inside the window by the page. What could be measured: the pill itself runs **15.6 px off the right edge** at a 761 px wide window, cutting its × by 14.6 px, because its width limit is taken from the whole window while its centre is shifted 105 px right (`:82`).

Proposed:
1. The overflow goes away with fix 4a (the pill takes the space the bar has). If Justin picks 4b or 4c instead, the width limit is corrected to the map's width, not the window's.
2. Tooltip (decision 13):
   - **a (recommended):** show the same words in the Garden's own tooltip (`#tip`), which is styled like the rest of the page, can be kept inside the window and can be tested. The words do not change.
   - b: no tooltip; the pill's text and its screen-reader label already say what it does. The keyboard hints (Backspace, Esc) would then need a home in the Guide, which is Justin's prose.

What it could disturb: `backtest`; screen-reader output (the `title` is removed, `aria-label` kept, so nothing is read twice).

## Sweep extras

| # | Finding | Cause | Proposed | Options |
|---|---|---|---|---|
| S1 | Laptop, any sheet open: the sheet's × sits on the KEYBOARD header label (10.8 × 8.5 px) and the sheet cuts the upright KEYBOARD spire name (15 of 23 px). | The sheet is laid over the left 154 px of the map (`:100`) and the map is not told. | **a (recommended): the garden makes room.** While a sheet is open the camera fits and centres in the safe box to its right. At 1440 px the garden slides right into space it already has. b: the sheet pushes the map the way a card does (two squeezes to maintain). c: leave it as a deliberate overlay. | decision 14 |
| S2 | Laptop, six sheets: the footer line runs into the sheet's last lines (up to 14 px) and its left 134 px is hidden. | The footer is pinned to the map's bottom left (`:292`), under the sheet. | **a (recommended): the footer rests while a sheet is open** (the Guide sheet carries the same line, `:1583`). b: it starts to the right of the sheet when there is room. | decision 15 |
| S3 | Phone, card open: AUSTRALIAN ORCHESTRAL VOICES touches the ORCHESTRA header label (42.3 × 1.3 px) and is 1.8 px from STAGE. | Fix 1's cause, upward. | Covered by fix 1a (the safe box starts 6 px under the header labels). | none |
| S4 | Phone, card open: names cross gates 2 and 3 (up to 6.5 × 6.7 px). | Fix 1's cause. | Covered by fix 1a (the safe box ends 6 px left of the gate lane). | none |
| S5 | Phone: a sheet's last line is cut at the bottom bar while scrolling. | Ordinary scrolling. | Not an overlap between two things. Proposed Could: enough padding that the last line clears the bar when scrolled to the end. | none |
| S6 | Phone, home: the KEYBOARD and ORCHESTRA header labels are cut by the screen edges. Laptop, zoomed: "(VERDI)" is cut by the gutter. Seen in the shots, not measured. | Labels follow the map past the frame. | Header labels: measure first, then hold them inside the screen. Names cut by the frame while panning: decision 16. | decision 16 |
| S7 | Laptop, card open: "…ONAL DANCE FOR PIANO" is cut at the left of the map. Seen in the shot, not measured. | Fix 1's cause, on the left. | Covered by fix 1a. | none |

Decision 16, names cut by the frame when the map is dragged: **a (recommended)** accept it as the nature of a map and test only the views the Garden goes to; b fade the map's edges over about 24 px so nothing is cut hard (elegant, but a mask over a large drawing may be slow on older laptops and has to be timed first); c hide any name that is partly outside the frame.

---

## Consistency issues from the prose inventory (list only: decide with Justin, don't fix unasked)

| # | Issue |
|---|---|
| C1 | "Hear this first" (lantern cards), "Hear it first" (encounters), "Hear it in" (dances). |
| C2 | ✦ means both the composer star and the Nursery's "What I learned"; ★ means a core work. |
| C3 | Five names for the composer view: Voices, Voice, "Voice · composer window", "Composer windows", "composer windows". |
| C4 | The Guide says lanterns are "forms, genres and styles"; cards have five kinds (Genre, Style, Form, Region, Convention). |
| C5 | The tab title ends "· 2D map". |
| C6 | Straight and curly quotes: `nursery_data.js` is all straight; `gx_data.js` has about 98 stray straight apostrophes. |
| C7 | The "living document" footer is written in three places (`:819`, `:1583`, and the printed sheets `:1913`, `:2093`), worded differently on the printed sheets. |
| C8 | "Follow X through all 2 lanterns": plural with small counts. |
| C9 | Only 14 of the 24 dances have challenges. |
| C10 | The Voices heading says 838 composers; `GX.PEOPLE` has 796 ids. |

C5, C6, C8 and C10 are mechanical once decided. C1 to C4, C7 and C9 are wording or content and wait for Justin's words.

---

## Decisions needed (answer as "1 …, 2a, 3a …")

Item 0, names
1. Your wording for the name ask: `[JUSTIN TO WORD]`. Starting point: "Choose a name for yourself. Please don't use your real name." One wording for all three places, or one each?
2. Where the ask sits: **a** a line under the field that stays visible (recommended) · b in the placeholder only.
3. The Nursery field ("First name and initial, or a pen name"): **a** same rule, your new wording (recommended) · b leave it.
4. Names already saved in people's browsers: **a** leave them, the new line asks (recommended) · b show a one-time note beside a field that already holds a name · c clear saved names once (cannot be undone, and it would also clear made-up ones).
5. Downloaded glossary file name: **a** drop the name from it (recommended) · b keep.

The rule
6. "Crowding" means closer than: **a** 6 px (recommended) · b 4 px · c 8 px.

Overlaps
7. Fix 1, names over the wall: **a** names lean in (recommended) · b the wall steps back · c closer framing.
8. Fix 2, the ladder, and the rule behind it. Does a control floating over the map count as an overlap? **b** yes, give the ladder its own column on laptop and iPad (recommended) · a no, the camera steps aside · c fold the ladder away.
9. Fix 2 on phones: **p1** the + and − pair slides clear of the gates while the wall is in view (recommended) · p2 move it to the bottom left for good.
10. Fix 3, gate tap area on phones: a 44 × 44 px · **b** 44 × 24 px (recommended) · c tap the wall for a list.
11. Fix 3, arch size on phones: **a** 8.3 × 12 px, as on a laptop (recommended) · b larger, 10 × 14.5 px · c leave the drawing, enlarge only the tap area.
12. Fix 4, the Return pill: **a** into the top bar (recommended) · b lower the garden · c a chip in the left gutter.
13. Fix 5, tooltip: **a** the Garden's own tooltip, same words (recommended) · b no tooltip.

Sweep extras
14. S1, sheets over the map: **a** the garden makes room (recommended) · b the sheet pushes the map · c leave as an overlay.
15. S2, the footer under sheets: **a** it rests while a sheet is open (recommended) · b it moves right of the sheet.
16. Names cut by the frame while dragging: **a** accept (recommended) · b fade the edges · c hide partly-cut names.

Scope
17. iPad sizes (1180 × 820 and 820 × 1180) were not measured. Measure them before the build and add any findings to the register for your approval: **a** yes (recommended) · b laptop and phone only.
18. Consistency list C1 to C10: which, if any, join this pass? (Recommended: C5, C6, C8 and C10 once you give the answer for each; the rest wait for your wording.)

---

## Correction register (for approval after the decisions; nothing is fixed before then)

Rules: **R1** no overlap, clip or crowd (Justin, 7 Dec). **R2** student privacy: no real student names (standing rule; Justin, 9 Dec). **R3** touch targets: WCAG 2.2 2.5.8 (24 px minimum), 2.5.5 and Apple (44 px). **R4** all prose is Justin's.

| id | Finding (evidence) | Rule | Proposed change | Impact | Regression test | M/S/C | Status |
|---|---|---|---|---|---|---|---|
| P0-1 | Journey name field asks for a first name (`:1767`); the name goes into the `#j=` link, walk header, notes, list, copied text and printed sheet (`:1739` to `:1911`). | R2 | New ask, `[JUSTIN TO WORD]`, in a line that stays visible; screen-reader label to match. | Privacy; three strings. | `jtest` plus a new name-path check. | Must | Confirmed |
| P0-2 | My glossary name field: "A first name is enough" (`:2045`); name in the `#g=` link, text, sheet, shared heading (`:2066` to `:2105`). | R2 | As P0-1. | Privacy. | `myglossarytest` plus name-path check. | Must | Confirmed |
| P0-3 | Nursery field invites "First name and initial" (`:2315`); name e-mailed and later shown with the finding (`:2333`). | R2 | As P0-1, if decision 3a. | Privacy. | `nurserytest` plus name-path check. | Must | Confirmed; in scope only by decision 3 |
| P0-4 | Downloaded glossary file is named after the person (`:2096`). | R2 | File name without the name (decision 5). | Privacy; one line. | name-path check. | Should | Confirmed |
| P0-5 | Whether a shared journey can be saved by its reader with the sender's name is not traced. | R2 | Builder traces and reports; no change proposed yet. | Unknown. | none yet. | Should | Drafted |
| F1-1 | Laptop, card open: 20 of 30 orchestra cards put a name over the wall; worst 50.4 px, 35 px under the card (`:857`, `:16`). | R1 | Safe box; names lean in (7a). | Camera and label code; `declutter`. | `overlaptest` A1. | Must | Confirmed |
| F1-2 | Phone 390, card open: 26 of 30; worst 60 px past the wall, 45 px off screen (`:368`). | R1 | As F1-1. | As F1-1. | `overlaptest` A1. | Must | Confirmed |
| F2-1 | Laptop: the ladder covers the wall at orchestra spire, storey and star views (wall 21 to 65 px inside it); 3 to 5 gates under it cannot be clicked (`:71`, `:72`). | R1 | The ladder's own column (8b). | Map frame width; camera. | `overlaptest` A2. | Must | Confirmed |
| F2-2 | Phone 390, orchestra spire: wall 2.6 px from the ladder; gate "mehter" 6.6 × 6.4 px under it (`:371`). | R1 | The pair slides clear of the gate lane (9 p1). | Phone ladder position. | `overlaptest` A2. | Must | Confirmed |
| F2-3 | The ladder and the footer float over lantern names when zoomed (seen in shots, not measured). | R1 | Settled by decision 8; measure first. | As F2-1. | `overlaptest` A2. | Should | Drafted |
| F3-1 | Phone 390 and 360, Garden level: arch 4.3 × 6.2 px; tap area about 10 × 11 px (`:1021`, `:1024`, `:1025`). | R1, R3 | Arch floor 8.3 × 12 px; tap area 44 × 24 px in screen pixels (10b, 11a). | Gate drawing and grouping on phones. | `overlaptest` A3; `encountertest`. | Must | Confirmed |
| F3-2 | Phone: tap area 1 to 3 px from the edge at Garden level; 3.8 px off screen at spire zoom (`:838`, `:1012`). | R1, R3 | 30 px gate lane in the fit and pan limit on touch screens. | Garden about 7% narrower on phones. | `overlaptest` A3. | Must | Confirmed |
| F3-3 | Laptop mouse tap area 18.4 × 20.7 px. | R3 | 24 × 24 px, arch unchanged. | Small. | `overlaptest` A3. | Should | Confirmed |
| F4-1 | Laptop, Garden level: the Return pill covers the Sacred and Song domes for every name (58.9 × 30 and 64.3 × 30 px), and Chamber and Stage for long names (`:82`). | R1 | Pill into the top bar (12a). | Top bar layout; `backtest`. | `overlaptest` A4. | Must | Confirmed |
| F5-1 | The pill runs 15.6 px off the right edge at a 761 px window; × cut by 14.6 px (`:82`). | R1 | Gone with F4-1; else width limit from the map. | One rule. | `overlaptest` A5. | Must | Confirmed |
| F5-2 | The pill's tooltip is the browser's own (`:814`); it cannot be kept in the window or tested. Justin saw it run off the right edge; not reproduced. | R1 | The Garden's own tooltip, same words (13a). | Two attributes; one hover rule. | `overlaptest` A5. | Should | Contested: not reproducible in a test browser; the fix is by design, not by measurement |
| S1 | Laptop, any sheet: × over the KEYBOARD header label (10.8 × 8.5 px); spire name cut 15 of 23 px (`:100`). | R1 | The garden makes room (14a). | Camera, at Garden level with a sheet open. | `overlaptest` A6. | Should | Confirmed |
| S2 | Laptop, six sheets: footer meets the sheet's text (up to 14 px) and is hidden for 134 px (`:292`). | R1 | The footer rests while a sheet is open (15a). | One rule. | `overlaptest` A6. | Should | Confirmed |
| S3 | Phone, card open: a name touches the ORCHESTRA header label (42.3 × 1.3 px), 1.8 px from STAGE. | R1 | Covered by F1-1. | none extra. | `overlaptest` A1. | Must | Confirmed |
| S4 | Phone, card open: names over gates 2 and 3 (up to 6.5 × 6.7 px). | R1 | Covered by F1-1. | none extra. | `overlaptest` A1. | Must | Confirmed |
| S5 | Phone: a sheet's last line is cut at the bottom bar while scrolling. | R1 (arguably) | Padding so the last line clears at the end of the scroll. | Small. | `overlaptest` A6 (scrolled to end). | Could | Contested: ordinary scroll clipping, not two things overlapping |
| S6 | Phone, home: KEYBOARD and ORCHESTRA header labels cut by the screen edges; laptop zoomed: a name cut by the gutter (seen in shots, not measured). | R1 | Measure; hold header labels inside the screen; names by decision 16. | Header label row. | `overlaptest` A7. | Should | Drafted |
| S7 | Laptop, card open: a name cut at the left of the map (seen in shot, not measured). | R1 | Covered by F1-1. | none extra. | `overlaptest` A1. | Must | Drafted |
| G1 | iPad sizes not measured; the Garden is built mainly for iPad and laptop. | R1 | Measure 1180 × 820 and 820 × 1180 before the build (decision 17). | May add rows. | `overlaptest`, all groups. | Must | Drafted |

---

## Build route (after approval; gates in order)

1. Justin's answers, recorded in this folder (`DECISIONS.md`) with the date and his words. Framework v2 only if an answer changes the design.
2. iPad measurements (if 17a) and the unmeasured items (F2-3, S6, S7, P0-5); register updated; register approved.
3. Item 0 first, on its own commit, as soon as the wording arrives. It does not wait for the visual work.
4. `overlaptest` written **before** the fixes and run once to show it fails on today's build in the measured places (the proof that the test sees what Justin sees).
5. Build on a side branch as one idempotent patch, `dev/patches/art_pass.py`, added to `nurserytest`'s replay list. Order: safe box → fix 1 → fix 3 lane and gates → fix 2 → fix 4 and 5 → S1, S2, S6. Push at each.
6. Builder self-check against this file, item by item, with before and after shots of every measured state.
7. One independent check by a Fable agent that built none of it, given only this spec, the decisions and the output. It also judges the look: crafted, calm, not AI-looking; no new colours, shadows or ornaments.
8. One full suite run. Preview for Justin. Nothing goes to main without his "push".
9. Release (VERSION, release branch, live check, preview), then docs: DECISIONS, HANDOFF, Register P02, REVIEWS.md.

## Test plan

**Existing suites:** all 17 (`sh dev/run_tests.sh`). While building, only the ones a step touches: `encountertest` (gates, wall), `backtest` (Return pill), `cardtest`, `clicktest`, `pintest` (names, cards), `f2test` to `f6test`, `starkey`, `nowtest` (zoom, ladder, camera), `jtest`, `myglossarytest`, `nurserytest` (name fields; Nursery replay), `searchtest`, `resettest`. `./build.sh` must still print `0 name clashes`.

**New suite, `dev/tests/overlaptest.py` (the 18th):** a bounding-box test over the measured states, built from `sweep.js` and `measure*.py` in this folder. Viewports: 1440 × 900, 1024 × 768, 761 × 700, 390 × 844, 360 × 740, plus 1180 × 820 and 820 × 1180 if 17a. It prints `errors []` like the others.

| Group | States | Assertions |
|---|---|---|
| A1 names | each of the 30 orchestra-lane lantern cards open, and the leftmost (keyboard) lane's cards | no lit name's box crosses the wall, a gate, the card, a header label or the screen edge; every lit name is inside the safe box; none is within 6 px of the card's text or a header label; the chosen lantern's own name is showing |
| A2 ladder | home; `goFamily` for every spire; `goEra` orchestra × every storey; `showThread` for three stars; each with and without a card | the ladder's box does not intersect the wall line, any gate's tap area, the footer or the mini-map; every gate on screen can be reached (`elementFromPoint` at its centre returns the gate) |
| A3 gates | home and orchestra spire, at each phone size and at laptop | on touch screens every gate's tap area is at least 44 × 24 px by `elementFromPoint` probing; arch at least 8.3 × 12 px; no two tap areas intersect; every tap area fully on screen and at least 6 px from the edge; a tap on an orchestra lantern nearest the wall still opens the lantern |
| A4 pill | Garden level and every spire, with a short name and the two longest names | the pill intersects no dome, spire tip, header label or breadcrumb button; the × is fully on screen |
| A5 pill width | the longest name at 1440, 1280, 1024, 800 and 761 px | pill and × fully inside the window with at least 6 px to spare; hovering shows the Garden's tooltip inside the window, and no `title` attribute remains on either button |
| A6 sheets | each of the 11 sheets open at Garden level | no header label, spire name or footer is partly under the sheet; the footer does not intersect the sheet's text; on phones the last line clears the bar when scrolled to the end |
| A7 edges | home at each size | every header label is fully on screen |
| A8 names and privacy | the three name fields | the on-screen strings in those places do not contain "first name" or "your name"; a typed name reaches the link, text and sheet unchanged and is absent from the download file name |

**Runs:** the new suite alone while building. **One full run of all 18 at the end only**, on the final commit, with pass counts and the commit hash in the report. A second full run only if the independent check leads to code changes.

## What this framework rests on, and its gaps

- Written by one Fable agent from the measurements of an earlier agent. Nothing was built and no suite was run for it. Self-check only; no independent check yet.
- Only the template lines the measurements cite were read, plus the name-field paths and the camera's `clamp` and `declutter`. Fix proposals have not been prototyped, so pixel outcomes (how many names `declutter` hides, how much the garden narrows at 1024 px) are estimates until step 5.
- The mock-ups in `mockups/` are sketches drawn over the screenshots by `mockups.py`. They are not renders of working code. The red boxes in them are the measuring script's marks.
- ChatGPT's R008 reply was seen only as a one-line summary (legibility and touch targets first; gates about 4 × 6 px). Its full overlap list should be merged into the register when it lands.
- Not measured: iPad sizes; the ladder and footer over lantern names when zoomed; header labels at the phone's edges; states the sweep left out (scrolled sheets, lens bar, trail, toasts, search results, mini-map, the Nursery).

📏 Size: L — about 60–90 main steps, 2 full suite runs, 1 independent Fable check (~150–200k). Larger than the handover's estimate because fixes 1, 2 and 3 and S1 share one camera change (the safe box), which touches the zoom tests.
