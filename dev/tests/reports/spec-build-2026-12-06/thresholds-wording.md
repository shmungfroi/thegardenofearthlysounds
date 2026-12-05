# The Garden's thresholds: site wording, drafts for Justin's approval

6 Dec 2026. Drafts only; nothing here is on the site. File and line references are to `/home/claude/gmain` as read today.

## Four things I found that you should know first

1. **The Castle line is not on the site yet.** "castle" does not appear anywhere in `src/template.html`. Pieces 1 and 2 put it there for the first time.
2. **The Guide is one sheet, not pages.** It has a heading (`HOW TO READ THE GARDEN`), the scope line you approved on 29 Nov, 16 bold-led paragraphs and the footnote. So "The Garden's thresholds" is drafted as a new section at the foot of that sheet. A separate page would need a build decision.
3. **The Commons line is already in the Guide**, word for word (line 1403). Piece 4 is a small change that gives it its own sentence.
4. **The Nursery banner line is not written in `nz.js`.** `nz.js` line 61 only displays it (`el('p', 'nz-tag', S, NZJ.tagline)`). The words live in `dev/patches/nursery/journey-sonata.md`, line 4, and `convert.py` carries them into `nursery_data.js`.

Your exact words used below, unchanged: "a castle made of plants, trees or living spires"; "nature as an extension of the process of living"; "ground no one built, that everyone builds on".

---

## 1. Guide section: "The Garden's thresholds"

**(a) Where it goes.** `src/template.html`, the Guide sheet (`if (kind === 'guide')`, lines 1401 to 1420). New section. It follows the last how-to paragraph, which is:

> `['Share:', ' the address bar always holds where you are: the open card or pinned web, any lenses and the course or route. Share on a card copies that link; Share on your trail copies a link that shows your trail to whoever opens it.']`

and sits before the footnote (`This is a living document in the form of an interactive page. …`), which stays last. It replaces nothing.

**(b) Draft.**

> **THE GARDEN'S THRESHOLDS**
>
> The Garden is a castle made of plants, trees or living spires. That is the picture. The idea behind it is **supernature**: nature as an extension of the process of living. It is Maria Montessori's word for the world people make out of the natural one.
>
> Music is like that. People made every form, and every form grew from an earlier one. So each word in the Garden has two sides, one grown and one built. A threshold is a doorway where you can see both.
>
> You can use the Garden without any of this. It is here for when you wonder why a map of music is called a garden.
>
> **Garden.** The whole map. Growing and making meet here, and neither comes first.
>
> **Seed.** The starting point at the foot of the map, and the first of the three levels. It is the moment before a thing is planted or laid.
>
> **Root.** Where a spire or a form begins. A root holds, and it feeds.
>
> **Spire.** One of the eight families of music. Grown upward and built upward: a living wall.
>
> **Storey.** A period of time, drawn as a floor. You stand in one and look through to the others.
>
> **Lantern.** A form, genre or style, shown as a gold point. A room with light inside, and a flower that has closed around it.
>
> **Link.** A line from one lantern to another, showing how they connect. A vine or a beam: something passes along it.
>
> **Branch.** A lantern, seen as part of the tree it grew on. It is how a thing reaches out, and your way through it.
>
> **Fruit.** A piece of music. It is finished, and it still carries seed.
>
> **Thread.** A line you follow, such as one composer's lanterns or your own trail. The path you walk is the line you draw.
>
> **The commons.** The central spire: folk song, dance and work song. Ground no one built, that everyone builds on.
>
> **The Nursery.** The part of the Journeys tab where you listen, write what you hear and send it in. It is the doorway itself: what you hear and make is tended here before it joins the Garden.

About 330 words. On a phone that is roughly three screens of the sheet.

**(c) Two-part test.** Each entry's first sentence says what the thing is on the map; its second keeps both sides (planted or laid, vine or beam, walk and draw).

**What I changed from Claude's draft definitions, and why.**
- Every definition now opens with a plain sentence saying what the thing is. The drafts had no function half, so a Year 7 reader could not tell a lantern from a storey.
- Lantern: "a flower that has closed around a form" became "around it" (the light), because a lantern is a form and the old wording went in a circle.
- Seed now covers both uses on the site: the seed at the foot of the map (the Guide says the commons "stands at the seed") and the level Seed.
- Thread, Fruit, Link, Spire, Storey, Root, the Commons and the Nursery keep the draft's second half almost word for word.
- Nothing new was added. The "three ideas" (movement, enclosure, growth) and the deeper roots (Schoenberg, Goethe, Erdkinder) are left out to keep it phone-length.

---

## 2. The Guide's opening

**(a) Where it goes.** `src/template.html` line 1401 to 1402. A new first line between the heading and the scope line. Current text, which stays as it is:

> `el('h3', '', sheet, 'HOW TO READ THE GARDEN');`
> `el('p', 'gscope', sheet, 'This garden maps Western art music and the music it absorbed. Other traditions are not branches of this tree, and they are not mapped here; where they met it, the garden marks the encounter.');`

I have not touched the scope line because you approved its wording on 29 Nov.

**(b) Draft (recommended).**

> The Garden is a castle made of plants, trees or living spires: supernature, grown and built at once. Here is how to read it.

**Alternative.**

> Picture a castle made of plants, trees or living spires. Its music is supernature: people made it, and it is alive. Here is how to read it.

In both, "supernature" should open its glossary entry when tapped (piece 5), so the one word is never left unexplained.

**(c) Two-part test.** A student gets a picture and is told what the page is for; "grown and built at once" holds both sides in five words.

---

## 3. The Nursery banner line

**(a) Where it goes.** `dev/patches/nursery/journey-sonata.md`, line 4 (shown by `nz.js` line 61, under the heading `THE NURSERY`). It replaces:

> `*This part of the Garden is still growing, and it grows with you.*`

**(b) Draft (recommended).**

> Listen, write what you hear and send it in: your work can grow into the Garden.

**Alternative (names the word).**

> Listen, write what you hear and send it in. This is supernature at work: your own work growing into the Garden.

**(c) Two-part test.** Three plain verbs say what to do; "your work can grow" puts the made thing and the grown thing in one clause.

Two notes. I wrote "can", not "will", because contributions come to you by e-mail and you decide what joins. And the recommended line carries the idea without the word, since the banner sits directly above a card and its controls; the alternative is there if you want the word itself in the Nursery.

---

## 4. The Commons line

**(a) Where it goes.** `src/template.html` line 1403, second Guide paragraph. (This text was set by `dev/patches/review_corrections.py` line 130, so the change needs its own small patch.) It replaces the first sentence only:

> `['The commons is the central spire.', ' Folk song, dance and work song: ground no one built, that everyone builds on. It stands at the seed because it was there first, not because it stayed simple: it grows through every storey to today, beside the written music it fed. Its roots reach every spire, and its green branches mark the lanterns it fed.']`

**(b) Draft.**

> **The commons is the central spire.** Folk song, dance and work song, made by ordinary people and passed on by ear. This is ground no one built, that everyone builds on. It stands at the seed because it was there first, not because it stayed simple: it grows through every storey to today, beside the written music it fed. Its roots reach every spire, and its green branches mark the lanterns it fed.

Only the first sentence changes; the rest is the current text.

**(c) Two-part test.** The first sentence says what the commons is in words a Year 7 student has met; your line then stands alone, with "no one built" and "everyone builds on" facing each other.

**Honest note.** The current sentence already passes. If you would rather not touch checked text, leave it; the line is then in the Guide twice (here and in the thresholds list), which I think is right.

**Not changed, reported only.** The pop-up note on the map (line 1147) reads: "The unwritten music of ordinary people, made and passed on by ear in fields, kitchens, ships and village squares. Every spire grows from this ground, and the ground is still growing." It is a card, so by the rule it gets no philosophy, and it already holds both sides quietly. I would leave it.

---

## 5. Glossary entry: "supernature"

**(a) Where it goes.** `gx_data.js`, as a targeted string edit (the standing rule for that file).
- Definition: at the end of `ATLAS.glossary`, after the last entry, `"rondo":"A form in which a main tune (the refrain, A) keeps returning, with contrasting episodes in between: A B A C A."`
- Tag and example: a matching entry in `glossmeta`.

For length and style I looked at these two existing entries:

> `"figured bass":"Numbers written under the bass line telling continuo players which chords to improvise."`
> `"basso continuo":"A bass line played throughout a piece, usually by a cello or bassoon with a chord instrument (harpsichord, organ, lute or theorbo) improvising harmonies from it. The engine room of Baroque music."`

with their `glossmeta` partner in this shape: `"figured bass":{"el":["pit","tex"],"ex":"In Corelli’s Trio Sonatas Op. 3, the figured bass tells the organist which chords to improvise above the written bass line."}`

**(b) Draft.**

Definition (`glossary`):

> `"supernature":"Nature as an extension of the process of living. It is Maria Montessori’s word for the world people make out of the natural one. Music is supernature: people made every form, and every form grew from an earlier one."`

Tag and example (`glossmeta`):

> `"supernature":{"el":["ctx"],"ex":"In the Garden, a spire is supernature: it is drawn as a tower someone built, and it grows like a tree."}`

The definition is 215 characters. Most entries are shorter (the middle of the range is about 112), but about one in ten is 150 or more and the longest is 328, so it fits. The tag is "Context" (`ctx`), which the glossary already uses, because supernature is not one of the six elements of music. The example points at the Garden itself, so it makes no claim about any piece that would need checking.

**(c) Two-part test.** A student reads a meaning, whose word it is and an example they can see on the map; "made" and "grew" sit in the same sentence.

---

## Questions for you

1. **Capital C.** The site writes "The commons"; the thresholds source writes "The Commons". I kept the site's lower case. Say if you want the capital everywhere.
2. **The gloss and its capital letter.** Your 25 Nov words begin with a capital ("Nature as an extension of the process of living."). The glossary entry keeps that as its first sentence. In the Guide section the gloss comes mid-sentence, so it starts lower case, as the brief gave it.
3. **"supranatura".** I left this spelling out. The AMI Montessori archive's glossary lists the word only as "Supernature", for what people's work turns the natural world into (https://archives.montessori-ami.org/help/glossary/supernature). I could not confirm "supranatura" from a source in this session, so the drafts say only "Maria Montessori's word".
4. **Does the word go in the Nursery?** The source lists the Nursery as a place supernature appears. I read that as the idea, and offered the word as the alternative. Your call.
5. **Reaching the glossary entry.** No card uses the word (by the rule), so the entry has no lantern to live in. Search will find it, because search looks through glossary terms (`template.html` line 1259). Making the word tappable in the Guide is a small code change and would need your go.

## Not checked
- I did not build or preview anything, so line lengths on a phone are estimates from word counts.
- I did not read the project copy of `claude/garden-thresholds.md`; I worked from the copy in `/home/claude/drafts/thresholds-source.md`.
