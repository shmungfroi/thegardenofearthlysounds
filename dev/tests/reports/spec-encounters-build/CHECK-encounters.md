# Independent check: Encounters (branch build-encounters, code 843a446, report 829f056, base 9da31ba)
Checker: Claude (Opus), independent agent that built none of it, 6 Dec 2026. Nothing in the repo was changed (worktree clean after all runs).

## 1. Accuracy: PASS with one Must
Every factual sentence of E1–E3, E5–E13 was read against the research fact tables (V/V2). All trace, except:
- **E1 "The earliest evidence of the lute in Spain is from the 800s."** The Met essay (fetched) says the earliest evidence is of *the Arab ʿūd* in Europe, 9th century. The European lute did not exist then. Fix: "The earliest evidence of the ʿūd in Spain is from the 800s." (MUST)
- **E1 opening (builder's own):** "Al-Andalus was the part of medieval Spain and Portugal under Muslim rule." Accurate and fair (Wikipedia: Muslim-ruled territories of Iberia, 711–1492, whose extent changed). Not in the research, so it has no source on the card. Suggest "the parts of Spain and Portugal under Muslim rule, 711–1492, whose borders moved over time" and add a source.
- **E3 "Bartók argued in 1931 that Romani musicians had only adapted Hungarian material."** RomArchive (Gelbart), fetched: Bartók 1931 called Romani performance unauthentic and not creative; the "carries on what locals devised" wording is Sárosi's. The sentence is broadly right historically but only partly supported by the cited page. Tighten it, or cite Bartók's essay directly.
- **E11 Works row: "In C, first performed 1964: before either contact."** Glass dates his Paris work "1964 or 65", so "before either" is not established. Say "before Riley met Pran Nath". (The *In C* row itself is right.)
- **E11 "These teachers shaped how it developed, not how it started."** For Glass this is sourced (IRCAM). For Pran Nath the card itself says the effect is unsourced. Soften to "Glass's teachers shaped …" or keep it as the register's framing.
- **Length:** BRIEF caps parts 2 and 3 at 90 words each. 15 of 26 parts are over (up to 112 words: E11 happened, E10a crossed 110). The test allows 115.

Source spot-checks (WebFetch, 11):
- **Match:**
  - Britannica, Janissary music
  - LOC, Burleigh
  - LOC blog, 369th band (Sissle, Puerto Rican players, 50,000 at the Tuileries)
  - China Daily, Sheppard (Boxer veteran, loot auctions, three tunes)
  - Britten Pears Arts, *Curlew River* (seen twice in 1956, 13 June 1964, Orford, flute for the Madwoman, horn for the Ferryman, all-male cast)
  - Imperial Household Agency, gagaku
  - RBMA, Glass (1964 or 65, *Chappaqua*, "No, no, no", 16-note cycle, taal)
  - UNT, Alorwoyie
  - bali1928.net/listen (vol. III streams in full)
- **Partial:**
  - Met, the lute (see the Must above)
  - RomArchive, Bartók (see above)

Sensitive-content checks:
- **Naming and language: PASS.** Peoples are named precisely: Sundanese and West Java; Anlo-Ewe, Volta Region; Kirana gharana; Roma and Romani. "Gypsy", "Moor", "Tribe" and "Negro" appear only in historical titles or quotations, each explained in the fold. No exotic, primitive, oriental or "the East" outside quotation.
- **D12 works, not forms: PASS.** E2's fold says none of the forms was shaped. E6 and E10a say "ways of building", "a way of performing".
- **Contact and work dates: PASS.** The card keeps them apart in separate Contact and Works rows.
- **Gate years** follow the research's rule, with three soft points:
  - E2 and E1 sit at the end of their ranges (c.1720, c.1280); E3, E5, E7 and E9 sit at the start.
  - E7's 1918 is also Stravinsky's work date ("By 1918").
  - E12 is 1967, though *Eclipse* (1966, same players) came first.
- **E11:** *In C* is cross-linked, not ringed, and says "It is not a result of this encounter" (verified in the page). PASS.
- **E3:** authorship is presented as contested, and Gelbart's account of the Romani creative role is given. PASS.
- **E6:** Ravel is absent from the student text; only the teacher fold says he is left out. PASS.
- **Register E1–E14:** all honoured. E4 and E14 are held, as the research advised.

## 2. Recordings: PASS, with flags
- **oEmbed:** all 31 YouTube links resolve (17 hear-it-first, alternates and today links; 12 new works; 2 card-only). Titles and channels support every note, including the performer names (Brüggen, Schiff/BPO, Orozco-Estrada/hr, Thibaudet, Loriod, Yokoyama/Tsuruta/Saito Kinen per the research's watch-page read).
- **Labels are right:**
  - historical: Anderson, 369th, Lotring 1928, Dhun ℗1968, Yokoyama
  - contemporary practice: the rest
  - E2: "of a revived tradition"
  - E6: "documentary"
- **Performers are named only where verified.** The cards say "not confirmed" elsewhere.
- **Channels not shown to be official or authorised:**
  - 中国舞台 (E8)
  - Noh-Theatre Music LAB (E10a)
  - The Rhythm Project (E13, not Alorwoyie's own)
  - Each card says so.
- **E6's "Hear it first" (Harian Kompas) has not been watched by anyone.** It may be mostly speech.
- **C7 (licence and permitted use) is only partly met.** Per-recording licence or permitted use is not recorded on the cards. Only channel type is given, plus a general "linked, never copied" line.

## 3. Protocols and the notice: PASS
- **The notice is in one constant:** `const ENC_NOTICE` in src/template.html. It appears once in index.html, and its source copy is in the patch.
- **It covers every element in DECISIONS (14:08):** published sources; not yet reviewed by musicians or specialists; e-mail address; an objection hides the card. DECISIONS gives the content, not exact words, and Justin is rewriting it (14:11: no push until he approves).
- **It is shown on:** every card, the lens sheet, the Guide (beside "Gates in the wall") and the Events list. Verified by encountertest and in my screenshots.
- **`hidden:true`:** removes the gate, lens ring, Events row, search result, lantern-card mention and `#enc=` link (encountertest, served altered data).
- **Teacher fold:** has sources with links, the inside-tradition statement, the protocol note and "Specialist review: not yet."

## 4. Behaviour: PASS (my own Playwright at 1440×900, 1024×768 and 390×844, plus encountertest)
- **Gates in the wall:** they sit on the right wall at their years. At rest there are 7 marks (4 single gates and numbered groups of 2, 2 and 5); numbered gates part when you come closer (tested).
- **Opening a gate:** draws the curves and rings in #9fd4e8 with a distinct dash (3.2/1.1/.5/1.1). The pill reads "encounter · 1931–38 · 3 lanterns".
- **The card and lists:**
  - The four parts work.
  - `#enc=` and `#encp=` links work.
  - Search, Events and A–Z find encounters.
  - Back and Forward pass (encountertest, backtest).
- **Lens:** 19 lanterns at all three sizes.
- **Unlinked works:** *Turandot* and *The Soldier's Tale* rows say "Not in a lantern: none in the Garden fits …"; E8 draws no curves.
- **Lantern card:** Minimalism names E11 (Einstein on the Beach) and E13 (Drumming: Part I).
- **Console:** no errors or warnings at the three sizes.
- **Map size:** confirmed 2.11% smaller at 1024 and 390 (k 0.5856 to 0.5732; 0.2806 to 0.2746); unchanged at 1440.
- **Design:** quiet, crafted and on-family. The arches are fine-lined, and the numbered arch headings are a nice touch. It does not look AI-generated. Issues:
  - **Phone:** at rest a gate is drawn about 4×6 px with a hit area of about 10×11 px, 7 px from the screen edge. It is nearly invisible and below touch-target size.
  - **Labels on the wall:** with a panel open, labels of the right-most Orchestra lanterns ("ULTRAMODERNISM & EXPERIMENT", "MINIMALISM", "POSTMINIMALIS…") run over the wall and gates, and are clipped at the panel edge.
  - **Zoom ladder:** at storey zoom in the Now storey the ladder covers the wall and the right Orchestra labels. The ladder overlap was known before.
  - **Andalus gate:** sits a few px beside the ladder at 1024 and 1440 at rest. It does not overlap.

## 5. Regression: PASS
- **Changed tests, each justified:**
  - f5test now expects five lenses, and the first four still sit in their places. Not weakened; the Encounters count is asserted in encountertest.
  - nurserytest replays `encounters.py --base` and hashes it into the base key, as CLAUDE.md requires for map-changing patches.
  - clicktest hovers at 0.66 instead of 0.5. The assertion is unchanged; the midpoint was a tie. Acceptable.
- **encountertest is substantial:** data fields, banned words, gates at their years at six sizes and three zooms, clash checks, colour and dash, cards, the fold, lens equals ring set, Search/Events/A–Z/Guide, Back/Forward, and hidden. It has two vacuous asserts (`… or True` for the `#encp=` hash and the `#e=enc-bali` link) and a return-pill check that accepts an empty string.
- **Runs:** encountertest, nurserytest and backtest PASS (flock, logs /tmp/garden-test-logs-enccheck).
- **Build:**
  - `./build.sh` (in a copy) prints "0 name clashes", and index.html rebuilds byte-identical.
  - `node --check` passes on the inline script and on gx_data.js.
  - The patch re-run reports "no change" / "already applied", and the data is identical: idempotent.
- **Code note:** `const B = LAY.bounds; B[2] += 30; /* … */ // the sheet's edges` leaves a `//` comment at the end of a line that now holds new code. The comment was there before, but it is the house's known trap. The LENSES line has the same.

## Overall: NOT READY (one Must, a one-line wording fix; also, by DECISIONS, no push until Justin approves the notice)

**Must**
1. E1: change "The earliest evidence of the lute in Spain is from the 800s" to "The earliest evidence of the ʿūd in Spain is from the 800s" (Met essay).

**Should**
1. E1 opening: add "711–1492" and the changing extent, and put a source for it in the fold.
2. E3: match the Bartók sentence to its source, or cite Bartók 1931 directly.
3. E11: change "before either contact" to "before Riley met Pran Nath"; soften "these teachers shaped how it developed" for the Pran Nath line.
4. Parts 2 and 3: trim to the BRIEF's 90 words, or get Justin's OK for about 110 (and align the test's 115).
5. A person must watch the E6 Kompas film (and ideally listen to every "Hear it first") before publishing; swap E6 if it is mostly talk.
6. Phone: give gates a minimum on-screen size and hit area (≥24–44 px), and move them off the screen edge.
7. Keep right-most Orchestra lantern labels clear of the wall, or let the wall sit behind them cleanly; check with a panel open.
8. C7: record licence or permitted use per recording in the teacher fold.
9. encountertest: remove the two `or True` asserts and the empty-string allowance.

**Could**
1. Put gate marks at the start of every range (E1, E2), or explain the choice; consider E12 at 1966 (*Eclipse*).
2. Move the trailing `//` comments on the `B` and `LENSES` lines to `/* */`.
3. Ask MELA, Professor Alorwoyie and the Bali 1928 project for the recordings they prefer (authorised channels).

## Response (Claude, 6 Dec 2026)
- Must 1 fixed: "the ʿūd in Spain" (dev/patches/encounters_fixes.py).
- Should 1: opening sentence now gives the Iberian Peninsula, 711–1492 and moving borders. Should 2: Bartók sentence reduced to what the source supports (his 1931 essay "Gypsy Music or Hungarian Music?" argued against Liszt's view). Should 3: "before Riley met Pran Nath"; "These meetings came after it had begun."
- Should 9: the two vacuous asserts now assert (the address is awaited on the page's 400 ms tick). Could 2: both trailing // comments are now /* */.
- encountertest and nurserytest PASS after the fixes.
- Open for Justin: word length (Should 4), listening (Should 5), phone gate size and Orchestra labels over the wall (Shoulds 6–7), recording licence notes (Should 8), gate years at range start (Could 1), asking the tradition bodies (Could 3).
