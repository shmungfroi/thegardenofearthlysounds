# Decisions for the build of 6 Dec 2026
Justin, 6 Dec 11:06: "All rec". Every draft is approved as recommended. Where a draft offered options with no recommendation, the choice below is the more conservative one, and it is named so Justin can overrule it. Justin, 12:03: "continue".

## Data (gx_data.js; targeted string edits only)
- **C-1:** fugue works[4] title → "Fugue in G minor, BWV 578, 'Little'"; date → c.1703–07; performers named in the note; the same change in any REACH or example text. BWV 846 not added (an option with no recommendation).
- **C-2:** Messiah. Replace the recording with the complete Academy of Ancient Music / VOCES8 concert (lFjQ77ol2DI), with a note giving the Hallelujah time stamp, after a play-check confirms it is complete. If it fails the check, use the Royal Melbourne Philharmonic (UJgdmDQAhRQ).
- **C-3:** Marini. Keep PHsxWDwb0iU (the right work) and add a provenance note (Musica Antiqua Köln).
- **C-4:** Iberia. Keep the complete Book 1 (Arrau, New York 1947, Columbia) with a provenance note, and fix the third title (Fête-Dieu à Séville).
- **C-5:** Dutilleux and Takemitsu stay in pwsym, each with a "Not a symphony: it is here because …" purpose note. No move.
- **C-6:** excerpt notes for Kurtág, Partch, Spohr, Scelsi and Chen Yi, as drafted. Facts not verified today (performer first names, Partch's Exordium being instruments alone) are left out rather than asserted.
- **C-7:** "Javanese gamelan" (imppiano.deep and why["imppiano>globalfusion"]) → "the gamelan he heard at the Exposition universelle of 1889, played by Sundanese musicians from West Java".
- **C-8:** impressionism y 1894 → 1898, d "c.1898" (Ravel's Shéhérazade overture, 1898, beside Debussy's Nocturnes). Recheck the link years after the change.
- **C-9:** motet → tudor stays "influenced".
- **C-10:** the seven Know It Cold replacement notes, as drafted. Unverified first names are left out.
- **L-1:** atsistage#6 → https://www.nfsa.gov.au/collection/curated/we-have-survived-no-fixed-address, after a browser check that the audio plays; otherwise keep the link out and put the source in the note.
- **L-2:** keep the CPDL link.
- **L-3:** concertonow#3 score → AMC workversion 15093.
- **L-4:** relabel the five store-page notes ("Recording available to buy or stream from …").
- **L-5:** ausmodern#0 → Liza Lim's own SoundCloud, after a browser check; otherwise keep the AMC page with its store note.
- **S-4:** add the 15 confirmed IMSLP scores.
- **S-5:** Viadana main page (partbooks); Castello (partbooks); Aleotti score, with the card's composer shown as "Raffaella Aleotti (possibly the same person as Vittoria Aleotti)".
- **S-6:** remove the Toch score link; note "Score in copyright in Australia until 2035."
- **R-1:** add the 55 high- and medium-confidence recordings, with excerpt labels. **R-2:** leave out the 4 low-confidence ones. **R-3:** leave out the 3 hand-check rows (no recommendation was given).
- **P-1:** glossary "Baroque pitch", as drafted (source: Haynes 2002); checked before it goes in.
- **T-5:** glossary "supernature", as drafted.
- **D-1:** the 14 checked dance challenge lines, as worded in dance-check.md; Minuet data row: upbeat corrected. **D-2:** find verified recordings for the 7 example works missing from their lanterns. **D-3:** Tango and Seguidilla held. **D-4:** a Bolero challenge drafted, then score-checked (Ravel d. 1937, so public domain in Australia).

## Interface and words (src/template.html, Nursery files)
- **T-1 A:** new Guide first line. **T-2:** the thresholds section at the foot of the Guide. **T-3 A:** Nursery banner. **T-4:** the Commons first sentence. **T-6:** "the commons" stays lower case. **T-7:** not done (no recommendation; search already finds the entry). **T-8:** "supranatura" left out.
- **N-1, N-2, N-3:** Nursery polish.
- **G-1:** share toast as two sentences. **G-2:** keep the footer and update the spec copy. **G-3:** phone bar at 320 px; rail on 1280×720. **G-4:** a stray "%" in a link no longer crashes the page.
- **S-1:** phone star key, a small "★ key" button by the zoom controls.

## Tests
- Batch C test assertions built (branch batch-c-tests, 484e710); full suite 16/16 PASS on it (logs 11:05–11:15).

## Not today (Justin's approval stands; these follow the checking standard)
- Encounters (E-1, E-2 approved): framework v3 and the research register with sources first; the gate, lens and strong-evidence cards build next. Cards touching living traditions wait for a specialist Justin names.
- Now storey (F-1 approved; F-2, F-3, F-4 recommended): cards written and checked next.
- S-2 younger Australians: a researched list of 8–12 for approval.
- S-3 art pass: still unclear; asked again.

## Browser checks before the build (Claude, 6 Dec 12:10, built-in browser)
- **C-2:** the AAM/VOCES8 concert (lFjQ77ol2DI) is 95 min and abridged: its own chapter list skips movements. It fails the "complete" check. **Use the Royal Melbourne Philharmonic instead** (UJgdmDQAhRQ): 156 min, playability OK, official channel "Royal Melbourne Philharmonic Official". Described as "A complete performance … Melbourne Town Hall, December 2021": Andrew Wailes, conductor; Jacqueline Porter, Dimity Shepherd, Richard Butler, Christopher Hillier. No Hallelujah time stamp is given, so the note says only "the 'Hallelujah' chorus ends Part 2".
- **L-1:** the proposed NFSA page returns 404, and an NFSA site search finds nothing. **Remove the dead link.** The note gives the source: "The 1981 recording, from the soundtrack of the film Wrong Side of the Road, is held by the National Film and Sound Archive; no public link is available at present." The card then shows its normal "No reliable recording yet" with a search.
- **L-5:** confirmed: https://soundcloud.com/lizalimcomposer/garden-of-earthly-desire-1988, the composer's own account, "ELISION Ensemble conducted by Sandro Gorli", streams free. Use it.

## Rail panels (Justin, 6 Dec 13:47: "proposalas approved and lenses should stay open when clicking around, but include a close x")
- Every rail panel has a Close × at its top right (the glossary term pages' ×). Map click or tap closes an open panel; a drag doesn't. Lenses stays open on map clicks. Esc, the rail toggle and choosing an item are unchanged.
- Built: dev/patches/build_2026_12_06_panels.py. The Nursery jump button moved left so it clears the ×.
- Self-check (paneltest-scratch.py, 1440×900 and 390×844, every panel): × present and closes, drag keeps the panel, map click closes it (Lenses keeps it), no page errors. A–Z is desktop only.

## After the independent check (READY, no Musts; CHECK-build-2026-12-06.md)
- Corrections to this file: S-4 is **16** scores (Justin was shown 16 names). R-1 is **52** added (55 less the 3 R-3 hand-check rows).
- Should 1: six recordings labelled from their watch pages (lengths and descriptions read in the built-in browser): dev/patches/build_2026_12_06_labels.py.
- Should 2: nurserytest deep links now load fresh (`about:blank` first); the earlier failure was the test racing the page's 400 ms address tick, not the Garden.
- Should 4: the phone star key shows only when the stars are big enough to see (the desktop rule, zoom ≥ 2.4), and closes on zooming out: dev/patches/build_2026_12_06_fixes.py.
- Open with Justin: ✦ vs ★ on the phone key; the full stop after the e-mail address.
- Should 5 (regression tests for the new items) and Should 6 (VERSION 2026.12.06.3 and the release branch at the push) remain.

## Encounters: specialist review (Justin, 6 Dec 14:08)
"don't wait for a specialist for encounters but this is a delicate area and users should be told explicitly"
- Encounter cards publish without waiting for a specialist. Every encounter card, the Encounters lens and the Guide carry an explicit, plain notice: these cards were written from published sources by the Garden, not yet reviewed by musicians or specialists from the tradition; corrections and objections go to the e-mail address, and an objection hides the card until it is reviewed (protocol 7). The notice wording goes to Justin with the preview.
- Justin, 14:11: "i need to re-write the encounters disclaimer. don't push til i approve". The notice above is a placeholder until Justin's wording arrives. No push to main until he approves.

## 7 Dec 2026
- 01:21 Justin approved his Encounters disclaimer (tidied, keeping the hiding sentence). Released as **2026.12.07** (main 71ee2ba, branch release-2026.12.07); 17/17 suites PASS on 71ee2ba; verified live by no-store hash and the card text.
- 01:23 Justin: "Don't let labels or any artefacts run over in any way that reduces the elegance of the design. This is part of the larger art pass which will include a review of all prosaic elements for my own wording." **Standing rule for the art pass:** no label, line or element may overlap, clip or crowd another. All prose is to be listed for Justin's own rewording.
- 01:31 Justin: "Push to relay". R008 was sent to ChatGPT: an independent review of 2026.12.06.3 and 2026.12.07 (Encounters first), plus an inventory of overlaps and prose for the art pass.
- Note: re-running `encounters.py` rewrites the encounter data from its own source. Always run `encounters_fixes.py` after it.
- 13:27 Justin, on the "Return to …" pill: "this display/ pill saying 'return to...' should also have an x to close shouldn't it?" 13:27: "add as a fix now". Built on branch `ret-close`: the pill is one capsule (`#retw`) holding the Return button and a quiet × (`#retx`, gold on hover, larger on phones). × closes the pill without opening the card; Esc does the same after the card and pin (before its zoom-out). A closed pill stays away until another card is opened; Backspace then does nothing; Back/Forward history is unchanged. Guide help text updated. `backtest` gained six steps (×, Backspace after ×, the pill coming back, Esc, Back, Forward) and its overlap check now measures the whole capsule.
- Checks: focused independent check of the diff READY (no Musts); its Could 1 taken (`var retOff`, as the file's own comment advises). Full suite 17/17 PASS (nurserytest after fetching c288402 into the shallow clone).
- 13:57 Justin: "push". Released as **2026.12.07.2** (main bc85bc4, branch `release-2026.12.07.2`, build 2f51b55); live footer confirmed "2026.12.07.2 · build 2f51b55". Preview republished to match.
- Art-pass list (from Justin's screenshot): the pill sits over the Chamber and Sacred domes, and its tooltip runs off the right edge. Both break the no-overlap rule.

## 9 Dec 2026
- 08:11 Justin: "update add the latest push to docs and registry and push live". This log, the project handoff and Register row P02 updated; docs pushed to main (no app files changed).

## 9 Dec 2026 (evening)
- 23:00 Justin: "why do the voices only go alphabetically up to H". Cause: the Voices sheet capped its list at 401 names (`if (n++ > 400) return;`) and the default "2+ lanterns" tick hid 631 of 838 composers; unticked, the list stopped at Hildegard of Bingen.
- 23:04 Justin: "remove cap plus 2 changes". Cap removed; "2+ lanterns" now starts unticked; a "Showing N of 838" count line added (`.vcount`). No other change.
- 23:07 Justin: "push". Released as **2026.12.09** (main e191f77, branch `release-2026.12.09`, build 946a653); 17/17 suites PASS (nurserytest after fetching c288402); live footer confirmed "2026.12.09 · build 946a653". Preview republished to match.

## 10 Dec 2026
- 09 Dec 23:29 Justin: "fix the 4 art pass points, i don't need to re-word anything". Built on branch `art-pass` (framework decisions 1-18 not waited for; Justin's instruction): names kept clear of the wall and gates (`wallLabels`), wall reachable clear of the zoom box (`zoomRoom` in `clamp`), phone gates 1.3-1.5x with room (`WROOM`), Return pill in the header on a desktop (`placeRet`). New suite `artpasstest`; `nurserytest` replays `art_pass_phone.py`.
- 10 Dec 08:02 Justin: "push". Released as **2026.12.10** (main and branch `release-2026.12.10`, commit 1007025, build 3f75790); 18/18 suites PASS (the four suites touching the change re-run after the version bump); live footer confirmed "2026.12.10 · build 3f75790" by a no-store fetch in the built-in browser. Preview republished (1796850820-ab4a).
- Open from the pass: pill overflow at a 761 px window; left sheet over the KEYBOARD header and footer; phone name touching ORCHESTRA and STAGE; iPad sizes; no independent check of the diff yet.

## 10 to 12 Dec 2026 (art pass round 2, unreleased)
- 10 Dec 08:22 Justin: "the encounters are fine they can be an ongoing project in collaboration ewith users fix the still open targets". Encounters content questions closed; round 2 built on branch `art-pass-responsive` (commit 5dbf910): header crumbs, left sheet clear of strip/footer/minimap, spire and storey names never touch, pill width, home view clear of the zoom box, lit names inside the map edges, hint bar between minimap and zoom box. `artpasstest` extended to iPad, narrow and phone sizes plus 24 lantern cards; `nurserytest` replays `art_pass_sheet.py` and `art_pass_fit.py`. Full suite 18/18 PASS on 2daa2d0; artpasstest, pintest, nurserytest PASS on 5dbf910. Independent check: no logic errors; four minor items left (see claude/art-pass-handover.md in the Claude project). Not released; needs Justin's "push" (VERSION 2026.12.11).
- 12 Dec 04:44 Justin: "Continue with all art pass". Framework v1 (branch art-pass-measure) still has 18 decisions unanswered; recommended defaults to be shown in chat before the next build.
- 12 Dec ~04:45 Justin: "push docs and registry and continue in new chat". Docs and Register P02 updated (G, M, N, O); no app files pushed to main.

## 12 to 14 Dec 2026: art pass rounds 2 and 3, released as 2026.12.14 (commit 2d17075, branch release-2026.12.14)
- 12 Dec Justin: framework decisions 1-5 "go with recommends"; 6-18 "go with recommends and show me previews individually for approval". Name fields built (art_pass_names.py): visible line "Choose a name for yourself. Please don't use your real name." under the journey, My glossary and Nursery fields; placeholders emptied; glossary file name without the name. Wording still Justin's [JUSTIN TO WORD]. Finding, not changed: "Keep a copy" of a shared journey or glossary saves the sender's (made-up) name into the copy.
- 13 Dec Justin: "i don't want to sacrifice width, that was a bad decision on my behalf ... How about the ladder is a floating box that disappears when slightly static". Decision 8b (ladder column) reversed. Ladder rests out of sight on every screen, shows on movement, tap, wheel or key, fades after 2.6 s (art_pass_ladder.py); zoomRoom() returns 0 so no width is reserved at any size. 13 Dec Justin: "yes, remove it, make it full width, avoid the collisions as suggested": lit names keep 7 screen px from a gate.
- 13 Dec phone gates (art_pass_gates.py), approved 14 Dec: arch 8.3 x 12 px; tap area 44 x 24 px on a phone, 24 wide on a laptop and never taller than the gap to the next gate; phone gates under 24 px apart gather into one numbered gate; the + and - pair slides clear of the gate lane while the wall is on screen.
- 14 Dec Justin: "i see it in the preview push it to live". Independent check (Fable agent, report kept in the session): 1 Must (ladder held open by a mouse-click focus) and Shoulds S1-S3 fixed; full suite 18/18 on 2d17075; main fast-forwarded b0d1f3f..2d17075; live verified by no-store fetch (index.html hash 8fe0eb3264c08878, version 2026.12.14); preview republished.
- Open from the check (Shoulds, not fixed): S4 no focus ring on ladder buttons (older than this pass); S5 wording that could still invite a real name ("Your name (optional)", "Your name goes into links and sheets you share", the journey field's aria-label); S6 journey name field has no visible label and the ask line is not tied by aria-describedby; S7 wallLabels still uses the old phone gate scale 1.3-1.5 (up to ~5 px of a lit name can lie under a tap area); S8 dead zoomRoom code; S9 laptop tap area is 24 wide by 8-13 tall (as decided); S10 screen-reader activation of the hidden ladder untested on a real phone.
- Still to do in the art pass: footer rests under a sheet (15a), header labels held on screen (S6), sheet padding on phones (S5), round 2 leftovers, C5, C6, C8, C10; C1-C4, C7, C9 wait for Justin's words; decisions 12-18 previews.

## 18 Dec 2026: art pass, edges (side branch `art-pass-edges`, NOT released; preview for Justin's approval)
- Justin, 18 Dec 00:36: "push" / "and go ahead" (to: build 15a, S6 and S5 on a side branch and preview each). Nothing was waiting to go to main; taken as the go for the side-branch build.
- Measured first on 2026.12.14 at 1440x900, 1280x800, 1180x820, 820x1180, 390x844, 360x740, 430x932.
- **15a (footer rests under a sheet): not built.** Since round 2 the sheet stops above the minimap; the footer sits 68 px below the sheet at every wide size and nothing overlaps. Open question for Justin: close 15 as met, or still rest the footer.
- **S6, built (`dev/patches/art_pass_edges.py`):** on a phone the map's left bound (150) cut the keyboard spire, which starts at 123: its left 7 px (390 wide) or 6 px (360) were off screen at home and could not be panned to. The phone bound now takes in the leftmost spire plus 4 screen px. Spire names in the strip slide sideways to stay on screen (middle over its own spire, 6 px from the next name, and only when no name the centred lay-out shows is lost); KEYBOARD now shows on phones (5 of 8 names before, 6 of 8 now; CONCERTO and THE COMMONS bands are under 24 px wide and stay unnamed). A name that runs past its band is drawn over the next band (it was painted under it: CONCERTO at 820x1180 on 2026.12.14). Strip spacing is 6 px (decision 6a; was 5). Lit lantern names keep their old left limit.
- **S5, built:** a phone sheet ends with 24 px of room (last line was 11 to 23 px above the tool bar; now 23 to 35).
- Tests: `artpasstest` gains EDGES (every spire whole on screen at home; names over their own spire, 6 px apart, not painted over) and SHEETEND (11 sheets at 3 phone sizes); both fail on 2026.12.14 and pass on the branch. `nurserytest` replays `art_pass_edges.py --base` (it first brings the base's strip to the 10 Dec form). Suites: 17/18 on 119b4cc (nurserytest failed on the replay), then nurserytest PASS on b3c36db and artpasstest PASS on 32f52df; app code (src/template.html) is the same in all three. No independent check yet (self-check only).
- Findings, not changed: (1) on laptop and iPad the left bound is also 150, so when zoomed in the keyboard spire's left 27 map units cannot be panned into view (not measured on screen); (2) phone search results: rows measure 13..397 px inside a 6..384 px box (clipped by the box; seen in a probe, same on 2026.12.14).
