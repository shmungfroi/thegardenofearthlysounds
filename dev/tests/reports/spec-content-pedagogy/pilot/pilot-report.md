# WP1 task 7: calibration report (INTERIM: Claude's half of the pilot)

Date: 2026-12-06. Author: Claude (Opus 5.5). Status: **interim**. It will be completed when ChatGPT's Part B (task 3 and its checks of tasks 4–6) and Justin's listening checks come back.
Checks run so far: Claude self-check; one **independent check** by a separate agent (Fable) that didn't write the work (`CHECK-1-independent.md`). Not yet run: ChatGPT's check (sent as R007), any listening, any score inspection. The task 2 link sweep ran on 6 Dec (§8).

## 1. What was done
| Task | Result |
|---|---|
| 1 Register and recounts | Approved by Justin (D1–D6). Recounts at 0218cf2 confirmed all of ChatGPT's Part A figures and corrected Claude's elements count (CP-0045). |
| 3 Workstream A | Sent to ChatGPT as relay R007 (6 Dec); awaiting reply |
| 4 Listening, explanations, questions | 11 rows (CP-0046–0056) + cross-cutting results; CP-0035 confirmed in code; CP-0045 proposed for closure with no change (awaiting ChatGPT); CP-0003 proposed Unresolved pending Justin's Flag 7 decision; three sample question sets |
| 5 Recording checklist | 22 works × 14 criteria (286 assessed cells plus Justin's decision column): 1 Defect, 33 Not applicable, 252 Unresolved, each with a reason. **Nothing declared verified.** |
| 6 Mapper | Three lanterns, all 14 fields; two corrections to Claude's own reconciliation (CP-0057 seven CJG levels; CP-0058 Forms › Fugue not live); a shared fugue-answer wording in both apps (CP-0059); CP-0007 narrowed further: ground bass has substantial reusable facilities (Gym loop with Andalusian and Pachelbel presets) |
| 2 Link sweep | **Done 6 Dec**: 2,203 of 2,205 links resolve; 1 broken, 1 bot check, 45 restricted (§8). Justin's ten-link spot-check open. |

## 2. What counted as evidence, and what didn't
- **Counted:** field text at a pinned commit; code at a pinned commit (`card.js` line numbers, CJG `applyRoute`, `FORMS`, `LVN`, `CLRANGE`); script output; one dated web source.
- **Didn't count, and was sent on instead:** Claude's own musical knowledge. Five musical claims looked doubtful (the fugal answer "a fifth higher", the Handel subject, the "four-note" lament, the Ariadne prelude, Bach's Chaconne as a ground). Each became *Unverified* with a method named (score inspection or listening), not a Defect.
- **The bottleneck is clear:** 252 of 286 checklist cells (88 %) are Unresolved because they need the link sweep, a person listening, or a score opened. Text and code inspection alone can't move a recording past "Row and URL present".

## 3. What the independent pre-check found (and what that says about the method)
The separate agent confirmed every count and every code claim about the Garden. It did **not** confirm 12 items, 8 of them Musts, all now fixed:
- **Three mapper claims were wrong about the CJG:** Climb 13 always puts the answer a fifth *above* (Claude had said a learner could discover the fourth-below case there); Climb 13 *does* generate episodes; the listening map is in the Analysis room, not Climb 13. Lesson: function claims about the CJG need the code path read, not the section headings.
- **Two musical overclaims:** Palestrina's entry intervals and a point-vs-canon reason stated as fact (CP-0047); a recalled fugue subject given as pitches (CP-0050). Lesson: Claude's musical recall must never appear as pitch strings in a finding.
- **Process:** a closed status written before the assigned checker had responded (CP-0045); CP-0003 undercounted its own cases (one, not three).
- **Checklist:** three wrong cells and four columns not using the spec's vocabulary.
The rate (12 of ~60 checkable items) supports keeping one independent check per batch in Phase 2.

## 4. What the schema and the mapper missed
1. **Claims inside a field.** One `elx` paragraph holds 3–5 separately checkable claims. The register has one row per finding, so rows CP-0048 and CP-0055 had to list claims inside the Finding cell. **Proposal:** a small `claims` table (claim id, lantern, field, sentence, method, verdict) that the register points to. Otherwise the full Phase 2 would need ~2,000 claim rows in the main register.
2. **"To do" methods.** The Method column records how evidence *was* obtained. Several rows need to say how it *will* be (score inspection, listening). **Proposal:** allow "to do: <method>", as used in task 4.
3. **Checklist granularity.** The 14 criteria work, but "musical_evidence" and "analysis_alignment" depend on whether the card makes a claim or asks a question about that work. Recording that dependency made 33 cells legitimately *Not applicable*. This should be the rule for the full run.
4. **Mapper.** All 14 fields were fillable. *Prerequisites*, *level mismatch* (not in Review 1's list; added) and *verified gap* carried the most information. Reading facilities **by function** rather than by keyword reversed a finding (CP-0007).
5. **Inventory errors surface during mapping.** Both CP-0057 and CP-0058 were found by the mapper, not the inventory. The CJG inventory (RECONCILIATION §2) should be treated as Unverified until each line has been mapped once.

## 5. Time (Claude's side)
Measured wall time: about 10 minutes (08:52 to 09:03 Sydney, 6 Dec) for Claude's drafts of tasks 1, 4, 5 and 6, plus about 6 minutes for the independent pre-check and about 10 minutes to apply its fixes. Claude's text and code work is not the constraint. Checking, scores and listening are.

## 6. Estimate for Phase 2 (provisional)
- **Claude:** text, code and mapping work runs at minutes per lantern. Batch it by journey (10–15 lanterns), with one independent check per batch as the build method requires. The checks, not the drafting, set the pace.
- **Justin:** the listening and permission cells can't be delegated. At the pilot's rate (each work has ~3 ear-only cells), the full repertoire is ~4,300 cells. **Recommendation for WP2 decisions:** sample core-starred works first (466), and use listener questions for the rest.
- **ChatGPT:** Workstream A per batch, as in Part B.
- Revisit after Part B returns.

## 7. Is the method adequate? (provisional answer)
Yes for text, code and mapping, with the two schema additions in §4 and one independent check per batch (§3). Not yet shown for the musical and listening layers: that needs Part B, Justin's ten-link calibration (task 2) and at least one score inspection round.

## 8. Task 2: what the link sweep showed (6 Dec; `inventory/LINK-SWEEP.md`)
- **Speed.** All 2,205 links were checked in about 25 minutes from the built-in browser, using each site's own API (YouTube oEmbed, the IMSLP MediaWiki API) rather than opening pages. A full re-sweep is cheap enough to run before every release.
- **Ceiling.** This sweep topped out at "Metadata retrieved" (WP1 allows "Playback available" only when playback is actually established). It moved the pilot's 22 works no further on identity or content: those cells stay Unresolved until someone listens or opens a score. This confirms §2: **listening and score inspection set the pace of Phase 2**.
- **Link health is good.** One broken link (CP-0060). One bot check that wasn't bypassed (CP-0061). 44 restricted: 38 AMC scores for sale or hire, and six recordings that land on store pages (CP-0063; five Australian, plus one Presto download).
- **Missing scores are a bigger job than broken ones.** Of 604, about 176 pre-1900 works probably have a public-domain score somewhere. A search found IMSLP candidates for 24, and a person still has to confirm each (CP-0064).
- **Schema.** The seven verification categories worked, with two additions: "Fails" for a link that no longer reaches its page, and an "embedding off" note (8 links). The note is harmless while the Garden links out. Performer credits were not recorded by the sweep and stay open.
- **Independent check** (`inventory/CHECK-2-sweep.md`): data complete and counts reproducible. It found 3 Musts (an overstated "Playback available" claim, a mixed "Metadata retrieved" count, and evidence files not saved) and 9 Shoulds. All 12 are applied.
