# Dance challenges: independent check (6 Dec 2026)

Checker: independent agent (did not draft). Draft checked: /home/claude/drafts/challenges-draft.md (Sonnet, 19 Nov 2026).
Data: /home/claude/gmain/gx_data.js (ATLAS.dances, ATLAS.full[lantern].media).

Rule applied: an answer key is only given where notation was actually seen in this session. Anything else is UNCHECKED / HOLD.

## Setup notes
- The draft file was not present at first look; it appeared a minute later (written by the caller). Checked the version with 16 lines.
- Data count: the dances list has 24 dances; 17 have an empty `rhythm` (no fixed rhythm), not 16. The 17th is Bolero (Ravel), which has no draft line and no lantern. Flag for Justin.
- Bash network: imslp.org is blocked by the session proxy (403 "no rule allows this host"), and so is the YouTube oEmbed endpoint via curl. WebFetch reaches both.

## Method that worked
IMSLP PDFs do not render in the built-in browser pane, and IMSLP is blocked from Bash. Working route: open the IMSLP PDF in Google's PDF viewer (docs.google.com/viewer?url=<IMSLP file URL>) in the built-in browser, fetch the viewer's own page image at 2400 px wide, crop the opening bars on a canvas, and screenshot. Every answer key below was read from those page images, not from memory.

Recording identities were checked by WebFetch on YouTube oEmbed.

---

## 1. Allemande (Bach, Cello Suite No. 1, BWV 1007)
- Source: IMSLP #01298, file BWV1007.pdf (Bach-Gesellschaft Ausgabe, vol. 27.1, p. 60), https://imslp.org/wiki/File:BWV1007.pdf, from https://imslp.org/wiki/Cello_Suite_No.1_in_G_major,_BWV_1007_(Bach,_Johann_Sebastian)
- Seen: metre C (4/4); upbeat = one semiquaver (matches data row "often one semiquaver").
- Bar 1: three-note chord written as a crotchet, then three groups of four semiquavers.
- Answer key: ta tika tika tika tika tika tika. All values in the set.
- Recording: https://www.youtube.com/watch?v=H1S53_Reats = "Bach Cello Suite No 1 G-Major BWV 1007 (Manuel Fischer-Dieskau - Baroque Cello)". The whole suite; the Allemande is movement 2. Chord plus running semiquavers is clearly audible; a player may spread the chord, which doesn't change the count.
- Verdict: PASS. Line as drafted. (Hard but fair: 12 fast semiquavers.)

## 2. Courante (Bach, Cello Suite No. 1, BWV 1007)
- Source: same BGA file, p. 61.
- Seen: metre 3/4; upbeat = ONE QUAVER. Drafter's flag ("a cello site calls the upbeat long; data row says short") resolved: the score has a single quaver, so "short upbeat" in the data is right.
- Bar 1: two quavers | quaver + two semiquavers | four semiquavers.
- Answer key: ti-ti ti tika tika tika. All in the set.
- Recording: same video (movement 3). Clearly audible.
- Verdict: PASS. Line as drafted.

## 3. Gigue (Bach, Cello Suite No. 1, BWV 1007)
- Source: same BGA file, p. 63.
- Seen: metre 6/8; upbeat = one quaver.
- Bar 1: six even quavers (3 + 3).
- Answer key: ti ti ti ti ti ti (two groups of three quavers). All values in the set (quavers only). Note for Justin: the set has no compound "ti-ti-ti" name; written answers may group them as "ti-ti ti, ti-ti ti" and should be accepted.
- Recording: same video (last movement). Clearly audible.
- Verdict: PASS. Line as drafted. (Bar 3, tika ti ti tika ti ti, would be a harder alternative if Justin wants one.)

## Recording map (who has a linked recording in the Garden)
"Hear it in" in the Dances guide opens the lantern; the lantern's media list (aligned with DATA.nodes[lantern].works) is what a student can actually play. oEmbed titles:
- Pavane: hwm0of4Xsgc = "Thoinot Arbeau (Jehan Tabourot): Belle qui tiens ma vie (c.1530, publ. 1589)", EARLY MUSIC MIDI (a MIDI rendition, not players).
- Galliard: K3lAc5vjlFk = "Gervaise ... Pavane et Gaillarde de la Guerre (1556)", MusicaMagnaMusica.
- Allemande, Courante, Gigue: H1S53_Reats = Fischer-Dieskau, Cello Suite No. 1 complete.
- Minuet: 8OD1EhvaXMI = "[NYCP] Mozart - Eine kleine Nachtmusik K. 525", New York Classical Players.
- Chaconne: 44Wz92zQe04 = "Bach - Violin Partita no. 2 ... BWV 1004 - Sato | Netherlands Bach Society" (whole partita).
- Galop: zWytgJy-u8w = "Offenbach - Infernal Galop from Orpheus in the Underworld (Orchestre de Paris)", EuroArtsChannel.
- Jota: 78cfToEWqvs = "Falla: The Three Cornered Hat, Frühbeck de Burgos & The Phil (1963)" (complete ballet; Final Dance is at the end).
- NO linked recording of the example work: Bourrée (BWV 1009 not in the suite lantern), Passepied (BWV 1066 not in overture lantern), Loure (BWV 1006 not in suite lantern), Passacaglia (BWV 582 not in groundbass media; only a minaret mention), Polka (Tritsch-Tratsch not in operetta lantern), Tango (zeitoper has only "Die Moritat von Mackie Messer", X7eO7MKEZAY, Lotte Lenya), Seguidilla (verismo's Carmen video UT13PyHldt4 is the Met's Habanera only, Elīna Garanča).
  For these seven, a student who clicks "Hear it in" lands on a lantern that does not contain the music. Either add a recording or swap the example. This is a data gap, separate from the wording of the lines.

## 4. Bourrée (Bach, Cello Suite No. 3, BWV 1009: Bourrée I)
- Source: IMSLP #01300, BWV1009.pdf (Bach-Gesellschaft Ausgabe, vol. 27.1, p. 72), https://imslp.org/wiki/Cello_Suite_No.3_in_C_major,_BWV_1009_(Bach,_Johann_Sebastian)
- Seen: metre ¢ (2/2); upbeat = two quavers (one crotchet's worth; matches data row).
- Bar 1: crotchet, two quavers, crotchet, crotchet.
- Answer key: ta ti-ti ta ta. All in the set.
- Recording: none linked in the Garden (see map). In any recording the opening is clear and slow enough to hear.
- Verdict: PASS for the line, conditional on a recording being added to the suite lantern (or the student finding one). If Justin won't add one, HOLD.

## 5. Pavane (Arbeau, Belle qui tiens ma vie)
- Source: IMSLP #843446, Henry Expert ed., Répertoire populaire de la musique de la Renaissance (Paris, Senart), "Pavane ... de Thoinot Arbeau (1589)", https://imslp.org/wiki/Belle_qui_tiens_ma_vie_(Arbeau,_Thoinot) (file PMLP1327009-EXP_RPMR_1.pdf), p. 1.
- Seen: metre ¢ (2/2); no upbeat (tune starts on the downbeat; matches data).
- Soprano, bars 1–8: semibreve | minim minim | minim minim | semibreve | minim minim | minim minim | minim minim | semibreve. Shape: long, short short, short short, long ...
- Problem with the draft line: in Expert's barring (original values), "the first bar" is ONE semibreve, so the answer is a single note (tuuum). The drafter's Mutopia edition halves the values and bars differently (tum ta ta). The answer depends on which edition you hold, so the line as written is not fair.
- Fix: make it edition-proof by naming the short note as ta and asking for the first six notes.
- Answer key (short note = ta): tum ta ta ta ta tum. All in the set. (In Expert's original values the same notes are tuuum tum tum tum tum tuuum.)
- Recording: hwm0of4Xsgc, "EARLY MUSIC MIDI" (a MIDI rendition). Opening long-short-short pattern is plain and slow; audible.
- Verdict: REWORD.
  New line: "Listen to Arbeau's pavane Belle qui tiens ma vie. The tune starts right on the beat. Count each short note as one ta, then write the rhythm of the tune's first six notes in Kodály syllables"

## 6. Galliard (Gervaise, Gaillarde de la guerre)
- Source: IMSLP #168063, Danceries, Livre 3 (1556), no. 8 "Gaillarde [de la guerre]", ed. Ulrich Alpers (Werner Icking Music Collection, CC BY-NC-SA), https://imslp.org/wiki/Danceries,_Livre_3_(Gervaise,_Claude). The first edition partbooks (1556) are on the same page (#168105, #281984, #422638); I read the Alpers score, which shows the original clefs and values in its incipit.
- Seen: metre 3/2; no upbeat.
- Superius (top line), bars 1–2: minim minim minim | semibreve minim. Five notes over six beats, exactly the "five steps over six beats" the data describes.
- Problem with the draft line: "Tap the beat" is good, but writing in note values depends on the edition (a halved-value edition gives crotchets). The recording is a pavane followed by its galliard, so the student also needs telling which half to use.
- Answer key (short note = ta): ta ta ta tum ta. (In Alpers's original values: tum tum tum tuuum tum.) All in the set.
- Recording: K3lAc5vjlFk, "Gervaise ... Pavane et Gaillarde de la Guerre (1556)", MusicaMagnaMusica. Galliard is the second half. Players may ornament the top line; the five-note opening is still clear.
- Verdict: REWORD.
  New line: "Listen to the Gaillarde de la guerre by Gervaise, the quick dance that follows the pavane. Tap the beat, count each short note as one ta, and write the rhythm of the first five notes of the top line in Kodály syllables"

## 7. Minuet (Mozart, Eine kleine Nachtmusik, K. 525: Menuetto)
- Source: IMSLP #01776, Mozart_EineKleineNachtmusik_Score.pdf (Breitkopf & Härtel, Mozarts Werke reprint), https://imslp.org/wiki/Eine_kleine_Nachtmusik,_K.525_(Mozart,_Wolfgang_Amadeus), Menuetto p. 9 of the PDF.
- Seen: metre 3/4; Allegretto; the Menuetto STARTS WITH A ONE-CROTCHET UPBEAT (D) in both violins.
- Violin 1, bars 1–2: crotchet crotchet crotchet | minim crotchet.
- Answer key: ta ta ta tum ta. All in the set.
- Problem with the draft line: it doesn't mention the upbeat, so students won't know whether to include the first D.
- Data flag (not in the line): the dance row's upbeat field says "Usually on the downbeat (some phrases, such as the trio of K. 525, start with an upbeat)". The Menuetto of K. 525 itself starts with a crotchet upbeat, so the example cuts against the row. Suggest: "Often on the downbeat, but many start with a one-beat upbeat, as the Menuetto of K. 525 does."
- Recording: 8OD1EhvaXMI, "[NYCP] Mozart - Eine kleine Nachtmusik K. 525", New York Classical Players (whole work; Menuetto is movement 3). Loud, plain and clear.
- Verdict: REWORD.
  New line: "Listen to the Menuetto from Mozart's Eine kleine Nachtmusik. The tune starts with a one-note upbeat. Leave it out and write the next two bars in Kodály syllables"

## 8. Passepied (Bach, Orchestral Suite No. 1, BWV 1066: Passepied I)
- Source: IMSLP #01466, BWV1066.pdf (Bach-Gesellschaft Ausgabe, vol. 31.1, p. 21), https://imslp.org/wiki/Orchestral_Suite_No.1_in_C_major,_BWV_1066_(Bach,_Johann_Sebastian)
- Seen: metre 3/4; upbeat = one crotchet (G), matching the data row.
- Top line (oboe 1 / violin 1 in unison), bar 1: crotchet, then four quavers.
- Answer key: ta ti-ti ti-ti. All in the set.
- Recording: none linked in the Garden (BWV 1066 is not in the overture lantern's media). In any orchestral recording the tune is in oboes and violins together, plain and quick but clear.
- Verdict: PASS for the line, conditional on a recording being linked (otherwise HOLD).

## 9. Chaconne (Bach, Partita No. 2, BWV 1004: Chaconne)
- Source: IMSLP #582647, "Six Violin Sonatas & Partitas" (Bach-Gesellschaft Ausgabe, ed. Alfred Dörffel), https://imslp.org/wiki/6_Violin_Sonatas_and_Partitas,_BWV_1001-1006_(Bach,_Johann_Sebastian), Chaconne at printed p. 32 (PDF p. 31).
- Seen: metre 3/4; starts on BEAT 2 (a two-beat upbeat: chord as dotted crotchet, then a quaver), matching the data row.
- Top notes: upbeat = dotted crotchet, quaver | bar 1 = crotchet, dotted crotchet, quaver | bar 2 = crotchet, dotted crotchet, quaver.
- Problem with the draft line: "the first two bars" doesn't say whether the two-beat lead-in counts, and "one chord at a time" is confusing because the notes inside each chord have different lengths (e.g. bar 1's lower C sharp is a minim under the top line's dotted crotchet). The top notes give a clean answer.
- Answer key (top notes, bars 1–2): ta ta-a ti ta ta-a ti. Needs ta-a (dotted crotchet), now settled. All in the set. (Lead-in if included: ta-a ti.)
- Recording: 44Wz92zQe04, "Bach - Violin Partita no. 2 in D minor BWV 1004 - Sato | Netherlands Bach Society" (whole partita; Chaconne is the last movement). Chords are spread across the strings, which blurs the exact start of each beat a little, but the long-short top line (the sarabande weight on beat 2) is clear.
- Drafter's "poor fit" flag (no separate ground on solo violin): true of the dance concept, but it doesn't stop this challenge, which only asks for the top-line rhythm.
- Verdict: REWORD.
  New line: "Listen to the start of the Chaconne from Bach's Partita No. 2 for solo violin. It begins on the second beat. Leave out those first two beats, then write the rhythm of the top notes in the next two bars in Kodály syllables"

## 10. Loure (Bach, Partita No. 3, BWV 1006: Loure)
- Source: same BGA file (#582647), Loure at printed p. 52 (PDF p. 51).
- Seen: metre 6/4; upbeat = ONE QUAVER (G sharp). Data row "Short upbeat (not fixed)" fits.
- Top line, bar 1: dotted crotchet, quaver, crotchet (with trill), crotchet, crotchet, crotchet (top of a two-note chord). 1½ + ½ + 4 = 6 crotchet beats.
- Answer key: ta-a ti ta ta ta ta. Needs ta-a (settled). All in the set. Note for marking: the trill on beat 3 is an ornament on one crotchet, not extra notes.
- Recording: none linked in the Garden (BWV 1006 is not in the suite lantern's media). Slow and clear in any recording, but trills and spread chords make it a harder listen.
- Verdict: PASS for the line, conditional on a recording being linked (otherwise HOLD).

## 11. Passacaglia (Bach, Passacaglia in C minor, BWV 582)
- Source: IMSLP #01337, BWV0582.pdf (Bach-Gesellschaft Ausgabe, vol. 15, ed. Wilhelm Rust, p. 289), https://imslp.org/wiki/Passacaglia_in_C_minor,_BWV_582_(Bach,_Johann_Sebastian)
- Seen: metre 3/4; the pedal theme enters alone with a ONE-CROTCHET UPBEAT (C on beat 3), then: minim crotchet | minim crotchet | minim crotchet | minim crotchet | minim crotchet | minim crotchet | dotted minim | (C to start again). Manuals rest for the whole first statement.
- First four notes (C, G, E flat, F): crotchet, minim, crotchet, minim.
- Answer key: ta tum ta tum. All in the set.
- Drafter's flag "needs ta-a (dotted crotchet)": not so. There is no dotted crotchet in the theme; the only dotted value is the dotted minim near the end (tuum). The drafter's "begins on beat 3" is right.
- Recording: none linked in the Garden (BWV 582 is only named in a minaret note, not in the groundbass media). In any organ recording the pedal theme alone at the start is slow, low and unmistakable.
- Verdict: PASS for the line, conditional on a recording being linked (otherwise HOLD).

## 12. Polka (Johann Strauss II, Tritsch-Tratsch-Polka, Op. 214)
- Source: IMSLP #253257, first edition for piano (Vienna: Carl Haslinger, plate C.H. 12226, issued late 1858), https://imslp.org/wiki/Tritsch-Tratsch-Polka,_Op.214_(Strauss_Jr.,_Johann), p. 3. No orchestral full score is on IMSLP (only incomplete Kalmus parts, #690488), so the piano first edition is the best real score available; the orchestral version could differ in figuration.
- Seen: metre 2/4; short introduction ("Eingang"), then "POLKA". The main tune has a ONE-QUAVER UPBEAT (E, marked p).
- Main tune, bars 1–2 (right hand): [grace note] quaver, quaver rest, quaver rest, quaver | [grace note] quaver, quaver rest, quaver rest, quaver chord. Bar 3: four even quaver chords.
- Problem with the draft line: the first two bars are half silence (two quaver rests in each bar). Justin's syllable set has no rest syllable, so the answer can't be written in the set. That gap-filled "chatter" is the point of the tune, but the challenge can't ask for it without a rest sign.
- Recording: none linked in the Garden (operetta lantern has the Fledermaus overture, not this polka).
- Options: (a) SWAP to bar 3 (four even quavers: ti-ti ti-ti), workable but very easy; (b) keep bars 1–2 if Justin adds a rest sign to the syllable key (answer would be: ti [rest] [rest] ti | ti [rest] [rest] ti).
- Verdict: SWAP (to bar 3), and a recording is still needed.
  New line: "Listen to the Tritsch-Tratsch-Polka by Johann Strauss II. The main tune chatters, with short notes and gaps. Find the bar where four short notes run on without a gap, and write it in Kodály syllables"
  Answer key: ti-ti ti-ti.

## 13. Galop (Offenbach, Orphée aux enfers: Galop infernal)
- Source: IMSLP #26815, "Can-can, Galop infernal (Act II, No. 15b)", extract from the vocal score (Berlin: Bote & Bock, plate 10779, c.1880; German/French), pp. 122–123, https://imslp.org/wiki/Orph%C3%A9e_aux_enfers_(Offenbach,_Jacques)
- Seen: metre 2/4; "Galop", Allegretto moderato (in this edition); the can-can tune starts on the downbeat (no upbeat), matching the data.
- Tune, bars 1–4: four quavers | four quavers (grace note before the first) | four quavers | two quavers, crotchet.
- Answer key (bars 1–2, as asked): ti-ti ti-ti ti-ti ti-ti. All in the set. (Bars 1–4 if Justin wants more: ti-ti ti-ti ti-ti ti-ti ti-ti ti-ti ti-ti ta.)
- Recording: zWytgJy-u8w, "Offenbach - Infernal Galop from Orpheus in the Underworld (Orchestre de Paris)", EuroArtsChannel. The tune is famous and loud; grace notes are ornaments and don't count.
- Verdict: PASS as drafted. Optional upgrade to four bars so the answer isn't only quavers: "Listen to the Galop infernal from Offenbach's Orphée aux enfers. Write the first four bars of the famous can-can tune in Kodály syllables"

## 14. Tango (Weill, Die Dreigroschenoper: "Tango-Ballade")
- Source looked for: IMSLP https://imslp.org/wiki/Die_Dreigroschenoper_(Weill,_Kurt) lists a full score (Universal Edition 1928, #891380) and vocal scores (#891383, #921208), but they are marked "Public Domain - Non-PD Canada, Non-PD EU" and are served only from Petrucci Music Library US, which first asks the visitor to accept its terms. I did not accept terms on Justin's behalf, so I saw no notation. Note also that Brecht's words (he died 1956) are still in copyright in Australia until the end of 2026, and in the EU until the end of 2026.
- Recording: the Garden has NO recording of the Tango-Ballade. zeitoper has only "Die Moritat von Mackie Messer" (X7eO7MKEZAY, Lotte Lenya).
- Drafter's flags confirmed: recording missing; German text.
- Verdict: HOLD (UNCHECKED). Recommend SWAP of the example rather than the passage: a public-domain tango with an IMSLP score and a recording added to a lantern. Candidates for Justin, NOT checked here: Ángel Villoldo, "El choclo" (1903); Isaac Albéniz, España Op. 165 No. 2 "Tango" (1890).

## 15. Jota (Falla, The Three-Cornered Hat: Final Dance)
- Source: IMSLP #579573, El sombrero de tres picos, Suite No. 2, full score (London: J. & W. Chester, 1925, plate J.W.C. 43; Public Domain), https://imslp.org/wiki/El_sombrero_de_tres_picos,_Suite_No.2_(Falla,_Manuel_de), "III. Danse finale" from printed p. 37.
- Metre conflict RESOLVED from the score: Falla writes a double time signature, 3/4 = 6/8, at the start of the Danse finale (Poco mosso, crotchet = 182), so bars can be heard in three crotchets or two dotted crotchets. A later section is marked "Allegro ritmico, molto moderato e pesante (dotted crotchet = 52)". Nothing is in 3/8. Data row metre "3/4 or 3/8" is fine for the jota in general, but for this example the honest line is "3/4 and 6/8 together".
- Problem with the draft line: "when the main tune gets going" doesn't point to one place. The opening is layered accompaniment; the tunes that follow are full of grace notes and triplets (the fig. 1 tune in flutes/piccolo has triplet groups), which are outside the syllable set. And the Garden's recording is the complete ballet, so the Final Dance is somewhere near the end with no time given.
- Better passage (seen): the very first bar of the Danse finale, cellos and double basses, forte: three groups of two semiquavers + a quaver.
- Answer key: tika ti tika ti tika ti. All in the set.
- Recording: 78cfToEWqvs, "Falla: The Three Cornered Hat, Frühbeck de Burgos & The Phil (1963)", Deucalion Project (complete ballet). I could not check by ear that the ballet version opens the Final Dance exactly as the suite does, or give a time; Justin should add the start time to the line or the media note.
- Verdict: SWAP (passage).
  New line: "Listen to the start of the Final Dance from Falla's The Three-Cornered Hat, near the end of the ballet. Write the rhythm the low strings play in the very first bar in Kodály syllables"

## 16. Seguidilla (Bizet, Carmen: Seguidilla "Près des remparts de Séville")
- Sources tried:
  - IMSLP #108884, Choudens first-edition vocal score (1875, 351 pp, 21 MB), https://imslp.org/wiki/Carmen_(Bizet,_Georges): too large for the PDF viewer route ("This file is too large to preview"). Not seen.
  - IMSLP #812362 (Act I, 80 MB) and #224595 (22.9 MB): same size problem. Not seen.
  - IMSLP #322690, "Draußen am Wall von Sevilla", Schott (Mainz), arranged by Wilhelm Lutz, GERMAN text only: seen. 3/8, Allegretto (quaver = 160). The German first line runs ti ti ti | ti ti ti | tika tika tika | ta (+ quaver rest), and triplets appear in the next line. Because the German words have a different number of syllables, this does NOT give the rhythm of the French line "Près des remparts de Séville", which the draft asks for.
- Recording: the Garden has NO Seguidilla recording. verismo's Carmen video (UT13PyHldt4) is the Met's Habanera only (Elīna Garanča).
- Also note: the German edition shows triplets in the vocal line soon after the opening, so the French line may hold values outside the syllable set. Unconfirmed.
- Verdict: HOLD (UNCHECKED for the French line). To unblock: read Act I No. 10 in the Choudens vocal score (#108884) from a downloaded copy, and add a Seguidilla recording to the verismo lantern.

---

## Other findings for Justin
- 17, not 16: the dances list has 17 rows with an empty rhythm. Bolero (Ravel, "Boléro", no lantern) has no challenge line. It needs either a line or a rhythm.
- Seven of the 16 example works have no linked recording in the Garden (Bourrée, Passepied, Loure, Passacaglia, Polka, Tango, Seguidilla). "Hear it in" opens a lantern that doesn't contain the music.
- Minuet data row: the upbeat field implies K. 525 starts on the downbeat apart from the trio. The Menuetto itself has a crotchet upbeat.
- Jota data row: for this example the score's metre is 3/4 = 6/8 (double signature), not 3/8.
- Edition dependence (Pavane, Galliard): Renaissance editions often halve note values, so rhythm answers written in note values depend on the edition. The rewordings fix this by naming the short note as ta.

## Final table
(Each line is followed on the page by "and e-mail it to shmungfroi@gmail.com". "Rec?" = a linked recording exists in the Garden.)

| Dance | Verdict | Final line (as it would appear) | Answer key (Justin only) | Source |
|---|---|---|---|---|
| Pavane | REWORD | Listen to Arbeau's pavane Belle qui tiens ma vie. The tune starts right on the beat. Count each short note as one ta, then write the rhythm of the tune's first six notes in Kodály syllables | tum ta ta ta ta tum | IMSLP #843446, Expert, Répertoire populaire de la musique de la Renaissance (Arbeau 1589), p. 1 |
| Galliard | REWORD | Listen to the Gaillarde de la guerre by Gervaise, the quick dance that follows the pavane. Tap the beat, count each short note as one ta, and write the rhythm of the first five notes of the top line in Kodály syllables | ta ta ta tum ta | IMSLP #168063, Danceries Livre 3 (1556) no. 8, ed. Alpers (WIMA) |
| Allemande | PASS | Listen to the Allemande from Bach's Cello Suite No. 1. Skip the short upbeat and write the first full bar in Kodály syllables | ta tika tika tika tika tika tika | IMSLP #01298, BGA vol. 27.1, p. 60 |
| Courante | PASS | Listen to the Courante from Bach's Cello Suite No. 1. Leave out the upbeat and write the first full bar in Kodály syllables | ti-ti ti tika tika tika | IMSLP #01298, BGA p. 61 (upbeat = 1 quaver) |
| Gigue | PASS | Listen to the start of the Gigue from Bach's Cello Suite No. 1. Leave out the upbeat and write the first full bar in Kodály syllables | ti ti ti ti ti ti | IMSLP #01298, BGA p. 63 |
| Minuet | REWORD | Listen to the Menuetto from Mozart's Eine kleine Nachtmusik. The tune starts with a one-note upbeat. Leave it out and write the next two bars in Kodály syllables | ta ta ta tum ta | IMSLP #01776, Breitkopf (Mozarts Werke), Menuetto |
| Bourrée | PASS (no rec.) | Listen to Bourrée I from Bach's Cello Suite No. 3. Leave out the upbeat and write the first full bar in Kodály syllables | ta ti-ti ta ta | IMSLP #01300, BGA vol. 27.1, p. 72 |
| Passepied | PASS (no rec.) | Listen to Passepied I from Bach's Orchestral Suite No. 1. Leave out the upbeat and write the first full bar of the tune in Kodály syllables | ta ti-ti ti-ti | IMSLP #01466, BGA vol. 31.1, p. 21 |
| Loure | PASS (no rec.) | Listen to the Loure from Bach's Partita No. 3 for solo violin. Leave out the upbeat and write the first full bar of the top line in Kodály syllables | ta-a ti ta ta ta ta | IMSLP #582647, BGA (Dörffel), p. 52 |
| Chaconne | REWORD | Listen to the start of the Chaconne from Bach's Partita No. 2 for solo violin. It begins on the second beat. Leave out those first two beats, then write the rhythm of the top notes in the next two bars in Kodály syllables | ta ta-a ti ta ta-a ti | IMSLP #582647, BGA (Dörffel), p. 32 |
| Passacaglia | PASS (no rec.) | Listen to the pedals alone at the start of Bach's Passacaglia in C minor. Write the rhythm of the first four notes of the bass theme in Kodály syllables | ta tum ta tum | IMSLP #01337, BGA vol. 15 (Rust), p. 289 |
| Polka | SWAP (passage; no rec.) | Listen to the Tritsch-Tratsch-Polka by Johann Strauss II. The main tune chatters, with short notes and gaps. Find the bar where four short notes run on without a gap, and write it in Kodály syllables | ti-ti ti-ti | IMSLP #253257, Haslinger first ed. (piano, 1858), p. 3 |
| Galop | PASS | Listen to the Galop infernal from Offenbach's Orphée aux enfers. Write the first two bars of the famous can-can tune in Kodály syllables | ti-ti ti-ti ti-ti ti-ti | IMSLP #26815, Bote & Bock vocal score, pp. 122–123 |
| Tango | HOLD | (no line until the example is swapped or a score is read; current draft line unchanged) | UNCHECKED | IMSLP Weill scores served only via PML-US behind a terms page; not accepted; no Garden recording |
| Jota | SWAP (passage) | Listen to the start of the Final Dance from Falla's The Three-Cornered Hat, near the end of the ballet. Write the rhythm the low strings play in the very first bar in Kodály syllables | tika ti tika ti tika ti | IMSLP #579573, Chester 1925 full score, Suite No. 2, "Danse finale", p. 37 (metre 3/4 = 6/8) |
| Seguidilla | HOLD | (draft line unchanged until the French line is read) | UNCHECKED | Choudens vocal score #108884 too large to view; only a German arrangement (#322690) seen; no Garden recording |

Counts: PASS 8 (4 of them need a recording linked first), REWORD 4, SWAP 2, HOLD 2.
