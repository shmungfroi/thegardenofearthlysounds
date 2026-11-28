# Independent check: review items 1-4 (commit 7de0b9c against 541f634)

Date: 29 Nov 2026. Checker did not build this. Nothing was edited except this report.
Scope: `git diff 541f634 7de0b9c` excluding `dev/tests/reports`, `index.html`, `gx_data.js`. Focused check of the diff, plus four suites run through the new runner.

## Verdict: NOT READY (one Must)

`nurserytest` fails at 7de0b9c under the new runner, so `sh dev/run_tests.sh` exits 1. Everything else in the spec checks out.

Note: while this check was running, `dev/tests/nurserytest.py` was changed in the working tree by someone else (04:05, uncommitted: base renamed `-2`, `later_links.py` replayed onto the base). That change is not part of 7de0b9c and was not checked here. It looks aimed at M1; it will need its own run, and S1 and S2 below still apply to it.

## What was run

| Check | Result |
|---|---|
| `python3 dev/patches/later_links.py` | "already patched" for `src/build.py`, `src/template.html`, `card.js` |
| `./build.sh` twice | `0 name clashes`; `version: 2026.11.29 · build 2299eef` both times; `index.html` sha256 `9066e017c4f4…` before, after first and after second build; `git status --short` clean |
| `node --check card.js` | passes |
| Inline script of built `index.html` extracted, `node --check` | passes (one script, 237,775 characters) |
| `sh -n dev/run_tests.sh`, `sh -n dev/resume.sh` (`/bin/sh` is dash) | pass |
| All `dev/tests/*.py`, `later_links.py`, `now_rise.py`, `version.py` parse | pass |
| `grep /home/claude dev/tests/*.py` | none (only `dev/tests/retired/` and the documented fallback in `dev/resume.sh` lines 4 and 8) |
| Late links in `index.html` (`class="lk i late"`) | 10 |
| Late links recomputed from `gx_data.js` (type `i`, source year > target year, commons excluded) | the same 10: fugue>chorale, tragedie>overture, operaseria>mass, anthem>oratorio, cantata>villancico, comedieballet>masque, operaseria>zarzuela, suite>viol, opcomique>singspiel, melodrama>singspiel |
| Browser, Fugue card open | lit fugue>chorale computes `stroke-dasharray: 0.6px, 1px, 0.6px, 3.4px`; six other lit influence links stay `0.6px, 2.4px`; keyboard tour says "Fugue later influenced Chorale prelude"; ordinary links unchanged ("grew from", "was influenced by") |
| Browser, card Connections | Fugue: "Influenced: Chorale prelude · later" (only that entry marked). Chorale prelude: "Borrowed from: Fugue · later" (only that entry). "Made possible by" still shows the ◆ event buttons with dates |
| Browser, Guide | legend has the paired-dots wording; footer ends "Version 2026.11.29 · build 2299eef (quote this when you report something)", block, 11px; no console errors |
| `sh dev/run_tests.sh nosuchsuite` | `FAIL … exit 2; no errors line (…)`, summary line with commit, exit 1 |
| `sh dev/run_tests.sh cardtest nowtest jtest nurserytest` | PASS, PASS, PASS, FAIL; exit 1; 5 min 7 s |

Read-through results:
- Runner (`dev/run_tests.sh`): pass needs exit 0 and last `^errors` line exactly `errors []`; timeout (124), crash (non-zero exit) and a missing errors line all go to FAIL with a reason; summary prints commit, counts and failed names; final `[ "$fail" -eq 0 ]` sets the exit code. No bashisms. All 15 listed suites print `errors` through `print('errors', …)`; `nowtest` now does too. `livetest` is out of the list and in `dev/tests/retired/` with a README.
- `card.js` line 416-418: for kind `e` the first and second `if` are skipped (`kind === 'n'` short-circuits before `N[z]` is read) and the third statement runs the same `else if (ctx.event) … else …` chain as before. Event branch identical. For kind `n`, `nav(...)` runs once as before, then the mark is added before the `why` span.
- `src/template.html`: every former `VERB[t][…]` use (hover tip in `hits`, `traceAt`, `keyTrace` tip, `keyTrace` `say`, `linkBetween`) now goes through `VB(p, t)`; `p` is the map's own link path in each (from `BY`, built from `#map .lk`). `'late'` is not a `VERB` key, so `[...p.classList].find(c => VERB[c])` still returns `i`. New comments in template and card code are `/* */`; no new `//`.
- `src/build.py` line 401: commons links become kind `c` first, so they are never marked; rule matches the card's rule (same years, same direction).
- `src/version.py`: hash is taken with the meta blanked, so re-running on its own output gives the same result.
- `dev/resume.sh`, `dev/patches/now_rise.py`: repo path comes from the script's own location; the symlink line is gone.

## Findings

| id | Finding and evidence | Level | Proposed fix |
|---|---|---|---|
| M1 | `nurserytest` fails at 7de0b9c: `FAIL nurserytest exit 0; errors ['rest 1440 map home differs from the base [0]', … ]`, 12 errors (six map states at 1440 and at 390). Cause: the base (c288402 code + today's `gx_data.js`, `/tmp/nzbase-abd54a303d07`) has `class="lk i"` on the ten links that the build now writes as `class="lk i late"`. Direct comparison of `#map` markup: 20 differing lines, all the ten late links; identical after replacing `class="lk i late` with `class="lk i` (on a load where the stars agreed, see S2). The same check was already failing before this commit for a different reason (`/tmp/tests_8d35bb6.log`: `rest … differs from the base`), so the new base cured the data difference but item 2 opened a new one. | Must | Make the rest check ignore this intended difference: either normalise the build side in the map comparison (`.replace(/class="lk i late/g, 'class="lk i')`) or replay `later_links.py` onto the base before building it. Then run the full runner and show `15 passed, 0 failed`. |
| S1 | Stale base can be reused silently. `nurserytest.py` rebuilds the base only `if not os.path.isfile(BASE + '/index.html')`, but `git archive c288402` already puts an `index.html` there. If the copy/patch/build step fails or the 420 s limit kills the run mid-build, the first run fails loudly and every later run skips the rebuild and compares against the old-data page. | Should | Write a marker file (e.g. `BASE/.built`) after `build.sh` succeeds and test for that instead; or build in a temp folder and rename. |
| S2 | Star positions are not stable from load to load, in the base and in the build alike, so the rest map comparison can fail by chance. Six fresh loads each at 1440: the `#stars` data hashed to one of two values (build: 4 × `e55de4`, 2 × `5e53f0`; base 6 × `e55de4`; an earlier run of three gave build 3 × `5e53f0`, base 2 × `e55de4` and 1 × `5e53f0`). Example: one star at x 1503.8 on one load and 1501.7 on another. Not caused by this commit, but it matters now that a failed suite stops the run. Cause not confirmed; text measured before the web font arrives is the likely one (fonts reported loaded 2 of 3 at 1.3 s in every load). | Should | In the rest check, wait for `document.fonts.ready` before the first grab and/or leave `#stars` out of the map comparison (or retry a differing state once). Separately worth a look in the page itself: stars shift about 2 px between loads. |
| S3 | `CLAUDE.md` "Build and test" still says 14 suites print `errors []`, `nowtest` prints `[]` unlabelled, and `livetest` is stale. After this commit: 15 suites, PASS/FAIL lines, non-zero exit, `livetest` retired. (`CLAUDE.md` is not in the diff. `claude/HANDOFF.md` in the project could not be read from here; it may need the same update.) | Should | Update the three lines; mention `dev/patches/later_links.py` and `VERSION` (bump on each push to `main`). |
| C1 | `card.js` line 418 `if (kind === 'n') {} else if (ctx.event) …` works but reads oddly; an empty block invites a later "tidy" that breaks the event branch. | Could | `if (kind === 'n') { nav(…); if (late) h('span', 'late', li, ' · later'); } else if (ctx.event) { … } else …` |
| C2 | `src/version.py` inserts the meta after `<meta charset="utf-8">`. If that exact tag ever changes, no meta is written, the script still prints a version, and the Guide footer silently loses its version line. | Could | `assert blank in s` after the insert step. |
| C3 | `dev/resume.sh` line 8 tests `-d "$HERE/.git"`; in a git worktree `.git` is a file, so the script falls back to `/home/claude/thegardenofearthlysounds`. | Could | Use `-e`. |
| C4 | On timeout the runner kills only the Python process; the suite's local server (and possibly Chrome) stay alive holding the port. Older behaviour, now more visible. `nurserytest` took about 4 min 20 s of its 7 min limit here, more when the base has to be rebuilt. | Could | Run each suite in its own process group and kill the group, or have suites install a SIGTERM handler; consider a longer limit for `nurserytest`. |
| C5 | Guide legend explains the paired dots but not the card's "· later" mark; the mark has no explanation of its own (the "why" sentence below it carries the meaning). | Could | Add a `title` to the mark, or a few words to the legend ("marked 'later' on the card"). |
| C6 | For information: four influence links join lanterns of the same year (monody>sacredconcerto 1602, clconcerto>symconc 1770, clsonata>duosonata 1760, sonataform>symphony 1740). They are not marked, which matches the spec (strictly later). Unlit late links look the same as other influence links, also per spec ("when lit"). | Could | None needed. |

## Spec, item by item

1. Runner, paths, livetest, nowtest, nurserytest base, resume/now_rise: done as specified. The runner does its job, which is how M1 surfaced.
2. Later links: done as specified; 10 links; idempotent; event links in the card unchanged; no other behaviour change found in the diff.
3. Version: done as specified; deterministic; shown in the Guide footer.

Not run: the other 11 suites and the glossary audit (focused check; run the full runner once after M1 is fixed, before any push).

**NOT READY**
