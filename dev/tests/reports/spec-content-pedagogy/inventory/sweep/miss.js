global.window={};require('/tmp/gx_main.js');const G=window.GX,N=G.DATA.nodes,F=G.ATLAS.full;
const NA=new Set(['electroac','generative','soundscape','artjazz','screengame','improv','chance','commons','troubadour','trouvere','minnesang','estampie']);
const out=[];for(const n of N){const f=F[n.id];n.works.forEach((w,i)=>{const m=f&&f.media[i];if(m&&m[1])return;const y=parseInt(String(w[2]).match(/\d{3,4}/)||0);out.push({id:n.id+'#'+i,lantern:n.id,kind:n.kind,title:w[0],comp:w[1],date:w[2],y,core:!!w[3]})})}
const cls=r=>{if(/electroac|generative|soundscape|screengame|postclassical/.test(r.lantern))return 'not-applicable?(recorded/studio medium)';if(/improv|jazz|commons|chance/.test(r.lantern))return 'not-applicable?(oral/improvised/indeterminate)';if(r.y&&r.y>=1955)return 'restricted?(in copyright; publisher or AMC)';if(r.y&&r.y<1900)return 'missing?(likely public domain; search IMSLP/CPDL)';return 'missing-or-restricted?(1900-1954; depends on composer death date)'};
out.forEach(r=>r.cls=cls(r));const h={};out.forEach(r=>h[r.cls]=(h[r.cls]||0)+1);console.log(out.length,h,'core',out.filter(r=>r.core).length);
require('fs').writeFileSync('missing_scores.json',JSON.stringify(out));
console.log(Object.keys(N[0]));
