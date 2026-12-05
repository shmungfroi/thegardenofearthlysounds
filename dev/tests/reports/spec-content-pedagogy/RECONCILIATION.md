# Content and Pedagogy Review: reconciliation of the brief with both apps (v2.2)

Date: 2026-12-06 (Sydney). Author: Claude (Opus 5.5).
**Independent check:** ChatGPT Review 1 Part A, 6 Dec 2026 (`REVIEW-1-chatgpt.md`): "substantially sound … AGREE subject to amendments". v2 applies its corrections and v2.1 adds the WP1 task 1 recounts. Review 1 didn't inspect CJG 9a1892a itself, so §2 is still Claude's inventory and is accepted provisionally for mapping.
Brief: `CONTENT-PEDAGOGY-REVIEW-BRIEF.md` (as received from Justin, 6 Dec 2026, scope approved). WP1 approved by Justin 6 Dec (D1–D6).
Read at: Garden `main` 0218cf2 (live release 2026.12.06.2); Composition Jungle Gym `main` 9a1892a (0.50).
Nothing in either app was changed. All figures come from scripts in `inventory/` (`make_inventory.js`, `recount.js`), run on `gx_data.js` and the CJG `index.html`, so anyone can re-run them.

## 1. What the Garden holds now (content layer)

| Item | Count | Where | Review 1 → recount |
|---|---|---|---|
| Lanterns | 213 (212 with full card text; `national` is a style light with no works, intentionally) | `GX.DATA.nodes`, `GX.ATLAS.full` | Agree |
| Lantern kinds | Genre 143, Style 38, Convention 20, Form 9, Region 3 | `kind` | Agree |
| Repertoire entries (fruits) | 1,449 entries (not necessarily 1,449 distinct compositions; see CP-0006), of which 466 are starred core | `nodes[].works` | Agree |
| Recording metadata rows | 1,404 of 1,449 entries; **45 entries** in 12 lanterns have no row. These are metadata rows, not proven playable links. | `full[].media` | Agree |
| Direct recording URLs | **1,360 of 1,449** (1,336 YouTube). 89 have no URL: the 45 with no row plus 44 rows with an empty URL. | `media[i][0]` | Confirmed by recount |
| Score URLs | 845 of 1,449 (IMSLP 805, Australian Music Centre 39, CPDL 1); **604 entries have none** (v1's 559 left out the 45 with no row). An absent score is not automatically a defect. | `media[i][1]` | Corrected |
| Credit notes | 446 empty within the 1,404 rows; **491** entries without a note across all 1,449. An empty note is not the same as a missing performer credit. | `media[i][2]` | Agree |
| Listening lines ("Hear this first") | 636, all statements, none phrased as questions. This is a structural count, not a defect (CP-0003). | `full[].hear` | Agree (count); disagree that declarative = inferior |
| Element tags | 3 on 145 lanterns, 4 on 67 | `full[].el` | **Corrected** (v1 said 3 each) |
| Elements explanations available | 3 on 126 lanterns, 4 on 82, 5 on 4 (motet has 5) | `full[].elx` | **Corrected** (CP-0045) |
| Analysis questions | 637: 3 on 211 lanterns, 4 on 1 | `full[].qs` | Agree |
| Practical activity | 1 per lantern: perform 139, compose 49, listen 24 | `tryType`, `tryit` | Agree |
| Sources | 2–4 per lantern, 212 lanterns. Having sources doesn't establish adequate evidentiary coverage (CP-0043). | `ATLAS.sources` | Agree |
| Teacher boxes / cultural protocol | teacher on 7 lanterns; protocol field on 1 (`pwballet`) plus the site-wide Aboriginal and Torres Strait Islander protocols. This is an inventory of fields, not a measure of cultural accountability. | `full[].teacher`, `protocol` | Agree |
| Links and explanations | 563 links, 563 `why` explanations, matched one-to-one; no link lacks an explanation, none is orphaned, none is empty | `DATA.links`, `ATLAS.why` | Confirmed by recount |
| Glossary | 401 terms, 335 with element tags and an example | `ATLAS.glossary`, `glossmeta` | Confirmed by recount |
| Nursery journeys | 1 (Sonata · Follow the growth, 1597–1740) | `nursery_data.js` | Agree |

A machine extract of every entry, with blank columns for the brief's 14 verification criteria, is in `inventory/repertoire-inventory.csv` (1,449 rows, ids R0001–R1449). It is an extract, not a verification: nothing in it has been checked. It goes to ChatGPT with WP1.

## 2. What the Composition Jungle Gym holds now (practical layer)
Claude's inventory only, corrected by the WP1 mapper on 6 Dec (two errors found: levels and the fugue form). Review 1 marked every row "Can't tell" and accepted it provisionally for mapping. Counts of rooms and drills say nothing about learning depth. Equivalence between CJG levels and Seed/Shoot/Bloom isn't presumed. **The absence of a dedicated room doesn't mean the capability is absent:** the mapper looks for reusable components, not just named features.

| Area | What exists (0.50) |
|---|---|
| Rooms | seed, keys, voice, climbs, forms, analysis, ear, gym, oracle |
| Climbs (13) | Drones and modes; Modal polyphony (Fux species 1–5, three voices); Tonal architecture; I–IV–V; Four-chord loop; Cycle of 5ths; Secondary dominants; Borrowed and chromatic chords; ii–V–I; Tritone substitution; Reharmonisation; Beyond function; Imitation and fugue |
| Forms | 10 live forms: Phrase/period/sentence; 12-bar, jazz and minor blues; Rhythm changes; Rag; Rondo; Theme and variations; Sonata form; Sonata-rondo. **Fugue is a pointer card to Climb 13, not a live form** (CP-0058; corrected 6 Dec) |
| Analysis | Tabs include the **listening map** for any recording (saved to the journal) and 10 engraved scores (3 Bach chorales, Mozart K. 545 i, K. 331 theme and Var. III, Maple Leaf Rag, The Entertainer, Chopin Op. 28 Nos 7 and 20) with form and cadence layers. A second listening map is in Forms (sonata and rondo "Make"). |
| Ear Lab | 7 drills (movable do, Curwen hand signs) |
| Journal | composer's journal, drafts saved in the learner's browser |
| Levels | **7** (corrected 6 Dec, CP-0057): First steps, Foundation, Developing, Intermediate, Senior, Advanced, Extension. The code pairs 1–2 with Stage 4 (Seed), 3–4 with Stage 5 (Shoot), 5–6 with Stage 6 (Bloom), 7 with Stage 6 Extension (no Garden equivalent). Equivalence of difficulty still to be tested. |
| Deep links | room only (`#analysis`, `#ear`, `#gym` …), `#climbs/N`, `#forms/<key>`. No link can open a particular score, passage, exercise, drill or level (independent check in WP1 task 6). |
| Garden references | footer ("a sister to The Garden…") and one teacher note in Climb 1; no link to a lantern |

## 3. The brief against the apps

| Brief item | Already exists | Needs strengthening | Unverified | Genuinely needs development (not authorised) |
|---|---|---|---|---|
| P01/P03 Workstream A | Per-lantern brief, deep, elx, who/where/tech/now, sources | Composite entries (fugue[4] confirmed); core-star justification is recorded nowhere (CP-0023); teleology, aesthetic assumptions, overgeneralisation (CP-0025–0027) | All 213 lanterns' historical claims. No systematic musicological pass has ever run (earlier reviews covered function, links and kinds). | — |
| P04–P06 Workstream B | Hear lines, elx, 3 questions + hints, answer ladder, checklist, keywords | Verb-to-level lock and templates (CP-0001, CP-0002); generated "Simpler" questions (CP-0035); leading or unspecific questions (CP-0036, CP-0037); learner self-assessment (CP-0039); whether hear lines support or pre-empt discovery (CP-0003) | Whether each question can be answered from its linked recording | — |
| P07–P08 Workstream C | One tryit per lantern; CJG climbs, forms, analysis, ear lab, journal | Several tryits may misrepresent the principle (CP-0004, 0031–0034; CP-0005 is a question) | Every tryit; reusable CJG facilities for ground bass, serial, process, text setting, timbre (CP-0007, CP-0009) | Work-, passage- and exercise-level deep links into the CJG (CP-0008); any *verified* capability gap |
| Workstream D Nursery | Sonata journey, framework, levels | Sonata journey limits; narratives that universalise (CP-0044) | — | 15 candidate journeys |
| Workstream E academic layer | Sources section on every card, Learning about music, teacher boxes, protocols, research challenges, footnote invitation, textual acknowledgements of unverified details in the Nursery | Per-recording credits; structured specialist-review status and known uncertainties; claim-level traceability (CP-0043) | — | A discreet pill, only if the existing Sources section can't carry what's needed. Decide the scholarly content first, then its presentation. |
| Workstream F recordings/scores | oembed-verified links for earlier batches; excerpt labels | 491 entries with no note; 604 without a score URL (each to be classed); 89 without a direct recording URL | Availability of all links today; region and school-device access; identity and musical content (seven categories, WP1 task 2) | — |

## 4. Points where the brief meets an earlier decision
Review 1 agreed with all seven flags. Justin's decisions of 6 Dec are noted.

1. **Journey 13 "Music Across Cultures" and W17** meet Justin's 29 Nov scope decision: the Garden is Western art music, and other traditions enter only as documented *encounters* (framework v2 and its review-1 register await his approval) or in neighbouring gardens. **Decided (D5, 6 Dec):** route through the Encounters framework, with no competing historical or cultural classification.
2. **CJG links on hold.** Garden → CJG deep links are on hold "until the CJG is done". The brief approves *mapping* only. Any build needs Justin to lift the hold explicitly. **Still on hold.**
3. **Batch C.** **Decided (D4, 6 Dec):** the content audit moves into this review, and Batch C keeps the technical assertions and the educational trial.
4. **Syllabus jurisdiction.** The brief says no syllabus sets the limits. The question layer still runs on NSW examination machinery: `ATLAS.keywords` (NSW glossary verbs with stage numbers), the four-band answer ladder and the checklist. This is the root of W06 and W08 (see CP-0001). NSW conventions can stay useful without setting the underlying pedagogy.
5. **Levels and the nine phases.** Seed/Shoot/Bloom (3) and CJG levels (7, the last an Extension level) measure *difficulty*. The nine phases (Encounter → Transfer) are *kinds of musical action*. They're two axes, not rival schemes, and every phase is open at every level (REGISTER §5 gives the worked example). The progression framework (deliverable 5) should say so explicitly.
6. **Lanterns are forms and genres; several journeys cut across them.** "Finding Home" (tonality), "The Dance Through Time" (metre) and "Music and the Word" have no lantern of their own, so the connection mapper has to link at work and passage level. Example: the brief's ground-bass model uses Purcell's "When I am laid in earth", which the Garden files under English opera, not under Chaconne & passacaglia (whose Purcell is "Music for a while").
7. **Listener questions.** Justin's rule (Nov 2026): things only checkable by ear are posed as research questions, not stated as facts. How far W02 extends this to listening guidance in general is his call. Review 1 warns that turning every explanatory listening statement into a question would be a pedagogical mistake.

## 5. Standard for completion (from Review 1 §10)
A completed register doesn't by itself mean the Garden teaches well. A technically correct exercise doesn't by itself develop musicianship. A Jungle Gym link doesn't by itself create meaningful integration. The standard is whether a learner can meet unfamiliar music, recognise something significant in it, embody or manipulate its ideas, explain their understanding and carry it into another musical situation.
