# Encounters (B) + Encounters lens (C): framework v2 for approval (5 Dec 2026)

v1 (same day) replaced after Justin's design concern ("simple and elegant … logical symbols that help the user put the understanding together"); he agreed the gate design at 23:53. Nothing built yet. Scope line (A) is live.

## Aim
Show the moments when Western art music met another tradition, and say plainly what crossed over and what was lost, without making those traditions branches of this tree.

## The symbol logic (one new symbol)
The map already says where music comes from by position:
- up = time;
- gold inside the castle = forms growing from each other;
- green from the ground = the commons, the people's music.
Encounters add the one direction missing: **from outside**. Each encounter is a **gate in the garden wall** at the height of its year.

Three origins, three directions: grown from the people (below), grown from each other (within), met another tradition (through the wall).

## Shape
1. **Gate**: a small mark in the outer wall at the encounter's year. Proposed: the right wall (events and storey names use the left); Fable tests this in the preview.
2. **Opening a gate** reuses the existing event drawing (year line, curves into the lanterns it shaped, rings on them), in one new colour for "beyond the wall". No new thread system.
3. **Encounters lens**: rings every lantern an encounter shaped, in the same colour, one ring style. Fairness is judged in words on the card, not by ring style.
4. **Neighbouring gardens (D)**: when one exists, its gate leads there. Until then the gate opens only to the card.
5. **Card** (four parts):
   1. **Hear it first**: a recording by tradition bearers, performers named.
   2. **What happened.**
   3. **What crossed over, and what was lost or not credited** (always asked in the same place).
   4. **Then hear**: the Western works, linked to their lanterns.
   Teacher fold: source from inside the tradition (or a note that none exists), protocol note, specialist-review status.
6. Deep link `#enc=<id>`; encounters appear in Search, Events and A–Z.

## Proposed list (14; choose in/out)
| # | Encounter | Year | Western side |
|---|---|---|---|
| E1 | Arab music in al-Andalus (oud → lute, rabāb → rebec) | c.1250 | lute, Medieval song (Cantigas) |
| E2 | Ottoman mehter (Janissary) bands | c.1780 | Mozart *Entführung*, K.331; Haydn 100; Beethoven 9 |
| E3 | Roma bands and verbunkos | c.1850 | Liszt, Brahms (Liszt's mislabelling; Bartók's correction) |
| E4 | Cuban contradanza and habanera | c.1860 | Yradier, Gottschalk, *Carmen* |
| E5 | Spirituals | 1893 | Dvořák *New World*, through Harry Burleigh |
| E6 | Javanese gamelan at the Paris Exposition | 1889 | Debussy "Pagodes", Ravel |
| E7 | Ragtime and jazz in the concert hall | 1918–24 | Stravinsky, Milhaud, Gershwin |
| E8 | Chinese song "Mo Li Hua" | 1926 | Puccini *Turandot* |
| E9 | Balinese gamelan | 1931–38 | McPhee; later Britten, Sculthorpe |
| E10 | Japanese nō and gagaku | 1956–64 | Britten *Curlew River*; Messiaen *Sept haïkaï* |
| E11 | Hindustani music | 1965–70 | Shankar with Glass; Pran Nath with Young and Riley → minimalism |
| E12 | A Japanese composer brings his own instruments | 1967 | Takemitsu *November Steps* |
| E13 | Ewe drumming, Ghana | 1970 | Reich *Drumming* |
| E14 | Aka polyphony, through Simha Arom's recordings | 1985 | Ligeti Piano Études |
Facts drafted from knowledge; every row is verified with sources in the research step.

## Protocols (PROTOCOLS_ENCOUNTERS, every card)
1. Name the tradition, place and people precisely ("Javanese gamelan", never "the East").
2. No "exotic", "primitive" or "oriental" except as quoted period language, explained.
3. Tradition bearers heard first, named and credited.
4. Name the power relation where there was one (colonial exhibitions, missing credit, mislabelling).
5. No student task imitates sacred or restricted music.
6. Sources from inside the tradition where possible; say so when there aren't any.

## Data
- Events in `gx_data.js` (targeted edits) with `enc:true`, the existing `to` list, and `trad, bearer:[youtube, note], happened, crossed, src, prot, review, garden:''`.
- Lens entry built from encounter `to` lists.
- `dev/patches/encounters.py` (idempotent; asserts old text); added to the nurserytest replay list.

## Build route (gates)
1. This framework → approval.
2. Research register: two Fable research agents, half the list each; per row: facts with sources, verified bearer recording (YouTube oembed), draft card text → approval of content.
3. Design (Fable, shmungfroi-design): gate mark, wall side, colour → preview → approval.
4. Build (Opus) → one independent check (Fable agent that built none of it).
5. Suites → preview → Justin's "push".

## Test plan (`encountertest` + the existing 15)
- Every encounter has every field; every `to` id is a real lantern; recordings verified with named performers.
- Banned-word scan (protocol 2).
- Gates sit at their year's height on the chosen wall; no clash with labels (build prints 0 name clashes); phone and iPad layouts.
- Opening a gate draws the curves and rings; the lens count equals the distinct `to` lanterns.
- `#enc=` opens the card; Search, Events and A–Z find it.
- All 15 existing suites pass.

## Decisions needed
1. List: which of E1–E14? (Recommended: all 14.)
2. E5 and E7 (African-American music): encounters, or left to the Americas' own story in the commons and jazz threads?
3. Aboriginal and Torres Strait Islander music stays with its own lens and protocols, outside Encounters? (Recommended: yes.)
4. Levels: one text per card for now? (Recommended: yes.)
5. "Specialist review wanted": in the teacher fold until reviewed (recommended), on the card itself, or off?
6. Existing material (`globalfusion`, K.331's Janissary note, the `imppiano>globalfusion` why): link to the new encounters, wording unchanged? (Recommended: yes.)
