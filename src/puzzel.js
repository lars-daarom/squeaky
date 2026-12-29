// Puzzelmechanieken op de gevel: raderen, emmers, hendels, trechters en klokken. Kleur en leiding laten zien wat bij wat hoort.
import {logica} from './logica.js';
const KL=[[240,44,56],[255,202,18],[34,124,255],[70,205,66],[172,84,250],[255,126,24],[255,116,190],[36,216,216],[214,226,244]];
export function maakPuzzel(x){const{T,G,geo,mat,game,geluid,drop,roep}=x,V3=(a=0,b=0,c=0)=>new T.Vector3(a,b,c),R=Math.random,cl=(v,a,b)=>Math.min(b,Math.max(a,v)),ZM=-1.44;
 const Z={lv:null,m:[],luik:[],dichtR:[],L:null,plan:[],kern:0,groep:null},verfd={};
 // een onderdeel in de kleur van zijn mechaniek
 const verf=(k,a,b=8)=>verfd[k+a+'_'+b]||(verfd[k+a+'_'+b]=(()=>{const g=geo(k).clone(),A=g.attributes.aC,c=A.array.slice(),n=A.itemSize;for(let i=0;i<c.length;i+=n){const r=c[i],e=c[i+1],l=c[i+2],mt=A.data?1:1;if(r>200&&l>200&&e<60)c.set(KL[a],i);else if(r>200&&e>200&&l<60&&mt)c.set(b<0?KL[a].map(v=>v*.62|0):KL[b],i)}g.setAttribute('aC',new T.BufferAttribute(c,n,true));return g})());
 const effen=(g,c,gl=0,ru=.35)=>{const n=g.attributes.position.count,a=new Uint8Array(n*3),m=new Uint8Array(n*4);for(let i=0;i<n;i++){a.set(c,i*3);m.set([0,ru*255,gl*255,255],i*4)}g.setAttribute('aC',new T.BufferAttribute(a,3,true));g.setAttribute('aM',new T.BufferAttribute(m,4,true));return g};
 const mk=(g,p,s=1,o=Z.groep)=>{const m=new T.Mesh(g,mat);m.position.set(...p);m.scale.setScalar(s);m.frustumCulled=false;o.add(m);return m};
 const ring=new T.MeshBasicMaterial({color:0x232a4d}),touwG=new T.CylinderGeometry(.02,.02,1,6),waterM=new T.MeshBasicMaterial({color:0x2fbcff}),glasM=new T.MeshBasicMaterial({color:0xbfe8ff,transparent:true,opacity:.30,depthWrite:false});
 const buis=(pts,k)=>{const P=[];pts=pts.filter((p,i)=>!i||p.distanceTo(pts[i-1])>.05);pts.forEach((p,i)=>{if(!i||i===pts.length-1){P.push(p);return}const a=pts[i-1].clone().sub(p),b=pts[i+1].clone().sub(p),r=Math.min(.13,a.length()*.45,b.length()*.45);P.push(p.clone().add(a.setLength(r)),p.clone().addScaledVector(a,.25).addScaledVector(b.setLength(r),.25),p.clone().add(b))});
  if(P.length<2)return null;const pad=new T.CurvePath();for(let i=1;i<P.length;i++)pad.add(new T.LineCurve3(P[i-1],P[i]));const g=new T.TubeGeometry(pad,P.length*7,.040,8,false),u=mk(effen(g,KL[k].map(v=>v*.62)),[0,0,0]);u.k=k;u.aan=0;return u};
 const kleurVan=ch=>{const q=Z.m[Z.L.ix[ch.toLowerCase()]];return q.t==='H'&&ch!==ch.toLowerCase()?q.k2:q.k};
 // hoe ver een signaal open staat: 0..1
 const waarde=ch=>{const q=Z.m[Z.L.ix[ch.toLowerCase()]];if(q.t==='R')return q.q;if(q.t==='E')return cl((q.q-.10)/.36,0,1);if(q.t==='H')return ch===ch.toLowerCase()?1-q.a:q.a;return q.a},open=c=>c?Math.min(...[...c].map(waarde)):1;
 const aan=q=>q.t==='R'?q.q>=1:q.t==='E'?q.q>=.46:q.t==='H'?q.st:q.t==='B'?q.klaar:0;
 const staat=()=>Z.L.staat(Z.m.map(aan),r=>r===99?false:game.ok[r]);
 const luik=(c,p,s,ks)=>{const a=kleurVan(c[0]),b=c[1]?kleurVan(c[1]):8;const l={c,s,p,o:0,v:0,tril:0,kap:mk(verf('pz_kap',a,b),[p[0],p[1]+.11*s,-1.60],s),m:mk(verf('pz_luik',a,b),[p[0],p[1],-1.62],s),kr:[]};
  // klokken: de kraaltjes op het luik verklappen de volgorde
  [...c].forEach(ch=>{const q=Z.m[Z.L.ix[ch.toLowerCase()]];if(q.t!=='B')return;const n=q.p2.length;q.ks.forEach((k,i)=>{const h=mk(effen(new T.SphereGeometry(.15,20,14),KL[k],.25),[p[0]+(i-(n-1)/2)*.42*s,p[1]-.62*s,-1.50],s);l.kr.push(h)})});return l};
 Z.weg=()=>{if(Z.groep){G.remove(Z.groep);Z.groep.traverse(o=>{if(o.geometry?.type==='TubeGeometry'||o.geometry?.type==='SphereGeometry')o.geometry.dispose()})}Z.m=[];Z.luik=[];Z.dichtR=[];Z.L=null;Z.pijp=[];Z.plan=[];Z.groep=null};
 Z.zet=(pz,lv)=>{Z.weg();Z.lv=lv;Z.kern=0;Z.stil=0;Z.leer=0;if(!pz)return;Z.pz=pz;const g=Z.groep=new T.Group();G.add(g);Z.L=logica(pz);const s=Z.s=/[IJKLM]/.test(pz.ind||'')?.72:.80;
  Z.m=pz.m.map(q=>({...q,p2:q.ps||[q.p],q:0,a:0,w:0,st:0,n:0,rust:9,klaar:0,vr:q.ijs?1:0,tik:0,zw:0}));
  for(const q of Z.m){const[a,b]=q.p;q.g=new T.Group();q.g.position.set(a,b,ZM);q.g.scale.setScalar(s);g.add(q.g);
   if(q.t!=='B'&&q.t!=='T')mk(verf(q.t==='H'?'pz_hvoet':'pz_voet',q.k,q.k2??8),[0,0,-.20],q.t==='E'?.86:1,q.g);
   if(q.t==='R')q.rad=mk(verf('pz_rad',q.k),[0,0,.04],1,q.g);
   if(q.t==='H'){q.arm=mk(verf('pz_harm',q.k,q.k2),[0,-.16,.10],1,q.g);q.arm2=mk(verf('pz_harm',q.k2,q.k),[0,-.16,.10],1,q.g)}
   if(q.t==='E'){mk(verf('pz_katrol',q.k),[0,.50,0],1,q.g);q.t1=new T.Mesh(touwG,ring);q.g.add(q.t1);q.em=mk(verf('pz_emmer',q.k),[0,-.06,.12],.86,q.g);q.wa=new T.Mesh(new T.CircleGeometry(.33,24),waterM);q.wa.rotation.x=-Math.PI/2+.35;q.em.add(q.wa)}
   if(q.t==='T')mk(verf('pz_trechter',q.k),[0,.06,.10],1,q.g);
   if(q.t==='B')q.bel=q.p2.map((p,i)=>{const h=new T.Group();h.position.set(p[0],p[1]+.36*s,ZM+.02);h.scale.setScalar(s*1.25);g.add(h);mk(verf('pz_katrol',q.ks[i]),[0,.04,-.10],.7,h);mk(verf('pz_bel',q.ks[i]),[0,-.34,.08],1,h);return{h,p,zw:0,v:0,n:0,rust:9}});
   if(q.ijs)q.ys=mk(geo('pz_ijs'),[0,0,.14],1.12,q.g)}
  for(const[i,c]of pz.luik)if(i<90){const w=lv.ramen[i];Z.luik.push(Object.assign(luik(c,[w[0],w[1]+.68*w[2]],w[2]),{i,w}))}
  for(const q of Z.m)if(q.als){const l=luik(q.als,[q.p[0],q.p[1]+.54*s],s*.76);l.kap.position.z=-1.16;l.m.position.z=-1.12;l.q=q;q.luik=l;for(const k of l.kr)k.position.z=-1.02;Z.luik.push(l)}
  for(const q of Z.m)if(q.t==='T')for(const[i]of q.naar){const w=lv.ramen[i];if(Z.dichtR.some(d=>d.i===i))continue;const f=mk(geo('pz_slot'),[w[0],w[1],-1.62],w[2]*1.0),gl=new T.Mesh(new T.PlaneGeometry(1.5*w[2],1.42*w[2]),glasM);gl.position.set(w[0],w[1],-1.52);gl.renderOrder=5;g.add(gl);Z.dichtR.push({i,w,f});for(const t of[-.36,.36])mk(verf('pz_tuit',q.k),[w[0]+t*w[2],w[1]+.80*w[2],-1.56],.72*w[2])}
  // leidingen: een stam per signaal naast het mechaniek, met aftakkingen naar elk luik
  let nl=[0,0];const stam=(q,naar,k,z=-1.70)=>{const zij={};for(const d of naar)(zij[d.x<q.p[0]-.05?-1:1]??=[]).push(d);for(const z0 in zij){const ks=+z0,j=nl[ks<0?0:1]++,sx=q.p[0]+ks*(.80*s+.16-.085*(j%4)),zz=z+.012*j;for(const d of zij[z0]){const b=buis([V3(q.p[0]+ks*.2,q.p[1]-.06*(k%3),zz),V3(sx,q.p[1]-.06*(k%3),zz),V3(sx,d.y,zz),V3(d.x-Math.sign(d.x-sx)*d.r,d.y,zz)],k);if(b){b.ch=d.ch;Z.pijp.push(b)}}}};
  const doel=ch=>Z.luik.filter(l=>l.c.includes(ch)).map(l=>({x:l.p[0],y:l.p[1]+(l.q?.12*l.s:.11*l.s),r:.90*l.s,ch}));
  for(const q of Z.m){if(q.t==='T'){for(const[i]of q.naar){const w=lv.ramen[i];stam(q,[{x:w[0],y:w[1]+.90*w[2],r:.3*w[2],ch:''}],q.k)}continue}
   const van=q.t==='B'?{p:q.p2[0]}:q;const t=(ch,k)=>{const d=doel(ch);if(d.length)stam(van,d,k);if(q.t==='B'&&q.p2.length>1)for(let i=1;i<q.p2.length;i++){const b=buis([V3(q.p2[i-1][0],q.p2[i-1][1]+.4,-1.71),V3(q.p2[i][0],q.p2[i][1]+.4,-1.71)],k);if(b){b.ch=ch;Z.pijp.push(b)}}};t(q.s,q.k);if(q.t==='H')t(q.s.toUpperCase(),q.k2)}
  // wissel: een leiding van de hendel naar de trechter
  for(const q of Z.m)if(q.t==='T'&&q.naar.length>1){const h=Z.m[Z.L.ix[q.naar[0][1]]];q.wijs=[0,1].map(j=>{const[i,ch]=q.naar[j],w=lv.ramen[i];return Object.assign(mk(effen(new T.SphereGeometry(.13,18,12),KL[kleurVan(ch)],.2),[w[0]+.62*w[2],w[1]+.94*w[2],-1.42],w[2]),{ch})});q.hv=h}
  if(!Z.pijl){Z.pijl=new T.Mesh(verf('pz_pijl',1),mat);Z.pijl.frustumCulled=false;Z.pijl.renderOrder=6}G.add(Z.pijl);Z.pijl.visible=false;Z.plan=Z.L.plan(staat())||[];Z.st=staat();Z.leer=lv.leer?1:0;Z.stap(0)};
 Z.herstel=()=>{for(const q of Z.m){q.q=0;q.klaar=0;q.st=0;q.rij=0;q.n=0;if(q.ijs)q.vr=1}geluid.klapdicht?.(0)};
 Z.dicht=i=>Z.luik.some(l=>l.i===i&&l.o<.86)||Z.dichtR.some(d=>d.i===i);
 Z.waar=c=>Z.L?Z.L.geldt(c,staat()):false;
 const spat=(d,a=1,b=1,c=1.4)=>x.spat(d,a,b,c),vrij=q=>(!q.luik||q.luik.o>.7);
 // druppel tegen een mechaniek of luik
 Z.raak=d=>{const p=d.p,s=Z.s;for(const l of Z.luik){const h=l.o,zv=l.q?-.98:-1.54;if(p.z<zv&&Math.abs(p.x-l.p[0])<.76*l.s&&p.y<l.p[1]+.26*l.s&&p.y>l.p[1]-1.40*l.s*(1-h)){if(h>.7&&p.y<l.p[1]-.05)continue;spat(d);l.tril=1;geluid.tik(.9);return true}}
  if(p.z<-1.50)for(const r of Z.dichtR)if(Math.abs(p.x-r.w[0])<.80*r.w[2]&&Math.abs(p.y-r.w[1])<.80*r.w[2]){spat(d);geluid.tik(1.2);return true}
  if(p.z<-1.02)for(const q of Z.m){if(q.t==='B'){for(let i=0;i<q.bel.length;i++){const b=q.bel[i];if(Math.abs(p.x-b.p[0])<.46*s&&Math.abs(p.y-b.p[1])<.50*s){spat(d);b.v+=(p.x<b.p[0]?-1:1)*.05;b.rust=0;if(!b.vast&&++b.n>7)bim(q,i);return true}}continue}
   if(Math.hypot(p.x-q.p[0],p.y-q.p[1])>(q.t==='H'?.47:.60)*s)continue;if(!vrij(q))continue;
   if(q.vr>0){const o=q.vr;q.vr=Math.max(0,q.vr-.011);spat(d);if(Math.floor(o*4)!==Math.floor(q.vr*4))geluid.kraak(1-q.vr);if(!q.vr){geluid.ijs();roep('Crack!',V3(q.p[0],q.p[1]+.5,-1));brokken(q.p,20)}return true}
   if(q.t==='R'){q.w=Math.min(9,q.w+.14);spat(d,1.5,1.4);return true}
   if(q.t==='E'){q.q=Math.min(1,q.q+.0105);q.zw=1;spat(d,.7,.8,.8);return true}
   if(q.t==='H'){spat(d,1.2,1.2);if(!q.vast&&++q.n>24){q.st^=1;q.n=0;q.vast=1;geluid.klik();q.zw=1}q.rust=0;return true}
   if(q.t==='T'){const st=staat(),r=q.naar.find(n=>Z.L.geldt(n[1],st));if(!r){spat(d,.4,.3,.4);return true}const w=Z.lv.ramen[r[0]];p.set(w[0]+(R()*2-1)*.74*w[2],w[1]+(R()*2-1)*.66*w[2]+.06,-1.36);d.v.set((R()-.5)*.6,-.6-R(),-2.6);d.b=7;d.s*=1.15;q.stroom=1;q.sr=r[0];return false}}
  return false};
 const brokken=(p,n)=>{for(let k=0;k<n;k++)drop(V3(p[0]+(R()-.5)*.6,p[1]+(R()-.5)*.6,-1.1),V3((R()-.5)*3,R()*2.6,.6+R()*2),.03+R()*.045,4)};
 function bim(q,i){const b=q.bel[i];b.n=0;b.vast=1;b.v+=2.2;geluid.bel(i);if(q.klaar)return;q.rij=q.rij||0;if(i===q.rij){q.rij++;if(q.rij===q.bel.length){q.klaar=1;goed(q)}}else{q.rij=i===0?1:0;q.fout=1;setTimeout(()=>geluid.mis(),180);roep('Oops!',V3(b.p[0],b.p[1]+.6,-1))}}
 const goed=q=>{geluid.klik();roep(q.t==='B'?'Ding dong!':'Open!',V3(q.p[0],q.p[1]+.3,-1));x.licht()};
 Z.stap=dt=>{if(!Z.L)return;const t=Z.t=(Z.t||0)+dt,s=Z.s,sp=x.speelt();
  for(const q of Z.m){q.rust+=dt;if(q.rust>.38){q.vast=0;q.n=0}q.n*=Math.exp(-3*dt);
   if(q.t==='R'){q.w*=Math.exp(-1.1*dt);q.rad.rotation.z-=q.w*dt;q.tik+=q.w*dt;if(q.tik>.785){q.tik=0;if(q.q<1)geluid.ratel(q.q)}if(q.q<1){q.q=cl(q.q+(q.w*.088-.034)*dt,0,1);if(q.q>=1)goed(q)}}
   if(q.t==='E'){q.zw*=Math.exp(-6*dt);const o=q.q;if(sp)q.q=Math.max(0,q.q-dt/(17-.5*Z.lv.w));if(o>=.46&&q.q<.46)geluid.mis?.();const y=-.02-.34*Math.min(1,q.q);q.em.position.y=y;q.em.rotation.z=Math.sin(t*3+q.p[1])*.03+Math.sin(t*30)*.04*q.zw;q.t1.position.set(0,(.50+y+.60)/2,.06);q.t1.scale.y=Math.max(.05,Math.abs(.50-y-.60)+.1);q.wa.visible=q.q>.02;q.wa.position.y=0;q.wa.position.set(0,.02+.20*0,-.0);q.wa.position.y=-.18+.42*q.q;q.wa.scale.setScalar(.80+.22*q.q);if(q.q>.03&&R()<dt*(4+q.q*9))drop(V3(q.p[0]+(R()-.5)*.1,q.p[1]+(y-.30)*s,-1.18),V3((R()-.5)*.2,-.3,.1),.022,4)}
   if(q.t==='H'){q.a+=(q.st-q.a)*(1-Math.exp(-11*dt));const r=.62-1.24*q.a+Math.sin(t*40)*.06*(q.n/24)-.0+(q.st?1:-1)*.35*q.n/24;q.arm.rotation.z=q.arm2.rotation.z=r;q.arm.visible=q.a<.5;q.arm2.visible=!q.arm.visible}
   if(q.t==='T'){q.stroom=(q.stroom||0)*Math.exp(-7*dt);if(q.stroom>.15){const w=Z.lv.ramen[q.sr];for(let i=0;i<2;i++)drop(V3(w[0]+(i?.36:-.36)*w[2],w[1]+.70*w[2],-1.42),V3((R()-.5)*1.1,-.6-R(),.1+R()*.2),.035+R()*.03,4)}if(q.wijs){const st=staat();for(const h of q.wijs){const a=Z.L.geldt(h.ch,st);h.scale.setScalar(a?1.15+.12*Math.sin(t*6):.55)}}}
   if(q.t==='B'){q.a+=((q.klaar?1:0)-q.a)*(1-Math.exp(-5*dt));for(const b of q.bel){b.rust+=dt;if(b.rust>.34){b.vast=0;b.n=0}b.v+=(-60*b.zw-2.4*b.v)*dt;b.zw=cl(b.zw+b.v*dt,-.7,.7);b.h.rotation.z=b.zw}}
   if(q.ys){q.ys.visible=q.vr>0;q.ys.scale.setScalar(.45+.70*q.vr)}}
  for(const l of Z.luik){const d=open(l.c),v=d>l.o?2.2:1.5,o0=l.o;l.o=cl(l.o+cl(d-l.o,-v*dt,v*dt),0,1);if(o0>.9&&l.o<=.9)geluid.klapdicht(0);l.tril*=Math.exp(-9*dt);l.m.scale.y=l.s*Math.max(.03,1-l.o*.985);l.m.position.x=l.p[0]+Math.sin(t*60)*.012*l.tril;l.kr.forEach((h,i)=>{h.visible=l.o<.35;const q=Z.m.find(q=>q.t==='B');h.scale.setScalar(l.s*((q.rij||0)>i&&!q.klaar?1.45:1))})}
  for(const b of Z.pijp){const a=b.ch?waarde(b.ch)>.9?1:0:0;if(a!==b.aan){b.aan=a;effen(b.geometry,a?KL[b.k]:KL[b.k].map(v=>v*.62),a?.35:0)}}
  // hint: wie even vastzit krijgt een wijzer naar de volgende stap
  const st=staat();if(st!==Z.st){Z.st=st;Z.plan=Z.L.plan(st)||[];Z.stil=0;Z.leer=Math.max(0,Z.leer-.34)}if(sp)Z.stil+=dt;const a=Z.plan[0],toon=sp&&a&&a.raam!==99&&(Z.leer>0&&Z.stil>2.5||Z.stil>(Z.lv.w?34:24));Z.pijl.visible=!!toon&&!Z.kern;if(toon){const h=hoofd(a);Z.pijl.position.set(h.x,h.y+.62+.10*Math.abs(Math.sin(t*4)),-.72);Z.pijl.scale.setScalar(.72)}};
 const hoofd=a=>{if(a.raam!==undefined){const T=Z.m.find(q=>q.t==='T'&&q.naar.some(n=>n[0]===a.raam));if(T)return{x:T.p[0],y:T.p[1]-.04,mech:1};const w=Z.lv.ramen[a.raam]||[6.2,4];return{x:w[0],y:w[1],raam:a.raam}}const q=Z.m[a.i];if(q.t==='B'){const b=q.bel[q.klaar?0:q.rij||0];return{x:b.p[0],y:b.p[1],mech:1,rust:b.vast}}return{x:q.p[0],y:q.p[1],mech:1,rust:q.vast}};
 Z.doel=()=>Z.L&&Z.plan[0]&&Z.plan[0].raam!==99?hoofd(Z.plan[0]):null;
 return Z}
