# Independent check: build of 6 Dec 2026

Branch `build-2026-12-06`, commit 1b0c6c4, worktree /home/claude/gbuild, against main 0218cf2. The checker built none of it and changed nothing in the repo (`git status` clean at the end). Scratch files, scripts and screenshots: /home/claude/drafts/chk/.

**Overall: READY.** No Must items. Six Should items, the first two worth doing before the push.

## 1. Spec conformance: PASS, with notes

Method: a structural diff of `window.GX` before and after (171 leaf changes), and every hunk of `git diff 0218cf2 1b0c6c4` for template.html, nz.js, mg.js, nursery.py and the journey files read in full.

**Data rows.** Every changed value maps to a DECISIONS row; nothing else changed.

| Row | Result | Evidence |
|---|---|---|
| C-1 | PASS | fugue works[4] "Fugue in G minor, BWV 578, ‘Little’", c.1703–07; same in REACH; BWV 846 not added |
| C-2 | PASS | UJgdmDQAhRQ; oEmbed today: "Handel's Messiah (complete) by Royal Melbourne Philharmonic, conducted by Andrew Wailes", channel "Royal Melbourne Philharmonic Official"; no time stamp claimed |
| C-3, C-4, C-5 | PASS | notes equal the drafts; the unverified Dutilleux gloss is left out |
| C-6 | PASS | five notes; "about an hour", "instruments alone", "of three tracks" left out |
| C-7 | PASS | both strings equal the approved draft (content-corrections.md, item 7) character for character. DECISIONS' one-line summary drops the word "Paris"; the draft and the data keep it |
| C-8 | PASS | y 1898, d "c.1898"; the 9 "later influence" links are the same set; no link touching impressionism flips (child imppiano is 1901) |
| C-9, L-2 | PASS | unchanged |
| C-10 | PASS | seven notes; unverified first names, "eight-bar" and the "orchestra returns" clause left out |
| L-1 | PASS | URL removed; note equals DECISIONS exactly; card shows "No reliable recording yet" (seen on the rendered card) |
| L-3, L-4, L-5 | PASS | AMC 15093; five store notes as drafted ("Melbourne Symphony Orchestra" dropped as the draft asked); Liza Lim SoundCloud |
| S-4 | PASS (16) | see extras |
| S-5, S-6 | PASS | partbooks notes; Aleotti name as decided; Toch link removed, note exact |
| R-1, R-2, R-3 | PASS | 52 URLs added, 52 of 52 identical to recordings-89.md; 55 less the 3 hand-check rows; the 4 low rows absent |
| P-1, T-5 | PASS | both entries equal the drafts; search finds both |
| D-1 | PASS | 14 of 14 lines equal dance-check.md's final table; Minuet upbeat corrected; Tango and Seguidilla have none |
| D-2 | PASS | 7 works appended at the end of their lanterns; all 14 challenge dances now have a linked recording of the example |

**Interface rows.** T-1 A, T-2, T-3 A, T-4, T-6 (lower case kept), T-7 and T-8 (not done, as decided), N-1, N-2, N-3, G-1, G-3, G-4 (already safe; retested), S-1 and the Dances line: all present and behaving (section 4). **G-2 is half done:** the footer is kept, but no spec copy was updated; I found no My glossary spec in the repo to update, so it probably lives in the claude.ai project.

**The known extras, judged**

| Extra | Verdict |
|---|---|
| nursery.py re-anchored | Accept. Confirmed on a clean copy of main: `nursery.py` fails with `AssertionError: ('hook', 'keydown', 0)`. The hook text in the template is identical before and after (one occurrence). No visitor-facing effect |
| Two empty filler rows (artjazz#6, conopera#8) | Accept. Both render exactly like a missing row; no lantern has more media rows than works; cards open with no console errors |
| S-4 has 16 scores | Accept. link-fixes.md Part B has 16 rows rated H; "15" in DECISIONS is a miscount. Correct DECISIONS |
| ✦ instead of ★ | Accept on design grounds: the map's stars and the desktop key both use ✦. It departs from the decided "★ key", so it needs Justin's nod |
| Full stop after the e-mail address | Accept. It closes the sentence; a full stop already in the data is not doubled |

**Other unrequested changes found (all small, none harmful)**
- The desktop star key was refactored into one function, `starKey()`, shared with the phone key. Behaviour unchanged (starkey suite passes; text identical).
- Esc now closes the phone key before anything else.
- A second TAGS entry for the long Aleotti name, so her composer window still opens. The window list still reads "Raffaella Aleotti".
- The Minuet upbeat line ends with a full stop; the other 23 upbeat lines have none.
- The challenge sits between Rhythm and Upbeat (the builder flagged this).

**Not done, or still open**
- No regression tests cover the new items (phone key, challenge line, thresholds, toast). Both builders said so.
- VERSION is still 2026.12.06.2, the same as main. The push needs 2026.12.06.3 and its release branch.

## 2. Data accuracy: PASS, with one Should

- **Recordings, 15 random (seeded) of the 61 added or changed:** 15 of 15 oEmbed titles name the work, and the channel supports the note. newchoral#10, postclassical#10, suite#7, screengame#9, concertonow#12, vocalens#7, concertonow#16, conopera#15, quartetnow#7, quartetnow#9, screengame#8, concertonow#10, chorale#3, conopera#10, vocalens#6. One answer (screengame#9) came from a stored copy dated 28 Nov.
- **Seven more, checked because students are sent to them:** Messiah, and six of the seven D-2 works (BWV 582 Alain "I. Passacaglia", BWV 1009 Rostropovich "Bourrée I, II", BWV 1066 Koopman "Passepied I & II", Tritsch-Tratsch Karajan, "Zuhälterballade" Ensemble Modern, Seguidilla Berganza). All match. The LSO and Abbado in the Seguidilla note are not in the oEmbed title; they are right for that recording but rest on the draft.
- **Should:** six added rows carry no full-or-excerpt label, because the draft itself said "full or excerpt not stated": concertonow#12, conopera#9 (Silent Night, channel "Naxos En Español", empty note), conopera#10, conopera#11, conopera#15 (Orlando, C Major), newchoral#11. Four are operas linked to a single video, so they are probably excerpts or trailers. I could not read video lengths (YouTube watch pages are blocked here). R-1 says "with excerpt labels".
- **IMSLP, 6 checked:** Gibbons (Public Domain, Tudor Church Music 1925), Jacquet de La Guerre (Public Domain), Seixas (CC BY-NC 4.0; file named "Sonata_24"), Aleotti Sacrae cantiones (CC BY-SA 4.0, 1593), Castello (Public Domain partbooks; contents list the "Ottava Sonata", so the card's Sonata VIII is in the book), Sermisy (Public Domain and CC). Right work and a score licence each time. Three were stored copies from November.
- **Exact texts:** C-7, C-8, S-6 and L-1 read as decided (table above).
- **Dance answer keys:** none in gx_data.js, src/data.json, index.html or template.html. All 14 keys were searched; the one hit, "ti-ti ti-ti", is inside the Polonaise's existing rhythm "ti tika ti-ti ti-ti".
- **Spelling:** 330 added strings swept; the only American spelling is the proper noun "Kaufman Music Center". No "concepts of music".
- **"Aboriginal and Torres Strait Islander":** nothing added abbreviates it. Seen, not changed, and already on main: two teacher notes (Kakadu; the Young Wagilak Group) contain the internal tag "PROTOCOLS_ATSI".

## 3. Wording: PASS

Compared in the rendered page at 1440×900 and 390×844, by script against thresholds-wording.md with only apostrophes made typographic:
- Guide first line: exact, directly under the heading; the scope line follows, unchanged.
- Thresholds: heading, three paragraphs and the twelve entries exact, in order, after Share and before the footnote; "supernature" in bold.
- Nursery banner: exact; the old line is gone from nursery_data.js and index.html.
- Commons paragraph: exact.
- Justin's words are exact: "a castle made of plants, trees or living spires" (twice), "nature as an extension of the process of living" (once, lower case mid-sentence as drafted), "ground no one built, that everyone builds on" (twice).

## 4. Behaviour: PASS (99 of 99 checks)

Script: /home/claude/drafts/chk/behave.py; results: behave.json; screenshots: /home/claude/drafts/chk/shots/.
- **Guide:** new sections render at both sizes; no sideways overflow.
- **Dances:** 24 rows; exactly the 14 challenge lines; none for Tango, Seguidilla, Sarabande, Gavotte, Siciliano, Polonaise, Mazurka, Waltz, Habanera or Bolero. Each link is `mailto:shmungfroi@gmail.com?subject=Dance%20challenge%3A%20<dance>`.
- **Phone star key:** absent on desktop; on the phone it opens on tap and closes by a second tap, a tap elsewhere and Esc; tapping the key opens Voices; hidden in the Nursery.
- **Share toast:** "Link copied. Anyone who opens it can read your glossary." and, when the clipboard refuses, "Copy this link. …". The card toast is unchanged ("Link copied · Fugue").
- **Malformed hashes:** 12 forms at both sizes (`#%`, `#l=canzona%`, `#g=%`, `#nursery=%&stage=%&ch=%` and others): no page error; the page loads, and `#l=canzona&x=%%%` still opens Canzona.
- **Nursery deep link:** `#nursery=sonata&stage=4&ch=root` opens at the root, Seed, and the address stays, at both sizes.
- **Console:** no errors or warnings.
- **G-3:** Guide tab inside the window at 1280×720; the rail scrolls at 1280×600; phone bar labels at least 7 px apart at 320.

**Screenshots, looked at:** the Guide, thresholds, Dances challenge, phone key, Nursery and banner are consistent with the rest of the page and not cramped. The hanging indent of the twelve words and the hairline beside the challenge read as crafted.

**One usability finding (Should):** on a phone the "✦ key" button shows at every zoom. At the whole-Garden view the panel says "each star is a composer with work here since 1980" with no star in sight, so "here" points at nothing (shots/starkey-390x844-open.png). On desktop the same key appears only near the Now storey.

## 5. Test suites: PASS; the nurserytest failure is a test-timing flake

- **Batch C asserts.** Read: nowtest, resettest, starkey (and cardtest's additions). Each `check()` appends to the list printed as `errors [...]`, which `run_tests.sh` requires to be `errors []`. Mutation test on a scratch copy: changing the key's wording made starkey FAIL; changing the reset toast made resettest FAIL; the runner exited 1 both times.
- **nurserytest, three runs on 1b0c6c4:** PASS, PASS, PASS (/tmp/garden-test-logs-check/nurserytest.run1–3.log).
- **Full suite:** not run by me. /tmp/garden-test-logs-merge holds 16 logs written 13:16–13:26, after the commit (13:16), all ending `errors []`. The logs do not record the commit.

**Diagnosis.** I reproduced the failure with the test's own sequence (chk/race.py): 1 failure in 40 and 1 in 70 when the pause before the deep link was swept across the page's 400 ms address timer. The event log of a failure:

```
popstate      #                                  (test: goto U + '#'; the Nursery is still open at stop 2, Bloom)
replaceState  #nursery=sonata&stage=6&ch=2       (the page's 400 ms syncHash tick writes the open state, 4 ms later)
popstate      #nursery=sonata&stage=4&ch=root    (test: goto the deep link, 12 ms later; the page shows root, Seed)
LOAD          #nursery=sonata&stage=6&ch=2       (test: reload, 54 ms later; Chrome reloads the address the tick wrote)
```

Inside the page the order is right: the deep link arrives last and is shown. The reload, issued within 70 ms, picks up the address the timer wrote 12 ms before the link. The second failure loaded `#` in the same way. So it is the test's three back-to-back navigations racing the browser, not the Nursery code: `nzFromHash` and `readHash` behave correctly in every log. A visitor would have to change the address twice and reload within about 50 ms of a timer tick. All four links in that loop, and line 542, share the pattern.

**Proposed fix (test only, not applied).** Open each deep link as a fresh load, which is what a shared link is:

```python
# dev/tests/nurserytest.py, line 252 (and the same idea at line 542)
await pg.goto('about:blank'); await pg.goto(U + h); await pg.wait_for_timeout(900)
```

in place of `await pg.goto(U + '#'); await pg.goto(U + h); await pg.reload(); await pg.wait_for_timeout(900)`. Tried in the same sweep: 0 failures in 70.

## 6. Build: PASS

- `node --check` on the one inline script of index.html (248 KB): OK. gx_data.js, nursery_data.js, card.js: OK. No `//` comment in any added line.
- `./build.sh` on a clean copy of the commit: "0 name clashes"; index.html, src/data.json and nursery_data.js come out byte-identical to the committed files.
- Both patches rerun on the copy: "already patched", no file changes.

## Must / Should / Could

**Must**
- None.

**Should**
1. Play-check and label the six recordings with no full-or-excerpt label: concertonow#12, conopera#9, #10, #11, #15, newchoral#11.
2. Apply the nurserytest fix above, so a full-suite run before the push cannot fail on it.
3. Ask Justin about two departures from DECISIONS: ✦ for ★, and the full stop after the e-mail address. Then correct DECISIONS (S-4 is 16; R-1 is 52 added with 3 held).
4. Phone star key: either show the button only near the Now storey, as desktop does, or have Justin reword the line for phones.
5. Add regression tests for the phone key, the challenge line, the thresholds and the toast.
6. G-2: update the My glossary spec copy of the print footer, wherever it lives. At the push, bump VERSION to 2026.12.06.3 and push the release branch.

**Could**
1. Drop the full stop from the Minuet upbeat line to match the other 23.
2. The Pavane challenge sends students to a MIDI rendition (already on main; noted in dance-check.md).
3. The Siciliano and Polonaise examples name works that are not in their lanterns (already on main; fixed-rhythm dances, no challenge).
4. Reword the two "PROTOCOLS_ATSI" teacher notes (already on main).
5. Still undecided from the builders' lists: the Jota metre note, Liza Lim 1988 or 1989, the IMSLP redirects (postromsong#5, etude#0, symconc#0).

## Limits of this check
- Video lengths and playability were not checked; oEmbed gives title and channel only.
- 22 of the 61 recording links and 6 of the 19 score links were fetched; the rest rest on the drafts.
- Four WebFetch answers were stored copies (dated 7 to 30 Nov).
- The full 16-suite run on 1b0c6c4 was confirmed from logs, not rerun.
