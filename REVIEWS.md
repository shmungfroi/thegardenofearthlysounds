# Review queue: Claude ⇄ ChatGPT

How it works:
- **Claude** writes every spec, brief and prompt into `dev/tests/reports/spec-<name>/` and lists it here.
- **ChatGPT** (read-only) reads this file, takes the first item marked **WAITING FOR CHATGPT**, follows that folder's `REVIEW-BRIEF.md` (the full context is in `PROMPT-FOR-CHATGPT.md`), and replies with its review. Name the file it should be saved as.
- **Justin** pastes the reply into Claude and says "ChatGPT review".
- **Claude** saves it as `REVIEW-n-chatgpt.md`, checks every finding against the code and sources, writes `REVIEW-n-register.md`, updates `LOG.md` and this queue, and pushes.

Specs live on the branch named in each row (`main` once Justin says "push docs").

| Item | Folder | Branch | Status | Next |
|---|---|---|---|---|
| Encounters + Encounters lens | `dev/tests/reports/spec-encounters/` | `main` | Review 1 done (5 Dec); Claude's register written | **WAITING FOR JUSTIN**: approve the register → framework v3 → ChatGPT review 2 |
| Whole Garden: function and efficacy | `dev/tests/reports/spec-garden-review/` | `main` | Review 1 done; fixes live 2026.12.06; Back live 2026.12.06.2 | **WAITING FOR JUSTIN**: six screenshots for a visual review 2 (optional); Batch C at his discretion |
| Art pass: overlaps, name fields, overlap test | `dev/tests/reports/spec-art-pass/` | `art-pass-measure` | Framework v1 written 9 Dec; nothing built | **WAITING FOR JUSTIN**: decisions 1 to 18. Also **WAITING FOR CHATGPT**: review of `framework-v1.md` (counts as the rest of R008's overlap part) |
