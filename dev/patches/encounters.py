"""Encounters (framework v2 as amended by REVIEW-1-register; Justin, 6 Dec 2026: "All rec"; 14:08 "don't wait for a
specialist ... users should be told explicitly"; 14:11 "i need to re-write the encounters disclaimer").

What it does
1. gx_data.js (targeted string edits): DATA.encounters (13 cards; E4 and E14 are held), 13 new works appended to the end
   of their lanterns with a media row at the same index, 4 composer tags.
2. src/template.html: the garden wall and its gates (right-hand edge of the map), the open gate (the event drawing in
   one colour), the card (four parts and a teacher fold), the Encounters lens, #enc=<id>, Search / Events / A-Z,
   Back and Forward, the Guide, and the notice.

THE NOTICE is ENC_NOTICE below: ONE string, written once into the page as `const ENC_NOTICE`. Justin is rewriting it;
change it here (or in that one line of src/template.html) and every card, the lens and the Guide follow.

Hide a card (protocol 7): add "hidden": True to its entry below and run the patch; its gate, card and lens rings go.

Only facts the research register marks V or V2 are on the cards (spec-encounters-build/research-E1-E7.md, -E8-E14.md).

Idempotent. Data: the encounters block is rewritten in place; works and tags are skipped when present.
Template: every anchor is asserted once; skipped when the marker is present.
`--base`: for nurserytest's pre-Nursery base (c288402). The map-at-rest edits must apply; later features' anchors
(Back steps, panels) may be absent there and are skipped.
"""
import json, pathlib, sys

R = pathlib.Path(__file__).resolve().parents[2]
BASE = '--base' in sys.argv

ENC_NOTICE = ('About these encounters. The Garden is a map of Western art music. Each encounter marks a moment when that music was shaped by one of the world’s vast musical traditions. They are here to show where Western art music’s influences came from, not to showcase those traditions, which deserve far more than a card can give. If anything here is wrong, or less respectful than it should be, please e-mail shmungfroi@gmail.com. A card that someone objects to is hidden until it has been reviewed.')  # Justin's wording, approved 7 Dec 2026 01:21

YT = 'https://www.youtube.com/watch?v='

# ---------------------------------------------------------------- new works (D12: encounters point to works)
# [lantern, title, composer, date, url, note]; appended as [title, composer, date, False] with media [url, '', note]
NEW_WORKS = [
    ['singspiel', 'Die Entführung aus dem Serail, K. 384: Overture', 'W. A. Mozart', '1782', YT + 'vXp6MRobCig',
     'Overture only. Orchestra of the Eighteenth Century, Frans Brüggen, on the orchestra’s own channel.'],
    ['symphony', 'Symphony No. 100, ‘Military’', 'Joseph Haydn', '1794', YT + 'iQACYKArHYg',
     'Berliner Philharmoniker, András Schiff, on the orchestra’s own channel. The percussion enters in the slow movement and returns at the end of the finale.'],
    ['romsym', 'Symphony No. 9, Op. 125: finale', 'Ludwig van Beethoven', '1824', YT + 'gT91esZK90I',
     'The whole symphony: hr-Sinfonieorchester (Frankfurt Radio Symphony), MDR Rundfunkchor, Andrés Orozco-Estrada, on the orchestra’s own channel. In the finale the ‘Ode to Joy’ theme becomes a march for tenor and men’s chorus, with triangle, cymbals and bass drum.'],
    ['spiritual', 'Deep River', 'Traditional, arr. Harry T. Burleigh', '1917', YT + 'YBFjYJrgETI',
     'Burleigh’s arrangement, sung by Marian Anderson, contralto. A historical recording from her record label; its year and pianist are not confirmed.'],
    ['imppiano', 'Estampes: “Pagodes”', 'Claude Debussy', '1903', YT + 'PlmaEoz4hg0',
     'Jean-Yves Thibaudet, piano (label upload).'],
    ['ultramodern', 'Tabuh-Tabuhan: I. Ostinatos', 'Colin McPhee', '1936', YT + '1Y1aQRSoSNs',
     'First movement. Eastman-Rochester Orchestra (label upload); conductor not confirmed. A toccata for orchestra and two pianos, written in Mexico after four years of musical research in Bali.'],
    ['pwballet', 'The Prince of the Pagodas, Op. 57: Act II, scene 2 (Pagoda Land)', 'Benjamin Britten', '1957, premiere', YT + 'gNEW6pboEGg',
     'One scene. Orchestra of the Royal Opera House, Covent Garden (label upload). Britten uses Western percussion only: vibraphone, celesta, xylophone, piano and gong. Score in copyright.'],
    ['newaus', 'Sun Music III', 'Peter Sculthorpe', '1967', YT + 'o7NtfC-7EKU',
     'Adelaide Symphony Orchestra (label upload); conductor not confirmed. Commissioned by the ABC; first performed in 1967 by the West Australian Symphony Orchestra under Sir Bernard Heinze. Score in copyright.'],
    ['pwopera', 'Curlew River, Op. 71: “I am the ferryman”', 'Benjamin Britten', '1964', YT + 'jI8eACnJpAI',
     'One scene, sung by John Shirley-Quirk (label upload); the recording’s other details are not confirmed. A parable for church performance, after the nō play Sumidagawa. Score in copyright.'],
    ['pwconcerto', 'Sept haïkaï: IV. “Gagaku”', 'Olivier Messiaen', '1962', YT + 'cnY6NyePkok',
     'One movement of seven. Yvonne Loriod, piano, who gave the first performance (label upload); conductor and ensemble not confirmed. Not a concerto by name: “Japanese sketches for piano and small orchestra”. It is here because the piano is the soloist. Score in copyright.'],
    ['pwconcerto', 'November Steps', 'Toru Takemitsu', '1967', YT + 'wjYMz0vVXpA',
     'Katsuya Yokoyama, shakuhachi, and Kinshi Tsuruta, biwa, the first performers, with the Saito Kinen Orchestra and Seiji Ozawa (Universal Music, ℗ 1991). Score in copyright.'],
    ['minimalism', 'Drumming: Part I', 'Steve Reich', '1971', YT + 'NQZ1_Wd1nSo',
     'Part I of four, for tuned bongos. Steve Reich and Musicians, the composer’s own ensemble (label upload). Score in copyright.'],
    ['globalfusion', 'Passages: “Ragas in Minor Scale”', 'Ravi Shankar and Philip Glass', '1990, released', YT + '8RL2Fu2VIxE',
     'One track from the album Passages, on which each composer arranged themes written by the other (label upload).'],
]
# composer -> [woman, region, person id]; region E Europe, A Americas, U Australia, O elsewhere
NEW_TAGS = {
    'Traditional, arr. Harry T. Burleigh': [0, 'A', 'burleigh'],
    'Colin McPhee': [0, 'A', 'mcphee'],
    'Ravi Shankar and Philip Glass': [0, 'O', 'c-ravi-shankar'],
}
NEW_PEOPLE = {'burleigh': 'Harry T. Burleigh', 'mcphee': 'Colin McPhee', 'c-ravi-shankar': 'Ravi Shankar'}

# ---------------------------------------------------------------- the 13 encounters
# works: {l, w} = a work in a lantern (ringed unless ring: False, which is a cross-link);
#        {t, by, d, u} = a work linked from the card only, because no lantern in the Garden fits it honestly.
ENCOUNTERS = [
 {'id': 'andalus', 'n': 'E1', 't': 'Al-Andalus: the ʿūd becomes the lute', 'kind': 'Instrument transmission',
  'y': 1280, 'd': 'c.800s–c.1280',
  'contact': '9th to 13th centuries: a slow process. The gate stands at c.1280, when the paintings of the Cantigas de Santa Maria show the instruments.',
  'dates': 'No single work results. Lute music in the Garden begins in 1507.',
  'trad': 'Arab and Andalusi music of al-Andalus, in today’s Spain and Portugal',
  'find': 'oud ud lute rabab rebec Arab Andalusi Spain Morocco Fès Cantigas',
  'hear': [{'u': YT + 'andQlrPicvA', 't': 'Françoise Atlan and the Orchestre arabo-andalou de Fès, Festival d’Île de France, 2012', 'label': 'contemporary practice',
            'note': 'Andalusi music as it is played in Fès, Morocco, today, in a concert shared with the singer Françoise Atlan, on the festival’s own channel. It is not the sound of medieval al-Andalus.'}],
  'nohear': [{'t': 'A solo ʿūd recording on an official channel: no suitable source located yet.'}],
  'happened': 'Al-Andalus was the part of medieval Spain and Portugal under Muslim rule. Muslim and Jewish musicians regularly played at the Christian courts of the north, up to the 1400s. Two instruments reached the rest of Europe through al-Andalus: the ʿūd, which became the lute, and the bowed rabāb, which became the rebec. The earliest evidence of the lute in Spain is from the 800s. Around 1280 the painters of the Cantigas de Santa Maria showed an ʿūd, and a Muslim and a Christian musician playing a duet. It was a slow process, not one moment.',
  'crossed': 'The instruments crossed. Nobody has shown that the music did: an instrument does not carry its tuning, its playing techniques or its repertory with it. **Tone colour**: a plucked instrument played with a plectrum, and a bowed one. The names travelled too: al-ʿūd became “lute”, and rabāb became “rebec”. Europe then changed the lute. In the Renaissance players began to use their fingers instead of a plectrum, a change linked to playing several parts at once (**texture**). Whether any Cantiga melody came from Andalusi song is hotly debated, so this card makes no such claim.',
  'today': 'The ʿūd is played with a plectrum today, as it was then. Andalusi music lives on in Morocco, for example in the Orchestre arabo-andalou de Fès, directed by Mohamed Briouel.',
  'works': [{'l': 'lute', 'w': 'Mille regretz (Canción del Emperador)', 'note': 'The lute after Europe had changed it: played with the fingers.'},
            {'l': 'lute', 'w': 'Fantasía que contrahaze la harpa en la manera de Ludovico'},
            {'l': 'cantiga', 'w': 'Santa Maria, strela do dia (Cantiga 100)', 'ring': False, 'note': 'From the manuscript whose paintings show the instruments. It is not offered as music of Arabic origin.'},
            {'l': 'globalfusion', 'w': 'Concerto of the Greater Sea', 'ring': False, 'note': 'The ʿūd today: Joseph Tawadros.'}],
  'src': [['Dwight F. Reynolds, The Musical Heritage of al-Andalus (Routledge, 2021; open access)', 'https://library.oapen.org/bitstream/20.500.12657/88073/1/9781000289527.pdf'],
          ['Jonathan Santa Maria Bouquet, “The Lute”, Metropolitan Museum of Art (2010)', 'https://www.metmuseum.org/essays/the-lute'],
          ['Jean During, “A Universal Instrument”, Pierre Boulez Saal', 'https://www.boulezsaal.de/en/journey-of-instruments/essay'],
          ['Case Western Reserve University, Early Music Instrument Database: the medieval lute', 'https://caslabs.case.edu/medren/medieval-instruments/lute-medieval/']],
  'inside': 'Source from inside the tradition: no suitable source located yet.',
  'prot': 'The recording is Moroccan practice of today, not a reconstruction of medieval al-Andalus. The sources use the word “Moor”; the card does not. The origin of the word ʿūd is disputed between the sources, so the card gives none.',
  'review': 'not yet', 'garden': ''},

 {'id': 'mehter', 'n': 'E2', 't': 'Ottoman mehter and Europe’s “Turkish style”', 'kind': 'Emulation, and instrument transmission',
  'y': 1720, 'd': '1699–c.1720',
  'contact': '1699: a mehter band played in Vienna for several days. 1720: the Sultan sent a whole band to the King of Poland.',
  'dates': 'Mozart, Die Entführung aus dem Serail, 1782; Rondo alla turca, c.1783. Haydn, “Military” Symphony, 1794. Beethoven, Symphony No. 9, 1824.',
  'trad': 'The mehter, the band of the Ottoman Janissaries and the Sultan',
  'find': 'Turkish Turkey Janissary alla turca Ottoman mehter Mozart Haydn Beethoven',
  'hear': [{'u': YT + 'SKAtopoZ7yg', 't': 'The Mehter Unit (Mehteran Bölüğü) of the Turkish Armed Forces, in concert at Dolmabahçe Palace', 'label': 'contemporary practice of a revived tradition',
            'note': 'From the channel of Anadolu Ajansı, Türkiye’s state news agency. It is not the sound Vienna heard: the old bands were disbanded in 1826, and today’s repertoire is largely newer marches.'}],
  'nohear': [{'t': 'A reconstruction of the repertoire from before 1826 exists (Mehmet Sanlıkol’s ensemble, Boston): no verified link located yet.'}],
  'happened': 'The mehter was the band of the Ottoman Janissaries: zurna (shawm) and boru (trumpet) with kettledrums, davul (bass drum) and zil (cymbals). In 1699 the Ottomans sent a mehter to perform in Vienna for several days, and in 1720 Sultan Ahmed III sent a whole band to Augustus II of Poland as a gift. European armies took up the percussion. By the 1780s composers in Vienna were writing “alla turca”: Mozart in his opera Die Entführung aus dem Serail (1782) and in a piano rondo, then Haydn in his “Military” Symphony (1794).',
  'crossed': '**Tone colour** crossed: the bass drum, cymbals and triangle entered European bands and then the orchestra. Melody did not: European bands never adopted Turkish melodies. “Alla turca” is a European style: grace notes, leaping thirds and frequent switches between major and minor. In Haydn’s symphony the percussion enters in the slow movement and returns at the end of the finale. In the finale of Beethoven’s Ninth the “Ode to Joy” theme becomes a march for tenor and men’s chorus, with triangle, cymbals and bass drum. Scholars do not agree that Beethoven meant it as Turkish.',
  'today': 'The Mehter Unit of the Turkish Armed Forces performs today. Mehmet Sanlıkol, a Turkish-born musician and scholar, leads an ensemble in Boston that plays the repertoire from before 1826.',
  'works': [{'l': 'clsonata', 'w': 'Piano Sonata in A, K. 331: ‘Rondo alla turca’'},
            {'l': 'singspiel', 'w': 'Die Entführung aus dem Serail, K. 384: Overture'},
            {'l': 'symphony', 'w': 'Symphony No. 100, ‘Military’'},
            {'l': 'romsym', 'w': 'Symphony No. 9, Op. 125: finale'}],
  'src': [['Republic of Türkiye, Ministry of Culture and Tourism, “Janissary (Mehter) Music”', 'https://ktb.gov.tr/EN-98653/janissary-mehter-music.html'],
          ['“Mehter music echoes down the centuries”, Saudi Aramco World (2012)', 'https://archive.aramcoworld.com/issue/201205/mehter.music.echoes.down.the.centuries.htm'],
          ['Encyclopaedia Britannica, “Janissary music”', 'https://www.britannica.com/art/Janissary-music'],
          ['Scottish Chamber Orchestra, “An introduction to Janissary music” (2023)', 'https://sco.org.uk/news/janissary-music'],
          ['Ekrem Buğra Ekinci, “Ottoman military marching band”, Daily Sabah (2014)', 'https://www.dailysabah.com/feature/2014/04/20/ottoman-military-marching-band']],
  'inside': 'From inside the tradition: the Republic of Türkiye’s Ministry of Culture and Tourism. Mehmet Sanlıkol is quoted at second hand; his book was not read.',
  'prot': 'The mehter was abolished in 1826 and revived in the twentieth century; the sources disagree about the year. The recording is today’s practice, not what Mozart’s Vienna heard. The contact came through armies and embassies. Each lantern holds one work coloured by the encounter; none of these forms was shaped by it.',
  'review': 'not yet', 'garden': ''},

 {'id': 'verbunkos', 'n': 'E3', 't': 'Romani musicians and verbunkos', 'kind': 'Emulation and melodic adaptation; who made the music is contested',
  'y': 1784, 'd': '1780s–1840s',
  'contact': 'Printed verbunkos appeared from 1784, and composers could meet the style in Vienna itself.',
  'dates': 'Haydn, Piano Trio Hob. XV:25, 1795. Liszt, Hungarian Rhapsodies, 1851–53. Brahms, Hungarian Dances, published 1869 and 1880.',
  'trad': 'Verbunkos, Hungarian dance music played and shaped by Romani musicians',
  'find': 'Roma Romani Hungary Hungarian verbunkos csárdás Bihari Liszt Brahms Haydn Bartók',
  'hear': [{'u': YT + 'daMidz3bs3k', 't': 'Monti, Csárdás: 100 Tagú Cigányzenekar, lead violin József Lendvai Csócsi', 'label': 'contemporary practice',
            'note': 'An orchestra of Roma musicians, founded in 1985, on its own channel. Monti’s Csárdás is a showpiece in the style, not a verbunkos by a Romani composer.'}],
  'nohear': [{'t': 'A verbunkos by János Bihari played by a Romani band: no suitable source located yet.'}],
  'happened': 'Verbunkos is Hungarian dance music made popular by Romani musicians from the 1700s. It began at recruiting days, when the Habsburg army hired Romani bands to play. János Bihari (1764–1827) was one of the earliest and most celebrated Romani bandleaders. Printed verbunkos appeared from 1784, and composers could meet the style in Vienna without going to Hungary. Liszt wrote in 1859 that the country’s music was created by its Romani musicians, which caused a huge controversy in Hungary. Bartók argued in 1931 that Romani musicians had only adapted Hungarian material. Neither view is the whole story.',
  'crossed': '**Duration**: dotted rhythms. **Pitch**: ornaments and improvised decoration, unusual intervals and sudden moves to distant keys. Bihari did not read or write music, so it is uncertain what he composed and what others added. The Romani scholar Petra Gelbart argues that the melody and rhythm of this repertoire were shaped by Romani improvising and composing for generations, and that separating “interpretation” from “composition” is a double standard. Brahms based his Hungarian Dance No. 5 on a csárdás by Béla Kéler, which he took for a folk song. Credit is the open question here.',
  'today': 'The 100 Tagú Cigányzenekar, an orchestra of Roma musicians founded in 1985; the scholar Petra Gelbart.',
  'works': [{'l': 'pianotrio', 'w': 'Piano Trio in G, Hob. XV:25, ‘Gypsy Rondo’', 'note': 'The finale was printed in London in 1795 as “Rondo, in the Gipsies’ style”: the publisher’s wording.'},
            {'l': 'nationaldance', 'w': 'Hungarian Rhapsody No. 2 in C-sharp minor, S. 244/2'},
            {'l': 'nationaldance', 'w': 'Hungarian Dances, WoO 1, Book 1 (piano duet)', 'note': 'The orchestra heard above plays No. 5 on its own channel, lead violin Gyula Mici Farkas.', 'x': [YT + 'X1dRthU5utY', 'No. 5, handed back ↗']},
            {'l': 'folksong', 'w': 'Romanian Folk Dances, Sz. 56', 'ring': False, 'note': 'The other side of the argument: Bartók’s own collecting.'}],
  'src': [['Jonathan Bellman, “Verbunkos”, RomArchive', 'https://romarchive.eu/ref/a/verbunkos'],
          ['Petra Gelbart, “Franz Liszt and the Making of Legends”, RomArchive', 'https://www.romarchive.eu/ref/a/franz-liszt-and-making-legends'],
          ['Petra Gelbart, “Bartók, Sárosi and the Question of Origins in Romani Musicianship”, RomArchive', 'https://romarchive.eu/en/music/classical-music/bartok-sarosi-and-question-origins-romani-musician'],
          ['Krisztina Lajosi, “Folk-music: Hungarian”, Encyclopedia of Romantic Nationalism in Europe (2022)', 'https://ernie.uva.nl/viewer.p/21/56/object/122-160635'],
          ['Catherine Mayes, on Viennese adaptations of Hungarian music around 1800, Eighteenth-Century Music 6/2 (2009), 161–181', ''],
          ['Shay Loya, Liszt’s Transcultural Modernism and the Hungarian-Gypsy Tradition (2011), chapter 2', ''],
          ['Wikipedia, “Hungarian Dances (Brahms)”, citing Banks 2021 (second-hand, for the Brahms details)', 'https://en.wikipedia.org/wiki/Hungarian_Dances_(Brahms)'],
          ['100 Tagú Cigányzenekar, about the orchestra', 'https://www.100tagu.hu/en/rolunk/']],
  'inside': 'From inside the tradition: RomArchive, the digital archive of the Roma, with articles by Petra Gelbart, a Romani scholar.',
  'prot': 'The card says Roma and Romani. “Gypsy” appears only in historical titles, in book titles and in the orchestra’s own English name. Authorship is disputed, and the card tells students so. Romani musicians were hired players.',
  'review': 'not yet', 'garden': ''},

 {'id': 'burleigh', 'n': 'E5', 't': 'Spirituals, through Harry T. Burleigh', 'kind': 'Study, and composer-led',
  'y': 1892, 'd': '1892–93',
  'contact': '1892: Burleigh entered the National Conservatory of Music, New York, and sang for its director, Dvořák.',
  'dates': 'Dvořák, Symphony No. 9, composed 10 January to 24 May 1893; first performed 16 December 1893. Burleigh, “Deep River”, 1917.',
  'trad': 'Spirituals, the sacred songs of enslaved African Americans',
  'find': 'spiritual spirituals Burleigh Dvořák Dvorak New World Deep River Swing Low African American Goin Home',
  'hear': [{'u': YT + 'YBFjYJrgETI', 't': '“Deep River”, arranged by H. T. Burleigh: Marian Anderson, contralto', 'label': 'historical recording',
            'note': 'Burleigh’s own arrangement, from the singer’s record label. The year of the recording and the pianist are not confirmed.'}],
  'nohear': [{'t': 'Burleigh’s own voice was recorded in 1919 (“Go Down, Moses”): no working link located yet.'}],
  'happened': 'Harry T. Burleigh was born in Erie, Pennsylvania, in 1866. His grandfather had been enslaved and had bought his own freedom, and Burleigh learned songs from him. In 1892 Burleigh won a scholarship to the National Conservatory of Music in New York, where the Czech composer Antonín Dvořák was director. He sang spirituals and plantation songs for Dvořák and worked as his copyist. Dvořák wrote his Symphony No. 9, “From the New World”, between January and May 1893. He encouraged Burleigh to preserve the songs in his own compositions. Burleigh’s “Deep River” followed in 1917.',
  'crossed': 'No spiritual is quoted in the symphony. Dvořák said he had tried to reproduce “the spirit” of the melodies he heard and had “not actually used any” of them. **Pitch** (melody): the closing theme of the first movement is so like “Swing Low, Sweet Chariot” that most musicologists think the song inspired it, consciously or not. **Tone colour**: the slow movement’s tune was moved from clarinet to cor anglais, reportedly because it reminded Dvořák of Burleigh’s voice. That tune then travelled the other way: in 1922 Dvořák’s pupil William Arms Fisher set words to it as “Goin’ Home”. It is Dvořák’s tune, not a spiritual.',
  'today': 'Burleigh’s arrangements are still sung. The Fisk Jubilee Singers have recorded “Deep River”; the date of that recording is not confirmed.',
  'todayLink': [YT + 'GcS_WxmTPA8', 'Fisk Jubilee Singers, “Deep River” ↗'],
  'works': [{'l': 'nationalorch', 'w': 'Symphony No. 9 in E minor, Op. 95, ‘From the New World’'},
            {'l': 'spiritual', 'w': 'Deep River', 'note': 'The spiritual as a concert song, in Burleigh’s own hands.'},
            {'l': 'spiritual', 'w': '“Swing Low, Sweet Chariot” (first recording)', 'ring': False, 'note': 'The song the first-movement theme resembles.'},
            {'l': 'amsym', 'w': 'Symphony No. 1, ‘Afro-American’', 'ring': False, 'note': 'Where the story goes next: William Grant Still.'},
            {'l': 'amsym', 'w': 'Symphony No. 1 in E minor', 'ring': False, 'note': 'Florence Price.'},
            {'l': 'amsym', 'w': 'Negro Folk Symphony', 'ring': False, 'note': 'William Levi Dawson. The title is the composer’s own, of 1934.'}],
  'src': [['Library of Congress, “H. T. Burleigh (1866–1949)”', 'https://www.loc.gov/item/n83127097/h-t-burleigh/'],
          ['antonin-dvorak.cz, “Symphony No. 9”', 'https://www.antonin-dvorak.cz/en/work/symphony-no-9/'],
          ['Carnegie Hall, “Carnegie Hall Premieres: Dvořák’s Symphony No. 9”', 'https://carnegiehall.org/Explore/Articles/2020/09/21/Carnegie-Hall-Premieres-Dvoraks-New-World-Symphony']],
  'inside': 'Source from inside the tradition: not yet read. The Library of Congress biography is institutional. To add: Jean E. Snyder’s biography of Burleigh (2016).',
  'prot': 'Spirituals were made by enslaved people and are sacred songs: no task asks students to imitate them. Burleigh was a student and copyist when Dvořák heard him. Dvořák’s own phrase was “Negro and Indian melodies”; the card quotes only “the spirit”.',
  'review': 'not yet', 'garden': ''},

 {'id': 'paris1889', 'n': 'E6', 't': 'Sundanese musicians at the Paris Exposition', 'kind': 'Emulation, from listening at a staged colonial exhibition',
  'y': 1889, 'd': '1889',
  'contact': '1889, at the Exposition universelle in Paris. Debussy heard gamelan again at the fair of 1900.',
  'dates': 'Debussy, “Pagodes”, 1903: fourteen years after the contact.',
  'trad': 'Sundanese gamelan from West Java, with court dancers from Surakarta, Central Java',
  'find': 'gamelan Sundanese Java Javanese Indonesia Paris 1889 Exposition Debussy Pagodes Estampes',
  'hear': [{'u': YT + 'R_oyhVLPTv8', 't': '“Gamelan Sari Oneng Parakansalak dan Teh” (Harian Kompas)', 'label': 'contemporary documentary on the historical instruments',
            'note': 'A film by an Indonesian daily newspaper about the very gamelan that went to Paris, kept today in Sumedang, West Java. It is in Indonesian and names no players in its title, and nobody at the Garden has yet checked how much playing it contains.'}],
  'nohear': [{'t': 'No recording of 1889 exists. A Sundanese gamelan performance with named musicians: no suitable source located yet.'}],
  'happened': 'In 1889 Paris held a world fair, the Exposition universelle. One display was the kampong javanais, a “Javanese village” built for the fair, which drew nearly a million visitors. The musicians were Sundanese, from the Parakan Salak plantation in West Java, and they played a Sundanese gamelan. Four dancers from the court of Mangkunegaran in Surakarta joined them: Wakiem, Seriem, Taminah and Soekia. Claude Debussy heard them, and heard gamelan again at the fair of 1900. In 1903 he wrote “Pagodes” for piano.',
  'crossed': 'Debussy did not transcribe what he heard. “Pagodes” takes ways of building music. **Pitch**: a five-note scale on the piano’s black keys, to come near the gamelan’s sléndro tuning. **Texture**: layers in different registers, moving at different speeds. **Tone colour**: a low held bass and moments of slowing that suggest the great gong. What the musicians played in 1889 is not established. The four dancers are named in the sources; the musicians’ names have not yet been found.',
  'today': 'The gamelan itself, Sari Oneng Parakansalak, made in Sumedang in 1825, is kept at the Prabu Geusan Ulun Museum in Sumedang, West Java. Its journey to Paris was re-enacted in a concert in Jakarta in 2019. Named players of today: no suitable source located yet.',
  'works': [{'l': 'imppiano', 'w': 'Estampes: “Pagodes”'}],
  'src': [['Sumarsam, Javanese Gamelan and the West (University of Rochester Press, 2013), chapter 4', 'https://music.arts.uci.edu/abauer/Cross-Cultural/readings/Sumarsam_Debussy_and_after.pdf'],
          ['“Claude Debussy’s Gamelan”, College Music Symposium 52 (2012)', 'https://symposium.music.org/volume-52/articles-1752877057/claude-debussys-gamelan'],
          ['Josa Lukman, The Jakarta Post, 16 May 2019', 'https://www.thejakartapost.com/life/2019/05/16/gamelan-debussy-reunited-at-impressions-universelles.html']],
  'inside': 'From inside the tradition: Sumarsam, a Javanese scholar and gamelan musician (Wesleyan University); The Jakarta Post and Harian Kompas (Indonesian press).',
  'prot': 'Say “Sundanese musicians from West Java”, not “Javanese gamelan”, for 1889. The performance was staged for a colonial exhibition; it was not court or village practice. Ravel is left out: no evidence was found that ties him to 1889.',
  'review': 'not yet', 'garden': ''},

 {'id': 'jazzhall', 'n': 'E7', 't': 'Ragtime and jazz reach the concert hall', 'kind': 'Three routes: from printed music, from listening, and from inside American music',
  'y': 1918, 'd': '1918–24',
  'contact': 'By 1918: James Reese Europe’s band played in France that year, and Stravinsky wrote his first rag pieces.',
  'dates': 'Stravinsky, The Soldier’s Tale and Ragtime, 1918; Piano-Rag-Music, 1919. Milhaud, La création du monde, 1923. Gershwin, Rhapsody in Blue, 12 February 1924.',
  'trad': 'Ragtime and jazz, made by African American musicians',
  'find': 'ragtime jazz blues Harlem James Reese Europe Stravinsky Milhaud Gershwin Rhapsody in Blue African American',
  'hear': [{'u': YT + '4CUkTUZbTpE', 't': '“Memphis Blues” (W. C. Handy): James Reese Europe’s 369th U.S. Infantry “Hell Fighters” Band', 'label': 'historical recording',
            'note': 'The band France heard in 1918, from a record-label channel. Other copies of this recording date it to 1919, for Pathé.'}],
  'happened': 'Ragtime and jazz were made by African American musicians. In 1918 James Reese Europe’s 369th Infantry band, which included Noble Sissle and more than a dozen Puerto Rican players, performed in France; one concert in Paris drew 50,000 listeners. Composers met the music by different roads. Igor Stravinsky wrote The Soldier’s Tale and Ragtime in 1918 and Piano-Rag-Music in 1919; he had heard no jazz, and had only seen a few printed piano rags. Darius Milhaud heard an American band in London in 1920, then went to listen in the dance halls and theatres of Harlem. George Gershwin learned from Harlem’s stride pianists.',
  'crossed': '**Duration** (rhythm) came first: syncopation. Stravinsky took it apart, contracting the metre without warning and writing much of Piano-Rag-Music without bar lines. Milhaud took the sound of a small band with alto saxophone (**tone colour**) and opened La création du monde with a jazz prelude and fugue; an oboe tune suggests the blues. Gershwin’s Rhapsody in Blue, scored by Ferde Grofé, was first played by Paul Whiteman’s orchestra in a concert called “An Experiment in Modern Music”. Whether that concert tried to tidy away where jazz came from is still asked. African American composers were writing concert music from ragtime, blues and jazz themselves: see the works below.',
  'today': 'The pianist Lara Downes and the trumpeter and composer Terence Blanchard, both quoted in the sources, speak about these works today.',
  'works': [{'l': 'ragjazzpiano', 'w': 'Piano-Rag-Music', 'note': 'From the page.'},
            {'t': 'The Soldier’s Tale: Three Dances (Tango, Waltz, Ragtime)', 'by': 'Igor Stravinsky', 'd': '1918', 'u': YT + 'NyMULpTPEzc', 'note': 'From the page. London Symphony Orchestra (label upload); conductor not confirmed. Not in a lantern: none in the Garden fits this work yet.'},
            {'l': 'concertjazz', 'w': 'La création du monde, Op. 81a', 'note': 'From listening.'},
            {'l': 'concertjazz', 'w': 'Rhapsody in Blue', 'note': 'From inside American music.'},
            {'l': 'ragjazzpiano', 'w': 'Maple Leaf Rag', 'ring': False, 'note': 'On their own terms: Scott Joplin’s printed rag of 1899.'},
            {'l': 'folkopera', 'w': 'Treemonisha', 'ring': False, 'note': 'Scott Joplin’s opera.'},
            {'l': 'concertjazz', 'w': 'Yamekraw', 'ring': False, 'note': 'James P. Johnson.'},
            {'l': 'concertjazz', 'w': 'Black, Brown and Beige', 'ring': False, 'note': 'Duke Ellington.'},
            {'l': 'ragjazzpiano', 'w': 'Zodiac Suite', 'ring': False, 'note': 'Mary Lou Williams.'},
            {'l': 'amsym', 'w': 'Symphony No. 1, ‘Afro-American’', 'ring': False, 'note': 'William Grant Still.'},
            {'l': 'amsym', 'w': 'Symphony No. 1 in E minor', 'ring': False, 'note': 'Florence Price.'}],
  'src': [['Ryan Reft, “World War I: American Jazz Delights the World”, Library of Congress (2018)', 'https://blogs.loc.gov/loc/2018/01/world-war-i-american-jazz-delights-the-world/'],
          ['Wilfrid Mellers, “Stravinsky and Jazz”, Tempo (1967), 29–31', ''],
          ['Herbert Glass, programme note on La création du monde, LA Phil', 'https://www.hollywoodbowl.com/musicdb/pieces/2173/la-creation-du-monde'],
          ['Raymond A. White, “Rhapsody in Blue at 100”, Library of Congress (2024)', 'https://blogs.loc.gov/music/2024/02/rhapsody-in-blue-at-100/'],
          ['NPR, “Rhapsody in Blue” centennial feature (2024)', 'https://www.npr.org/2024/02/12/1230433015/rhapsody-in-blue-gershwin-centennial-jazz-classical']],
  'inside': 'From inside the tradition: James Reese Europe and Noble Sissle in their own words (Library of Congress); Lara Downes and Terence Blanchard (NPR).',
  'prot': 'Say who made the music first. These are three different routes, not one “influence”. The cross-links show African American composers bringing ragtime, blues and jazz into concert forms themselves.',
  'review': 'not yet', 'garden': ''},

 {'id': 'molihua', 'n': 'E8', 't': '“Mo Li Hua” in a music box', 'kind': 'Melodic adaptation, through a mechanical instrument',
  'y': 1920, 'd': '1920',
  'contact': 'August 1920, Bagni di Lucca, Italy: Puccini heard a music box. No contact with Chinese musicians is documented.',
  'dates': 'Puccini, Turandot: begun 1920; unfinished at his death on 29 November 1924; first performed 25 April 1926, La Scala, Milan.',
  'trad': '“Mo Li Hua” (“Jasmine Flower”), a folk song of the Jiangnan region of China',
  'find': 'China Chinese Mo Li Hua Molihua Jasmine Flower Puccini Turandot music box Jiangsu',
  'hear': [{'u': YT + 'YkfAzMlL3xM', 't': '《茉莉花》 “Mo Li Hua”, Jiangsu folk song, sung by Zhang Ye (张也)', 'label': 'contemporary practice',
            'note': 'A staged performance of today’s national version, from the programme “Folk Songs of China” (民歌中国). It is not what the music box played. Whether the channel is an official one is not confirmed.'}],
  'nohear': [{'t': 'A singer from Jiangsu in local style, or the music box itself: no suitable recording located yet.'}],
  'happened': 'In August 1920 the Italian composer Giacomo Puccini heard a music box at Bagni di Lucca. It belonged to Baron Fassini-Camossi, a veteran of the Boxer Rebellion of 1900, and appears to have been made in Switzerland and exported to China in the late 1800s. One of its tunes was the folk song “Mo Li Hua”. Puccini had begun his opera Turandot that year, and he used three tunes from the box. He died in 1924 with the opera unfinished; it was first performed at La Scala, Milan, on 25 April 1926.',
  'crossed': 'A melody crossed over. **Pitch** (melody): in the opera the tune is first sung by a boys’ chorus, “Là, sui monti dell’Est”, in Act I. **Structure**: it returns as a theme linked with Princess Turandot. Puccini heard a machine, not a singer; on the box’s tune sheet the melody is called “Sinfa”. The song has its own long life. It is usually dated to the Qianlong era (1735–96), and a European visitor published it in 1804. It was played at the Hong Kong handover in 1997 and at medal ceremonies of the 2008 Beijing Olympics.',
  'today': 'Zhang Ye, the singer heard here. The song is used at state occasions in China today.',
  'works': [{'t': 'Turandot, Act I: “Là, sui monti dell’Est” (boys’ chorus)', 'by': 'Giacomo Puccini', 'd': '1926, premiere', 'u': YT + 'TcoNZWp_0W0', 'note': 'Wiener Philharmoniker (label upload); conductor and choir not confirmed. Not in a lantern: none in the Garden fits Turandot yet.'},
            {'l': 'concertonow', 'w': 'Water Concerto (water percussion and orchestra)', 'ring': False, 'note': 'Tan Dun, who arranged “Mo Li Hua” with Wang Hesheng for the 2008 Olympic medal ceremonies.'}],
  'src': [['W. Anthony Sheppard, “Puccini and the Music Boxes”, Journal of the Royal Musical Association 140/1 (2015)', 'https://www.cambridge.org/core/journals/journal-of-the-royal-musical-association/article/puccini-and-the-music-boxes/4ED3974A7C448D5B9625CCE512369D53'],
          ['W. Anthony Sheppard, New York Times, 17 June 2012, read in the China Daily Europe reprint', 'https://europe.chinadaily.com.cn/culture/2012-07/02/content_15542524.htm'],
          ['Wikipedia, “Mo Li Hua”, citing Lau 2018, Jin 2011 and Ashbrook & Powers 1991 (second-hand)', 'https://en.wikipedia.org/wiki/Mo_Li_Hua'],
          ['Wikipedia, “Turandot”, citing Ashbrook & Powers 1991 (second-hand)', 'https://en.wikipedia.org/wiki/Turandot']],
  'inside': 'Source from inside the tradition: no suitable source located yet that could be read in full. Frederick Lau’s chapter and Jin Jie’s book are cited at second hand.',
  'prot': 'Name the power relation: Sheppard thinks the Baron probably obtained the box in China at the “loot auctions” after the Boxer Rebellion. For many years Turandot was not approved for performance in the People’s Republic of China; it was staged in the Forbidden City in 1998. No task should imitate “Chinese-sounding” music by pentatonic cliché. Turandot is not ringed on the map: Puccini’s only lantern is Verismo, which Turandot is not.',
  'review': 'not yet', 'garden': ''},

 {'id': 'bali', 'n': 'E9', 't': 'Balinese gamelan and three composers', 'kind': 'Study (McPhee), emulation (Britten), study at a distance (Sculthorpe)',
  'y': 1931, 'd': '1931–38',
  'contact': 'Colin McPhee lived in Indonesia, in Bali and Java, from 1931 to 1938. Britten visited Bali in January 1956. Sculthorpe wrote in the United States in 1966–67.',
  'dates': 'McPhee, Tabuh-Tabuhan, 1936. Britten, The Prince of the Pagodas, first performed 1 January 1957. Sculthorpe, Sun Music III, 1967.',
  'trad': 'Balinese gamelan; I Wayan Lotring of Kuta, composer',
  'find': 'Bali Balinese gamelan Lotring McPhee Britten Sculthorpe Sun Music Tabuh-Tabuhan Pagodas Indonesia',
  'hear': [{'u': 'https://bali1928.net/listen/', 't': 'Bali 1928, vol. III: Lotring and the Sources of Gamelan Tradition (the album, on the project’s own site)', 'label': 'historical recording, 1928',
            'note': 'I Wayan Lotring’s gamelan, recorded by Odeon and Beka in 1928. It is not on YouTube. The Bali 1928 project, which returns these recordings to Bali, publishes the album itself.'},
           {'u': YT + 'enzRokGkwPE', 't': 'Film: I Wayan Lotring and I Wayan Regog play gendér wayang, Kuta', 'label': 'historical film, c.1931–38',
            'note': 'Filmed by Colin McPhee, on the Bali 1928 project’s own channel. The film is described as silent: watch him play here, and hear him on the album.'}],
  'nohear': [{'t': 'A Balinese ensemble of today on its own channel, with players named: no suitable source located yet.'}],
  'happened': 'The composer Colin McPhee, born in Montréal, lived in Indonesia from 1931 to 1938, in Bali and Java. With the Balinese musician I Made Lebah he planned a group to revive the gamelan Semar Pegulingan. He wrote about the composing of I Wayan Lotring (1887–1983) of Kuta, a brilliant player of gendér and kendang. McPhee wrote Tabuh-Tabuhan in 1936. Benjamin Britten met Balinese music through McPhee in the United States, recorded McPhee’s two-piano Balinese Ceremonial Music with him in 1941, and spent two weeks in Bali in January 1956. In 1966–67 the Australian Peter Sculthorpe wrote Sun Music III.',
  'crossed': '**Tone colour**: none of the three used a gamelan. McPhee set a “nuclear gamelan” of two pianos, celesta, xylophone, marimba and glockenspiel in the orchestra. Britten’s Pagoda Land uses Western percussion only: vibraphone, celesta, xylophone, piano and gong. Sculthorpe’s vibraphone, flute and percussion suggest the ensemble of Balinese shadow puppetry. **Pitch** (melody): Britten took themes from gramophone records and from sketches he made in Bali; Sculthorpe’s score quotes Balinese melody. McPhee wrote after four years of musical research in Bali; Britten sketched what he heard in two weeks; Sculthorpe wrote in upstate New York. Lotring was himself one of the creative forces of Balinese music in the twentieth century.',
  'today': 'Institut Seni Indonesia (ISI) Denpasar; I Wayan Sudirana, who wrote the McPhee biography on its site; the Bali 1928 team at ITB STIKOM Bali, with its adviser I Madé Bandem. Named performing ensembles of today: no suitable source located yet.',
  'works': [{'l': 'ultramodern', 'w': 'Tabuh-Tabuhan: I. Ostinatos'},
            {'l': 'pwballet', 'w': 'The Prince of the Pagodas, Op. 57: Act II, scene 2 (Pagoda Land)'},
            {'l': 'newaus', 'w': 'Sun Music III'},
            {'l': 'soundmass', 'w': 'Sun Music I', 'ring': False, 'note': 'Sculthorpe, two years earlier.'}],
  'src': [['Edward Herbst, notes to Bali 1928, vol. III (World Arbiter, 2015)', 'https://arbiterrecords.org/catalog/bali-1928-volume-iii-lotring-and-the-sources-of-gamelan-tradition/'],
          ['Bali 1928: about the project', 'https://bali1928.net/about-us/'],
          ['I Wayan Sudirana, “Biography of Colin McPhee”, Institut Seni Indonesia Denpasar (2011)', 'https://isibali.ac.id/?p=14245'],
          ['Mervyn Cooke, “Benjamin Britten and the Balinese gamelan”, Indonesia Circle 18/52 (1990)', 'https://music.arts.uci.edu/abauer/Cross-Cultural/readings/Britten_and_the_Balinese_gamelan.pdf'],
          ['Gilles Potvin, “Colin McPhee”, The Canadian Encyclopedia', 'https://www.thecanadianencyclopedia.ca/en/article/colin-mcphee-emc'],
          ['Douglas Young, “Colin McPhee’s Music: (II) ‘Tabuh-Tabuhan’”, Tempo 159 (1986)', 'https://www.cambridge.org/core/journals/tempo/article/abs/colin-mcphees-music-ii-tabuhtabuhan/2B4F4CFD9CB2AED5BF86F8039745C1D6'],
          ['Boosey & Hawkes, The Prince of the Pagodas', 'https://www.boosey.com/cr/music/Benjamin-Britten-The-Prince-of-the-Pagodas/5460'],
          ['Australian Music Centre, Sun Music III', 'https://www.australianmusiccentre.com.au/work/sculthorpe-peter-sun-music-iii'],
          ['Faber Music, “Sixty years of Sculthorpe’s Sun Music” (2025)', 'https://www.fabermusic.com/news/sixty-years-of-sculthorpes-sun-music23012025'],
          ['Wikipedia, “Colin McPhee” (second-hand, for the instruments of Tabuh-Tabuhan)', 'https://en.wikipedia.org/wiki/Colin_McPhee']],
  'inside': 'From inside the tradition: I Wayan Sudirana, Institut Seni Indonesia Denpasar.',
  'prot': 'The 1928 discs and McPhee’s films sat in Western collections; the Bali 1928 project exists to return them to Bali, and its own site is the authorised place to hear them. Gendér wayang accompanies the shadow play: listen and discuss, with no imitation task unless a specialist advises it. Whether McPhee studied with Lotring in person is not established, so the card does not say so.',
  'review': 'not yet', 'garden': ''},

 {'id': 'noh', 'n': 'E10a', 't': 'A nō play becomes an English church parable', 'kind': 'Emulation of a drama and its way of performing',
  'y': 1956, 'd': '1956',
  'contact': 'February 1956, Japan: Britten and Peter Pears saw the nō play Sumidagawa twice.',
  'dates': 'Britten, Curlew River: written January to 26 March 1964; first performed 13 June 1964, Orford Church, Suffolk.',
  'trad': 'Nō theatre of Japan; the play Sumidagawa, by Jūrō Motomasa',
  'find': 'Noh No Japan Japanese Sumidagawa Britten Curlew River Kanze theatre',
  'hear': [{'u': YT + '2KxqEBUsttM', 't': 'Sumidagawa, nō chant, sung by the Kanze School', 'label': 'contemporary practice',
            'note': 'The voices only, without flute or drums. The singers are not named, and the standing of the channel (Noh-Theatre Music LAB) is not confirmed.'},
           {'u': YT + 'lBl6FGVuFQo', 't': 'Nôgaku Theatre (UNESCO)', 'label': 'contemporary practice',
            'note': 'UNESCO’s own film about nō and kyōgen in general, not this play. Performers are not named.'}],
  'nohear': [{'t': 'A full staged Sumidagawa by a named company on its own channel: no suitable source located yet.'}],
  'happened': 'In February 1956 the English composer Benjamin Britten and Peter Pears visited Japan and twice saw Sumidagawa, a nō play by Jūrō Motomasa. In the play a ferryman on the Sumida River takes aboard a mother from Kyoto who is searching for her kidnapped son. At a memorial on the far bank she learns that the child buried there is hers. Britten and Pears did not understand everything, but two years later Britten wrote of “the impact made on me by Japanese theatre … above all the Noh plays”. In 1964 he and the writer William Plomer, who had lived in Japan, retold the story as Curlew River.',
  'crossed': 'Not the tunes: Curlew River opens and closes with plainsong. What crossed over was a way of performing. **Texture**: there is no conductor, and the chief technique is heterophony, in which the players sound versions of one line together. **Tone colour**: seven instruments; the flute stands for the Madwoman and the horn for the Ferryman; the organ’s note-clusters come from the shō, a Japanese mouth organ that Britten met on the same visit. **Structure**: monks enter in procession and robe as the characters, and the cast is all male, “following Japanese and English medieval traditions”. The setting became a church by a Fenland river, and the work is explicitly Christian.',
  'today': 'The schools of nō, including the Kanze School heard here; the National Noh Theatre, founded in 1983. Named actors of today: to add with specialist advice.',
  'works': [{'l': 'pwopera', 'w': 'Curlew River, Op. 71: “I am the ferryman”'}],
  'src': [['Britten Pears Arts, “Curlew River”', 'https://brittenpearsarts.org/music/curlew-river'],
          ['Britten Pears Arts, on William Plomer and Curlew River', 'https://brittenpearsarts.org/news/archive-treasures-william-plomer-curlew-river-and-a-gift-of-japanese-prints'],
          ['Holly Baker, Opera Now / Gramophone, 15 November 2024', 'https://gramophone.co.uk/opera-now/features/article/britten-s-curlew-river-how-japanese-noh-theatre-inspired-a-modern-opera-masterpiece'],
          ['UNESCO Intangible Cultural Heritage, “Nôgaku Theatre”', 'https://ich.unesco.org/en/RL/nogaku-theatre-00012'],
          ['Wikipedia, “Curlew River”, citing Warrack 1964 and Alexander 1988 (second-hand)', 'https://en.wikipedia.org/wiki/Curlew_River']],
  'inside': 'From inside the tradition: the Kanze School’s recording and its notes; UNESCO’s entry for Nôgaku, nominated by Japan. To read: Mikiko Ishii (2005) on Sumidagawa and Curlew River.',
  'prot': 'Listen and compare; no imitation task. The first-performance date follows Britten Pears Arts, the composer’s own archive (13 June 1964); Gramophone gives 12 June. The age of the play and the make-up of the nō ensemble were not confirmed in a source that was read, so the card leaves them out.',
  'review': 'not yet', 'garden': ''},

 {'id': 'gagaku', 'n': 'E10b', 't': 'Gagaku in a French score', 'kind': 'Emulation, after a visit and the study of books and recordings',
  'y': 1962, 'd': '1962',
  'contact': 'Summer 1962: Messiaen visited Japan and bought books and recordings of gagaku.',
  'dates': 'Messiaen, Sept haïkaï: composed 1962; first performed 30 October 1963, Paris.',
  'trad': 'Gagaku, music and dance handed down at the Japanese imperial court',
  'find': 'Gagaku Japan Japanese court Messiaen Sept haïkaï haikai shō sho hichiriki',
  'hear': [{'u': YT + '5OA8HFUNfIk', 't': 'Gagaku (UNESCO)', 'label': 'contemporary practice',
            'note': 'UNESCO’s film for the 2009 inscription. UNESCO names the Music Department of the Imperial Household Agency as the bearers of gagaku; that they are the musicians in this film is likely but not confirmed.'},
           {'u': YT + '3-or5I573D4', 't': 'Reigakusha: Gagaku & Bugaku, at Japan Society, New York', 'label': 'contemporary practice',
            'note': 'A named ensemble, on the presenter’s own channel.'}],
  'happened': 'Gagaku joins ancient Japanese song and dance with music and dance that came from China and Korea from about the fifth century. It took its form by about the tenth century and has been handed down under the patronage of the Imperial Family. In summer 1962 the French composer Olivier Messiaen visited Japan with the pianist Yvonne Loriod, and bought books and recordings of gagaku. That year he wrote Sept haïkaï, seven pieces for piano and small orchestra. The fourth is called “Gagaku”. In the score he called gagaku “the noble music of 7th century Japan”: those are his words, not the Imperial Household Agency’s dating.',
  'crossed': '**Tone colour** and **texture**: Messiaen rebuilt the layers of the ensemble with Western instruments. Eight violins, played near the bridge without vibrato, stand in for the shō, a mouth organ. Trumpet, two oboes and cor anglais together take the melody of the hichiriki, a double-reed pipe. Four percussionists answer the kakko, taiko and shōko. **Pitch**: the shō’s five-note chords became dense clusters of eight notes, and the heterophony of the original is partly lost. Whether Messiaen heard gagaku live in 1962 is not established. Gagaku itself continues, with public recitals at the Imperial Palace since 1956.',
  'today': 'The Music Department of the Imperial Household Agency, whose court musicians’ gagaku was designated an Important Intangible Cultural Property in 1955; Reigakusha, a gagaku ensemble.',
  'works': [{'l': 'pwconcerto', 'w': 'Sept haïkaï: IV. “Gagaku”'},
            {'l': 'pwsym', 'w': 'Turangalîla-Symphonie', 'ring': False, 'note': 'Messiaen was in Japan while Seiji Ozawa rehearsed this work.'}],
  'src': [['Imperial Household Agency, “Gagaku”', 'https://www.kunaicho.go.jp/e-culture/gagaku.html'],
          ['UNESCO Intangible Cultural Heritage, “Gagaku”', 'https://ich.unesco.org/en/RL/gagaku-00265'],
          ['IRCAM, Sept haïkaï', 'https://brahms.ircam.fr/work/sept-haikai'],
          ['Luigi Antonio Irlandini, “Gagaku, de Olivier Messiaen”, Per Musi 25 (2012)', 'https://periodicos.ufmg.br/index.php/permusi/article/download/40107/30722/130037'],
          ['Stephen Jones, “Messiaen in Japan” (2020), after Hill & Simeone 2005 (second-hand)', 'https://stephenjones.blog/2020/12/29/messiaen-japan/'],
          ['Les Percussions de Strasbourg, on Sept haïkaï (Messiaen’s score note)', 'https://percussionsdestrasbourg.com/en/soixante-ans/messiaen-olivier-7-haikai-2']],
  'inside': 'From inside the tradition: the Imperial Household Agency’s own account of gagaku.',
  'prot': 'Listening and comparing are fine; no imitation task. Messiaen’s “7th century” is quoted as his words. In the Garden the work sits in “The concerto after 1945” because the piano is the soloist; it is not a concerto by name.',
  'review': 'not yet', 'garden': ''},

 {'id': 'hindustani', 'n': 'E11', 't': 'Hindustani music and the minimalists', 'kind': 'Study, along two separate lines; later, collaboration',
  'y': 1965, 'd': 'c.1965 and 1970',
  'contact': 'Paris, 1964 or 65: Philip Glass worked for Ravi Shankar and Alla Rakha. 1970: Pandit Pran Nath first appeared in the West.',
  'dates': 'Riley, In C, first performed 1964: before either contact. Glass, Einstein on the Beach, 1976. Shankar and Glass, Passages, 1990.',
  'trad': 'Hindustani music, the classical music of North India: Ravi Shankar (sitar), Alla Rakha (tabla), Pandit Pran Nath (voice)',
  'find': 'India Indian Hindustani raga tala sitar tabla Ravi Shankar Alla Rakha Pran Nath Glass Riley La Monte Young Zazeela minimalism Passages',
  'hear': [{'u': YT + 'dZ1X-xeI8VY', 't': '“Dhun”: Ravi Shankar, sitar; Alla Rakha, tabla; Kamala Chakravarti, tambura', 'label': 'historical recording',
            'note': 'The two musicians Glass worked for (Warner Classics; ℗ 1968).'}],
  'nohear': [{'t': 'Pandit Pran Nath: no authorised recording located yet. The MELA Foundation, run by his disciples, is the place to ask for a link it approves.', 'u': 'https://melafoundation.org/ppn2pbio.htm', 'ut': 'MELA Foundation: Pandit Pran Nath ↗'}],
  'happened': 'Two meetings. In Paris in 1964 or 65 the young American Philip Glass was hired to write down Ravi Shankar’s music for a film, so that Western musicians could play it. When he added bar lines, the tabla player Alla Rakha kept saying “No, no, no”. In 1970 the singer Pandit Pran Nath, of the Kirana gharana, first appeared in the West. The composers La Monte Young and Terry Riley and the light artist Marian Zazeela became his first American disciples; Riley studied with him in New Delhi that year. Minimalism had already begun: Riley’s In C was first performed in 1964. These teachers shaped how it developed, not how it started.',
  'crossed': '**Duration**: Glass rubbed out all his bar lines and then saw “a cycle of 16 notes that kept coming up”. Later he learned it was called a taal. Working with Shankar and Alla Rakha he found repeating structures that change slowly and gradually. This was study, face to face, with the teachers named. Later it ran both ways: on the album Passages (1990) Shankar and Glass each arranged themes written by the other. What Pran Nath’s teaching changed in the music of Young and Riley has not yet been sourced for this card.',
  'today': 'Anoushka Shankar, sitar, Ravi Shankar’s daughter, who is in the Garden; the Kirana Center for Indian Classical Music in New York, founded by Pandit Pran Nath, where Jung Hee Choi has taught since 2007.',
  'works': [{'l': 'minimalism', 'w': 'Einstein on the Beach (Knee Play 1)', 'note': 'Written eleven years after the work in Paris.'},
            {'l': 'globalfusion', 'w': 'Passages: “Ragas in Minor Scale”', 'note': 'The collaboration: each composer arranged the other’s themes.'},
            {'l': 'minimalism', 'w': 'In C', 'ring': False, 'note': 'First performed in 1964, six years before Riley studied with Pran Nath. It is not a result of this encounter.'},
            {'l': 'globalfusion', 'w': 'Traces of You', 'ring': False, 'note': 'Anoushka Shankar, today.'}],
  'src': [['Philip Glass, “When Philip Glass Met Ravi Shankar”, RBMA Daily (2014): his own account', 'https://daily.redbullmusicacademy.com/2014/02/when-philip-glass-met-ravi-shankar'],
          ['IRCAM, Philip Glass', 'https://ressources.ircam.fr/philip-glass'],
          ['IRCAM, Terry Riley', 'https://brahms.ircam.fr/en/terry-riley'],
          ['MELA Foundation, biography of Pandit Pran Nath', 'https://melafoundation.org/ppn2pbio.htm'],
          ['MELA Foundation, Kirana Center', 'https://melafoundation.org/kirana.htm'],
          ['Wikipedia, “Passages (Ravi Shankar and Philip Glass album)” (second-hand)', 'https://en.wikipedia.org/wiki/Passages_(Ravi_Shankar_and_Philip_Glass_album)'],
          ['Wikipedia, “Ravi Shankar” (second-hand)', 'https://en.wikipedia.org/wiki/Ravi_Shankar']],
  'inside': 'From inside the lineage: the MELA Foundation, run by Pandit Pran Nath’s disciples. Philip Glass’s account is his own.',
  'prot': 'This card shows study and collaboration, and says so. Ravi Shankar was an instrumentalist and Pran Nath a singer of the Kirana gharana: two lineages, not “Indian music” in general. No imitation task. The minimalism lantern is ringed for Glass’s work only; In C is cross-linked with its date. Two MELA pages give different years for the founding of the Kirana Center, so the card gives none.',
  'review': 'not yet', 'garden': ''},

 {'id': 'novembersteps', 'n': 'E12', 't': 'November Steps: biwa and shakuhachi with orchestra', 'kind': 'Composer-led, with collaboration',
  'y': 1967, 'd': '1967',
  'contact': '9 November 1967, New York: the first performance is itself the meeting. A step before it: Eclipse (1966), for the same two players.',
  'dates': 'Takemitsu, Eclipse, 1966; November Steps, composed and first performed 1967.',
  'trad': 'Biwa and shakuhachi of Japan: Kinshi Tsuruta and Katsuya Yokoyama',
  'find': 'Japan Japanese Takemitsu November Steps biwa shakuhachi Tsuruta Yokoyama Ozawa',
  'hear': [{'u': YT + 'R1R5qisVtWo', 't': '“San An”: Katsuya Yokoyama, shakuhachi', 'label': 'historical recording',
            'note': 'One of the two first performers in his own solo repertoire (label upload; album and date not confirmed).'}],
  'nohear': [{'t': 'Kinshi Tsuruta in her own repertoire: no suitable source located yet. She is heard in November Steps, below.'}],
  'happened': 'November Steps was commissioned by the New York Philharmonic for its 125th anniversary. The Japanese composer Toru Takemitsu wrote it for two soloists: Kinshi Tsuruta, biwa, and Katsuya Yokoyama, shakuhachi. The year before, he had written Eclipse for the same two instruments, his first concert work for traditional Japanese instruments. On 9 November 1967 the two players gave the first performance in New York, with the Philharmonic under Seiji Ozawa. A New York Times review found the Japanese-only passages “without meaning to these Western ears”. A performance in Osaka in 1970 was reported to have had a fifteen-minute ovation.',
  'crossed': 'Here the gate opens from the other side: a Japanese composer brings two Japanese instruments, and two of their masters, into the orchestra. **Tone colour**: Takemitsu wrote that he wanted “to show as great a difference between the two traditions without blending them”. **Structure**: a set of eleven variations; “dan” means “step”. The soloists play in their own traditions, and both are credited by name. The instruments are modern as well as old: Tsuruta developed her own form of the Satsuma biwa, with more frets.',
  'today': 'Students of Kinshi Tsuruta named in the sources: Junko Ueda, Yukio Tanaka and Yoshiko Sakata. Katsuya Yokoyama founded the International Shakuhachi Training Centre at Bisei, Okayama, in 1988.',
  'works': [{'l': 'pwconcerto', 'w': 'November Steps', 'note': 'With both first performers.'},
            {'l': 'pwsym', 'w': 'Requiem for Strings', 'ring': False, 'note': 'Takemitsu, ten years earlier.'}],
  'src': [['IRCAM, November Steps', 'https://brahms.ircam.fr/works/work/28840/'],
          ['University of Arizona, “Premieres across history”: November Steps', 'https://sites.google.com/arizona.edu/premieresacrosshistory/the-premieres/november-steps-takemitsu'],
          ['Wikipedia, “November Steps”, quoting Takemitsu, Confronting Silence, and citing Grove (second-hand)', 'https://en.wikipedia.org/wiki/November_Steps'],
          ['Wikipedia, “Kinshi Tsuruta” (second-hand)', 'https://en.wikipedia.org/wiki/Kinshi_Tsuruta'],
          ['Wikipedia, “Katsuya Yokoyama” (second-hand)', 'https://en.wikipedia.org/wiki/Katsuya_Yokoyama']],
  'inside': 'From inside the tradition: Takemitsu’s own essay, read at second hand.',
  'prot': 'This card shows agency from inside a tradition. Do not call the instruments “ancient” without saying they are also modern. Being Japanese did not make Takemitsu a player of these instruments: he wrote for two specific masters. Listen; do not imitate.',
  'review': 'not yet', 'garden': ''},

 {'id': 'ewe', 'n': 'E13', 't': 'Ewe drumming, Gideon Alorwoyie and Steve Reich', 'kind': 'Study',
  'y': 1970, 'd': '1970',
  'contact': 'Summer 1970, University of Ghana: daily lessons with Gideon Alorwoyie.',
  'dates': 'Reich, It’s Gonna Rain, 1965: phasing came first. Drumming, written autumn 1970 to autumn 1971; first performed 3 December 1971, New York.',
  'trad': 'Drumming of the Anlo-Ewe people, Volta Region, Ghana',
  'find': 'Ghana Ewe Anlo drumming Africa African Agbadza Gahu Alorwoyie Reich Drumming phasing',
  'hear': [{'u': YT + 'Vmv0Yw8Ng0E', 't': 'Gideon Alorwoyie: “Linguistic Meaning in Anlo-Ewe Drum Patterns of Agbadza”', 'label': 'contemporary practice',
            'note': 'A workshop: the man who taught Reich plays and explains the dance Reich learned first. Uploaded in 2017 by The Rhythm Project, not his own channel.'}],
  'happened': 'In the summer of 1970 the American composer Steve Reich went to Ghana to study drumming. At the University of Ghana he took daily lessons from Gideon Alorwoyie, who was in residence with the Ghana Dance Ensemble, and recorded each lesson. Alorwoyie, from Anlo-Afiadenyigba in the Volta Region, was chief master drummer of the Ghana National Dance Ensemble from 1967 to 1984. Reich began with Agbadza, then Gahu. Illness cut the stay short. Between the autumn of 1970 and the autumn of 1971 he composed Drumming, first performed in New York on 3 December 1971.',
  'crossed': 'Less than you might think, and Reich said so. He had found phasing in 1965, five years before the trip. Asked what Ghana gave him, he wrote: “The answer is confirmation.” **Duration**: Drumming uses one basic rhythmic pattern throughout, in a twelve-beat bar. **Tone colour**: tuned bongos, marimbas and glockenspiels, with voices, whistling and piccolo, not Ewe drums. Reich called imitating the sound of another music “the least interesting form of influence”. Ewe drummers also use the drums to speak: their patterns carry poetry, history and religious texts.',
  'today': 'Gideon Foli Alorwoyie, professor at the University of North Texas, where he directs the African Percussion Ensemble.',
  'works': [{'l': 'minimalism', 'w': 'Drumming: Part I'},
            {'l': 'minimalism', 'w': 'It’s Gonna Rain', 'ring': False, 'note': '1965: phasing came first.'}],
  'src': [['Steve Reich, Writings on Music (excerpts): his own account', 'https://music.arts.uci.edu/abauer/Cross-Cultural/readings/Excerpts_Reich-writings-on-music.pdf'],
          ['stevereich.com, Drumming', 'https://stevereich.com/composition/drumming/'],
          ['University of North Texas, Gideon F. Alorwoyie', 'https://music.unt.edu/people/gideon-alorwoyie'],
          ['Wikipedia, “Drumming (Reich)” (second-hand, for the twelve-beat bar)', 'https://en.wikipedia.org/wiki/Drumming_(Reich)']],
  'inside': 'From inside the tradition: Gideon Alorwoyie’s own faculty page and workshop.',
  'prot': 'Name the people precisely: Anlo-Ewe, Volta Region, Ghana, not “African drumming”. Reich’s essay title of 1971 says “Ewe Tribe”: his period wording. He spelt his teacher’s name “Alorworye”; the card uses the musician’s own spelling. Agbadza was historically music of war: classes can study notated bell patterns as rhythm, but should not stage the dance as their own.',
  'review': 'not yet', 'garden': ''},
]
HELD = {'E4': 'Cuban contradanza and habanera: the research says not ready (most specifics second-hand, dates conflict, players unnamed).',
        'E14': 'Banda-Linda horn music and Ligeti: the research says not ready (recording unverified, players unnamed, ritual associations, no inside source).'}

FIELDS = ['id', 'n', 't', 'kind', 'y', 'd', 'contact', 'dates', 'trad', 'find', 'hear', 'happened', 'crossed', 'today', 'works', 'src', 'inside', 'prot', 'review', 'garden']
for e in ENCOUNTERS:
    for f in FIELDS: assert f in e and (e[f] or f == 'garden'), (e['id'], f)
    for part in ('happened', 'crossed'):
        n = len(e[part].replace('**', '').split()); assert n <= 115, (e['id'], part, n)


def j(x): return json.dumps(x, ensure_ascii=False, separators=(',', ':'))


def close_of(s, i, o='[', c=']'):
    depth, k, ins = 0, i, False
    while True:
        ch = s[k]
        if ins:
            if ch == '\\': k += 2; continue
            if ch == '"': ins = False
        elif ch == '"': ins = True
        elif ch == o: depth += 1
        elif ch == c:
            depth -= 1
            if depth == 0: return k
        k += 1


# ================================================================ 1. gx_data.js
def patch_data():
    P = R / 'gx_data.js'; s = P.read_text(encoding='utf-8'); s0 = s

    def works_span(nid):
        i = s.index('{"id":"%s",' % nid, s.index('"nodes":[')); w = s.index('"works":[', i) + len('"works":'); return w, close_of(s, w)

    def media_span(nid):
        a = s.index('"full":{'); i = s.index('"%s":{' % nid, a) + len('"%s":' % nid); e = close_of(s, i, '{', '}')
        f = s.index('"media":[', i) + len('"media":'); assert f < e, (nid, 'media not inside the lantern'); return f, close_of(s, f)

    def append(a, b, item): return s[:b] + ('' if s[a + 1:b].strip() == '' else ',') + j(item) + s[b:]
    added = 0
    for nid, title, comp, date, url, note in NEW_WORKS:
        a, b = works_span(nid)
        if j(title) in s[a:b]: continue
        s = append(a, b, [title, comp, date, False]); a, b = works_span(nid); nworks = len(json.loads(s[a:b + 1]))
        a, b = media_span(nid)
        for _ in range(nworks - 1 - len(json.loads(s[a:b + 1]))): s = append(a, b, []); a, b = media_span(nid)
        s = append(a, b, [url, '', note]); added += 1
    tagged = 0
    for name, tag in NEW_TAGS.items():
        t0 = s.index('"TAGS":{'); t1 = close_of(s, t0 + 7, '{', '}')
        if (j(name) + ':[') in s[t0:t1]: continue
        i = t0 + len('"TAGS":{'); s = s[:i] + j(name) + ':' + j(tag) + ',' + s[i:]
        p0 = s.index('"PEOPLE":{'); p1 = close_of(s, p0 + 9, '{', '}')
        if (j(tag[2]) + ':') not in s[p0:p1]: i = p0 + len('"PEOPLE":{'); s = s[:i] + j(tag[2]) + ':' + j(NEW_PEOPLE[tag[2]]) + ',' + s[i:]
        tagged += 1
    blob = '"encounters":' + j(ENCOUNTERS)
    if '"encounters":[' in s:
        a = s.index('"encounters":['); b = close_of(s, a + len('"encounters":')); s = s[:a] + blob + s[b + 1:]
    else:
        OLD = '}],"nodes":[{"id":"opera"'; assert s.count(OLD) == 1, ('events/nodes anchor', s.count(OLD))
        s = s.replace(OLD, '}],' + blob + ',"nodes":[{"id":"opera"')
    # verify before writing: parses, arrays aligned, every work reference resolves, every composer tagged
    obj, _ = json.JSONDecoder().raw_decode(s[s.index('{"DATA"'):])
    N = {n['id']: n for n in obj['DATA']['nodes']}; F = obj['ATLAS']['full']
    for nid, title, comp, date, url, note in NEW_WORKS:
        i = [w[0] for w in N[nid]['works']].index(title); assert F[nid]['media'][i][0] == url, (nid, title, 'media not at the work index')
        assert comp in obj['TAGS'], comp; pid = obj['TAGS'][comp][2]; assert pid in obj['PEOPLE'], pid
    for e in obj['DATA']['encounters']:
        for w in e['works']:
            if 'l' in w: assert w['l'] in N and any(x[0] == w['w'] for x in N[w['l']]['works']), (e['id'], w)
    assert len(obj['DATA']['encounters']) == len(ENCOUNTERS)
    if s != s0: P.write_text(s, encoding='utf-8')
    print('encounters.py data: %d encounters, %d works added, %d composers tagged%s' % (len(ENCOUNTERS), added, tagged, '' if s != s0 else ' (no change)'))


# ================================================================ 2. src/template.html
MARK = '/* encounters (6 Dec 2026) */'

CSS = r"""
/* ---- Encounters (6 Dec 2026): the garden wall, its gates, and the card. One colour means "beyond the wall"; the arch and the words carry the meaning. ---- */
:root{--enc:#9fd4e8;--enchi:#d9eff7}
#map #encwall .enc-wall{stroke:#ece2c8;stroke-opacity:.26;stroke-width:2.2px;stroke-dasharray:6 1;vector-effect:non-scaling-stroke;fill:none;pointer-events:none}
#map #encwall .enc-cap{stroke:#ece2c8;stroke-opacity:.4;stroke-width:1px;vector-effect:non-scaling-stroke;fill:none;pointer-events:none}
#map #encwall .encg{cursor:pointer;outline:none}
#map #encwall .encg .hitc{fill:#000;fill-opacity:0}
#map #encwall .enc-arch{fill:#0b0906;stroke:var(--enc);stroke-width:1.3;stroke-linejoin:round;stroke-linecap:round}
#map #encwall .enc-leaf{stroke:var(--enc);stroke-opacity:.55;stroke-width:.8}
#map #encwall .enc-sill{stroke:var(--enc);stroke-width:1.3;stroke-linecap:round}
#map #encwall .enc-n{font:600 7.4px Outfit,sans-serif;fill:var(--enchi);text-anchor:middle;pointer-events:none}
#map #encwall .encg:hover .enc-arch,#map #encwall .encg:focus-visible .enc-arch{stroke:var(--enchi);fill:#16252b}
#map #encwall .encg:focus-visible .enc-sill{stroke:var(--enchi)}
#map #encwall .encg.on .enc-arch{fill:var(--enc);fill-opacity:.9;stroke:var(--enchi)} #map #encwall .encg.on .enc-leaf{display:none} #map #encwall .encg.on .enc-sill{stroke:var(--enchi)}
#map.focus #encwall .encg:not(.on){opacity:.4} body.nzon #map #encwall{opacity:.25;pointer-events:none}
#map #evlayer.enc .ev-line{stroke:var(--enc);stroke-opacity:.6}
#map #evlayer.enc .ev-link{stroke:var(--enc);stroke-opacity:.85;stroke-width:.6;stroke-dasharray:3.2 1.1 .5 1.1}
#map #evlayer.enc .ev-ring{stroke:var(--enc);stroke-width:.8}
#res .xres small{color:var(--enc)}
.enc-note{font-size:12.5px;line-height:1.5;color:var(--ivory);background:#0f171b;border-left:2px solid var(--enc);border-radius:0 8px 8px 0;padding:9px 12px;margin:14px 0}
.enc-note b{color:var(--enc);font-weight:500} .enc-note a{color:var(--enchi)}
.sheet .enc-note{margin:10px 0 14px}
.sheet .enc-b small{color:var(--enc)} .sheet h3.enc-sh{margin-top:4px} .sheet h3.enc-sh + .lnote{margin-top:0}
aside .enc-k{color:var(--enc)}
aside .enc-trad{color:var(--ivory);margin:2px 0 10px;font-size:14px}
aside dl.enc-facts{display:grid;grid-template-columns:max-content 1fr;gap:5px 14px;margin:0 0 4px;font-size:13px;line-height:1.45}
aside dl.enc-facts dt{font-size:10.5px;letter-spacing:1.6px;text-transform:uppercase;color:var(--muted);padding-top:2px}
aside dl.enc-facts dd{margin:0}
aside h3.enc-h{display:flex;align-items:center;gap:10px;color:var(--enc)}
aside h3.enc-h i{flex:none;display:inline-flex;align-items:flex-end;justify-content:center;width:19px;height:23px;padding-bottom:1px;box-sizing:border-box;border:1px solid var(--enc);border-bottom-width:2px;border-radius:10px 10px 0 0;font:500 12px Outfit,sans-serif;letter-spacing:0;font-style:normal;color:var(--enchi)}
aside p.enc-x{margin:0 0 9px}
aside .enc-hear{margin:0 0 12px}
aside .enc-hear a.enc-rec{color:var(--goldhi);text-decoration:none;border-bottom:1px solid #5d5546;font-size:15px} aside .enc-hear a.enc-rec:hover{border-color:var(--gold)}
aside .enc-lab{display:inline-block;font-size:10.5px;letter-spacing:1.2px;text-transform:uppercase;color:var(--enc);border:1px solid #33525e;border-radius:9px;padding:0 8px;margin:5px 0 3px}
aside .enc-hear p,aside .enc-none{font-size:13px;color:var(--muted);margin:2px 0 0}
aside .enc-none{margin:0 0 8px;padding-left:12px;border-left:1px dotted #5d5546}
aside ul.enc-works{list-style:none;padding:0;margin:0} aside ul.enc-works li{margin:0 0 13px}
aside ul.enc-works b{font-weight:500;color:var(--ivory)} aside ul.enc-works .by{display:block;font-size:12.5px;color:var(--muted)}
aside ul.enc-works .wn{font-size:12.5px;margin:2px 0;color:var(--ivory)}
aside ul.enc-works .acts button{all:unset;cursor:pointer;font-size:12px;border:1px solid #33525e;border-radius:12px;padding:1px 10px;color:var(--enchi)} aside ul.enc-works .acts button:hover{border-color:var(--enc)}
aside ul.enc-works .acts button:focus-visible{outline:2px solid var(--enchi);outline-offset:2px}
aside .enc-also{font-size:10.5px;letter-spacing:1.6px;text-transform:uppercase;color:var(--muted);margin:18px 0 8px}
aside .enc-today{margin:16px 0 0;padding:10px 12px;border:1px solid #3a3222;border-radius:10px;background:#15120b;font-size:13.5px} aside .enc-today small{display:block;font-size:10.5px;letter-spacing:1.6px;text-transform:uppercase;color:var(--gold);margin-bottom:3px}
aside details.enc-t ul.src{padding-left:18px;font-size:13px} aside details.enc-t ul.src li{margin-bottom:5px}
aside details.enc-t p{font-size:13px} aside details.enc-t .enc-rev{color:var(--enc)}
aside .enc-on{margin:14px 0;padding:9px 12px;border-left:2px solid var(--enc);background:#0f171b;border-radius:0 8px 8px 0;font-size:13.5px}
aside .enc-on small{display:block;font-size:10.5px;letter-spacing:1.6px;text-transform:uppercase;color:var(--enc);margin-bottom:3px} aside .enc-on p{margin:3px 0} aside .enc-on .lk-b{color:var(--enchi)} aside .enc-on em{font-style:normal;color:var(--muted);font-size:12.5px}
"""

JS = MARK + r"""
/* ---------- Encounters: gates in the garden wall, where Western art music met another tradition. Every card is written from published sources; the notice below is shown on every card, on the lens and in the Guide. ---------- */
const ENC_NOTICE = __NOTICE__;
const ENCX = B[2] - 16, ENCL = (D.encounters || []).filter(e => !e.hidden).map(e => { const key = 'enc-' + e.id;
  (e.works || []).forEach(w => { if (w.l) w.i = N[w.l] ? (N[w.l].works || []).findIndex(x => x[0] === w.w) : -1; });
  const to = [...new Set((e.works || []).filter(w => w.l && w.ring !== false && w.i >= 0 && LAY.nodes[w.l]).map(w => w.l))];
  const E = {id: key, enc: true, slug: e.id, y: e.y, d: e.d, t: e.t, to, src: e, find: [e.t, e.trad, e.kind, e.find || ''].join(' ')}; EVENTS[key] = E; return E; }).sort((a, b) => a.y - b.y);
const ENC_SET = new Set(); ENCL.forEach(E => E.to.forEach(i => ENC_SET.add(i)));
const gWall = document.createElementNS(SVGNS, 'g'); gWall.setAttribute('id', 'encwall'); cam.insertBefore(gWall, cam.querySelector(':scope > .fm'));      /* under the lanterns, so a lit lantern’s name is never covered by a gate */
{ const mk = (t, a, par = gWall) => { const z = document.createElementNS(SVGNS, t); for (const k in a) z.setAttribute(k, a[k]); par.appendChild(z); return z; };
  mk('line', {class: 'enc-wall', x1: ENCX, x2: ENCX, y1: LAY.ground, y2: LAY.present - 6}); mk('path', {class: 'enc-cap', d: `M${ENCX - 2.6},${LAY.present - 6}H${ENCX + 2.6}M${ENCX - 2.6},${LAY.ground}H${ENCX + 2.6}`});
  ENCL.forEach(E => { E.wy = yOfYear(E.y); const g = mk('g', {class: 'encg', tabindex: 0, role: 'button', 'aria-label': `Encounter: ${E.t}, ${E.d}. A gate in the garden wall.`}); g.dataset.enc = E.slug; E.g = g;
    g.innerHTML = '<rect class="hitc" x="-8" y="-9" width="16" height="18"/><path class="enc-arch" d="M-3.6,5.2V-1.6A3.6,3.6 0 0 1 3.6,-1.6V5.2"/><path class="enc-leaf" d="M0,-5V5.2"/><path class="enc-sill" d="M-5.4,5.2H5.4"/>'; }); }
const ENCC = [];      /* gates that would touch at this zoom stand as one numbered gate; come closer and they part. What is drawn depends only on the view and the open gate. */
for (let i = 0; i < 6; i++) { const z = document.createElementNS(SVGNS, 'g'); z.setAttribute('class', 'encg encc'); z.setAttribute('tabindex', 0); z.setAttribute('role', 'button'); z.style.display = 'none'; gWall.appendChild(z); ENCC.push(z);
  z.innerHTML = '<rect class="hitc" x="-9" y="-9" width="18" height="18"/><path class="enc-arch" d="M-5.4,5.2V-.6A5.4,5.4 0 0 1 5.4,-.6V5.2"/><path class="enc-sill" d="M-7.2,5.2H7.2"/><text class="enc-n" x="0" y="3.6"></text>'; }
function encSync() { const k = view.k, m = Math.max(.6, Math.min(1.15, k / .6)), sep = 11.5 * m / k, on = ekey && EVENTS[ekey] && EVENTS[ekey].enc ? EVENTS[ekey] : null, groups = [];
  ENCL.filter(E => E !== on).forEach(E => { const g = groups[groups.length - 1]; if (g && Math.abs(g[g.length - 1].wy - E.wy) < sep) g.push(E); else groups.push([E]); });
  const put = (g, y) => g.setAttribute('transform', `translate(${ENCX},${y}) scale(${m / k})`), clear = y => !on || Math.abs(y - on.wy) >= sep; let c = 0;      /* a gate that would touch the open gate steps back until it closes */
  groups.forEach(G => { const y = G.reduce((a, E) => a + E.wy, 0) / G.length; G.forEach(E => { E.g.style.display = G.length === 1 && clear(y) ? '' : 'none'; E.g.classList.remove('on'); put(E.g, E.wy); });
    if (G.length === 1 || !clear(y)) return; const z = ENCC[c++]; z._m = G; z.style.display = ''; z.lastChild.textContent = G.length; z.setAttribute('aria-label', `${G.length} encounters, ${G[0].y} to ${G[G.length - 1].y}. Come closer to open each gate.`); put(z, y); });
  for (; c < ENCC.length; c++) { const z = ENCC[c]; z.style.display = 'none'; z._m = null; z.lastChild.textContent = ''; z.removeAttribute('aria-label'); z.removeAttribute('transform'); }
  if (on) { on.g.style.display = ''; on.g.classList.add('on'); put(on.g, on.wy); } }
function encNear(G) { const gap = Math.min(...G.slice(1).map((E, i) => Math.abs(E.wy - G[i].wy))), k = Math.min(KMAX, Math.max(view.k * 1.6, 15 / Math.max(.5, gap))), cy = G.reduce((a, E) => a + E.wy, 0) / G.length;
  nav = null; flyTo(k, ENCX + 16 - (aw / 2) / k, cy); }
function encOpen(E, ev) { if (ev && ev.shiftKey) return; tip.style.display = 'none'; if (ekey === E.id && !document.body.classList.contains('pan')) showEvent(E.id); else showEvent(E.id, true); }      /* like an event mark: the first click pins, the second opens the card */
gWall.addEventListener('click', e => { const g = e.target.closest('.encg'); if (!g) return; e.stopPropagation(); if (moved) return; tip.style.display = 'none'; if (g._m) return encNear(g._m); encOpen(EVENTS['enc-' + g.dataset.enc], e); });
gWall.addEventListener('keydown', e => { const g = e.target.closest('.encg'); if (!g || (e.key !== 'Enter' && e.key !== ' ')) return; e.preventDefault(); e.stopPropagation(); if (g._m) return encNear(g._m); showEvent('enc-' + g.dataset.enc); });
gWall.addEventListener('mousemove', e => { const g = e.target.closest('.encg'); if (!g) return; const G = g._m, E = G ? null : EVENTS['enc-' + g.dataset.enc]; if (E && !ekey) previewYear(E.wy, E.d);
  tip.innerHTML = G ? `<small class="kick">∩ ${G.length} encounters · gates in the garden wall</small>${G.map(X => `<small><b>${X.t}</b> · ${X.d}</small>`).join('')}<small>click to come closer</small>`
    : `<small class="kick">∩ Encounter · a gate in the garden wall</small><b>${E.t}</b><small>${E.d} · ${E.src.kind}</small><small>${E.to.length ? 'click to see the lantern' + (E.to.length === 1 ? '' : 's') + ' holding a work it shaped; click again for the card' : 'click, then click again for the card'}</small>`;
  tip.style.display = 'block'; tip.style.left = Math.max(8, Math.min(innerWidth - 310, e.clientX - 300)) + 'px'; tip.style.top = (e.clientY + 16) + 'px'; });
gWall.addEventListener('mouseout', e => { if (e.relatedTarget && e.relatedTarget.closest && e.relatedTarget.closest('.encg') === e.target.closest('.encg')) return; tip.style.display = 'none'; if (!ekey) previewYear(null); });
function encNotice(parent, before) { const p = el('p', 'enc-note', null), m = ENC_NOTICE.match(/^(.*?\.)\s+(.*)$/), lead = m ? m[1] : '', rest = m ? m[2] : ENC_NOTICE; if (lead) { el('b', '', p, lead); p.append(' '); }
  rest.split(/([\w.+-]+@[\w-]+\.[\w.]*\w)/).forEach((s, i) => { if (i % 2) { const a = el('a', '', p, s); a.href = 'mailto:' + s; } else p.append(s); }); if (parent) parent.insertBefore(p, before || null); return p; }
function encRich(p, text) { String(text || '').split('**').forEach((s, i) => { if (!s) return; if (i % 2) el('b', '', p, s); else p.append(s); }); return p; }
function encExt(parent, href, text, cls) { const a = el('a', cls || '', parent, text); a.href = href; a.target = '_blank'; a.rel = 'noopener'; return a; }
function encCard(panel, key, ctx) { const E = EVENTS[key]; if (!E || !E.enc) return; const e = E.src; panel.textContent = ''; panel.scrollTop = 0;
  const x = el('button', 'x', panel, '×'); x.setAttribute('aria-label', 'Close'); x.addEventListener('click', ctx.close);
  el('div', 'k enc-k', panel, 'Encounter · beyond the wall'); el('h1', '', panel, e.t); el('p', 'enc-trad', panel, e.trad);
  const dl = el('dl', 'enc-facts', panel); [['Kind', e.kind], ['Gate', e.d], ['Contact', e.contact], ['Works', e.dates]].forEach(([a, b]) => { el('dt', '', dl, a); el('dd', '', dl, b); });
  encNotice(panel);
  const part = (n, t) => { const h = el('h3', 'enc-h', panel); el('i', '', h, n); h.append(t); };
  part(1, 'Hear it first');
  (e.hear || []).forEach(r => { const d = el('div', 'enc-hear', panel); encExt(d, r.u, r.t + ' ↗', 'enc-rec'); el('br', '', d); el('span', 'enc-lab', d, r.label); el('p', '', d, r.note); });
  (e.nohear || []).forEach(r => { const p = el('p', 'enc-none', panel, r.t); if (r.u) { p.append(' '); encExt(p, r.u, r.ut || 'Source ↗'); } });
  part(2, 'What happened'); encRich(el('p', '', panel), e.happened);
  part(3, 'What crossed over, and how'); String(e.crossed).replace(/([.”]) \*\*/g, '$1\n**').split('\n').forEach(s => encRich(el('p', 'enc-x', panel), s));      /* each element of music starts its own short paragraph */
  part(4, 'Then hear');
  const row = (ul, w) => { const li = el('li', '', ul), n = w.l && N[w.l], W = n && w.i >= 0 ? n.works[w.i] : null; el('b', '', li, W ? W[0] : w.t); el('span', 'by', li, W ? `${W[1]} · ${W[2]}` : `${w.by} · ${w.d}`); if (w.note) el('p', 'wn', li, w.note);
    const acts = el('div', 'acts', li), med = W ? (((G.ATLAS.full[w.l] || {}).media || [])[w.i] || []) : [w.u];
    if (W) { const b = el('button', '', acts, 'In the lantern: ' + n.t + ' ›'); b.type = 'button'; b.addEventListener('click', () => ctx.go(w.l)); }
    if (med[0]) encExt(acts, med[0], 'Listen ↗'); else el('span', 'pending', acts, 'No reliable recording yet'); if (w.x) encExt(acts, w.x[0], w.x[1]); };
  const main = (e.works || []).filter(w => w.ring !== false && (!w.l || w.i >= 0)), also = (e.works || []).filter(w => w.ring === false && w.i >= 0);
  if (main.length) { const ul = el('ul', 'enc-works', panel); main.forEach(w => row(ul, w)); }
  if (also.length) { el('p', 'enc-also', panel, 'Also in the Garden · not ringed for this encounter'); const ul = el('ul', 'enc-works', panel); also.forEach(w => row(ul, w)); }
  { const d = el('div', 'enc-today', panel); el('small', '', d, 'Today'); d.append(e.today); if (e.todayLink) { d.append(' '); encExt(d, e.todayLink[0], e.todayLink[1]); } }
  const t = el('details', 'sec enc-t', panel); el('summary', '', t, 'For teachers: sources, protocol and review');
  el('small', 'tp-k', t, 'Sources'); const ul = el('ul', 'src', t); (e.src || []).forEach(([a, u]) => { const li = el('li', '', ul); if (u) encExt(li, u, a + ' ↗'); else li.append(a); });
  el('p', '', t, e.inside); { const p = el('p', '', t); el('b', '', p, 'Protocol. '); p.append(e.prot + ' Recordings are linked, never copied or played in the page; each is labelled historical, reconstruction or contemporary practice.'); }
  el('p', 'enc-rev', t, 'Specialist review: ' + e.review + '.');
  el('p', 'pnote', panel, 'Links open in a new tab. Recordings belong to their owners and are linked, not copied.');
  el('p', 'respect', panel, 'This Garden is presented with respect for every musician and culture it includes. To raise a cultural concern or report an incorrect link, contact Justin Ossher, the creator of this Garden, at any time.'); }
function encOnCard(id) { if (!ENC_SET.has(id) || panel.querySelector('.enc-on')) return; const box = el('div', 'enc-on', null); el('small', '', box, 'Encounters · beyond the wall');
  ENCL.filter(E => E.to.includes(id)).forEach(E => { const p = el('p', '', box), b = el('button', 'lk-b', p, '∩ ' + E.t); b.type = 'button'; b.addEventListener('click', () => showEvent(E.id));
    p.append(' '); el('em', '', p, '(' + E.d + ') shaped a work here: ' + E.src.works.filter(w => w.l === id && w.ring !== false && w.i >= 0).map(w => w.w).join('; ') + '.'); });
  const at = [...panel.querySelectorAll('details.sec')].find(d => d.querySelector('summary') && d.querySelector('summary').textContent === 'Connections') || panel.querySelector('.respect'); if (at) panel.insertBefore(box, at); else panel.appendChild(box); }
function encSheetList(sheet) { el('h3', 'enc-sh', sheet, 'ENCOUNTERS · ' + ENCL.length); el('p', 'lnote', sheet, 'Gates in the garden wall: where Western art music met another tradition. Each opens at the year of first contact.');
  ENCL.forEach(E => { const b = el('button', 'enc-b', sheet, '∩ ' + E.t); el('small', '', b, E.d); b.onclick = () => { closeSheet(); showEvent(E.id); }; }); encNotice(sheet); }
window.__enc = {NOTICE: ENC_NOTICE, X: ENCX, list: ENCL, lanterns: ENC_SET, yOfYear};      /* for the suites */
"""

LENS_OLD = "dd: 'drawn from Aboriginal culture by others, now questioned'}];"
LENS_NEW = ("dd: 'drawn from Aboriginal culture by others, now questioned'},\n"
            "  {k: 'x', t: 'Encounters', c: '#9fd4e8', set: mapIds(ENC_SET), d: 'lanterns holding a work shaped by an encounter'}];      /* one ring style; fairness is judged in words on each card */")

GUIDE_OLD = "     ['Lenses ◎:', ' light the lanterns that answer one question (women composers, the Americas & Australia, oral & folk sources, Aboriginal and Torres Strait Islander music) or serve one NSW course, topic or route."
GUIDE_NEW = ("     ['Gates in the wall ∩:', ' the garden wall stands at the right-hand edge of the map. Each small arch in it is an encounter: a time when Western art music met another tradition, set at the year of first contact. Click a gate to see the lanterns holding a work it shaped; click it again, or use the pill, for its card. The card lets you hear the tradition first, then says what happened, what crossed over and how, and which works to hear next. An encounter shaped a work, not a whole form. The wall marks the edge of this map’s subject, not a border between peoples.'],\n"
             "     ['Lenses ◎:', ' light the lanterns that answer one question (women composers, the Americas & Australia, oral & folk sources, Aboriginal and Torres Strait Islander music, encounters) or serve one NSW course, topic or route.")


def patch_template():
    P = R / 'src/template.html'; t = P.read_text(encoding='utf-8')
    if MARK in t: print('encounters.py template: already applied'); return
    done, skipped = [], []

    def rep(name, old, new, must=False):
        nonlocal t
        n = t.count(old)
        if n != 1:
            assert BASE and not must and n == 0, ('anchor', name, n)
            skipped.append(name); return
        t = t.replace(old, new); done.append(name)

    # --- the map at rest (must apply on the pre-Nursery base too)
    rep('bounds', "const B = LAY.bounds;", "const B = LAY.bounds; B[2] += 30;      /* room for the garden wall and its gates (Encounters) */", True)
    rep('css', "#map #evlayer .ev-ring{fill:none;stroke:var(--goldhi);stroke-width:.6}", "#map #evlayer .ev-ring{fill:none;stroke:var(--goldhi);stroke-width:.6}" + CSS, True)
    rep('events copy', "const EVENTS = window.GardenCard.EVENTS, EVL = Object.values(EVENTS).sort((a, b) => a.y - b.y);",
        "const EVENTS = Object.assign({}, window.GardenCard.EVENTS), EVL = Object.values(EVENTS).sort((a, b) => a.y - b.y);      /* a copy: encounters join it below, and stay out of the events gutter and the lantern cards’ ‘Made possible by’ */", True)
    rep('block', "svg.addEventListener('mouseleave', () => { if (!ekey) previewYear(null); });",
        "svg.addEventListener('mouseleave', () => { if (!ekey) previewYear(null); });\n" + JS.replace('__NOTICE__', json.dumps(ENC_NOTICE, ensure_ascii=False)), True)
    rep('placeEvents', "function placeEvents() {", "function placeEvents() { encSync();", True)
    # --- opening a gate: the event drawing, from the right wall, in the one colour
    rep('ev class', "  gEvent.innerHTML = ''; const mk = (t, a) => { const z = document.createElementNS(SVGNS, t); for (const k in a) z.setAttribute(k, a[k]); gEvent.appendChild(z); return z; };",
        "  gEvent.innerHTML = ''; gEvent.setAttribute('class', e.enc ? 'enc' : ''); const mk = (t, a) => { const z = document.createElementNS(SVGNS, t); for (const k in a) z.setAttribute(k, a[k]); gEvent.appendChild(z); return z; };", True)
    rep('ev line', "  mk('line', {x1: B[0], x2: B[2], y1: e.wy, y2: e.wy, class: 'ev-line'});", "  mk('line', {x1: B[0], x2: e.enc ? ENCX : B[2], y1: e.wy, y2: e.wy, class: 'ev-line'});", True)
    rep('ev link', "mk('path', {d: `M${B[0] + 4},${e.wy} Q${p.x},${e.wy} ${p.x},${p.y}`, class: 'ev-link'})", "mk('path', {d: `M${e.enc ? ENCX - 4 : B[0] + 4},${e.wy} Q${p.x},${e.wy} ${p.x},${p.y}`, class: 'ev-link'})", True)
    rep('ev card', "  window.GardenCard.renderEvent(panel, id, {go:", "  (e.enc ? encCard : window.GardenCard.renderEvent)(panel, id, {go:", True)
    rep('ev frame', "ys = to.map(i => LAY.nodes[i].y).concat([e.wy]);", "ys = to.map(i => LAY.nodes[i].y).concat([e.wy]); if (e.enc) { xs.pop(); xs.push(ENCX + 10, ENCX - 150); }", True)
    rep('ev clear', "function clearEvent() { if (!ekey) return; ekey = null; gEvent.innerHTML = '';", "function clearEvent() { if (!ekey) return; ekey = null; gEvent.innerHTML = ''; gEvent.setAttribute('class', '');", True)
    rep('hit words', "html: `<b>${EVENTS[ekey].t}</b> made possible <b>${N[p.dataset.to].t}</b><small>click to travel there</small>`", "html: `<b>${EVENTS[ekey].t}</b> ${EVENTS[ekey].enc ? 'shaped a work in' : 'made possible'} <b>${N[p.dataset.to].t}</b><small>click to travel there</small>`")
    rep('crumb', "const steps = [['Garden', home], ['Events', () => openSheet('events', $('.rail button[data-sheet=events]'))], [EVENTS[ekey].t, () => showEvent(ekey)]];", "const steps = [['Garden', home], [EVENTS[ekey].enc ? 'Encounters' : 'Events', () => openSheet('events', $('.rail button[data-sheet=events]'))], [EVENTS[ekey].t, () => showEvent(ekey)]];")
    rep('pill', "what = `${EVENTS[ekey].d} · ${n} lantern${n === 1 ? '' : 's'}`; }", "what = `${EVENTS[ekey].enc ? 'encounter · ' : ''}${EVENTS[ekey].d} · ${n} lantern${n === 1 ? '' : 's'}`; }")
    # --- the lens
    rep('lens', LENS_OLD, LENS_NEW)
    rep('lens note', "A dashed ring marks music others made from Aboriginal culture, which its card now questions.');",
        "A dashed ring marks music others made from Aboriginal culture, which its card now questions.');\n    el('p', 'lnote', sheet, 'Encounters: a ring marks a lantern holding a work shaped by an encounter with another tradition. The encounter shaped that work, not the whole form. Each encounter is a gate in the right-hand wall, with its own card; the Events tab lists them.'); encNotice(sheet);")
    # --- the lantern card names its encounters
    i = t.index("function card(id) {"); k = t.index("\n}\n", i); assert 'GardenCard.render(panel, id' in t[i:k], 'card() body'
    t = t[:k] + "\n  encOnCard(id);" + t[k:]; done.append('card')
    # --- deep link, Back and Forward
    rep('hashOf', "else if (ekey) P.push((pan ? 'e=' : 'ep=') + ekey);", "else if (ekey) P.push(EVENTS[ekey].enc ? (pan ? 'enc=' : 'encp=') + EVENTS[ekey].slug : (pan ? 'e=' : 'ep=') + ekey);")
    rep('readHash', "  else if (Q.e && EVENTS[Q.e]) showEvent(Q.e);", "  else if (Q.enc && EVENTS['enc-' + Q.enc]) showEvent('enc-' + Q.enc);\n  else if (Q.encp && EVENTS['enc-' + Q.encp]) showEvent('enc-' + Q.encp, true);\n  else if (Q.e && EVENTS[Q.e]) showEvent(Q.e);")
    rep('placeOf', "if (/^(p|vp|ep)=/.test(f)) return 'explore';", "if (/^(p|vp|ep|encp)=/.test(f)) return 'explore';")
    rep('placeName', "if (k === 'e' && EVENTS[v]) return EVENTS[v].t; return ''; }", "if (k === 'e' && EVENTS[v]) return EVENTS[v].t; if (k === 'enc' && EVENTS['enc-' + v]) return EVENTS['enc-' + v].t; return ''; }")
    rep('isCard', "function isCard(pl) { return /^(l|v|e)=/.test(pl || ''); }", "function isCard(pl) { return /^(l|v|e|enc)=/.test(pl || ''); }")
    rep('openPlace', "else if (k === 'e') showEvent(v); }", "else if (k === 'e') showEvent(v); else if (k === 'enc') showEvent('enc-' + v); }")
    # --- Search, Events, A-Z
    rep('search', "  es.forEach(e => { const b = el('button', 'eres', res, '◆ ' + e.t);",
        "  const xs = sv.length < 3 ? [] : ENCL.filter(E => fold(E.find).includes(sv)).slice(0, 4); if (xs.length) res.style.display = 'flex';\n"
        "  xs.forEach(E => { const b = el('button', 'xres', res, '∩ ' + E.t); b.setAttribute('role', 'option'); el('small', '', b, `encounter · ${E.d}`); b.onclick = () => { res.style.display = 'none'; q.value = ''; q.blur(); showEvent(E.id); }; });\n"
        "  es.forEach(e => { const b = el('button', 'eres', res, '◆ ' + e.t);")
    rep('search none', "if (!r.length && !vs.length && !es.length && !rs.length &&", "if (!r.length && !vs.length && !es.length && !xs.length && !rs.length &&")
    rep('search enter', "res.querySelector('button:not(.vres):not(.eres):not(.rres):not(.wres):not(.mres)')", "res.querySelector('button:not(.vres):not(.eres):not(.xres):not(.rres):not(.wres):not(.mres)')")
    rep('events sheet', "  if (kind === 'events') { el('h3', '', sheet, 'EVENTS IN TIME · ' + EVL.length);", "  if (kind === 'events') { encSheetList(sheet); el('h3', '', sheet, 'EVENTS IN TIME · ' + EVL.length);")
    rep('az', "  if (kind === 'az') { el('h3', '', sheet, 'EVERY LANTERN, A–Z');",
        "  if (kind === 'az') { el('h3', '', sheet, 'EVERY LANTERN, A–Z'); setTimeout(() => { if (sheet.dataset.kind !== 'az' || sheet.querySelector('.enc-sh')) return; el('h3', 'enc-sh', sheet, 'EVERY ENCOUNTER, A–Z'); ENCL.slice().sort((a, b) => a.t.localeCompare(b.t)).forEach(E => { const b = el('button', 'enc-b', sheet, '∩ ' + E.t); el('small', '', b, E.d); b.onclick = () => { closeSheet(); showEvent(E.id); }; }); }, 0);")
    # --- the Guide
    rep('guide', GUIDE_OLD, GUIDE_NEW)
    rep('guide notice', "    const gf = el('p', 'gfoot', sheet);",
        "    { const gp = [...sheet.querySelectorAll('p')].find(p => p.firstChild && p.firstChild.textContent === 'Gates in the wall ∩:'); if (gp) encNotice(sheet, gp.nextSibling); }\n    const gf = el('p', 'gfoot', sheet);")
    assert t.count('const ENC_NOTICE = ') == 1
    P.write_text(t, encoding='utf-8')
    print('encounters.py template: applied %d edits%s' % (len(done), (' (base: skipped ' + ', '.join(skipped) + ')') if skipped else ''))


if not BASE: patch_data()
patch_template()
