// Prints the full card content of the pilot lanterns as markdown (for the ChatGPT prompt).
global.window={};require(require('path').resolve(process.argv[2]));const G=window.GX;const N=G.DATA.nodes,F=G.ATLAS.full,S=G.ATLAS.sources;
const ids=(process.argv[3]||'motet,fugue,groundbass').split(',');const L={4:'Seed',5:'Shoot',6:'Bloom'};
for(const id of ids){const n=N.find(x=>x.id===id),f=F[id];
console.log(`\n### ${n.t} (\`${id}\`) · ${n.kind} · ${n.d} · period ${n.period}\n`);
console.log(`**Brief.** ${n.brief}\n\n**Deeper.** ${f.deep}\n`);
console.log(`**Who.** ${f.who}  \n**Where.** ${f.where}  \n**Technology.** ${f.tech}  \n**Then and now.** ${f.now}\n`);
console.log('**Hear this first.**');f.hear.forEach(h=>console.log('- '+h));
console.log('\n**Elements of music at work.**');Object.entries(f.elx).forEach(([k,v])=>console.log(`- ${G.ATLAS.elements[k]?G.ATLAS.elements[k].name:k}: ${v}`));
console.log('\n**Works** (★ = core):');n.works.forEach((w,i)=>{const m=f.media[i]||[];console.log(`${i}. ${w[3]?'★ ':''}${w[0]} — ${w[1]}, ${w[2]} · recording ${m[0]||'none'} · score ${m[1]||'none'}${m[2]?' · note: '+m[2]:''}`)});
console.log(`\n**Try it (${f.tryType}).** ${f.tryit}\n\n**Big question.** ${f.q}\n`);
console.log('**Analysis questions.**');f.qs.forEach(q=>console.log(`- ${L[q.stage]} · ${q.verb} · work ${q.work}: ${q.q} (hint: ${q.hint})`));
console.log('\n**Sources.**');(S[id]||[]).forEach(s=>console.log('- '+s));}
