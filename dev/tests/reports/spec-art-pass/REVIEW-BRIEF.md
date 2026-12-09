# Review brief for an outside reviewer (ChatGPT): Garden art pass, framework v1

Owner: Justin Ossher. Site: https://shmungfroi.github.io/thegardenofearthlysounds/ (an interactive map of Western art music history for secondary students; time rises from 800 at the ground to today at the top).
Document to review: `framework-v1.md` in this folder (branch `art-pass-measure`). Evidence: `measurements.md`, `shots/`, `mockups/`. The full context is also in `PROMPT-FOR-CHATGPT.md` in case links do not open.
Nothing in it is built. It is a plan awaiting Justin's approval. This review also stands as the rest of R008 for the overlap part.

## Context you need
- Justin's rule (7 Dec 2026): no label, line or element may overlap, clip or crowd another. All prose is his to reword; the plan only marks placeholders.
- Justin's decision (9 Dec 2026): name fields must ask contributors to give themselves a made-up name, for student privacy.
- The page: seven spires and the commons side by side; lanterns (forms, genres, styles) sit in them at their year; a dashed garden wall on the right carries small arch-shaped gates (encounters with other traditions); a zoom "ladder" sits bottom right; cards open on the right, sheets on the left; a "Return to …" pill appears after a card is closed.
- Standards: accuracy and honest gaps over polish; design that is crafted and does not look AI-generated; black, ivory and gold; Poiret One and Outfit; built mainly for iPad and laptop, usable on a phone.

## What to check
1. **Item 0 (privacy):** is every place a name is asked for, stored, shared or printed covered? Any path missed? Is "leave saved names, ask from now on" (decision 4a) defensible for a school setting?
2. **Each fix (1 to 5, S1 to S7):** does the cause follow from the measurements? Would the recommended option remove the overlap in every measured state? What would it break?
3. **The safe box:** is one shared mechanism sound, or does it hide a risk (performance, camera jumps, names moving far from their lanterns)?
4. **Touch targets:** is 44 × 24 px with 24 px grouping right for the gates, or should it be 44 × 44? Is a 30 px gate lane enough beside a phone's edge-swipe zone?
5. **Decision 8:** should a control floating over a draggable map count as an overlap? Is the ladder's own column the right answer on laptop and iPad?
6. **The test plan:** would `overlaptest` (groups A1 to A8) catch each overlap coming back? Any state or screen size missing?
7. **Anything the plan misses** that breaks the rule, especially at iPad sizes, which are not yet measured.

## How to report
A table with: item, PASS / FAIL / QUERY, finding, evidence, suggested change. Then your recommendation on each of decisions 1 to 18, with a one-line reason, and a short overall verdict. Please do not rewrite the framework or draft any of Justin's wording. Name the file your reply should be saved as: `REVIEW-1-chatgpt.md`.
