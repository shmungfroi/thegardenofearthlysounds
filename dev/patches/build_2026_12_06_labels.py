"""Six recording labels (independent check of 6 Dec 2026, Should 1). Lengths and descriptions read from the YouTube watch pages in the built-in browser, 6 Dec 2026. Idempotent; asserts every old string."""
import sys
P = 'gx_data.js'
t = open(P, encoding='utf-8').read()
R = [
 ('["https://www.youtube.com/watch?v=mgdE8zXKXGk","","From the composer’s own channel."]',
  '["https://www.youtube.com/watch?v=mgdE8zXKXGk","","The complete work (31 minutes), from the composer’s own channel: Sol Gabetta (cello) and Amsterdam Sinfonietta."]'),
 ('["https://www.youtube.com/watch?v=IhI6aap5oVs","",""]',
  '["https://www.youtube.com/watch?v=IhI6aap5oVs","","19 minutes from the opera, on Naxos’s Spanish-language channel; not the complete opera."]'),
 ('["https://www.youtube.com/watch?v=Cf4-g9mIMnc","","From the composer’s own channel."]',
  '["https://www.youtube.com/watch?v=Cf4-g9mIMnc","","The complete chamber version (about two hours), recorded at its premiere in Brooklyn, 2014, from the composer’s own channel."]'),
 ('["https://www.youtube.com/watch?v=YJ2W3XjC_FA","","From National Sawdust’s channel."]',
  '["https://www.youtube.com/watch?v=YJ2W3XjC_FA","","A seven-minute film of music from the opera, from National Sawdust’s channel; not the complete opera."]'),
 ('["https://www.youtube.com/watch?v=kfJO3ZFtaW0","","From the world premiere at the Wiener Staatsoper (C Major)."]',
  '["https://www.youtube.com/watch?v=kfJO3ZFtaW0","","A trailer (three and a half minutes) for the world premiere at the Wiener Staatsoper (C Major)."]'),
 ('["https://www.youtube.com/watch?v=Dzz_mPQeuxE","","Kronos Quartet, David Coulter and the San Francisco Girls Chorus."]',
  '["https://www.youtube.com/watch?v=Dzz_mPQeuxE","","The complete work (22 minutes), live at the Kronos Festival 2018: Kronos Quartet, David Coulter (musical saw) and the San Francisco Girls Chorus."]'),
]
if all(n in t for o, n in R): print('build_2026_12_06_labels: already applied'); sys.exit(0)
for o, n in R:
    assert t.count(o) == 1, ('label anchor', t.count(o), o[:60]); t = t.replace(o, n)
open(P, 'w', encoding='utf-8').write(t); print('build_2026_12_06_labels: applied')
