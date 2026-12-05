# Whole Garden: correction register from ChatGPT review 1 (6 Dec 2026)
Source: `REVIEW-1-chatgpt.md` (ChatGPT, 6 Dec; repository source only, no rendered site, no screenshots).
Checked by Claude (Opus) against `main` d0a4e15 (site files = live 2026.12.05 · build da15442). Line numbers are `src/template.html` and `card.js`.
Verdicts: **Confirmed** (true in the code) · **Confirmed, worse** · **In part** · **Already addressed** · **Test** (needs people or devices, not code) · **Contested**.
Priority: **Must** / **Should** / **Could**. **Approved in full by Justin, 6 Dec 00:27 ("approve all").** Built as `dev/patches/garden_review_1.py` (Batches A and B); Batch C (verification and trial) at Justin's discretion.

## Found by Claude while checking (ChatGPT did not report these)
| id | Finding | Evidence | Priority |
|---|---|---|---|
| K1 | **Text boxes are hijacked by map shortcuts.** The global key handler skips `input` but not `textarea`. In a journey stop note, a listening-task prompt or a Nursery note, typing `/` jumps to Search and the rest of the sentence goes there; arrow keys move the map instead of the cursor (and can close the panel); `+` and `-` zoom. The Shift handler (trace mode) has the same gap. My glossary boxes are safe (they use `quiet()`). | template 1155, 1196; unguarded boxes 1567, 1619, 2088. Reproduced in headless Chromium: typing `a/b+c-d` into a `jr-note` box left `a` in the box and focus in Search; ArrowLeft did not move the cursor. | **Must** (small fix: guard `input, textarea, select, [contenteditable]` in both handlers) |
| K2 | **Only 9 of 213 lanterns are forms.** Kinds in the data: Genre 143, Style 38, Convention 20, Form 9, Region 3. The Guide says "Lanterns are the forms." This strengthens 2.4. | `gx_data.js` `"kind"` counts; Guide 1395 | Should (wording decision) |
| K3 | **"15/15 PASS" means "no crashes" for most suites.** A suite passes when it exits 0 and logs `errors []`. Only `nurserytest` (layout and rest-of-page diff), `searchtest`, `jtest` and `myglossarytest` add errors when a behaviour is wrong. The other 11 print states without checking them. | `dev/run_tests.sh` lines 16–19; `dev/tests/*.py` | Should (strengthens 8.5) |
| K4 | **The "year each began" wording is mine.** It comes from Claude's review prompt and the Guide's spire line ("blooms where its oldest form begins"), not from the cards, which state the house rule correctly. | PROMPT-FOR-CHATGPT.md line 16; template 1395; card.js 424 | Should (part of 6.2) |

## Confirmed defects (ChatGPT FAIL rows)
| id | Finding | Verdict | Proposed change | Priority |
|---|---|---|---|---|
| 4.3 | Global keydown not scoped | **Confirmed, worse** (see K1) | Guard all text fields; then retest selects, menus and cards | **Must** |
| 6.1 | Storey heights follow content, not years; not disclosed | **Confirmed** (`build.py` 23–27: weight = lanterns in period + 12; linear within each storey). This per-era scale is part of the approved `baseline-2` ("storeys have a per-era scale"), so it was chosen, not hidden. But "time is honest" asks that it be said | One Guide sentence: each storey is drawn as tall as its music needs, so equal heights are not equal spans of years; dates are on the gutter. No rebuild | **Must** |
| 6.2 | Lantern dates: "began" vs "two composers working" | **In part** (K4). The cards are right; the Guide and Claude's brief are loose | Guide and brief say what a lantern's date means (the card's rule), once, the same way | Should |
| 2.7 | Card says "Borrowed from" where the Guide says "influenced" | **Confirmed** (card.js 415; Guide 1396). Borrowing is a stronger claim | Card label → "Influenced by" (the reverse label "Influenced" already matches) | Should |
| 2.4 | "Lanterns are the forms" but most are genres, styles, conventions | **Confirmed, worse** (K2) | Guide: "Lanterns are the forms, genres and styles…", with the kind shown on each card (it already is) | Should |
| 4.4 | Trail × is an `<i role=button>` inside a button: no tab stop, no keyboard | **Confirmed** (template 1213). Also invalid: an interactive element nested inside a button | Separate real `<button>` for removal | Should |
| 4.5 | Gold (grew from), red (reacted against), green (from the commons) differ by colour only | **In part**: red is already dashed (`build.py`, `stroke-dasharray="4 3"`; ChatGPT read the CSS only). Green commons links were colour-only | Green commons links (not influence) get a dash-dot; the Guide names red dashes and green dash-dots | Should (preview first) |
| 5.1 | Listen comes after kicker, tags, lineage, notices, brief, routes and styles | **Confirmed** (card.js 288–337). Also runs against Justin's own principle, aural before visual | Lift a compact "Hear this first" line (the ★ core work) to just under the title and any cultural notice; full Listen list stays where it is | Should (preview first) |
| 1.5 / 4.8 | Phone rail labels 7px, title 10.5px | **Confirmed** (template 306–307) | Built: two rows of six, 10px labels, 44px targets, every tool on screen | Should |
| 3.2 | README says search highlights first; it opens the card | **Confirmed** (README 11; template 1292–1293). The Guide is right | Update README line 11 | Could (docs) |
| 8.5 | `f6test` prints states without asserting | **Confirmed** (K3: true of 11 suites) | Add checks to the older suites, starting with deep links, pin/open and keyboard | Should |

## ChatGPT QUERY rows: what the code shows
| id | Verdict | Note |
|---|---|---|
| 1.2, 1.6, 4.9 | Test | Needs the six screenshots and rendered measurement |
| 1.3, 5.6, 5.10, 3.4, 6.8 | Test | Belong in the trial (section 10) |
| 3.8 | Confirmed as described (`replaceState`, template 1424) | Back button leaves the Garden rather than stepping back. Deliberate? Justin to decide; test first |
| 3.9 | Confirmed (gutter, breadcrumb, minimap hidden on phones, template 303–324) | Fold into the parked phone zoom work |
| 3.10, 7.9 | Test | School-device listening check |
| 3.11 | Confirmed (localStorage) | One line in the Guide already says it "stays in this browser"; a shared-device note for teachers could be added |
| 4.10, 4.11 | Test | VoiceOver/NVDA pass |
| 5.4, 5.7, 6.3, 6.5, 6.7, 6.11, 7.3, 7.5, 7.6, 8.7, 8.8 | Test (content sampling) | One risk-based content audit covers these; 6.7 ("Made possible by") is a wording check of the event links |
| 7.7 | Agree | English only for now |

## PASS rows
Agreed, with no change: 1.1, 1.4, 2.1–2.3, 2.5, 2.6, 3.1, 3.3, 3.5–3.7, 4.1, 4.2, 4.6, 4.7, 5.2, 5.3, 5.5, 5.8, 5.9, 6.4, 6.6, 6.9, 6.10, 7.1, 7.2, 7.4, 7.8, 8.1–8.4, 8.9–8.11. Correction to 8.4: the runner does fail a suite on errors, but see K3 for what it checks.

## Top five (ChatGPT) and Claude
1. Listening first: agree (5.1), as a compact line, not a reordering of the whole card.
2. Honest time: agree, and first in order: one Guide sentence (6.1) and one dating rule (6.2, K4).
3. Mobile and equitable interaction: agree, with K1 ahead of everything else because it loses students' typing.
4. Nursery as entry point: agree to test before adding anything.
5. Verification before features: agree (K3, 8.5) and the trial (section 10).

## Proposed order if approved
- **Batch A (Must, small, one build):** K1/4.3 key guard; 6.1 Guide sentence; 6.2/K4 dating wording; 2.7 label; 2.4/K2 Guide wording; 3.2 README. Focused check of the diff, full suite, preview.
- **Batch B (Should, visual, preview first):** 5.1 Hear-this-first line; 4.5 relationship marks; 4.4 trail removal button; 1.5 phone labels.
- **Batch C (verification):** assertions in the older suites; content audit sample; the educational trial.

## Decisions for Justin
1. Approve this register (all, or by row).
2. 6.1: "do it" (6 Dec). Wording in the preview Guide: "Storeys are not drawn to one scale of years: each is as tall as the music it holds, so a crowded century takes more room than a quiet one. Read the dates on the left, not the distances."
3. 3.8: decided 6 Dec 00:27, Back steps back; plus a visible way back to the last card (proposal `BACK-PROPOSAL.md`, awaiting yes).
4. 5.1: preview the "Hear this first" line before deciding.
5. The trial (section 10): rolled out at Justin's discretion.
