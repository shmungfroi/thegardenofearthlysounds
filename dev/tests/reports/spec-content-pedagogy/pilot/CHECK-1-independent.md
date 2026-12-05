# CHECK 1: independent check of WP1 pilot tasks 4, 5, 6 and the §1 recount

**Label: independent check.** Date: 2026-12-06. Checker: a separate Claude agent (Fable 5.2) that did not write or see the work being produced. Nothing was edited except this file. Nothing was committed or pushed.

**Checked against:** Garden working tree at `62c86ea` (branch content-pedagogy-review). `git diff 0218cf2 HEAD -- card.js gx_data.js` is empty, so the code and data read here are identical to the pinned baseline 0218cf2. CJG `index.html` at `9a1892a` (1,587,174 bytes, matches the mapper header).

**Tools used:** node (loading `gx_data.js`, re-running `inventory/recount.js`, my own counting one-liners), python/grep over CJG `index.html` and `card.js`, git (read-only), two web searches and two page fetches.

**What I could not check:** no recording was played, no score was opened, nothing was run in a browser. Every musical statement below marked "opinion" is knowledge-based and is **not verification**. The 22 recording and score URLs were not opened. Whether Gym playback actually sounds the bass A–G–F–E was read from code only. The Garden's own routes (`#motet/4`) were not inspected. `pilot/pilot-report.md` (untracked, present in the folder) was not in scope and was not read.

Verdicts: CONFIRMED / CONFIRMED WITH NOTE / NOT CONFIRMED / CAN'T TELL.

---

## A. RECONCILIATION §1 counts

Command: `node inventory/recount.js ../../../../gx_data.js` from the spec folder, plus an independent node one-liner for the rows the script does not cover.

| Row/claim | Verdict | Evidence | Note |
|---|---|---|---|
| Lanterns 213, 212 with full card text, `national` has no works | CONFIRMED | own script: nodes 213, full 212, missing `national:0` | |
| Kinds: Genre 143, Style 38, Convention 20, Form 9, Region 3 | CONFIRMED | own script | |
| 1,449 entries, 466 starred core | CONFIRMED | recount `works: 1449`; own script core 466 | |
| 1,404 metadata rows; 45 entries in 12 lanterns with no row | CONFIRMED | recount `media: 1404`; own script `norow 45 12` | |
| 1,360 direct URLs (1,336 YouTube); 89 without (45 + 44 empty-URL rows) | CONFIRMED | recount `url: 1360, yt: 1336, noUrlAll: 89`, `media rows without url 44` | |
| Score URLs 845 (IMSLP 805, AMC 39, CPDL 1); 604 without | CONFIRMED | recount `score: 845, noScoreAll: 604`; own host split 805/39/1 | |
| Notes: 446 empty in rows; 491 entries without a note | CONFIRMED | recount `emptyNoteInRows: 446, noNoteAll: 491` | |
| Hear lines 636, none a question | CONFIRMED | own script `hear 636, hq 0` | |
| Element tags: 3 on 145, 4 on 67 | CONFIRMED | recount `el per lantern {3:145, 4:67}` | |
| elx: 3 on 126, 4 on 82, 5 on 4 (motet has 5) | CONFIRMED | recount; motet elx keys tex, str, pit, dur, pmt | |
| Questions 637: 3 on 211, 4 on 1 | CONFIRMED | own script | |
| Activity: perform 139, compose 49, listen 24 | CONFIRMED | own script | |
| Sources 2–4 per lantern on 212 | CONFIRMED | own script: 199 with 2, 12 with 3, 1 with 4 | |
| Teacher on 7; protocol on 1 (`pwballet`) | CONFIRMED | own script lists the 7 ids; protocol `pwballet` | |
| Links 563 = why 563, one-to-one, none empty | CONFIRMED | recount: `dupLinks 0, linksWithoutWhy 0, whyWithoutLink 0, emptyWhy 0` | |
| Glossary 401 terms, 335 with tags and example | CONFIRMED | recount `glossary 401 glossmeta 335 … tagged+example 335` | |
| Nursery journeys 1 | CONFIRMED | `Object.keys(window.NURSERY)` = `['sonata']` | |
| §2 "Levels: 6" and "Forms (11) … Fugue" as a home | NOT CONFIRMED | see CP-0057, CP-0058 below | Already caught by the mapper. §2 text is still uncorrected in RECONCILIATION v2.1. |

**§1 is clean. Every figure reproduces.**

---

## B. Task 4 (`pilot/task4-listening-questions.md`)

### B1. Cross-cutting results

| Row/claim | Verdict | Evidence | Note |
|---|---|---|---|
| CP-0035: `card.js` line 367 adds a "Simpler" line by swapping Analyse/Evaluate for Describe | CONFIRMED | `card.js:367`: `if (q.stage === 6 && /^(Analyse\|Evaluate) /.test(q.q)) { … 'Simpler' … q.q.replace(/^(Analyse\|Evaluate) /, 'Describe ') }` | Also conditioned on `stage === 6`. The tooltip reads "The same question one step gentler: describe instead of analyse or evaluate", which is direct evidence of intent and worth quoting in the row. |
| CP-0035: line 384 says each Simpler line suits Music 1 Year 11 | CONFIRMED | `card.js:384`: "Each “Simpler” line suits Music 1 Year 11 (MU1-11L-01 …)" | |
| CP-0035: example sentence for motet | CONFIRMED | `full.motet.qs[2].q` with the verb replaced gives exactly the quoted text | Type Pedagogical, Should: reasonable. |
| CP-0045: line 350 shows every elx, including those beyond the tags | CONFIRMED WITH NOTE | `card.js:350`: `codes = (F.el).concat(Object.keys(F.elx).filter(c => !F.el.includes(c)))`; extra buttons get class `more` (`card.js:352`); `index.html:131` styles `.els>button.more` with a dashed border, not hidden | "Nothing is hidden" is true in code. Each explanation sits behind a button, and the extra ones are styled differently (dashed). Not seen in a browser. |
| CP-0045: "Status → Verified – closed, no change" | NOT CONFIRMED (process) | REGISTER §2 status table: "Verified – closed, no change" means *checked* and found acceptable; the task 4 header says every row is "Evidence gathered (awaiting checker)" | The owner has written a closed status before the checker (G) has responded. Word it as "proposed: Verified – closed, no change". This check supports the code claim, but I am not the assigned checker. |
| CP-0001: 9 pilot questions; demand rises Seed → Shoot → Bloom | CONFIRMED WITH NOTE | 3 lanterns × 3 questions in `full.*.qs` | The count is right. The phase classification is the owner's judgement, reasonable, not a fact. Two Seed questions ("Identify the use of texture/structure in this music") ask for noticing only because their hints do; the row says so in CP-0052 and CP-0054. |
| CP-0001: "Only the single tryit carries them" (embody, represent, transform, transfer) | CONFIRMED | one `tryit` per lantern; no question asks for singing, drawing or making | "Keep as Must, redirect to phase coverage and passage specificity" is a proposal for G and Justin, properly labelled. |
| CP-0003: all 9 hear lines are guided listening; "none gives away an answer … except one partial case (motet line 1)" | NOT CONFIRMED | `full.fugue.hear[0–1]`: "One voice alone states the subject", "Other voices enter with the same tune at different pitches" against the Seed question "Identify the use of texture" (hint: "Count the voices as they enter one by one"). `full.groundbass.hear[0]`: "The same short bass line repeating underneath" against the Seed question "Identify the use of structure" (hint: "when does its pattern start again?") | By the row's own test there are **three** partial cases, one per lantern, all at Seed. The verdict "supports discovery" may still be right (scaffolding for beginners), but the count of one is wrong and the evidence for closing is thinner than stated. |
| CP-0003: "Every card's **Big question** is already a genuine discovery question" | CONFIRMED WITH NOTE | `full.*.q` for the three lanterns are open questions (e.g. groundbass: "How can repeating the same bass make a piece more intense rather than more boring?") | The card labels this field **"Evidence question"** (`card.js:360`), not "Big question". "Big question" is a Nursery heading (`nursery_data.js`, `bigHead`). Use the card's label. |
| CP-0003: proposed "Verified – closed, no change for the pilot" | CONFIRMED WITH NOTE | checker for CP-0003 is J (REGISTER row) | It is correctly worded as a proposal. Given the three partial cases, "Unresolved pending Justin's Flag 7 decision" fits the evidence better than closed. |

### B2. Rows by lantern

| Row/claim | Verdict | Evidence | Note |
|---|---|---|---|
| CP-0046 quotes (works 0, 3, 4; question and hint text) | CONFIRMED | `full.motet.qs` matches word for word | Type Pedagogical / Should is reasonable. |
| CP-0046 proposal names "O magnum mysterium" and "jacentem in praesepio" as the contrast | CONFIRMED WITH NOTE | no score opened by owner or by me | Posed as a question, so nothing is asserted. **Opinion (medium confidence, not verification):** the clearest chordal passage in Victoria's motet is usually taken to be "O beata Virgo"; check the score before these two text cues go to Justin as the sample. |
| CP-0047 tryit quote | CONFIRMED | `full.motet.tryit` | |
| CP-0047: "Palestrina's point brings voices in at the fifth and octave" | NOT CONFIRMED (overclaim) | stated as fact; Method column says "pedagogical evaluation" only | **This is a score claim stated as fact.** It must go to score inspection (IMSLP link is on the card). **Opinion (medium-high confidence, not verification):** I believe it is true of Sicut cervus. |
| CP-0047: "…which is what makes it a modal point of imitation rather than a canon" | NOT CONFIRMED (reasoning) | — | **Opinion (high confidence):** the entry interval is not what separates a point of imitation from a canon. A canon can be at the fifth; a point of imitation can be at the unison or octave. The difference is that a canon follows strictly throughout, while a point imitates only the opening and then goes free. The pedagogical point (same-pitch entries make a round) stands; the reason given does not. Reword before Justin sees it. |
| CP-0047: Climb 13 Modal practice "generates imitation at chosen intervals" | CONFIRMED | CJG L6800 `data-c13sys="modal">Modal (Renaissance)`; L6811 follower options: octave below, 5th below, octave above, 5th above; L6822 "Try · write the leader; the follower writes itself" | |
| CP-0048: five elx claims quoted | CONFIRMED WITH NOTE | `full.motet.elx` tex, str, dur, pmt | **A sixth work-specific claim is missing:** `elx.pit`, "Byrd's Ave verum corpus is a good place to hear how gently the suspensions colour each cadence." The checklist (R0192) says Byrd's claim is "listed in CP-0048"; it is not. |
| CP-0048: "IMSLP scores are linked for works 0, 2, 3, 4" | CONFIRMED | `full.motet.media[0,2,3,4][1]` (also 1 and 6) | Type Unverified is right. "Claude's knowledge agrees … but that isn't evidence" is the correct stance. Opinion: I also have no reason to doubt the five. |
| CP-0049 quote ("a fifth higher, on the dominant"; tryit repeats it) | CONFIRMED | `full.fugue.elx.pit`; `full.fugue.tryit` | |
| CP-0049: in BWV 578 the second entry comes in below the soprano | CONFIRMED WITH NOTE | Not verified by score. Supporting evidence the row missed: (1) the card's **own** `elx.tex` says "the subject in the top voice alone, then in each lower voice, until the pedals enter last", so the card contradicts itself between `tex` and `pit`; (2) a published listening guide gives the order soprano, alto, tenor, bass (pedals) | **Opinion (high confidence, not verification):** the answer enters in the alto a fourth below. The row is correctly typed Unverified and sent to score inspection. Add the internal contradiction as evidence; it is checkable from the data alone and makes this a stronger row. |
| CP-0049 (not in the row): the CJG uses the same wording | CONFIRMED (new) | CJG L6806 "The answer is in the dominant key, a 5th higher"; L6857 "Answer … a 5th higher (real or tonal)" | Worth a cross-reference. Any rewording decision touches both apps. |
| CP-0050 quote ("leaps up a sixth and then turns back by step") | CONFIRMED | `full.fugue.elx.pit` | |
| CP-0050: subject recalled as F–D♭–E♮–F | CAN'T TELL | The cited page says only "a five-note theme"; it names no pitches | The row is honest that the search did not settle it, and correctly sends it to score inspection. **Opinion (medium-high confidence, not verification):** the subject is C–A♭–D♭–E♮–F (up a minor sixth, down a fifth, down a diminished seventh, up a semitone). If so, the owner's recalled pitches are wrong in their first notes, although the conclusion (not "back by step"; the diminished seventh is the striking interval) would hold. **Remove the specific pitch string from the finding** or mark it clearly as unreliable recollection; a five-note theme does not fit a four-note recollection. |
| CP-0050: "No. 25 in some numberings" | CONFIRMED WITH NOTE | not checked against an edition | Opinion: consistent with the Novello/Watkins Shaw numbering. |
| CP-0051: note says "Prélude No. 13 from the collection" | CONFIRMED | `full.fugue.media[3][2]`; no score URL | Type and method reasonable. |
| CP-0052 quotes (works 4, 5, 4; "34-word question"; no question on works 0–2) | CONFIRMED | `full.fugue.qs`; Bloom question has 26 words by my count ("Analyse how textural devices … in this fugue.") | **Word count is wrong: 26, not 34.** Minor. The `ricercar>fugue` link exists. |
| CP-0053 quote (hear line 3) and Monteverdi A–G–F–E | CONFIRMED WITH NOTE | `full.groundbass.hear[2]`; `elx.pit` names A, G, F, E | Two additions: (1) the same generalisation is in `elx.pit` ("The lament bass is a descending four-note steps pattern in the minor"), which the row does not cite; (2) the Garden's **opera** card already describes Dido correctly ("a descending chromatic bass repeats throughout"), so the inconsistency is between two Garden cards and can be shown from data without a score. |
| CP-0053: Dido ground G–F♯–F–E–E♭–D then a cadence | CONFIRMED WITH NOTE | sent to score inspection in the row | **Opinion (high confidence, not verification):** correct. |
| CP-0054 quotes (works 3, 2, 5) | CONFIRMED | `full.groundbass.qs`; `elx.str` "frame" | |
| CP-0054: in the Chaconne "the four-bar pattern is often implied harmonically rather than played as a literal bass" | CONFIRMED WITH NOTE | Method column says "pedagogical evaluation" only | A score and scholarly claim stated as fact. **Opinion (high confidence):** it is standard and correct. Add "score inspection / source research" to the method, since the row itself flags a Scholarly element. |
| CP-0055: five claims | CONFIRMED WITH NOTE | `full.groundbass.elx` | Quotes are right. Not listed: "Chaconnes and passacaglias began as dances in triple metre" (historical, belongs to task 3) and "the violins moving from long notes to faster and faster note values" (Pachelbel, `elx.dur`). Opinion: claims 1–4 match my knowledge. Could is reasonable; (5) correctly goes to Justin. |
| CP-0056 tryit quote | CONFIRMED | `full.groundbass.tryit` | "the CJG Gym can play the loop" is code-read only (see D below). |
| §3 sample sets | CONFIRMED WITH NOTE | labelled illustrations; timings left blank | "Sing the opening four notes, then come in again two beats later" (Victoria) and "write a four-bar subject and let the app make its answer" assume details not checked. Acceptable as illustrations if that label stays attached. |

---

## C. Mapper (`pilot/mapper-pilot.md`)

### C1. Corrections rows

| Row/claim | Verdict | Evidence | Note |
|---|---|---|---|
| CP-0057: `LVN` has 7 levels, names as quoted | CONFIRMED | CJG L2290: `const LVN=['','First steps','Foundation','Developing','Intermediate','Senior','Advanced','Extension']` | |
| CP-0057: stage pairing 1–2 = Stage 4, 3–4 = Stage 5, 5–6 = Stage 6, 7 = Stage 6 Extension | CONFIRMED | CJG L2298 comment "Justin-approved mapping: 1-2 = Stage 4 …" and `CURR.nsw.lv` | The pairing is with NSW stages. "Seed ≈ 1–2 …" follows via `card.js:383` (Seed = Stage 4, Shoot = Stage 5, Bloom = Stage 6). Sound inference; keep the "≈". |
| CP-0057: `CLRANGE` climb 9 [4,7], 12 [5,7], 13 [2,7] | CONFIRMED | CJG L4003: `[[1,5],[3,6],[1,5],[1,4],[1,3],[2,5],[4,6],[3,6],[4,7],[6,6],[2,6],[5,7],[2,7]]` | Type Defect (in Claude's own inventory) is right. |
| CP-0058: Fugue entry has no `live:true`; pointer text as quoted | CONFIRMED | CJG L6057: `{k:'fugue',t:'Fugue',l:6,stp:11,fam:'Counterpoint',p:'Built in climb 13: canon and invention at Level 4 and 5, the modal or tonal fugue at Level 6.'}`; the other 10 forms all carry `live:true` | |
| CP-0058: `#forms/fugue` lands on the Forms room with nothing open | CONFIRMED WITH NOTE | CJG L3345: `if(r==='forms')F.open=sub&&FORMS.some(f=>f.k===sub&&f.live)?sub:null;` | True in code. Not run in a browser. |
| CP-0008: `applyRoute` behaviour | CONFIRMED WITH NOTE | CJG L3344–3346; `room()` L3336 falls back to `seed` for any unknown name; no `URLSearchParams` or `location.search` anywhere (0 hits) | "Splits on '/' once" is loose: it splits on every "/" and uses the first two parts; anything after is ignored. "Every other route is a room" should add "and an unrecognised name opens Seed". The substance (no sub-section, score, drill, preset, practice or level) is confirmed. **This is the independent route check the register asks for; I am a Claude agent, not G.** |

### C2. Lantern mappings: code facts

| Row/claim | Verdict | Evidence | Note |
|---|---|---|---|
| Climb names and ranges (1 L1–5, 2 L3–6, 3 Tonal architecture, 4 I–IV–V, 5 L1–3, 6 L2–5, 13 L2–7) | CONFIRMED | `CLIMBS` L3313 ff.; `CLRANGE` | |
| Climb 2 "Hear · where you meet it": Lassus two-voice motets (1577), Morley canzonets | CONFIRMED | `C2HEAR` L5656–5657; heading L5805 | |
| Climb 2 "Make · a two-voice piece on your own cantus"; top band asks for imitation and a cadence with a suspension | CONFIRMED | L5826; L5831 Excellent: "imitation between the voices, and a cadence with a suspension" | |
| Climb 2: species 1–5, three voices, stops at three; rule checker links to rule book | CONFIRMED | L5478, L5525 (three voices); L5803 "every checker message links"; four-voice code exists only in the Voices room (SATB chords, L3487) | |
| Climb 13 "Ask" (sing a round); "Hear · a canon made by the app"; "Try · write the leader; the follower writes itself"; "Recordings to find" (Pachelbel, Goldberg, Invention No. 1, Josquin mensuration canons) | CONFIRMED | L6804, L6814, L6822, L6817 | |
| Climb 13 sections 1–7 with the quoted headings; "Understand · the parts of a fugue"; "Compose one for me" | CONFIRMED | L6836–6856 | Headings match exactly. |
| Climb 13 **Modal (Renaissance)** practice | CONFIRMED | L6800, L6806 | |
| "a listening map **in Climb 13**, saved to the journal" (motet); "Listening map · any recording" listed under Climb 13 (fugue) | NOT CONFIRMED | "Listening map · any recording" is a tab of the **Analysis room** (L7102, `AN.tab==='map'`); a second listening map is in Forms (L6655, sonata/rondo "Make"). No listening map in the Climb 13 block (L6700–6930) | The facility exists and does save to the journal (L6682). The location is wrong. Since no route opens an Analysis tab (CP-0008), this matters for the link scheme. |
| Motet gap (a): 0 hits for "underlay", "text setting", "word painting"; 25 "syllable" hits are solfa and rhythm | CONFIRMED WITH NOTE | counts 0 / 0 / 0 / 25; the 25 are solfa, hand-sign and rhythm-name code, plus a repertoire note about a solfège song | Keyword absence, correctly called a candidate. There are 68 hits for "lyric"/"words", not examined by me or mentioned by the owner. A fuller reusable-facility search would look at those before the gap is recorded (CP-0009 rule). |
| Motet gap (b) chain of points; (c) 4–6 voices | CONFIRMED WITH NOTE | canon generator and one exposition only; Climb 2 max three voices | (b) is an inference from reading, properly a candidate. |
| Motet level mismatch: Climb 2 starts at L3; Climb 1 and 13 are the Seed entry points | CONFIRMED | `CLRANGE` | Climb 13 starts at L2, so a Level 1 learner has only Climb 1. |
| Fugue gap (a): "No episode builder: the 33 'episode' hits are explanatory text and the draft-fugue stage" | NOT CONFIRMED | 33 hits is right, but about 20 are rondo and sonata-rondo text. More importantly, **section 6 does compose episodes**: `c13Episode()` L6875 builds a sequence on the subject's first four cells; `c13Fugue()` L6884 inserts "Episode 1" and "Episode 2"; the learner chooses "sequence in 3rds" or "in 6ths" (L6914); L6919 "episodes are sequences on the subject's first bar" | The owner asked the checker to confirm this. Answer: the app generates episodes and offers two styles. What is missing is a **learner-written** episode. Narrow the gap to that. |
| Fugue pedagogical note: Climb 13's answer generator lets a learner "discover the fourth-below case" | NOT CONFIRMED | `c13Answer()` L6705 always transposes **up** (+4 steps / +7 semitones; mutated notes +3 / +5). `c13Expo()` L6863 places the answer in the top voice above the subject. The page text says "a 5th higher" twice (L6806, L6857). "4th below" appears only in the stretto and combination finders (L6766, L6895) | The app, as coded, reinforces "a fifth higher"; it does not show the fourth-below case in section 2 or 4. The "strongest integration case" claim needs rewriting. The real finding is that the Garden and the CJG share the same simplification. |
| Fugue difficulty: "CJG 4–5, per the Fugue pointer card … 6" | CONFIRMED | pointer text L6057 | |
| Gym: "Progression Playground"; key, mode, tempo, metre, groove, "Loop: on", Export MIDI, "Famous climbs" | CONFIRMED | L2010–2044 (`gKey`, `gMode`, `gBpm`, `gMet`, `gPat`, `gLoop` "Loop: on", `gMidi`, "Famous climbs"); `METR` includes 3/4 (L2984) | |
| "Andalusian" preset i–VII–VI–V; "Pachelbel" preset I V vi iii IV I IV V | CONFIRMED | `FAMOUS` L3132–3133: `{n:'Pachelbel',r:'I V vi iii IV I IV V',why:'The ground bass of the Canon in D …'}`, `{n:'Andalusian',r:'i VII VI V',min:true,…}` | |
| Andalusian "in A minor puts A–G–F–E in the bass … ready to loop" | CONFIRMED WITH NOTE | preset handler L3368 switches to the **relative minor of whatever key is set** (`K.k=mod(K.k-3,12)`); chords are added in root position (`addRomans` L3199, `inv` 0) | A minor only if the Gym is in C major or A minor when the preset is pressed. Root position implies bass = roots, but the page itself says "The playback voicing is a listening sketch" (L2015), so the sounding bass is **unverified until run**. State it as "should", not "puts". |
| Climb 5 "Producer's tricks": bass walking down do–ti–la(–so)–fa; pedal bass | CONFIRMED | L4211 | |
| Oracle card "Write the riff first" | CONFIRMED | L3276 | |
| Forms › Theme and variations: live, L3, names the Baroque ground bass | CONFIRMED | L6054 `{k:'tv',…,l:3,…,live:true}`; L6531 "the Baroque **ground bass** (a repeating bass with changing music above)" | |
| Climb 6 listening: Handel, Passacaglia HWV 432, "the whole theme is the minor circle" | CONFIRMED | `C6HEAR` L4266 | |
| Phrase form "write your own melody over your plan" | CONFIRMED | L7292 | |
| "ground bass" appears 3 times | CONFIRMED WITH NOTE | L3132 (Gym preset), L6531 (Theme and variations), L6817 (Climb 13 list) | REGISTER CP-0007 still says "only in a recordings-to-find list in Climb 13". That evidence line is wrong (one of three). The mapper's narrowing of CP-0007 is supported. |
| Ground-bass gaps (a)–(d) | CONFIRMED WITH NOTE | (a) Gym builds chords only (palettes, Roman numerals); (b) no chromatic-lament preset in `FAMOUS`, rightly "unverified, needs a browser"; (d) follows from CP-0008 | All correctly marked candidate. |
| Return connections (links and work indices) | CONFIRMED | `DATA.links` contains `chant>motet`, `motet>madrigal`, `motet>ricercar`, `ricercar>fugue`, `fugue>chorale`, `opera>groundbass`, `groundbass>variations`, `groundbass>suite`, `plucked>groundbass`; motet 0 Josquin, 6 Byrd; opera 5 Blow, 6 Dido | |
| §4 link scheme: "each route would need one more level than `applyRoute` supports today" including `#forms/tv` | CONFIRMED WITH NOTE | `tv` is live, so `#forms/tv` **works today**. `#climbs/13/answer?practice=modal` would open Climb 13 today and ignore the rest. `#gym?preset=…` would open **Seed** today (`'gym?preset=…'` is not a room name) | Useful for the proposal: the "?" form on a room is not backwards compatible; an extra "/" segment is. |

### C3. Musical statements inside the mapper

| Row/claim | Verdict | Evidence | Note |
|---|---|---|---|
| "entering in turn at the octave or fifth" (motet objective) | CONFIRMED WITH NOTE | general style statement, no score | Opinion (high confidence): standard description of Renaissance imitation. |
| Lamento della ninfa tetrachord = A–G–F–E; Pachelbel two-bar ground; Dido chromatic ground | CONFIRMED WITH NOTE | Monteverdi and Pachelbel are quoted from the Garden card; none score-checked | Opinion (high confidence): all three correct. They are stated as fact in the "Work and passage" row; they depend on CP-0053 and CP-0055, which are still Unverified. Add "(per card; unverified)". |
| "Pachelbel preset … is the Canon's ground harmony" | CONFIRMED WITH NOTE | CJG's own `why` text says so | Opinion (high confidence): correct. |

---

## D. Task 5 (`pilot/task5-checklist.csv`)

| Row/claim | Verdict | Evidence | Note |
|---|---|---|---|
| 22 rows, 29 columns, well-formed | CONFIRMED | python csv: 22 data rows, every row 29 fields | 7 groundbass, 6 fugue, 7 motet, 2 opera. |
| First 13 columns match the inventory extract | CONFIRMED | compared with `inventory/repertoire-inventory.csv` by `inv_id`: 0 mismatches | |
| `questions_using_work` | CONFIRMED | matches `qs[].work` and verb for all 9 pilot questions plus opera 6 (Seed describe, Bloom evaluate) | |
| Nothing declared verified without evidence | CONFIRMED | no cell says Verified, Checked, Resolves or similar; `decision` blank on all 22 | The one positive statement is "Defect: composite entry (CP-0006)" on R0062, which the data supports (`works[4]` title names BWV 578 and BWV 846). |
| Unresolved / Not applicable used with reasons | CONFIRMED WITH NOTE | every Unresolved and Not applicable cell carries a reason | Three columns use other words: `recording` "Row and URL present; technical sweep pending" (22), `permissions` "Justin" (22, no status or reason), `credits` "Gap: empty note" (13), `uncertainty` "Not recorded on the card" (22). The meaning is clear, but the spec (WP1 task 5) names only Unresolved and Not applicable. Prefix them "Unresolved:". |
| `musical_evidence` R0006 (Blow, opera 5): "card makes claims about this work, listed in CP-0053" | NOT CONFIRMED | no field of `full.opera` mentions Blow or Venus and Adonis; CP-0053 does not mention Blow | Should be "Not applicable: the card makes no claim about this work's content". |
| `musical_evidence` R0007 (Dido): "listed in CP-0053" | CONFIRMED WITH NOTE | CP-0053 covers only the pitches of the ground | The opera card makes further claims about Dido (strings continue after the voice over the same bass; phrases start and end at different points from the bass) that no CP row lists. |
| `musical_evidence` R0192 (Byrd): "listed in CP-0048" | NOT CONFIRMED | CP-0048 lists five claims; Byrd is not among them | Fix CP-0048 or the cell. |
| `musical_evidence` R0058 (Sweelinck), R0062 (BWV 578): "listed in CP-0049/CP-0050" | CONFIRMED WITH NOTE | Sweelinck's "built on a falling chromatic line" (`elx.pit`) and BWV 578's "top voice alone, then each lower voice, until the pedals enter last" (`elx.tex`) are not listed in either row | The pointer is incomplete. |
| `musical_evidence` R0040 (Strozzi): "Not applicable: the card makes no claim" | NOT CONFIRMED | credit note shown on the card: "Lament over a descending ground." | That is a content claim. Mark Unresolved. |
| `musical_evidence` R0061 (Fischer): "Not applicable" | CONFIRMED WITH NOTE | `full.fugue.tech`: "Fischer's Ariadne musica (1702) moves through 19 keys" | A historical claim about the work, not a listening claim. It belongs to task 3 (G). Not applicable is defensible for this column if that is said. |
| Other Not applicable cells (R0034, R0059, R0060, R0187, R0191; all "no question uses this work") | CONFIRMED | no elx, hear or question references these works | |
| Criteria count | CAN'T TELL | 13 criterion columns plus `decision` | WP1 says 14 criteria. I count 13 criterion columns (identity … uncertainty) and `decision`. Whether `decision` is the 14th criterion in the brief was not checked. |

---

## Musts (fix before Justin sees it)

1. **Mapper, fugue pedagogical note.** Remove or rewrite the claim that Climb 13's answer generator lets a learner "discover the fourth-below case". The code always puts the answer a fifth above and the page says "a 5th higher". Record instead that both apps share the wording (CJG L6806, L6857).
2. **Mapper, fugue gap (a).** Section 6 does compose episodes (`c13Episode`, two styles). Narrow the gap to "no learner-written episode" and correct the description of the 33 hits.
3. **Mapper, listening map location.** It is in the Analysis room (and Forms), not in Climb 13. Correct both the motet and fugue tables.
4. **CP-0047.** "Palestrina's point brings voices in at the fifth and octave" is a score claim stated as fact: send it to score inspection. Rewrite "which is what makes it a modal point of imitation rather than a canon"; the reason is wrong.
5. **CP-0050.** Take the pitch string F–D♭–E♮–F out of the finding (or mark it as unreliable). It is probably wrong in its opening notes and the one source found speaks of five notes. Keep the row as Unverified → score inspection.
6. **CP-0003.** Correct "one partial case" to three (motet, fugue, groundbass, all at Seed) and reconsider the proposed closure.
7. **CP-0045.** Do not record "Verified – closed, no change" before the assigned checker has responded; write it as proposed.
8. **Checklist.** R0006 (Blow) should be Not applicable; R0040 (Strozzi) should be Unresolved; R0192 (Byrd) points to a claim CP-0048 does not list.

## Shoulds

1. CP-0049: add the card's internal contradiction (`elx.tex` "each lower voice" against `elx.pit` "a fifth higher") as evidence. It needs no score.
2. CP-0053: cite `elx.pit` as well as the hear line, and note that the opera card already calls Dido's bass chromatic.
3. CP-0048 and CP-0055: add the unlisted claims (Byrd suspensions; Pachelbel note values; triple-metre dance origin to task 3). Add Sweelinck's chromatic line and the BWV 578 entry order to CP-0049/0050 or a new row.
4. CP-0054: add score inspection or source research to the method for the "implied harmonically" statement.
5. CP-0052: the Bloom question has 26 words, not 34.
6. CP-0003: the card label is "Evidence question", not "Big question".
7. Mapper: say the Andalusian preset lands in the relative minor of the current key, and that the sounding bass is unverified until run. Mark the three "Work and passage" pitch statements "(per card; unverified)".
8. Mapper §4: `#forms/tv` already works; `#gym?preset=…` would open Seed today.
9. CP-0008 wording: unknown routes open Seed; extra "/" segments are ignored.
10. Checklist: prefix the `recording`, `permissions`, `credits` and `uncertainty` cells with "Unresolved:" and give `permissions` a reason. Confirm whether the brief's 14th criterion is present.
11. RECONCILIATION §2 still says "Levels: 6" and lists Fugue as a form home; REGISTER CP-0007's evidence line ("only in a recordings-to-find list") is wrong on two of three hits. Update when CP-0057/0058 are entered.
12. Motet gap (a): look at the 68 "lyric"/"words" hits before the text-setting gap is recorded.

## Sources consulted on the web (6 Dec 2026)

- Listening guide, Organ Fugue in G minor (BWV 578): https://sites.google.com/email.vccs.edu/music/listening-guides/organ-fugue-in-g-minor-bwv-578 (order of entries: soprano, alto, tenor, bass in the pedals; each in a lower voice). A teaching page, not a score. It supports CP-0049 but does not replace score inspection.
- https://classicalexburns.com/2021/06/09/george-frideric-handel-and-with-his-stripes-we-are-healed-project-messiah/ (the page the owner cited): says only "a five-note theme"; no pitches or intervals. It does not settle CP-0050.
