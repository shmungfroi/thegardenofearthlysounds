# Encounters build report (6 Dec 2026)

Branch `build-encounters`, from 9da31ba. Nothing was pushed to main. Suite results and the final commit are in the last section.

## What needs Justin's decision
1. **The notice wording.** The placeholder is in exactly one place: `const ENC_NOTICE` in `src/template.html` (written from `ENC_NOTICE` at the top of `dev/patches/encounters.py`). Change that one string and every card, the lens, the Events list and the Guide follow.
2. **Two works have no lantern.** *Turandot* (E8) and *The Soldier's Tale* (E7) are linked from their cards only, so neither is ringed. See "New works".
3. **Three choices I made that he may overrule:** *Sept haïkaï* sits in "The concerto after 1945" with a note saying it is not a concerto by name; "Deep River" is ringed in the Concert spiritual lantern; the gate years (below) follow the research's "documented first contact" rule, not the framework's first table.
4. **Nobody has listened to any recording.** The research could not play video, and neither could I. The E6 Kompas film in particular may be mostly speech. Each card says what is unconfirmed.
5. **A full independent check is still owed** (CLAUDE.md: new features get a check by an agent that did not build them).

## Design choices
Screenshots (24, at 1440×900, 1024×768 and 390×844): `/home/claude/drafts/build-encounters-shots/` and, in the repo, `dev/tests/reports/spec-encounters-build/shots/` (wall, open-gate, card-top, card-parts-3-4, card-teacher-fold, lens, guide-notice, events-list).

- **Wall side: right.** The wall is drawn in the map itself, 17 map units outside the Orchestra spire, from the ground to today. It moves and zooms with the map, so it also works on the phone, where the left-hand events gutter is hidden. The map's right bound grew by 30 units to hold it. On screens limited by width (tablet, phone) the whole map is therefore about 2% smaller; desktop is unchanged.
- **The wall** is a fine ivory line broken into courses, like stonework seen edge-on.
- **Gate shape: a small round arch with a sill and a centre line (two closed leaves).** An open gate fills with light and loses the centre line. Shape and words carry the meaning; I avoided any arch that belongs to one culture.
- **Colour: pale sky blue, `#9fd4e8`** ("beyond the wall", daylight through a gate). It sits in the gap between the Keyboard teal and the Chamber blue, is lighter than both, and is far from the gold, green and red that already mean something. The open gate's curves also use their own dash pattern, so colour never works alone.
- **Crowded gates stand as one numbered gate.** Five encounters fall between 1956 and 1970, in a storey 95 units tall. Gates that would touch at the current zoom are drawn as one slightly wider arch with a number; a click comes closer until they part. I first tried stepping crowded gates sideways, and rejected it after the screenshots: a gate that is not in the wall breaks the symbol. At rest: 8 marks on desktop and tablet, 7 on the phone, for 13 encounters.
- **Opening a gate** reuses the event drawing: year line, curves from the gate into the lanterns, rings. First click pins (with the pill), second click opens the card, as for event marks. Enter on a focused gate opens the card.
- **The card** has the kicker "Encounter · beyond the wall", the tradition named precisely, a small table (Kind, Gate, Contact, Works), the notice, then the four numbered parts. Each number sits in a small arch. Part 3 breaks into short paragraphs, one per element of music. "Then hear" separates ringed works from cross-links ("Also in the Garden · not ringed for this encounter"). A "Today" box names living practitioners. The teacher fold holds sources with links, the inside-the-tradition statement, the protocol note and "Specialist review: not yet."
- **A lantern's own card** now names any encounter that shaped a work in it, with the work (register D7).
- **Guide:** a "Gates in the wall" paragraph, including "The wall marks the edge of this map's subject, not a border between peoples" (register D4), with the notice beside it.

## Built, per encounter
Gate year follows rule D5 (documented first contact). Only facts the research marks V or V2 are on the cards; every sentence under a "Check" flag was cut or reworded.

| # | `#enc=` | Gate | Ringed lanterns | Hear it first |
|---|---|---|---|---|
| E1 | andalus | c.1280 (c.800s–c.1280) | lute | Orchestre arabo-andalou de Fès with Françoise Atlan: contemporary practice |
| E2 | mehter | c.1720 (1699–c.1720) | clsonata, singspiel, symphony, romsym | Mehter Unit, Turkish Armed Forces: contemporary practice of a revived tradition |
| E3 | verbunkos | c.1784 (1780s–1840s) | pianotrio, nationaldance | 100 Tagú Cigányzenekar: contemporary practice |
| E5 | burleigh | 1892 (1892–93) | nationalorch, spiritual | Marian Anderson, "Deep River" arr. Burleigh: historical |
| E6 | paris1889 | 1889 | imppiano | Harian Kompas film on the Sari Oneng gamelan: documentary, unchecked |
| E7 | jazzhall | 1918 (1918–24) | ragjazzpiano, concertjazz | James Reese Europe's 369th Infantry Band: historical |
| E8 | molihua | 1920 | none | Zhang Ye, "Mo Li Hua": contemporary practice |
| E9 | bali | 1931 (1931–38) | ultramodern, pwballet, newaus | See below |
| E10a | noh | 1956 | pwopera | Kanze School, *Sumidagawa* chant; UNESCO Nôgaku film: contemporary practice |
| E10b | gagaku | 1962 | pwconcerto | UNESCO Gagaku film; Reigakusha: contemporary practice |
| E11 | hindustani | c.1965 (c.1965 and 1970) | minimalism, globalfusion | Ravi Shankar, Alla Rakha, Kamala Chakravarti, "Dhun": historical |
| E12 | novembersteps | 1967 | pwconcerto | Katsuya Yokoyama, "San An": historical |
| E13 | ewe | 1970 | minimalism | Gideon Alorwoyie's Agbadza workshop: contemporary practice |

Points to know:
- **E9:** Lotring's 1928 sound is not on YouTube. The card says so and links the Bali 1928 project's own listening page, plus the project's film of Lotring (described as silent).
- **E11:** Pran Nath has no authorised recording; the card says so and names the MELA Foundation. *In C* is a cross-link with its date and the words "It is not a result of this encounter"; minimalism is ringed for Glass's work only. A test asserts this.
- **E3:** the card says Roma and Romani; "Gypsy" appears only in historical titles and the orchestra's own name. Authorship is stated as contested.
- **E6:** Ravel is left out. The musicians are Sundanese; their names "have not yet been found".
- **Cut for want of a verified source**, among others: the pentatonic and syncopation analysis in E5, interlocking and gong cycles in E9, the age of *Sumidagawa*, Glass's additive process and Pran Nath's drone teaching in E11, "felt in threes or fours" in E13, Ansermet and Billy Arnold in E7.
- **One sentence is mine, not the research's:** E1 opens "Al-Andalus was the part of medieval Spain and Portugal under Muslim rule", a definition replacing the unsourced "From the 700s". Please check it.
- The `nationaldance` (Liszt) wording was not touched.

## Held
- **E4, Cuban contradanza and habanera.** The research says not ready: most specifics are second-hand, Saumell's dates conflict, players are unnamed.
- **E14, Banda-Linda horn music and Ligeti.** The research says not ready: the recording is unverified, players are unnamed everywhere, the music is tied to ancestor rites and initiation, and no inside source was found.

## New works (13, each core = false, with a media row)
| Lantern | Work | For |
|---|---|---|
| singspiel | Mozart, *Die Entführung aus dem Serail*: Overture (1782) | E2 |
| symphony | Haydn, Symphony No. 100, "Military" (1794) | E2 |
| romsym | Beethoven, Symphony No. 9: finale (1824) | E2 |
| spiritual | "Deep River", Traditional, arr. Harry T. Burleigh (1917) | E5 |
| imppiano | Debussy, *Estampes*: "Pagodes" (1903) | E6 |
| ultramodern | McPhee, *Tabuh-Tabuhan*: I. Ostinatos (1936) | E9 |
| pwballet | Britten, *The Prince of the Pagodas*: Pagoda Land (1957) | E9 |
| newaus | Sculthorpe, *Sun Music III* (1967) | E9 |
| pwopera | Britten, *Curlew River*: "I am the ferryman" (1964) | E10a |
| pwconcerto | Messiaen, *Sept haïkaï*: IV. "Gagaku" (1962) | E10b |
| pwconcerto | Takemitsu, *November Steps* (1967) | E12 |
| minimalism | Reich, *Drumming*: Part I (1971) | E13 |
| globalfusion | Shankar and Glass, *Passages*: "Ragas in Minor Scale" (1990) | E11 |

- **Turandot: left unlinked.** Puccini's only lantern is Verismo, which *Turandot* is not, and Symbolist opera does not fit either. No existing lantern is honest. The card lists it under "Then hear" with its recording and the words "Not in a lantern: none in the Garden fits Turandot yet". So E8 draws a year line but no curves or rings, and is not in the lens.
- **The Soldier's Tale: left unlinked, same rule.** The research offered Neoclassicism or the piano rag lantern; neither is supported by a verified fact. E7 is still ringed through three works already in the Garden.
- Three composer tags were added (Burleigh arrangement, Colin McPhee, Shankar and Glass). Ravi Shankar therefore gains a star in the Now storey.
- Recordings: I re-ran oEmbed on four links (Haydn, Beethoven, Mozart, Stravinsky) and all returned; the Haydn and Beethoven are whole symphonies, and their notes say so. The rest rely on the research's oEmbed pass of the same day. The suite cannot check links (no network).

## Code
- `dev/patches/encounters.py`: one patch, data and template, idempotent; every template anchor is asserted. It runs after the existing patches.
- **It changes the map at rest**, so it is in nurserytest's replay list as `encounters.py --base`, and the base cache key hashes it. On the pre-Nursery base four Back-steps anchors do not exist and are skipped; the rest-of-map edits must apply.
- What the wall draws depends only on the view and the open gate, so the Nursery restores the map exactly.
- `hidden: True` on an encounter removes its gate, card, lens ring, list rows, search result and lantern-card mention.
- `dev/tests/encountertest.py`, added to `dev/run_tests.sh` (17 suites; CLAUDE.md's count updated).
- **Three existing tests changed, each because the old expectation was no longer true:** `f5test` expects five lenses; `nurserytest` replays the patch; `clicktest` hovers two thirds along a route step, because the exact midpoint was a tie that tipped when the map widened.

## Self-check against the spec
| Item | Result |
|---|---|
| Gate: one small mark in the right wall at the encounter's year | Done. Crowded gates share a numbered gate until you come closer; close up, every gate is exactly at its year (tested). |
| Right wall tested for clashes at phone, iPad, desktop | Done at six sizes, at rest and zoomed: no gate touches a lantern name, another gate or the interface at rest. Zoomed in, gates can pass under the zoom ladder at the bottom right, as Orchestra lanterns do. |
| Opening: event drawing in one new colour; colour never alone | Done. |
| Card: four parts; kind in words; contact and work dates apart; today's practitioners | Done. |
| Teacher fold: sources with URLs, protocol note, "Specialist review: not yet" | Done. Five sources have no URL because the research gave none. |
| Lens: "lanterns holding a work shaped by an encounter" | Done; 19 lanterns, one ring style. |
| `#enc=<id>`; Search, Events, A–Z | Done. `#encp=` is the pinned form. A–Z lists them under their own heading after the lanterns. |
| Back/Forward: an encounter is a place | Done; tested there and back, with the "‹" link and Forward. |
| Notice on every card, the lens and the Guide; one constant | Done; also on the Events list. |
| `hidden: true` | Done; tested by serving altered data. |
| E4, E14 held; only V/V2 facts; no invented links | Done. |
| *In C* not ringed | Done; tested. |
| Banned words | Scan passes outside quotation, including "tribe" and "Javanese gamelan". |
| No `//` mid-line; `node --check`; 0 name clashes | Done. |
| "Recordings verified with named performers" (framework test plan) | Partly. Performers are named only where the research verified them; several cards say names are not confirmed. |
| Framework protocol 3, bearers named | Not met for E6, E10a and E10b (unnamed in every source); each card says so. |

Known small things: on a phone, with a gate open, a dimmed neighbouring gate can sit under a lit lantern's name near the wall (the name stays on top). Gates near the bottom right can be covered by the zoom ladder when zoomed in.

## Suites and commit
- **Full suite: 17 of 17 PASS on commit 843a446**, run once in two halves because one foreground run is capped at ten minutes (logs: /tmp/garden-test-logs-enc):
  - f2test, f3test, f4test, f5test, cardtest, clicktest, nowtest, pintest, f6test: 9 passed.
  - jtest, resettest, starkey, searchtest, myglossarytest, nurserytest, backtest, encountertest: 8 passed.
- Before that, on an earlier commit: nurserytest and f5test failed once each (the gate drawing left stale attributes after the Nursery; f5test expected four lenses) and clicktest failed once (the midpoint tie). All three were fixed as described under "Code".
- encountertest was also checked against a deliberately broken page (wall moved, review line renamed, an extra lantern in the lens, hiding switched off): it reported 357 errors, so it does fail when it should.
- `./build.sh`: 0 name clashes. `node --check` on the inline script: passes. The patch re-run reports "no change" and "already applied".
- **Code commit tested: 843a446.** The branch head adds only this report to the spec folder (`dev/tests/reports/spec-encounters-build/BUILD-REPORT.md`); see the final message for its SHA.
- Not done: no push to main, no VERSION bump, no preview update, no independent check.

