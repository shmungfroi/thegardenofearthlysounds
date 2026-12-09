# Garden art pass: measurements of the five known overlaps

Measured 9 Dec 2026, read-only, on main 891a87b (release 2026.12.07.2, build 2f51b55). `./build.sh` printed `0 name clashes`; no app code was changed. Headless Chromium via Playwright, the same setup as the suites (`dev/tests/_env.py`, `dev/serve.py`). Phone runs use `is_mobile=True, has_touch=True`.

Reproduce: `python3 dev/tests/reports/spec-art-pass/measure.py` (overlaps 1 and 2), `measure2.py` (overlaps 3, 4, 5 and the sweep), `measure3.py` (sweep only), `sweep.js` (the sweep logic). Raw numbers: `measurements-part1.json`, `measurements-part2.json`, `measurements-sweep.json`. Screenshots in `shots/` (red boxes are drawn by the script to mark the measured boxes).

Source locations: CSS and JS live in `src/template.html` (line numbers below); the shipped `index.html` is generated from it (same code, different line numbers). Label placement lives in `src/build.py`. Encounter code is also in `dev/patches/encounters.py`.

Key geometry used throughout: the garden wall is the dashed vertical line `#encwall .enc-wall` at map x = `ENCX = B[2] - 16 = 1554` (`template.html:838` adds 30 to the right bound, `:1012` sets ENCX). The orchestra spire is the rightmost spire (map x 1413 to 1537), so the wall is 17 map units to its right. The wall is only on screen at Garden level, or when the view is centred on the orchestra spire.

## 1. Orchestra-spire labels run over the right-hand wall when a panel or card is open

Reproduced. At rest nothing crosses the wall: the build places every name beside its own point with no wall term, and all names clear x = 1554 at their base size. The overlap appears when a card opens: `apply()` scales every lit name up by `max(1, 2.3 / view.k)` (`template.html:857-858`), and opening a card squeezes the map (`body.pan #map` is 420px narrower, `template.html:16`; on phones the map is cut to 40dvh, `:368`), so k is small and the scale is large. The enlarged names then reach past the wall. Test: open each of the 30 orchestra-lane lanterns as a card, then list every drawn lantern name whose box crosses the wall x.

| Viewport | State to reproduce | Measurement | Source | Screenshot |
|---|---|---|---|---|
| 1440x900 | `__map.choose('nationalorch', true)` (click the lantern, open its card) | "NATIONALIST ORCHESTRAL MUSIC" box 969 to 1055 px; wall at x = 1004.8; label runs 50.4 px past the wall. The card panel starts at x = 1020 (z-index 6), so the label's right 35 px is cut off behind the panel and its words end under the card text ("NATIONA..."). The sweep also puts it 3.5 px from, and 8.2 x 9.6 px over, the card's body text. | label scale `template.html:857-858`; label placement `src/build.py:83-90` (candidate boxes, no wall term) and `:100-106` (cost); map squeeze `template.html:16`; panel `:88` (`aside`, z-index 6) | `shots/1-orch-label-over-wall-desktop-card-nationalorch.png` |
| 1440x900 | same, every orchestra-lane card (30 cards) | 20 of 30 cards show at least one name over the wall; 13 distinct lanterns involved (amsym, concertjazz, english, harmonie, impressionism, minimalism, nationalorch, neoclassicism, postmin, soundmass, spectral, thirdstream, ultramodern). In 5 cards the wall itself is behind the panel (x > 1020). Worst overshoot 50.4 px (nationalorch). | as above | `measurements-part1.json` key `1.desktop` |
| 390x844 | `choose('nationalorch', true)` | Wall at x = 374.3 (15.7 px inside the right edge). Three names cross it: POST-ROMANTIC SYMPHONY 306 to 377, AUSTRALIAN ORCHESTRAL VOICES 298 to 386, NATIONALIST ORCHESTRAL MUSIC 348 to 435. The last runs 45 px off the right edge of the screen (60 px past the wall). The sweep also finds NATIONALIST and ORCHESTRAL MUSIC overlapping the gate-2 arch by 6.5 x 6.7 px and 6.5 x 0.6 px, POST-ROMANTIC overlapping gate 3 by 6.3 x 5.7 px. | as above; phone map height `template.html:368` | `shots/1-orch-label-over-wall-phone390-card-nationalorch.png` |
| 390x844 | every orchestra-lane card (30 cards) | 26 of 30 cards show at least one name over the wall; 20 distinct lanterns. | as above | `measurements-part1.json` key `1.phone390` |
| 1440x900 | a rail sheet open (Spires, Events) then `goFamily('orch')` | Not reproduced as a label overlap: the view centres on the orchestra spire, the wall sits at x = 1388 behind nothing, and no lantern name is lit, so none crosses it. (The zoom controls do cover the wall here; see 2.) | n/a | `shots/1-orch-spire-view-sheet-families-desktop.png`, `...-events-desktop.png` |

Honest limit: "panel open" reproduces the overlap through the card panel (`#panel`). A left-hand rail sheet (`#sheet`) does not move the map or enlarge labels, so no sheet-only case was found for the right-hand wall.

## 2. Zoom controls sit over the wall when zoomed in

Reproduced at desktop for the orchestra spire, storey and star zoom, and at phone for the orchestra spire zoom. `.ladder` (the zoom box: star key, + and -, Garden/Spire/Storey/Lantern/Voice) is fixed bottom right, z-index 5, above the map. The wall is only on screen at all when the view is on the orchestra spire (the other spires push it off screen to the right: x = 1703 to 3014 px).

| Viewport | State to reproduce | Measurement | Source | Screenshot |
|---|---|---|---|---|
| 1440x900 | Garden level (home) | Not overlapping: wall at x = 1313.9; ladder box 1323 to 1422, 9.4 px to the right of the wall. Gate arches are 122 px from the right edge. | `template.html:71` (`.ladder` right 18px, bottom 16px, z-index 5) | `shots/3-gates-desktop-home.png` |
| 1440x900 | Spire zoom on orchestra: `goFamily('orch')` or click Spire | Wall at x = 1388.3 (k = 3.23). Ladder box spans it: wall is 65.0 px in from the ladder's left edge (56.0 px in from the + / - row). The line runs through the "Garden / Spire / Storey" labels and the + / - buttons. Gate "mehter" is 21 px from the ladder: no intersection recorded here. | `template.html:71-78` | `shots/2-zoom-controls-desktop-spire-orch.png` |
| 1440x900 | Storey zoom, orchestra / Romantic: `goEra('orch','romantic')` | Wall at x = 1370.7 (k = 4.33), 47.4 px in from the ladder's left edge; wall line crosses ladder and the + / - row. | as above | `shots/2-zoom-controls-desktop-storey-orch-romantic.png` |
| 1440x900 | Storey zoom, orchestra / Now: `goEra('orch','contemporary')` | Same wall x = 1370.7. Three gates sit under the ladder: hindustani (18.4 x 18.8 px of hit area under it), novembersteps (18.4 x 20.7), ewe (18.4 x 20.7), so the gates cannot be clicked there and are hidden behind the box. | as above; gates `dev/patches/encounters.py:542-548` | `shots/2-zoom-controls-desktop-storey-orch-now.png` |
| 1440x900 | Star zoom: `showThread('c-tristan-murail')` (composer card opens, k = 6) | The card panel opens, so `body.pan .ladder` moves the ladder to right: 438px (`template.html:72`). Wall is at x = 924, 20.7 px in from the ladder's left edge. Five gates under the ladder (noh 18.4 x 14.8; gagaku, hindustani, novembersteps, ewe each 18.4 x 20.7) and ewe also under the + / - row (18.4 x 16.2). Same for `c-gerard-grisey`. | `template.html:72`; view centring on the star | `shots/2-zoom-controls-desktop-star-c-tristan-murail.png`, `...-c-gerard-grisey.png` |
| 1440x900 | Star zoom: `c-kaija-saariaho` | Not overlapping at the line (k = 0.73, wall at x = 1008): gate "andalus" hit area overlaps the ladder by 2.8 x 20.7 px. | as above | `shots/2-zoom-controls-desktop-star-c-kaija-saariaho.png` |
| 390x844 | Spire zoom on orchestra | Wall at x = 384.6 (k = 2.4); ladder is 296 to 382 (right: 8px, `template.html:371`), so the line is 2.6 px right of the box, not under it. Gate "mehter" hit area overlaps the ladder by 6.6 x 6.4 px and the + / - row by 0.6 x 0.4 px. | `template.html:371` | `shots/2-zoom-controls-phone390-spire-orch.png` |
| 390x844 | Storey zoom (orchestra Romantic / Now) | Not reproduced: the storey view centres on the spire and the wall is off screen at x = 495. | n/a | `shots/2-zoom-controls-phone390-storey-orch-romantic.png` |
| 390x844 | Star zoom | Not reproduced: the card panel hides the ladder on phones (`body.pan .ladder{display:none}`, `template.html:371`), and the wall is at x = 327.6 with nothing over it. | n/a | `shots/2-zoom-controls-phone390-star-c-tristan-murail.png` |

Honest limits: the wall can be panned on screen at other zoom levels (the view is only clamped to the map bounds); I measured the states the app itself navigates to (home, spire, storey, star), not every possible drag position. 360x740 was not run for this item (asked only for 390 and desktop).

## 3. Encounter gates too small on phones

Reproduced. Each gate is a small arch drawn at `scale(m / k)` where `m = clamp(k / 0.6, 0.6, 1.15)` (`encSync`, `template.html:1025`; arch and hit rect `template.html:1021` and `:1024`). At Garden level on a phone k is about 0.27, so m is 0.6, the minimum: the 16 x 18 (single gate) or 18 x 18 (numbered cluster) map-unit hit rect shrinks to about 10 x 11 px. Hit area measured two ways: the hit rect's bounding box, and by probing `elementFromPoint` outward from the gate centre in 1 px steps (the real clickable region). Distance to the edge is `innerWidth` minus the right edge of the arch or hit rect. For reference, WCAG 2.2 asks for 24 px and Apple/Google ask for 44/48 px; the current boxes are below all three.

| Viewport | State to reproduce | Measurement (CSS px) | Source | Screenshot |
|---|---|---|---|---|
| 390x844 | Garden level, load page (k = 0.275, m = 0.6) | Single gate: arch 4.3 x 6.2 visual; hit rect 9.6 x 10.8; probed hit 9 x 11 (andalus, mehter, verbunkos), bali probed 9 x 8. Numbered gates ("2", "5"): arch 6.5 x 6.7; hit rect 10.8 x 10.8; probed 10 x 11. Distance to the right edge: arch 4.2 px (single) and 3.2 px (numbered); hit area 1.6 px and 1.0 px. Vertical spacing between neighbouring gates about 20 px (numbered 2 to 5: 32 px), so hit boxes do not touch each other. | `template.html:1021, 1024, 1025`; wall position `:838, :1012` | `shots/3-gates-phone390-home.png` |
| 390x844 | Spire zoom on orchestra (k = 2.4, m = 1.15) | Arch 8.3 x 12; hit rect 18.4 x 20.7; but the hit rect runs 3.8 px off the right edge (hit right edge at 393.8; arch 1.3 px from the edge), so the probed clickable width is only 14 px (mehter 14 x 16, verbunkos 14 x 21, numbered "2" 15 x 21, arch edge at -0.8 px, hit rect -5.0 px off screen). | as above | `shots/3-gates-phone390-orch-spire.png` |
| 360x740 | Garden level (k = 0.254, m = 0.6) | Same as 390: single gate arch 4.3 x 6.2, hit rect 9.6 x 10.8, probed 9 x 11; numbered 6.5 x 6.7, hit 10.8 x 10.8. Edge distance: arch 5.9 px (single), 4.8 px (numbered); hit area 3.3 px and 2.7 px. Six gates visible (andalus, mehter, verbunkos, clusters "2", "3", "5"). | as above | `shots/3-gates-phone360-home.png` |
| 360x740 | Spire zoom on orchestra | Same sizes as 390 spire zoom (m = 1.15 gives 18.4 x 20.7), also pressed against the right edge. | as above | `shots/3-gates-phone360-orch-spire.png` |
| 1440x900 | Garden level (comparison) | Arch 8.3 x 12 (single), 12.4 x 12.9 (numbered); hit rect 18.4 x 20.7 and 20.7 x 20.7; probed 18 to 19 x 20 to 21; 117 px from the right edge. | as above | `shots/3-gates-desktop-home.png` |

Other: on phones the gate sits 3 to 6 px from the edge at Garden level and the hit rect extends past the screen edge once zoomed, so a thumb tap near the edge is also close to the system edge gesture.

## 4. The "Return to..." pill covers the Chamber and Sacred domes

Reproduced at desktop Garden level only. `#retw` (the pill with its x) is `position:absolute`, `left: calc(50% + (var(--rail) + var(--gut)) / 2)`, `top: calc(var(--top) + 38px)` = 94 px, z-index 6, centred with `translateX(-50%)` (`template.html:82`). The domes (`g.crown`, drawn only at Garden level; they fade out when zoomed in, `template.html:2581` of index.html) start at y of about 85 to 90 at Garden level, so the pill's box (y 94 to 124) sits on the dome tops. Pill shown after opening a card then closing it with Esc (`backUI`, `template.html:1657-1663`). Intersections are against the bounding box of each `g.crown` (a conservative box: the visible dome is smaller than its box, but the screenshot shows the pill over the dome artwork).

| Viewport | State to reproduce | Measurement (pill box vs dome boxes, px) | Source | Screenshot |
|---|---|---|---|---|
| 1440x900 | Garden level; `choose('symphony')`, Esc: pill "Return to Symphony ›" (box 738.6 to 911.4 x 94 to 124) | Overlaps Sacred dome 58.9 x 30 (the dome apex and ornament), Song dome 64.3 x 30, Commons spire tip 33.6 x 3.3. Pill is above the domes (z 6 over the SVG). Chamber and Concerto are not touched with this short name. | `template.html:82` (position), `:1662-1663` (shows pill), `:86` (hide rules) | `shots/4-return-pill-desktop-symphony-home.png` |
| 1440x900 | Garden level, longest card name ("Music for Aboriginal and Torres Strait Islander dance and theatre", pill 582.7 to 1067.3) | Chamber 14.5 x 30, Concerto 60.4 x 3.3, Sacred 172.9 x 30, Song 144.0 x 30, Stage 67.8 x 30, Commons 33.6 x 3.3. | as above | `measurements-part2.json` key `4_5.desktop` |
| 1440x900 | Garden level, longest lantern name ("Aboriginal and Torres Strait Islander performers on the concert and popular stage", pill 533.9 to 1116.1) | Chamber 63.2 x 30, Concerto 60.5 x 3.3, Sacred 172.9 x 30, Song 144.0 x 30, Stage 116.6 x 30, Commons 33.6 x 3.3. So the Chamber and Sacred domes are both covered for any long name; Sacred for every name. | as above | `shots/4-return-pill-desktop-atsistage-home.png` |
| 1440x900 | Spire zoom (each of 7 spires) and storey zoom (sacred / Baroque) with the pill showing | No dome intersection at any of these (crowns off screen or faded); the pill stays at y 94 to 124. | as above | `measurements-part2.json` key `4_5.desktop.rows[].levels` |
| 390x844 and 360x740 | Garden level and all the same zoom levels | Not reproduced: the pill is at y 84 to 114 and the domes are at y of 236 or lower on a phone, no intersection at any level, for all three names. (The pill spans 16 to 374 at 390 and 16 to 344 at 360 for long names.) | `template.html:375` (phone `top`) | `shots/4-return-pill-phone390-symphony-home.png`, `...-phone360-...` |

Note: the pill also appears at the very top of the first Garden view after a card closes, but the screenshot after a card closes shows a slightly different view (k) from the plain home view; the numbers above use `__map.home()` for a stable Garden level. The overlap is the same either way (earlier probe: pill 738.6 to 911.4 x 94 to 124 against Sacred crown box 645 to 800 x 117 to 224).

## 5. The Return pill's tooltip runs off the right edge

Not reproduced, and the tooltip cannot be measured in headless Chromium. The pill's tooltip is the browser's native `title` ("Open the card you were reading (Backspace)" on `#ret`, "Close (Esc)" on `#retx`, `template.html:814`). Native tooltips are drawn by the operating system, outside the page, so no screenshot or DOM box exists for them. The app's own tooltip `#tip` is not shown on hovering the pill (computed display `none` after a 1.5 s hover at all three viewports). On a touch phone there is no hover and so no tooltip at all.

What I could measure instead, which may be what Justin saw: the pill itself runs off the right edge in a narrow desktop window, because `max-width: calc(100vw - 32px)` is applied to a box centred at `50% + (rail + gut) / 2` (the centre is 105 px right of the window centre on desktop), so a wide pill plus the shift overflows. Longest name ("Aboriginal and Torres Strait Islander performers on the concert and popular stage", text 553 px):

| Viewport | State to reproduce | Measurement | Source | Screenshot |
|---|---|---|---|---|
| 1440x900, 1280x800, 1024x768 | longest lantern card then Esc | Pill right edge 1116 / 1036 / 908 px: no overflow (0 px). | `template.html:82` | `shots/5-return-pill-desktop-1024-long-name.png` |
| 800x700 | same | Pill 213.9 to 796.1 px: no overflow, but only 3.9 px from the right edge (the x button 767.9 to 795.1). | as above | `measure4_narrow_pill.py` |
| 761x700 (narrowest desktop layout; below 761 the phone layout applies) | same | Pill 194.4 to 776.6 px: **15.6 px off the right edge**; the x button (748.4 to 775.6) is cut off by 14.6 px (partly off screen). A native tooltip anchored to the x would start near x = 760. | as above | `measure4_narrow_pill.py` |
| 390x844, 360x740 | same | Pill 16 to 374 (and 16 to 344): no overflow; text is truncated with an ellipsis (scrollWidth 553 vs clientWidth 324 at 390; 294 at 360). On phones `--rail` and `--gut` are 0 so the pill is centred. | `template.html:375`, `:83` (`#ret` ellipsis) | `shots/4-return-pill-phone390-atsistage-home.png` |

If Justin's observation was a real native tooltip off the right edge, the most likely window is a half-width desktop browser window; I could not confirm it and cannot give a px figure for the OS tooltip. The pill's own overflow figure above (15.6 px at 761 px wide, shrinking to 0 by about 780 px) is the only measured overflow.

## Sweep: any other pair of labels or controls that intersect or sit closer than 6 px, with a rail panel open

Method (`sweep.js`): every visible text node (its per-line range box), the search input and the visible gate arches, in the viewport, for each of the 11 rail sheets (Search opens the search box, not a sheet; A-Z is not in the phone rail) plus the nationalorch card, at 1440x900 and 390x844. Items hidden under an opaque layer (sheet, card, phone bar) are dropped using `elementFromPoint`; items half hidden are listed as "clipped". Pairs inside the map are skipped (the build guarantees 0 clashes there); text in the same block (list rows) is skipped. Raw lists: `measurements-sweep.json`. Not fixed, only listed. Screenshots: `shots/sweep-*`.

| Viewport | State | Pair (A / B) | Measurement | Screenshot |
|---|---|---|---|---|
| 1440x900 | any sheet open (Spires, Storeys, Voices, Events, Lenses, Styles, Dances, Journeys, Glossary, A-Z, Guide) | Header spire label "KEYBOARD" (`#fams`, box 327 to 394 x 62 to 75) / sheet close button x (334 to 345 x 66 to 91) | intersect 10.8 x 8.5 px; the sheet (z 7) hides the left part of the KEYBOARD label | `shots/sweep-desktop-families.png` |
| 1440x900 | any sheet open | Map spire name "KEYBOARD" (box 349 to 372 x 604 to 718) / sheet right edge (x 364) | clipped: the vertical name is cut by the sheet for 15 of its 23 px; 5.8 px from the Dances sheet's text, 4.5 px from the Guide's text | `shots/sweep-desktop-events.png` |
| 1440x900 | Voices, Events, Styles, Journeys, A-Z, Guide | Footer line `#foot` ("This is a living document...", box 230 to 586 x 866 to 880) / the sheet's last text lines (y 846 to 870) | intersect 1.2 to 14 px high, up to 89 px wide; elsewhere 1.9 px apart (Events). The sheet (z 7) also covers the left 134 px of the footer (clipped). | `shots/sweep-desktop-journeys.png` |
| 1440x900 | card nationalorch | Map names NATIONALIST / ORCHESTRAL MUSIC / card text "meant writing music that..." | 5.9 px, 3.5 px apart and 8.2 x 9.6 px intersect; names are clipped by the panel edge | `shots/sweep-desktop-card-nationalorch.png` |
| 390x844 | card nationalorch | Map name "AUSTRALIAN ORCHESTRAL VOICES" (316 to 368 x 66 to 76) / header label "ORCHESTRA" (326 to 382 x 57 to 68) | intersect 42.3 x 1.3 px; 1.8 px from header label "STAGE" | `shots/sweep-phone390-card-nationalorch.png` |
| 390x844 | card nationalorch | Map names POST-ROMANTIC / SYMPHONY / NATIONALIST / ORCHESTRAL MUSIC / wall gates 3 and 2 | intersect 6.3 x 5.7, 6.5 x 6.7, 6.5 x 0.6 px; SYMPHONY 5.5 px from gate 3 (see overlap 1) | same |
| 390x844 | Voices, Events, Lenses and card nationalorch | Phone bar icons (`.rail`, y 760 to 779) / last text line of the sheet or card (bottom y 756 to 762) | 2.1 to 3.5 px apart or 0.8 to 2.2 px intersect. This is the scrolled sheet's bottom line being cut at the bar's top edge (y 754), i.e. normal scroll clipping, not two separate labels; listed for completeness. | `shots/sweep-phone390-events.png` |
| 390x844 | Spires, Storeys, Styles, Dances, Journeys, Glossary, Guide | none | no pairs found | `shots/sweep-phone390-families.png` |
| 1440x900 | Glossary | none | no pairs found | n/a |

Not covered: pairs inside the card panel or sheet beyond the first screen (scrolled content), the My glossary and journey sheets in states other than just opened, the lens bar, the trail, toasts and the search results list, the minimap, and the Nursery. The sweep only looks at text and gate boxes; icons without text (except the search input) are not boxed.

## What I could not reproduce, in one place

- 1: a label crossing the wall with a rail sheet (not card) open.
- 2: phone storey zoom and phone star zoom (wall is off screen or hidden); 360x740 not run.
- 4: any phone viewport.
- 5: a native tooltip off the right edge (cannot be measured here); only the pill's own 15.6 px overflow at 761 px wide.
