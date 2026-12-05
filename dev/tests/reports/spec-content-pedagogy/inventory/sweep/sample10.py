# Draws Justin's ten-link spot-check (seed 20261206): 6 YouTube, 3 IMSLP, 1 other host.
import csv,random
rows=list(csv.reader(open('link-sweep-2026-12.csv')))[1:]
random.seed(20261206)
yt=[r for r in rows if 'youtube' in r[5]]; im=[r for r in rows if 'imslp' in r[5]]; ot=[r for r in rows if r not in yt and r not in im]
for r in random.sample(yt,6)+random.sample(im,3)+random.sample(ot,1): print(r[0],r[4])
