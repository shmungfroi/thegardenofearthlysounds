# WP1 task 2: link sweep (read-only), 6 Dec 2026

Independent check: a separate agent (`CHECK-2-sweep.md`) found the link data complete (2,205 of 2,205 rows exact) and the counts reproducible. It gave 3 Musts and 9 Shoulds. All 12 are applied in this version.

Baseline: Garden `main` 0218cf2 (release 2026.12.06.2). Method: **technical test**. The sweep ran in the built-in browser on Justin's Mac (Sydney), using same-origin requests from each site:
- YouTube: oEmbed. For any oEmbed refusal, the watch page's `playabilityStatus` was read as well.
- IMSLP: MediaWiki API, `action=query` with redirects followed.
- Australian Music Centre: page fetch and `<title>`.
- Bandcamp and the other single links: opened one at a time.

Nothing in either app was changed. Approved as D3 (6 Dec). Owner C; J spot-checks 10 (below).
Files: `link-sweep-2026-12.csv` (one row per link, 2,205 rows), `missing-scores-2026-12.csv` (604 rows), raw results in `sweep/`.

**How far a machine sweep can go.** It reached "Resolves" and "Metadata retrieved". WP1 allows a sweep to reach "Playback available", but that means playback actually established, and this sweep played nothing. For eight links it read the watch page's playability flag (OK), which is recorded as a flag, not as playback. A machine sweep cannot certify identity or musical content. A title that names the right work is metadata, not proof the recording is that work. Identity stays **Unverified** until a person listens or opens the score.

## Results

The columns overlap: "Metadata retrieved" counts every link whose page title (or oEmbed title) was obtained, including restricted ones. The CSV's `category` column gives each link one category: Metadata retrieved 2,159 · Restricted 44 (38 AMC scores, 6 store pages) · Unverified 1 · Fails 1. "Fails" is outside WP1's seven categories and is added here for a link that no longer reaches its page.

| Links | Count | Resolves | Metadata retrieved | Restricted | Unverified | Fails |
|---|---|---|---|---|---|---|
| Recordings, YouTube | 1,336 | 1,336 | 1,336 (8 from the watch page) | 0 | 0 | 0 |
| Recordings, other hosts | 24 | 23 | 23 | 6 (store pages: Presto ×1, AMC product ×5) | 0 | **1** |
| Scores, IMSLP | 805 | 805 (41 via a redirect) | 805 | 0 | 0 | 0 |
| Scores, AMC | 39 | 39 | 39 | 38 (sale or hire; the 39th is an artist profile) | 0 | 0 |
| Scores, CPDL | 1 | ? | 0 | 0 | **1** (bot check, not bypassed) | 0 |
| **All** | **2,205** | **2,203** | **2,203** | **44** | **1** | **1** |

- **Embedding off (8 YouTube links):** viol#4, quintet#5, concertmass#1, medmass#3, medmass#4, polychoral#1, frottola#3 and globalfusion#2 refuse oEmbed (HTTP 401). Their watch pages report `playabilityStatus` OK and `playableInEmbed:false` (`sweep/watchpage-8.json`); playback itself was not established. The Garden links out and never embeds, so this changes nothing today. It is recorded in case embedding is ever considered.
- **Identity flags from metadata (not defects; ids in `sweep/identity-flags.json`, made by `sweep/flags.py`):**
  - 218 YouTube titles or channels don't name the composer. Most are "Topic" auto-channels, which give the track title only.
  - 34 titles share no word with the Garden's title. A read-through found nothing that looks like a different work; they are mostly translated or numbered titles, e.g. Czerny's *La ricordanza* is the Rode variations, and Alkan's "Concerto for solo piano" is Op. 39 Nos 8–10.
  - 24 IMSLP pages credit a different name from the card. They fall into four kinds:
    - spelling variants: Martinez/Martines ×2, Aurnhammer/Auernhammer;
    - collections, manuscripts or editors: the psalmody, national-airs and spiritual collections, the four manuscripts, the Llibre Vermell ×3, the Fayrfax Manuscript;
    - a different credited author for the same work: Balet comique de la Royne ×3, filed under Beaujoyeulx where the card names Salmon, Beaulieu and others;
    - deliberate links disclosed in the card note: harmonie#1, Went → Mozart's Figaro page, "under Arrangements".

    One is an attribution question the card already flags: divertimento#0, where IMSLP files the Toy Symphony under Edmund Angerer and the card says Leopold Mozart (attributed).
  - Four IMSLP redirects change the page title: postromsong#5, sprechstimme#4, etude#0 and symconc#0. The checker confirmed postromsong#5 (the song is No. 2 on the target page). The other three are listed for a look.
- **AMC pages:** all 46 AMC links (7 recordings, 39 scores) resolve, and each title names its work (titles in `sweep/other-hosts.json`). Two are not work-score pages: atsicomposers#3 is the composer's profile (disclosed in its note), and concertonow#3 opens the *oboe with piano* version of Bird Spirit Dreaming, not the orchestral score.

## Failures and unresolved items (register rows)
- **CP-0060** atsistage#6 *We Have Survived*: the recording link redirects to an NFSA page about the retired Australian Screen Online site. The clip is no longer at this address; it may be elsewhere at NFSA.
- **CP-0061** frottola#4: the CPDL score page served a Cloudflare bot check (HTTP 403). Bot checks are not bypassed, so Justin needs to open it once.
- **CP-0062** concertonow#3: the score link opens the oboe-and-piano version, not the orchestral score.
- **CP-0063** Six recording links go to store pages (lauda#4 Presto; postromsong#6, ausmodern#0, artjazz#1, serialism#6 and thirdstream#6 AMC product pages). A learner reaches a purchase page, not a recording. Some may have previews. Five are Australian works on AMC; lauda#4 (Animuccia) is a Presto download page.

## The 604 works without a score (provisional classes)
These classes come from date and lantern. They are not determinations.

| Class | Count | Basis |
|---|---|---|
| Probably missing (pre-1900, likely public domain) | 176 | IMSLP search found a plausible page for **24** of them (listed in the CSV, unconfirmed). The rest need a person, or CPDL and library sources. |
| Missing or restricted (1900–1954) | 121 | Depends on the composer's death date |
| Probably restricted (1955 on, in copyright) | 231 | Publisher, AMC or hire |
| Probably not applicable: recorded or studio medium | 47 | electroacoustic, generative, soundscape, screen and game, post-classical |
| Probably not applicable: oral, improvised or indeterminate | 29 | jazz, improvisation, chance, the commons |

Among the 24 candidates, three need a closer look: motet#5 (the IMSLP *Sacrae cantiones* is by Vittoria Aleotti; the card credits Raffaella Aleotti), kbsonata#2 (which D minor sonata) and sacredconcerto#0 (the preface only). tudor#2 is the same Spem in alium page that motet#2 already links.

## Justin's ten-link spot-check (calibrates the technical process only)
Drawn at random with `sweep/sample10.py` (seed 20261206): six YouTube, three IMSLP and one from the other hosts, which happened to be the bot-check case. For each one: does it open, and is it the work named?

| # | id | Work | Link |
|---|---|---|---|
| 1 | pwsym#6 | Ustvolskaya, Symphony No. 2 | https://www.youtube.com/watch?v=l9MbXTmAunY |
| 2 | sinfonia#4 | Leo, Amor vuol sofferenza: Sinfonia | https://www.youtube.com/watch?v=fowckJCqxA0 |
| 3 | rusromance#5 | Rachmaninoff, Spring Waters, Op. 14 No. 11 | https://www.youtube.com/watch?v=z-Zqgfa0D4c |
| 4 | folkopera#0 | Janáček, Jenůfa | https://www.youtube.com/watch?v=4NRaimjkB8M |
| 5 | conmusical#4 | Muriel's Wedding the Musical, 'A True Friend' | https://www.youtube.com/watch?v=UbZSpxneKls |
| 6 | amsym#5 | Copland, Appalachian Spring | https://www.youtube.com/watch?v=Xxd1cmenki8 |
| 7 | nationaldance#1 | Gottschalk, Bamboula, Op. 2 (score) | https://imslp.org/wiki/Bamboula,_Op.2_(Gottschalk,_Louis_Moreau) |
| 8 | parischanson#5 | Lassus, Bonjour mon cœur (score) | https://imslp.org/wiki/Bonjour_mon_coeur,_LV_167_(Lassus,_Orlande_de) |
| 9 | reform#2 | Jommelli, Armida abbandonata (score) | https://imslp.org/wiki/Armida_abbandonata_(Jommelli,_Niccol%C3%B2) |
| 10 | frottola#4 | Tromboncino, Vergine bella (score, CPDL) | https://www.cpdl.org/wiki/index.php/Vergine_bella_che_di_sol_vestita_(Bartolomeo_Tromboncino) |

## Not done
- No listening, so no recording is Identity verified or Musical content verified.
- No score was opened past its page title.
- Region-locking was checked only for the eight oEmbed refusals. The other 1,328 YouTube links were not checked for playback in Australia.
- Performer credits were not recorded: the sweep kept each recording's title and channel only (in the CSV), not a credit field.
- Raw evidence is kept for every link: `yt.json`, `watchpage-8.json`, `imslp.json` and `other-hosts.json`. Bandcamp and the other single links were recorded by hand from the opened page.
- The 44 media rows without a URL and the 45 works with no row were already counted in task 1 and need no sweep.
