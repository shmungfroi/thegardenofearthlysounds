# Reproduces the identity flags in LINK-SWEEP.md from links.json, yt.json, imslp.json (6 Dec 2026).
import json,re,unicodedata
rows={r['id']:r for r in json.load(open('links.json'))}
def n(x): return unicodedata.normalize('NFKD',x).encode('ascii','ignore').decode().lower()
stop=set('the and of in for no from with by op a la le de du des di il on to'.split())
nocomp,weak=[],[]
for id_,st,ti,au in json.load(open('yt.json')):
    p=rows[id_]['work'].split(' | '); title,comp=p[0],(p[1] if len(p)>1 else '')
    hay=n(ti+' '+au)
    cw=[w for w in re.split(r'[^a-z]+',n(comp)) if len(w)>3 and w not in ('anonymous','traditional','words','tune','arr','others','manuscript')]
    tw=[w for w in re.split(r'[^a-z0-9]+',n(title)) if len(w)>3 and w not in stop]
    ch=any(w in hay for w in cw) if cw else None
    if ch is False: nocomp.append(id_)
    elif tw and sum(w in hay for w in tw)==0: weak.append(id_)
imism=[]
for id_,fin,rd in json.load(open('imslp.json')):
    parts=rows[id_]['work'].split(' | '); comp=parts[1] if len(parts)>1 else ''
    sur=re.split(r'[\s,.\-]+',n(comp)); m=re.search(r'\(([^()]*)\)\s*$',fin); pc=n(m.group(1)) if m else n(fin)
    if not any(len(x)>2 and x in pc for x in sur): imism.append(id_)
json.dump({'yt_composer_not_named':nocomp,'yt_title_no_shared_word':weak,'imslp_different_name':imism},open('identity-flags.json','w'),indent=1)
print(len(nocomp),len(weak),len(imism))
