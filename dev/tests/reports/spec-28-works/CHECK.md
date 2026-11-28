# Independent check: 28 works (branch add-28-works, commit 56926b5)

Checker did not build this. Nothing in gx_data.js or code was edited. Written as the check proceeds.

## 1. Structure (old 3b32b0e vs new 56926b5, parsed with node) — PASS

- All 28 works present, each appended at the END of its spec lantern; [title, composer, year, false] matches works.json exactly.
- media[i] == [youtube, imslp, note] at the same index as each work, for all 28.
- Existing works and media in every lantern unchanged (prefix-identical). 213 nodes before and after; no other node field changed.
- Only padding: concertonow media padded with 11 x [] (media had 6 entries, works had 17) so Chen Yi sits at index 17.
- TAGS: 24 new, 0 changed. PEOPLE: 24 new, 0 changed. Rachmaninoff already tagged.
- MIN, REACH, GEO, DATA.periods/links/events, all ATLAS keys other than full[].media: identical.

## 8. Guide scope line — PASS

src/template.html line 1391 and built index.html both contain the exact sentence, character for character.

## 2. YouTube links (oembed via WebFetch, all 28) — PASS with 1 Should

All 28 resolve; every title is the right work and matches the performers named in the note. Excerpts are all labelled in the work title or note (12, 14, 18, 19, 20, 24, 28).

| # | oembed title | uploader | result |
|---|---|---|---|
| 1 | Alim Beisembayev/John Wilson Rachmaninoff Piano Concerto no. 2 BBC Proms 2023 | Alim Beisembayev | ok |
| 2 | S. RACHMANINOFF. Etudes-tableaux op. 39 (complete) - V. Gryaznov | Vyacheslav Gryaznov | ok |
| 3 | S. Rachmaninoff, Rhapsody on a theme by Paganini op.43, Alexandra Dovgan, Cornelius Meister | Alexandra Dovgan | ok |
| 4 | Rachmaninoff: Morceaux de fantaisie, Op. 3: No. 2, Prelude in C-Sharp Minor | Lang Lang - Topic | ok |
| 5 | Dunstaple: Veni sancte spiritus / Veni creator | Pomerium - Topic | ok |
| 6 | Balakirev: Islamey: Islamey (Oriental Fantasy) | Lang Lang - Topic | ok |
| 7 | Allegri, Miserere mei, King's College, Cambridge | KingsCollegeChoir | ok |
| 8 | Augustin Hadelich plays Tartini's "Devil's Trill" | Augustin Hadelich | ok |
| 9 | Takemitsu: Requiem pour orchestre à cordes | Saito Kinen Orchestra - Topic | ok |
| 10 | Schnittke: Concerto Grosso No 1 (1977), Jehye Lee & James Cuddeford | Hong Kong Sinfonietta | ok |
| 11 | Dutilleux - Métaboles, Alan Gilbert, NDR Elbphilharmonie Orchester | ARD Klassik | ok |
| 12 | Kafka-Fragmente, Op. 24, Teil 1: Nichts dergleichen | Anna Prohaska - Topic | ok (one fragment, labelled) |
| 13 | Projection 1 (1950) | Frances-Marie Uitti - Topic | ok |
| 14 | Delusion of the Fury: Exordium | Ensemble Musikfabrik - Topic | ok (labelled) |
| 15 | Conlon Nancarrow, Study for Player Piano No. 21 (Canon X) | Jürgen Hocker | ok |
| 16 | Punch and Judy Harrison Birtwistle Richard Rittelmann Walter Kobera Neue Oper Wien | Richard R. | ok; description calls it the complete video; duration could not be read (see C7) |
| 17 | Louis Andriessen "De Staat" Marathon 2017 | Bang on a Can | ok; Oberlin news page confirms Oberlin CME / Timothy Weiss played it there |
| 18 | 4 Pezzi (Su una nota sola): I. | RSO-Wien - Topic | ok (labelled) |
| 19 | Elsa Dreisig sings ... (The Jewel Song) | Warner Classics | ok |
| 20 | Massenet: Manon, Act II: Adieu, notre petite table | Renée Fleming - Topic | ok |
| 21 | Albeniz: Iberia, book 1 (Evocation, El puerto, Corpus en Sevilla) - Claudio Arrau, piano | CLASSIC&OPERA | right piece and performer, but third-party re-upload (S1) |
| 22 | Martinů: Double Concerto for Two String Orchestras, Piano, and Timpani, The Orchestra Now | The Orchestra Now | ok |
| 23 | Enescu: Romanian Rhapsody No. 1 - Tito Muñoz/SWR Symphonieorchester | Tito Muñoz | ok |
| 24 | Spohr: Violin Concerto No. 8 in A Minor, Op. 47 (...Gesangsszene): I. Recitative - ... | Hilary Hahn - Topic | ok (labelled) |
| 25 | Pauline Viardot: Hai luli | Cecilia Bartoli - Topic | ok |
| 26 | Bonds - The Negro Speaks of Rivers, Chrystal E. Williams, soprano | astralartists | ok |
| 27 | KBS Symphony Orchestra - Isang Yun / Réak / KBS19980225 | KBS Classic | ok |
| 28 | Chinese Folk Dance Suite: II. YangKo. Elastically | Cho-Liang Lin - Topic | ok (labelled) |

## 3. IMSLP links and copyright notes — PASS

All 16 IMSLP links open the correct work page (1, 2, 3, 4, 5, 6, 7, 8, 19, 20, 21, 22, 23, 24, 25, 26).
- 4 goes to the Op. 3 set; No. 2 is the Prelude. 23 goes to the pair of rhapsodies (note says so). 25: Haï luli is No. 4 (matches note); 1880 first publication.
- 5: page is the four-voice motet (DTÖ 1900 edition), spelled Dunstaple there.
- 22 Martinů (d. 1959): IMSLP marks Non-PD US, Non-PD EU; Australia life+70 runs to end 2029. Note correct.
- 26 Bonds (d. 1972): IMSLP marks Non-PD Canada/US/EU; not PD in Australia. Note correct.
- "Score in copyright" on 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 27, 28: all plausible (deaths 1974 to 2022; Kurtág and Chen Yi living). Publishers right for Schnittke, Kurtág, Feldman, Birtwistle, Andriessen, Yun, Chen Yi. Dutilleux: see S2.
- Enescu (d. 1955) became PD in Australia on 1 Jan 2026; no note needed.

## 4. Years — PASS with 1 Could

| # | data | source | result |
|---|---|---|---|
| 1 | 1901 | IMSLP 1900–01, published 1901 | ok |
| 2 | 1917 | IMSLP 1916–17, published 1917 | ok |
| 3 | 1934 | IMSLP | ok |
| 4 | 1892 | IMSLP | ok |
| 5 | early 15th century | no firm date exists | ok |
| 6 | 1869 | IMSLP, Wikipedia (Aug–Sep 1869) | ok |
| 7 | c.1638 | IMSLP "1638 ca." | ok |
| 8 | c.1740s | Wikipedia: Tartini claimed 1713, scholars say 1740s | ok |
| 9 | 1957 | BSO programme note (premiere 20 June 1957) | ok |
| 10 | 1977 | uploader title; standard date 1976–77 | ok |
| 11 | 1964 | IRCAM 1964; Wikipedia 1963–64 | ok |
| 12 | 1985–86 | LA Phil: begun 1985, finished late 1986 (some catalogues say 1985–87, counting the 1987 premiere) | ok |
| 13 | 1950 | recording title, standard | ok |
| 14 | 1966 | Wikipedia: music completed 17 March 1966, premiere 1969 | ok |
| 15 | 1961 | Wikipedia: "presumably written in 1961" | C1 |
| 16 | 1968, premiere | Wikipedia: written 1966–67, premiere 8 June 1968 Aldeburgh | ok |
| 17 | 1976, premiere | IRCAM: premiere 28 Nov 1976 Amsterdam | ok |
| 18 | 1959 | Wikipedia (Scelsi) | ok |
| 19 | 1859, premiere | standard (19 March 1859); IMSLP 1856–59 | ok |
| 20 | 1884, premiere | standard (19 Jan 1884) | ok |
| 21 | 1906, published | IMSLP: Evocación dated Dec 1905; first edition 1906–08 | ok |
| 22 | 1938 | IMSLP | ok |
| 23 | 1901 | IMSLP (14 Aug 1901) | ok |
| 24 | 1816 | IMSLP | ok |
| 25 | 1880 | IMSLP first publication 1880 (strictly a publication date) | ok, C2 |
| 26 | 1942, published | IMSLP: Handy Brothers 1942 | ok |
| 27 | 1966 | Boosey, IRCAM | ok |
| 28 | 2000 | BIS booklet (premiere 2001) | ok |

## 5. Notes — 1 Must, 2 Should, several Could

Verified true: Rhapsody 24 variations with Dies irae; Op. 39 nine pieces; Dunstable four voices, hymn plus sequence; Islamey "Oriental fantasy" on a Kabardian (Caucasus) dance tune; Allegri nine voices in two choirs (IMSLP), Psalm 51; Tartini finale trills over a second line; Takemitsu and Hayasaka (see C3); Schnittke scoring; Feldman graphic grid; Partch own instruments, 43-note scale, Exordium is section 1; Nancarrow one voice accelerates as the other slows and they meet halfway; De Staat four women's voices, Plato, brass-heavy (4 each of oboes, horns, trumpets, trombones); Scelsi one pitch per piece; Jewel Song Act III; "Adieu" Act II; Iberia Book 1 contents; Spohr "in the form of a vocal scene"; Viardot text (de Maistre) is a woman anxious for her absent lover; Bonds sets Hughes; Réak (publisher: "ceremonial music", pointing to Korean royal shrine music); Chen Yi three movements (Lion Dance, YangKo, Muqam), "a violin concerto in all but name" (BIS).
Australian spelling: no US spellings found ("colour" used).

## 6. TAGS — PASS

Women: Chen Yi, Viardot, Bonds = 1; all others 0. Regions: all correct. Chen Yi and Isang Yun are "O", consistent with existing Tan Dun, Zhou Long, Du Yun, Unsuk Chin (born-in-Asia convention, though Chen Yi is US-based and Yun took German citizenship). Kurtág (100, living) and Chen Yi (living) both carry "Score in copyright". See C8 for id style.

## 7. Placement

- Tartini → galant: defensible (scholars date it to the 1740s partly because of its galant idiom), BUT the spec's reason is wrong: a lantern "Trio sonata & solo sonata" (triosonata, c.1610, Baroque) exists and already holds Biber's Rosary Sonatas. See S3.
- Gounod → grandopera: reasonable. Faust opened in 1859 at the Théâtre-Lyrique with spoken dialogue and only became an Opéra work (recitatives, ballet) in 1869; the listed year is the pre-grand-opéra version. See C5.
- Massenet → opcomique: correct by genre (Manon is an opéra comique, premiered at the Opéra-Comique). It is a century later than everything else in a Classical-period lantern, but it belongs.
- Takemitsu, Dutilleux, Yun → pwsym: none is a symphony and none uses the word. Acceptable as the post-1945 orchestral home; Réak would sit more naturally in soundmass (c.1960). The intercultural lantern (2007, Aboriginal collaboration) is rightly not used. See S4.
- Partch → ultramodern: lantern brief says "early twentieth century"; a 1966 work is late, but Partch is of that American experimental line. Fine.
- Feldman 1950 → chance (lantern dated 1951): one year before the lantern's start. Fine, noted.
- All others: good homes.
- Appending at the end puts works out of date order inside lanterns (e.g. Islamey 1869 after Nazareth 1893). This is what the spec asked for.

## Findings

| id | finding + evidence | level | proposed fix |
|---|---|---|---|
| M1 | #11 Dutilleux note: "each ... spotlighting a different section of the orchestra" is wrong for the fifth piece. Movements 1–4 feature woodwind, strings, brass, percussion; the fifth (Flamboyant) brings the whole orchestra together (Wikipedia Métaboles; standard programme notes). | Must | "Five linked pieces played without a break. The first four spotlight woodwind, strings, brass and percussion in turn; the last brings the whole orchestra together." |
| S1 | #21 Iberia video is on "CLASSIC&OPERA", a third-party channel re-uploading a 1947 Arrau recording; no label or licence credited. Spec says no anonymous re-uploads. Right piece, right performer, but takedown risk. | Should | Swap for an artist/label upload of Book 1 (a "Topic" channel), or accept and note "1947 recording". |
| S2 | #11 "Score in copyright (Leduc)": IRCAM lists the publisher as Heugel (a Leduc imprint since 1980). | Should | "(Heugel/Leduc)". |
| S3 | #8 Tartini: spec says there is no Baroque solo-sonata lantern, but triosonata = "Trio sonata & solo sonata" exists. Note calls the piece "A Baroque violin sonata" while it sits in Galant style. | Should | Justin to choose: move to triosonata, or keep in galant and say why in the note (e.g. "late Baroque sonata with galant melody"). |
| S4 | #9, #11, #27 in "The symphony after 1945": three non-symphonies. Réak is a sound-layer piece of 1966. | Should | Consider Réak → soundmass; leave Takemitsu and Dutilleux, or accept all three as flagged. |
| S5 | #12 Kurtág note says texts come from Kafka's "notebooks and letters"; the main source is the diaries (EMB listing: diaries and letters; LA Phil: notebooks, diaries and letters). | Should | "Kafka's diaries, letters and notebooks". |
| C1 | #15 Nancarrow year given as flat 1961; sources say "presumably 1961". | Could | "c.1961". |
| C2 | #25 Viardot 1880 is the publication year of the collection. | Could | "1880, published". |
| C3 | #9 "written in memory of ... Hayasaka": widely stated, but the BSO note says there was no formal dedicatee and Takemitsu also thought of it as his own eulogy. | Could | Leave, or "written with the death of ... Hayasaka in mind". |
| C4 | #27 "court ritual music": publisher glosses Réak as "ceremonial music". | Could | "a Korean word for ceremonial (ritual) music". |
| C5 | #19 Faust in Grand opéra with year 1859. | Could | Add to note: "Reworked for the Paris Opéra in 1869." |
| C6 | #28 title "Yang Ko"; publisher and recording spell it "YangKo". | Could | "II. YangKo". |
| C7 | #16 Punch and Judy: could not read the video length; relying on uploader's "complete video". #22 "face each other" and #26 "long vocal line over a rolling piano part" are stated as fact but were not checked against a score. | Could | Open #16 once to confirm it is full length; soften #22 to "Two string orchestras answer each other". |
| C8 | Chen Yi person id is "chen-yi"; every other composer in concertonow uses the "c-" prefix (c-tan-dun). No code depends on it. | Could | Rename to "c-chen-yi" if the prefix is a convention. |

## Verdict: NOT READY

Must 1, Should 5, Could 8. One sentence in one note (M1) is the only blocker; data structure, all 28 links, all years, tags and the Guide line pass.

Limits of this check: YouTube availability in Australia, video lengths and audio content were not tested (oembed and page text only); Wikipedia pages for a few works did not load, so those rest on publisher, IRCAM, IMSLP or programme-note sources named above.

## Re-check of fixes (8d35bb6)

Independent re-check, 29 Nov. Scope: only the fixes made after the check above (git diff 56926b5..8d35bb6 on works.json and gx_data.js). Nothing in gx_data.js, works.json or code was edited. Old and new gx_data.js were both loaded in node and compared field by field.

| # | item | result | evidence |
|---|---|---|---|
| 1 | Dutilleux Métaboles note (M1) | PASS | New note: "Five linked pieces played without a break: the first four spotlight woodwind, strings, brass and percussion in turn, and the last brings the whole orchestra together." Wikipedia (Métaboles): five overlapping movements "played without pause"; opens with woodwind chords; second "wholly dedicated to divisi strings"; third "dominated by brass"; fourth percussion; "the fifth movement brings all the instruments together". |
| 2 | Heugel/Leduc (S2) | PASS | Note now ends "Score in copyright (Heugel/Leduc)". IRCAM work page gives publisher "Heugel"; retail listings sell it under Leduc. |
| 3 | Kurtág note (S5) | PASS | Now "words from Kafka's diaries, notebooks and letters, for soprano and violin". Editio Musica Budapest listing: "selected from diaries and letters"; harmonia mundi booklet: "the diary, letters and a posthumous text" (the posthumous text is the notebooks). Diaries now named first. |
| 4 | Tartini → triosonata, Réak → soundmass | PASS | triosonata: works[7] = Tartini, media[7] = its YouTube, IMSLP and note (works 8, media 8). soundmass: works[8] = Réak, media[8] = its YouTube and note (works 9, media 9). galant: works 7 → 6, media 7 → 6, no Tartini. pwsym: works 10 → 9, media 10 → 9, no Réak; Takemitsu [7] and Dutilleux [8] still line up with their media. Existing entries in all four lanterns keep their order. Neither work appears in any other lantern. The Tartini note "A Baroque violin sonata" now agrees with its Baroque lantern. |
| 5a | Nancarrow "c.1961" (C1) | PASS | pwpiano works[7] year "c.1961". Wikipedia "presumably written in 1961"; nancarrow.de list of works gives 1961. |
| 5b | Viardot "1880, published" (C2) | PASS | melodie works[7] year "1880, published". IMSLP: first publication 1880, no composition date; Haï luli is No. 4. |
| 5c | Takemitsu note (C3) | PASS | "written after the death of the film composer Fumio Hayasaka". Hayasaka died 1955, Requiem 1957; wording no longer claims a formal dedication. |
| 5d | Réak "ceremonial music" (C4) | PASS | Note: "the title means ceremonial music". Boosey & Hawkes Yun brochure: "the Korean title has to be translated as 'ceremonial music'". Boosey work page: 1966, Bote & Bock. |
| 5e | Chen Yi "YangKo" (C6) | PASS | concertonow works[17] title "Chinese Folk Dance Suite: II. YangKo". Matches the recording title checked above (#28) and the publisher's spelling. |
| 6 | Nothing else changed in gx_data.js | PASS | 213 nodes before and after, same order. Only differences: works in triosonata, galant, soundmass, pwsym (the two moves), melodie [7] year, concertonow [17] title, pwpiano [7] year; media in triosonata, galant, soundmass, pwsym (the moves plus the Takemitsu and Dutilleux notes) and voicenew [7] (Kurtág note). MIN, TAGS, PEOPLE, REACH, GEO, DATA.periods/links/events, every other node field, and every ATLAS key other than those five media lists: identical. All 28 rows of works.json match gx_data.js exactly (title, composer, year, false; media at the same index). |

Also seen: index.html changed in one line only, the cache tag on the gx_data.js script (v=6a69e4f864 → v=abd54a303d). Expected from the build.

Still open for Justin, not blockers (unchanged by these fixes): S1 Iberia on a third-party re-upload channel; Takemitsu and Dutilleux kept in "The symphony after 1945"; C5, C7, C8 not taken.

Limits: the Wikipedia page for Kafka-Fragmente did not load, so item 3 rests on the publisher listing and the harmonia mundi booklet; the publisher's own page for the YangKo spelling was not reopened (rests on the recording title and the earlier check).

### Verdict: READY

Must 0. All nine fixes are in, correct and consistent between works.json and gx_data.js, and nothing else moved.
