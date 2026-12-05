# Work Package 1: register, inventory and a three-lantern pilot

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
