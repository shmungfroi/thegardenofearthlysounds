"""Build of 6 Dec 2026, DATA batch (Justin, 6 Dec 11:06: "All rec"; spec: dev/tests/reports/spec-build-2026-12-06/DECISIONS.md).

C-1 fugue BWV 578 title, date, note, REACH example. C-2 Messiah: Royal Melbourne Philharmonic (browser check 12:10).
C-3 Marini provenance. C-4 Iberia provenance and third title. C-5 Takemitsu and Dutilleux purpose notes (no move).
C-6 excerpt notes (Kurtag, Partch, Spohr, Scelsi, Chen Yi). C-7 Sundanese musicians, 1889. C-8 impressionism 1898.
C-10 Know It Cold notes. L-1 atsistage#6 dead link removed, source in the note. L-3 Edwards orchestral score.
L-4 five store-page notes. L-5 Liza Lim's own SoundCloud. S-4 IMSLP scores (the high-confidence rows of link-fixes.md
Part B). S-5 Viadana, Castello partbooks; Aleotti score and composer wording. S-6 Toch score link removed.
R-1 52 recordings (high and medium, less the three hand-check rows). P-1 "Baroque pitch". T-5 "supernature".
D-1 challenge lines for 14 dances; Minuet upbeat. D-2 seven dance example works (coordinator, 6 Dec, "All rec").
Facts the drafts could not verify (first names, Partch "instruments alone", Spohr "three tracks", "eight-bar") are left out.
Targeted string edits; every old string is asserted before it is replaced; idempotent.
"""
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
P = R / 'gx_data.js'; s = P.read_text(encoding='utf-8')
J = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
MARK = '/* build_2026_12_06_data:applied 6 Dec 2026 */'
EDITS = [0]

def doc():
    return json.JSONDecoder().raw_decode(s[s.index('{"DATA"'):])[0]

def rep(old, new, span=None):
    global s
    a, b = span if span else (0, len(s))
    assert s.count(old, a, b) == 1, ('not unique / missing', old[:120], s.count(old, a, b))
    i = s.index(old, a, b); s = s[:i] + new + s[i + len(old):]; EDITS[0] += 1

def obj_span(start, expect):
    """span of the JSON value starting at s[start], checked against the parsed value"""
    v, end = json.JSONDecoder().raw_decode(s, start)
    assert v == expect, ('span check failed', s[start:start + 80])
    return start, end

def node_span(nid):
    o = doc(); node = next(n for n in o['DATA']['nodes'] if n['id'] == nid)
    a = s.index('"nodes":['); i = s.index('{"id":' + J(nid) + ',', a)
    return obj_span(i, node)

def full_span(nid):
    o = doc(); a = s.index('"full":{', s.index('"ATLAS":{')); i = s.index(J(nid) + ':{', a) + len(J(nid)) + 1
    return obj_span(i, o['ATLAS']['full'][nid])

def work(nid, i, old, new):
    o = doc(); node = next(n for n in o['DATA']['nodes'] if n['id'] == nid)
    assert node['works'][i] == old, (nid, i, node['works'][i])
    rep(J(old), J(new), node_span(nid))

def media(nid, rows):
    """rows: {index: (old_row_or_None, new_row)}; missing indices below a new row are filled with [] (renders as no row)"""
    global s
    o = doc(); f = o['ATLAS']['full'][nid]; a, b = full_span(nid)
    k = s.index('"media":[', a, b) + len('"media":')
    m0 = f.get('media', []); ma, mb = obj_span(k, m0)
    m = [list(r) for r in m0]
    for i, (old, new) in sorted(rows.items()):
        cur = m[i] if i < len(m) else None
        assert cur == old, ('media row differs', nid, i, cur)
        while len(m) < i: m.append([])
        if i < len(m): m[i] = new
        else: m.append(new)
    s = s[:ma] + J(m) + s[mb:]; EDITS[0] += 1

def add_works(nid, items):
    """append works (title, composer, date, core) and their media rows at the end, so no index moves"""
    global s
    o = doc(); node = next(n for n in o['DATA']['nodes'] if n['id'] == nid)
    nw = len(node['works']); assert len(o['ATLAS']['full'][nid].get('media', [])) == nw, ('media length differs', nid)
    for w, _ in items: assert all(x[0] != w[0] for x in node['works']), ('already there', w)
    a, b = node_span(nid); k = s.index('"works":[', a, b) + len('"works":'); wa, wb = obj_span(k, node['works'])
    s = s[:wa] + J(node['works'] + [w for w, _ in items]) + s[wb:]; EDITS[0] += 1
    media(nid, {nw + j: (None, r) for j, (_, r) in enumerate(items)})

YT = 'https://www.youtube.com/watch?v='

if MARK in s:
    print('build_2026_12_06_data.py: already patched')
else:
    # ---------- C-1 fugue works[4] ----------
    work('fugue', 4, ["Little Fugue in G minor, BWV 578 (and WTC I, BWV 846)", "J. S. Bach", "c.1707", True],
                     ["Fugue in G minor, BWV 578, ‘Little’", "J. S. Bach", "c.1703–07", True])
    media('fugue', {4: ([YT + 'vITIeoxcfdM', 'https://imslp.org/wiki/Fugue_in_G_minor,_BWV_578_(Bach,_Johann_Sebastian)', ''],
                        [YT + 'vITIeoxcfdM', 'https://imslp.org/wiki/Fugue_in_G_minor,_BWV_578_(Bach,_Johann_Sebastian)', 'Schouten (organ), Netherlands Bach Society.'])})
    rep(J({"minaret": "g-organ", "example": ["Little Fugue in G minor, BWV 578", "J. S. Bach", "c.1707"]})[:-1],
        J({"minaret": "g-organ", "example": ["Fugue in G minor, BWV 578, ‘Little’", "J. S. Bach", "c.1703–07"]})[:-1])

    # ---------- C-2 Messiah (browser check: AAM/VOCES8 abridged, so the Royal Melbourne Philharmonic) ----------
    media('oratorio', {5: ([YT + 'i3FXcznStUI', 'https://imslp.org/wiki/Messiah,_HWV_56_(Handel,_George_Frideric)', ''],
                           [YT + 'UJgdmDQAhRQ', 'https://imslp.org/wiki/Messiah,_HWV_56_(Handel,_George_Frideric)',
                            'Complete performance by the Royal Melbourne Philharmonic, conducted by Andrew Wailes (Melbourne Town Hall, December 2021), from the ensemble’s own channel. The “Hallelujah” chorus ends Part 2.'])})

    # ---------- C-3 Marini ----------
    media('triosonata', {1: ([YT + 'PHsxWDwb0iU', 'https://imslp.org/wiki/Trio_Sonata_sopra_la_Monica,_Op.8_No.45_(Marini,_Biagio)', ''],
                             [YT + 'PHsxWDwb0iU', 'https://imslp.org/wiki/Trio_Sonata_sopra_la_Monica,_Op.8_No.45_(Marini,_Biagio)',
                              'Musica Antiqua Köln. A private upload of a commercial recording, not from the label’s own channel.'])})

    # ---------- C-4 Iberia ----------
    IB = [YT + 'Dum-7XZaxNI', 'https://imslp.org/wiki/Iberia_(Alb%C3%A9niz,_Isaac)']
    media('nationaldance', {8: (IB + ['Three Spanish pictures for piano: Evocación, El Puerto and Corpus Christi en Sevilla. Claudio Arrau (piano).'],
                                IB + ['Three Spanish pictures for piano: Evocación, El Puerto and Fête-Dieu à Séville (El Corpus en Sevilla). Claudio Arrau (piano), recorded in New York in 1947 for Columbia. This is a collector’s upload, not the label’s; the label’s own upload of Evocación is on the ‘Claudio Arrau – Topic’ channel.'])})

    # ---------- C-5 Takemitsu and Dutilleux stay, purpose explicit ----------
    media('pwsym', {
        7: ([YT + '-1tOQgVpjYI', '', 'A slow, elegiac single-movement work for string orchestra, written after the death of the film composer Fumio Hayasaka. Saito Kinen Orchestra. Score in copyright.'],
            [YT + '-1tOQgVpjYI', '', 'Not a symphony: one slow movement of about eight minutes for strings alone. It is here to show that after 1945 a composer’s serious orchestral statement no longer had to be a symphony. Written after the death of the film composer Fumio Hayasaka; Stravinsky heard it in Tokyo in 1959 and praised it, and it carried Takemitsu’s name beyond Japan. Saito Kinen Orchestra. Score in copyright.']),
        8: ([YT + 'WJfX0c6WB6M', '', 'Five linked pieces played without a break: the first four spotlight woodwind, strings, brass and percussion in turn, and the last brings the whole orchestra together. Alan Gilbert, NDR Elbphilharmonie Orchester, ARD Klassik. Score in copyright (Heugel/Leduc).'],
            [YT + 'WJfX0c6WB6M', '', 'Not a symphony. It is here to show what many composers wrote in the symphony’s place after 1945: a large orchestral work in linked sections. Five pieces played without a break: the first four spotlight woodwind, strings, brass and percussion in turn, and the last brings the whole orchestra together. Alan Gilbert, NDR Elbphilharmonie Orchester, ARD Klassik. Score in copyright (Heugel/Leduc).'])})

    # ---------- C-6 excerpt notes ----------
    media('voicenew', {7: ([YT + 'Ez_ncDW4TNY', '', 'A cycle of tiny settings of words from Kafka’s diaries, notebooks and letters, for soprano and violin; the recording is one fragment. Anna Prohaska (soprano). Score in copyright (Editio Musica Budapest).'],
                           [YT + 'Ez_ncDW4TNY', '', 'A cycle of tiny settings of words from Kafka’s diaries, notebooks and letters, for soprano and violin. The recording is one fragment, the last of Part I, under a minute and a half long. Anna Prohaska (soprano), Isabelle Faust (violin). Score in copyright (Editio Musica Budapest).'])})
    media('ultramodern', {7: ([YT + 'ZUlbIt-4G9U', '', 'Ritual music theatre for instruments Partch built himself, tuned to his 43-note scale. Ensemble Musikfabrik. Score in copyright.'],
                              [YT + 'ZUlbIt-4G9U', '', 'Ritual music theatre for instruments Partch built himself, tuned to his 43-note scale. The recording is the Exordium, the opening section, only. Ensemble Musikfabrik. Score in copyright.'])})
    media('soundmass', {7: ([YT + 'c2VhYJklI2o', '', 'Each piece circles a single pitch; the music lives in shifts of colour, microtones and dynamics. The recording is the first piece. ORF Vienna Radio Symphony Orchestra. Score in copyright.'],
                            [YT + 'c2VhYJklI2o', '', 'Each of the four pieces circles a single pitch; the music lives in shifts of colour, microtones and dynamics. The recording is the first of the four. ORF Vienna Radio Symphony Orchestra. Score in copyright.'])})
    SP = [YT + '4LAGKEBdcE4', 'https://imslp.org/wiki/Violin_Concerto_No.8,_Op.47_(Spohr,_Louis)']
    media('virtuosoconc', {7: (SP + ['A violin concerto laid out like an operatic scene, with the violin singing recitative. The recording is the opening section. Hilary Hahn (violin).'],
                               SP + ['A violin concerto laid out like an operatic scene. The recording is the opening, where the violin ‘sings’ a recitative like an opera soloist. The brilliant display comes later in the concerto. Hilary Hahn (violin).'])})
    media('concertonow', {17: ([YT + 'bwqwjK_eyl0', '', 'A violin concerto in three movements on Chinese regional dances; the recording is the second. Cho-Liang Lin (violin), Singapore Symphony Orchestra, Lan Shui (BIS). Score in copyright (Theodore Presser).'],
                               [YT + 'bwqwjK_eyl0', '', 'A violin concerto in three movements, each on a Chinese regional dance. The recording is the second movement, YangKo. Cho-Liang Lin (violin), Singapore Symphony Orchestra, Lan Shui (BIS). Score in copyright (Theodore Presser).'])})

    # ---------- C-7 the 1889 gamelan ----------
    rep('imitates the Javanese gamelan he heard at the Paris Exposition of 1889',
        'imitates the gamelan he heard at the Paris Exposition universelle of 1889, played by Sundanese musicians from West Java')
    rep(J('Debussy’s ‘Pagodes’ (1903) borrowed from the Javanese gamelan he heard in Paris in 1889, a one-sided meeting of traditions that later collaborations try to make equal.'),
        J('Debussy’s ‘Pagodes’ (1903) borrowed from the gamelan music he heard at the 1889 Exposition universelle in Paris, played by Sundanese musicians from West Java, a one-sided meeting of traditions that later collaborations try to make equal.'))

    # ---------- C-8 impressionism 1894 -> 1898 ----------
    sp = node_span('impressionism'); rep('"y":1894,"d":"1894"', '"y":1898,"d":"c.1898"', sp)

    # ---------- C-10 Know It Cold notes (unverified first names and the "eight-bar" clause left out) ----------
    media('groundbass', {6: ([YT + '1F458aC_FUM', 'https://imslp.org/wiki/Arie,_Op.8_(Strozzi,_Barbara)', 'Lament over a descending ground. Ensemble Artaserse, France Musique.'],
                             [YT + '1F458aC_FUM', 'https://imslp.org/wiki/Arie,_Op.8_(Strozzi,_Barbara)', 'A lament over a descending ground bass. Scheen (soprano), Ensemble Artaserse; France Musique. Score: the whole Op. 8 collection.'])})
    BR = [YT + 'LHjbRMIIhuM', 'https://imslp.org/wiki/Brandenburg_Concerto_No.5,_BWV_1050_(Bach,_Johann_Sebastian)']
    media('concertogrosso', {6: (BR + ['Movement I ends with the long harpsichord cadenza. Netherlands Bach Society.'],
                                 BR + ['The first movement has a long solo cadenza for the harpsichord. Sato and the Netherlands Bach Society.'])})
    DG = [YT + 'vyTEddU8E68', 'https://imslp.org/wiki/Don_Giovanni,_K.527_(Mozart,_Wolfgang_Amadeus)']
    media('buffa', {7: (DG + ['Leporello’s Catalogue aria. Score: No. 4 in Act 1.'],
                        DG + ['Leporello’s Catalogue aria: the servant lists his master’s conquests, country by country. Conducted by Teodor Currentzis (official audio). Score: the whole opera; this is No. 4 in Act 1.'])})
    HQ = [YT + 'QkUW2Rny160', 'https://imslp.org/wiki/String_Quartets,_Op.76_(Haydn,_Joseph)']
    media('quartet', {6: (HQ + ['Recording is the second movement. Score: the whole Op. 76 set; No. 3 is the Emperor.'],
                          HQ + ['Recording is the second movement, variations on Haydn’s own hymn for the Emperor, played by the Amadeus Quartet. Score: the whole Op. 76 set; No. 3 is the Emperor.'])})
    ER = [YT + 'lTjXk-cPkrY', 'https://imslp.org/wiki/Erlk%C3%B6nig,_D.328_(Schubert,_Franz)']
    media('lied', {7: (ER + ['Matthias Goerne and Andreas Haefliger.'],
                       ER + ['Matthias Goerne (baritone) and Andreas Haefliger (piano). Compare Corona Schröter’s 1782 setting of the same poem on this card.'])})
    BS = [YT + '0WoYVCOWF_8', 'https://imslp.org/wiki/Symphony_No.4,_Op.98_(Brahms,_Johannes)']
    media('romsym', {7: (BS + ['The finale is a passacaglia. Recording is the finale only; score is the whole symphony.'],
                         BS + ['The finale is a passacaglia: variations over a repeating theme. Recording is the finale only, conducted by Bernard Haitink (official audio; the orchestra is not named in the video title). Score is the whole symphony.'])})
    VN = [YT + 'dNER5JVCTPw', 'https://imslp.org/wiki/Verkl%C3%A4rte_Nacht,_Op.4_(Schoenberg,_Arnold)']
    media('romquartet', {7: (VN + ['The original version for string sextet.'],
                             VN + ['Not a quartet: a string sextet in one movement that follows a poem by Richard Dehmel. It is here as the far edge of Romantic chamber music for strings, written in 1899 with harmony stretched as far as a key will hold. The original version for six players, from the Musethica Festival Berlin 2019.'])})

    # ---------- L-1 atsistage#6: the NFSA page is 404, so the dead link goes and the note gives the source ----------
    media('atsistage', {6: (['https://aso.gov.au/titles/music/we-have-survived/clip1/', '', 'The 1981 recording from the soundtrack of the film Wrong Side of the Road (4 minutes 43 seconds), presented by the National Film and Sound Archive with the rights holders’ permission and curator’s notes by Brenda Gifford. The band’s video for the 1982 album From My Eyes is at https://www.youtube.com/watch?v=ZVI2CxvqtII (fan channel).'],
                            ['', '', 'The 1981 recording, from the soundtrack of the film Wrong Side of the Road, is held by the National Film and Sound Archive; no public link is available at present.'])})

    # ---------- L-3 Edwards: the orchestral version's score ----------
    media('concertonow', {3: ([YT + 'a3upa2hEr1E', 'https://www.australianmusiccentre.com.au/workversion/edwards-ross-concerto-for-oboe-and-orchestra/15473', 'First movement, ‘Wild Bird’, only.'],
                              [YT + 'a3upa2hEr1E', 'https://www.australianmusiccentre.com.au/workversion/edwards-ross-concerto-for-oboe-and-orchestra/15093', 'First movement, ‘Wild Bird’, only.'])})

    # ---------- L-4 five store pages relabelled ----------
    LA = ['https://www.prestomusic.com/r/Christophorus/CHR77373', 'https://imslp.org/wiki/Laudi_a_4_voci,_Libro_1_(Animuccia,_Giovanni)']
    media('lauda', {4: (LA + ['A Christmas lauda for four voices from Animuccia’s Il primo libro delle laudi (Rome, 1563), sung at Filippo Neri’s gatherings. The Listen link opens the album by Concerto Romano, which includes it.'],
                        LA + ['A Christmas lauda for four voices from Animuccia’s Il primo libro delle laudi (Rome, 1563), sung at Filippo Neri’s gatherings. Recording available to buy or stream from Presto Music (Concerto Romano, Sacred Music for the Poor, Christophorus CHR77373).'])})
    media('postromsong', {6: (['https://www.australianmusiccentre.com.au/product/profiles-from-china', '', 'Recording by Gerald English (voice) and Roland Peelman (piano), Tall Poppies, on the Australian Music Centre site (a short paid download).'],
                              ['https://www.australianmusiccentre.com.au/product/profiles-from-china', '', 'Recording available to buy from the Australian Music Centre (Gerald English, voice, and Roland Peelman, piano; Tall Poppies).'])})
    media('artjazz', {1: (['https://www.australianmusiccentre.com.au/product/passion-inspired-by-j-s-bach-s-passion-according-to-st-matthew', '', 'No YouTube found. Australian Music Centre page for the AAO’s CD; five AAO composers each reworked a movement of Bach’s St Matthew Passion.'],
                          ['https://www.australianmusiccentre.com.au/product/passion-inspired-by-j-s-bach-s-passion-according-to-st-matthew', '', 'Recording available to buy from the Australian Music Centre or iTunes (Australian Art Orchestra, Paul Grabowsky; a 59-minute CD; also on loan from the AMC library). Five AAO composers each reworked a movement of Bach’s St Matthew Passion.'])})
    SB = ['https://www.australianmusiccentre.com.au/product/silbury-air', 'https://www.australianmusiccentre.com.au/workversion/banks-don-sonata-da-camera/9701']
    media('serialism', {6: (SB + ['No YouTube recording found. The AMC lists this CD (out of print, available for loan) with the Sydney Alpha Ensemble conducted by David Stanhope. Composed 1961 for the Cheltenham Festival, in memory of Mátyás Seiber.'],
                            SB + ['Recording available from the Australian Music Centre (out of print; on loan from the AMC library): Sydney Alpha Ensemble, David Stanhope. Composed 1961 for the Cheltenham Festival, in memory of Mátyás Seiber.'])})
    NX = ['https://www.australianmusiccentre.com.au/product/nexus', 'https://www.australianmusiccentre.com.au/work/banks-don-nexus']
    media('thirdstream', {6: (NX + ['No YouTube found. The AMC lists this 2007 CD; its 1970s guide also links an audio sample of Nexus.'],
                              NX + ['Recording available to buy or borrow from the Australian Music Centre (ABC Jazz 4765923, 2007; Nexus is for symphony orchestra and jazz quintet). Its 1970s guide also links an audio sample of Nexus.'])})

    # ---------- L-5 Liza Lim's own SoundCloud (browser check 12:10) ----------
    media('ausmodern', {0: (['https://www.australianmusiccentre.com.au/product/garden-of-earthly-desire', 'https://www.australianmusiccentre.com.au/work/lim-liza-garden-of-earthly-desire', 'No YouTube recording found. This is the Australian Music Centre page for ELISION’s 1992 CD.'],
                            ['https://soundcloud.com/lizalimcomposer/garden-of-earthly-desire-1988', 'https://www.australianmusiccentre.com.au/work/lim-liza-garden-of-earthly-desire', 'ELISION Ensemble conducted by Sandro Gorli, from the composer’s own SoundCloud. The CD (1992) is on the Australian Music Centre site.'])})

    # ---------- S-4 IMSLP scores (high-confidence rows) ----------
    IM = 'https://imslp.org/wiki/'
    S4 = [('chorale', 0, 'Tabulatura_Nova,_SSWV_102-158_(Scheidt,_Samuel)'), ('tragedie', 0, 'Armide,_LWV_71_(Lully,_Jean-Baptiste)'),
          ('tragedie', 1, 'M%C3%A9d%C3%A9e,_H.491_(Charpentier,_Marc-Antoine)'), ('tragedie', 2, 'C%C3%A9phale_et_Procris,_EJG.24_(Jacquet_de_La_Guerre,_Elisabeth)'),
          ('tragedie', 3, 'Tancr%C3%A8de_(Campra,_Andr%C3%A9)'), ('intermezzo', 1, 'La_serva_padrona_(Pergolesi,_Giovanni_Battista)'),
          ('intermezzo', 3, 'Il_filosofo_di_campagna_(Galuppi,_Baldassare)'), ('masque', 5, 'King_Arthur,_Z.628_(Purcell,_Henry)'),
          ('canzona', 0, 'Libro_primo_de_canzoni_da_sonare_(Maschera,_Florentio)'), ('canzona', 3, 'Affetti_musicali,_Op.1_(Marini,_Biagio)'),
          ('kbsonata', 2, 'Harpsichord_Sonata_in_D_minor_(Seixas,_Carlos)'), ('verismo', 3, 'Andrea_Ch%C3%A9nier_(Giordano,_Umberto)'),
          ('tudor', 2, 'Spem_in_alium_nunquam_habui_(Tallis,_Thomas)'), ('tudor', 6, 'This_Is_the_Record_of_John_(Gibbons,_Orlando)'),
          ('parischanson', 0, 'Tant_que_vivray_(Sermisy,_Claudin_de)'), ('kbvariations', 4, '6_Variations_on_%27Mein_junges_Leben_hat_ein_End%27,_SwWV_324_(Sweelinck,_Jan_Pieterszoon)')]
    o = doc()
    for nid, i, page in S4:
        old = list(o['ATLAS']['full'][nid]['media'][i]); assert old[1] == '', (nid, i, old)
        media(nid, {i: (old, [old[0], IM + page, old[2]])})

    # ---------- S-5 partbooks; Aleotti ----------
    media('sacredconcerto', {0: ([YT + 'UpLGT8_lU7M', '', 'Recording is one concerto, O altitudo divitiarum.'],
                                 [YT + 'UpLGT8_lU7M', IM + 'Cento_concerti_ecclesiastici_(Viadana,_Lodovico_da)', 'Recording is one concerto, O altitudo divitiarum. Score: partbooks, not a full score.'])})
    media('canzona', {4: ([YT + 'Du3vbk6op_s', '', 'Recording is Sonata VIII from the book.'],
                          [YT + 'Du3vbk6op_s', IM + 'Sonate_concertate_in_stil_moderno,_libro_primo_(Castello,_Dario)', 'Recording is Sonata VIII from the book. Score: partbooks, not a full score.'])})
    work('motet', 5, ["Sacrae cantiones", "Raffaella Aleotti", "1593", False],
                     ["Sacrae cantiones", "Raffaella Aleotti (possibly the same person as Vittoria Aleotti)", "1593", False])
    media('motet', {5: ([YT + '0nMK5y3mjpM', '', 'Recording is No. 9, Miserere mei, Deus.'],
                        [YT + '0nMK5y3mjpM', IM + 'Sacrae_cantiones_(Aleotti,_Vittoria)', 'Recording is No. 9, Miserere mei, Deus.'])})
    rep('"Raffaella Aleotti":[1,"E","aleotti"]',
        '"Raffaella Aleotti":[1,"E","aleotti"],"Raffaella Aleotti (possibly the same person as Vittoria Aleotti)":[1,"E","aleotti"]')

    # ---------- S-6 Toch: score in copyright in Australia ----------
    media('sprechstimme', {4: ([YT + '0-AB9ZP5odI', 'https://imslp.org/wiki/Fuge_aus_der_Geographie_(Toch,_Ernst)', 'Score page is the full Gesprochene Musik set, which includes the fugue.'],
                               [YT + '0-AB9ZP5odI', '', 'Score in copyright in Australia until 2035.'])})

    # ---------- R-1 recordings (52: high and medium, less artjazz#6, artjazz#10, globalfusion#9) ----------
    R1 = {
     'chorale': {3: ('D02Zi3pWgjQ', 'Andrea Vannucchi (organ), from his own channel.')},
     'glee': {5: ('5M7jVE2CFy4', 'Harvard Glee Club.')},
     'holymin': {7: ('7Yef-SbRe2U', 'Mari Samuelsen (violin) with string orchestra.')},
     'concertonow': {6: ('TP-Zd1gqf3w', 'From the Opus Arte release (official label upload).'),
                     7: ('Z9eXxKG7Lwo', 'Stefan Dohr (horn), Berliner Philharmoniker, Simon Rattle.'),
                     8: ('7Oe6vzoPwyQ', 'From the composer’s own channel.'),
                     9: ('38atRejUORM', 'BBC Proms performance, 2011.'),
                     10: ('bZfdUI9ZSkw', 'Recording is the first movement, ‘1726’, only. Hilary Hahn (violin).'),
                     11: ('9jtnxNzUjr8', 'Recording is the first movement, ‘Mirage’, only. Leila Josefowicz (violin).'),
                     12: ('mgdE8zXKXGk', 'From the composer’s own channel.'),
                     13: ('N34C7MwGCks', 'Alban Gerhardt (cello), Hong Kong Sinfonietta (Asian premiere).'),
                     14: ('Bn_NWPUlQpA', 'Susie Park (violin), Minnesota Orchestra, Paolo Bortolameolli.'),
                     16: ('ORM1WjvxgWs', 'Melbourne Symphony Orchestra, from the orchestra’s own channel.')},
     'quartetnow': {6: ('hqY2yxJB8uc', 'Recording is the fourth movement only. Kronos Quartet.'),
                    7: ('tEpRf_jntRA', 'The Harlem Chamber Players.'),
                    8: ('PAP4GUJUkKA', 'From the Fischoff National Chamber Music Association.'),
                    9: ('E2s-fwL0QJU', 'From the Another Timbre label’s channel.')},
     'artjazz': {7: ('Rt6qW35-o8s', 'Recording is one movement, from Part 1, ‘Adoration’ (live, official audio).'),
                 8: ('https://www.youtube.com/playlist?list=PLYP5MOE5S1denQOUf0msGaEAk9rUeIgmV', 'The whole album, as the artist’s official playlist.'),
                 9: ('_4x9iLvhpUE', 'A live performance of the Luys i Luso suite at Berklee’s Middle Eastern Festival.')},
     'conopera': {7: ('Z1aPwtlSeUI', 'Recording is one aria, Xiao Qing (Green Snake). Wee Kiat Chia (countertenor).'),
                  9: ('IhI6aap5oVs', ''),
                  10: ('Cf4-g9mIMnc', 'From the composer’s own channel.'),
                  11: ('YJ2W3XjC_FA', 'From National Sawdust’s channel.'),
                  12: ('qn3-DRk57T0', 'Recording is one number from Act I, ‘Lost in the Blue’ (official audio).'),
                  13: ('AVYc7fv4zDE', 'Recording is a short excerpt from Long Beach Opera’s production.'),
                  14: ('JTUKceKTDIc', 'Recording is the official trailer from the Metropolitan Opera, not the whole opera.'),
                  15: ('kfJO3ZFtaW0', 'From the world premiere at the Wiener Staatsoper (C Major).'),
                  16: ('5qbZOx4EQRM', 'Recording is the official trailer from San Francisco Opera, not the whole opera.')},
     'newchoral': {7: ('IlZlx__kVQI', 'Gateway Chamber Orchestra and Chorale, from the ensemble’s own channel.'),
                   8: ('9Ri9NhYaC0k', 'Recording is the Gloria only. The Saint Thomas Choir of Men and Boys, Fifth Avenue, New York.'),
                   9: ('https://www.philipmiller.co.za/rewind-cantata', 'The composer’s own site, with the cantata as 18 audio tracks. Sibongile Khumalo and others.'),
                   10: ('0wRsK8Qv_zs', 'State Choir Latvija.'),
                   11: ('Dzz_mPQeuxE', 'Kronos Quartet, David Coulter and the San Francisco Girls Chorus.')},
     'vocalens': {6: ('Zmd-4fyamQc', 'Recording is excerpts, from the Festival d’Aix. Florie Valiquette (soprano) and cast.'),
                  7: ('LkDxv0nLQV4', 'Recording is the title track of the album only. Tanya Tagaq.'),
                  8: ('9OBDLSl2XaI', 'Recording is the publisher’s trailer, not the whole work.')},
     'electroac': {7: ('eFCrA6_vK5E', 'Recording is performance excerpts, from the composer’s own channel.')},
     'generative': {7: ('RrZedzc1TbM', 'From the channel of Dadabots, Walshe’s collaborators on the project.')},
     'soundscape': {6: ('Uzl26UDXbGk', 'Recording is highlights from the world premiere, from Asia Society.')},
     'screengame': {7: ('-ZleCZAeINY', 'Official audio.'),
                    8: ('MU4OhuoKNJc', 'Official audio.'),
                    9: ('z8NiCVOTBFs', 'Official audio.'),
                    10: ('78mOf3y2_VM', 'Recording is one cue from the score, ‘United Nations / End Titles’ (official audio).')},
     'postclassical': {7: ('fiBvOKmuWKg', 'From the artist’s official channel.'),
                       8: ('qBrgKLPYoNM', 'From the artist’s official channel.'),
                       9: ('ICSq-1nKxWM', 'Recording is the title track of the album only (official audio).'),
                       10: ('vDhfTKJotrU', 'Recording is the title track of the album only, from the artist’s official channel.'),
                       11: ('q7ucSisSMnM', 'The whole album, from the label (Gondwana Records).')},
     'globalfusion': {6: ('GYOS2cO3qoA', 'Recording is the title track of the album only. Ballaké Sissoko (kora), Vincent Segal (cello).'),
                      7: ('1Yvv5i71pW4', 'Recording is the title piece only, live at Kaufman Music Center’s Merkin Hall, from the artist’s own channel.'),
                      8: ('iRZ98HX1MO8', 'From the artist’s own channel.')}}
    o = doc(); n_r1 = 0
    for nid, rows in R1.items():
        m = o['ATLAS']['full'][nid].get('media', []); ch = {}
        for i, (u, note) in rows.items():
            url = u if u.startswith('http') else YT + u
            old = list(m[i]) if i < len(m) else None
            if old is None or old == []: ch[i] = (old, [url, '', note])
            else:
                assert old[0] == '' and old[2] == 'NO_RECORDING', (nid, i, old)
                ch[i] = (old, [url, old[1], note])
            n_r1 += 1
        media(nid, ch)
    assert n_r1 == 52, n_r1

    # ---------- D-2 the seven dance examples, appended (no index moves) ----------
    add_works('suite', [(["Cello Suite No. 3, BWV 1009: Bourrée I and II", "J. S. Bach", "c.1720", False],
                         [YT + 'Acb1fL6jbX8', '', 'Bourrée I and II are the fifth movement. Mstislav Rostropovich (cello).']),
                        (["Partita No. 3, BWV 1006: Loure", "J. S. Bach", "1720", False],
                         [YT + 'KqkDQbKjFCY', '', 'The Loure is the second movement. Hilary Hahn (violin).'])])
    add_works('overture', [(["Orchestral Suite No. 1, BWV 1066: Passepied I and II", "J. S. Bach", "c.1725", False],
                            [YT + 'dOncfZbtZuI', '', 'Passepied I and II are the last movement (No. 7). Directed by Ton Koopman.'])])
    add_works('groundbass', [(["Passacaglia and Fugue in C minor, BWV 582", "J. S. Bach", "c.1710", False],
                              [YT + 'cOfGXAhF0cc', '', 'Recording is the Passacaglia only; the fugue follows on a separate track. Marie-Claire Alain, organ.'])])
    add_works('operetta', [(["Tritsch-Tratsch-Polka, Op. 214", "Johann Strauss II", "1858", False],
                            [YT + 'fBYGAXSOiWM', '', 'The whole polka. Conducted by Herbert von Karajan.'])])
    add_works('zeitoper', [(["The Threepenny Opera (Die Dreigroschenoper): “Tango-Ballade”", "Kurt Weill", "1928", False],
                            [YT + 'JGMyXEd82LI', '', 'The Tango-Ballade is the Act 2 number “Zuhälterballade”. Ensemble Modern.'])])
    add_works('verismo', [(["Carmen: Seguidilla (“Près des remparts de Séville”)", "Georges Bizet", "1875", False],
                           [YT + 'yDSAjQfIDnY', '', 'The Seguidilla is in Act 1; the track runs on into the duet with Don José. Teresa Berganza (Carmen), London Symphony Orchestra, Claudio Abbado.'])])

    # ---------- D-1 challenge lines (the page adds "and e-mail it to ..."); Minuet upbeat ----------
    CH = {
     'Pavane': "Listen to Arbeau's pavane Belle qui tiens ma vie. The tune starts right on the beat. Count each short note as one ta, then write the rhythm of the tune's first six notes in Kodály syllables",
     'Galliard': "Listen to the Gaillarde de la guerre by Gervaise, the quick dance that follows the pavane. Tap the beat, count each short note as one ta, and write the rhythm of the first five notes of the top line in Kodály syllables",
     'Allemande': "Listen to the Allemande from Bach's Cello Suite No. 1. Skip the short upbeat and write the first full bar in Kodály syllables",
     'Courante': "Listen to the Courante from Bach's Cello Suite No. 1. Leave out the upbeat and write the first full bar in Kodály syllables",
     'Gigue': "Listen to the start of the Gigue from Bach's Cello Suite No. 1. Leave out the upbeat and write the first full bar in Kodály syllables",
     'Minuet': "Listen to the Menuetto from Mozart's Eine kleine Nachtmusik. The tune starts with a one-note upbeat. Leave it out and write the next two bars in Kodály syllables",
     'Bourrée': "Listen to Bourrée I from Bach's Cello Suite No. 3. Leave out the upbeat and write the first full bar in Kodály syllables",
     'Passepied': "Listen to Passepied I from Bach's Orchestral Suite No. 1. Leave out the upbeat and write the first full bar of the tune in Kodály syllables",
     'Loure': "Listen to the Loure from Bach's Partita No. 3 for solo violin. Leave out the upbeat and write the first full bar of the top line in Kodály syllables",
     'Chaconne': "Listen to the start of the Chaconne from Bach's Partita No. 2 for solo violin. It begins on the second beat. Leave out those first two beats, then write the rhythm of the top notes in the next two bars in Kodály syllables",
     'Passacaglia': "Listen to the pedals alone at the start of Bach's Passacaglia in C minor. Write the rhythm of the first four notes of the bass theme in Kodály syllables",
     'Polka': "Listen to the Tritsch-Tratsch-Polka by Johann Strauss II. The main tune chatters, with short notes and gaps. Find the bar where four short notes run on without a gap, and write it in Kodály syllables",
     'Galop': "Listen to the Galop infernal from Offenbach's Orphée aux enfers. Write the first two bars of the famous can-can tune in Kodály syllables",
     'Jota': "Listen to the start of the Final Dance from Falla's The Three-Cornered Hat, near the end of the ballet. Write the rhythm the low strings play in the very first bar in Kodály syllables"}
    CH = {k: v.replace("'", '’') for k, v in CH.items()}      # the data's apostrophe
    o = doc(); a = s.index('"dances":[', s.index('"ATLAS":{'))
    for d in o['ATLAS']['dances']:
        if d['dance'] not in CH: continue
        assert 'challenge' not in d
        new = dict(d)
        if d['dance'] == 'Minuet':
            assert d['upbeat'] == 'Usually on the downbeat (some phrases, such as the trio of K. 525, start with an upbeat)'
            new['upbeat'] = 'Often on the downbeat, but many start with a one-beat upbeat, as the Menuetto of K. 525 does.'
        new['challenge'] = CH[d['dance']]
        rep(J(d), J(new), (a, len(s)))
    assert sum('challenge' in d for d in doc()['ATLAS']['dances']) == 14

    # ---------- P-1 and T-5 glossary ----------
    RONDO = 'A form in which a main tune (the refrain, A) keeps returning, with contrasting episodes in between: A B A C A.'
    o = doc(); assert list(o['ATLAS']['glossary'])[-1] == 'rondo' and list(o['ATLAS']['glossmeta'])[-1] == 'rondo'
    g0 = '"rondo":' + J(RONDO) + '}'
    rep(g0, '"rondo":' + J(RONDO) + ',"Baroque pitch":' + J('Many performers of Baroque music today tune to A = 415 Hz, about a semitone below modern concert pitch (A = 440). It is a modern convention, not one historical standard: in the Baroque, pitch varied from city to city and from organ to organ.')
        + ',"supernature":' + J('Nature as an extension of the process of living. It is Maria Montessori’s word for the world people make out of the natural one. Music is supernature: people made every form, and every form grew from an earlier one.') + '}')
    gm0 = '"rondo":' + J(o['ATLAS']['glossmeta']['rondo']) + '}'
    rep(gm0, gm0[:-1] + ',"Baroque pitch":' + J({"el": ["pit"]}) + ',"supernature":' + J({"el": ["ctx"], "ex": "In the Garden, a spire is supernature: it is drawn as a tower someone built, and it grows like a tree."}) + '}')

    s = s.rstrip('\n') + '\n' + MARK + '\n'
    o = doc()
    for n in o['DATA']['nodes']:
        assert len(o['ATLAS']['full'].get(n['id'], {}).get('media', [])) <= len(n['works']), ('more media than works', n['id'])
    keys = {(a, b) for a, b, t in o['DATA']['links']}
    assert all(tuple(k.split('>')) in keys for k in o['ATLAS']['why']), 'why without link'
    P.write_text(s, encoding='utf-8'); print(f'build_2026_12_06_data.py: patched ({EDITS[0]} edits)')
