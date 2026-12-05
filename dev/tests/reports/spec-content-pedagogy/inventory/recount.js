// WP1 task 1 recounts (6 Dec 2026). Usage: node recount.js <path to gx_data.js>
(function(){
global.window={};require(require("path").resolve(process.argv[2]));const G=window.GX;const N=G.DATA.nodes,F=G.ATLAS.full,A=G.ATLAS;
let works=0,media=0,url=0,yt=0,score=0,note=0,noteAll=0;const elxHist={},elHist={};
for(const n of N){const f=F[n.id];works+=n.works.length;if(!f)continue;
 n.works.forEach((w,i)=>{const m=f.media[i];if(m){media++;if(m[0])url++;if(/youtu/.test(m[0]||''))yt++;if(m[1])score++;if(m[2])note++;}});
 const ex=Object.keys(f.elx||{}).length;elxHist[ex]=(elxHist[ex]||0)+1;const el=(f.el||[]).length;elHist[el]=(elHist[el]||0)+1;}
console.log({works,media,url,yt,score,noteRows:note,emptyNoteInRows:media-note,noNoteAll:works-note,noScoreAll:works-score,noUrlAll:works-url});
console.log('elx per lantern',elxHist,'el per lantern',elHist);
console.log('motet el',F.motet.el,'elx keys',Object.keys(F.motet.elx));
// why vs links
const why=A.why||{};const wk=Object.keys(why);console.log('why entries',wk.length,'sample key',wk[0]);
const links=G.DATA.links||G.DATA.edges||[];console.log('links',links.length,'sample',JSON.stringify(links[0]));
console.log('DATA keys',Object.keys(G.DATA),'ATLAS keys',Object.keys(A));
})();(function(){const G=window.GX,A=G.ATLAS;
const lk=new Set(G.DATA.links.map(l=>l[0]+'>'+l[1]));const wk=new Set(Object.keys(A.why));
const noWhy=[...lk].filter(k=>!wk.has(k)),orphan=[...wk].filter(k=>!lk.has(k));
const dupLinks=G.DATA.links.length-lk.size;
const emptyWhy=[...wk].filter(k=>!String(A.why[k]||'').trim());
console.log({links:G.DATA.links.length,uniqueLinks:lk.size,dupLinks,why:wk.size,linksWithoutWhy:noWhy.length,whyWithoutLink:orphan.length,emptyWhy:emptyWhy.length},noWhy.slice(0,5),orphan.slice(0,5));
const g=A.glossary,gm=A.glossmeta||{};const gk=Array.isArray(g)?g.map(x=>x[0]||x.t||x.term):Object.keys(g);
console.log('glossary',gk.length,'glossmeta',Object.keys(gm).length,'sample',JSON.stringify(Array.isArray(g)?g[0]:g[gk[0]]).slice(0,200),JSON.stringify(gm[Object.keys(gm)[0]]).slice(0,200));
let tagEx=0;for(const k of Object.keys(gm)){const v=gm[k];const hasTag=v&&(v.el||v.els||v.e)&&(Array.isArray(v.el||v.els||v.e)?(v.el||v.els||v.e).length:true);const hasEx=v&&(v.ex||v.example||v.eg);if(hasTag&&hasEx)tagEx++;}console.log('glossmeta tagged+example',tagEx);
// media rows present but no URL
const F=A.full;let noUrlRows=[];for(const n of G.DATA.nodes){const f=F[n.id];if(!f)continue;n.works.forEach((w,i)=>{const m=f.media[i];if(m&&!m[0])noUrlRows.push(n.id+'#'+i)})}console.log('media rows without url',noUrlRows.length,noUrlRows.slice(0,8));
})();
