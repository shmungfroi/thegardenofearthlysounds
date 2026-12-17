# Independent check: art pass edges (S6, S5, 15a), 18 Dec 2026

Branch `art-pass-edges` at 018b5b6, against `origin/main`. The checker did not build it and changed nothing but this file.

## Verdict: NOT READY (one Must, in the test file; a one-character fix)

The app change itself is clean: I found no overlap, clip, crowding, broken click or page error in the page at any size. The block is that `dev/tests/artpasstest.py` cannot run at this commit (M1), so the suite the push depends on has not passed with the new checks in it.

## Findings

| id | level | what (numbers, size, how to reproduce) | regression or older |
|---|---|---|---|
| M1 | Must | `artpasstest.py`, `REACH`: the text `'the keyboard spire\'s left edge is '` sits in an ordinary Python `"""` string, so Python drops the backslash and the browser gets `'...spire's left...'`. `pg.evaluate(REACH)` throws `SyntaxError: Unexpected identifier 's'` at the first desktop size (1280), the suite stops there, and no 18 Dec check (EDGES, SHEETEND, FOOTREST) ever runs. Reproduce: `node --check` on the string, or evaluate it in the page (done, both fail). `/tmp/garden-test-logs/artpasstest.log` is stamped 01:39, before the 07:50 commit that added REACH, so the last pass predates it. Fix: `\\'` (or reword without the apostrophe). With that fixed in a private copy, all four new checks pass on the new page at the suite's 13 sizes and fail on the released page, as they should. | New (test only) |
| S1 | Should | EDGES "spire cut" compares with the screen (`a < -.5`), not with the map's left edge. From 761 px up the map starts at x = 210, so a spire cut by up to 210 px passes. Shown: on the released page at 768x1024 the keyboard spire starts at 199.4 against a map edge of 210 (10.6 px cut) and at 820x1180 likewise, and EDGES reports nothing there; it only fires at phone sizes. The fault S6 was written for on an upright iPad is not guarded. Fix: compare with `ox`. | New test gap |
| S2 | Should | Event views are 5 to 7% smaller than released: 'Carolingian chant reform' frames at k 1.398 (was 1.477) at 1440x900, 0.659 (was 0.711) at 390x844, 0.237 (was 0.252) at 768x1024. Cause: the event frame, event line, event links and timeline still read the widened `B[0]` (template lines 1003, 1016, 1017, 1021), which moved 31 to 46 map units left. No overlap came of it, but it is a change outside the spec ("nothing else may change"). Fix: use `BL0` there, or Justin accepts it. Reproduce: Events sheet, first row, read `__map.view.k` on both pages. | Regression (side effect) |
| S3 | Should | No test covers "no name may touch the screen edge or the map's left edge": HDR only fails a name more than 0.5 px off screen, EDGES does not look. A name at 0 px would pass. (Measured in the page: always 2 px or more.) | New test gap |
| S4 | Should | FOOTREST does not check that the footer comes back when the sheet closes, nor `pointer-events`. A `sheeton` class left stuck on the body would pass. (By hand it comes back after Escape, the x, the same rail button, a sheet row that navigates, and sheet-to-sheet; with a pinned lantern it stays hidden until the pin is let go, as specified.) | New test gap |
| C1 | Could | Home view on width-limited screens is 2.3 to 2.9% smaller, the price of showing the spire whole: k 0.2574 to 0.2503 at 390, 0.2085 to 0.2024 at 320, 0.3930 to 0.3838 at 768. Height-limited screens (1280 up) do not change. For Justin to know, given "map width is never sacrificed". | Follows from S6 |
| C2 | Could | The bound is worked out once at load. A desktop window narrowed to phone width keeps the spire whole but with less to spare: 1.1 px at 1440 to 390, 0.7 px at 1920 to 320 (4.0 when loaded at that size). Rotation and phone-to-desktop are fine. The wall-side `WROOM` has the same older habit. | New, minor |
| C3 | Could | The leftmost keyboard lanterns sit left of the old bound (e.g. 'Early keyboard music', x about 137 against 150). Their dot is now on screen (it was off screen before), and because lit names keep the old limit, the name stands about 5 px to the right of its dot instead of centred (320: dot 9, name from 13.6; 390: name from 15.8). As specified; noted in case it reads oddly. | As specified |
| C4 | Could | Test reach: SHEETEND measures only leaf elements (reads 19.0 px where the button's edge is 12.0 px, released 'eras' sheet), and would miss a last line that is bare text after a link; REACH runs at three desktop sizes only; EDGES runs at home only and not at 320; nothing tests sliding after a pan or "sliding loses no name". My own sweep covered these (below). | New test gap |

### What passed (measured)
- **S6 bound.** Keyboard spire's left edge at home, from the screen/map edge: 320: 3.8 px; 360: 3.9; 390: 4.0; 430: 3.9; 759: 4.0; 768: 2.7; 820: 2.9; 1024x768: 3.4; 1280: 135; 1440: 107; 1920: 238 (released: -5.6, -7, 199.4 against 210 at 320, 390, 768). Zoomed in and panned fully right the edge is inside the map at all 10 sizes (4 map units clear, e.g. 31 px at 390, 16 px at 1440 at k 4); a real wheel-and-drag at 1280/1440/1920 ends with `tx` exactly on the limit. Lit names keep the 150 limit (first lit name 1.3 to 3 px right of it, the same offset as released).
- **S6 strip.** In-page sweep: about 39,000 pan and zoom positions over the 10 sizes, 9 to 11 zoom levels each, edge to edge. Every shown name: middle over its own band, 6 px or more from its neighbour, 1.5 px or more inside the screen and both map edges, on top at three points across its width, and never hidden where my own separate centred lay-out would show it. 0 faults. Sliding was in use in 200 to 625 positions per size, a name overhung its band in 470 to 1,330. Clicks and taps on the first and last 2 px of KEYBOARD and ORCHESTRA go to their own spire at all 10 sizes. Released 820x1180 had CONCERTO painted under its neighbour; gone. Search results and the lantern card still sit over the strip; the Return pill and lens bar keep clear of the names.
- **S5.** 11 sheets at 320, 360, 390, 430 (and 759, 280): 23.2 to 32 px under the last element at the end of the scroll (released: 11.2 to 17.6).
- **15a.** Open sheet: footer opacity 0, not clickable, `body.sheeton` set, at every size where the footer shows; sheet stops 8 px above the minimap; 60 ms into the fade the footer and sheet do not overlap. Closed: back to 1.
- **Code.** No `//` comment added. The patch replayed on `origin/main` gives the branch's template byte for byte and is idempotent. No page or console error in any run.

### Older faults seen (not from this batch, not fixed)
- Escape does not close the Voices sheet on the first press (same on the released page), so the footer stays rested until it is closed another way.
- At exactly 760 px wide the CSS uses the phone lay-out but `fitSheet` takes the desktop path: the Voices sheet is squashed to 160 px (650 to 810).
- 768x1024 with a lantern card open: the map shrinks to k 0.09 and every spire name hides.
- On phones a lit name runs over the spire's upright name (e.g. 'Early keyboard music' over KEYBOARD); a hidden name takes its band with it, so spire art shows through the gap in the strip.
- `VERSION` still reads 2026.12.14 (to bump at the push).

## Not checked
- The full suites and `nurserytest` (left to the builder), so the `--base` replay path of the patch was read, not run.
- Real devices, Safari and Firefox; finger pan and pinch (I used the mouse, `fitBox` and a scripted pan); print; reduced motion.
- Sheets holding the user's own content (a filled glossary, a shared glossary link, a journey in progress), several lenses on at once, the trail bar together with an open sheet.
- Sizes between those listed, and the sweep at more than one height of pan.
- The live site and the claude.ai preview.

Scripts and screenshots: `/tmp/check/scripts`, `/tmp/check/shots` (temporary).
