// Zoekt per level een puzzel met precies de gewenste diepte. Elk mechaniek is nodig, en vastlopen kan niet.
import {logica} from '../src/logica.js';import fs from 'fs';
const S={A:[3.0,4.25],B:[3.0,4.3,5.6],C:[2.95,4.12,5.29,6.46],D:[2.95,4.15,5.35,6.55,7.75],E:[2.95,4.15,5.35,6.55,7.75],F:[2.95,4.15,5.35,6.55,7.75],G:[2.95,4.15,5.35,6.55],H:[2.95,4.15,5.35,6.55,7.75],M:[2.95,4.15,5.35,6.55,7.5]};
const plek=Object.fromEntries(Object.entries(S).map(([k,v])=>[k,v.map(y=>[k==='M'?6.29:6.2,y])]));
plek.I=[[4.15,4.95],[8.25,4.95],[4.15,6.3],[8.25,6.3],[6.2,3.6]];plek.J=[[5.07,4.1],[7.33,4.1],[5.07,5.25],[7.33,5.25],[5.07,6.35],[7.33,6.35]];plek.K=[[5.07,3.2],[7.33,3.2],[5.07,5.1],[7.33,5.1],[5.07,7.2],[7.33,7.2],[5.07,6.15],[7.33,6.15]];plek.L=[[3.55,3.4],[8.85,3.4],[3.55,4.95],[8.85,4.95],[3.55,6.5],[8.85,6.5]];
const NR={A:2,B:4,C:4,D:5,E:6,F:5,G:4,H:4,I:3,J:6,K:8,L:1,M:4};
// per level: indeling, mechanieken, diepte, gereserveerde plekken, ijs op mechaniek, vrije ramen
const P=[
 // 1 raderen
 ['A','',0],['B','R',1],['C','RR',2],['D','RR',2,{ket:1}],['E','RRR',3,{r:1}],['F','RRR',3,{ket:1}],['G','RRR',3,{en:1}],['H','RRRR',4,{ket:2}],['E','RRRR',4,{ket:2,en:1}],['G','R/RR/RR',1,{baas:1}],
 // 2 emmers lopen leeg
 ['A','E',1],['B','ER',2],['G','ERR',3,{ket:1}],['C','EE',2,{r:1}],['E','ERR',3,{r:1,ket:1}],['F','EER',4,{ket:1}],['M','EERR',4,{ket:2,}],['D','EERR',5,{ket:2}],['H','EERRR',5,{ket:2,en:1}],['G','E/ER/ERR',1,{baas:1}],
 // 3 bevroren
 ['A','R',1,{ijs:1}],['C','RE',2,{ijs:1,ket:1}],['D','RRE',3,{ijs:1,ket:1}],['H','RRE',4,{ijs:2,ket:1}],['E','RREE',4,{ijs:1,ket:1,r:1}],['F','RREE',5,{ijs:2,ket:2}],['G','RREE',5,{ijs:2,ket:2,en:1}],['D','RRREE',5,{ijs:2,ket:2,en:1}],['H','RRREE',6,{ijs:3,ket:3}],['H','R/RE/RRE',1,{baas:1,ijs:1}],
 // 4 hendels
 ['B','H',1],['C','HR',2],['M','HR',3,{ket:1}],['G','HRR',4,{ket:1}],['E','HRE',4,{ket:1,r:1}],['F','HRRE',5,{ket:2}],['H','HRRE',6,{ket:2,ijs:1}],['D','HH',4,{en:1}],['J','HHRE',7,{ket:2,en:1}],['G','H/HR/HRR',1,{baas:1}],
 // 5 trechters
 ['A','T',0],['C','TR',1,{ket:1}],['I','TH',1],['B','TRH',3,{ket:1}],['E','THR',3,{ket:1,r:1}],['G','THRE',4,{ket:2}],['H','THRR',5,{ket:2}],['D','THHR',6,{ket:2}],['K','TTHRE',6,{ket:2}],['H','R/HE/HRE',1,{baas:1}],
 // 6 klokken
 ['B','2',1],['C','3',1],['G','2R',2,{ket:1}],['F','3R',2,{ket:1}],['E','3H',3,{r:1}],['D','2HR',5,{ket:2}],['M','2HE',5,{ket:2}],['I','2TH',4,{ket:1}],['J','3HRE',7,{ket:2}],['G','2/2R/2HR',1,{baas:1}],
 // 7 twee hendels
 ['B','HR',3,{ket:1}],['C','HH',4,{en:1}],['G','HHR',5,{en:1,ket:1}],['H','HHE',5,{en:1,ket:1}],['E','HHR',6,{en:1,ket:2,r:1}],['L','HHRE',5,{ket:3}],['C','HHTR',6,{en:1,ket:1}],['D','HHRRE',7,{en:1,ket:3}],['K','HH2RT',8,{en:1,ket:3}],['H','HR/HHR/HHRE',2,{baas:1}],
 // 8 alles
 ['A','ER',2,{ket:1}],['B','HR',3,{ket:1,poort:0}],['G','HER',5,{ket:2,r:1}],['H','HHRE',7,{en:1,ket:2}],['E','HTRE',6,{ket:2}],['C','HHER',7,{en:1,ket:2}],['F','HHRRE',8,{en:1,ket:3}],['M','HHTRE',8,{en:1,ket:3}],['D','HHRRE',9,{en:1,ket:4}],['G','HR/HRE/HHR/HHRE',2,{baas:1}]];
let zaad=1;const R=()=>{zaad=(zaad*1664525+1013904223)>>>0;return zaad/4294967296},kies=a=>a[Math.floor(R()*a.length)],hus=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(R()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const mens=p=>p.filter(a=>a.i!==undefined).length;
function probeer(ind,soort,o,nr,baas,kl){const pl=hus(plek[ind].map((_,i)=>i)),ts=soort.split(''),m=[];const nodig=ts.reduce((n,t)=>n+(+t||1),0);if(nodig>pl.length)throw ind+soort+' past niet';
 let k=kl;for(let t of ts){const q={s:'abcdefg'[m.length],t,k:0};if(+t){q.t='B';q.ps=hus(Array.from({length:+t},()=>plek[ind][pl.pop()]));q.p=q.ps[0]}else q.p=plek[ind][pl.pop()];m.push(q)}
 const vast=m.filter(q=>q.t!=='T'),sig=(voor)=>{const q=kies(vast.filter(z=>z!==voor));return q?(q.t==='H'&&R()<.5?q.s.toUpperCase():q.s):''};const cond=(n,voor)=>{let c=sig(voor);if(n>1){const d=sig(voor);if(d.toLowerCase()!==c.toLowerCase())c+=d}return c};
 for(const q of hus(m.filter(q=>q.t!=='B')).slice(0,o.ket||0))q.als=cond(1,q);for(const q of hus(m.filter(q=>/[RHE]/.test(q.t))).slice(0,o.ijs||0))q.ijs=1;
 const vr=hus(Array.from({length:nr},(_,i)=>i));const luik=[];let en=o.en||0;
 for(const q of m.filter(q=>q.t==='T')){const h=vast.find(z=>z.t==='H'&&R()<.75);q.naar=[[vr.pop(),h?h.s:'']];if(h&&vr.length)q.naar.push([vr.pop(),h.s.toUpperCase()])}
 if(baas)luik.push([99,cond(o.en||mAnd(vast.length)?2:1)]);
 else{const vrij=o.r??(nr>4?1:0);const n=Math.min(vr.length-vrij,Math.max(1,vast.length+(vast.some(q=>q.t==='H')?1:0)));for(let i=0;i<n;i++)if(vast.length)luik.push([vr.pop(),cond(en-->0||R()<(o.en?.35:0)?2:1)])}
 let kk=kl;for(const q of m){if(q.t==='T'){q.k=8;continue}q.k=kk++%8;if(q.t==='H')q.k2=kk++%8}for(const q of m)if(q.t==='B')q.ks=q.ps.map(()=>kk++%8);
 return{m,luik}}
const mAnd=n=>n>=3&&R()<.6;
function zoek(ind,soort,diep,o,nr,baas,z,kl){if(!soort)return null;let best=null,bs=-1e9;zaad=z*7919+13;for(let i=0;i<14000;i++){const pz=probeer(ind,soort,o,nr,baas,kl),L=logica(pz);
  // elke letter moet ergens voor dienen, van een hendel allebei de standen
  const al=[...pz.m.map(q=>q.als||''),...pz.luik.map(l=>l[1]),...pz.m.flatMap(q=>(q.naar||[]).map(n=>n[1]))].join('');if(pz.m.some(q=>q.t!=='T'&&!al.toLowerCase().includes(q.s)))continue;
  let sc=0;if(!baas)for(const q of pz.m)if(q.t==='H'&&!(al.includes(q.s)&&al.includes(q.s.toUpperCase())))sc-=3;
  const p=L.plan();if(!p)continue;const n=mens(p);const gebruikt=new Set(p.map(a=>a.i));if(pz.m.some((q,i)=>q.t!=='T'&&!gebruikt.has(i)))continue;const ok=L.veilig();if(!ok)continue;
  sc-=Math.abs(n-diep)*4;sc+=Math.min(2,Math.log2(ok)/5)+R()*.3;if(new Set(pz.luik.map(l=>l[1])).size<Math.min(pz.luik.length,3))sc-=1.5;
  const start=L.acties(0).filter(a=>a.i!==undefined).length;if(start>2)sc-=(start-2)*.8;if(sc>bs){bs=sc;best={...pz,diep:n,standen:ok}}}
 if(!best)console.log('GEEN',ind,soort);return best}
const uit=P.map(([ind,soort,diep,o={}],i)=>{const kl=i*2;if(o.baas)return{fases:soort.split('/').map((s,f)=>zoek(ind,s,Math.max(1,s.length+(s.includes('H')?1:0)+(f>1?0:0)),{...o,ket:s.length>1?Math.min(2,s.length-1):0},NR[ind],true,i*10+f,kl+f*2))};return zoek(ind,soort,diep,o,NR[ind],false,i,kl)});
fs.writeFileSync(new URL('./puzzels.json',import.meta.url),JSON.stringify(uit.map((p,i)=>p&&{ind:P[i][0],...p})));
fs.writeFileSync(new URL('./plekken.json',import.meta.url),JSON.stringify(plek));
uit.forEach((p,i)=>{const t=q=>q?`${q.m.map(m=>m.s+m.t+(m.als?'<'+m.als:'')+(m.ijs?'*':'')+(m.naar?'>'+m.naar.map(n=>n.join('')).join('/'):'')).join(' ')} | ${q.luik.map(l=>l.join('')).join(' ')} | ${q.diep} (${P[i][2]}) st ${q.standen}`:'-';console.log(`${(i/10|0)+1}.${i%10+1} ${P[i][0]}`,p?.fases?p.fases.map(t).join('  ||  '):t(p))})
