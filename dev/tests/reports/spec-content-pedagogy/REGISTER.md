# Master content-audit register (v2.3: v2.2 approved by Justin; v2.3 adds task 2 rows, not yet reviewed by him)

Date: 2026-12-06. Status: **APPROVED by Justin, 6 Dec 2026 (D1): "approved, push and build right?" … "agreed and go".** No correction is approved, and nothing in either app has been changed. Rows record findings, not changes.
v2 brings in ChatGPT's Review 1 Part A (`REVIEW-1-chatgpt.md`: "AGREE subject to amendments"); Claude's verification of each point is in `REVIEW-1-register.md`. v2.1 adds the recounts from WP1 task 1 (§6).

This is the single register for the Content and Pedagogy Review. Every Garden content finding from any reviewer is recorded here and nowhere else, and so are the content items still open in earlier registers. Earlier registers stay as history. Their open content items are imported below with a pointer.

## 1. Who does what

| Role | Who | Owns |
|---|---|---|
| Final authority | **Justin (J)** | Approves, rejects, amends, defers or takes over any row. Makes the **final** pedagogical decision on every row. Does every ear-only check (a recording has to be heard before any claim about its audible content is certified). Decides whom to consult on cultural and community questions. Handles anything that needs his scores folder. |
| Development lead and evidence | **Claude (C)** | Keeps the register as the authoritative record. Runs the machine inventory and technical checks (link availability, data structure, how questions line up with works, CJG facilities). Writes Workstream C (mapper), D and E drafts and does its assigned Analysis and Practical items. Checks every ChatGPT-owned finding. |
| Independent reviewer | **ChatGPT (G)** | Leads the musicological and historical pass (Workstream A: P01, P03, P10 claims) on assigned lantern batches. Independently checks Claude-owned findings and drafts. |
| Cultural authority | **Relevant musicians, communities or specialists**, as Justin decides | Neither AI and not the project itself. Where a row turns on cultural knowledge or protocol, the evidence has to come from these people or from their published guidance. Justin decides what the project does with it. |

**Both reviewers make and defend pedagogical judgements.** Justin makes the final decision. A row typed Pedagogical carries the owner's reasoning and the checker's response, not just a question for Justin.

**One owner, one checker.** Each row has exactly one owner and one checker. The owner gathers the evidence and writes the finding. The checker judges **that evidence and reasoning only** and does not re-run the whole investigation or re-audit the lantern. For a Claude-owned row the checker is ChatGPT or Justin, as assigned. For a ChatGPT-owned row it is Claude. This is what stops parallel, duplicate audits.

## 2. Columns

| Column | Meaning |
|---|---|
| ID | CP-0001 onward, never reused |
| Area | P01–P10 (brief §2) |
| WS | Primary workstream A–F. Related workstreams may be cross-referenced in brackets. |
| Criterion | W01–W20 (brief catalogue). More than one may apply. "—" if none. |
| Where | Stable work identity (lantern id · work index · inventory id R0001…) · field (brief, deep, elx, hear, tryit, qs, media, sources, why, glossary) · passage or timing · recording · or CJG room/route |
| Finding | What is the case, in one or two specific, testable sentences |
| Evidence | Quoted field, file and commit, count from a script, or a dated source with URL. No evidence, no row. |
| Type | **Defect** (confirmed error of fact, identity or data) · **Scholarly** (reputable sources disagree) · **Pedagogical** (a judgement about teaching) · **Unverified** (claim not yet checked) · **Inventory** (a fact about what exists, for planning) |
| M/S/C | Must, Should, Could, or **n/a** (inventory-only rows) |
| Proposal | What could be done. Kept separate from the finding and never applied automatically. |
| Owner / Checker | J, C or G |
| **Method** | How the evidence was obtained: source research · score inspection · listening · technical test · script · specialist consultation · pedagogical evaluation |
| **Verified at** | Date, plus the work, recording, edition or repo revision the evidence was checked against |
| Status | see below |
| Decision | Justin's words and the date |

**Status values**

| Status | Meaning |
|---|---|
| Open | Logged, evidence not yet complete |
| Evidence gathered | Owner has finished; awaiting checker |
| Checked | Checker has reviewed the evidence and reasoning |
| Proposed | Proposal sent to Justin |
| **Verified – closed, no change** | Checked and found correct or acceptable. Nothing to build. This is a completed outcome, not unfinished work. |
| **Unresolved** | Checked, but the available evidence can't settle it. The reason is recorded. |
| **Not applicable** | The criterion doesn't apply to this work (e.g. no conventional score exists) |
| **Approved – awaiting build** | Justin approved a correction and it waits for a correction batch |
| Rejected · Amended · Deferred · Justin investigating | As named |
| Done | Approved correction built, checked and released |

## 3. Seed rows (verified 2026-12-06 against Garden 0218cf2 and CJG 9a1892a; method: script unless stated)

| ID | Area | WS | Crit. | Where | Finding | Evidence | Type | M/S/C | Proposal | Owner/Checker | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CP-0001 | P06 | B | W08 | all lanterns · qs | Each command verb is locked to one level: identify/describe/outline → Seed, explain/compare/discuss → Shoot, analyse/evaluate → Bloom (636 of 637; one describe at Shoot). 211 lanterns have exactly 3 questions, one per level. *Review 1:* the verb distribution alone doesn't show that every question is poorly differentiated. The actual musical demand of each question still needs inspecting. | script over `full[].qs`; verb × stage counts: describe4 115, identify4 90, outline4 7, explain5 182, compare5 25, discuss5 5, analyse6 150, evaluate6 62, describe5 1 | Pedagogical (structural pattern confirmed; effect on learning not yet assessed) | Must | Inspect musical demand on the pilot. Then consider redesigning around musical complexity and the phases, with verbs following from the task. Pilot in WP1. See also CP-0035. | C / G | Evidence gathered |
| CP-0002 | P06 | B | W06 | all lanterns · qs | Questions follow a small set of templates ("Explain how [element] and [element] create…"). *Review 1:* consistent syntax can support learning. The problem arises only where the template replaces musical specificity. | top openings: "Explain how EL and EL and" 19, "Explain how EL is used to" 17, "Explain how EL and EL create" 17, "Explain how contrast is achieved through" 13 … | Pedagogical | Should | Judge on the pilot where the template displaces specificity. Same redesign path as CP-0001. | C / G | Evidence gathered |
| CP-0003 | P04 | B | W02 | all lanterns · hear | All 636 "Hear this first" lines are statements; none is phrased as a question. **Revised after Review 1:** declarative guidance is not a defect in itself, and explicit guidance can help beginners. The finding to test is whether each line *supports* or *pre-empts* discovery, given the learner's likely prior knowledge. Four approaches are legitimate: direct instruction, guided listening, discovery question, analytical investigation. | script: 636 lines, 0 phrased as questions | Pedagogical | Should | Assess per line on the pilot. Justin decides how far the listener-question rule extends (Flag 7). Don't convert every statement into a question. | C / J | Evidence gathered |
| CP-0004 | P07 | C | W04 | fugue · tryit | The fugue activity starts as a round (identical entries two beats apart, i.e. a canon) and then adds an answer at the fifth. A round can be a useful preliminary experience, but a transposed entry alone doesn't produce workable fugal counterpoint (subject–answer–countersubject, tonal answer). | `full.fugue.tryit` | Pedagogical (candidate) | Should | Re-examine against CJG Climb 13 and Forms › Fugue, which already teach subject and answer. | G / C | Open |
| CP-0005 | P07 | C | W04 | serialism · tryit | A twelve-note row is sung "on solfa with Curwen hand signs". **Revised after Review 1:** movable-do solfa isn't inherently inappropriate for non-tonal material. The question is *how* it's used here: as an intervallic reference, or in a way that implies a tonic. Using solfa doesn't by itself show that the activity teaches tonality. | `full.serialism.tryit` | Pedagogical (question, not a defect) | Should | Expert check (J, Kodály practice): does the wording frame the syllables as an intervallic reference? Options: chromatic syllables, or numbers 0–11. | J / G | Open |
| CP-0006 | P01/P02 | A (F) | — | fugue · work 4 | Composite entry: "Little Fugue in G minor, BWV 578 (and WTC I, BWV 846)" puts two works under one recording and one date. Already on HANDOFF item 11. Confirmed by Review 1. | `nodes.fugue.works[4]` | Defect | Should | Split, or choose one work (J). | C / G | Checked |
| CP-0007 | P07/P08 | C | W05 | groundbass ↔ CJG | **Narrowed after Review 1 and the WP1 mapper:** the CJG has no *dedicated* ground-bass facility. "Ground bass" appears 3 times: the Gym's Pachelbel preset, Forms › Theme and variations, and Climb 13's recordings-to-find list. The mapper found substantial reusable facilities (Gym loop with Andalusian and Pachelbel presets; Theme and variations; Climb 5; Climb 6's Handel passacaglia). It hasn't been established that the CJG has *no practical home* for ground-bass learning: existing harmonic, melodic, rhythmic and compositional facilities may serve. Dido's Lament, the brief's model, sits under another lantern. | CJG `index.html` grep; `gx_data.js` | Inventory | n/a | Mapper (WP1 task 6) investigates reusable components before recording a gap. Development need not authorised. | C / G | Evidence gathered (mapper §3; candidate gaps await G) |
| CP-0008 | P08 | C | — | CJG routes | CJG deep links reach only a room, `climbs/N` or `forms/<key>`. No route opens a score, passage, exercise, drill or level, so the brief's "lead directly to a particular work, passage, exercise" can't be met today. | CJG `applyRoute` L3336, L3344–3346; independent pre-check (`pilot/CHECK-1-independent.md`): extra "/" segments ignored, unknown names open Seed, no query strings | Inventory | n/a | Link scheme proposed in `pilot/mapper-pilot.md` §4 (proposal only). | C / G | Evidence gathered (pre-checked; awaiting G) |
| CP-0009 | P07 | C/D | W15 | CJG | There are no keyword hits for serial or twelve-note organisation, process and phasing, text setting, or timbre as material. **Revised after Review 1:** keyword absence doesn't show that the relevant musical functionality is missing. Reusable facilities need investigating before any gap is declared. Journeys 06, 10, 11, 12 and 16 may lack a practical home. | CJG `index.html`: 0 hits for tone row, serial, phasing, text setting | Inventory (gap unconfirmed) | n/a | The mapper records each as "verified capability gap" only after a reusable-facility check. | C / G | Open |
| CP-0010 | P02 | F | W07 | all · media | **Corrected and recounted.** Of 1,449 repertoire entries: 1,404 have a recording metadata row, 45 (in 12 lanterns) have none. **1,360 have a direct recording URL; 89 don't** (the 45 with no row, plus **44 rows that exist but carry no URL**, e.g. chorale#3, anthem#1, villancico#4, airdecour#0, masque#0 and #3, balladopera#2 and #3). 845 have a score URL and **604 have none**. 446 of the 1,404 rows have an empty note; across all 1,449 entries, **491** have no note. An empty note isn't the same as a missing performer credit. An absent score isn't automatically a defect: some music has no conventional score, and some scores are unpublished, restricted or unavailable through legitimate public sources. Missing recordings are disclosed on the card ("No reliable recording yet" plus a Spotify search). | `inventory/recount.js` over `full[].media` at 0218cf2 (6 Dec, WP1 task 1); lanterns with no rows: holymin, quartetnow, artjazz, conopera, newchoral, vocalens, electroac, generative, soundscape, screengame, postclassical, globalfusion | Inventory | n/a | WP1 task 2 sweep with explicit verification categories. Each missing score is classed as missing, not applicable, restricted or unpublished. **Sweep done 6 Dec** (`inventory/LINK-SWEEP.md`): 2,203 of 2,205 links resolve; failures CP-0060 to CP-0063; provisional missing-score classes CP-0064. | C / G | Checked (Review 1 figures confirmed by recount); sweep done |
| CP-0011 | P10 | E | — | all · sources, teacher, protocol | Existing scholarly layer: 2–4 sources per lantern, teacher boxes on 7 lanterns, a protocol field on 1 plus site-wide protocols, and no per-recording performer credit field beyond the note. There's no **structured** record of specialist review or known uncertainty. *Qualified after Review 1:* the Nursery already acknowledges unverified details in its text. Having a source record doesn't establish adequate evidentiary coverage (see CP-0043). | `ATLAS.sources`, `full[].teacher/protocol`, `nursery_data.js` | Inventory | n/a | Basis for the Workstream E proposal. | C / G | Evidence gathered |
| CP-0045 | P04 | B | — | all · el, elx | **New (recount).** v1 said "3 elements explanations per lantern", which was wrong. Selected element tags (`el`): 3 on 145 lanterns, 4 on 67. Available explanations (`elx`): 3 on 126, 4 on 82, 5 on 4. Motet: tags tex, str, pit, dur; explanations also include pmt. | `inventory/recount.js` at 0218cf2 | Inventory | n/a | Task 4 checks whether each lantern's `elx` beyond its tags is shown and used. | C / G | Checked (confirms Review 1) |

### WP1 pilot rows (6 Dec 2026; detail in `pilot/task4-listening-questions.md` and `pilot/mapper-pilot.md`)
Owner C, checker G for every row. All rows have had an independent pre-check by a separate agent (`pilot/CHECK-1-independent.md`), whose corrections are applied. They await ChatGPT's check (Part B).

| ID | Area | WS | Where | Finding (short) | Type | M/S/C | Method | Status |
|---|---|---|---|---|---|---|---|---|
| CP-0046 | P06 | B | motet · qs | Shoot question presupposes its answer and its hint supplies it; no passage named; Bloom template + verb-swapped Simpler | Pedagogical | Should | pedagogical evaluation | Evidence gathered |
| CP-0047 | P07 | C | motet · tryit | Entry pitch and extent of imitation unstated, so groups may sing a round; second half (new point) strong | Pedagogical | Should | pedagogical evaluation; to do: score inspection | Evidence gathered |
| CP-0048 | P04 | B | motet · elx | Six checkable claims (Josquin, Palestrina, Victoria, Tallis, Byrd) unverified | Unverified | Should | to do: score inspection, listening | Open |
| CP-0049 | P04 | B | fugue · elx, tryit | "Answer a fifth higher" contradicts the card's own entry order for BWV 578 (each lower voice) | Unverified (likely Defect) | Should | card text; listening guide; to do: score inspection | Evidence gathered |
| CP-0050 | P04 | B | fugue · elx | "And with his stripes" subject "leaps up a sixth and then turns back by step": doubtful; no pitches proposed | Unverified | Should | to do: score inspection | Open |
| CP-0051 | P02 | F (A) | fugue · work 3 | Ariadne musica recording may be a prelude only | Unverified | Should | to do: metadata, listening | Open |
| CP-0052 | P06 | B | fugue · qs | Seed and Shoot generic (hints carry them); Bloom 26-word template + Simpler; no comparison across fugues | Pedagogical | Should | pedagogical evaluation | Evidence gathered |
| CP-0053 | P04 | B | groundbass · hear, elx | "Four-note" lament generalisation; the Garden's own opera card calls Dido's bass chromatic | Pedagogical (data inconsistency) | Should | card text; to do: score inspection | Evidence gathered |
| CP-0054 | P06 | B (A) | groundbass · qs | Bloom asks for "ground bass conventions" in an unaccompanied violin Chaconne where the pattern is often implied | Pedagogical (Scholarly element) | Should | pedagogical evaluation; to do: score inspection, source research | Evidence gathered |
| CP-0055 | P04 | B | groundbass · elx | Six checkable claims unverified (Pachelbel ×2, Bach, Monteverdi, Purcell, Merula) | Unverified | Could | to do: score inspection, listening | Open |
| CP-0056 | P07 | C | groundbass · tryit | Well scaffolded embody → transform; no reflect step | Pedagogical | Could | pedagogical evaluation | Evidence gathered |
| CP-0057 | — | C | CJG levels | CJG has 7 levels, not 6; Level 7 = Stage 6 Extension (RECONCILIATION corrected) | Defect (Claude's inventory) | Should | code inspection | Evidence gathered (pre-checked) |
| CP-0058 | P08 | C | CJG Forms › Fugue | Not a live form; a pointer to Climb 13; `#forms/fugue` opens nothing (RECONCILIATION corrected) | Defect (Claude's inventory) | Should | code inspection | Evidence gathered (pre-checked) |
| CP-0059 | P07 | C | CJG Climb 13 · answer | CJG always places the fugal answer a fifth above and says so; shared wording with the Garden (CP-0004, CP-0049) | Pedagogical (shared; CJG outside correction scope) | Should | code inspection | Evidence gathered (pre-checked) |

Cross-cutting results on the pilot: **CP-0035** confirmed in code (`card.js` 367). **CP-0045** proposed Verified – closed, no change. **CP-0003** proposed Unresolved pending Justin's Flag 7 decision (three hear lines give away the Seed question's answer). **CP-0001** stays Must; the fix is redirected from verbs to phase coverage and passage specificity.

### WP1 task 2 rows (link sweep, 6 Dec 2026; detail in `inventory/LINK-SWEEP.md`)
Owner C, checker J (spot-check of ten) for every row. Method: technical test, at 0218cf2.

| ID | Area | WS | Where | Finding (short) | Type | M/S/C | Method | Status |
|---|---|---|---|---|---|---|---|---|
| CP-0060 | P02 | F | atsistage#6 · media | Recording link (aso.gov.au clip) redirects to an NFSA page about the retired Australian Screen Online; the clip is no longer at this address (it may be elsewhere at NFSA) | Defect | Should | technical test | Evidence gathered |
| CP-0061 | P02 | F | frottola#4 · score | CPDL page served a bot check (HTTP 403); not bypassed, so not verified | Unverified | Could | technical test; to do: Justin opens it | Open |
| CP-0062 | P02 | F | concertonow#3 · score | AMC score link opens the oboe-and-piano version of Bird Spirit Dreaming, not the orchestral score | Unverified (likely Defect) | Could | technical test | Evidence gathered |
| CP-0063 | P02 | F | lauda#4, postromsong#6, ausmodern#0, artjazz#1, serialism#6, thirdstream#6 · media | Recording links go to store pages (Presto ×1, AMC product ×5); a learner reaches a purchase page, not a recording | Inventory (Restricted) | Should | technical test | Evidence gathered |
| CP-0064 | P02 | F | 604 works without a score | Provisional classes: 176 pre-1900 probably missing (24 with an IMSLP candidate found by search, unconfirmed), 121 1900–54 missing or restricted, 231 probably restricted, 76 probably not applicable | Inventory | n/a | script; IMSLP API search | Evidence gathered |

### Imported open items (not re-verified; source given)
Here a Review 1 "AGREE" means the item belongs in the register, not that its underlying claim has been proven.

| ID | Area | Where | Item | From | Owner/Checker | Status |
|---|---|---|---|---|---|---|
| CP-0012 | P02 | nationaldance · Iberia | Recording is Arrau 1947 on a re-upload channel (provenance) | HANDOFF, 28 works | J / C | Open |
| CP-0013 | P01 | pwsym | Takemitsu Requiem and Dutilleux Métaboles sit in "The symphony after 1945", though neither is a symphony. A work needn't be a symphony to shed light on the symphony's history, but its purpose there has to be explicit. | HANDOFF, 28 works | G / C | Open |
| CP-0014 | P02 | 5 makers | Excerpt-only recordings: Kurtág, Partch, Scelsi, Spohr, Chen Yi. Excerpts aren't necessarily unsuitable; check each excerpt against its purpose. | HANDOFF, 28 works | C / J | Open |
| CP-0015 | P02 | oratorio · Messiah | The recording is Part 1 only. Check that it matches the portion the card intends. | HANDOFF item 11 | C / J | Open |
| CP-0016 | P03 | Know It Cold | The seven Know It Cold works never had an independent check | HANDOFF item 11 | G / C | Open |
| CP-0017 | P02 | triosonata · Marini | The card still links PHsxWDwb0iU (recording identity) | HANDOFF, Nursery known | C / J | Open |
| CP-0018 | P09 | imppiano, why `imppiano>globalfusion` | "Javanese" for the 1889 Paris musicians, who were Sundanese (West Java) | Encounters REVIEW-1 register | C / G | Awaiting Justin (Encounters) |
| CP-0019 | P04 | dances | 16 dance rows without a rhythm, to be checked against reliable notation and sources | HANDOFF item 4 | J / C | Open |
| CP-0020 | P01 | impressionism | The 1894 date rests on one composer; the house rule needs two | HANDOFF item 12 | G / C | Open |
| CP-0021 | P01 | link motet → Tudor church music | May deserve "grew from". Needs supporting musicological evidence. (Pilot lantern: in WP1 task 3.) | HANDOFF item 12 | G / C | Open |
| CP-0022 | P09 | Encounters | Encounters framework v2 and its REVIEW-1 register await approval. Journey 13 and W17 route through it (D5, approved 6 Dec). Cross-referenced, not duplicated. | `spec-encounters/` | J | Awaiting Justin |

### Imported from ChatGPT's preliminary review (Review 1 §5, temporary ids M01–M22)
Candidate audit items, **not verified Part B findings**. Every row is Open. Where a row overlaps a seed row, the cross-reference is given and the row is kept only because it is a distinct finding. CP-0035 in particular stays separate from CP-0001: authoring questions at different levels is not the same as producing an "easier" question by swapping its opening verb.

| ID | Was | Area | WS | Where | Item | Type | Owner/Checker | Status |
|---|---|---|---|---|---|---|---|---|
| CP-0023 | M01 | P01 | A | all · core stars | Educational justification for each core work, beyond historical prominence | Pedagogical | G / C | Open |
| CP-0024 | M02 | P01/P02 | A (F) | all · media | Comparative performance and interpretation: is one recording adequate for the intended learning? | Pedagogical | G / C | Open |
| CP-0025 | M03 | P03 | A | brief, deep, why | Historical teleology: newer musical languages presented as solutions to supposed deficiencies in earlier music | Pedagogical | G / C | Open |
| CP-0026 | M04 | P03 | A | e.g. monody | Aesthetic assumptions stated as fact (e.g. the supposedly greater emotional directness of monody) | Pedagogical | G / C | Open |
| CP-0027 | M05 | P03 | A | all | Generalising from particular works to whole genres, styles or periods | Pedagogical | G / C | Open |
| CP-0028 | M06 | P03 | A (B) | sonata form | Tension between the introductory structural model and the deeper acknowledgement of historical diversity | Pedagogical | G / C | Open |
| CP-0029 | M07 | P03 | A | Romantic symphony | Universal claim about the influence of Beethoven's Ninth | Unverified | G / C | Open |
| CP-0030 | M08 | P03 | A | free atonality | Asserted link between the absence of tonal organisation and short musical structures | Unverified | G / C | Open |
| CP-0031 | M09 | P07 | C | free atonality · tryit | Singing a chromatic scale C to C doesn't necessarily remove a sense of tonal centre | Pedagogical | C / G | Open |
| CP-0032 | M10 | P07 | C | sonata form · tryit | Starting a melody on soh doesn't necessarily establish a modulation | Pedagogical | C / G | Open |
| CP-0033 | M11 | P07 | C | minimalism · tryit | Separate gradual phasing from abrupt rhythmic displacement in the activity | Unverified | G / C | Open |
| CP-0034 | M12 | P07/P09 | C (A) | globalfusion · tryit | A generic mix of irregular metre, drone and a lowered-second mode may conflate distinct musical practices (route through Encounters, CP-0022) | Pedagogical | G / C | Open |
| CP-0035 | M13 | P06 | B | all · qs "Simpler" | A "Simpler" question is generated by replacing Analyse or Evaluate with Describe while the rest of the task stays the same (see CP-0001) | Pedagogical | C / G | Open |
| CP-0036 | M14 | P06 | B | qs | Leading questions that prescribe expressive or historical conclusions | Pedagogical | C / G | Open |
| CP-0037 | M15 | P04/P06 | B | qs, hear | Questions that don't name a specific enough passage, movement or excerpt | Unverified | C / G | Open |
| CP-0038 | M16 | P06/P08 | B | qs, tryit | Too few opportunities for students to frame their own musical inquiries | Pedagogical | C / G | Open |
| CP-0039 | M17 | P06 | B | answer ladder, checklist | Too few means for independent learners to judge the quality of their answers | Pedagogical | C / G | Open |
| CP-0040 | M18 | P06 | B (A) | qs, deep | Separating documented expressive intention from the listener's interpretation | Pedagogical | G / C | Open |
| CP-0041 | M19 | P08 | C | tryit, CJG | Completing an exercise doesn't necessarily show transferable musical understanding | Pedagogical | C / G | Open |
| CP-0042 | M20 | P09 | A (E) | all | Canon formation: the institutional circumstances that decide whose music is preserved and performed | Pedagogical | G / C | Open |
| CP-0043 | M21 | P10 | E | sources | Source traceability at the level of each claim, not just a general bibliography | Unverified | C / G | Open |
| CP-0044 | M22 | P08 | D | Nursery | Nursery narratives that present changes between selected works as universal historical developments | Pedagogical | C / G | Open |

Evidence for CP-0023 to CP-0044 is ChatGPT's preliminary Content and Pedagogy Review (6 Dec 2026). Each row needs its own Where, Evidence, Method and Verified-at before it can move past Open. Rows found on the pilot lanterns are worked in WP1, as new rows CP-0046 onward with a pointer back. The rest wait for later batches.

## 4. Rules

- No row changes content. Approved rows go to a separate correction batch, built and checked under the build method.
- A finding with no evidence is not entered.
- Ear-only matters (counts, tempi, what is audible at a timing) belong to Justin or are posed as listener questions. No AI states them as fact, and no audible claim is certified until a person has listened.
- Scholarly rows record both positions and their sources. They are not called errors.
- **Four kinds of verification are kept apart:** technical (does the link work), musical (is it the intended work, and does the passage contain what's claimed), pedagogical judgement (does it teach well), and cultural authority (does it represent a practice as its people would). A row only claims the kind its Method supports.
- Checking is evidence-focused. The checker reviews the owner's evidence and reasoning and doesn't repeat the whole audit.
- When an item is decided, Justin's words and the date go in Decision, and `LOG.md` records it.

## 5. Pedagogical frame for rows (from Review 1, adopted as reference, not as a design)

Difficulty (Seed / Shoot / Bloom; CJG levels 1–6, with Level 7 as Extension) and musical action (the nine phases) are separate axes. Every phase is open at every level, and only its sophistication changes. A beginner still composes, evaluates and transfers. Example, a recurring pattern:

| Phase | Seed | Shoot | Bloom |
|---|---|---|---|
| Encounter | Hear | Compare recordings | Investigate interpretation |
| Notice | Recognise repetition | Track changes | Identify exceptions |
| Embody | Sing a pattern | Perform layers | Coordinate independent parts |
| Represent | Draw a pattern | Notate a phrase | Annotate a score |
| Understand | Name a feature | Explain its function | Explain interactions |
| Compare | Same or different? | Compare techniques | Challenge classifications |
| Transform | Change a rhythm | Create variations | Develop a composition |
| Reflect | Describe a result | Explain choices | Evaluate alternatives |
| Transfer | Recognise elsewhere | Apply in a new work | Use independently |

## 6. Change log

| Date | Version | Change |
|---|---|---|
| 2026-12-06 | v1 | Draft schema, roles, CP-0001 to CP-0022 |
| 2026-12-06 | v2 | ChatGPT Review 1 Part A taken in. Roles: pedagogical judgement shared, final decision Justin's; cultural authority added. Columns: Method and Verified-at; n/a severity. Statuses: Verified – closed, no change; Unresolved; Not applicable; Approved – awaiting build. Rows: CP-0001/0002 qualified; CP-0003, 0005, 0007, 0009 narrowed to the evidence-supported claim; CP-0010 denominators corrected; CP-0011 qualified; CP-0006 Checked. M01–M22 imported as CP-0023 to CP-0044. §5 two-axis frame. |
| 2026-12-06 | v2.1 | Approved by Justin (D1). WP1 task 1 recounts at 0218cf2: 1,360 direct URLs confirmed (44 rows without a URL found); el/elx counts corrected (new CP-0045); `why` 563 = links 563, one-to-one, none empty; glossary 401 terms, 335 with tags and example (confirmed). |
| 2026-12-06 | v2.2 | WP1 pilot rows CP-0046 to CP-0059 added after an independent pre-check; CP-0007 evidence corrected (three "ground bass" hits) and status moved to Evidence gathered. |
| 2026-12-06 | v2.3 | WP1 task 2 link sweep: rows CP-0060 to CP-0064; CP-0010 updated. |
