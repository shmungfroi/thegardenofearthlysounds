# Content and Pedagogy Review: reconciliation of the brief with both apps

Date: 2026-12-06 (Sydney). Author: Claude (Opus 5.5), self-check only. No independent check has run on this document yet.
Brief: `CONTENT-PEDAGOGY-REVIEW-BRIEF.md` (as received from Justin, 6 Dec 2026, scope approved).
Read at: Garden `main` 0218cf2 (live release 2026.12.06.2); Composition Jungle Gym `main` 9a1892a (0.50).
Nothing in either app was changed. All figures below come from scripts run on `gx_data.js` and the CJG `index.html`; the scripts are in `inventory/`, so anyone can re-run them.

## 1. What the Garden holds now (content layer)

| Item | Count | Where |
|---|---|---|
| Lanterns | 213 (212 with full card text; `national` is a style light with no works) | `GX.DATA.nodes`, `GX.ATLAS.full` |
| Lantern kinds | Genre 143, Style 38, Convention 20, Form 9, Region 3 | `kind` |
| Works (fruits) | 1,449, of which 466 starred core | `nodes[].works` |
| Recording rows | 1,404 (1,336 YouTube); 45 works in 12 lanterns have no recording row | `full[].media` |
| Score links | 845 (IMSLP 805, Australian Music Centre 39, CPDL 1); 559 works have none | `media[i][1]` |
| Credit notes | 446 recording rows have an empty note | `media[i][2]` |
| Listening lines ("Hear this first") | 636, all statements, none phrased as questions | `full[].hear` |
| Elements explanations | 3 per lantern | `full[].el`, `elx` |
| Analysis questions | 637: 3 on 211 lanterns, 4 on 1 | `full[].qs` |
| Practical activity | 1 per lantern: perform 139, compose 49, listen 24 | `tryType`, `tryit` |
| Sources | 2–4 per lantern, 212 lanterns | `ATLAS.sources` |
| Teacher boxes / cultural protocol | teacher on 7 lanterns; protocol field on 1 (`pwballet`) plus the site-wide Aboriginal and Torres Strait Islander protocols | `full[].teacher`, `protocol` |
| Link explanations | 563 | `ATLAS.why` |
| Glossary | 401 terms, 335 with element tags and an example | `ATLAS.glossary`, `glossmeta` |
| Nursery journeys | 1 (Sonata · Follow the growth, 1597–1740) | `nursery_data.js` |

A machine extract of every work, with blank columns for the 14 verification criteria in the brief, is in `inventory/repertoire-inventory.csv` (1,449 rows, ids R0001–R1449). It is an extract, not a verification: nothing in it has been checked.

## 2. What the Composition Jungle Gym holds now (practical layer)

| Area | What exists (0.50) |
|---|---|
| Rooms | seed, keys, voice, climbs, forms, analysis, ear, gym, oracle |
| Climbs (13) | Drones and modes; Modal polyphony (Fux species 1–5, three voices); Tonal architecture; I–IV–V; Four-chord loop; Cycle of 5ths; Secondary dominants; Borrowed and chromatic chords; ii–V–I; Tritone substitution; Reharmonisation; Beyond function; Imitation and fugue |
| Forms (11) | Phrase/period/sentence; 12-bar, jazz and minor blues; Rhythm changes; Rag; Rondo; Theme and variations; Sonata form; Sonata-rondo; Fugue |
| Analysis | 10 engraved scores (3 Bach chorales, Mozart K. 545 i, K. 331 theme and Var. III, Maple Leaf Rag, The Entertainer, Chopin Op. 28 Nos 7 and 20) with form and cadence layers; listening maps for any recording (saved to the journal) |
| Ear Lab | 7 drills (movable do, Curwen hand signs) |
| Journal | composer's journal, drafts saved in the learner's browser |
| Levels | 6 (paired with Garden Seed 1–2, Shoot 3–4, Bloom 5–6) |
| Deep links | room only (`#analysis`, `#ear`, `#gym` …), `#climbs/N`, `#forms/<key>`. **No link can open a particular score, passage, exercise, drill or level.** |
| Garden references | footer ("a sister to The Garden…") and one teacher note in Climb 1; no link to a lantern |

## 3. The brief against the apps

| Brief item | Already exists | Needs strengthening | Unverified | Genuinely needs development (not authorised) |
|---|---|---|---|---|
| P01/P03 Workstream A | Per-lantern brief, deep, elx, who/where/tech/now, sources | Composite entries (fugue[4] confirmed); core-star justification is nowhere recorded | All 213 lanterns' historical claims: no systematic musicological pass has ever run (earlier reviews were function, links and kinds) | — |
| P04–P06 Workstream B | Hear lines, elx, 3 questions + hints, answer ladder, checklist, keywords | Question formula and verb-to-level lock (CP-0001, CP-0002); listening lines tell rather than ask (CP-0003) | Whether each question is answerable from its linked recording | — |
| P07–P08 Workstream C | One tryit per lantern; CJG climbs, forms, analysis, ear lab, journal | Some tryits misrepresent the principle (CP-0004, CP-0005, candidates) | Every tryit | Work-, passage- and exercise-level deep links into the CJG (CP-0008); CJG homes for ground bass, serial, process, text setting, timbre (CP-0007, CP-0009) |
| Workstream D Nursery | Sonata journey, framework, levels | Sonata journey limits not yet examined | — | 15 candidate journeys |
| Workstream E academic layer | Sources section on every card, Learning about music, teacher boxes, protocols, research challenges, footnote invitation | Per-recording credits; specialist-review status; known uncertainties | — | A discreet pill, if the reconciliation shows the existing Sources section cannot carry it |
| Workstream F recordings/scores | oembed-verified links for earlier batches; excerpt labels | 446 empty credit notes; 559 works without a score link; 45 without a recording | Availability of all 1,336 YouTube links today; region and school-device access | — |

## 4. Points where the brief meets an earlier decision (flagged, not resolved)

1. **Journey 13 "Music Across Cultures" and W17** meet Justin's 29 Nov scope decision: the Garden is Western art music; other traditions enter only as documented *encounters* (framework v2 and its ChatGPT review-1 register await his approval) or in neighbouring gardens. Proposal: route journey 13 through the Encounters framework rather than open a second channel.
2. **CJG links on hold.** Memory and HANDOFF item 10: Garden → CJG deep links were on hold "until the CJG is done". The brief approves *mapping* only, so there is no conflict yet; any build would need Justin to lift the hold.
3. **Batch C.** HANDOFF lists "content audit" inside Batch C; the brief says this review precedes Batch C. Proposal: the content audit moves out of Batch C into this review, and Batch C keeps the smoke-suite assertions and the trial.
4. **Syllabus jurisdiction.** The brief says no syllabus sets the limits. The question layer still runs on NSW examination machinery: `ATLAS.keywords` (NSW glossary verbs with stage numbers), the four-band answer ladder and the checklist. This is the root of W06 and W08 (see CP-0001).
5. **Levels and the nine phases.** Seed/Shoot/Bloom (3) and CJG levels (6) are *difficulty*; the brief's nine phases (Encounter → Transfer) are *kinds of musical action*. They are two axes, not rival schemes. The progression framework (deliverable 5) should say so explicitly.
6. **Lanterns are forms and genres; several journeys cut across them.** "Finding Home" (tonality), "The Dance Through Time" (metre) and "Music and the Word" have no lantern of their own. Their works live across many lanterns, so the connection mapper must link at work level, not lantern level. Example: the brief's ground-bass model uses Purcell's "When I am laid in earth", which the Garden files under English opera, not under Chaconne & passacaglia (whose Purcell is "Music for a while").
7. **Listener questions.** Justin's rule (Nov 2026): things only checkable by ear are posed as research questions, not stated as facts. W02 extends this from counts and tempi to listening guidance in general; how far to extend it is his call.
