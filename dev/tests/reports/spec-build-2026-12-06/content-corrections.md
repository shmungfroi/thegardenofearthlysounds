# Content correction register (DRAFT)

The Garden of Earthly Sounds. Drafted 6 Dec 2026 against main 0218cf2 (`/home/claude/gmain/gx_data.js`).
Drafts only: no app file was changed. Nothing here is applied; every row needs Justin's approval.

## How to read this
- Paths are written as they load in node: `DATA.nodes[id=…].works[i]`, `ATLAS.full.<id>.media[i]` = `[recording, score, note]`, `ATLAS.why["a>b"]`.
- Link rule (`src/build.py` line 402): a link `[a, b, "i"]` is drawn as a "later influence" when `y[a] > y[b]`. Only type `i` links can flip; `p` and `r` never do.
- M / S / C = Must / Should / Could.
- "Evidence quality": strong = primary or scholarly source fetched and quoted; adequate = reputable secondary source fetched, or two independent weaker ones; weak = from general knowledge or a single unverified source.

## Limits of this check (please read)
1. **YouTube checks are oEmbed only.** oEmbed gives the title and the uploader, not the length. I could not open any YouTube watch page (the fetch service refused them), so **no duration, completeness or time stamp was checked**. Where a proposal depends on a video being complete, it says "play-check first".
2. **Many oEmbed answers were stored copies**, dated 29 Sep to 28 Nov 2026 by the fetch tool. They show the title and uploader as last stored, not proof that the video is live today. The new candidates (AAM Messiah, Arrau Topic, NBS BWV 846, Royal Melbourne Philharmonic, Tenebrae) came back without a stored-copy label.
3. **Pages I could not read** (permission prompt not answered, or blocked): en.wikipedia.org/wiki/Requiem_for_Strings, en.wikipedia.org/wiki/Delusion_of_the_Fury, britannica.com/art/anthem-music, and all youtube.com/watch and youtube.com/results pages. Grove Music Online is behind a paywall and was not read; where Grove, Kerman, le Huray, Benham or Fauser are named, they are named as the standard places to confirm a point, **not** as sources I read today, unless the row says "fetched".
4. No score was quoted or engraved. Statements about what happens in a piece are flagged where they rest on my knowledge of the work, not on a fetched source.

## oEmbed results for the current links
| Lantern, work | Video id | oEmbed title | Uploader |
|---|---|---|---|
| fugue[4] | vITIeoxcfdM | Bach - Little Fugue in G minor BWV 578 - Schouten \| Netherlands Bach Society | Netherlands Bach Society |
| oratorio[5] | i3FXcznStUI | G.F. Händel - Messiah, HWV 56 (Collegium & Collegium Vocale 1704) \| Part 1 | Total Baroque |
| triosonata[1] | PHsxWDwb0iU | Musica Antiqua Köln - Biagio Marini - Sonata sopra la Monica | Olivier DALET |
| nationaldance[8] | Dum-7XZaxNI | Albeniz: Iberia, book 1 (Evocation, El puerto, Corpus en Sevilla) - Claudio Arrau, piano | CLASSIC&OPERA |
| pwsym[7] | -1tOQgVpjYI | Takemitsu: Requiem pour orchestre à cordes | Saito Kinen Orchestra - Topic |
| pwsym[8] | WJfX0c6WB6M | Dutilleux - Métaboles \| Alan Gilbert \| NDR Elbphilharmonie Orchester | ARD Klassik |
| virtuosoconc[7] | 4LAGKEBdcE4 | Spohr: Violin Concerto No. 8 in A Minor, Op. 47 (Im Form einer Gesangsszene) : I. Recitative -... | Hilary Hahn - Topic |
| ultramodern[7] | ZUlbIt-4G9U | Delusion of the Fury: Exordium | Ensemble Musikfabrik - Topic |
| concertonow[17] | bwqwjK_eyl0 | Chinese Folk Dance Suite: II. YangKo. Elastically | Cho-Liang Lin - Topic |
| soundmass[7] | c2VhYJklI2o | 4 Pezzi (Su una nota sola) : I. — | RSO-Wien - Topic |
| voicenew[7] | Ez_ncDW4TNY | Kafka-Fragmente, Op. 24, Teil 1: Nichts dergleichen | Anna Prohaska - Topic |
| groundbass[6] | 1F458aC_FUM | Barbara Strozzi : Che si può fare op. 8 (Ensemble Artaserse / Scheen) | France Musique concerts |
| concertogrosso[6] | LHjbRMIIhuM | Bach - 'Brandenburg' Concerto no. 5 in D major BWV 1050 - Sato \| Netherlands Bach Society | Netherlands Bach Society |
| buffa[7] | vyTEddU8E68 | Don Giovanni, K. 527: Act I: Madamina, il catalogo è questo (No. 4, Aria: Leporello) | Teodor Currentzis - Topic |
| quartet[6] | QkUW2Rny160 | Haydn: String Quartet in C Major, H. lll, Op. 76, No. 3 - "Emperor": II. Poco adagio, cantabile | Amadeus Quartet - Topic |
| lied[7] | lTjXk-cPkrY | Schubert: Erlkönig D. 328 - Matthias Goerne & Andreas Haefliger | harmonia mundi music |
| romsym[7] | 0WoYVCOWF_8 | Symphony No. 4 in E Minor, Op. 98: IV. Allegro energico e passionato | Bernard Haitink - Topic |
| romquartet[7] | dNER5JVCTPw | A. Schoenberg: Verklärte Nacht, Op. 4 · Musethica Festival Berlin 2019 | Musethica |

oEmbed results for proposed replacements (all checked today):
| Video id | oEmbed title | Uploader |
|---|---|---|
| lFjQ77ol2DI | Handel: Messiah \| Voces8 and Academy of Ancient Music [Full Concert] | Academy of Ancient Music (@AcademyofAncientMusic) |
| UJgdmDQAhRQ | Handel's Messiah (complete) by Royal Melbourne Philharmonic, conducted by Andrew Wailes | Royal Melbourne Philharmonic Official |
| GnpXJB4deXc | Messiah - Handel - Tenebrae and the Academy of Ancient Music conducted by Nigel Short | Tenebrae Choir |
| SblTMNPWR00 | G.F. Händel - Messiah, HWV 56 (Collegium & Collegium Vocale 1704) \| Part 2 | Total Baroque |
| xCqWH9bKzQE | Bach - WTC I Prelude and fugue no. 1 in C major BWV 846 - Henstra \| Netherlands Bach Society | Netherlands Bach Society |
| 2qZvBxHtd-g | Iberia, Book 1: No. 1, Evocaciòn in A-Flat Minor (Recorded 1947) | Claudio Arrau - Topic |
| K1XO5MQBBP8 | Biagio Marini: Sonata sopra “La Monica” - Royal Baroque | Katarzyna Kowalik |
| 7p3tTcZJKiA | Compositioni varie per musica di camera, Op. 13: Sonata sopra, "La Monica" | Sonatori De La Gioiosa Marca - Topic |
Rejected after oEmbed (private or unrelated uploaders): JH3T6YwwU9s (classicalplus), VzowgABU-7k (a church channel), QSjfI7tmhKk, wETb7xPNxKk (pianist not named), W-5MsF13hd4, 9nCmoy2hbFc, LenskWOco6c, jG5Iwlp6_sI (American Piano Awards, "From Iberia, Book 1": probably not all three pieces).

---

## 1. CP-0006 · fugue works[4]: two works under one recording

**Current**
- `DATA.nodes[id=fugue].works[4]` = `["Little Fugue in G minor, BWV 578 (and WTC I, BWV 846)","J. S. Bach","c.1707",true]`
- `ATLAS.full.fugue.media[4]` = `["https://www.youtube.com/watch?v=vITIeoxcfdM","https://imslp.org/wiki/Fugue_in_G_minor,_BWV_578_(Bach,_Johann_Sebastian)",""]`

**What is wrong**
- The recording is BWV 578 only (oEmbed: "Bach - Little Fugue in G minor BWV 578 - Schouten | Netherlands Bach Society") and the score link is BWV 578 only. Nothing on the entry plays or shows BWV 846. The spec-know-it-cold REPORT already flagged this ("wrongly adds BWV 846").
- Everything on the card that points at works[4] is about BWV 578: `elx.tex` ("In Bach’s Little Fugue in G minor, BWV 578, listen for the subject in the top voice alone…"), `qs[0]` and `qs[2]` (`work: 4`). `REACH.forms.fugue.reach[0].example` and the `mwat1` course stop in card.js also name BWV 578 alone.
- Date: the Netherlands Bach Society's own page for this recording gives **1703–1707** (Arnstadt/Weimar) (https://www.bachvereniging.nl/en/bwv/bwv-578, fetched 6 Dec 2026). "c.1707" is the late end of that range; the Know It Cold spec uses "c.1703–07".
- The Prelude in C, BWV 846, is already on the toccata card (`nodes[id=toccata].works[5]` "Well-Tempered Clavier I: Prelude in C, BWV 846"). The **fugue** in C is used as the glossary example for stretto (`ATLAS.glossmeta.stretto.ex`) but is on no card.

**Proposal A (recommended): BWV 578 alone**
- `works[4]` → `["Fugue in G minor, BWV 578, ‘Little’","J. S. Bach","c.1703–07",true]`
- `media[4][2]` (note) → `"Dorien Schouten (organ), Netherlands Bach Society."`
- For consistency, `REACH.forms.fugue.reach[0].example` → `["Fugue in G minor, BWV 578, ‘Little’","J. S. Bach","c.1703–07"]` (currently `["Little Fugue in G minor, BWV 578","J. S. Bach","c.1707"]`). If Justin prefers the familiar wording, keep "Little Fugue in G minor, BWV 578" in both places and only delete " (and WTC I, BWV 846)".

**Proposal B (optional, on top of A): add the C major fugue as its own work**, appended at the end so no index moves:
- new `works[6]` = `["The Well-Tempered Clavier, Book 1: Fugue in C, BWV 846","J. S. Bach","1722",false]`
- new `media[6]` = `["https://www.youtube.com/watch?v=xCqWH9bKzQE","https://imslp.org/wiki/Prelude_and_Fugue_in_C_major,_BWV_846_(Bach,_Johann_Sebastian)","The recording plays the prelude first; the four-voice fugue follows. Siebe Henstra (harpsichord), Netherlands Bach Society."]`
- Recording oEmbed-verified today. The IMSLP address is the one the toccata card already uses (`ATLAS.full.toccata.media[5][1]`). Play-check where the fugue starts before applying. "Siebe" is from my knowledge; oEmbed gives the surname only.

**M/S/C:** A = **Must** (the title promises a work the links do not deliver). Date refinement inside A = Should. B = Could.
**Date or link type change?** A work date only (c.1707 → c.1703–07). The lantern year (1655) is untouched, so **no link changes**.
**Evidence:** strong (oEmbed; performer's own page for the date).

---

## 2. CP-0015 · oratorio, Messiah: recording is Part 1 only

**Current**
- `DATA.nodes[id=oratorio].works[5]` = `["Messiah","G. F. Handel","1742",true]`
- `ATLAS.full.oratorio.media[5]` = `["https://www.youtube.com/watch?v=i3FXcznStUI","https://imslp.org/wiki/Messiah,_HWV_56_(Handel,_George_Frideric)",""]`
- oEmbed: "G.F. Händel - Messiah, HWV 56 (Collegium & Collegium Vocale 1704) | Part 1", uploader "Total Baroque".

**What the card points listeners to.** Every Messiah reference on the card is the "Hallelujah" chorus, which closes Part 2:
- `elx.tex`: "In Handel’s Messiah, the “Hallelujah” chorus switches between block chords, a unison line on “For the Lord God omnipotent reigneth” and **imitation** on “And He shall reign for ever and ever”."
- `elx.dyn`: "In the “Hallelujah” chorus, trumpets and timpani join at climaxes…"
- `qs[0]` (`work: 5`, hint "In the “Hallelujah” chorus, listen for moments when all the voices sing the same words together…") and `qs[1]` (`work: 5`, hint "In the “Hallelujah” chorus, notice when trumpets and drums play…").

**What is wrong.** Two of the three questions and two element texts send the student to a chorus that is not in the linked video, and the note is empty, so nothing warns them. The uploader is also an aggregator channel, not the performers.

**Proposal A (recommended): a complete performance from the orchestra's own channel**
- `media[5][0]` → `https://www.youtube.com/watch?v=lFjQ77ol2DI` (oEmbed today: "Handel: Messiah | Voces8 and Academy of Ancient Music [Full Concert]", uploader Academy of Ancient Music).
- `media[5][2]` → `"Complete concert on period instruments: VOCES8 and the Academy of Ancient Music, from the orchestra’s own channel. The “Hallelujah” chorus ends Part 2."`
- **Play-check first:** confirm it is uncut and add the Hallelujah time stamp to the note (e.g. "…ends Part 2, at about h:mm:ss").

**Proposal B (Australian alternative):** `https://www.youtube.com/watch?v=UJgdmDQAhRQ` (oEmbed: "Handel's Messiah (complete) by Royal Melbourne Philharmonic, conducted by Andrew Wailes", uploader Royal Melbourne Philharmonic Official). Note: `"Complete performance: Royal Melbourne Philharmonic Choir and Orchestra, Andrew Wailes, from the ensemble’s own channel. The “Hallelujah” chorus ends Part 2."` Modern instruments. Same play-check.

**Proposal C (smallest change, keeps the same performers):** point at Part 2 of the same performance, since that is where every card reference lives: `https://www.youtube.com/watch?v=SblTMNPWR00` (oEmbed: "…(Collegium & Collegium Vocale 1704) | Part 2", Total Baroque). Note: `"Recording is Part 2 of 3, which ends with the “Hallelujah” chorus; Parts 1 and 3 are separate videos. Collegium 1704."` Weaker: still an aggregator channel.

**If nothing is replaced,** the least that is needed is a truthful note: `"Recording is Part 1 only. The “Hallelujah” chorus, which this card’s listening questions use, ends Part 2 and is not in this video."` That labels the fault but does not fix it.

**M/S/C:** **Must** (the questions cannot be answered from the link).
**Date or link type change?** No.
**Evidence:** strong for the fault (data + oEmbed); adequate for the replacements (title and uploader verified; length not verified).

---

## 3. CP-0017 · triosonata, Marini: what is PHsxWDwb0iU?

**Current**
- `DATA.nodes[id=triosonata].works[1]` = `["Sonata “sopra la Monica”, Op. 8","Biagio Marini","1629",false]`
- `ATLAS.full.triosonata.media[1]` = `["https://www.youtube.com/watch?v=PHsxWDwb0iU","https://imslp.org/wiki/Trio_Sonata_sopra_la_Monica,_Op.8_No.45_(Marini,_Biagio)",""]`

**Findings**
- oEmbed (stored copy, 21 Nov 2026): title "Musica Antiqua Köln - Biagio Marini - Sonata sopra la Monica", uploader "Olivier DALET" (a private channel).
- **It is the right work.** The title names Marini's Sonata sopra la Monica, and the card's `elx.str` asks for exactly that ("in Marini’s Sonata ’sopra la Monica’, listen for a well-known tune being varied section by section").
- The score link is right too: IMSLP page "Trio Sonata sopra la Monica, Op.8 No.45", published 1629 in *Sonate, symphonie, canzoni… Op. 8*, for 2 violins and continuo, four PDFs (fetched; stored copy 21 Nov 2026). Title, composer and year all PASS.
- **What is wrong:** provenance only. It is a private re-upload of a commercial recording (Musica Antiqua Köln recorded for Archiv Produktion), which the 28-works standard rules out ("named performers, not anonymous re-uploads"). The note is empty, so the performers are not named on the card.

**Candidates checked**
- `K1XO5MQBBP8`: "Biagio Marini: Sonata sopra “La Monica” - Royal Baroque", uploaded by Katarzyna Kowalik, who is the ensemble's harpsichordist (Continuo Connect lists "Katarzyna Kowalik - harpsichord, organ" among five members; https://continuoconnect.com/artists/royal-baroque, fetched 6 Dec 2026). A performer's own upload, so it meets the standard. Caution: the ensemble's line-up is violin, recorders, harp, gamba and keyboard, so the two upper parts may be violin and recorder, not the two violins the card describes. Needs a listen.
- `7p3tTcZJKiA`: an official label "Topic" upload by Sonatori de la Gioiosa Marca, but it is titled "Compositioni varie per musica di camera, Op. 13: Sonata sopra, "La Monica"". The opus does not match the card or IMSLP (Op. 8). I could not establish whether this is a labelling slip or a different piece, so I do **not** recommend it without a listen against the score.

**Proposal (recommended): keep the link, add the provenance to the note**
- `media[1][2]` → `"Musica Antiqua Köln. A private upload of a commercial recording, not from the label’s own channel."`
- Alternative if Justin wants only authorised uploads: replace `media[1][0]` with `https://www.youtube.com/watch?v=K1XO5MQBBP8` and note `"Royal Baroque, from the harpsichordist’s own channel."` after a listen confirms the scoring suits the card.

**M/S/C:** **Should**.
**Date or link type change?** No.
**Evidence:** strong that it is the right work; adequate on the alternatives.

---

## 4. CP-0012 · nationaldance, Iberia (Albéniz): Arrau 1947 on a re-upload channel

**Current**
- `DATA.nodes[id=nationaldance].works[8]` = `["Iberia, Book 1","Isaac Albéniz","1906, published",false]`
- `ATLAS.full.nationaldance.media[8]` = `["https://www.youtube.com/watch?v=Dum-7XZaxNI","https://imslp.org/wiki/Iberia_(Alb%C3%A9niz,_Isaac)","Three Spanish pictures for piano: Evocación, El Puerto and Corpus Christi en Sevilla. Claudio Arrau (piano)."]`
- oEmbed (stored copy, 28 Nov): "Albeniz: Iberia, book 1 (Evocation, El puerto, Corpus en Sevilla) - Claudio Arrau, piano", uploader "CLASSIC&OPERA".

**Findings**
- The recording: Arrau recorded Book 1 on 13 August 1947 at Columbia's 30th Street Studio, New York; issued on Columbia ML 4194 in 1949 (https://classite.com/disk/columbia-ml-4194-q297300, a discography listing, fetched 6 Dec 2026).
- **An authorised upload exists, but one piece at a time.** oEmbed today: `2qZvBxHtd-g` = "Iberia, Book 1: No. 1, Evocaciòn in A-Flat Minor (Recorded 1947)", uploader "Claudio Arrau - Topic" (the label-supplied channel). I found no authorised single video of all three pieces, and I could not search YouTube for the Topic tracks of El Puerto and the third piece.
- Third title: Wikipedia gives the Book 1 pieces as Evocación, El Puerto and **Fête-dieu à Séville**, with "Corpus Christi" and "El Corpus en Sevilla" as alternative titles (https://en.wikipedia.org/wiki/Iberia_(Alb%C3%A9niz), stored copy 4 Sep 2026). The card's "Corpus Christi en Sevilla" mixes the two. Book 1 was first played by Blanche Selva at the Salle Pleyel, Paris, on 9 May 1906 (same page), which supports "1906".

**Proposal A (recommended): keep the complete Book 1, state where it comes from**
- `media[8][2]` → `"Three Spanish pictures for piano: Evocación, El Puerto and Fête-Dieu à Séville (El Corpus en Sevilla). Claudio Arrau (piano), recorded in New York in 1947 for Columbia. This is a collector’s upload, not the label’s; the label’s own upload of Evocación is on the ‘Claudio Arrau – Topic’ channel."`

**Proposal B (strictly authorised, but an excerpt):**
- `works[8][0]` → `"Iberia, Book 1: Evocación"`; `media[8][0]` → `https://www.youtube.com/watch?v=2qZvBxHtd-g`
- `media[8][2]` → `"The first of the three Spanish pictures in Book 1 (the others are El Puerto and Fête-Dieu à Séville). Claudio Arrau (piano), recorded in 1947; official audio. Score is the whole of Iberia."`
- Cost: on a card about national **dance**, Evocación is the least dance-driven of the three; El Puerto would serve the card better if its Topic track can be found.

**M/S/C:** **Should** (A). The title fix inside the note is Could.
**Date or link type change?** No.
**Evidence:** adequate (oEmbed for both uploads; one discography listing for the session date).
**For Justin:** complete-but-unofficial with an honest note (A), or official-but-one-piece (B)?

---

## 5. CP-0013 · pwsym ("The symphony after 1945"): Takemitsu and Dutilleux

**Current**
- `DATA.nodes[id=pwsym].works[7]` = `["Requiem for Strings","Toru Takemitsu","1957",false]`
- `ATLAS.full.pwsym.media[7]` = `["https://www.youtube.com/watch?v=-1tOQgVpjYI","","A slow, elegiac single-movement work for string orchestra, written after the death of the film composer Fumio Hayasaka. Saito Kinen Orchestra. Score in copyright."]`
- `DATA.nodes[id=pwsym].works[8]` = `["Métaboles","Henri Dutilleux","1964",false]`
- `ATLAS.full.pwsym.media[8]` = `["https://www.youtube.com/watch?v=WJfX0c6WB6M","","Five linked pieces played without a break: the first four spotlight woodwind, strings, brass and percussion in turn, and the last brings the whole orchestra together. Alan Gilbert, NDR Elbphilharmonie Orchester, ARD Klassik. Score in copyright (Heugel/Leduc)."]`

**What is wrong.** Neither is a symphony and neither note says why it sits on a symphony card. The lantern brief stretches only as far as works that "used the word [symphony] for any large, serious work for orchestra"; neither composer used the word. No card text (`who`, `deep`, `elx`, `qs`, `figures`) mentions either work or composer. spec-28-works flagged both placements; they were left for Justin.

**Evidence gathered**
- Métaboles: composed 1963–64; "commissioned by the conductor George Szell in 1959 to mark the fortieth anniversary of the Cleveland Orchestra"; first performed 14 January 1965; five overlapping movements played without pause (Incantatoire, Linéaire, Obsessionnel, Torpide, Flamboyant); each section except the last highlights one instrumental group, which the article says lets the work be described as a concerto for orchestra (https://en.wikipedia.org/wiki/M%C3%A9taboles, stored copy 4 Sep 2026). The card's "1964" PASSES as the completion year.
- Requiem: composed 1957; first performed 20 June 1957 by Masashi Ueda and the Tokyo Philharmonic; about eight minutes; three sections, Lent – Modéré – Lent; Hayasaka (died 1955) became its presiding figure as it grew; Stravinsky heard it on his 1959 visit to Japan and called it a masterpiece; it was Takemitsu's first major piece for large ensemble and the work that introduced him to the West (Boston Symphony Orchestra programme note, https://www.bso.org/works/takemitsu-requiem-for-strings, fetched 6 Dec 2026). The fuller scholarly account is Peter Burt, *The Music of Tōru Takemitsu* (Cambridge UP, 2001), chapter "Requiem and its reception" (found, not read).

**Dutilleux: two options**
- **Option D1 (recommended): move to `concorch`** ("Concerto for orchestra & neo-Baroque concerto", `y` 1925). That lantern's brief describes Métaboles almost word for word: "treats the whole orchestra, or groups within it, as soloists… Many of these works celebrated a particular orchestra and showed off every section." Mechanics: remove `pwsym.works[8]` and `pwsym.media[8]` (last index, so no pwsym index moves; `qs` use works 0, 2, 5 and `au` is `[3]`), and append to `concorch` as `works[7]` / `media[7]`. Note there: `"Written for the Cleveland Orchestra’s fortieth anniversary. Five linked pieces played without a break: the first four spotlight woodwind, strings, brass and percussion in turn, and the last brings the whole orchestra together, so the orchestra is its own soloist. Alan Gilbert, NDR Elbphilharmonie Orchester, ARD Klassik. Score in copyright (Heugel/Leduc)."` Caveat: concorch's other works run 1925–1943, so Métaboles would be its only post-war work. (`pwconcerto`, "The concerto after 1945", is the other candidate, but its brief is about soloists.)
- **Option D2 (stay, purpose made explicit):** `pwsym.media[8][2]` → `"Not a symphony. It is here to show what many composers wrote in the symphony’s place after 1945: a large orchestral work in linked sections, in which one idea is changed little by little until it becomes something new. Five pieces played without a break: the first four spotlight woodwind, strings, brass and percussion in turn, and the last brings the whole orchestra together. Alan Gilbert, NDR Elbphilharmonie Orchester, ARD Klassik. Score in copyright (Heugel/Leduc)."` (The "changed little by little" gloss on the title is from my general knowledge of Dutilleux's own explanation; confirm in Grove, "Dutilleux", or the IRCAM work page https://ressources.ircam.fr/en/work/metaboles before use.)

**Takemitsu: one real option.** No better lantern exists: `intercultural` begins 2007, `pwfilm` is screen music, `soundmass` is wrong for it. So:
- **Option T1 (recommended): stay, purpose made explicit.** `pwsym.media[7][2]` → `"Not a symphony: one slow movement of about eight minutes for strings alone. It is here to show that after 1945 a composer’s serious orchestral statement no longer had to be a symphony. Written after the death of the film composer Fumio Hayasaka; Stravinsky heard it in Tokyo in 1959 and praised it, and it carried Takemitsu’s name beyond Japan. Saito Kinen Orchestra. Score in copyright."`
- **Option T2:** remove it from the Garden until a lantern suits it. I would not, but the fit is the weakest of the 28 additions and Justin should know that.

**M/S/C:** **Should** for both (Justin's principle: purpose must be explicit).
**Date or link type change?** No dates, no link types. Moving Dutilleux changes which lantern lights for him in lenses and search; it would also need adding to `nurserytest`'s replay list only if the map output changes (check at build time).
**Evidence:** adequate (Wikipedia stored copy; BSO programme note).
**For Justin:** D1 or D2; T1 or T2.

---

## 6. CP-0014 · excerpt-only recordings: Kurtág, Partch, Scelsi, Spohr, Chen Yi

Purpose taken from each lantern's brief. "Labelled?" means the note itself says the recording is an excerpt.

### 6a. Kurtág · `voicenew` works[7]
- Current work: `["Kafka-Fragmente, Op. 24: Part I, “Nichts dergleichen”","György Kurtág","1985–86",false]`
- Current note: `"A cycle of tiny settings of words from Kafka’s diaries, notebooks and letters, for soprano and violin; the recording is one fragment. Anna Prohaska (soprano). Score in copyright (Editio Musica Budapest)."`
- oEmbed: "Kafka-Fragmente, Op. 24, Teil 1: Nichts dergleichen", Anna Prohaska - Topic.
- Labelled? **Yes.** Gap: the violinist is not named, in a work for two equal players. harmonia mundi's album page gives Anna Prohaska (soprano) and Isabelle Faust (violin), released August 2022, HMM902359; Part I has 19 fragments and "Nichts dergleichen" is number 19, lasting 1'24 (https://harmoniamundi.com/en/albums/kafka-fragmente, fetched 6 Dec 2026).
- Fits the purpose? **Yes, as a taster.** One fragment shows the cycle's defining feature, extreme brevity, and the voice treated as pure sound against a single violin. It cannot show the range of the whole cycle, so the note should say how small the sample is.
- Proposed note: `"A cycle of tiny settings of words from Kafka’s diaries, notebooks and letters, for soprano and violin, lasting about an hour in all. The recording is one fragment, the last of Part I, under a minute and a half long. Anna Prohaska (soprano), Isabelle Faust (violin). Score in copyright (Editio Musica Budapest)."`
- **Should.** Evidence: strong.

### 6b. Partch · `ultramodern` works[7]
- Current work: `["Delusion of the Fury: Exordium","Harry Partch","1966",false]`
- Current note: `"Ritual music theatre for instruments Partch built himself, tuned to his 43-note scale. Ensemble Musikfabrik. Score in copyright."`
- oEmbed: "Delusion of the Fury: Exordium", Ensemble Musikfabrik - Topic.
- Labelled? **Only in the title, not in the note.** The note describes the whole work.
- Fits the purpose? **Yes.** The brief says ultramodernists "invented new instruments"; an opening section for the instruments alone is the right sample. (That the Exordium is the instrumental opening is from my general knowledge; the Wikipedia page was not readable today. Confirm on a listen or in the Wergo booklet, WER 6871 2.)
- Proposed note: `"Ritual music theatre for instruments Partch built himself, tuned to his 43-note scale. The recording is the Exordium, the opening section, played by the instruments alone before the story begins. Ensemble Musikfabrik. Score in copyright."`
- **Should.** Evidence: adequate (oEmbed strong; "instruments alone" weak until confirmed).

### 6c. Scelsi · `soundmass` works[7]
- Current work: `["Quattro pezzi su una nota sola: I","Giacinto Scelsi","1959",false]`
- Current note: `"Each piece circles a single pitch; the music lives in shifts of colour, microtones and dynamics. The recording is the first piece. ORF Vienna Radio Symphony Orchestra. Score in copyright."`
- oEmbed: "4 Pezzi (Su una nota sola) : I. —", RSO-Wien - Topic.
- Labelled? **Yes.**
- Fits the purpose? **Yes.** One piece shows the whole idea (one pitch, changing colour and density), which is the lantern's subject.
- Proposed note (small clarification only): `"Each of the four pieces circles a single pitch; the music lives in shifts of colour, microtones and dynamics. The recording is the first of the four. ORF Vienna Radio Symphony Orchestra. Score in copyright."`
- **Could.** Evidence: strong for what the recording is. Conductor not verified, so not added.

### 6d. Spohr · `virtuosoconc` works[7]
- Current work: `["Violin Concerto No. 8, Op. 47, ‘Gesangsszene’: opening section","Louis Spohr","1816",false]`
- Current note: `"A violin concerto laid out like an operatic scene, with the violin singing recitative. The recording is the opening section. Hilary Hahn (violin)."`
- oEmbed: "Spohr: Violin Concerto No. 8 in A Minor, Op. 47 (Im Form einer Gesangsszene) : I. Recitative -..." (title cut off by YouTube), Hilary Hahn - Topic.
- Labelled? **Yes.**
- Fits the purpose? **Partly.** It fits the note's own point (the violin as opera singer) very well. It does not show what the lantern is about, "dazzling runs, leaps and tricks"; the display writing comes later in the concerto. The note should say so, so a student does not take a recitative for virtuoso display.
- Proposed note: `"A violin concerto laid out like an operatic scene. The recording is the first of three tracks: the opening, where the violin ‘sings’ a recitative like an opera soloist. The brilliant display comes later in the concerto. Hilary Hahn (violin)."` ("three tracks" is from my knowledge of the album; confirm on the Topic channel, or drop "of three tracks".)
- **Should.** Evidence: adequate.

### 6e. Chen Yi · `concertonow` works[17]
- Current work: `["Chinese Folk Dance Suite: II. YangKo","Chen Yi","2000",false]`
- Current note: `"A violin concerto in three movements on Chinese regional dances; the recording is the second. Cho-Liang Lin (violin), Singapore Symphony Orchestra, Lan Shui (BIS). Score in copyright (Theodore Presser)."`
- oEmbed: "Chinese Folk Dance Suite: II. YangKo. Elastically", Cho-Liang Lin - Topic.
- Labelled? **Yes** (title and note).
- Fits the purpose? **Yes.** One dance movement shows the lantern's point that the concerto now "paints a picture".
- Proposed note (clarity only): `"A violin concerto in three movements, each on a Chinese regional dance. The recording is the second movement, YangKo. Cho-Liang Lin (violin), Singapore Symphony Orchestra, Lan Shui (BIS). Score in copyright (Theodore Presser)."`
- **Could.** Evidence: strong for what the recording is.

**Date or link type change for any of 6a–6e?** No.

---

## 7. CP-0018 · "Javanese" for the 1889 Paris musicians

**Every hit.** I searched every string in `window.GX` for "Javan", "Java", "Sundan" and "gamelan". There are **two hits**, and no others (nothing in the `imppiano` or `impressionism` briefs, nothing in nursery_data.js or card.js):

1. `ATLAS.full.imppiano.deep`: "…“Pagodes”, from Debussy’s Estampes (1903), imitates the **Javanese gamelan he heard at the Paris Exposition of 1889**, and in his two books of Préludes (1910–13) each picture-title is printed at the end of the piece, not the beginning.…"
2. `ATLAS.why["imppiano>globalfusion"]`: "Debussy’s ‘Pagodes’ (1903) borrowed from the **Javanese gamelan he heard in Paris in 1889**, a one-sided meeting of traditions that later collaborations try to make equal."

Ravel is not connected to the 1889 gamelan anywhere in the data, and the source below does not mention him. Nothing needs removing on that count; the replacements keep him out.

**What is wrong.** The exhibit was called the *kampong javanais* and Java is the island, but the musicians and their gamelan were Sundanese, from West Java, a distinct people, language and musical tradition from the Central Javanese court gamelan that "Javanese gamelan" normally means.

**Evidence** (Sumarsam, *Javanese Gamelan and the West*, University of Rochester Press / Boydell & Brewer, 2013, chapter 4 "Gamelan as Intercultural Object"; PDF fetched 6 Dec 2026 from https://music.arts.uci.edu/abauer/Cross-Cultural/readings/Sumarsam_Debussy_and_after.pdf):
- p. 92: "a gamelan and a dance troupe from the same plantation in western Java".
- p. 94: "the musicians and dancers were Sundanese from the Parakan Salak plantation".
- p. 96: "four dancers from the court of Mangkunegaran in Surakarta also joined the performing group". So the four famous dancers were Central Javanese; the players and the instruments were Sundanese.
- p. 95 reports Jean-Pierre Chazal's conclusion that the instruments were a Sundanese sléndro set. Chazal's study is "« Grand succès pour les Exotiques »: retour sur les spectacles javanais de l'Exposition universelle de Paris en 1889", *Archipel* 63 (2002) (named in Sumarsam; not read today). Annegret Fauser, *Musical Encounters at the 1889 Paris World's Fair* (University of Rochester Press, 2005), is the standard book (cited by Sumarsam; not read today).
- The Jakarta Post, 16 May 2019 (Josa Lukman), names the set as the Sari Oneng Parakansalak gamelan, made in Sumedang, West Java, and now in the Prabu Geusan Ulun Museum, Sumedang; it was part of "Le Kampong Javanais", where 65 people lived (https://www.thejakartapost.com/life/2019/05/16/gamelan-debussy-reunited-at-impressions-universelles.html, fetched 6 Dec 2026). Note Sumarsam records a scholarly disagreement about exactly which instruments were played, so I have kept instrument names out of the proposed text.

**Proposed replacements** (targeted string edits)
1. `imppiano.deep`: replace
   `imitates the Javanese gamelan he heard at the Paris Exposition of 1889`
   with
   `imitates the gamelan he heard at the Paris Exposition universelle of 1889, played by Sundanese musicians from West Java`
2. `why["imppiano>globalfusion"]` → `"Debussy’s ‘Pagodes’ (1903) borrowed from the gamelan music he heard at the 1889 Exposition universelle in Paris, played by Sundanese musicians from West Java, a one-sided meeting of traditions that later collaborations try to make equal."`

**M/S/C:** **Must** (a factual error about whose music it was, on a card about fair borrowing).
**Date or link type change?** No. `imppiano>globalfusion` stays type `i`, 1901 → 1986.
**Evidence:** strong.
**Optional (Could):** add Sumarsam 2013 to `ATLAS.sources.imppiano`, which now lists Howat 2009 and Grove "Impressionism".

---

## 8. CP-0020 · impressionism: 1894 rests on one composer

**Current**
- `DATA.nodes[id=impressionism]`: `"y":1894,"d":"1894"`, kind Style, period modern.
- Works: Debussy *Prélude à l’après-midi d’un faune* 1894; Ravel *Rapsodie espagnole* 1908; Falla 1916; L. Boulanger 1918; Griffes 1919; Respighi 1924.
- The brief defines the lantern as "a style of orchestral writing" and names "Debussy and Ravel".

**What is wrong.** By the house rule ("the year at least two composers were working in it") 1894 has one composer. The second composer on the card first appears in 1908.

**Who is the second composer, and when?** Ravel, and earlier than the card shows:
- Ravel's overture *Shéhérazade* (ouverture de féerie) was composed in 1898 and first performed on 27 May 1899 at a Société nationale de musique concert, conducted by Ravel. Pierre Lalo's review found Ravel too indebted to Debussy; Ravel later called it "quite heavily dominated by the influence of Russian music" (https://en.wikipedia.org/wiki/Sh%C3%A9h%C3%A9razade_(Ravel), stored copy 12 Oct 2026; IRCAM work entry "Schéhérazade (1898)", https://brahms.ircam.fr/en/work/scheherazade, found, not read). Published only in 1975.
- In the same years Debussy was writing the orchestral *Nocturnes* (finished 1899; general knowledge, see Grove "Debussy").
- A firmer but later second work is Ravel's song cycle *Shéhérazade* for voice and orchestra, first performed 17 May 1904 (same Wikipedia page), whose string writing is compared there with Debussy's *Nocturnes*.

**Options**
| Option | `y` / `d` | Second composer and work | Links that change |
|---|---|---|---|
| **A (recommended)** | **1898 / "c.1898"** | Ravel, overture *Shéhérazade* (1898), beside Debussy's *Nocturnes* (1897–99) | **None** |
| A′ | 1899 / "1899" | same; dated by the overture's first performance and the completion of *Nocturnes* | **None** |
| B | 1903 / "1903" | Ravel, *Shéhérazade* song cycle (composed 1903) | `impressionism → imppiano` (i, 1901) becomes a **later influence** |
| C | 1908 / "1908" | Ravel, *Rapsodie espagnole* (the work on the card) | Three become **later influences**: `impressionism → imppiano` (1901), `impressionism → modquartet` (1903), `impressionism → english` (1907) |
| D | keep 1894 | none | None |

Full link list for this lantern, with the other lantern's year: out-going `i`: imppiano 1901, modquartet 1903, english 1907, balletsrusses 1909, ultramodern 1910, spectral 1980; out-going `r` (cannot flip): neoclassicism 1920, lessix 1920; in-coming: sympoem 1854 (`p`), rusopera 1836 (`i`), musicdrama 1865 (`r`). Any year up to and including 1901 flips nothing.

**Why A.** It is the literal reading of the rule, it keeps every link as it is, and it keeps the parent ahead of its child `imppiano` (1901), which matters because that link's why says the piano style took its harmony from the orchestral one. The cost: the 1898 overture is an early, little-known piece that Ravel himself tied to Russian models, so the stylistic claim leans on Lalo's 1899 review. Hence "c.1898" and evidence only adequate.

**Why D is defensible.** Every history starts musical impressionism with the *Faune* (the card's own `deep`: "often called the starting point of modern music"), and 1894 is also the year the Know It Cold booklet uses for its "trap" lesson. If Justin keeps 1894, the reason should be on record as an exception: "dated by its founding work; the second composer, Ravel, joins by 1898–99".

**If A is taken, make the date legible on the card (Could).** In `ATLAS.full.impressionism.deep`, replace
`His La mer (1905) and Ravel’s Rapsodie espagnole (1908) brought the style into larger orchestral designs.`
with
`Ravel’s first orchestral piece, the overture Shéhérazade (1898), followed within four years. Debussy’s La mer (1905) and Ravel’s Rapsodie espagnole (1908) brought the style into larger orchestral designs.`

**Other knock-ons to check at build time:** the lantern moves four years right on the map; `nurserytest` compares map output, so a date change must be added to its replay list (CLAUDE.md). Work dates, `REACH.styles.impressionism` and the whys that mention "1894" are dates of the *Faune* itself and stay.

**M/S/C:** **Should**.
**Date or link type change?** Date: yes under A, A′, B, C. Link types: none under any option; link *display* changes only under B (1 link) and C (3 links), listed above.
**Evidence:** adequate.
**For Justin:** A, A′ or D.

---

## 9. CP-0021 · motet → tudor: "influenced" or "grew from"?

**Current**
- `DATA.links`: `["motet","tudor","i"]` (motet `y` 1480 → tudor `y` 1549).
- `ATLAS.why["motet>tudor"]`: "Tallis and Byrd published Latin motets in Cantiones sacrae (1575), dedicated to Elizabeth I, written in the imitative style of the Franco-Flemish motet."
- tudor's other parents: `renmass → tudor` (`p`), `psalm → tudor` (`i`). tudor already has a gold "grew from" parent.
- History: the 29 Nov links audit, row A-6, changed `motet → anthem` from `p` to `i` and added a side note, "motet → tudor is currently i; that is the link that deserves p". CHECK2 recorded that the side note was deliberately not applied because it was not a register row.

**The case for "grew from" (p)**
- Part of Tudor church music simply *is* motet writing: Tallis's and Byrd's Latin works are motets, and the Garden files *Spem in alium* and Byrd's *Ave verum corpus* under `motet` as well.
- The short points of imitation that carry Edwardine anthems are a motet technique moved into English.
- A-6's auditor judged this the natural gold line once `motet → anthem` was demoted.

**The case for "influenced" (i)**
- **What each lantern is.** `motet` is titled "Imitative motet", dated c.1480, and its brief describes the continental technique of pervasive imitation (Josquin first). `tudor` is titled "Tudor church music: anthem and service" and its brief is about English-texted services and anthems after the 1549 Prayer Book. The question is therefore: did the English anthem-and-service repertory *descend from* the Franco-Flemish imitative motet? The scholarship says no; it absorbed it.
- **The English tradition was a separate, native one.** English polyphony from the 1470s to the 1540s (the Eton Choirbook votive antiphon and the festal Mass) was florid and melismatic, built on contrasts of voice-groups; only in the 1530s did "the melismatic voice-lines [begin] to be supplanted with more succinct phrasing from continental traditions", and from the 1560s Italian influence came "partly through Ferrabosco" into the imitative counterpoint of Tallis and Byrd (https://www.wikiwand.com/en/articles/Tudor_votive_style, fetched 6 Dec 2026; a tertiary summary that names Benham, Bowers and Skinner). That is a description of influence on an existing tradition. The Garden already draws that tradition's line: `renmass → tudor` (`p`), whose why names Taverner, Tallis and Sheppard.
- **The early anthem's own roots are English.** John Milsom, "Songs, Carols and *Contrafacta* in the Early History of the Tudor Anthem", *Proceedings of the Royal Musical Association* 107 (1980–81), 34–45: the early anthem "has generally been considered in the light of the English Reformation", but the Reformation "acted only as a catalyst" within a wider evolution of English musical style; his evidence is anthems that began as songs, carols and re-texted pieces (abstract and notes fetched 6 Dec 2026 from Cambridge Core, https://cambridge.org/core/journals/proceedings-of-the-royal-musical-association/article/songs-carols-and-contrafacta-in-the-early-history-of-the-tudor-anthem/4D45965084B52FD1D84740954A7A3CF7).
- **The why itself describes a borrowing**: "written in the imitative style of the Franco-Flemish motet". Style taken up, not a genre descended from.
- **Consistency with 29 Nov.** `motet → anthem`, `motet → mass`, `motet → luthchorale` and `motet → sacredconcerto` are all `i`. Making this one `p` would treat the same kind of debt differently, three days after 15 links were moved the other way.
- Standard places to confirm (not read today): Peter le Huray, *Music and the Reformation in England 1549–1660* (1967; CUP 1978); Hugh Benham, *Latin Church Music in England c.1460–1575* (1977); Joseph Kerman, *The Masses and Motets of William Byrd* (1981), on Byrd's 1575 motets and Alfonso Ferrabosco; Grove Music Online, "Anthem" and "Motet".

**Recommendation: keep "influenced" (i). No change to the link type.**
The strongest point for `p` is true but is about Latin motets by English composers, which the Garden already shows by placing those works on the `motet` card. The lantern as titled and briefed is the English service and anthem, whose parent is the native tradition.

**Optional strengthening of the why (Could)**, so the line says what was borrowed and when:
`"From the 1530s English composers took up the short points of imitation of the Franco-Flemish motet in place of the long melismas of the Eton Choirbook style. Tallis and Byrd published Latin motets in this style in Cantiones sacrae (1575), dedicated to Elizabeth I."`

**M/S/C:** type: no change. New why: **Could**.
**Date or link type change?** None recommended. For the record, if Justin did choose `p`: no date changes and no link can become a "later influence" (1480 → 1549 runs forward, and `p` links never flip); tudor would then have two gold parents (renmass and motet).
**Evidence:** adequate (one peer-reviewed abstract fetched; one tertiary summary; the books named were not read).
**For Justin:** confirm "keep i", since A-6's side note offered him `p`.

---

## 10. CP-0016 · Know It Cold: independent check of the seven landmark works

Commit `3b32b0e` ("Know It Cold: seven landmark works added; four landmark recordings replaced", 27 Nov 2026). The commit added only `works` and `media` entries; `git show` and REPORT.md confirm no `who`, `deep`, `elx` or `qs` text was added, so "text" below means the media note. Each work sits at the end of its list with media at the same index (checked: lengths match on all seven cards).

Date rule applied: the card year is the composition or first-performance year, or publication where that is all that is known, checked against IMSLP's work page. Recording standard applied: spec-know-it-cold ("official or reputable uploader… complete movement… Name performers so students can find another upload of the same recording if a link dies").

All seven oEmbed answers are stored copies (11 Oct to 27 Nov 2026). All seven IMSLP pages were fetched and are real work pages with scores.

### 10.1 Strozzi · `groundbass` works[6]
`["Arie, Op. 8: “Che si può fare”","Barbara Strozzi","1664",false]` · media `["https://www.youtube.com/watch?v=1F458aC_FUM","https://imslp.org/wiki/Arie,_Op.8_(Strozzi,_Barbara)","Lament over a descending ground. Ensemble Artaserse, France Musique."]`
| Field | Result | Evidence |
|---|---|---|
| Title | PASS | oEmbed "Barbara Strozzi : Che si può fare op. 8"; IMSLP "Arie, Op.8". |
| Composer | PASS | |
| Date | PASS | IMSLP: first published Venice, Francesco Magni, 1664. It is a publication year; the card's other dates (e.g. Lamento della ninfa 1638) are given the same way. |
| Lantern | PASS (not score-checked) | A lament on a repeating descending bass is the standard description and matches the card's Monteverdi example. I did not open the score. |
| Recording | PASS | France Musique concerts (broadcaster's channel); "Ensemble Artaserse / Scheen". |
| Score link | PASS, with a gap | Real page, four complete scores. The page does not list the pieces one by one, so a student is not told where to look. |
| Text (note) | **FAIL (minor)** | Singer not named; score not explained. |
Proposed note (**Should**): `"A lament over a descending ground bass. Céline Scheen (soprano), Ensemble Artaserse; France Musique. Score: the whole Op. 8 collection."` ("Céline" is from my knowledge; oEmbed gives "Scheen".)

### 10.2 Bach · `concertogrosso` works[6]
`["Brandenburg Concerto No. 5 in D, BWV 1050","J. S. Bach","1721",false]` · media `[…LHjbRMIIhuM, …/Brandenburg_Concerto_No.5,_BWV_1050_(Bach,_Johann_Sebastian), "Movement I ends with the long harpsichord cadenza. Netherlands Bach Society."]`
| Field | Result | Evidence |
|---|---|---|
| Title | PASS | oEmbed "'Brandenburg' Concerto no. 5 in D major BWV 1050". |
| Composer | PASS | |
| Date | PASS | IMSLP: composed 1720–21, holograph dated 1721. Matches Brandenburg No. 2 "1721" on the same card. |
| Lantern | PASS | Three soloists against strings; the card already holds Brandenburg No. 2. |
| Recording | PASS | Netherlands Bach Society's own channel ("Sato"). |
| Score link | PASS | Work page (reached by a redirect), 15 full scores including the holograph. |
| Text (note) | **FAIL (minor)** | "ends with" is loose: the cadenza comes near the end and the orchestra returns to close the movement (general knowledge; check against the linked score). Leader not named. |
Proposed note (**Should**): `"Near the end of the first movement the harpsichord plays a long solo cadenza before the orchestra returns. Complete concerto; Shunske Sato (violin and direction), Netherlands Bach Society."` ("Shunske", and that Sato directs, are from my knowledge.)

### 10.3 Mozart · `buffa` works[7]
`["Don Giovanni, K. 527: “Madamina, il catalogo è questo”","W. A. Mozart","1787",false]` · media `[…vyTEddU8E68, …/Don_Giovanni,_K.527_(Mozart,_Wolfgang_Amadeus), "Leporello’s Catalogue aria. Score: No. 4 in Act 1."]`
| Field | Result | Evidence |
|---|---|---|
| Title | PASS | oEmbed "Don Giovanni, K. 527: Act I: Madamina, il catalogo è questo (No. 4, Aria: Leporello)". |
| Composer | PASS | |
| Date | PASS | IMSLP: 1787. |
| Lantern | PASS | A servant's comic patter aria is core opera buffa. (The libretto calls the opera a *dramma giocoso*; no change needed.) |
| Recording | PASS | Label-supplied audio, "Teodor Currentzis - Topic". |
| Score link | PASS | Work page, 23 full scores. "No. 4" is confirmed by the oEmbed title; IMSLP's page does not number the aria. |
| Text (note) | **FAIL** against the recording standard | No performers named. |
Proposed note (**Should**): `"Leporello’s Catalogue aria: the servant lists his master’s conquests, country by country. Conducted by Teodor Currentzis (official audio). Score: the whole opera; this is No. 4 in Act 1."` Singer not verified, so not named.

### 10.4 Haydn · `quartet` works[6]
`["String Quartet in C, Op. 76 No. 3, ‘Emperor’: II. Poco adagio, cantabile","Joseph Haydn","1797",false]` · media `[…QkUW2Rny160, …/String_Quartets,_Op.76_(Haydn,_Joseph), "Recording is the second movement. Score: the whole Op. 76 set; No. 3 is the Emperor."]`
| Field | Result | Evidence |
|---|---|---|
| Title | PASS | oEmbed: "String Quartet in C Major… Op. 76, No. 3 - "Emperor": II. Poco adagio, cantabile". |
| Composer | PASS | |
| Date | PASS | IMSLP: composed 1796–97 (published 1799–1800). |
| Lantern | PASS | |
| Recording | PASS | "Amadeus Quartet - Topic" (label-supplied). |
| Score link | PASS | Set page; No. 3 in C, Hob. III:77, is listed as "Emperor". |
| Text (note) | **FAIL (minor)** | Excerpt and score are labelled well; performers not named. |
Proposed note (**Should**): `"Recording is the second movement, variations on Haydn’s own hymn for the Emperor, played by the Amadeus Quartet. Score: the whole Op. 76 set; No. 3 is the Emperor."`

### 10.5 Schubert · `lied` works[7]
`["“Erlkönig”, D. 328","Franz Schubert","1815",false]` · media `[…lTjXk-cPkrY, …/Erlk%C3%B6nig,_D.328_(Schubert,_Franz), "Matthias Goerne and Andreas Haefliger."]`
| Field | Result | Evidence |
|---|---|---|
| Title | PASS | |
| Composer | PASS | |
| Date | PASS | IMSLP: composed 1815; published 1821 as Op. 1. |
| Lantern | PASS, **with a question for Justin** | A separate lantern `romlied` ("Romantic Lied & song cycle", 1823) exists. But the `lied` card (c.1755) already holds *Gretchen am Spinnrade* (1814) and its `deep` already names "“Erlkönig” (1815)", and it carries Schröter's 1782 setting of the same poem, so the pairing on one card is deliberate and useful. Consistent as it stands. |
| Recording | PASS | harmonia mundi's own channel; both performers in the title. |
| Score link | PASS | Work page, 17 scores. |
| Text (note) | PASS | Performers named. Could add voices: `"Matthias Goerne (baritone) and Andreas Haefliger (piano). Compare Corona Schröter’s 1782 setting of the same poem on this card."` |

### 10.6 Brahms · `romsym` works[7]
`["Symphony No. 4 in E minor, Op. 98: IV. Allegro energico e passionato","Johannes Brahms","1885",false]` · media `[…0WoYVCOWF_8, …/Symphony_No.4,_Op.98_(Brahms,_Johannes), "The finale is a passacaglia. Recording is the finale only; score is the whole symphony."]`
| Field | Result | Evidence |
|---|---|---|
| Title | PASS | oEmbed "Symphony No. 4 in E Minor, Op. 98: IV. Allegro energico e passionato"; IMSLP movement list agrees. |
| Composer | PASS | |
| Date | PASS | IMSLP: composed 1884–85; first edition Simrock 1886. |
| Lantern | PASS | |
| Recording | PASS, **weakly identified** | "Bernard Haitink - Topic" (label-supplied). The title names neither the composer nor the orchestra, and Haitink recorded the work more than once, so a student could not find "the same recording" elsewhere. |
| Score link | PASS | Work page, five full scores. |
| Text (note) | **FAIL (minor)** | Excerpt labelled; performers not named. |
Proposed note (**Should**): `"The finale is a passacaglia: variations over a repeating eight-bar theme. Recording is the finale only, conducted by Bernard Haitink (official audio; the orchestra is not named in the video title). Score is the whole symphony."` ("eight-bar theme" is general knowledge; check against the linked score or drop the clause.) Someone who can open the video should add the orchestra.

### 10.7 Schoenberg · `romquartet` works[7]
`["Verklärte Nacht, Op. 4 (string sextet)","Arnold Schoenberg","1899",false]` · media `[…dNER5JVCTPw, …/Verkl%C3%A4rte_Nacht,_Op.4_(Schoenberg,_Arnold), "The original version for string sextet."]`
| Field | Result | Evidence |
|---|---|---|
| Title | PASS | |
| Composer | PASS | |
| Date | PASS | IMSLP: holograph dated 1 December 1899; first published 1905 (Dreililien). |
| Lantern | **FAIL as it stands** (Justin's principle) | The lantern is "Late & Romantic string quartet"; this is a sextet, and neither the note nor the card's `deep` says why it is here. The spec placed it here as the "valid late Romantic" boundary work. No sextet or general Romantic string-chamber lantern exists, so the fix is the note, not a move. |
| Recording | PASS, **not length-checked** | Musethica's own channel ("Musethica Festival Berlin 2019"). Players not named in the title; completeness not verified. |
| Score link | PASS | Work page: manuscript, first edition and sextet parts, all marked public domain. |
| Text (note) | **FAIL** | Purpose not explicit; performers not named. |
Proposed note (**Should**): `"Not a quartet: a string sextet in one movement that follows a poem by Richard Dehmel. It is here as the far edge of Romantic chamber music for strings, written in 1899 with harmony stretched as far as a key will hold. The original version for six players, from the Musethica Festival Berlin 2019."`

**Overall for item 10:** every title, composer, date, recording and score link PASSES. The faults are all in the notes (performers missing on six of seven; one loose statement; one unexplained placement). None is a Must. **No date or link type changes.**
**Evidence:** strong for links and dates (oEmbed + IMSLP fetched); the small musical statements in the proposed notes are marked where they rest on general knowledge.

---

## Summary

| id | item | proposed change | M/S/C | evidence | left for Justin |
|---|---|---|---|---|---|
| CP-0006 | fugue works[4] title carries BWV 846 | Title → "Fugue in G minor, BWV 578, ‘Little’"; date c.1707 → c.1703–07; note names Schouten / Netherlands Bach Society; same change in REACH example. Optional: append the C major fugue, BWV 846, as its own work (NBS recording verified) | Must (title); Should (date); Could (split) | strong | Wording of the title ("Little Fugue…" or "Fugue…, ‘Little’"); whether to add BWV 846 |
| CP-0015 | oratorio Messiah is Part 1 only; all card references are to "Hallelujah" (Part 2) | Replace with AAM / VOCES8 full concert `lFjQ77ol2DI` + note; alternatives: Royal Melbourne Philharmonic `UJgdmDQAhRQ`, or Part 2 of the present performance | Must | strong (fault); adequate (replacement: length not checked) | Which recording; someone must play-check it is complete and add the Hallelujah time stamp |
| CP-0017 | triosonata Marini `PHsxWDwb0iU` | It **is** the right work (Musica Antiqua Köln), on a private channel. Keep the link, add a provenance note; or swap to Royal Baroque `K1XO5MQBBP8` after a listen | Should | strong (identity); adequate (alternatives) | Keep with note, or swap |
| CP-0012 | nationaldance Iberia, Arrau 1947 re-upload | Keep the complete Book 1 with a provenance note (recorded New York 1947, Columbia; collector's upload) and fix the third title; or switch to the official Topic track of Evocación `2qZvBxHtd-g` and retitle as an excerpt | Should | adequate | Complete-but-unofficial, or official-but-one-piece |
| CP-0013 | pwsym: Takemitsu, Dutilleux are not symphonies | Dutilleux: move to `concorch` (Concerto for orchestra & neo-Baroque concerto) with a purpose note, or stay with a "Not a symphony…" note. Takemitsu: stay with a "Not a symphony…" purpose note (no better lantern exists) | Should | adequate | Dutilleux move or stay; whether Takemitsu stays at all |
| CP-0014 | Excerpts: Kurtág, Partch, Scelsi, Spohr, Chen Yi | Kurtág: add Isabelle Faust and the fragment's size. Partch: note must say the recording is the Exordium. Spohr: say the display comes later. Scelsi, Chen Yi: already labelled; small clarity edits | Should (Kurtág, Partch, Spohr); Could (Scelsi, Chen Yi) | strong (Kurtág); adequate (others) | Confirm Partch's Exordium is instruments alone; confirm Spohr "three tracks" |
| CP-0018 | "Javanese gamelan" 1889 (2 hits: imppiano.deep; why imppiano>globalfusion) | Both → "the gamelan he heard at the … Exposition universelle of 1889, played by Sundanese musicians from West Java". Ravel not involved anywhere | Must | strong (Sumarsam 2013, pp. 92–96) | Nothing; optional source line |
| CP-0020 | impressionism dated 1894 on one composer | `y` 1894 → 1898, `d` → "c.1898" (Ravel, overture Shéhérazade, 1898; Debussy, Nocturnes). **No link changes** for any year up to 1901. 1903 would flip 1 link, 1908 would flip 3 | Should | adequate | 1898, 1899, or keep 1894 as a recorded exception; whether to add the Ravel sentence to `deep` |
| CP-0021 | motet → tudor link type | **Keep "influenced"**. Optional sharper why naming the 1530s and the Eton Choirbook style | No change (why: Could) | adequate | Confirm "keep i" (the 29 Nov audit's side note offered `p`) |
| CP-0016 | Know It Cold seven works | All titles, composers, dates, recordings and score links PASS. Notes FAIL on six (performers not named; Brandenburg "ends with"; Verklärte Nacht's purpose on a quartet card). Seven replacement notes drafted | Should | strong (links, dates); adequate (note wording) | Erlkönig on `lied` or `romlied` (consistent as is); name the orchestra for the Brahms |

Changes to dates or link types across the whole register: **one lantern date (impressionism, if option A is taken) and one work date (BWV 578); no link type changes; no link becomes a "later influence" under any recommended option.**
