# The Garden of Earthly Sounds: rules for every Claude session

Owner: Justin Ossher (music teacher, Sydney). Live: https://shmungfroi.github.io/thegardenofearthlysounds/ (GitHub Pages from `main`). Preview: https://claude.ai/artifact/3kcmFsn1jajLacaxz9Wy9K.

## Start here
1. Run `sh dev/resume.sh` (clone with enough history, symlink, build, print file hashes).
2. Read `claude/HANDOFF.md` in the claude.ai project "garden of earthly sounds" (current state, open items, standing rules). Read only what the task needs.
3. Compare the printed hashes with the preview (`list_files`) and the live site (built-in browser, `fetch(..., {cache:'no-store'})`). If the preview is ahead, bring its files in first.

## Never lose work (the Nursery was built three times because of this)
- A session's workspace is temporary and is lost on restarts. **Commit and push work in progress to a side branch at every milestone**: `git -c push.negotiate=true push -u origin <branch>`. Never keep work only on disk.
- Agents write their reports to a file as they go, and those reports are saved to the claude.ai project as soon as they exist.
- Push to `main` only with Justin's explicit go ("push", "publish the live site"). Never commit to `baseline-2`.
- Push a checked commit with `git push origin <commit>:refs/heads/main`. If git says "unrelated histories" or "non-fast-forward", run `git fetch --depth=50 origin main <branch>` and `git merge-base --is-ancestor origin/main <commit>`; retry the push once. Never force-push.

## Specs and briefs (Justin, 5 Dec 2026: "always maintain specs and briefs")
- Every framework, spec and outside-review brief lives in the repo at `dev/tests/reports/spec-<name>/`, pushed to a side branch as soon as it is written, so Claude and ChatGPT read the same copy.
- Keep them current: when a decision, approval or review changes the plan, update the spec in the same session, with the date and Justin's words.
- Each spec folder holds `framework-vN.md` (or spec), `REVIEW-BRIEF.md` (for an outside reviewer) and `PROMPT-FOR-CHATGPT.md` (a self-contained paste; ChatGPT may not open links), plus the review findings and decisions as they come in.
- `REVIEWS.md` (repo root) is the Claude ⇄ ChatGPT review queue. When Justin pastes a ChatGPT review ("ChatGPT review"), save it as `REVIEW-n-chatgpt.md`, verify every finding against the code and sources, write `REVIEW-n-register.md`, update `LOG.md` and the queue row, and push. ChatGPT's standing instructions: `dev/tests/reports/CHATGPT-PROJECT-INSTRUCTIONS.md`.

## Build and test
- `./build.sh` must print `0 name clashes`. Patches in `dev/patches/` are idempotent; the Nursery runs `nursery.py` after `phone_zoom.py`.
- `sh dev/run_tests.sh` (~9 min, foreground, long timeout): prints PASS/FAIL for each of 18 suites and a summary with the commit; exits non-zero if any fails. `sh dev/run_tests.sh cardtest nurserytest` runs only those. Paths come from `dev/tests/_env.py` (no machine paths). Logs in /tmp/garden-test-logs. `livetest` is retired (old painted Garden).
- `nurserytest` compares the page against the pre-Nursery code rebuilt with today's data; a later non-Nursery patch that changes the map must be added to its replay list.
- Release identity: bump `VERSION` (YYYY.MM.DD) on each push to main; the Guide footer shows it with the build hash. Then push a release branch `release-YYYY.MM.DD` at that commit (Justin, 6 Dec: "definitely"); tag pushes are refused from Claude sessions (HTTP 403), so releases are branches, like `baseline-2`. Restore one with `git clone --branch release-YYYY.MM.DD …`. A second release on the same day is `YYYY.MM.DD.2` (VERSION and branch).
- Run the full suite once before a push, not after every small fix.
- Checks scale with risk: new features get a full independent check (an agent that did not build it). Small fixes get a focused check of the diff only.

## Standing rules (Justin)
- Framework and approval before multi-step builds; preview before visual changes unless he says publish; "don't change anything else" means report, don't fix; silence is not approval.
- Code trap: a `//` comment mid-line has broken the page three times. Use `/* */` and parse-check with `node --check`.
- No sound in the page (works are linked, never played). Australian spelling. "Elements of music", never "concepts". Levels are Seed / Shoot / Bloom (= NSW Stage 4 / 5 / 6). Never abbreviate "Aboriginal and Torres Strait Islander".
- Scores: real sources only (IMSLP etc.), cropped and credited; never engraved from memory.
- Kodály syllables follow note values: ta, ti, ti-ti, tika, tim-ka, ta-a (dotted crotchet), tum (minim; each extra u adds a beat).
- Student-facing design must be crafted and must not look AI-generated.
- `gx_data.js`: targeted string edits only.
