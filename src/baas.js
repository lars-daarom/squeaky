// Baron Grime: de ijdele stinkdierbaron die overal terugkomt, elke wereld in een sterkere machine.
// Zijn motor zit achter een klep. Los de puzzel op, de klep vliegt open, spuit de motor nat. Daarna verzint hij iets nieuws.
export const BAZEN=[{naam:'Muck Mixer',truc:'Mud rain!'},{naam:'Slop Sub',truc:'Big wave!'},{naam:'Sleet Blower',truc:'Freeze!'},{naam:'Goo Cannon',truc:'Balloons!'},{naam:'Dust Scorpion',truc:'Sandstorm!'},{naam:'Swamp Stomper',truc:'Snails!'},{naam:'Smog Fortress',truc:'Power cut!'},{naam:'Grime Titan',truc:'Everything!'}];
const ZIN=['Mwahaha!','Filthy!','My town!','Too clean!','Stinky time!','Marvelous muck!'],AU=['My engine!','Not the hair!','How dare you!','Rude!','Not again!'];
export function maakBaas(x){const{T,scene,shScene,mat,depthM,schil,mkEyes,geluid,drop,plop,roep}=x,V3=(a=0,b=0,c=0)=>new T.Vector3(a,b,c),R=Math.random,cl=(v,a,b)=>Math.min(b,Math.max(a,v)),kies=a=>a[Math.floor(R()*a.length)],SC=.74;
 const g=new T.Group();g.visible=false;scene.add(g);const leeg=()=>new T.BufferGeometry(),ms=(o=g)=>{const m=new T.Mesh(leeg(),mat);m.frustumCulled=false;o.add(m);return m};
 const mach=ms(),bg=new T.Group(),baron=ms(bg),staart=ms(bg),kern=ms(),deksel=ms(),hand=[1,-1].map(s=>{const h=ms(bg);h.s=s;return h});g.add(bg);
 const schaduw=[mach,baron,staart].map(()=>{const m=new T.Mesh(leeg(),depthM);m.visible=false;m.matrixAutoUpdate=false;m.frustumCulled=false;shScene.add(m);return m});
 const oogG=new T.Group();bg.add(oogG);const oU={gaze:{value:V3(0,0,1)},pup:{value:.62},lid:{value:.2},low:{value:0},wor:{value:0},hInv:{value:new T.Matrix3()},lidC:{value:V3(.17,.10,.30)}},ogen=mkEyes([V3(.185,1.27,.32),V3(-.185,1.27,.32)],1,oU,oogG);ogen.forEach((o,i)=>{o.position.set(i?-.185:.185,1.27,.32);o.scale.setScalar(.155)});
 const bel=new T.Mesh(new T.SphereGeometry(1.75,40,28),new T.MeshBasicMaterial({color:0x9fe6ff,transparent:true,opacity:.22,depthWrite:false}));bel.renderOrder=6;bel.visible=false;bel.position.y=1.0;bg.add(bel);
 const straal=new T.Mesh(new T.SphereGeometry(.52,28,20),new T.MeshBasicMaterial({color:0xffd23a,transparent:true,opacity:.3,depthWrite:false}));straal.renderOrder=5;g.add(straal);
 const kl=Array.from({length:10},()=>{const m=new T.Mesh(leeg(),schil);m.visible=false;m.frustumCulled=false;scene.add(m);return{m,aan:0,p0:V3(),p1:V3(),u:0,raak:0,r:1}});
 const B={aan:false,st:'weg',t:0,p:V3(),p0:V3(),p1:V3(),sq:0,sv:0,fase:0,N:3,dmg:0,lv:null,wapper:0,flits:0,op:0,klok:0,kol:0,hp:1,praat:0},S0=()=>x.stops();
 const naar=st=>{B.st=st;B.t=0},zeg=(t,k)=>roep(t,V3(B.p.x,B.p.y+2.3,-1),k);
 const zP=()=>-.70,kx=i=>S0()[i].col+(S0().length>1?(i?.16:-.16):0);
 const plaats=i=>{const s=S0()[i],w=s.w.map(k=>B.lv.ramen[k]);const h=w[(B.fase+i)%w.length][1];return V3(kx(i),cl(h-.3,2.5,B.lv.top-1.9),zP())};
 B.zet=async lv=>{B.lv=lv;B.aan=false;g.visible=false;schaduw.forEach(m=>m.visible=false);kl.forEach(k=>{k.aan=0;k.m.visible=false});x.balk(0);const dt=B.lading=(B.lading||0)+1;if(!lv.baas){B.st='weg';return}const P=await x.pak();if(dt!==B.lading)return;
  mach.geometry=schaduw[0].geometry=P('m'+(lv.w+1));baron.geometry=schaduw[1].geometry=P('baron');staart.geometry=schaduw[2].geometry=P('staart');kern.geometry=P('kern');deksel.geometry=P('deksel');hand.forEach(h=>h.geometry=P('hand'));kl.forEach(k=>k.m.geometry=P('kluit'));schil.uniforms.leef.value=1;
  Object.assign(B,{aan:true,st:'wacht',t:0,fase:0,N:lv.fases.length,dmg:0,sq:0,sv:0,op:0,klok:0,kol:0,hp:1,flits:0,b:BAZEN[lv.w]});mach.visible=kern.visible=deksel.visible=true;mach.position.set(0,0,0);mach.rotation.set(0,0,0);bel.visible=false;bg.position.set(0,.50,.02);bg.rotation.set(0,0,0);x.D.pz.zet(lv.fases[0],lv);x.D.pz.kern=0};
 const gooi=(n,lucht)=>{const W=B.lv.ramen;for(let i=0;i<n;i++){const k=kl.find(k=>!k.aan);if(!k)return;const w=kies(W);k.aan=1;k.u=-i*.22;k.raak=0;k.r=lucht?1.5:1.15;k.p1.set(w[0]+(R()-.5)*.9*w[2],w[1]+(R()-.4)*.7*w[2],-1.66);k.p0.copy(lucht?V3(k.p1.x-2.5,k.p1.y+5,1):B.p).add(V3(0,lucht?0:.1,.8));k.lucht=lucht;k.d=lucht?1.25:1.1}};
 const truc=()=>{const w=B.lv.w,D=x.D,W=B.lv.ramen.map((w,i)=>({w,i})),t=w===7?(B.fase*3+1)%7:w;geluid.grom(1);zeg(BAZEN[t].truc,'geel');
  if(t===0)gooi(3+(B.fase>1),true);if(t===1){D.duw=(R()<.5?-1:1)*5;D.duwT=4;gooi(2)}if(t===2){const a=kies(W);D.vries(a.i);plop(a.w[0],a.w[1],.5,.8)}if(t===3)for(const a of[-.9,.9])D.maakBallon(B.p.x+a,B.p.y-.6,30);
  if(t===4){D.stormT=4;gooi(1)}if(t===5)W.slice(0,2).forEach((a,i)=>D.maakSlak(a.i,i,14));if(t===6)W.slice(0,2).forEach((a,i)=>D.maakKlap(a.i,i*2.4,10));if(w===7)gooi(2,true)};
 const actief=()=>B.aan&&g.visible&&/zweef|laadt|gooit|open|vlieg/.test(B.st);
 B.raak=d=>{if(!B.aan)return false;const p=d.p;for(const k of kl)if(k.aan&&k.u>0&&p.distanceToSquared(k.m.position)<.14*k.r){if(++k.raak>4){k.aan=0;k.m.visible=false;geluid.plof();x.kleur(k.m.position,14)}return true}
  if(!actief())return false;const dx=p.x-B.p.x,dy=p.y-B.p.y;if(p.z>B.p.z+.86||p.z<B.p.z-.6)return false;
  if(B.st==='open'&&(dx/.95)**2+((dy+.05)/.66)**2<1){B.dmg=Math.min(1,B.dmg+1/(150+14*B.lv.w));B.wapper=1;if((B.tk=(B.tk||0)+1)%6===0)geluid.klets();return true}
  if((dx/.86)**2+(dy/.56)**2<1||(dx/.52)**2+((dy-1.35)/.85)**2<1){B.wapper=Math.max(B.wapper,.4);return true}return false};
 // richt je op de machine, dan mikt de straal op de voorkant en niet op de muur erachter
 B.mik=(a,b)=>actief()&&Math.abs(a-B.p.x)<1.15&&b>B.p.y-.8&&b<B.p.y+2.1?B.p.z+.62:null;
 B.klaar=()=>!B.aan||B.st==='schoon'||B.st==='foetsie';
 B.doel=()=>{if(!B.aan)return null;if(B.st==='open'&&B.t<B.duur-.4)return{x:B.p.x,y:B.p.y-.10,baas:1};return null};
 const knal=(p,n,s=1)=>{for(let i=0;i<n;i++){const a=R()*6.283,v=(1+R()*4)*s;drop(p.clone().add(V3(0,0,.4)),V3(Math.cos(a)*v,Math.sin(a)*v+1,R()*2.4),.03+R()*.06,4)}};
 B.stap=dt=>{for(const k of kl){if(!k.aan)continue;k.u+=dt/k.d;if(k.u<0)continue;k.m.visible=true;const u=Math.min(1,k.u);k.m.position.lerpVectors(k.p0,k.p1,u);if(!k.lucht)k.m.position.y+=Math.sin(u*3.1416)*1.15;k.m.position.z+=Math.sin(u*3.1416)*.5;k.m.rotation.set(k.u*6,k.u*4,0);k.m.scale.setScalar(k.r*(.55+.45*u));if(u>=1){k.aan=0;k.m.visible=false;plop(k.p1.x,k.p1.y,.24*k.r,1);x.kleur(k.p1,10);geluid.plof()}}
  if(!B.aan)return;B.t+=dt;const t=B.t,Z=x.D.pz,T0=x.tijd(),nS=S0().length;schil.uniforms.tijd.value=T0;
  if(B.st==='wacht'){if(!x.speelt())return;B.kol=nS-1;B.p.set(15,B.lv.top+3,1.2);B.p0.copy(B.p);B.p1.copy(plaats(B.kol));g.visible=true;naar('vlieg');B.dv=1.7;geluid.grom(1);x.balk(1,'Baron Grime');B.lach=1}
  else if(B.st==='vlieg'){const u=Math.min(1,t/B.dv),e=u*u*(3-2*u);B.p.lerpVectors(B.p0,B.p1,e);B.p.z+=Math.sin(u*3.1416)*.5;B.p.y+=Math.sin(u*3.1416)*.4;if(u>=1){naar('zweef');if(B.lach){B.lach=0;zeg('Mwahaha!','geel');geluid.boer();B.praat=1.2;x.schok()}}}
  else if(B.st==='zweef'){if(x.speelt())B.klok+=dt;if(B.klok>7.2-.45*B.lv.w){B.klok=0;naar('laadt');geluid.zuig()}}
  else if(B.st==='laadt'){if(t>1.1){naar('gooit');gooi(1+Math.min(3,B.fase+(B.lv.w>>2)));B.sv+=2;geluid.spuug()}}
  else if(B.st==='gooit'){if(t>.7){if(nS>1&&R()<.6){B.kol=(B.kol+1)%nS;B.p0.copy(B.p);B.p1.copy(plaats(B.kol));B.dv=1.15;naar('vlieg');geluid.glij(180,420,.3,.06,'triangle');if(R()<.6)zeg(kies(ZIN))}else naar('zweef')}}
  // puzzel opgelost: klep open
  if(/zweef|laadt|gooit|vlieg/.test(B.st)&&g.visible&&Z.L&&Z.waar(Z.pz.luik[0][1])&&B.t>.05){B.p0.copy(B.p);naar('open');B.duur=10-.3*B.lv.w;B.dmg=0;Z.kern=1;geluid.klik();zeg('My engine!');B.praat=1;B.sv+=3}
  if(B.st==='open'){B.p.lerp(vk.set(kx(B.kol),cl(B.p0.y,2.5,B.lv.top-1.9),zP()),1-Math.exp(-4*dt));
   if(B.dmg>=1){B.fase++;B.op=1;B.flits=1;geluid.bonk();geluid.plop();x.schok();knal(B.p,50);x.gewonnen();if(B.fase>=B.N){naar('kapot');x.balk(0);zeg('Noooo!','geel');Z.weg();kl.forEach(k=>{k.aan=0;k.m.visible=false})}else{zeg(kies(AU));B.praat=1;x.D.water(.30);Z.zet(B.lv.fases[B.fase],B.lv);Z.kern=0;B.dmg=0;B.klok=2;naar('zweef');truc()}}
   else if(t>B.duur){B.dmg=0;Z.herstel();Z.kern=0;zeg('Missed me!','geel');geluid.klapdicht(0);naar('zweef');B.klok=2}}
  // machine ontploft, de baron drijft weg in een zeepbel
  if(B.st==='kapot'){if((B.kn=(B.kn||0)-dt)<0){B.kn=.16;knal(B.p.clone().add(V3((R()-.5)*1.2,(R()-.5)*.9,0)),14,.8);geluid.plof()}mach.position.x=Math.sin(T0*50)*.03;if(t>1.5){geluid.hoera();knal(B.p,90,1.5);x.kleur(B.p,60,true);kern.visible=deksel.visible=false;bel.visible=true;B.val=0;naar('bel');B.p0.copy(B.p);zeg(B.lv.w===7?'I love... soap?':"I'll be back!",'geel');B.praat=1.6}}
  if(B.st==='bel'||B.st==='schoon'){B.val+=dt;mach.position.y=1.2*B.val-7*B.val*B.val;mach.position.z=B.val*1.8;mach.rotation.set(B.val*2.2,0,B.val*2.8);if(B.val>1.5)mach.visible=false;const u=B.val;B.p.y=B.p0.y+.18*u*u+Math.sin(T0*2)*.05;B.p.x=B.p0.x+Math.sin(u*1.1)*.35+(B.lv.w===7?0:.12*u*u);B.p.z=B.p0.z+Math.min(1,u)*.5;if(B.lv.w===7)B.p.y=Math.min(B.p.y,B.lv.top-.6);bg.rotation.z=Math.sin(T0*1.7)*.25;if(B.st==='bel'&&t>.9)naar('schoon');if(B.val>9&&B.lv.w<7){g.visible=false;B.st='foetsie'}}
  B.hp=B.st==='kapot'?0:1-(B.fase+(B.st==='open'?B.dmg:0))/B.N;if(actief())x.balk(Math.max(.001,B.hp),'Baron Grime');
  if(!g.visible){schaduw.forEach(m=>m.visible=false);return}
  // houding
  const op=B.st==='open',uit=B.val!==undefined&&/bel|schoon/.test(B.st),bang=op||B.st==='kapot';B.wapper*=Math.exp(-7*dt);B.flits*=Math.exp(-3*dt);B.praat=Math.max(0,B.praat-dt);B.op+=((op?1:0)-B.op)*(1-Math.exp(-9*dt));B.sv+=(-150*B.sq-9*B.sv)*dt;B.sq=cl(B.sq+B.sv*dt,-.25,.25);
  const wob=Math.sin(T0*42)*.022*(B.wapper+(B.st==='laadt'?.8:0)+(B.st==='kapot'?1.4:0));g.position.copy(B.p);g.position.y+=op?Math.sin(T0*16)*.025:Math.sin(T0*2.1)*.09;g.position.x+=wob;const s=SC*(1+.05*B.flits);g.scale.set(s*(1-B.sq*.5),s*(1+B.sq),s*(1-B.sq*.5));
  const hell=B.st==='vlieg'?cl((B.p0.x-B.p1.x)*.09,-.35,.35)*Math.sin(Math.min(1,t/B.dv)*3.1416):0;g.rotation.set(0,-.22+Math.sin(T0*.9)*.14,hell+Math.sin(T0*1.6)*.035+wob);
  if(!uit){bg.rotation.set(op?.12:0,Math.sin(T0*1.3)*.10,Math.sin(T0*2.4)*(op?.02:.05)+(op?Math.sin(T0*24)*.03:0));const pr=B.praat>0?Math.abs(Math.sin(T0*13))*.05:0;bg.scale.set(1-pr*.5,1+pr,1);bg.position.y=.50+(op?-.10:.03*Math.sin(T0*4.2))}
  staart.rotation.z=Math.sin(T0*2.2)*.09;staart.rotation.y=Math.sin(T0*1.5)*.12;
  hand.forEach(h=>{const f=uit||B.st==='kapot'?1:op?.9:B.st==='laadt'?.6:.0,a=h.s>0?0:1.7;h.position.set(h.s*(.62-.06*f),.24+f*.62+Math.sin(T0*(op||uit?17:3.1)+a)*(.05+.10*f),.46-.1*f);h.rotation.set(-.2,0,h.s*(-.25-.35*f)+Math.sin(T0*3+a)*.15);h.scale.set(h.s*1.25,1.25,1.25)});
  kern.position.set(0,-.12,.86);kern.scale.setScalar(1+B.op*(.10+.10*Math.sin(T0*14))-(op?B.dmg*.35:0));deksel.position.set(.02+B.op*.34,-.12+B.op*.42,.93+B.op*.12);deksel.rotation.set(0,0,-B.op*1.9);deksel.scale.setScalar(1.05-.45*B.op);straal.visible=B.op>.3&&kern.visible;straal.position.set(0,-.12,.90);straal.scale.setScalar(.85+.22*Math.sin(T0*9));
  B.kk=(B.kk||2)-dt;if(B.kk<-.12)B.kk=1.4+R()*3;const L=oU;L.lid.value+=((B.kk<0?1:bang?.0:.36)-L.lid.value)*(1-Math.exp(-20*dt));L.low.value+=((bang||uit?0:.16)-L.low.value)*(1-Math.exp(-9*dt));L.wor.value+=((bang||uit?.9:-1)-L.wor.value)*(1-Math.exp(-8*dt));L.pup.value+=((bang?.34:.58)-L.pup.value)*(1-Math.exp(-8*dt));
  g.updateMatrixWorld(true);[mach,baron,staart].forEach((m,i)=>{schaduw[i].matrix.copy(m.matrixWorld);schaduw[i].matrixWorldNeedsUpdate=true;schaduw[i].visible=m.visible&&i<2||i===2});const inv=bg.matrixWorld.clone().invert();L.hInv.value.setFromMatrix4(inv);const kijk=x.bo().clone().applyMatrix4(inv).sub(V3(0,1.2,0)).normalize();kijk.z=Math.max(kijk.z,.8);kijk.normalize();if(op)kijk.set(Math.sin(T0*9)*.35,-.5,1).normalize();L.gaze.value.lerp(kijk,.15).normalize();ogen.forEach((o,i)=>o.material.uniforms.ga.value.copy(L.gaze.value).add(V3(i?.10:-.10,0,0)).normalize())};
 const vk=V3();B.g=g;return B}
