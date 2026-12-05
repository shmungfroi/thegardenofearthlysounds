# WP1 task 6: Garden ↔ Jungle Gym mapper, pilot

Date: 2026-12-06. Owner: Claude (Opus 5.5). Checker: ChatGPT (Review 1 Part B). Independent pre-check by a separate agent: `CHECK-1-independent.md` (6 Dec); its corrections are applied here.
Read at: Garden 0218cf2 · CJG 9a1892a (0.50, `index.html`, 1,587,174 bytes). Method: code inspection (`applyRoute`, `CLIMBS`, `CLRANGE`, `FORMS`, the Gym presets, each climb's section headings). **Nothing was run in a browser and nothing was played.** "Facility exists" means the code and page text show it. Whether it teaches well is a separate judgement, made below and open to the checker.
This is a pedagogical specification. It proposes no interface, and the CJG link hold stays in place.

## 0. Corrections to the reconciliation found while mapping

| ID | Finding | Evidence | Type | Status |
|---|---|---|---|---|
| CP-0057 | **The CJG has 7 levels, not 6.** `LVN` = First steps, Foundation, Developing, Intermediate, Senior, Advanced, Extension. The code pairs them with NSW stages: 1–2 = Stage 4, 3–4 = Stage 5, 5–6 = Stage 6, **7 = Stage 6 Extension**. So Seed ≈ 1–2, Shoot ≈ 3–4, Bloom ≈ 5–6, and Level 7 has no Garden equivalent. Three climbs reach Level 7 (`CLRANGE`: climb 9 [4,7], climb 12 [5,7], climb 13 [2,7]). | CJG `index.html`: `LVN`, stage comment, `CLRANGE` | Defect (in RECONCILIATION §2, Claude's inventory) | Evidence gathered |
| CP-0058 | **Forms › Fugue is not a live form.** Its entry has no `live:true`. It is a pointer card ("Built in climb 13: canon and invention at Level 4 and 5, the modal or tonal fugue at Level 6"). `applyRoute` opens `forms/<key>` only when the form is live, so `#forms/fugue` lands on the Forms room with nothing open. The reconciliation listed "Forms › Fugue" as a practical home. The real home is Climb 13. | `FORMS` entry `{k:'fugue',…}`; `applyRoute`: `FORMS.some(f=>f.k===sub&&f.live)` | Defect (in RECONCILIATION §2 and WP1 slice table) | Evidence gathered |
| CP-0059 | **The CJG's fugal answer is always a fifth above.** `c13Answer()` transposes up (+7 semitones; mutated notes adjusted), `c13Expo()` puts the answer above the subject, and the page text says "a 5th higher" (L6806, L6857). The Garden says the same (CP-0004, CP-0049). In BWV 578 the answer appears to enter below (to confirm by score). CJG content is outside this review's correction scope; recorded so both apps can be decided together. | CJG L6705, L6806, L6857, L6863 | Pedagogical (shared wording; CJG) | Evidence gathered |
| CP-0008 | **Independently pre-checked (agent), ChatGPT to check.** `applyRoute(h)` splits on every "/" and uses only the first two parts; anything after is ignored. `climbs/N` opens climb N (1–13). `forms/<key>` opens a *live* form. A room name opens that room, and an unrecognised name opens Seed. There is no query-string handling. No route carries a sub-section, an Analysis tab, a score, a drill, a preset, a practice (modal/tonal) or a level. | CJG L3336, L3344–3346 (`room`, `applyRoute`, `curRoute`) | Inventory | Evidence gathered (pre-checked) |

## 1. Motet (`motet`) → CJG

| Field | Mapping |
|---|---|
| Garden lantern | `motet` (Imitative motet) |
| Work and passage | Palestrina, Sicut cervus (work 4), opening point. Josquin, Ave Maria (work 0), opening and "O mater Dei" (contrast) (per card; unverified). |
| Musical objective | Hear, sing and make a **point of imitation**: one melodic idea per phrase of text, imitated at its opening by each voice in turn (typically at the octave or fifth), then continued freely, with overlapped cadences, in modal counterpoint |
| Prerequisites | Sing a modal melody in solfa; hear a second voice enter; consonance and dissonance at the level of first species (perfect and imperfect consonances; passing notes) |
| Learning phases | Encounter (Garden listening) → Notice (entries) → Embody (sing the point in groups) → Represent (Climb 13 grid) → Transform (new point on the next line of text) → Transfer (find a point of imitation in Josquin or Byrd) |
| Difficulty | Seed: notice and sing entries (CJG 1–2). Shoot: write a point in Climb 13 Modal practice (CJG 3–4). Bloom: three-voice species plus free imitation in Climb 2 (CJG 5–6). |
| Listening experience | Garden recordings; CJG Climb 2 "Hear · where you meet it" lists Lassus's two-voice motets (Cantiones duarum vocum, 1577) and Morley's canzonets. Real repertoire is already inside the CJG. |
| Performing experience | Garden tryit (groups enter in turn); Climb 13 "Ask" (sing a round with friends) |
| Composing experience | Climb 13 "Try · write the leader; the follower writes itself" in **Modal (Renaissance)** practice; Climb 2 "Make · a two-voice piece on your own cantus" (its top band asks for imitation between the voices and a cadence with a suspension) |
| Analytical evidence | Learner marks where each voice enters and at what interval (the **Analysis room's** listening map, which saves to the journal); explains why the words stay clear or don't |
| Scaffolding | Climb 2's rule checker links every message to the rule book; Climb 13 generates the follower; the Garden's Seed question and hint |
| **Existing CJG facility** (reusable) | Climb 1 Drones and modes (L1–5); Climb 2 Modal polyphony, species 1–5 and three voices (L3–6); Climb 13 Imitation and fugue, **Modal (Renaissance)** practice and canon generator (L2–7); Analysis room listening map; Journal |
| **Verified capability gap** (candidate; checker to confirm) | (a) **Text**: no facility sets words to a line. 0 hits for "underlay", "text setting", "word painting"; the 25 "syllable" hits are solfa and rhythm syllables; the 68 "lyric"/"words" hits were read on 6 Dec and are song-database content notes, source remarks and prose, none a text-setting tool. The defining feature of the motet (a new point for each phrase of text) can't be practised with words. (b) **A chain of points**: Climb 13 makes one canon or one point; nothing links point 1 to point 2 with an overlapped cadence. (c) **4–6 voices**: Climb 2 stops at three voices. |
| Return connection | Garden `motet` work 0 (Josquin) and work 6 (Byrd); links `motet>madrigal`, `motet>ricercar`, `chant>motet` |
| Level mismatch to note | A Seed learner (CJG 1–2) can't open Climb 2 at their level (it starts at Level 3). Climb 1 and Climb 13 (from Level 2) are the Seed entry points. |

## 2. Fugue (`fugue`) → CJG

| Field | Mapping |
|---|---|
| Garden lantern | `fugue` |
| Work and passage | Bach, Little Fugue in G minor, BWV 578 (work 4), exposition. Handel, "And with his stripes" (work 5), choral exposition. Sweelinck/Frescobaldi (works 0–1) for the ricercar-to-fugue comparison. (Entry details per card; unverified, CP-0049/0050.) |
| Musical objective | Recognise and make a **subject and its answer**, a countersubject and an exposition; understand why the answer may be tonal; hear episodes and later entries as the work's architecture |
| Prerequisites | Canon and round (Climb 13 opening); a key's tonic and dominant (Climb 3 Tonal architecture, Climb 4 I–IV–V); first-species consonance (Climb 2) |
| Learning phases | Encounter → Notice (entries) → Embody (sing subject and answer) → Represent (Climb 13 grid) → Understand (real vs tonal answer) → Transform (countersubject, inversion, augmentation) → Compare (ricercar vs fugue) → Transfer (find the subject hidden mid-texture) |
| Difficulty | Seed: count entries; sing a round (CJG 2). Shoot: canon and invention in Climb 13 (CJG 4–5, per the Fugue pointer card). Bloom: subject → answer → countersubject → exposition → stretto → draft fugue (CJG 6). Level 7 reaches beyond Bloom (Extension). |
| Listening experience | Garden recordings; Climb 13 "Hear · a canon made by the app", "Recordings to find" (Pachelbel, Goldberg canons, Invention No. 1, Josquin mensuration canons); Analysis room "Listening map · any recording" |
| Performing experience | Climb 13 "Ask": sing a round; Garden tryit (round, then an answer group) |
| Composing experience | Climb 13 sections 1–7: **1** The subject (checker) · **2** The answer (real / tonal) · **3** The countersubject (compose-for-me, inverted) · **4** The exposition · **5** Stretto finder · **6** The whole fugue: a draft from your material · **7** Inversion, augmentation and diminution |
| Analytical evidence | Listening map of BWV 578's entries; the learner explains why the app chose a tonal answer for their subject |
| Scaffolding | Subject checker; answer generator; "compose one for me" countersubject; undo/redo; Understand · the parts of a fugue |
| **Existing CJG facility** | **Climb 13 is a deep, dedicated home.** It covers every stage the Garden card names (subject, tonal answer, countersubject, stretto) and more. |
| **Verified capability gap** (candidate) | (a) **Episodes are generated, not written by the learner**: section 6 composes episodes as sequences on the subject's first bar (`c13Episode`, `c13Fugue`; the learner picks "sequence in 3rds" or "in 6ths"). There is no place to write one's own episode. (b) **Deep linking**: the Garden can reach `#climbs/13` but not section 2 (the answer) or the Modal/Tonal setting (CP-0008). (c) Forms › Fugue is a pointer, not a home (CP-0058). |
| Return connection | Garden `fugue` works 0–1 (ricercar, fantasia) via `ricercar>fugue`; `fugue>chorale`; Bach Inventions (not in the Garden fugue lantern; check whether the Garden holds them elsewhere) |
| Pedagogical note | **Both apps share the "fifth higher" wording.** The Garden tryit (CP-0004) and elx (CP-0049) say "a fifth higher". Climb 13's answer generator (`c13Answer`) always transposes the answer *up* a fifth, `c13Expo` places it above the subject, and the page says "a 5th higher" twice (L6806, L6857). "4th below" appears only in the stretto and combination finders. So Climb 13 reinforces the wording rather than letting a learner discover the fourth-below case. The fugue is still the deepest integration in the pilot, but the answer's register is a **shared wording issue for both apps** (CP-0059). |

## 3. Chaconne & passacaglia (`groundbass`) → CJG

| Field | Mapping |
|---|---|
| Garden lantern | `groundbass`; cross-lantern work `opera` 6 (Purcell, "When I am laid in earth") for journey 03 |
| Work and passage | Monteverdi, Lamento della ninfa (work 2), the falling tetrachord; Pachelbel, Canon (work 3), the two-bar ground; Purcell, Dido's Lament (`opera` 6), the chromatic ground (all per card; unverified, CP-0053/0055) |
| Musical objective | Hear, embody and build a **repeating bass** over which melody, rhythm and texture vary; understand why fixed bass plus free melody makes tension (suspension against the ground) and how variation builds a long form |
| Prerequisites | Sing a bass line; hear a loop restart; minor key, falling by step (la–so–fa–mi in solfa); suspension as a clash that resolves (Climb 2, fourth species, for Bloom) |
| Learning phases | Encounter → Notice (restart) → Embody (sing or play the ground; improvise over it) → Represent (draw bass and melody contours) → Transform (vary rhythm, then melody) → Compare (diatonic vs chromatic lament; ground vs harmonic chaconne) → Reflect → Transfer (pop loops) |
| Difficulty | Seed: loop and notice (CJG 1–2: Gym, Climb 5 at L1–3). Shoot: variation over the loop; the theme-and-variations form (L3). Bloom: chromatic ground; suspensions against the bass (Climb 2 species 4); Handel's passacaglia on the minor circle (Climb 6, L2–5). |
| Listening experience | Garden recordings; CJG Climb 6 listening list includes Handel, Passacaglia HWV 432 ("the whole theme is the minor circle … varied again and again"); Climb 13 "Recordings to find" includes Pachelbel's Canon |
| Performing experience | Garden tryit (loop A–G–F–E; improvise in stages); Gym loop playback as the backing |
| Composing experience | **Gym Progression Playground**: key, minor mode, tempo, **metre**, groove, **Loop: on**, export MIDI, famous climbs. Its **"Andalusian"** preset (i–VII–VI–V) switches to the relative minor of whatever key is set and adds the chords in root position, so from C major or A minor it **should** give A–G–F–E in the bass: the Lamento della ninfa tetrachord, ready to loop. The page calls its playback voicing "a listening sketch", so the sounding bass is unverified until run in a browser. **"Pachelbel"** preset (I V vi iii IV I IV V) is the Canon's ground harmony. Climb 5 "Producer's tricks" includes a bass walking down do–ti–la(–so)–fa and a pedal bass. The Oracle strategy card "Write the riff first: make a two-bar riff or ostinato". Forms › Theme and variations (live, L3) names the Baroque ground bass as a variation form. |
| Analytical evidence | Listening map marking each cycle of the ground and what changes above it; the learner's own looped variation, saved with a journal entry |
| Scaffolding | Loop playback; the tryit's staged improvisation (long notes → rhythm → melody); the variations form's table of variation techniques |
| **Existing CJG facility** | No *dedicated* ground-bass room (CP-0007 narrowed), but **substantial reusable facilities**: the Gym loop with Andalusian and Pachelbel presets, Climb 5 (loop as circle), Forms › Theme and variations, Climb 6 listening (Handel passacaglia), Climb 13 canon (for Pachelbel's canon over the ground), Listening map, Journal. **CP-0007 should not record "no practical home".** |
| **Verified capability gap** (candidate) | (a) **Melody over the loop**: the Gym builds chords, not a melody line. Nothing captures or notates the learner's variation against the looping bass; the Phrase form's "write your own melody over your plan" isn't a loop. (b) **Chromatic lament bass**: no preset. Whether the Gym's colour chords and inversions can produce G–F♯–F–E–E♭–D in the bass is unverified (needs a run in a browser). (c) **Canon over a ground** (Pachelbel's own texture) can't be combined in one place. (d) **Deep links**: no route opens the Gym with a preset, key and loop (CP-0008). |
| Return connection | `groundbass` works 2, 3, 5; `opera` 6 (Dido) and 5 (Blow, Venus and Adonis, Act II ground); links `opera>groundbass`, `groundbass>variations`, `groundbass>suite`, `plucked>groundbass` |

## 4. Link scheme the pilot would need (proposal only; nothing authorised; CJG link hold stays)
For the brief's "lead directly to a particular work, passage, exercise", most routes would need one more level than `applyRoute` supports today. Compatibility today: an extra "/" segment is ignored (so `#climbs/13/answer` would safely open Climb 13), but a "?" on a room name is not recognised and opens Seed (so `#gym?…` would open Seed). An extra-segment scheme is the backwards-compatible choice:
- `#climbs/13/answer/modal` (climb, section, practice)
- `#climbs/2/make`
- `#analysis/map` (the listening map is an Analysis tab; no route reaches it today)
- `#gym/andalusian/A-minor/loop` (a `?` form would open Seed today)
- `#forms/tv` (**works today**: the form is live)
- and the reverse: a CJG "Hear it in the Garden" link to a lantern and work index (`…/thegardenofearthlysounds/#motet/4`, if the Garden's own routes support work level; to check).

## 5. What the pilot says about the mapper itself
- The 14 fields were all fillable for three lanterns. **Prerequisites**, **level mismatch** and **verified gap** were the most informative. **Return connection** was easy, because the Garden's `why` links already carry it.
- A keyword search would have reported ground bass as "no home" (CP-0007 v1). Reading facilities by *function* (loop, metre, preset bass) found a usable pathway. Review 1's caution was right.
- Every gap above is a *candidate* until the checker confirms it and, for (b) under ground bass, until someone runs the Gym in a browser.
