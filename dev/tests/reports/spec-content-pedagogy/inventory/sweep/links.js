global.window={};require(require("path").resolve(process.argv[2]));const G=window.GX,N=G.DATA.nodes,F=G.ATLAS.full;
const rows=[];for(const n of N){const f=F[n.id];n.works.forEach((w,i)=>{const m=f&&f.media[i];const t=Array.isArray(w)?w.join(' | '):(w.t||w.title||JSON.stringify(w));rows.push({id:n.id+'#'+i,lantern:n.id,work:String(t).slice(0,160),rec:m&&m[0]||'',score:m&&m[1]||'',note:m&&m[2]||'',row:!!m})})}
require('fs').writeFileSync(process.argv[3],JSON.stringify(rows));
const host=u=>{try{return new URL(u).hostname.replace(/^www\./,'')}catch(e){return 'BAD:'+u.slice(0,30)}};const c=(k)=>{const h={};rows.filter(r=>r[k]).forEach(r=>{const x=host(r[k]);h[x]=(h[x]||0)+1});return h};
console.log(rows.length,'rec',rows.filter(r=>r.rec).length,c('rec'),'score',rows.filter(r=>r.score).length,c('score'));console.log(JSON.stringify(N[0].works[0]));
