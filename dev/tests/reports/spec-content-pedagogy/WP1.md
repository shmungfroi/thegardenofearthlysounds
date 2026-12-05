# Work Package 1: register, inventory and a three-lantern pilot (v2)

Date: 2026-12-06. Status: **APPROVED by Justin, 6 Dec 2026 (D1–D6): "approved, push and build right?" … "agreed and go".** WP1 is read-only. Neither app changes.
v2 brings in ChatGPT's Review 1 Part A ("WP1 is suitable for approval once Claude reconciles these findings"). The reconciliation is done in REGISTER v2.

## Aim
Prove the register, the evidence standard and the division of work on a small, musically connected slice before committing to 213 lanterns. A deep pass on three lanterns tells us more than a shallow pass over all of them. It also tests the Garden ↔ Jungle Gym mapping on three different cases.

**The pilot can succeed even if it turns up substantial defects or unresolved evidence.** Its job is to establish a dependable review method, not to make three lanterns look complete.

## The slice
| Lantern | Garden id | Works | Journey it serves | CJG today | Integration challenge it tests |
|---|---|---|---|---|---|
| Imitative motet | `motet` | 7 | 02 From One Voice to Many | Climb 2 Modal polyphony (species 1–5) | Transfer from foundational contrapuntal exercises to real historical repertoire |
| Fugue | `fugue` | 6 | 02 From One Voice to Many | Climb 13 Imitation and fugue (Forms › Fugue is only a pointer to it, CP-0058) | Whether the existing dedicated CJG functionality goes deep enough |
| Chaconne & passacaglia | `groundbass` | 7 | 03 The Ground Beneath | no dedicated facility (CP-0007) | Building a pathway from existing facilities where no dedicated sequence exists |

The slice also includes the works these journeys need from other lanterns (e.g. Dido's Lament under English opera), so the mapping is tested at work level. "Finding Home" waits for WP2.

**Known limit.** All three lanterns are Renaissance and Baroque. The method this pilot proves is not presumed to work for the whole Garden. Two **later validation pilots** are recorded here. They are not part of WP1: contemporary or electroacoustic music (where the score may not be the main representation of musical thought), and a culturally specific collaborative work routed through Encounters.

## Tasks
| # | Task | Owner | Checker | Output | State |
|---|---|---|---|---|---|
| 1 | Approve register v2 and the division of work. Recompute the disputed counts (elx, direct recording URLs, `why` correspondence, glossary) against the pinned baseline. | J (decision); C (recompute) | G | Decision in LOG; corrected counts in RECONCILIATION v2.1 | **Done 6 Dec** |
| 2 | Technical sweep of all recording URLs (1,360) and score URLs (845). Each link gets one **verification category** (below). Empty notes and missing performer credits are recorded separately, and each of the 604 missing scores is classed as missing, not applicable, restricted or unpublished where that can be told. Read-only, through the built-in browser. | C | J spot-checks 10 (calibrates the technical process only) | `inventory/link-sweep-2026-12.csv`; register rows only for failures | **Done 6 Dec** (`inventory/LINK-SWEEP.md`; CP-0060–0064); J's ten-link spot-check open |
| 3 | Workstream A on the slice: subject, date, kind, each work's identity, core-star justification (CP-0023), explanations, omissions, sources, claim-level traceability (CP-0043), CP-0021 | **G** | C | Findings in register format | Prompt ready: `PROMPT-FOR-CHATGPT-PART-B.md` |
| 4 | Workstream B on the slice: each hear line, elx and question checked against its recording and score. Apply the two axes (difficulty × phase); test whether hear lines support or pre-empt discovery (CP-0003); check generated "Simpler" questions (CP-0035) and the actual musical demand of each question (CP-0001). **Any audible claim that needs listening goes to Justin.** | C | G | `pilot/task4-listening-questions.md` + one sample question set per lantern (not a correction) | |
| 5 | Workstream F checklist (14 criteria) for the slice's works. Each criterion may be marked **Unresolved** or **Not applicable** with a reason. No work is declared fully verified unless the evidence supports it. | C (technical), J (ear and permissions) | G | `pilot/task5-checklist.csv` | |
| 6 | Workstream C mapper sample (fields below), with an independent check of the CJG route inspection (CP-0008) and a reusable-facility search before any gap is recorded (CP-0007, CP-0009). | C | G | `pilot/mapper-pilot.md` | |
| 7 | Calibration report: what evidence counted, how long each lantern took, what the schema and mapper missed, whether both are adequate, and an estimate for the full Phase 2 | C | G | `pilot/pilot-report.md` | |

Claude-side independent checks go to a separate agent that hasn't seen the work being produced. Task 3 is ChatGPT's and starts when Justin pastes the Part B prompt.

### Task 2: verification categories
| Result | Meaning |
|---|---|
| Resolves | The address returns an accessible resource |
| Metadata retrieved | The apparent title, uploader or publisher is available |
| Playback available | Playback was actually established in the tested environment |
| Identity verified | It is the intended composition, movement or version |
| Musical content verified | The passage contains the musical features claimed (needs a person listening, or score evidence) |
| Restricted | Access, copyright, institutional or cultural conditions prevent ordinary use |
| Unverified | The available evidence isn't enough |

A working YouTube URL is not the same thing as a verified educational recording. The machine sweep can reach "Playback available" at most.

### Task 6: what the mapper records (pedagogical specification, not new interface fields)
The mapper answers more than "which CJG room does this lantern open?" It answers: *what musical understanding should this encounter develop, what does the learner need to know already, and what musical experience will build that understanding?*

| Field | Purpose |
|---|---|
| Garden lantern ID | Stable historical entry point |
| Work and passage ID | The specific musical material |
| Musical objective | The knowledge or musicianship being developed |
| Prerequisites | Skills, vocabulary and aural understanding needed |
| Learning phase | Encounter, notice, embody, represent, understand, compare, transform, reflect or transfer |
| Difficulty | Seed / Shoot / Bloom, with the CJG level mapping |
| Listening experience | Material and focus of attention |
| Performing experience | Embodied or instrumental application |
| Composing experience | Creative manipulation of the idea |
| Analytical evidence | How the learner shows understanding |
| Scaffolding | Guidance, examples, alternatives, growing independence |
| Existing CJG facility | Reusable practical resources (including ones not named for the topic) |
| Verified capability gap | What those resources can't do at present |
| Return connection | Garden repertoire through which the learning extends |

## Done when
- Every pilot finding has evidence, a type, a method, a verified-at stamp and an owner, and has been checked once.
- There is an explicit record of completed, unresolved and not-applicable checks for every pilot work and criterion.
- The calibration report says whether the register and mapper are adequate as they stand. If not, it says what has to change before larger batches are commissioned.
- Justin has the pilot report and a short tick-box list of decisions in chat.
- The spec folder, register and LOG are pushed to the side branch.

## Not authorised in WP1
Content corrections, new repertoire, new journeys, any change to the Garden or the Jungle Gym, interface changes, deployment, changes to approved baselines, lifting the CJG link hold. WP1 writes only to `dev/tests/reports/spec-content-pedagogy/` on the `content-pedagogy-review` branch.

## Decisions (all approved 6 Dec 2026)
| # | Decision | Review 1 | Justin |
|---|---|---|---|
| D1 | Register v2 (amended columns, statuses, roles, CP-0023–0044) | Approve | Approved |
| D2 | Pilot slice motet, fugue, groundbass; Finding Home in WP2 | Approve | Approved |
| D3 | Read-only link sweep with the seven verification categories | Approve | Approved |
| D4 | Content audit out of Batch C; Batch C keeps smoke-suite assertions and the educational trial | Approve | Approved |
| D5 | Journey 13, W17 and CP-0034 through Encounters | Approve | Approved |
| D6 | Repo register authoritative; a Sheet only as a checklist view | Approve | Approved |
