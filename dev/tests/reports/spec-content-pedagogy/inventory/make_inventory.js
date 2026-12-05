global.window={};require(require('path').resolve(process.argv[2]));const G=window.GX;const N=G.DATA.nodes,F=G.ATLAS.full;const fs=require('fs');
const esc=v=>{v=v==null?'':String(v);return /[",\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v};
const crit=['identity','recording','performance','provenance','availability','musical_evidence','analysis_alignment','score_identity','score_alignment','permissions','accessibility','credits','uncertainty','decision'];
const rows=[['inv_id','lantern_id','lantern','period','kind','lantern_date','work_index','work','composer','date','core_star','recording_url','score_url','credit_note','questions_using_work',...crit]];
let k=0;
for(const n of N){const f=F[n.id];n.works.forEach((w,i)=>{k++;const m=(f&&f.media[i])||[];const qs=f?f.qs.filter(q=>q.work===i).map(q=>({4:'Seed',5:'Shoot',6:'Bloom'})[q.stage]+':'+q.verb).join(' '):'';
rows.push(['R'+String(k).padStart(4,'0'),n.id,n.t,n.period,n.kind,n.d,i,w[0],w[1],w[2],w[3]?'yes':'',m[0]||'',m[1]||'',m[2]||'',qs,...crit.map(()=> '')])})}
fs.writeFileSync(process.argv[3],rows.map(r=>r.map(esc).join(',')).join('\n')+'\n');console.log(k);
