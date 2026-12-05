# Prompt for ChatGPT (self-contained) — Content and Pedagogy Review, review 1

You are the independent reviewer for The Garden of Earthly Sounds (a free, interactive map of Western art music by a Sydney music teacher, Justin Ossher) and its sister app, the Composition Jungle Gym (a browser app for learning composition). Claude is the development lead; Justin has final authority. You may not be able to open links; everything you need is below.

Ground rules: accuracy, musical depth, beauty and educational efficacy before quantity or speed. Distinguish confirmed defects, scholarly disagreements, pedagogical judgements and unverified claims. Give a dated source for factual claims. Things checkable only by ear (counts, tempi, what happens at a timing) are flagged for Justin, never asserted. Australian spelling; "elements of music", never "concepts"; levels are Seed / Shoot / Bloom. Nothing is to be corrected without Justin's approval.

## Your task
## Part A — now
Review Claude's reconciliation (`RECONCILIATION.md`), draft master register (`REGISTER.md`) and proposed Work Package 1 (`WP1.md`). For each, mark every item **AGREE, DISAGREE or CAN'T TELL**, with a reason and, for anything other than AGREE, the evidence you rely on. In particular:
1. Is any of your preliminary findings (brief §5) missing from the register, or mis-typed?
2. Does the one-owner/one-checker division prevent duplicate audits while keeping the check independent?
3. Is the pilot slice (motet, fugue, groundbass) the right test? Would a different lantern test the method better?
4. Are the seven reconciliation flags (§4) fair statements of the conflicts?

## Part B — only after Justin approves WP1
WP1 task 3 (Workstream A on the three pilot lanterns, using the appendix of the prompt) and the checks of tasks 4–6. Return findings in the register's columns. Distinguish Defect / Scholarly / Pedagogical / Unverified, and give a dated source for every factual claim. Do not propose corrections as settled; Justin decides.

Save your reply as `REVIEW-1-chatgpt.md`.

---

# 1. Reconciliation (Claude)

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

---

# 2. Draft master register (Claude)

Date: 2026-12-06. Status: **DRAFT — schema, division of work and seed rows await Justin's approval.** No correction is approved; nothing in either app has been changed.
This is the single register for the Content and Pedagogy Review. Every Garden content finding from any reviewer, and the content items still open in earlier registers, is recorded here and nowhere else. Earlier registers stay as history; their open content items are imported below with a pointer.

## 1. Who does what

| Role | Who | Owns |
|---|---|---|
| Final authority | **Justin (J)** | Approve, reject, amend, defer or take over any row. Owns every pedagogical judgement, every ear-only check, cultural and community questions, and anything needing his scores folder. |
| Development lead and evidence | **Claude (C)** | The register itself; machine inventory and technical checks (link availability, data structure, alignment of questions to works, CJG facilities); verifying every finding against the current code and sources; Workstreams C (mapper), D and E drafts; the Analysis and Practical items it is assigned. |
| Independent reviewer | **ChatGPT (G)** | The musicological and historical pass (Workstream A: P01, P03, P10 claims) on assigned lantern batches; independent check of Claude's findings and drafts. |

**One owner, one checker.** Each row has exactly one owner (who gathers the evidence and writes the finding) and one checker (who reviews that finding only, and does not re-audit the lantern). By default the owner is C or G and the checker is the other. This is what stops parallel, duplicate audits.

## 2. Columns

| Column | Meaning |
|---|---|
| ID | CP-0001 … (never reused) |
| Area | P01–P10 (brief §2) |
| WS | Workstream A–F |
| Criterion | W01–W20 (brief catalogue), or "—" |
| Where | lantern id · field (brief, deep, elx, hear, tryit, qs, media, sources, why, glossary) · work index or inventory id (R0001…) · or CJG room/route |
| Finding | what is the case, in one or two sentences |
| Evidence | quoted field, file and commit, count from a script, or a dated source with URL. No evidence, no row. |
| Type | **Defect** (confirmed error of fact, identity or data) · **Scholarly** (reputable sources disagree) · **Pedagogical** (a judgement about teaching) · **Unverified** (claim not yet checked) · **Inventory** (a fact about what exists, for planning) |
| Must/Should/Could | severity |
| Proposal | what could be done. Never applied automatically. |
| Owner / Checker | J, C or G |
| Status | Open · Evidence gathered · Checked · Proposed · **Approved** · Rejected · Amended · Deferred · Justin investigating · Done (only after an approved build) |
| Decision | Justin's words and the date |

## 3. Seed rows (verified 2026-12-06 against Garden 0218cf2 and CJG 9a1892a)

| ID | Area | WS | Crit. | Where | Finding | Evidence | Type | M/S/C | Proposal | Owner/Checker | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CP-0001 | P06 | B | W08 | all lanterns · qs | Differentiation is by command verb, and each verb is locked to one level: identify/describe/outline → Seed, explain/compare/discuss → Shoot, analyse/evaluate → Bloom (636 of 637; one describe at Shoot). 211 lanterns have exactly 3 questions, one per level. | script over `full[].qs`; verb × stage counts: describe4 115, identify4 90, outline4 7, explain5 182, compare5 25, discuss5 5, analyse6 150, evaluate6 62, describe5 1 | Pedagogical (structural pattern confirmed) | Must | Redesign the question layer around musical complexity and the phases (hear → locate → function → relation → compare → interpret → evaluate → apply), with verbs following from the task. Pilot in WP1. | C / G | Evidence gathered |
| CP-0002 | P06 | B | W06 | all lanterns · qs | Questions follow a small set of templates ("Explain how [element] and [element] create…", "Analyse how structural and rhythmic devices…"). | top openings: "Explain how EL and EL and" 19, "Explain how EL is used to" 17, "Explain how EL and EL create" 17, "Explain how contrast is achieved through" 13 … | Pedagogical | Should | Same redesign as CP-0001. | C / G | Evidence gathered |
| CP-0003 | P04 | B | W02 | all lanterns · hear | All 636 "Hear this first" lines are statements of what will be heard; none invites the listener to find out. | script: 636 lines, 0 phrased as questions | Pedagogical | Should | Decide (J) how far the listener-question rule extends; pilot alternatives in WP1. | C / J | Evidence gathered |
| CP-0004 | P07 | C | W04 | fugue · tryit | The fugue activity begins as a round (identical entries two beats apart, which is a canon) before adding an answer at the fifth; a round does not show subject–answer–countersubject or tonal answer. | `full.fugue.tryit` | Pedagogical (candidate defect) | Should | Re-examine against CJG Climb 13 and Forms/fugue, which already teach subject and answer. | G / C | Open |
| CP-0005 | P07 | C | W04 | serialism · tryit | A twelve-note row sung "on solfa with Curwen hand signs": sol-fa names degrees relative to a tonic, which a row avoids, so the activity may teach the opposite of the principle. | `full.serialism.tryit` | Pedagogical (candidate defect) | Should | Expert check (J, Kodály practice: chromatic syllables or numbers 0–11). | J / G | Open |
| CP-0006 | P01/P02 | A/F | — | fugue · work 4 · R-row | Composite entry: "Little Fugue in G minor, BWV 578 (and WTC I, BWV 846)" names two works under one recording and one date. Already on HANDOFF item 11. | `nodes.fugue.works[4]` | Defect | Should | Split or choose one work (J). | C / G | Evidence gathered |
| CP-0007 | P07/P08 | C | W05 | groundbass ↔ CJG | The Garden's Chaconne & passacaglia lantern has no practical home in the CJG: "ground bass" appears there 3 times, only in a recordings-to-find list in Climb 13. Dido's Lament, the brief's model, sits under another lantern. | CJG `index.html` grep; `gx_data.js` | Inventory | — | Map in WP1; development need recorded, not authorised. | C / G | Evidence gathered |
| CP-0008 | P08 | C | — | CJG routes | CJG deep links reach only a room, `climbs/N` or `forms/<key>`; no route opens a score, passage, exercise, drill or level. The brief's "lead directly to a particular work, passage, exercise" cannot be met today. | CJG `applyRoute` | Inventory | — | Specify a link scheme in the mapper (proposal only). | C / G | Evidence gathered |
| CP-0009 | P07 | C/D | W15 | CJG | No CJG facility for serial or twelve-note organisation, process and phasing, text setting, or timbre as material; journeys 06, 10, 11, 12, 16 would have no practical home. | CJG `index.html`: 0 hits for tone row, serial, phasing, text setting | Inventory | — | Record in the mapper as gaps. | C / G | Evidence gathered |
| CP-0010 | P02 | F | W07 | all · media | 45 works in 12 lanterns have no recording row; 559 have no score link; 446 recording rows have no credit note. The card shows "No reliable recording yet" (and a Spotify search) where a recording is missing, so the 45 are disclosed; whether each gap is still necessary is unchecked. | script over `media`; lanterns: holymin, quartetnow, artjazz, conopera, newchoral, vocalens, electroac, generative, soundscape, screengame, postclassical, globalfusion | Inventory | — | Verification checklist (WP1 step 2). | C / J | Evidence gathered |
| CP-0011 | P10 | E | — | all · sources, teacher, protocol | Existing scholarly layer: 2–4 sources per lantern; teacher boxes on 7; protocol field on 1 plus site-wide protocols; no per-recording performer credit field beyond the note; no record of specialist review or known uncertainty. | `ATLAS.sources`, `full[].teacher/protocol` | Inventory | — | Basis for the Workstream E proposal. | C / G | Evidence gathered |

### Imported open items (not re-verified today; source given)

| ID | Area | Where | Item | From | Owner/Checker | Status |
|---|---|---|---|---|---|---|
| CP-0012 | P02 | nationaldance · Iberia | Recording is Arrau 1947 on a re-upload channel (provenance) | HANDOFF, 28 works | J / C | Open |
| CP-0013 | P01 | pwsym | Takemitsu Requiem and Dutilleux Métaboles in "The symphony after 1945" though not symphonies | HANDOFF, 28 works | G / C | Open |
| CP-0014 | P02 | 5 makers | Excerpt-only recordings: Kurtág, Partch, Scelsi, Spohr, Chen Yi | HANDOFF, 28 works | C / J | Open |
| CP-0015 | P02 | oratorio · Messiah | Recording is Part 1 only | HANDOFF item 11 | C / J | Open |
| CP-0016 | P03 | Know It Cold | The seven Know It Cold works never had an independent check | HANDOFF item 11 | G / C | Open |
| CP-0017 | P02 | triosonata · Marini | Card still links PHsxWDwb0iU | HANDOFF, Nursery known | C / J | Open |
| CP-0018 | P09 | imppiano, why `imppiano>globalfusion` | "Javanese" for the 1889 Paris musicians, who were Sundanese (West Java) | Encounters REVIEW-1 register | C / G | Awaiting Justin (Encounters) |
| CP-0019 | P04 | dances | 16 dance rows without a rhythm need checking against real scores | HANDOFF item 4 | J / C | Open |
| CP-0020 | P01 | impressionism | 1894 date rests on one composer (rule needs two) | HANDOFF item 12 | G / C | Open |
| CP-0021 | P01 | link motet → Tudor church music | May deserve "grew from" | HANDOFF item 12 | G / C | Open |
| CP-0022 | P09 | Encounters | Encounters framework v2 + REVIEW-1 register await approval; journey 13 and W17 route through it | `spec-encounters/` | J | Awaiting Justin |

## 4. Rules

- No row changes content. Approved rows go to a separate correction batch, built and checked under the build method.
- A finding with no evidence column is not entered.
- Ear-only matters (counts, tempi, what is audible at a timing) are Justin's or are posed as listener questions; no AI states them as fact.
- Scholarly rows record both positions and their sources; they are not called errors.
- When an item is decided, Justin's words and the date go in Decision, and `LOG.md` records it.

---

# 3. Proposed Work Package 1 (Claude)

Date: 2026-12-06. Status: **PROPOSED — awaiting Justin's approval.** Nothing below starts until he says go.

## Aim
Prove the register, the evidence standard and the division of work on a small, musically connected slice before committing to 213 lanterns. A pilot that goes deep on three lanterns tells us more than a shallow pass over all of them, and it tests the Garden ↔ Jungle Gym mapping on one case where the CJG already has facilities and one where it has none.

## The slice
| Lantern | Garden id | Works | Journey it serves | CJG today |
|---|---|---|---|---|
| Imitative motet | `motet` | 7 | 02 From One Voice to Many | Climb 2 Modal polyphony (species 1–5) |
| Fugue | `fugue` | 6 | 02 From One Voice to Many | Climb 13 Imitation and fugue; Forms › Fugue |
| Chaconne & passacaglia | `groundbass` | 7 | 03 The Ground Beneath | nothing (CP-0007) |

Plus the works these journeys need that sit in other lanterns (e.g. Dido's Lament under English opera), so the work-level mapping is tested. "Finding Home" is left to WP2: it has no lantern of its own, and the pilot should first show how a cross-lantern journey is mapped.

## Tasks
| # | Task | Owner | Checker | Output |
|---|---|---|---|---|
| 1 | Approve or amend the register schema and division of work (`REGISTER.md`) | J | — | Decision in LOG |
| 2 | Technical sweep of all 1,404 recording links (does it open and play; title and channel captured) and the 845 score links (does it resolve). Read-only, run through the built-in browser. | C | J spot-checks 10 | `inventory/link-sweep-2026-12.csv`; register rows only for failures |
| 3 | Workstream A on the slice: subject, date, kind, every work's identity, core-star justification, explanations, omissions, sources | **G** | C | Findings in register format |
| 4 | Workstream B on the slice: each hear line, elx and question against its recording and score; the eight-step distinction (hear → apply) applied to each question | C | G | Findings + one redesigned question set per lantern as a *sample*, not a correction |
| 5 | Workstream F checklist (14 criteria) filled for the slice's 20 works | C (technical), J (ear and permissions) | G | Rows completed in `repertoire-inventory.csv` |
| 6 | Workstream C mapper sample: for each lantern, which CJG room, climb, form, score or drill fits; what is missing; what link the brief's Listen–Perform–Analyse–Compose–Transfer sequence would need | C | G | `mapper-pilot.md` |
| 7 | Calibration note: what evidence counted, how long each lantern took, what the schema missed; estimate for the full Phase 2 | C | — | `pilot-report.md` |

ChatGPT receives `PROMPT-FOR-CHATGPT.md` for task 3 and for checking tasks 4–6. Claude-side independent checks go to a separate agent (Fable, per the build method) that has not seen the work being produced.

## Done when
- Every pilot finding has evidence, a type and an owner, and has been checked once.
- Justin has the pilot report and a short tick-box list of decisions in chat.
- The spec folder, register and LOG are pushed to the side branch.

## Not authorised in WP1
Content corrections, new repertoire, new journeys, any change to the Garden or the Jungle Gym, interface changes, deployment, changes to approved baselines. WP1 writes only to `dev/tests/reports/spec-content-pedagogy/` on the `content-pedagogy-review` branch.

## Decisions needed from Justin
1. Approve the register (columns, types, one owner + one checker, ChatGPT on musicology, Claude on evidence and mapping)?
2. Approve the pilot slice (motet, fugue, groundbass), with "Finding Home" deferred to WP2?
3. Run the read-only link sweep of every recording and score link inside WP1 (task 2)?
4. Move "content audit" out of Batch C into this review, leaving Batch C as the smoke-suite assertions and the trial?
5. Route journey 13 and W17 through the Encounters framework (once you approve its register), rather than a separate channel?
6. Keep the register as markdown in the repo (ChatGPT can read it; I report status to you in chat), or would you also like a Sheet you can tick through for the recording checklist?

---

# Appendix: the three pilot lanterns as they stand (Garden main 0218cf2)

Recording and score addresses are given so the identity of each can be checked; for Part B only.

### Imitative motet (`motet`) · Genre · c.1480 · period renaissance

**Brief.** A **motet** is a sacred choral piece in Latin. In the Renaissance motet, every phrase of the text gets its own short melody, which each voice sings in turn, like a **round** that keeps changing. These **points of imitation** make a seamless web of equal voices.

**Deeper.** Josquin’s generation made pervasive imitation the norm: the text is divided into phrases, each set as a **point of imitation**, with cadences overlapped to keep the texture continuous. After the Council of Trent (1545–63) asked for clearly heard words, Palestrina’s smooth, controlled counterpoint, with dissonance limited to passing notes and prepared **suspensions**, became the model taught in counterpoint lessons for centuries; Lassus in Munich and Victoria in Rome and Madrid gave the style sharper text expression. Monteverdi’s generation called this the **prima pratica**: in the 1607 Dichiaratione, Giulio Cesare Monteverdi named Willaert as its perfecter and Zarlino as its theorist, defending a **seconda pratica** in which the words could break those rules. The old style did not disappear; as stile antico it remained the language of church counterpoint throughout the Baroque.

**Who.** Professional singers and composers in the choirs of cathedrals, courts and the papal chapel. Princes such as the Sforza of Milan, the Este of Ferrara and the dukes of Bavaria competed for the best singers; Josquin served the Sforza, the papal chapel and Ferrara, and Lassus led the Munich court chapel for decades.  
**Where.** Cathedrals and private court chapels across Europe, Roman churches and the Sistine Chapel, and convents such as San Vito in Ferrara, whose nuns were famous for their singing.  
**Technology.** Music printing: Ottaviano Petrucci printed polyphony from movable type in Venice from 1501, and partbooks spread motets across Europe. Singers often read from one large choirbook on a stand, each part on its own area of the page.  
**Then and now.** Cathedral, collegiate and school choirs still sing these motets every week. The method of passing a melodic idea from part to part is the basis of every round, **canon** and layered vocal arrangement.

**Hear this first.**
- One voice begins a short phrase and the others enter with the same tune, one after another
- Voices of equal importance, usually four to six, with no accompaniment
- Each new line of text brings a new melody, overlapping with the end of the last

**Elements of music at work.**
- Texture: The imitative motet is **polyphonic**: four to six equal voices, none of them an accompaniment. Each line of text starts a new **point of imitation**, so one voice sings a short idea and the others take it up in turn. Listen to the opening of Josquin’s Ave Maria … virgo serena, where the phrase passes down from the top voice through the others, then to the closing prayer “O mater Dei, memento mei”, which drops the imitation for plain **homophonic** chords.
- Structure: There is no repeating pattern: the **macrostructure** follows the text, one **point of imitation** per phrase of words. Cadences in one voice are usually overlapped by a new entry in another, so the music flows on without stopping. In Palestrina’s Sicut cervus, listen for the moment a new line of text arrives with a new melody while the last one is still finishing.
- Pitch: Melodies move mostly by **steps**, with a few **leaps** that are then filled in by step, and the harmony is **modal** rather than major or minor. Dissonance is controlled: you hear it mainly as passing notes and as prepared **suspensions** that resolve downwards at cadences. Byrd’s Ave verum corpus is a good place to hear how gently the **suspensions** colour each cadence.
- Duration: There is a **beat**, but no strong accent pattern: the rhythm grows out of the stress of the Latin words, and voices rarely move together. Long notes at the start of an entry often speed up into shorter values as the line goes on. In Victoria’s O magnum mysterium, the closing Alleluia switches to a lilting triple **metre**, a clear change from the even flow before it.
- Performing media and timbre: The **performing media** are unaccompanied voices, usually a choir of men and boys, so the **timbre** is blended rather than soloistic. Tallis’s Spem in alium stretches this to forty voices in eight five-part choirs, so the sound moves around the space as the imitation passes from choir to choir.

**Works** (★ = core):
0. Ave Maria … virgo serena (printed by Petrucci) — Josquin des Prez, 1502 · recording https://www.youtube.com/watch?v=kyGlFisv7Ng · score https://imslp.org/wiki/Ave_Maria%E2%80%A6virgo_serena,_NJE_23.6_(Josquin_Desprez)
1. Timor et tremor — Orlande de Lassus, c.1565 · recording https://www.youtube.com/watch?v=KxVCKbX4fss · score https://imslp.org/wiki/Timor_et_tremor,_LV_194_(Lassus,_Orlande_de)
2. Spem in alium — Thomas Tallis, c.1570 · recording https://www.youtube.com/watch?v=3YdZYYZ11Wg · score https://imslp.org/wiki/Spem_in_alium_nunquam_habui_(Tallis,_Thomas)
3. ★ O magnum mysterium — Tomás Luis de Victoria, 1572 · recording https://www.youtube.com/watch?v=MRPEJkoEstc · score https://imslp.org/wiki/O_magnum_mysterium_(Victoria,_Tom%C3%A1s_Luis_de)
4. ★ Sicut cervus (Motets for four voices, book 2; first printed 1581 according to some catalogues, earliest surviving edition Venice 1604) — Giovanni Pierluigi da Palestrina, c.1581 · recording https://www.youtube.com/watch?v=dU7k-hiiVjw · score https://imslp.org/wiki/Sicut_cervus,_PdPWV_Mot183_(Palestrina,_Giovanni_Pierluigi_da)
5. Sacrae cantiones — Raffaella Aleotti, 1593 · recording https://www.youtube.com/watch?v=0nMK5y3mjpM · score none · note: Recording is No. 9, Miserere mei, Deus.
6. Gradualia: “Ave verum corpus” — William Byrd, 1605 · recording https://www.youtube.com/watch?v=Z2ckGcpx6xI · score https://imslp.org/wiki/Ave_verum_corpus,_T_92_(Byrd,_William)

**Try it (perform).** In four groups, sing the opening phrase of Palestrina’s Sicut cervus as a point of imitation, each group entering after the one before. Then compose a new short melody for the next line of text and build a second point the same way.

**Big question.** When every voice sings the same melody at different times, how do listeners still hear the words?

**Analysis questions.**
- Seed · identify · work 0: Identify the texture at the opening of this motet. (hint: Count how many voices are singing in the first few seconds, then listen for when the next voice comes in.)
- Shoot · explain · work 3: Explain how texture is used to make the words clear in this motet. (hint: Listen for passages where all the voices sing the same words at the same time.)
- Bloom · analyse · work 4: Analyse how points of imitation, through textural and structural devices, create unity and variety and shape meaning in this motet. (hint: Track what happens each time a new line of text begins.)

**Sources.**
- Grove Music Online, “Motet”
- Richard Taruskin, The Oxford History of Western Music, vol. 1: Music from the Earliest Notations to the Sixteenth Century (Oxford University Press, 2005)

### Fugue (`fugue`) · Form · c.1650 · period baroque

**Brief.** A **fugue** is built from one short tune, the **subject**, which enters in each voice in turn, like a **round** with rules. Fugues show off **counterpoint**: several independent melodies fitting together.

**Deeper.** Fugue grew from the Renaissance **ricercar** and fantasia (Sweelinck, Frescobaldi). In Bach’s mature fugues, subject, **tonal answer**, **countersubject**, episodes, **stretto** and **pedal point** create long-range tonal architecture: counterpoint working inside decisive functional control.

**Who.** Organists and teachers. Fugue was the test of a composer’s craft, and Bach wrote fugues for worship and for teaching.  
**Where.** Churches (organ fugues), practice rooms and private music-making at the keyboard.  
**Technology.** Tuning systems that let keyboards play in more keys: Fischer’s Ariadne musica (1702) moves through 19 keys, and Bach’s Well-Tempered Clavier (1722) through all 24.  
**Then and now.** Rounds, **canons** and layered loops use the same principle, and composers from Mozart to jazz arrangers keep returning to fugue.

**Hear this first.**
- One voice alone states the subject
- Other voices enter with the same tune at different pitches
- Episodes where fragments of the subject are passed around

**Elements of music at work.**
- Texture: A **fugue** is **polyphonic**: independent voices enter one by one with the same tune, in **imitation**, so the **density** grows from one line to the full texture. In Bach’s Little Fugue in G minor, BWV 578, listen for the subject in the top voice alone, then in each lower voice, until the pedals enter last in the bass. Once all voices are in, the music is full **counterpoint**.
- Structure: The opening, where each voice states the **subject**, is the exposition. After it, **episodes** built from fragments of the subject alternate with full entries in other keys. In Handel’s ’And with his stripes’, listen for the choir’s sections entering one by one with the subject, then for later entries in new keys.
- Pitch: The second voice answers the subject a fifth higher, on the **dominant**, then later entries move through related keys before the **tonic** returns. Some subjects carry striking **leaps** or chromatic lines: the subject of Handel’s ’And with his stripes’ leaps up a sixth and then turns back by step, and Sweelinck’s Fantasia chromatica is built on a falling chromatic line. **Sequence** is common in the episodes.

**Works** (★ = core):
0. Fantasia chromatica — J. P. Sweelinck, c.1610 · recording https://www.youtube.com/watch?v=VrcKoRI-2mI · score https://imslp.org/wiki/Fantasia_cromatica,_SwWV_258_(Sweelinck,_Jan_Pieterszoon)
1. Fiori musicali: ricercars — Girolamo Frescobaldi, 1635 · recording https://www.youtube.com/watch?v=siAaJufDKhk · score https://imslp.org/wiki/Fiori_musicali,_Op.12_(Frescobaldi,_Girolamo) · note: Recording is one ricercar.
2. Praeludium in G minor, BuxWV 149 — Dieterich Buxtehude, before 1707 · recording https://www.youtube.com/watch?v=dLrUKHmZF7E · score https://imslp.org/wiki/Prelude_in_G_minor,_BuxWV_149_(Buxtehude,_Dietrich)
3. Ariadne musica — J. C. F. Fischer, 1702 · recording https://www.youtube.com/watch?v=BsD4BkyCI6c · score none · note: Prélude No. 13 from the collection. Official audio on YouTube (Elisabeth Joyé - Topic).
4. ★ Little Fugue in G minor, BWV 578 (and WTC I, BWV 846) — J. S. Bach, c.1707 · recording https://www.youtube.com/watch?v=vITIeoxcfdM · score https://imslp.org/wiki/Fugue_in_G_minor,_BWV_578_(Bach,_Johann_Sebastian)
5. ★ Messiah: “And with his stripes” — G. F. Handel, 1742 · recording https://www.youtube.com/watch?v=0Rh25hN89B8 · score https://imslp.org/wiki/Messiah,_HWV_56_(Handel,_George_Frideric) · note: Chorus in Part 2.

**Try it (perform).** Sing a short subject as a round in three groups, entering two beats apart. Then have the second group enter a fifth higher to imitate a real fugal answer.

**Big question.** How can one short tune keep a whole piece going without becoming dull?

**Analysis questions.**
- Seed · identify · work 4: Identify the use of texture in this music. (hint: Count the voices as they enter one by one.)
- Shoot · explain · work 5: Explain how the composer achieves unity using structure. (hint: Learn the opening tune, then listen for every time it comes back.)
- Bloom · analyse · work 4: Analyse how textural devices, especially imitation, and the melodic and harmonic devices of each subject entry create unity and variety and shape meaning in this fugue. (hint: Follow the subject through each entry and note the pitch it starts on.)

**Sources.**
- Grove Music Online, “Fugue”
- Alfred Mann, The Study of Fugue (Rutgers University Press, 1958)

### Chaconne & passacaglia (`groundbass`) · Form · c.1620 · period baroque

**Brief.** A **ground bass** is a short bass pattern repeated over and over while the melodies above it keep changing. **Chaconnes** and **passacaglias** are pieces built this way. It is one of music’s oldest tricks and still one of its most powerful.

**Deeper.** Monteverdi’s Lamento della ninfa (1638) sets a free, expressive soprano over a strict descending tetrachord, with a male trio commenting. The friction between fixed bass and flexible melody, including **suspensions** against the ground, is the Baroque **doctrine of the affections** in miniature.

**Who.** Guitarists and dancers in Spain and Italy first, then singers and keyboard players everywhere. The ciaccona reached Italy from Spain, possibly by way of the Americas, as a fast and rowdy dance.  
**Where.** Streets and dance halls, then courts and opera houses, where the lament bass became the sound of grief on stage.  
**Technology.** The five-course Baroque guitar, whose strummed rasgueado patterns made the chaconne a popular dance.  
**Then and now.** Repeating chord loops and bass lines underpin pop, hip-hop and EDM. The progression of Pachelbel’s Canon turns up in hundreds of songs.

**Hear this first.**
- The same short bass line repeating underneath
- Melodies that change, build and overlap above it
- In laments, a slow descending four-note pattern

**Elements of music at work.**
- Structure: A **ground bass** is a short bass pattern repeated throughout while the music above it changes, a form of **ostinato**. In Pachelbel’s Canon, listen to the cello line: the same two bars return again and again while three violins play in **canon** above. Bach’s Chaconne from Partita No. 2 uses its four-bar pattern as the frame for a long set of variations, with a middle section in D major between two in D minor.
- Pitch: The lament bass is a descending four-note **steps** pattern in the **minor**: in Monteverdi’s Lamento della ninfa, listen for A, G, F, E falling over and over under the soprano. The melody is free to clash with the bass, creating **suspensions** that resolve and then clash again. In Purcell’s ’Music for a while’, listen for the ground moving to new keys in the middle of the song before returning home.
- Duration: Chaconnes and passacaglias began as dances in triple **metre**, and Merula’s Ciaccona keeps that lively dance feel. Because the bass fixes the length of every phrase, interest comes from changing the **rhythm** above it. In Pachelbel’s Canon, listen for the violins moving from long notes to faster and faster note values as the piece builds.

**Works** (★ = core):
0. Cento partite sopra passacagli — Girolamo Frescobaldi, 1637 · recording https://www.youtube.com/watch?v=EuM4z0Uydco · score https://imslp.org/wiki/Cento_partite_sopra_passacagli,_F_2.29_(Frescobaldi,_Girolamo) · note: Uploaded by ARD Klassik.
1. Ciaccona — Tarquinio Merula, 1637 · recording https://www.youtube.com/watch?v=4yMcXPcilPo · score https://imslp.org/wiki/Ciaccona,_Op.12_No.20_(Merula,_Tarquinio)
2. ★ Lamento della ninfa — Claudio Monteverdi, 1638 · recording https://www.youtube.com/watch?v=d2lLoPZkR5k · score https://imslp.org/wiki/Lamento_della_ninfa,_SV_163_(Monteverdi,_Claudio)
3. Canon in D — Johann Pachelbel, c.1690 · recording https://www.youtube.com/watch?v=NaRswCCvUCM · score https://imslp.org/wiki/Canon_and_Gigue_in_D_major,_P.37_(Pachelbel,_Johann)
4. ★ “Music for a while” — Henry Purcell, 1692 · recording https://www.youtube.com/watch?v=GxIOmdlZmhw · score https://imslp.org/wiki/Oedipus,_Z.583_(Purcell,_Henry) · note: ‘Music for a while’ is a song in the Oedipus incidental music.
5. ★ Partita No. 2, BWV 1004: Chaconne — J. S. Bach, 1720 · recording https://www.youtube.com/watch?v=44Wz92zQe04 · score https://imslp.org/wiki/6_Violin_Sonatas_and_Partitas,_BWV_1001-1006_(Bach,_Johann_Sebastian) · note: The Chaconne is the fifth movement.
6. Arie, Op. 8: “Che si può fare” — Barbara Strozzi, 1664 · recording https://www.youtube.com/watch?v=1F458aC_FUM · score https://imslp.org/wiki/Arie,_Op.8_(Strozzi,_Barbara) · note: Lament over a descending ground. Ensemble Artaserse, France Musique.

**Try it (perform).** Choose a four-note descending bass (A–G–F–E) and loop it. Over it, take turns improvising: first long notes, then rhythms, then melody. Listen to how the piece grows.

**Big question.** How can repeating the same bass make a piece more intense rather than more boring?

**Analysis questions.**
- Seed · identify · work 3: Identify the use of structure in this music. (hint: Follow the lowest instrument: when does its pattern start again?)
- Shoot · explain · work 2: Explain how pitch is used to create tension. (hint: Listen for the direction of the bass, and for clashes between voice and bass.)
- Bloom · analyse · work 5: Analyse how the conventions of the ground bass, through structural and rhythmic devices, create unity and variety and shape expressive intent in this Chaconne. (hint: In the Chaconne, the last movement, hold on to the four-bar pattern, then listen to how the rhythm above it changes.)

**Sources.**
- Grove Music Online, “Chaconne”
- Richard Hudson, Passacaglio and Ciaccona: From Guitar Music to Italian Keyboard Variations in the 17th Century (UMI Research Press, 1981)
