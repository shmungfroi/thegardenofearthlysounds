"""Add the 28 works approved by Justin on 29 Nov 2026 (spec: dev/tests/reports/spec-28-works/spec.md).

Targeted string edits on gx_data.js only. Each work is appended to the END of its lantern's works
list, with its media entry appended at the same index, so every existing index reference stays valid.
Several works may go into the same lantern; they are appended in list order.
New composers get a TAGS entry [woman, region, person id] and a PEOPLE entry.
Idempotent: a work already in its lantern, or a composer already tagged, is skipped.

Usage: python3 dev/patches/add_28_works.py works.json
works.json: a list of {"lantern", "title", "composer", "year", "youtube", "imslp", "note"}
"""
import json, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
P = ROOT / 'gx_data.js'
works = json.load(open(sys.argv[1]))
s = P.read_text()

# composer -> [woman, region, person id]; region E Europe, A Americas, U Australia, O elsewhere
NEW = {
    'John Dunstable': [0, 'E', 'dunstable'],
    'Mily Balakirev': [0, 'E', 'balakirev'],
    'Gregorio Allegri': [0, 'E', 'allegri'],
    'Giuseppe Tartini': [0, 'E', 'tartini'],
    'Toru Takemitsu': [0, 'O', 'takemitsu'],
    'Alfred Schnittke': [0, 'E', 'schnittke'],
    'Henri Dutilleux': [0, 'E', 'dutilleux'],
    'György Kurtág': [0, 'E', 'kurtag'],
    'Morton Feldman': [0, 'A', 'feldman'],
    'Harry Partch': [0, 'A', 'partch'],
    'Conlon Nancarrow': [0, 'A', 'nancarrow'],
    'Harrison Birtwistle': [0, 'E', 'birtwistle'],
    'Louis Andriessen': [0, 'E', 'andriessen'],
    'Giacinto Scelsi': [0, 'E', 'scelsi'],
    'Charles Gounod': [0, 'E', 'gounod'],
    'Jules Massenet': [0, 'E', 'massenet'],
    'Isaac Albéniz': [0, 'E', 'albeniz'],
    'Bohuslav Martinů': [0, 'E', 'martinu'],
    'George Enescu': [0, 'E', 'enescu'],
    'Louis Spohr': [0, 'E', 'spohr'],
    'Pauline Viardot': [1, 'E', 'viardot'],
    'Margaret Bonds': [1, 'A', 'bonds'],
    'Isang Yun': [0, 'O', 'isang-yun'],
    'Chen Yi': [1, 'O', 'chen-yi'],
}


def j(x):
    return json.dumps(x, ensure_ascii=False, separators=(',', ':'))


def close_of(s, i, o='[', c=']'):
    """index of the bracket that closes the one at s[i]"""
    depth, k, ins = 0, i, False
    while True:
        ch = s[k]
        if ins:
            if ch == '\\':
                k += 2
                continue
            if ch == '"':
                ins = False
        elif ch == '"':
            ins = True
        elif ch == o:
            depth += 1
        elif ch == c:
            depth -= 1
            if depth == 0:
                return k
        k += 1


def node_works_span(s, nid):
    i = s.index('{"id":"%s",' % nid)
    w = s.index('"works":[', i) + len('"works":')
    return w, close_of(s, w)


def full_field_span(s, nid, field):
    a = s.index('"full":{')
    i = s.index('"%s":{' % nid, a) + len('"%s":' % nid)
    e = close_of(s, i, '{', '}')
    f = s.index('"%s":[' % field, i) + len('"%s":' % field)
    assert f < e, (nid, field, 'field not inside lantern object')
    return f, close_of(s, f)


def append(s, a, b, item):
    empty = s[a + 1:b].strip() == ''
    return s[:b] + ('' if empty else ',') + j(item) + s[b:]


added, skipped = [], []
for W in works:
    nid = W['lantern']
    a, b = node_works_span(s, nid)
    if j(W['title']) in s[a:b]:
        skipped.append(W['title'])
        continue
    s = append(s, a, b, [W['title'], W['composer'], W['year'], False])
    a, b = full_field_span(s, nid, 'media')
    s = append(s, a, b, [W['youtube'], W['imslp'], W.get('note', '')])
    added.append((nid, W['title']))

tagged = []
for name, tag in NEW.items():
    if not any(W['composer'] == name for W in works):
        continue
    if ('"%s":[' % name) in s[s.index('"TAGS":{'):s.index('"TAGS":{') + 200000]:
        continue
    i = s.index('"TAGS":{') + len('"TAGS":{')
    s = s[:i] + j(name) + ':' + j(tag) + ',' + s[i:]
    i = s.index('"PEOPLE":{') + len('"PEOPLE":{')
    s = s[:i] + j(tag[2]) + ':' + j(name) + ',' + s[i:]
    tagged.append(name)

P.write_text(s)

# verify: parses, parallel arrays aligned, every new work present, every composer tagged
obj, _ = json.JSONDecoder().raw_decode(s[s.index('{"DATA"'):])
N = {n['id']: n for n in obj['DATA']['nodes']}
F = obj['ATLAS']['full']
for nid in {W['lantern'] for W in works}:
    assert len(F[nid]['media']) == len(N[nid]['works']), (nid, 'media out of step')
for W in works:
    assert any(w[0] == W['title'] and w[1] == W['composer'] for w in N[W['lantern']]['works']), W['title']
    assert W['composer'] in obj['TAGS'], ('untagged composer', W['composer'])
    pid = obj['TAGS'][W['composer']][2]
    assert obj['PEOPLE'].get(pid) == W['composer'], ('people', W['composer'])
print('added %d works, skipped %d, tagged %d composers | arrays aligned' % (len(added), len(skipped), len(tagged)))
