()=>{
 const REG=['#sheet','#panel','.rail','header.top','#res','.ladder','.mm','#foot','#fams','#eras','#evs','#tmark','#lensbar','#hint','#retw','#trail','#toast','#cpop','#tip','#encwall','#map'];
 const regionOf=e=>{for(const s of REG){if(e.closest&&e.closest(s))return s}return 'other'};
 const clip=[...document.querySelectorAll('#sheet.open,#panel')].filter(e=>getComputedStyle(e).display!=='none').map(e=>e.getBoundingClientRect());
 const items=[];
 const push=(e,r,txt,reg)=>{if(r.width<1||r.height<1)return;if(r.right<0||r.left>innerWidth||r.bottom<0||r.top>innerHeight)return;items.push({e,reg,txt,box:[r.left,r.top,r.right,r.bottom]})};
 const vis=e=>{for(let n=e;n&&n!==document.body;n=n.parentElement){const cs=getComputedStyle(n);if(cs.display==='none'||cs.visibility==='hidden'||+cs.opacity===0||n.hidden)return false}return true};
 const blockOf=e=>{let n=e.parentElement;while(n&&getComputedStyle(n).display.startsWith('inline'))n=n.parentElement;return n};
 const W=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let t;
 while(t=W.nextNode()){const s=t.textContent.trim();if(!s)continue;const e=t.parentElement;if(!e||['SCRIPT','STYLE','TITLE'].includes(e.tagName)||e.closest('.vh,.__hl,#res:empty,defs,clipPath'))continue;if(!vis(e))continue;
  const reg=regionOf(e);if(reg==='#encwall'&&e.tagName==='text')continue;if(reg==='#map'&&e.closest('.fm')&&(e.closest('.fm').classList.contains('hid')))continue;
  if(reg==='#map'&&e.ownerSVGElement&&getComputedStyle(e).fillOpacity==='0')continue;
  const rg=document.createRange();rg.selectNodeContents(t);[...rg.getClientRects()].forEach(r=>push(e,r,s.slice(0,28),reg))}
 document.querySelectorAll('button,input,#encwall .encg').forEach(e=>{if(!vis(e))return;const r=e.getBoundingClientRect();if(e.tagName==='INPUT'||(e.closest('#encwall')&&!(e.style.display==='none'))){push(e,e.closest('#encwall')?e.querySelector('.enc-arch').getBoundingClientRect():r,e.tagName==='INPUT'?'[search input]':'[gate '+(e.textContent.trim()||e.dataset.enc)+']',regionOf(e))}});
 /* occlusion by elementFromPoint: opaque layers are the sheet, the card panel and the phone bar.
   A panel item must itself be on top (else it is scrolled out or covered); any other item is dropped when both ends are under an opaque layer, and kept (as clipped) when one end is */
 const OPQ=['#sheet','#panel','.rail'];const topReg=(x,y)=>{const h=document.elementFromPoint(Math.max(0,Math.min(innerWidth-1,x)),Math.max(0,Math.min(innerHeight-1,y)));return h?regionOf(h):'none'};
 const L=[],clipped=[];
 items.forEach(it=>{const [l,t,r,b]=it.box,my=(t+b)/2;const e1=topReg(l+1,my),e2=topReg(r-1,my);
  if(OPQ.includes(it.reg)){if(e1===it.reg||e2===it.reg)L.push(it);return}
  const c1=OPQ.includes(e1),c2=OPQ.includes(e2);if(c1&&c2)return;if(c1||c2)clipped.push({el:[it.reg,it.txt],box:it.box.map(Math.round),covered_by:c1?e1:e2});L.push(it)});
const pairs=[];
 for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i],b=L[j];
  if(a.reg==='#map'&&b.reg==='#map')continue;
  if(a.e===b.e||a.e.contains(b.e)||b.e.contains(a.e))continue;
  if(a.reg===b.reg&&(a.reg==='#sheet'||a.reg==='#panel')){const ba=blockOf(a.e),bb=blockOf(b.e);if(ba===bb)continue}
  const w=Math.min(a.box[2],b.box[2])-Math.max(a.box[0],b.box[0]),h=Math.min(a.box[3],b.box[3])-Math.max(a.box[1],b.box[1]);
  const gx=-w,gy=-h;const touching=w>0&&h>0;const near=!touching&&((w>-6&&h>0)||(h>-6&&w>0)||(w>-6&&h>-6&&Math.hypot(Math.max(0,gx),Math.max(0,gy))<6));
  const sameReg=a.reg===b.reg;
  if(touching||(near&&!sameReg)){pairs.push({a:[a.reg,a.txt],b:[b.reg,b.txt],kind:touching?'intersect':'<6px',overlap_px:touching?[+w.toFixed(1),+h.toFixed(1)]:null,gap_px:touching?0:+Math.max(0,Math.min(gx>0?gx:99,gy>0?gy:99)).toFixed(1),boxA:a.box.map(Math.round),boxB:b.box.map(Math.round)})}}
 return {n_items:items.length,pairs:pairs.slice(0,400),n_pairs:pairs.length,clipped_by_panel:clipped.slice(0,100),n_clipped:clipped.length}}
