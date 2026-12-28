// Alles wat je op een gevel kunt raken: luifels, rolluiken met een waterrad, zeep, duiven, wasgoed, wind en de verstopte badeend.
export function maakDingen(x){const{T,scene,shStat,geo,mat,FU,FX,geluid,drop,plop,game}=x,V3=(a=0,b=0,c=0)=>new T.Vector3(a,b,c),R=Math.random,cl=(v,a,b)=>Math.min(b,Math.max(a,v));
 const G=new T.Group();scene.add(G);const D={G,lv:null,luik:[],rad:null,zeep:[],duif:[],was:[],slinger:[],ballon:[],klap:[],slak:[],ton:[],poort:null,eend:null,haan:null,g:9.5,storm:0,wind:0,t:0,open:0};
 const mk=(k,p,s=1,ouder=G)=>{const m=new T.Mesh(geo(k),mat);m.position.set(...p);m.scale.setScalar(s);m.frustumCulled=false;ouder.add(m);return m};
 // wegwaaiende blaadjes maken de wind zichtbaar
 const NBL=46,bl=new T.InstancedMesh(new T.PlaneGeometry(.17,.10),new T.MeshBasicMaterial({side:T.DoubleSide}),NBL);bl.frustumCulled=false;scene.add(bl);const bp=Array.from({length:NBL},(_,i)=>{bl.setColorAt(i,new T.Color([0x6fd02a,0xffc21a,0xff7a2a][i%3]));return{p:V3(R()*14-2,R()*9,R()*2.5-1.2),f:R()*6,v:.7+R()*.6}});const q=new T.Object3D();
 const spat=(d,vx=1,vy=1,vz=1.4)=>{d.b=4;d.v.set((R()-.5)*2.4*vx,(R()-.25)*1.9*vy,vz*(.5+R()*.8));d.s*=.5};
 const touwG=new T.CylinderGeometry(.022,.022,1,6),touwM=new T.MeshBasicMaterial({color:0x232a4d}),kleur=[[255,70,80],[255,205,30],[60,190,255],[150,110,255],[90,225,120]],balG=[];
 const bal=i=>balG[i]||(balG[i]=(()=>{const g=geo('bal').clone(),c=g.attributes.aC.array.slice();for(let k=0;k<c.length;k+=3)c.set(kleur[i],k);g.setAttribute('aC',new T.BufferAttribute(c,3,true));return g})());
 const schijf=(k,o,r)=>{const m=new T.Mesh(new T.CircleGeometry(r,30),new T.MeshBasicMaterial({color:k,transparent:true,opacity:o,depthWrite:false}));m.renderOrder=5;m.frustumCulled=false;G.add(m);return m};
 D.zet=(lv,heeftEend)=>{D.lv=lv;G.clear();const nr=lv.w+1;D.slinger=(lv.slinger||[]).map(([a,b,L,am],i)=>{const m=mk('sl'+Math.max(2,nr),[a,b-L,-.97],1.4),t=new T.Mesh(touwG,touwM);t.scale.y=L;G.add(t);return{m,t,a,b,L,am,th:am*(i%2?-1:1),v:0}});
  D.ballon=(lv.ballon||[]).map(([a,b,w],i)=>{const m=mk('bal',[a,b,-1.05]);m.geometry=bal((i*2+lv.n)%5);const t=new T.Mesh(touwG,touwM);t.scale.set(.4,.9,.4);G.add(t);return{m,t,p:V3(a,b,-1.05),f:i*2.1,raak:0,q:0,v:0,vv:0,weg:0,k:kleur[(i*2+lv.n)%5]}});
  D.klap=(lv.klap||[]).map((i,k)=>{const w=lv.ramen[i];return{i,w,m:mk('klap',[w[0],w[1]+.68*w[2],-1.64],w[2]),f:k*2.35,dicht:0}});
  D.slak=(lv.slak||[]).map((i,k)=>{const w=lv.ramen[i];return{i,w,m:mk('slak',[w[0],w[1],-1.60],1.0),x:k%2?-.4:.4,d:k%2?1:-1,t:0,leven:24,weg:0,v:0}});
  D.ton=(lv.ton||[]).map(p=>({p,m:mk('ton',[p[0],p[1],-1.22]),n:0,op:0,q:0}));D.storm=0;D.poort=null;
  if(lv.poort){const[a,b,i]=lv.poort,w=lv.ramen[i];D.poort={a,b,i,w,m1:mk('poort1',[a,b,-1.22],1.05),m2:mk('poort2',[w[0],w[1],-1.12],1.05*w[2]),s1:schijf(0x35e6ff,.34,.52),koepel:schijf(0x9fe6ff,.16,.98*w[2]),glans:0};D.poort.s1.position.set(a,b,-1.24);D.poort.koepel.position.set(w[0],w[1],-1.30);D.poort.koepel.scale.y=.92}
  x.storm(0);FU.stof.value=0;FU.ijs.value.fill(0);for(const i of lv.ijs||[])FU.ijs.value[i]=1;D.luik=[];D.zeep=[];D.duif=[];D.was=[];D.rad=D.eend=D.haan=null;D.open=0;D.w=0;D.tik=0;D.wind=0;D.t=0;
  const b=FU.blok.value;b.forEach(v=>v.set(0,-9,0,0));(lv.luifel||[]).forEach(([a,h],i)=>b[i].set(a,h+.42,1.0,1));
  for(const i of lv.luik||[]){const w=lv.ramen[i],m=mk('luik',[w[0],w[1]+.68*w[2],-1.655],w[2]);D.luik.push({i,m,w,tril:0})}
  if(lv.rad)D.rad=mk('rad',[...lv.rad,-1.42]);
  for(const p of lv.zeep||[]){const m=mk('zeep',[p[0],p[1],-1.36]),s=new T.Mesh(x.wolk,mat);s.position.set(p[0],p[1]+.05,-1.05);s.scale.setScalar(.001);s.frustumCulled=false;G.add(s);D.zeep.push({m,s,p,f:0,weg:0,zw:0,v:0})}
  for(const i of lv.duif||[]){const g=new T.Group();G.add(g);const so=x.dief(),B=so==='duif'?'duif':'dief_'+so,VL=so==='duif'?'vleugel':'vl_'+so;mk(B,[0,0,0],1.15,g);const v=[1,-1].map(s=>{const h=new T.Group();h.position.set(so==='drone'?0:-.02,so==='pinguin'?.46:so==='aap'?.42:.26,s*(so==='pinguin'?.24:so==='drone'?.12:.17));g.add(h);const m=mk(VL,[0,0,0],1.15,h);if(so==='drone')m.rotation.y=s>0?Math.PI:0;m.rotation.x=0;return h});D.duif.push({so,g,v,plek:i,st:'zit',t:2+R()*2,raak:0,leven:2,p0:V3(),p1:V3(),u:0});zit(D.duif.at(-1))}
  (lv.was||[]).forEach(([h,ks],r)=>ks.forEach((k,i)=>{const m=mk(k,[0,h,-1.11]);D.was.push({m,h,f:r*2.1+i*3.1416,z:0,v:0,br:k==='trui'?.50:.42,la:k==='trui'?.92:k==='sok'?.74:.52})}));
  if(!heeftEend){D.eend={m:mk('eend',lv.eend),st:0,t:0,p:V3(...lv.eend)}}
  if(lv.haan)D.haan=mk('haan',lv.haan,1.25);bl.visible=!!(lv.wind||lv.zand);D.stil()};
 // rolluiken geven een vaste schaduw
 D.stil=()=>{};
 const plekken=()=>D.lv.ramen.map(w=>V3(w[0]+.28,w[1]+.68*w[2]+.44,-1.40));
 function zit(d){d.p1.copy(plekken()[d.plek]);d.g.position.copy(d.p1);d.g.rotation.set(0,-.5,0)}
 const vlieg=(d,weg)=>{d.st=weg?'weg':'vlieg';d.u=0;d.p0.copy(d.g.position);if(weg)d.p1.set(16,13,-4);else{const n=D.lv.ramen.length;let k=(d.plek+1+Math.floor(R()*(n-1)))%n;if(D.duif.some(e=>e!==d&&e.plek===k))k=(k+1)%n;d.plek=k;d.p1.copy(plekken()[k])}geluid.dief(d.so,weg)};
 // een druppel tegen een voorwerp? dan true en is hij afgeketst
 // druppel op de muur of het glas: ijs smelt onder een harde straal
 D.muur=p=>{const lv=D.lv,I=FU.ijs.value;if(lv.ijs)for(const i of lv.ijs){const w=lv.ramen[i];if(I[i]>0&&Math.abs(p.x-w[0])<.8*w[2]&&Math.abs(p.y-w[1])<.74*w[2]){const o=I[i];I[i]=Math.max(0,o-.0052);if(Math.floor(o*4)!==Math.floor(I[i]*4))geluid.kraak(1-I[i]);if(!I[i]){geluid.ijs();x.roep('Crack!',V3(w[0],w[1]+.3,-1));for(let k=0;k<34;k++)drop(V3(w[0]+(R()-.5)*1.3*w[2],w[1]+(R()-.5)*1.2*w[2],-1.5),V3((R()-.5)*3,R()*2.6,.6+R()*2),.03+R()*.045,4)}return}}};
 const knalB=b=>{b.weg=1;b.m.visible=b.t.visible=false;geluid.pop();D.popN=(D.popN||0)+1;x.roep('Pop!',b.p,'geel');for(let i=0;i<34;i++){const a=R()*6.283,v=1+R()*4;drop(b.p,V3(Math.cos(a)*v,Math.sin(a)*v+1,R()*2),.02+R()*.03,4)}};
 D.raak=d=>{const p=d.p,lv=D.lv;if(p.z>-.55||d.b===7)return false;
  for(const s of D.slinger){const m=s.m.position;if(p.z<-.80&&p.z>-1.14&&Math.hypot(p.x-m.x,p.y-m.y)<.58){spat(d,1,.7,1);s.v+=.012;geluid.tik(.5);return true}}
  for(const b of D.ballon)if(!b.weg&&p.z<-.88&&p.z>-1.22&&Math.hypot((p.x-b.m.position.x)/.42,(p.y-b.m.position.y)/.48)<1){spat(d,1,.8,.8);b.v+=.03;b.vv+=(p.x<b.m.position.x?1:-1)*.05;b.q=1;geluid.tik(.7);if(++b.raak>26)knalB(b);return true}
  for(const t of D.ton)if(!t.op&&p.z<-.95&&Math.abs(p.x-t.p[0])<.42&&Math.abs(p.y-t.p[1])<.44){spat(d);t.q=1;geluid.tik(1);if(++t.n>14){t.op=.001;geluid.ton();x.roep('Refill!',V3(t.p[0],t.p[1]+.5,-1),'geel');x.water(.24);for(let i=0;i<50;i++){const a=R()*6.283,v=1+R()*3;drop(V3(t.p[0],t.p[1],-1),V3(Math.cos(a)*v-1.5,Math.sin(a)*v+2,R()*2),.03+R()*.05,4)}}return true}
  if(D.poort){const P=D.poort,dx=p.x-P.a,dy=p.y-P.b;if(p.z<-1.08&&dx*dx+dy*dy<.36){p.set(P.w[0]+dx*1.72*P.w[2],P.w[1]+.12+dy*1.55*P.w[2],-1.34);d.v.x*=.35;d.v.y*=.35;d.v.z=-2.4;d.b=7;P.gl=1;return false}
   if(p.z<-1.24&&Math.abs(p.x-P.w[0])<.86*P.w[2]&&Math.abs(p.y-P.w[1])<.82*P.w[2]){spat(d,1,1,1.6);P.glans=1;geluid.tik(1.2);return true}}
  for(const s of D.slak)if(!s.weg&&p.z<-1.48&&Math.abs(p.x-s.m.position.x)<.36&&Math.abs(p.y-s.m.position.y-.2)<.30){spat(d);s.q=1;if(--s.leven<=0){s.weg=.001;s.v=1.6;geluid.plof();x.roep('Eww!',s.m.position)}return true}
  for(const k of D.klap)if(k.dicht>.2&&p.z<-1.52&&Math.abs(p.x-k.w[0])<.78*k.w[2]&&p.y<k.w[1]+.72*k.w[2]&&p.y>k.w[1]+.68*k.w[2]-1.38*k.w[2]*k.dicht){spat(d);geluid.tik(.9);return true}
  if(p.z>-1.75&&p.z<-.78)for(const[a,h]of lv.luifel||[])if(Math.abs(p.x-a)<1.02){const ys=h+.52*(-.80-p.z)/.95;if(p.y<ys+.06&&p.y>ys-.26){if(d.v.y>0){spat(d,1,.2,1);d.v.y=-.6-R()}else spat(d,.5,.5,1.7);geluid.tik(.5);return true}}
  if(D.eend&&!D.eend.st&&p.z<D.eend.p.z+.40&&Math.abs(p.x-D.eend.p.x)<.30&&Math.abs(p.y-D.eend.p.y-.22)<.34){D.eend.st=1;D.eend.t=0;x.eendGepakt(D.eend.p);spat(d);return true}
  for(const e of D.duif)if((e.st==='zit')&&p.z<-1.08&&Math.abs(p.x-e.g.position.x)<.36&&Math.abs(p.y-e.g.position.y-.28)<.36){spat(d);if(++e.raak>5){e.raak=0;for(let i=0;i<9;i++)drop(e.g.position.clone().add(V3(0,.3,.2)),V3((R()-.5)*3,R()*2.4,R()*1.6),.03,4);e.leven--;vlieg(e,e.leven<=0);x.roep(e.leven>0?'Shoo!':'Bye bye!',e.g.position)}return true}
  for(const w of D.was)if(p.z<-1.03&&p.z>-1.24&&Math.abs(p.x-w.m.position.x)<w.br&&p.y<w.h+.02&&p.y>w.h-w.la){spat(d,.7,.6,.9);w.v-=.10;w.f+=.0035;return true}
  for(const z of D.zeep)if(!z.weg&&p.z<-1.0&&Math.hypot(p.x-z.p[0],p.y-z.p[1])<.36+.5*z.f){z.f+=.0085;z.v+=.05;spat(d);if(z.f>=1)knal(z);return true}
  if(D.rad&&p.z<-1.12&&Math.hypot(p.x-lv.rad[0],p.y-lv.rad[1])<.66){D.w=Math.min(9,D.w+.14);spat(d,1.5,1.4);return true}
  for(const l of D.luik)if(p.z<-1.54&&Math.abs(p.x-l.w[0])<.76*l.w[2]&&p.y<l.w[1]+.70*l.w[2]&&p.y>l.w[1]+.68*l.w[2]-1.38*l.w[2]*l.m.scale.y/l.w[2]){spat(d);l.tril=1;geluid.tik(.9);return true}
  return false};
 const knal=z=>{z.weg=.001;geluid.plop();x.roep('Foamtastic!',V3(z.p[0],z.p[1]+.9,-1));for(let i=0;i<70;i++){const a=R()*6.283,v=1.5+R()*3.6;drop(V3(z.p[0],z.p[1],-1),V3(Math.cos(a)*v,Math.sin(a)*v+1,R()*2),.03+R()*.05,4)}
  D.lv.ramen.forEach((w,i)=>{if(Math.hypot(w[0]-z.p[0],w[1]-z.p[1])<2.75&&!dichtLuik(i)){FU.schuim.value[i]=1}})};
 const dichtLuik=D.dicht=i=>D.luik.some(l=>l.i===i)&&D.open<1||D.klap.some(k=>k.i===i&&k.dicht>.15);
 D.stap=dt=>{const lv=D.lv;if(!lv)return;D.t+=dt;const t=D.t;
  // wind komt in vlagen, met stiltes ertussen om op te mikken
  D.g=lv.w===7?2.4:9.5;const vlaag=Math.pow(Math.max(0,Math.sin(t*.62+.6)),1.4)*Math.sign(Math.sin(t*.31+.3)||1);if(lv.zand){const f=(t+4)%13;const s=f>9.4&&x.speelt()?1:0;if(s&&D.storm<.05)geluid.wind(4);D.storm+=(s-D.storm)*(1-Math.exp(-2.2*dt));FU.stof.value=D.storm;x.storm(D.storm)}else FU.stof.value=0;
  D.wind+=((lv.wind||0)*vlaag+D.storm*2.2-D.wind)*(1-Math.exp(-3*dt));
  if(lv.wind||lv.zand){for(let i=0;i<NBL;i++){const b=bp[i];b.f+=dt*4*b.v;b.p.x+=(D.wind*1.5*b.v+Math.sin(b.f*.5)*.15)*dt;b.p.y+=(Math.sin(b.f)*.5-.16)*dt;if(b.p.x>12)b.p.x=-3;if(b.p.x<-3)b.p.x=12;if(b.p.y<.1)b.p.y=8.5;q.position.copy(b.p);q.rotation.set(b.f*1.3,b.f*.7,b.f);q.scale.setScalar(Math.min(1.25,.15+Math.abs(D.wind)*.55));q.updateMatrix();bl.setMatrixAt(i,q.matrix)}bl.instanceMatrix.needsUpdate=true;geluid.wind(Math.abs(D.wind))}else geluid.wind(0);
  if(D.haan){const d=D.wind>=0?0:Math.PI;D.haan.rotation.y+=(d-D.haan.rotation.y)*(1-Math.exp(-3*dt))+Math.sin(t*7)*.004*Math.abs(D.wind)}
  if(D.rad){D.w*=Math.exp(-1.1*dt);D.rad.rotation.z-=D.w*dt;D.tik+=D.w*dt;if(D.tik>.785){D.tik=0;if(D.open<1)geluid.ratel(D.open)}if(D.open<1&&lv.luik){D.open=cl(D.open+(D.w*.082-.022)*dt,0,1);if(D.open>=1){geluid.klik();x.roep('Open!',V3(...lv.rad,-1));x.licht()}}
   for(const l of D.luik){l.tril*=Math.exp(-9*dt);l.m.scale.y=l.w[2]*Math.max(.03,1-D.open*.985);l.m.position.z=-1.655+Math.sin(t*60)*.012*l.tril;l.m.visible=D.open<1}}
  for(const z of D.zeep){z.zw+=(-z.zw*40-z.v*0)*dt;z.v*=Math.exp(-3*dt);z.m.rotation.z=Math.sin(t*3+z.p[0])*(.04+z.v*.12);if(!z.weg){z.s.scale.setScalar(.001+z.f*.42*(1+.05*Math.sin(t*11)))}else{z.weg+=dt;z.s.scale.setScalar(Math.max(.001,.42+z.weg*3-z.weg*z.weg*22));z.m.position.y-=z.weg*9*dt;z.m.rotation.z+=dt*5;if(z.weg>1.4)z.m.visible=z.s.visible=false}}
  const S=FU.schuim.value;for(let i=0;i<6;i++)if(S[i]>0){S[i]=Math.max(0,S[i]-dt*.55);if(S[i]<.92)x.pol[i]=Math.max(x.pol[i],.5)}
  for(const w of D.was){w.f+=dt*.42;w.v+=(-w.z*46-w.v*2.6+Math.cos(w.f)*.5+D.wind*.4*Math.sin(t*9))*dt;w.z=cl(w.z+w.v*dt,-.62,.5);w.m.position.x=6.2+2.55*Math.sin(w.f);w.m.rotation.x=-w.z;w.m.rotation.z=-Math.cos(w.f)*.10}
  for(const s of D.slinger){const doel=s.am,E=.5*s.v*s.v+(9.5/s.L)*(1-Math.cos(s.th)),E0=(9.5/s.L)*(1-Math.cos(doel));s.v+=(-(9.5/s.L)*Math.sin(s.th)+s.v*(E0-E)*.10+D.wind*.12)*dt;s.th=cl(s.th+s.v*dt,-1.5,1.5);const a=s.a+Math.sin(s.th)*s.L,b=s.b-Math.cos(s.th)*s.L;s.m.position.set(a,b,-.97);s.m.rotation.z=s.th;s.t.position.set((s.a+a)/2,(s.b+b)/2,-.97);s.t.rotation.z=s.th}
  for(const b of D.ballon){if(b.weg)continue;b.f+=dt;b.v+=((0-(b.m.position.y-b.p.y))*3-b.v*1.6)*dt;b.vv+=((b.p.x-b.m.position.x)*2.4-b.vv*1.4+D.wind*.3)*dt;b.q*=Math.exp(-8*dt);b.m.position.y+=b.v*dt+Math.cos(b.f*1.3)*.10*dt;b.m.position.x+=b.vv*dt+Math.sin(b.f*.8)*.12*dt;const g=1+b.raak*.012+b.q*.05*Math.sin(t*50);b.m.scale.set(g*(1+b.q*.06),g*(1-b.q*.05),g);b.m.rotation.z=-b.vv*.25;b.t.position.set(b.m.position.x+.03*Math.sin(b.f*2),b.m.position.y-.92,-1.05);b.t.rotation.z=.10*Math.sin(b.f*1.7)}
  for(const k of D.klap){const f=(t+k.f)%5.4,z=f>3.2?1:0;if(z&&!k.z)geluid.klapdicht(k.i);k.z=z;k.dicht+=(z-k.dicht)*(1-Math.exp(-(z?13:9)*dt));k.m.scale.y=k.w[2]*Math.max(.03,k.dicht);k.m.position.x=k.w[0]+(f>2.7&&f<3.2?Math.sin(t*46)*.012:0);if(f>2.7&&f<3.2)k.m.scale.y=k.w[2]*.10}
  for(const s of D.slak){s.q=(s.q||0)*Math.exp(-8*dt);const m=s.m;if(s.weg){s.weg+=dt;s.v-=9.5*dt;m.position.y+=s.v*dt;m.position.z+=dt*1.1;m.rotation.z+=dt*7;if(s.weg>1.6)m.visible=false;continue}const k=s.w[2];if(x.speelt())s.x+=s.d*dt*.24;if(Math.abs(s.x)>.50*k)s.d=-Math.sign(s.x);m.position.set(s.w[0]+s.x,s.w[1]-.18*k+.22*k*Math.sin(s.x*3),-1.60);const st=1+.09*Math.sin(t*4);m.scale.set(s.d*(.92*st),(.92/st)*(1-s.q*.2),.92);s.t+=dt;if(s.t>.30&&x.speelt()&&!dichtLuik(s.i)){s.t=0;plop(m.position.x-s.d*.2,m.position.y+.10,.11,.85)}}
  for(const o of D.ton){o.q*=Math.exp(-9*dt);if(o.op){o.op+=dt;const s=Math.max(.001,1+o.op*2.4-o.op*o.op*16);o.m.scale.setScalar(s);if(o.op>.6)o.m.visible=false}else{o.m.rotation.z=Math.sin(t*2.1)*.05+Math.sin(t*50)*.05*o.q;o.m.scale.setScalar(1+.04*Math.sin(t*3)+o.q*.06)}}
  if(D.poort){const P=D.poort;P.gl=(P.gl||0)*Math.exp(-5*dt);P.glans*=Math.exp(-6*dt);P.m1.rotation.z+=dt*(1.2+P.gl*5);P.m2.rotation.z-=dt*(1.2+P.gl*5);P.s1.material.opacity=.28+.12*Math.sin(t*4)+.3*P.gl;P.koepel.material.opacity=.13+.35*P.glans}
  for(const d of D.duif){d.t-=dt;const g=d.g;if(d.so==='drone')d.v.forEach(h=>h.rotation.y+=dt*44);if(d.st==='zit'){g.position.y=d.p1.y+Math.abs(Math.sin(t*1.6+d.plek))*.015;g.rotation.y=-.5+Math.sin(t*.7+d.plek)*.35;g.rotation.z=d.raak?Math.sin(t*50)*.08:Math.max(0,Math.sin(t*1.3))*.07;d.v.forEach((h,i)=>h.rotation.x+=((i?.12:-.12)-h.rotation.x)*.2);
    if(d.t<0&&x.speelt()){d.t=6+R()*3;const w=lv.ramen[d.plek];if(!dichtLuik(d.plek)){plop(w[0]+(R()-.5)*.7*w[2],w[1]+.30*w[2],.16);geluid.plof();d.bil=1}}d.bil=(d.bil||0)*Math.exp(-6*dt);g.scale.set(1+d.bil*.1,1-d.bil*.2,1)}
   else{d.u+=dt/(d.st==='weg'?2.4:1.5);const u=Math.min(1,d.u),e=u*u*(3-2*u);g.position.lerpVectors(d.p0,d.p1,e);g.position.y+=Math.sin(u*3.1416)*1.1;g.position.z+=Math.sin(u*3.1416)*1.3;g.rotation.set(0,d.p1.x>d.p0.x?0:3.1416,.2);g.scale.set(1,1,1);if(d.so!=='drone')d.v.forEach((h,i)=>h.rotation.x=(i?1:-1)*(.2+1.1*Math.sin(d.u*46)));if(u>=1){if(d.st==='weg'){g.visible=false;d.st='foetsie';d.t=1e9}else{d.st='zit';d.t=2.5+R()*2;d.v.forEach(h=>h.rotation.x=0)}}}}
  if(D.eend){const e=D.eend;e.t+=dt;if(!e.st){const k=Math.max(0,Math.sin(t*1.05)-.90)*10;e.m.rotation.z=Math.sin(t*26)*.16*k;e.m.position.y=e.p.y+Math.abs(Math.sin(t*13))*.05*k;e.m.rotation.y=-.5}else{e.m.position.y=e.p.y+4.4*e.t-6*e.t*e.t;e.m.position.z=e.p.z+e.t*3.2;e.m.rotation.y+=dt*13;e.m.scale.setScalar(1+e.t*.7);if(e.t>1.1){G.remove(e.m);D.eend=null}}}
 };
 // doelen voor de testspeler: eerst het rad, dan zeep
 D.doel=()=>{const lv=D.lv;if(D.luik.length&&D.open<1)return{x:lv.rad[0],y:lv.rad[1]};const z=D.zeep.find(z=>!z.weg);return z?{x:z.p[0],y:z.p[1]}:null};
 return D}
