"""Approved corrections from the review follow-up (Justin, 29 Nov 2026 04:22: "2 approve all. 3 approve. 4 approved").

Item 2: every Must and Should row of the link audit registers
  (dev/tests/reports/review-1-4/links_audit_A.md, links_audit_B.md): A-1, A-2, A-4 to A-20; B-1, B-3, B-7, B-8,
  B-13, B-15 to B-20, B-23, B-24, B-27, B-31. Could rows are not applied.
Item 3: the wording drafts in claude/review-1-4-2026-11-29.md (storeys, commons Guide line, commons pop-up, commons label).
Item 4: kinds audit K-1 to K-5 (Genre -> Convention) and the curriculum-independent Form definition; the NESA sentence
  moves into the card's "Curriculum links · for teachers" fold.
Targeted string edits only; every edit asserts that its old text occurs exactly once. Idempotent.
"""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
J = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))

# ---------- gx_data.js ----------
P = R / 'gx_data.js'; s = P.read_text(encoding='utf-8')
if 'review_corrections:applied' in s:
    print('review_corrections.py: gx_data.js already patched')
else:
    obj, _ = json.JSONDecoder().raw_decode(s[s.index('{"DATA"'):])
    W = obj['ATLAS']['why']

    def rep(old, new, where=None):
        global s
        a, b = where if where else (0, len(s))
        assert s.count(old, a, b) == 1, ('not unique / missing', old[:100], s.count(old, a, b))
        i = s.index(old, a, b); s = s[:i] + new + s[i + len(old):]

    def why(key, new):
        assert key in W, ('no why', key)
        rep(J(key) + ':' + J(W[key]), J(key) + ':' + J(new))

    def link_type(a, b, old, new):
        rep(J([a, b, old]), J([a, b, new]))

    def node_span(nid):
        i = s.index('{"id":"%s",' % nid)
        return i, s.index('{"id":"', i + 5)

    def node_field(nid, old, new):
        rep(old, new, node_span(nid))

    # A: lantern years (Must A-1; Should A-7, A-20)
    node_field('monody', '"y":1602', '"y":1585'); node_field('monody', '"d":"1602"', '"d":"c.1585"')
    node_field('comedieballet', '"y":1617', '"y":1581'); node_field('comedieballet', '"d":"c.1610"', '"d":"1581"')
    node_field('impressionism', '"y":1900', '"y":1894'); node_field('impressionism', '"d":"c.1900"', '"d":"1894"')
    # Regression fix (named in the report): moving court ballet to 1581 made intermedi (placed at its famous 1589 set)
    # look like a LATER influence on it, which is false: intermedi were staged at Florentine court weddings from 1539.
    node_field('intermedi', '"y":1589', '"y":1539'); node_field('intermedi', '"d":"1589"', '"d":"1539"')

    # A: link types and justifications
    why('madrigal>monody', 'Caccini called the through-composed solo songs of Le nuove musiche (1602) madrigals: the madrigal remade for one voice over a simple bass, so that the words could be heard.')
    link_type('chant', 'motet', 'p', 'i')
    why('chant>motet', 'Renaissance composers often took a motet’s melodies from plainchant, passing a phrase of chant through all the voices as a point of imitation.')
    link_type('concertogrosso', 'soloconcerto', 'p', 'i')
    why('concertogrosso>soloconcerto', 'Torelli (1698) and then Vivaldi gave the concerto’s contrast of few against many to a single violin, set against the same string orchestra.')
    link_type('motet', 'anthem', 'p', 'i')
    why('motet>anthem', 'Restoration anthems kept the imitative choral writing that Tallis and Byrd had carried from the Latin motet into the English anthem.')
    why('comedieballet>masque', 'The Jacobean masque drew its formal entries and dances from the French ballet de cour, alongside English disguisings and Italian intermedi; later Purcell used Lully’s dance types.')
    why('intermezzo>buffa', 'The intermezzo’s quick patter, bass comedian and everyday characters fed the full-length opera buffa of Goldoni’s Venice; in Naples, full-length comedies in dialect had run beside it since 1706.')
    why('concertmass>modsacred', 'Stravinsky’s Symphony of Psalms (1930), written for the Boston Symphony Orchestra’s fiftieth anniversary, carries on the concert Mass’s habit of setting sacred texts for choir and orchestra in the concert hall.')
    link_type('rusopera', 'folkopera', 'p', 'i')
    link_type('balladopera', 'zeitoper', 'p', 'i')
    why('postromsym>sovietsym', 'Shostakovich inherited Mahler’s large orchestra and mix of march, irony and grief, heard clearly in his Fifth Symphony (1937); Myaskovsky carried on the Russian line of Tchaikovsky.')
    why('fugue>chorale', 'From the late 1600s, Pachelbel and then Bach treated each line of a hymn tune as a fugue subject, giving the chorale prelude its chorale fugue and fughetta types.')
    why('tragedie>overture', 'From the 1680s, Kusser, Muffat and later Telemann took the overtures and dances from Lully’s operas out of the theatre and played them as orchestral suites.')
    why('operaseria>mass', 'From about 1700, Neapolitan composers such as Alessandro Scarlatti and Durante divided the Mass into separate numbers, with solo arias like those of opera.')
    why('anthem>oratorio', 'In England from 1717, Handel’s Chandos and Coronation anthems gave him the grand English choral style, and some of the music, for Esther and his later oratorios.')
    why('suite>viol', 'From 1686, Marin Marais arranged his pièces de viole into suites by key, opening with a prelude and moving through dances such as the allemande, courante, sarabande and gigue.')
    why('opcomique>singspiel', 'In the 1760s, Weisse and Hiller adapted Favart’s opéra comique librettos for Leipzig, keeping the spoken dialogue and simple strophic songs.')
    why('melodrama>singspiel', 'In 1778 Mozart admired Benda’s melodramas in Mannheim, and wrote speech over orchestra into his unfinished Singspiel Zaide (1779–80).')

    # B
    why('folksong>schools', 'Bartók’s For Children (1908–09) and Kodály’s Bicinia Hungarica (1937–42) turn folk songs, most of them collected by the two composers, into graded music for learners.')
    why('nationaldance>percpiano', 'Bartók’s Two Romanian Dances, Op. 8a (1910) and Romanian Folk Dances (1915) carry the national dance piece of Chopin and Liszt into a harder-edged, modal piano style built on village tunes and rhythms.')
    link_type('organum', 'conductus', 'p', 'i')
    why('organum>conductus', 'The earliest conductus appear beside organum in the Aquitanian versus manuscripts and the Codex Calixtinus in the mid-1100s, and polyphonic conductus borrows organum’s note-against-note discant style, but its tunes are newly made, not built on chant.')
    why('medmotet>motet', 'The Renaissance motet kept the medieval motet’s name and, at first, its chant-based tenor: Du Fay’s isorhythmic Nuper rosarum flores (1436) still uses Vitry’s methods. By about 1480 composers were sharing the material among all voices in imitation.')
    link_type('frottola', 'madrigal', 'p', 'i')
    link_type('estampie', 'altacappella', 'p', 'i')
    why('estampie>altacappella', 'The loud minstrels of medieval courts and towns, who played shawms and trumpets for dancing and ceremony, became the professional wind bands of the 1400s, with shawms and slide trumpet.')
    link_type('commons', 'psalm', 'p', 'i')
    why('commons>psalm', 'Sternhold and Hopkins put the English psalms into ballad metre, the 8.6.8.6 pattern of popular ballads, so that whole congregations could sing them in unison to simple tunes.')
    link_type('rusorthodox', 'holymin', 'p', 'i')
    why('rusorthodox>holymin', 'Tavener joined the Russian Orthodox Church in 1977, and Song for Athene (1993) sets words from the Orthodox funeral service over a held drone of the kind used in Byzantine chant.')
    link_type('modsacred', 'holymin', 'p', 'i')
    why('modsacred>holymin', 'Twentieth-century motets by Poulenc and Duruflé kept unaccompanied sacred choral music alive in the concert hall and church, the setting in which Pärt’s and Górecki’s plainer sacred works were taken up.')
    # B-19: the descent runs from post-war serialism; the 1920s twelve-tone method stays as an influence
    link_type('serialism', 'newcomplex', 'i', 'p')
    why('serialism>newcomplex', 'Ferneyhough grew out of the post-war serialism of Boulez and Stockhausen, pushing its detailed control of rhythm, dynamics and articulation to the limit of what players can read and perform.')
    link_type('twelvetone', 'newcomplex', 'p', 'i')
    why('twelvetone>newcomplex', 'New complexity’s control of every note goes back, through post-war serialism, to the twelve-tone method of Schoenberg and Webern.')
    why('modconcerto>concertonow', 'Berg’s Violin Concerto (1935), written in memory of Manon Gropius, showed that a concerto could carry a personal story; Brett Dean’s The Lost Art of Letter Writing (2006), each movement tied to a nineteenth-century letter, continues that idea.')
    why('ultramodern>electroac', 'Edgard Varèse called for new electrical instruments and music as ‘organised sound’, and realised it on tape in the 1950s; from the late 1970s IRCAM’s computers carried the idea into live performance.')
    why('electroac>digiscores', 'Decibel New Music in Perth played music for instruments and electronics, and its iPad ScorePlayer (2012) grew from the need to keep players together while reading scrolling graphic scores on networked screens.')
    link_type('chance', 'minimalism', 'p', 'i')
    why('chance>minimalism', 'La Monte Young, already writing long held notes in his Trio for Strings (1958), joined the Cage-influenced experimental circle in New York in 1960 and wrote text scores there; Terry Riley’s In C (1964) leaves the number of repeats of each pattern to the players.')
    link_type('ultramodern', 'concrete', 'p', 'i')
    why('ultramodern>concrete', 'Varèse had called for new instruments and ‘organised sound’ since the 1920s, an idea Schaeffer’s tape studio made practical; Varèse himself used tape in Poème électronique (1958).')

    # Item 4: kinds
    for nid in ('viol', 'plucked', 'clguitar', 'lute', 'earlykeyboard'):
        node_field(nid, '"kind":"Genre"', '"kind":"Convention"')
    K = obj['ATLAS']['kinds']
    rep(J('Form') + ':' + J(K['Form']), J('Form') + ':' + J('How a piece of music is built: the plan of its sections or parts, and how they repeat, return or change. The Garden also uses Form for a procedure that shapes how a whole piece unfolds, such as fugue, ground bass or variations.'))

    s = s.rstrip('\n') + '\n/* review_corrections:applied 29 Nov 2026 */\n'
    # verify before writing
    o2, _ = json.JSONDecoder().raw_decode(s[s.index('{"DATA"'):])
    keys = {(a, b) for a, b, t in o2['DATA']['links']}
    assert all(k.split('>')[0] and tuple(k.split('>')) in keys or tuple(k.split('>')[::-1]) in keys for k in o2['ATLAS']['why']), 'why without link'
    P.write_text(s, encoding='utf-8'); print('review_corrections.py: gx_data.js patched')


def edit(path, pairs, marker):
    p = R / path; t = p.read_text(encoding='utf-8')
    if marker in t:
        print(f'review_corrections.py: {path} already patched'); return
    for old, new in pairs:
        assert t.count(old) == 1, (path, 'not unique / missing', old[:90], t.count(old))
        t = t.replace(old, new)
    p.write_text(t, encoding='utf-8'); print(f'review_corrections.py: {path} patched')


# ---------- item 3: wording ----------
edit('src/template.html', [
    ("['Storeys rise.', ' The ground is the year 800; the top is today. Each storey (period) is named on the left.']",
     "['Storeys rise.', ' The ground is the year 800; the top is today. Each storey (period) is named on the left. A storey is a floor you stand on and look through: the period names and dates are conventions, not walls, and forms grow across them.']"),
    ("['The commons is the central spire.', ' Folk song, dance and work song rises from one seed at the bottom: the origin. From it, roots fan out to every spire, and its green branches reach the lanterns it fed.']",
     "['The commons is the central spire.', ' Folk song, dance and work song: ground no one built, that everyone builds on. It stands at the seed because it was there first, not because it stayed simple: it grows through every storey to today, beside the written music it fed. Its roots reach every spire, and its green branches mark the lanterns it fed.']"),
    ("Every spire grows from this ground.", "Every spire grows from this ground, and the ground is still growing."),
], 'forms grow across them')
edit('src/build.py', [("the ground all music springs from</text>", "the ground every spire grows from</text>")], 'the ground every spire grows from')

# ---------- item 4: the NESA sentence moves to the teachers' fold ----------
edit('card.js', [
    ("p.append('Seed (Level 1) hears and responds in simple words; Shoot (Level 2) works with the elements and their context; Bloom (Level 3) analyses and evaluates.'); }",
     "p.append('Seed (Level 1) hears and responds in simple words; Shoot (Level 2) works with the elements and their context; Bloom (Level 3) analyses and evaluates.'); }\n"
     "    { const p = h('p', '', box); h('b', '', p, 'Kinds: '); p.append('NESA’s 2025 Music syllabuses name three context categories: style, genre and conventions. Form is the Garden’s fourth label; it corresponds to the element of structure in the 7–10 syllabus.'); }"),
], "h('b', '', p, 'Kinds: ')")
