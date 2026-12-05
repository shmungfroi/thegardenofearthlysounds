# Master content-audit register (draft for Justin's approval)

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
