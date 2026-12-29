// Eindbazen. Onder de vuillaag zit een vrolijk beest: je verslaat hem door hem schoon te spuiten.
// Ritme dat je kunt leren: zitten en smeren, wangen vol (nu in zijn mond spuiten!), gooien, springen.
export const BAZEN=[
 {naam:'Mudwig',oog:[.34,.40,.70,.25],lid:[.42,.12,.14],truc:'Mud rain!'},{naam:'Stinky Ink',oog:[.36,.36,.68,.27],lid:[.16,.05,.34],truc:'Big wave!'},{naam:'Frostbeard',oog:[.34,.36,.70,.24],lid:[.10,.26,.50],truc:'Freeze!'},{naam:'Gummo',oog:[.34,.42,.68,.25],lid:[.46,.04,.18],truc:'Balloons!'},
 {naam:'Sandy Ears',oog:[.36,.40,.68,.25],lid:[.50,.18,.03],truc:'Sandstorm!'},{naam:'Bog Frog',oog:[.40,.66,.58,.31],lid:[.10,.34,.04],truc:'Snails!'},{naam:'Glitch',oog:[.36,.36,.84,.25],lid:[.04,.16,.42],truc:'Power cut!'},{naam:'Cosmo Goo',oog:[.36,.50,.66,.27],lid:[.06,.36,.30],truc:'Meteors!'}];
export function maakBaas(x){const{T,scene,shScene,mat,depthM,schil,mkEyes,geluid,drop,plop,roep}=x,V3=(a=0,b=0,c=0)=>new T.Vector3(a,b,c),R=Math.random,cl=(v,a,b)=>Math.min(b,Math.max(a,v)),kies=a=>a[Math.floor(R()*a.length)];
 const g=new T.Group();g.visible=false;scene.add(g);const lijf=new T.Mesh(new T.BufferGeometry(),mat),vuil=new T.Mesh(new T.BufferGeometry(),schil),mond=new T.Mesh(new T.BufferGeometry(),mat),sch=new T.Mesh(new T.BufferGeometry(),depthM);sch.visible=false;sch.matrixAutoUpdate=false;shScene.add(sch);
 const poot=[1,-1].map(s=>{const h=new T.Group(),a=new T.Mesh(new T.BufferGeometry(),mat),b=new T.Mesh(new T.BufferGeometry(),schil);h.add(a,b);h.s=s;h.a=a;h.b=b;h.scale.x=s;g.add(h);return h});g.add(lijf,vuil,mond);
 const oogG=new T.Group();g.add(oogG);const oU={gaze:{value:V3(0,0,1)},pup:{value:.62},lid:{value:.2},low:{value:0},wor:{value:0},hInv:{value:new T.Matrix3()},lidC:{value:V3(.3,.1,.1)}},ogen=mkEyes([V3(.34,.4,.7),V3(-.34,.4,.7)],1,oU,oogG);
 for(const m of[lijf,vuil,mond,...poot.flatMap(p=>[p.a,p.b])])m.frustumCulled=false;
 const kl=Array.from({length:8},()=>{const m=new T.Mesh(new T.BufferGeometry(),schil);m.visible=false;m.frustumCulled=false;scene.add(m);return{m,aan:0,p0:V3(),p1:V3(),u:0,raak:0,r:1}});
 const B={aan:false,hp:1,st:'weg',t:0,p:V3(),p0:V3(),p1:V3(),sq:0,sv:0,mo:0,stop:0,fase:0,lv:null,tw:0,wapper:0,flits:0};
 const lim=()=>1-(x.stop()+1)/x.stops().length,ramen=()=>x.stops()[x.stop()].w.map(i=>({i,w:B.lv.ramen[i]}));
 B.zet=async lv=>{B.lv=lv;B.aan=false;g.visible=sch.visible=false;kl.forEach(k=>{k.aan=0;k.m.visible=false});x.balk(0);if(!lv.baas)return;const P=await x.pak(),n=lv.w+1,b=BAZEN[lv.w];
  lijf.geometry=vuil.geometry=sch.geometry=P('b'+n);poot.forEach(h=>h.a.geometry=h.b.geometry=P('p'+n));mond.geometry=P('mond');kl.forEach(k=>k.m.geometry=P('kluit'));const[ox,oy,oz,or]=b.oog;ogen.forEach((o,i)=>{o.position.set(i?-ox:ox,oy,oz);o.scale.setScalar(or);o.or=or});oU.lidC.value.set(...b.lid);
  Object.assign(B,{aan:true,hp:1,st:'wacht',t:0,fase:0,mo:0,sq:0,sv:0,stop:0,mh:0,kliks:0,flits:0,dans:0});B.b=b;schil.uniforms.leef.value=1};
 const naar=(st)=>{B.st=st;B.t=0};
 const spring=(q,st='spring')=>{B.p0.copy(B.p);B.p1.copy(q);naar(st);B.sv+=2.2;geluid.glij(180,420,.2,.08,'triangle')};
 const gooi=(n,lucht)=>{const W=x.stops()[x.stop()].w.map(i=>B.lv.ramen[i]);for(let i=0;i<n;i++){const k=kl.find(k=>!k.aan);if(!k)return;const w=kies(W);k.aan=1;k.u=-i*.22;k.raak=0;k.r=lucht?1.5:1.1;k.p1.set(w[0]+(R()-.5)*.9*w[2],w[1]+(R()-.4)*.7*w[2],-1.66);k.p0.copy(lucht?V3(k.p1.x-2.5,k.p1.y+5,1):B.p).add(V3(0,lucht?0:-.25,.7));k.lucht=lucht;k.d=lucht?1.25:1.05}};
 const truc=()=>{const w=B.lv.w,D=x.D,W=ramen(),vrij=W.filter(a=>Math.hypot(a.w[0]-B.p.x,a.w[1]-B.p.y)>.8);roep(B.b.truc,V3(B.p.x,B.p.y+1.3,-1),'geel');geluid.grom(1);
  if(w===0)gooi(4);if(w===1){D.duw=(R()<.5?-1:1)*5;D.duwT=3.4;gooi(2)}if(w===2){const a=kies(vrij.length?vrij:W);D.vries(a.i);plop(a.w[0],a.w[1],.5,.8)}if(w===3)for(const a of[-.8,0,.8])D.maakBallon(B.p.x+a,B.p.y+.9-Math.abs(a)*.5,30);
  if(w===4){D.stormT=3.2;gooi(1)}if(w===5)W.slice(0,2).forEach((a,i)=>D.maakSlak(a.i,i,14));if(w===6)W.slice(0,2).forEach((a,i)=>D.maakKlap(a.i,i*2.4,10));if(w===7){gooi(3,true);B.flits=1}};
 const pijn=(d,k)=>{B.hp=Math.max(0,B.hp-k);B.wapper=1;if(++B.kliks%9===0)geluid.klets()};
 // geeft true als de druppel de baas of een kluit raakt
 B.raak=d=>{if(!B.aan)return false;const p=d.p;for(const k of kl)if(k.aan&&k.u>0&&p.distanceToSquared(k.m.position)<.12*k.r){if(++k.raak>5){k.aan=0;k.m.visible=false;geluid.plof();x.kleur(k.m.position,14)}return true}
  if(!g.visible||B.st==='schoon'||B.st==='weg')return false;const s=g.scale.x,dx=(p.x-B.p.x)/(1.10*s),dy=(p.y-B.p.y)/(1.02*s);if(p.z>B.p.z+.72||p.z<B.p.z-.6||dx*dx+dy*dy>1)return false;
  if(B.st==='vlucht'||B.st==='val'||B.st==='wacht')return true;const basis=1/(4500+420*B.lv.w);
  if(B.st==='laadt'&&Math.abs(dx)<.46&&Math.abs(dy+.30)<.42){B.mh++;pijn(d,basis*2.6)}else pijn(d,basis*(B.st==='boer'?1.8:1));return true};
 B.klaar=i=>!B.aan||B.hp<=1-(i+1)/x.stops().length+1e-6&&B.st!=='val';
 B.doel=()=>{if(!B.aan||!g.visible||!/zit|laadt|boer|gooit/.test(B.st)||B.hp<=lim())return null;return{x:B.p.x,y:B.p.y-(B.st==='laadt'?.28:0),baas:1}};
 B.stap=dt=>{for(const k of kl){if(!k.aan)continue;k.u+=dt/k.d;if(k.u<0)continue;k.m.visible=true;const u=Math.min(1,k.u);k.m.position.lerpVectors(k.p0,k.p1,u);if(!k.lucht)k.m.position.y+=Math.sin(u*3.1416)*1.15;k.m.position.z+=Math.sin(u*3.1416)*.5;k.m.rotation.set(k.u*6,k.u*4,0);k.m.scale.setScalar(k.r*(.55+.45*u));if(u>=1){k.aan=0;k.m.visible=false;plop(k.p1.x,k.p1.y,.24*k.r,1);x.kleur(k.p1,10);geluid.plof()}}
  if(!B.aan)return;B.t+=dt;const t=B.t,s0=x.stops(),W=ramen();
  if(B.st==='wacht'){if(!x.speelt())return;const w=W[0].w;B.p.set(w[0],B.lv.top+5,-.98);B.p0.copy(B.p);B.p1.set(w[0],w[1],-.98);g.visible=sch.visible=true;naar('val');geluid.grom(1);x.balk(1,B.b.naam)}
  else if(B.st==='val'){const u=Math.min(1,t/.75);B.p.lerpVectors(B.p0,B.p1,u*u);if(u>=1){B.sv-=5;geluid.bonk();x.schok();naar('zit')}}
  else if(B.st==='zit'){B.tw-=dt;if(B.tw<0){B.tw=.5;plop(B.p.x+(R()-.5)*.8,B.p.y+(R()-.5)*.5,.20,.5)}if(t>2.7-.3*B.fase){naar('laadt');B.mh=0;geluid.zuig()}}
  else if(B.st==='laadt'){if(B.mh>70){naar('boer');roep('Burp!',V3(B.p.x,B.p.y+1.1,-1),'geel');geluid.boer();for(let i=0;i<24;i++)drop(V3(B.p.x,B.p.y-.3,-.1),V3((R()-.5)*3,1+R()*2.5,1+R()*2),.03+R()*.03,4)}else if(t>1.35){naar('gooit');gooi(2+Math.min(2,B.fase>>1));B.sv+=2;geluid.spuug()}}
  else if(B.st==='boer'){if(t>1.9)naar('kies')}else if(B.st==='gooit'){if(t>.6)naar('kies')}
  else if(B.st==='kies'){const a=W.filter(a=>Math.hypot(a.w[0]-B.p.x,a.w[1]-B.p.y)>.6),w=kies(a.length?a:W).w;spring(V3(w[0]+(R()-.5)*.3,w[1]+(R()-.5)*.2,-.98))}
  else if(B.st==='spring'||B.st==='vlucht'||B.st==='afgang'){const d=B.st==='spring'?.7:1.1,u=Math.min(1,t/d),e=u*u*(3-2*u);B.p.lerpVectors(B.p0,B.p1,e);B.p.y+=Math.sin(u*3.1416)*1.1;B.p.z+=Math.sin(u*3.1416)*.35;if(u>=1){B.sv-=3.5;geluid.bonk();if(B.st==='spring')naar('zit');else if(B.st==='afgang')naar('schoon');else{naar('wacht2')}}}
  else if(B.st==='wacht2'){if(x.speelt()&&x.stop()>B.stop){B.stop=x.stop();const w=W[0].w;geluid.grom(1);spring(V3(w[0],w[1],-.98))}}
  if(/zit|laadt|gooit|boer|spring/.test(B.st)){if(B.hp<=lim()+1e-9){B.hp=Math.max(B.hp,lim());if(lim()>.001){const c=s0[x.stop()+1].col;roep('Yikes!',V3(B.p.x,B.p.y+1.1,-1));spring(V3(c,B.lv.top+.9,-1.25),'vlucht')}else{geluid.hoera();roep(B.b.naam+' is clean!',V3(6.2,B.p.y+1.2,-1),'geel');x.gewonnen();x.kleur(B.p,60,true);kl.forEach(k=>{k.aan=0;k.m.visible=false});x.balk(0);spring(V3(6.2,B.lv.top+1.15,-.85),'afgang')}}
   else{const f=Math.floor((1-B.hp)*5);if(f>B.fase){B.fase=f;truc()}}}
  if(B.st!=='schoon'&&B.st!=='afgang')x.balk(B.hp,B.b.naam);
  // houding en gezicht
  const blij=B.st==='schoon'||B.st==='afgang';B.wapper*=Math.exp(-7*dt);B.flits*=Math.exp(-3*dt);B.sv+=(-150*B.sq-9*B.sv)*dt;B.sq=cl(B.sq+B.sv*dt,-.32,.32);const T0=x.tijd(),laad=B.st==='laadt'?Math.min(1,t/1.1):0,s=(blij?.86:.94+.16*B.hp)*(1+.10*laad),wob=Math.sin(T0*38)*.018*(laad+B.wapper*.8);
  g.position.copy(B.p);g.position.x+=wob;if(B.st==='schoon'){const h=Math.abs(Math.sin(T0*4.6));g.position.y+=h*.34;B.sq=.10*(h-.4)}
  g.scale.set(s*(1-B.sq*.6),s*(1+B.sq),s*(1-B.sq*.6));g.rotation.set(0,-.34+Math.sin(T0*1.1)*.12+(B.st==='spring'?Math.sin(t*9)*.2:0),(B.st==='boer'?Math.sin(T0*9)*.16:Math.sin(T0*2.2)*.045)+wob);
  const md=blij?.85:B.st==='laadt'?1.35*laad:B.st==='gooit'?1.1:B.st==='boer'?.75+.25*Math.sin(T0*12):B.wapper>.3?.55:.28;B.mo+=(md-B.mo)*(1-Math.exp(-14*dt));mond.position.set(0,B.lv.w===5?-.18:-.36,.80);mond.scale.set(.75+.25*B.mo,Math.max(.08,B.mo),1);
  poot.forEach((h,i)=>{const a=blij?Math.sin(T0*9+i*3)*.35+.75:laad?.55+.1*Math.sin(T0*30):B.st==='gooit'?.9*(1-t/.6):Math.sin(T0*2.4+i*2)*.10;h.position.set(h.s*(1.20-.12*laad),-.10+a*.75,.45);h.rotation.z=-h.s*(.3+a*.4)});
  const L=schil.uniforms;L.leef.value+=((blij?-.2:.10+.80*B.hp)-L.leef.value)*(1-Math.exp(-(blij?5:8)*dt));L.tijd.value=T0;vuil.visible=L.leef.value>-.1;
  B.kn=(B.kn||2)-dt;if(B.kn<-.12)B.kn=1.5+R()*3;oU.lid.value+=((B.kn<0?1:B.st==='boer'?.55:blij?.05:laad?.12:.34)-oU.lid.value)*(1-Math.exp(-20*dt));oU.low.value+=((blij?.30:0)-oU.low.value)*(1-Math.exp(-9*dt));oU.wor.value+=((blij?.15:B.st==='boer'?.4:-.9)-oU.wor.value)*(1-Math.exp(-8*dt));oU.pup.value+=((blij?.80:laad?.42:.60)-oU.pup.value)*(1-Math.exp(-8*dt));
  g.updateMatrixWorld(true);sch.matrix.copy(lijf.matrixWorld);sch.matrixWorldNeedsUpdate=true;const inv=g.matrixWorld.clone().invert();oU.hInv.value.setFromMatrix4(inv);const kijk=x.bo().clone().applyMatrix4(inv).normalize();kijk.z=Math.max(kijk.z,.8);kijk.normalize();if(B.st==='boer')kijk.set(Math.sin(T0*9)*.5,Math.cos(T0*9)*.5,1).normalize();oU.gaze.value.lerp(kijk,.15).normalize();ogen.forEach((o,i)=>o.material.uniforms.ga.value.copy(oU.gaze.value).add(V3(i?.06:-.06,0,0)).normalize())};
 return B}
