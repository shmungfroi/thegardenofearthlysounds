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
| Whole Garden: function and efficacy | `dev/tests/reports/spec-garden-review/` | `main` | Review 1 done; register approved (6 Dec 00:27); batches A+B built on `garden-review-1`, in the preview | **WAITING FOR JUSTIN**: "push" to go live; yes/no on `BACK-PROPOSAL.md`; screenshots for a visual review 2 |
