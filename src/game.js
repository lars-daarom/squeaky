import * as T from 'three';
import {WERELDEN,LEVELS,HOEDEN} from './levels.js';
import {MeshoptDecoder as MD} from '../vendor/meshopt_decoder.mjs';
import {maakDingen} from './dingen.js';
import {maakBaas,BAZEN} from './baas.js';
const $=s=>document.querySelector(s),clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),mix=(a,b,t)=>a+(b-a)*t;
const V3=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
try{
// ---------- gegevens uit Blender ----------
let klaarN=0;const STAP=7,laadt=()=>{klaarN++;const b=$('#balk');if(b)b.style.transform=`scaleX(${Math.min(1,klaarN/STAP)})`};
const haal=async n=>{const u=new URL('../assets/'+n,import.meta.url).href,[j,b]=await Promise.all([fetch(u+'.json').then(r=>{if(!r.ok)throw Error(n);laadt();return r.json()}),fetch(u+'.bin').then(r=>{if(!r.ok)throw Error(n);return r.arrayBuffer()}).then(b=>{laadt();return b})]);return[j,b]};
// ingepakte modellen: kop met maten, daarna meshopt-blokken
const pak=async n=>{const q=await fetch(new URL('../assets/'+n+'.bin',import.meta.url).href);if(!q.ok)throw Error(n);const b=await q.arrayBuffer();await MD.ready;laadt();const hl=new Uint32Array(b,0,1)[0],kop=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,hl))),o0=4+hl,uit={};
 for(const k in kop.d){const d=kop.d[k],los=(q,n,s,m)=>{const t=new Uint8Array(n*s);MD.decodeGltfBuffer(t,n,s,new Uint8Array(b,o0+q[0],q[1]),m);return t},v=q=>los(d[q],d.nv,q==='P'?8:4,'ATTRIBUTES');const P=new Int16Array(v('P').buffer),N=new Int8Array(v('N').buffer),C=v('C'),p3=new Float32Array(d.nv*3),n3=new Float32Array(d.nv*3),c3=new Uint8Array(d.nv*3),z=kop.schaal[k]/32767;for(let i=0;i<d.nv;i++)for(let j=0;j<3;j++){p3[i*3+j]=P[i*4+j]*z;n3[i*3+j]=N[i*4+j]/127;c3[i*3+j]=C[i*4+j]}const T4=new Uint32Array(los(d.T,d.ni,4,'TRIANGLES').buffer);uit[k]={P:p3,N:n3,C:c3,M:v('M'),T:d.nv<65536?new Uint16Array(T4):T4}}return uit};
// hooguit een paar huizen in het geheugen, de rest komt opnieuw uit de cache
const lade=max=>{const m=new Map();return(k,f)=>{if(!m.has(k)){m.set(k,f().catch(e=>{m.delete(k);throw e}));if(m.size>max)m.delete(m.keys().next().value)}return m.get(k)}};const huisL=lade(4),wereldL=lade(2),huis=n=>huisL(n,()=>pak(`h${LEVELS[n].w+1}_${LEVELS[n].n+1}`)),wereld=w=>wereldL(w,()=>pak('wereld'+(w+1)));
const bazen=()=>huisL('bazen',()=>pak('bazen'));
const op={gems:Array(80).fill(0),eend:Array(80).fill(0),mis:Array(80).fill(0),hoed:0,gezien:0,wg:1};try{const o=JSON.parse(localStorage.getItem('squeaky2')||'null'),v=JSON.parse(localStorage.getItem('squeaky')||'null');if(o)for(const k in o)op[k]=Array.isArray(op[k])?op[k].map((x,i)=>o[k][i]||0):o[k];else if(v){op.gems[0]=v.gems||0;op.g=v.g;op.m=v.m}}catch{}
const som=a=>a.reduce((x,y)=>x+y,0),NODIG=7,inW=w=>op.gems.slice(w*10,w*10+10),klaarW=w=>inW(w).filter(Boolean).length,wOpen=w=>w===0||klaarW(w-1)>=NODIG||klaarW(w)>0,isOpen=i=>op.gems[i]>0||wOpen(i/10|0)&&i%10<klaarW(i/10|0)+2,hoedOpen=i=>{const h=HOEDEN[i];return h.e?som(op.eend)>=h.e:som(op.gems)>=h.g},eersteOpen=()=>{for(let i=0;i<80;i++)if(!op.gems[i]&&isOpen(i))return i;return 0},W0=LEVELS[eersteOpen()].w;

const[[man,raw],[man2,raw2],PST,PDI,H0,PPZ]=await Promise.all([haal('bo'),haal('lift'),wereld(W0),pak('dingen'),huis(W0*10),pak('puzzel')]);
const TY={int16:Int16Array,int8:Int8Array,uint8:Uint8Array,uint16:Uint16Array,uint32:Uint32Array};
const D=k=>{const[o,n,t]=man[k];return new TY[t](raw,o,n)};
const renderer=new T.WebGLRenderer({canvas:$('#c'),antialias:true,powerPreference:'high-performance'});
const gl=renderer.getContext();
const f32=!!gl.getExtension('EXT_color_buffer_float');if(!f32)gl.getExtension('EXT_color_buffer_half_float');
const FT=f32?T.FloatType:T.HalfFloatType;
renderer.toneMapping=T.NoToneMapping;renderer.toneMappingExposure=1;
const scene=new T.Scene(),shScene=new T.Scene(),shStat=new T.Scene(),cam=new T.PerspectiveCamera(26,1,.1,60);
const NH=man.hL[1],TW=256,TH=Math.ceil(NH/TW);
const tex=(f)=>{const a=new Float32Array(TW*TH*4);for(let i=0;i<NH;i++)f(i,a,i*4);const t=new T.DataTexture(a,TW,TH,T.RGBAFormat,T.FloatType);t.needsUpdate=true;return t};
const hP=D('hP'),hN=D('hN'),hD=D('hD'),hL=D('hL'),hC=D('hC'),hA=D('hA'),hB=D('hB'),hW=D('hW'),hK=D('hK'),PS=2.5/32767;
const rnd=i=>{const x=Math.sin(i*127.1+3.7)*43758.5453;return x-Math.floor(x)};
const tP=tex((i,a,o)=>{for(let k=0;k<3;k++)a[o+k]=hP[i*3+k]*PS;a[o+3]=hL[i]/255*.46});
const tN=tex((i,a,o)=>{for(let k=0;k<3;k++)a[o+k]=hN[i*3+k]/127;a[o+3]=rnd(i)});
const tD=tex((i,a,o)=>{for(let k=0;k<3;k++)a[o+k]=hD[i*3+k]/127;a[o+3]=rnd(i+91)});
const tB=tex((i,a,o)=>{for(let k=0;k<4;k++)a[o+k]=hB[i*4+k]});
const tW=tex((i,a,o)=>{for(let k=0;k<4;k++)a[o+k]=hW[i*4+k]/255});
const tC=tex((i,a,o)=>{for(let k=0;k<3;k++)a[o+k]=Math.pow(hC[i*3+k]/255,2.2);a[o+3]=hA[i]/255});
const tK=tex((i,a,o)=>{for(let k=0;k<3;k++)a[o+k]=hK[i*3+k]/127*.12});
// ---------- gedeelde waarden ----------
const NB=17,bones=Array.from({length:NB},()=>new T.Matrix4()),prev=Array.from({length:NB},()=>new T.Matrix4());
const sh=Array.from({length:9},()=>V3());
const U={expo:{value:1},nachtK:{value:0},tub:{value:new T.Matrix4()},tubI:{value:new T.Matrix4()},bones:{value:bones},prev:{value:prev},tP:{value:tP},tN:{value:tN},tD:{value:tD},tB:{value:tB},tW:{value:tW},tC:{value:tC},tK:{value:tK},
 s0:{value:null},s1:{value:null},s2:{value:null},s3:{value:null},dt:{value:1/120},time:{value:0},
 finger:{value:new T.Vector4(0,-9,0,0)},fvel:{value:V3()},wind:{value:V3()},gunO:{value:V3()},gunD:{value:V3(0,0,-1)},gun:{value:0},wetS:{value:new T.Vector4(0,-9,0,0)},shake:{value:0},
 L:{value:V3(0,1,0)},Lc:{value:V3(1,1,1)},lampP:{value:V3(0,1,3)},lampC:{value:V3()},sh:{value:sh},rot:{value:0},
 zen:{value:V3()},hor:{value:V3()},gnd:{value:V3()},bld:{value:V3()},win:{value:V3()},sunE:{value:V3(0,1,0)},sunC:{value:V3()},
 smapS:{value:null},smatS:{value:new T.Matrix4()},smap:{value:null},smat:{value:new T.Matrix4()},wid:{value:1},pix:{value:.002},bo:{value:V3()},amb:{value:1},envT:{value:null}};
const G_SKIN=`uniform mat4 bones[17];mat4 sk(mat4 b[17],vec4 i,vec4 w){return b[int(i.x+.5)]*w.x+b[int(i.y+.5)]*w.y+b[int(i.z+.5)]*w.z+b[int(i.w+.5)]*w.w;}`;
const G_ENV=`uniform float expo,nachtK;
vec3 grade(vec3 c){c=max(c,0.)*expo*.86;float m=max(c.r,max(c.g,c.b))+1e-4,t=m<.52?m:.52+.48*(1.-exp(-(m-.52)/.48));c*=t/m;c=mix(c,vec3(t),smoothstep(1.6,7.,m)*.55);
 float l=dot(c,vec3(.25,.65,.10)),sa=(max(c.r,max(c.g,c.b))-min(c.r,min(c.g,c.b)))/(t+.02);c=max(mix(vec3(l),c,1.05+.24*(1.-sa)),0.);
 vec3 g=pow(c,vec3(.4545));float k=dot(g,vec3(.3,.59,.11));g+=vec3(.020,.004,.060)*(1.-smoothstep(.0,.50,k));g*=mix(vec3(1.),vec3(1.035,1.012,.965),smoothstep(.45,1.,k));g=mix(g,g*g*(3.-2.*g),.20);return pow(clamp(g,0.,1.),vec3(2.2));}
uniform float rot;uniform vec3 zen,hor,gnd,bld,win,sunE,sunC;
float h1(float n){return fract(sin(n*91.7)*4375.5);}
vec3 env(vec3 d,float sunOn){float c=cos(rot),s=sin(rot);d=vec3(c*d.x-s*d.z,d.y,s*d.x+c*d.z);
 vec3 col=mix(hor,zen,smoothstep(-.02,.42,d.y));
 col=mix(col,gnd,smoothstep(.02,-.10,d.y));
 float sd=max(dot(d,sunE),0.);col+=sunC*(pow(sd,900.)*14.*sunOn+pow(sd,24.)*.16+pow(sd,4.)*.05);if(nachtK>.01&&d.y>.02){vec2 q=vec2(atan(d.x,d.z)*70.,d.y*95.);float h=h1(dot(floor(q),vec2(1.,57.31)));vec2 f=fract(q)-.5;col+=vec3(.9,.95,1.)*step(.955,h)*smoothstep(.16,.0,length(f))*nachtK*(.5+h1(h*91.))*sunOn*2.;}return col;}`;
const G_LIT=`uniform vec3 L,Lc,lampP,lampC,sh[9];uniform float amb;uniform sampler2D smap;uniform mat4 smat;
vec3 irr(vec3 n){float c=cos(rot),s=sin(rot);n=vec3(c*n.x-s*n.z,n.y,s*n.x+c*n.z);
 return max(sh[0]*.886+2.*.5117*(sh[1]*n.y+sh[2]*n.z+sh[3]*n.x)+2.*.429*(sh[4]*n.x*n.y+sh[5]*n.y*n.z+sh[7]*n.x*n.z)+sh[6]*(.7431*n.z*n.z-.2477)+.429*sh[8]*(n.x*n.x-n.y*n.y),vec3(0.))/3.1416*amb;}
float ign(vec2 p){return fract(52.98*fract(dot(p,vec2(.0671,.00584))));}
uniform highp sampler2D smapS;uniform mat4 smatS;
float vast(vec3 p){vec4 q=smatS*vec4(p,1.);vec3 u=q.xyz*.5+.5;if(any(greaterThan(abs(u-.5),vec3(.5))))return 1.;float a=ign(gl_FragCoord.yx)*6.283,s=0.;for(int i=0;i<4;i++){float t=a+float(i)*1.571,r=.0013*(.4+.3*float(i));s+=step(u.z-textureLod(smapS,u.xy+vec2(cos(t),sin(t))*r,0.).r,.0017);}return s*.25;}
float shade(vec3 p,float soft,float k){float v=vast(p);vec4 q=smat*vec4(p,1.);vec3 u=q.xyz*.5+.5;if(v<.01||any(greaterThan(abs(u-.5),vec3(.5))))return v;float a=ign(gl_FragCoord.xy)*6.283,s=0.;
 for(int i=0;i<5;i++){float t=a+float(i)*2.4,r=soft*.74*sqrt((float(i)+.5)/5.);float z=textureLod(smap,u.xy+vec2(cos(t),sin(t))*r,0.).r;s+=exp(-max(u.z-z-.0009,0.)*k*2.1);}return v*s/5.;}`;
const G_OUT=`
gl_FragColor.rgb=grade(gl_FragColor.rgb);
#include <colorspace_fragment>
`;
const SM=(o)=>new T.ShaderMaterial({glslVersion:T.GLSL3,...o,uniforms:{...U,...(o.uniforms||{})}});
// ---------- haarsimulatie: elke haar heeft twee eigen massapunten ----------
const quad=new T.Mesh(new T.PlaneGeometry(2,2)),qs=new T.Scene(),qc=new T.Camera();quad.frustumCulled=false;qs.add(quad);
const VS=`void main(){gl_Position=vec4(position.xy,0.,1.);}`;
const mkRT=()=>new T.WebGLRenderTarget(TW,TH,{count:4,type:FT,format:T.RGBAFormat,minFilter:T.NearestFilter,magFilter:T.NearestFilter,depthBuffer:false});
let A=mkRT(),B=mkRT();
const HEAD=`precision highp float;precision highp sampler2D;uniform sampler2D tP,tN,tD,tB,tW,tC,tK,s0,s1,s2,s3;`;
const OUT4=`layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;layout(location=2) out vec4 o2;layout(location=3) out vec4 o3;`;
const initM=SM({vertexShader:VS,fragmentShader:HEAD+G_SKIN+OUT4+`void main(){ivec2 i=ivec2(gl_FragCoord.xy);vec4 P=texelFetch(tP,i,0);mat4 M=sk(bones,texelFetch(tB,i,0),texelFetch(tW,i,0));vec3 d=normalize(mat3(M)*texelFetch(tD,i,0).xyz)*P.w;o0=vec4(d*.5,0.);o1=vec4(0.);o2=vec4(d,0.);o3=vec4(0.);}`});
const simM=SM({vertexShader:VS,fragmentShader:HEAD+G_SKIN+OUT4+`uniform mat4 prev[17];uniform float dt,time,gun,shake;uniform vec4 finger,wetS;uniform vec3 fvel,wind,gunO,gunD;uniform mat4 tub,tubI;
vec3 hit(vec3 r,vec3 p,vec3 n,float mn){
 float h=dot(p,n);if(h<mn)p+=n*(mn-h);
 vec3 q=r+p-finger.xyz;float l=length(q);if(l<finger.w)p+=q/max(l,1e-4)*(finger.w-l);
 h=dot(p,n);if(h<mn*.4)p+=n*(mn*.4-h);
 if(r.y+p.y<.006)p.y=.006-r.y;vec3 tl=(tubI*vec4(r+p,1.)).xyz;if(tl.y<.84&&tl.y>0.){vec2 e=tl.xz/vec2(1.,.95);float m=1.05+.15*tl.y/.8,k=length(e);if(k>m){tl.xz*=m/k;p=(tub*vec4(tl,1.)).xyz-r;}}return p;}
void main(){ivec2 i=ivec2(gl_FragCoord.xy);vec4 P=texelFetch(tP,i,0);if(P.w<=0.){o0=o1=o2=o3=vec4(0.);return;}
 vec4 N=texelFetch(tN,i,0),Dd=texelFetch(tD,i,0),bi=texelFetch(tB,i,0),bw=texelFetch(tW,i,0);
 vec4 a=texelFetch(s0,i,0),b=texelFetch(s1,i,0),c=texelFetch(s2,i,0),e=texelFetch(s3,i,0);
 mat4 M=sk(bones,bi,bw),Mp=sk(prev,bi,bw);vec3 r=(M*vec4(P.xyz,1.)).xyz,dl=r-(Mp*vec4(P.xyz,1.)).xyz;
 vec3 n=normalize(mat3(M)*N.xyz),d=normalize(mat3(M)*Dd.xyz),comb=vec3(a.w,b.w,c.w);float wet=e.w,len=P.w,h=len*.5;
 mat3 R0=mat3(bones[0]);vec3 cw=R0*comb;
 float fd=length(r+n*h-finger.xyz),near=smoothstep(finger.w*1.35,finger.w*.5,fd)*step(.001,finger.w);
 vec3 ft=fvel-n*dot(fvel,n);cw+=ft*near*dt*3.2;float cl=length(cw);if(cl>1.25)cw*=1.25/cl;cw*=1.-dt*(.10+shake*3.5);comb=transpose(R0)*cw;
 wet+=dt*(smoothstep(wetS.w,wetS.w*.3,length(r-wetS.xyz))*step(.001,wetS.w)*5.);wet-=dt*wet*(.015+shake*1.1+gun*.0);
 d=normalize(d+cw);d+=n*max(0.,.10-dot(d,n));d=normalize(d+vec3(0.,-1.,0.)*wet*.55);d=normalize(d+n*max(0.,.12-dot(d,n)));
 float k=mix(330.,1000.,N.w)*clamp(.17/len,.7,3.2)*(1.-.45*wet),z=mix(.10,.24,Dd.w),dc=2.*z*sqrt(k)*(1.+wet);
 vec3 vr=clamp(dl/dt,-30.,30.);
 float ph=N.w*6.283;vec3 w=wind*(.55+.45*sin(dot(r,vec3(2.3,1.1,1.9))+time*2.6)+.35*sin(time*(5.+4.*Dd.w)+ph));
 vec3 g0=r-gunO;float along=dot(g0,gunD);vec3 lat=g0-gunD*along;float cone=gun*smoothstep(1.15,.1,length(lat))*smoothstep(.25,-.35,dot(n,gunD));
 float gust=.72+.28*sin(time*31.+ph*2.)+.25*sin(time*17.+dot(r,vec3(9.,7.,5.)));w+=(gunD*.55+normalize(lat+1e-4)*1.0)*cone*40.*gust;wet-=dt*wet*cone*.55;
 float air=(3.+5.*step(.01,cone))*(1.-.5*wet);vec3 gr=vec3(0.,-5.5-9.*wet,0.);
 vec3 p1=a.xyz-dl,v1=b.xyz;v1+=dt*(k*1.6*(d*h-p1)-dc*1.2*(v1-vr)+air*(w-v1)+gr);vec3 q1=p1+v1*dt;q1=normalize(q1+n*1e-5)*h;q1=hit(r,q1,n,h*.10);q1=normalize(q1)*h;v1=(q1-p1)/dt;
 vec3 d1=q1/h,tg=q1+normalize(mix(d,d1,.6))*h;
 vec3 p2=c.xyz-dl,v2=e.xyz;v2+=dt*(k*.62*(tg-p2)-dc*.85*(v2-v1)+air*1.5*(w-v2)+gr*1.4);vec3 q2=p2+v2*dt;vec3 sd=normalize(q2-q1+d1*1e-5);float ca=dot(sd,d1);if(ca<.55){vec3 pr=sd-d1*ca;sd=d1*.55+normalize(pr+n*1e-4)*.835;}q2=q1+sd*h;q2=hit(r,q2,n,h*.12);q2=q1+normalize(q2-q1+d1*1e-4)*h;v2=(q2-p2)/dt;
 v1=clamp(v1,-40.,40.);v2=clamp(v2,-40.,40.);
 if(!(dot(q2,q2)<1.)||!(dot(v2,v2)<1e5)){q1=d*h;q2=d*len;v1=v2=vec3(0.);comb=vec3(0.);wet=0.;}
 o0=vec4(q1,comb.x);o1=vec4(v1,comb.y);o2=vec4(q2,comb.z);o3=vec4(v2,clamp(wet,0.,1.));}`});
function pass(m,rt){quad.material=m;renderer.setRenderTarget(rt);renderer.render(qs,qc);renderer.setRenderTarget(null)}
const bind=()=>{U.s0.value=A.textures[0];U.s1.value=A.textures[1];U.s2.value=A.textures[2];U.s3.value=A.textures[3]};
const simStep=()=>{bind();pass(simM,B);[A,B]=[B,A];bind()};
// ---------- vacht tekenen ----------
const SEG=6,hg=new T.InstancedBufferGeometry(),hp=[],hi=[];
for(let i=0;i<=SEG;i++)hp.push(-1,i/SEG,0,1,i/SEG,0);for(let i=0;i<SEG;i++){const a=i*2;hi.push(a,a+1,a+2,a+1,a+3,a+2)}
hg.setAttribute('position',new T.Float32BufferAttribute(hp,3));hg.setIndex(hi);
const G_HAIR=HEAD+G_SKIN+`uniform float wid,pix;
void strand(int id,float u,out vec3 r,out vec3 p,out vec3 t,out vec3 n,out float wet,out vec4 rn){ivec2 i=ivec2(id%256,id/256);vec4 P=texelFetch(tP,i,0);mat4 M=sk(bones,texelFetch(tB,i,0),texelFetch(tW,i,0));
 vec4 N=texelFetch(tN,i,0),Dd=texelFetch(tD,i,0);r=(M*vec4(P.xyz,1.)).xyz;n=normalize(mat3(M)*N.xyz);vec3 p1=texelFetch(s0,i,0).xyz,p2=texelFetch(s2,i,0).xyz;wet=texelFetch(s3,i,0).w;
 vec3 c=2.*p1-.5*p2;p=2.*u*(1.-u)*c+u*u*p2;t=normalize(2.*(1.-2.*u)*c+2.*u*p2+n*1e-4);
 vec3 kl=mat3(M)*texelFetch(tK,i,0).xyz;p+=kl*u*sqrt(u)*(.08+1.05*smoothstep(.05,.6,wet));
 vec3 s=normalize(cross(t,n)+1e-4);float ph=N.w*40.;p+=s*sin(u*5.+ph)*P.w*.035*(1.-wet);
 rn=vec4(N.w,Dd.w,P.w,0.);}`;
const hairM=SM({side:T.DoubleSide,vertexShader:G_HAIR+`out vec3 vP,vT,vN,vC;out float vU,vAO,vW,vR;
uniform mat4 tubI;void main(){{ivec2 i=ivec2(gl_InstanceID%256,gl_InstanceID/256);mat4 M=sk(bones,texelFetch(tB,i,0),texelFetch(tW,i,0));vec3 rr=(M*vec4(texelFetch(tP,i,0).xyz,1.)).xyz,nn_=normalize(mat3(M)*texelFetch(tN,i,0).xyz),tl=(tubI*vec4(rr,1.)).xyz;
  // haren op de achterkant en in de teil ziet niemand: meteen overslaan
  if(dot(nn_,normalize(cameraPosition-rr))<-.42||(tl.y<.56&&tl.y>-.2)){gl_Position=vec4(2.,2.,2.,1.);return;}}
 float u=position.y;vec3 r,p,t,n;float wet;vec4 rn;strand(gl_InstanceID,u,r,p,t,n,wet,rn);vec3 w=r+p,V=normalize(cameraPosition-w);vec3 s=normalize(cross(t,V)+1e-5);
 float th=.0050*wid*(.7+.6*rn.y)*mix(1.,.75,wet)*(1.-.82*u*u);float d=length(cameraPosition-w);th=max(th,pix*d*.42);w+=s*position.x*th;
 vec4 C=texelFetch(tC,ivec2(gl_InstanceID%256,gl_InstanceID/256),0);vP=w;vT=t;vN=n;vC=C.rgb;vAO=C.a;vU=u;vW=wet;vR=rn.x;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,
 fragmentShader:`precision highp float;`+G_ENV+G_LIT+`in vec3 vP,vT,vN,vC;in float vU,vAO,vW,vR;out vec4 pc_fragColor;
#define gl_FragColor pc_fragColor
vec3 strandLit(vec3 T,vec3 N,vec3 V,vec3 l,vec3 al,float sh,float wet,float thin){float tl=dot(T,l),st=sqrt(max(0.,1.-tl*tl));float nl=dot(N,l),wr=clamp((nl+.38)/1.38,0.,1.);
 vec3 o=al*st*wr*wr*sh*1.05;vec3 H=normalize(l+V);float g=(vR-.5)*.16;vec3 t1=normalize(T-N*(.10+g)),t2=normalize(T+N*(.16+g));
 float a1=dot(t1,H),a2=dot(t2,H);float vis=smoothstep(-.15,.35,nl)*sh;
 o+=vis*(pow(max(1.-a1*a1,0.),mix(70.,130.,wet))*mix(.10,.55,wet)*vec3(1.)+pow(max(1.-a2*a2,0.),12.)*.34*al);
 o+=al*pow(max(dot(-V,l),0.),3.)*thin*1.5*smoothstep(0.,.8,sh+.25);return o;}
void main(){vec3 T=normalize(vT),V=normalize(cameraPosition-vP),N0=normalize(vN);vec3 ns=normalize(V-T*dot(T,V));vec3 N=normalize(mix(N0,ns,.28));
 vec3 al=vC*mix(.74,1.10,vU)*mix(.86,1.12,fract(vR*7.3));al=mix(al,al*al*.55+al*.16,smoothstep(.05,.6,vW));
 float ao=mix(.46,1.,smoothstep(0.,.75,vU))*mix(.35,1.,vAO);float rim=1.-abs(dot(N0,V)),thin=rim*smoothstep(.2,1.,vU);
 float s=shade(vP,.012,26.);
 vec3 c=irr(normalize(mix(N,T,.18)))*al*ao*1.15+irr(reflect(-V,N))*pow(rim,3.)*.10*ao;
 c+=strandLit(T,N,V,L,al,s*mix(.45,1.,ao),vW,thin)*Lc;
 vec3 lv=lampP-vP;float ld=dot(lv,lv);c+=strandLit(T,N,V,normalize(lv),al,mix(.4,1.,ao),vW,thin)*lampC/(ld+.25);
 gl_FragColor=vec4(c,1.);${G_OUT}}`});
const strook=n=>{const g=new T.InstancedBufferGeometry(),p=[],q=[];for(let i=0;i<=n;i++)p.push(-1,i/n,0,1,i/n,0);for(let i=0;i<n;i++){const a=i*2;q.push(a,a+1,a+2,a+1,a+3,a+2)}g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setIndex(q);return g};const hgS=strook(3);const hair=new T.Mesh(hg,hairM);hair.frustumCulled=false;scene.add(hair);
const sg=strook(2);const hairS=SM({side:T.DoubleSide,vertexShader:G_HAIR+`uniform vec3 L;void main(){vec3 r,p,t,n;float wet;vec4 rn;strand(gl_InstanceID*2,position.y*.9,r,p,t,n,wet,rn);vec3 s=normalize(cross(t,L)+1e-5);gl_Position=projectionMatrix*viewMatrix*vec4(r+p+s*position.x*.020*(1.-.6*position.y),1.);}`,fragmentShader:`precision mediump float;out vec4 o;void main(){o=vec4(1.);}`});
const hs=new T.Mesh(sg,hairS);hs.frustumCulled=false;shScene.add(hs);sg.instanceCount=NH>>1;
// ---------- huid ----------
const sgeo=new T.BufferGeometry(),fl=(k,s)=>Float32Array.from(D(k),x=>x*s);
sgeo.setAttribute('position',new T.BufferAttribute(fl('sP',PS),3));sgeo.setAttribute('normal',new T.BufferAttribute(fl('sN',1/127),3));sgeo.setAttribute('bi',new T.BufferAttribute(fl('sB',1),4));sgeo.setAttribute('bw',new T.BufferAttribute(fl('sW',1/255),4));
{const c=D('sC'),a=D('sA'),n=a.length,o=new Float32Array(n*4);for(let i=0;i<n;i++){for(let k=0;k<3;k++)o[i*4+k]=Math.pow(c[i*3+k]/255,2.2);o[i*4+3]=a[i]/255}sgeo.setAttribute('col',new T.BufferAttribute(o,4))}
sgeo.setIndex(new T.BufferAttribute(D('sT'),1));
const skV=G_SKIN+`in vec4 bi,bw,col;out vec3 vP,vN;out vec4 vC;void main(){mat4 M=sk(bones,bi,bw);vec4 p=M*vec4(position,1.);vP=p.xyz;vN=mat3(M)*normal;vC=col;gl_Position=projectionMatrix*viewMatrix*p;}`;
const skin=new T.Mesh(sgeo,SM({vertexShader:skV,fragmentShader:`precision highp float;`+G_ENV+G_LIT+`in vec3 vP,vN;in vec4 vC;out vec4 pc_fragColor;
#define gl_FragColor pc_fragColor
void main(){vec3 N=normalize(vN),a=vC.rgb*.55;float s=shade(vP,.012,30.);vec3 lv=lampP-vP;vec3 c=a*(irr(N)*.55*vC.a+Lc*max(dot(N,L),0.)*s*.6+lampC*max(dot(N,normalize(lv)),0.)/(dot(lv,lv)+.25)*.5);gl_FragColor=vec4(c,1.);${G_OUT}}`}));
skin.frustumCulled=false;scene.add(skin);
const skS=new T.Mesh(sgeo,SM({vertexShader:skV,fragmentShader:`precision mediump float;out vec4 o;void main(){o=vec4(1.);}`}));skS.frustumCulled=false;shScene.add(skS);
// ---------- losse delen ----------
const headG=new T.Group(),tailG=new T.Group(),buckG=new T.Group();for(const g of[headG,tailG,buckG]){g.matrixAutoUpdate=false;scene.add(g)}
const geo=k=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(fl(k+'P',PS),3));g.setAttribute('normal',new T.BufferAttribute(fl(k+'N',1/127),3));g.setIndex(new T.BufferAttribute(D(k+'T'),1));return g};
const G_PROP=`out vec3 vP,vN,vO;void main(){vec4 p=modelMatrix*vec4(position,1.);vP=p.xyz;vO=position;vN=mat3(modelMatrix)*normal;gl_Position=projectionMatrix*viewMatrix*p;}`;
const propM=(alb,metal,rough,extra='')=>SM({side:T.DoubleSide,vertexShader:G_PROP,fragmentShader:`precision highp float;`+G_ENV+G_LIT+`uniform sampler2D envT;in vec3 vP,vN,vO;out vec4 pc_fragColor;
#define gl_FragColor pc_fragColor
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);float o=0.;for(int k=0;k<8;k++){vec3 q=vec3(k&1,(k>>1)&1,(k>>2)&1);vec3 w=mix(1.-f,f,q);o+=w.x*w.y*w.z*fract(sin(dot(i+q,vec3(12.99,78.23,37.72)))*43758.5);}return o;}
vec3 er(vec3 d,float l){float c=cos(rot),s=sin(rot);d=vec3(c*d.x-s*d.z,d.y,s*d.x+c*d.z);return textureLod(envT,vec2(atan(d.x,d.z)/6.2832+.5,asin(clamp(d.y,-1.,1.))/3.1416+.5),l).rgb*amb;}
void spec(vec3 N,vec3 V,vec3 l,float r,inout float o){vec3 H=normalize(l+V);float a=r*r,nh=max(dot(N,H),0.),q=nh*nh*(a*a-1.)+1.;o=a*a/(3.14*q*q)*.25*max(dot(N,l),0.);}
void main(){vec3 V=normalize(cameraPosition-vP),N=normalize(vN);if(dot(N,V)<0.)N=-N;vec3 al=${alb};float r=${rough},m=${metal};${extra}
 float s=shade(vP,.004,90.),f=pow(1.-max(dot(N,V),0.),5.);vec3 F=mix(vec3(.04),al,m);F+=(1.-F)*f*(1.-r);vec3 lv=lampP-vP,ll=normalize(lv);float at=1./(dot(lv,lv)+.25),s1,s2;spec(N,V,L,r,s1);spec(N,V,ll,r,s2);
 vec3 c=al*(1.-m)*(irr(N)+Lc*max(dot(N,L),0.)*s+lampC*at*max(dot(N,ll),0.))+F*er(reflect(-V,N),r*7.)+F*(Lc*s1*s+lampC*at*s2);gl_FragColor=vec4(c,1.);${G_OUT}}`});
const zinc=propM('vec3(.60,.65,.67)','1.','.30','float q=n3(vO*22.);float q2=n3(vO*vec3(90.,9.,90.));al*=.80+.34*q;r=.24+.20*q+.10*q2;');
const buck=new T.Mesh(geo('b'),zinc),hold=new T.Mesh(geo('q'),propM('vec3(.95,.55,.05)','0.','.35')),rub=new T.Mesh(geo('r'),propM('vec3(.03,.035,.04)','0.','.45'));
buckG.add(buck);const hoedM=new T.Mesh(new T.BufferGeometry());hoedM.visible=false;buckG.add(hoedM);tailG.add(hold,rub);
const depthM=new T.MeshBasicMaterial({side:T.DoubleSide});const props=[[buck,buckG],[hold,tailG],[rub,tailG]];
for(const p of props){const m=new T.Mesh(p[0].geometry,depthM);m.matrixAutoUpdate=false;m.frustumCulled=false;p[0].frustumCulled=false;shScene.add(m);p.push(m)}
// ---------- hoogwerker uit Blender ----------
const D2=k=>{const[o,n,t]=man2[k];return new TY[t](raw2,o,n)},glow={hl:{value:.6},fl:{value:0}};
const src=propM('pow(vC,vec3(2.2))','vM.x','vM.y').fragmentShader.replace('in vec3 vP,vN,vO;','in vec3 vP,vN,vO,vC;in vec4 vM;uniform float hl,fl;')
 .replace(/float s=shade\(vP,.004,90.\)/,`float q=n3(vO*7.)*.6+n3(vO*23.)*.4;float vuil=smoothstep(.95,.25,vP.y+q*.35)*.30;al*=.93+.12*q;al=mix(al,vec3(.17,.135,.10),vuil*(1.-m));r=clamp(r+(q-.5)*.22+vuil*.4,.08,.95);float s=shade(vP,.004,60.)`)
 .replace('vec3 c=al*(1.-m)*(irr(N)+','vec3 c=al*(1.-m)*(irr(N)*1.55*vM.w+').replace('+F*er(reflect(-V,N),r*7.)','+F*er(reflect(-V,N),r*7.)*mix(1.,vM.w,.8)+al*vec3(.62,.46,.30)*step(vP.z,-1.97)*step(-3.7,vP.z)*step(2.9,vP.x)*step(vP.x,9.5)*step(2.1,vP.y)*(1.-.35*nachtK)+al*(vM.z>.9?hl:vM.z>.5?.15+fl*3.:vM.z>.25?nachtK*step(.45,fract(sin(dot(floor(vP.xy*.62),vec2(12.9,78.2)))*437.5))*7.:vM.z*.4)+(vM.z>.25&&vM.z<.4?vec3(1.6,.75,.18)*nachtK*step(.45,fract(sin(dot(floor(vP.xy*.62),vec2(12.9,78.2)))*437.5)):vec3(0.))');
const liftM=SM({uniforms:glow,side:T.DoubleSide,vertexShader:G_PROP.replace('out vec3 vP,vN,vO;','in vec3 aC;in vec4 aM;out vec3 vP,vN,vO,vC;out vec4 vM;').replace('vO=position;','vO=position;vC=aC;vM=aM;'),fragmentShader:src});
const wgeo=(k,P=PST)=>{const d=P[k],g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(d.P,3));g.setAttribute('normal',new T.BufferAttribute(d.N,3));g.setAttribute('aC',new T.BufferAttribute(d.C,3,true));g.setAttribute('aM',new T.BufferAttribute(d.M,4,true));g.setIndex(new T.BufferAttribute(d.T,1));return g};
const lgeo=k=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(Float32Array.from(D2(k+'P'),x=>x*3/32767),3));g.setAttribute('normal',new T.BufferAttribute(Float32Array.from(D2(k+'N'),x=>x/127),3));g.setAttribute('aC',new T.BufferAttribute(D2(k+'C'),3,true));g.setAttribute('aM',new T.BufferAttribute(D2(k+'M'),4,true));g.setIndex(new T.BufferAttribute(D2(k+'T'),1));return g};
const LG={};for(const k of['ch','wh','a1','a2','cy','ro','tb','pl'])LG[k]=lgeo(k);
const unit=k=>{const g=new T.Group();g.matrixAutoUpdate=false;const m=new T.Mesh(LG[k],liftM);m.frustumCulled=false;g.add(m);scene.add(g);const d=new T.Mesh(LG[k],depthM);d.matrixAutoUpdate=false;d.frustumCulled=false;shScene.add(d);props.push([m,g,null,d].filter(Boolean));units.push(g);return g};
hoedM.material=liftM;hoedM.frustumCulled=false;{const d=new T.Mesh(hoedM.geometry,depthM);d.matrixAutoUpdate=false;d.frustumCulled=false;d.visible=false;shScene.add(d);props.push([hoedM,buckG,null,d].filter(Boolean));hoedM.sch=d}const hoedGeo={};function zetHoed(i){const h=HOEDEN[i]||HOEDEN[0],e=!i;buck.visible=e;props[0].at(-1).visible=e;hoedM.visible=hoedM.sch.visible=!e;if(!e){if(!hoedGeo[i]){const g=wgeo(h.k,PDI);g.applyMatrix4(new T.Matrix4().makeRotationZ(-.16).setPosition(.10,1.90,-.05));hoedGeo[i]=g}hoedM.geometry=hoedM.sch.geometry=hoedGeo[i]}}
const units=[],P={ch:unit('ch'),w:[0,1,2,3].map(()=>unit('wh')),a1:unit('a1'),a2:unit('a2'),c1:unit('cy'),r1:unit('ro'),c2:unit('cy'),r2:unit('ro'),tb:unit('tb'),pl:unit('pl')};
// Natuurkunde: vering per as, arm die meebuigt, bak die waterpas wil blijven en nazwaait
let WIN=LEVELS[0].ramen,LV=LEVELS[0],LN=0,HMAX=5.85;const HMIN=1.46,AL=2.35,WR=.52,K={sx:0,cx:0,x:0,vx:0,u:0,h:0,vh:0,ph:0,vph:0,H:HMIN,vH:0,Ht:2.6,fx:0,vfx:0,fy:0,vfy:0,th:0,vth:0,jx:0,jy:0,pp:new T.Vector3(),pv:new T.Vector3(),first:true};
const road=x=>{const d=((x-.5+1)%2+2)%2-1;return-.045*Math.exp(-d*d/.012)};
const MT=new T.Matrix4(),MB=new T.Matrix4(),ma=new T.Matrix4(),mb=new T.Matrix4(),RZ=(a)=>new T.Matrix4().makeRotationZ(a),TR3=(x,y,z=0)=>new T.Matrix4().makeTranslation(x,y,z);
function lift(dt){const k=K,up=(k.H-HMIN)/(HMAX-HMIN);
 const ax=clamp((k.u*2.7-k.vx)*5,-6,6);k.vx+=ax*dt;k.x+=k.vx*dt;
 const aH=clamp((k.Ht-k.H)*34-k.vH*10,-8,8),oH=k.vH;k.vH=clamp(k.vH+aH*dt,-2.6,2.6);k.H+=k.vH*dt;const a=(k.vH-oH)/dt;
 const rf=road(k.x+1.3),rr=road(k.x-1.3);k.vh+=(((rf+rr)/2-k.h)*170-k.vh*7-a*.16+k.jy*.3)*dt;k.h+=k.vh*dt;
 k.vph+=(((rf-rr)/2.6-k.ph)*130-k.vph*5+ax*(.42+.30*up)-a*.10-k.jx*-.10*(1+up))*dt;k.ph=clamp(k.ph+k.vph*dt,-.12,.12);
 const so=1-.55*up;k.vfy+=(-170*so*(k.fy+.05*S.fat)-5*k.vfy-a*.75+k.jy)*dt;k.fy=clamp(k.fy+k.vfy*dt,-.3,.3);
 k.vfx+=(-120*so*k.fx-4*k.vfx-ax*.75+k.jx)*dt;k.fx=clamp(k.fx+k.vfx*dt,-.34,.34);
 k.vth+=(-64*k.th-3*k.vth+ax*.55-k.jx*.35+S.shk*Math.sin(S.t*32)*9)*dt;k.th=clamp(k.th+k.vth*dt,-.22,.22);
 MT.makeTranslation(k.x,k.h+.5,0).multiply(RZ(k.ph)).multiply(TR3(0,-.5));
 MB.copy(MT).multiply(TR3(.75+k.fx,k.H+k.fy)).multiply(RZ(k.th-k.ph*.7));
 // emmertje als slinger
 const hk=new T.Vector3(-.62,.67,1.29).applyMatrix4(MB);if(k.first){k.pp.copy(hk).y-=.4;k.first=false}const old=k.pp.clone();k.pv.y-=14*dt;k.pv.multiplyScalar(Math.exp(-.7*dt));k.pp.addScaledVector(k.pv,dt);const dd=k.pp.clone().sub(hk).setLength(.4);const nr=new T.Vector3(0,0,1).transformDirection(MB),nd=dd.dot(nr);if(nd<-.01)dd.addScaledVector(nr,-.01-nd).setLength(.4);k.pp.copy(hk).add(dd);k.pv.copy(k.pp).sub(old).divideScalar(dt).clampLength(0,12);k.hk=hk;k.dd=dd}
function poseLift(){const k=K;P.ch.matrix.copy(MT);[[1.3,.86],[1.3,-.86],[-1.3,.86],[-1.3,-.86]].forEach(([x,z],i)=>P.w[i].matrix.makeTranslation(k.x+x,WR+road(k.x+x),z).multiply(RZ(-k.x/WR+i*.4)));
 const A=new T.Vector3(-1.46,.30,0).applyMatrix4(ma.copy(MT).invert().multiply(MB)),P0=new T.Vector3(-1.42,1.80,0),d=A.clone().sub(P0),l=Math.min(d.length(),AL*2-.004),u=d.clone().normalize(),h=Math.sqrt(AL*AL-l*l/4),E=P0.clone().addScaledVector(u,l/2).add(new T.Vector3(-u.y,u.x,0).multiplyScalar(h));
 const an=(a,b)=>Math.atan2(b.y-a.y,b.x-a.x),put=(g,a,t)=>g.matrix.copy(MT).multiply(TR3(a.x,a.y)).multiply(RZ(t)),at=(a,t,x,y)=>new T.Vector3(a.x+Math.cos(t)*x-Math.sin(t)*y,a.y+Math.sin(t)*x+Math.cos(t)*y,0);
 const t1=an(P0,E),t2=an(E,A);put(P.a1,P0,t1);put(P.a2,E,t2);const b1=new T.Vector3(-.72,1.46,0),e1_=at(P0,t1,.98,-.24),b2=at(P0,t1,1.34,.24),e2_=at(E,t2,.62,.21);
 put(P.c1,b1,an(b1,e1_));put(P.r1,e1_,an(b1,e1_));put(P.c2,b2,an(b2,e2_));put(P.r2,e2_,an(b2,e2_));P.tb.matrix.copy(MB);
 P.pl.matrix.compose(k.hk,new T.Quaternion().setFromUnitVectors(new T.Vector3(0,-1,0),k.dd.clone().normalize()),ONE);for(const g of units)g.matrixWorldNeedsUpdate=true}
// ---------- gevel met vuile ramen ----------
const FX=2.7,FW=7.0,FH=8.8,WZ=-1.75,WW=1.50,WH=1.36,SX=288,SY=362;
const pol=new Float32Array(8),cleanV=new Float32Array(8),shineT=new Float32Array(8).fill(9),hits=Array.from({length:24},()=>new T.Vector4());let nh=0;
const FU={simT:{value:null},raam:{value:Array.from({length:8},()=>new T.Vector4(-99,-99,.1,.1))},blok:{value:Array.from({length:3},()=>new T.Vector4(0,-9,0,0))},plop:{value:new T.Vector4()},schuim:{value:new Float32Array(8)},ijs:{value:new Float32Array(8)},vast:{value:new Float32Array(8)},stof:{value:0},taai:{value:1},vA:{value:V3(.24,.15,.06)},vB:{value:V3(.46,.33,.16)},top:{value:8.7},pol:{value:pol},shine:{value:shineT},hits:{value:hits},nh:{value:0},seed:{value:1},room:{value:0}};
const G_F=`uniform vec4 raam[8];float hh(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float nn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1.,0.)),f.x),mix(hh(i+vec2(0.,1.)),hh(i+1.),f.x),f.y);}
float inWin(vec2 p,out int id){id=-1;for(int i=0;i<8;i++){vec2 d=abs(p-raam[i].xy)-raam[i].zw;if(max(d.x,d.y)<0.){id=i;return 1.;}}return 0.;}`;
const mkF=()=>new T.WebGLRenderTarget(SX,SY,{type:FT,minFilter:T.NearestFilter,magFilter:T.NearestFilter,depthBuffer:false});let Fa=mkF(),Fb=mkF();
const POS=`vec2 pos(ivec2 i){return vec2(${FX}+(float(i.x)+.5)/${SX}.*${FW.toFixed(1)},(float(i.y)+.5)/${SY}.*${FH.toFixed(1)});}`;
const dirtM=SM({uniforms:FU,vertexShader:VS,fragmentShader:`precision highp float;uniform float seed;`+G_F+POS+`out vec4 o;void main(){vec2 p=pos(ivec2(gl_FragCoord.xy));int id;float g=inWin(p,id);vec2 q=p+seed*7.;float n=nn(q*2.2)*.5+nn(q*6.)*.3+nn(q*17.)*.2;float d=g*(.42+.75*n);
 for(int k=0;k<6;k++){vec2 c=raam[id<0?0:id].xy+(vec2(hh(vec2(float(k),float(id)+seed)),hh(vec2(float(k)+9.,float(id)+seed)))-.5)*vec2(1.3,1.1);float r=.05+.09*hh(vec2(float(k)+3.,seed+float(id)));d+=g*.75*smoothstep(r,r*.5,length((p-c)*vec2(1.,p.y<c.y?.45:1.)));}o=vec4(0.,d,0.,0.);}`});
// w = water, d = vastzittend vuil, s = vuil dat meestroomt, n = nat oppervlak
const flowM=SM({uniforms:FU,vertexShader:VS,fragmentShader:`precision highp float;precision highp sampler2D;uniform sampler2D simT;uniform vec4 hits[24],blok[3],plop;uniform int nh;uniform float pol[8],ijs[8],vast[8],stof,taai;`+G_F+POS+`out vec4 o;
vec4 at(ivec2 i){if(i.x<0||i.x>=${SX}||i.y>=${SY})return vec4(0.);return texelFetch(simT,ivec2(i.x,max(i.y,0)),0);}
int off(ivec2 i){float h=hh(floor(vec2(i)/vec2(4.,7.)));return h<.22?-1:h>.78?1:0;}
float glas(ivec2 i){int id;return inWin(pos(i),id);}
float uit(vec4 s,float g){return smoothstep(g>.5?.035:.06,g>.5?.30:.40,s.x)*.92;}
void main(){ivec2 i=ivec2(gl_FragCoord.xy);vec2 p=pos(i);int id;float g=inWin(p,id);vec4 s=at(i);float f=uit(s,g);
 float w=s.x*(1.-f),sd=s.z*(1.-f),d=s.y,in_=0.;
 bool dak=false;for(int k=0;k<3;k++)if(blok[k].w>0.&&abs(p.x-blok[k].x)<blok[k].z&&abs(p.y-blok[k].y)<0.0182)dak=true;if(!dak)for(int k=-1;k<=1;k++){ivec2 q=i+ivec2(k,1);if(q.x+off(q)==i.x){vec4 a=at(q);float fa=uit(a,glas(q));w+=a.x*fa;sd+=a.z*fa;in_+=a.x*fa;}}
 vec4 l=at(i-ivec2(1,0)),e=at(i+ivec2(1,0));float sp=.10*smoothstep(.25,.8,s.x+l.x+e.x);w+=sp*(l.x+e.x-2.*s.x);sd+=sp*(l.z+e.z-2.*s.z);
 float im=0.;for(int k=0;k<24;k++){if(k>=nh)break;vec2 q=p-hits[k].xy;float r=hits[k].z;im+=exp(-dot(q,q)/(r*r))*hits[k].w;}
 w+=im*.55;w=clamp(w,0.,2.2);sd=max(sd,0.);
 float room=max(w*1.15-sd,0.),pk=min(d*(1.-exp(-(im*.55+in_*.045+w*.006))),room);pk*=taai;if(g<.5)pk*=.35;if(id>=0&&ijs[id]>0.)pk=0.;d-=pk;sd+=pk;
 if(stof>.02&&id>=0&&vast[id]<.5)d=min(.95,d+stof*.0075*(.4+nn(p*5.+plop.z)));if(plop.w>0.&&g>.5){vec2 q=p-plop.xy;q.x+=.03*sin(p.y*40.);q.y*=q.y<0.?.42:1.3;d+=plop.w*smoothstep(plop.z,plop.z*.55,length(q));}float dry=1.-smoothstep(.01,.09,w),dp=sd*dry*.05;sd-=dp;d=min(d+dp*(g>.5?.45:.25),max(s.y,g>.5?.95:.55));
 w=max(0.,w-w*.0025-.00012);float n=max(s.w*.9988,smoothstep(0.,.05,w));
 if(id>=0&&pol[id]>0.){float k=pol[id];d*=1.-.10*k;sd*=1.-.12*k;}
 o=vec4(w,d,sd,n);}`});
const cntRT=new T.WebGLRenderTarget(8,1,{type:FT,minFilter:T.NearestFilter,magFilter:T.NearestFilter,depthBuffer:false});
const cntM=SM({uniforms:FU,vertexShader:VS,fragmentShader:`precision highp float;precision highp sampler2D;uniform sampler2D simT;uniform vec4 raam[8];out vec4 o;void main(){vec4 w=raam[int(gl_FragCoord.x)];float a=0.;for(int j=0;j<24;j++)for(int i=0;i<26;i++){vec2 u=(vec2(float(i),float(j))+.5)/vec2(26.,24.)*2.-1.;vec2 p=w.xy+u*w.zw*.96;vec2 t=vec2((p.x-${FX})/${FW.toFixed(1)},p.y/${FH.toFixed(1)});vec4 s=texelFetch(simT,ivec2(t*vec2(${SX}.,${SY}.)),0);a+=smoothstep(.22,.07,s.y+s.z*.6);}o=vec4(a/624.);}`});
const dirt=()=>{FU.seed.value=1+Math.random()*50;pass(dirtM,Fa);FU.simT.value=Fa.texture;pol.fill(0);shineT.fill(9)};
const plops=[];const flow=()=>{FU.nh.value=nh;pass(flowM,Fb);[Fa,Fb]=[Fb,Fa];FU.simT.value=Fa.texture;nh=0;{const q=plops.shift();q?FU.plop.value.set(...q):FU.plop.value.w=0}};
const cb=f32?new Float32Array(32):new Uint16Array(32),zetC=()=>{for(let i=0;i<8;i++)cleanV[i]=f32?cb[i*4]:T.DataUtils.fromHalfFloat(cb[i*4])};let leest=false;
// lezen zonder op de videokaart te wachten, anders hapert het beeld
const TEST=/test/.test(location.hash),readClean=()=>{if(leest)return;pass(cntM,cntRT);if(TEST){renderer.readRenderTargetPixels(cntRT,0,0,8,1,cb);zetC()}else{leest=true;const n=levelN;renderer.readRenderTargetPixelsAsync(cntRT,0,0,8,1,cb).then(()=>{if(n===levelN)zetC()}).catch(()=>{}).finally(()=>leest=false);gl.bindBuffer(gl.PIXEL_PACK_BUFFER,null)}};let levelN=0;
// muur: zelfde materiaal als de hoogwerker, maar wordt nat en krijgt vieze strepen
const SUV=`vec2 suv(vec2 p){return vec2((p.x-${FX})/${FW.toFixed(1)},p.y/${FH.toFixed(1)});}vec4 sim(vec2 p){vec2 t=suv(p)*vec2(${SX}.,${SY}.)-.5;ivec2 i=ivec2(floor(t)),m=ivec2(${SX-1},${SY-1});vec2 f=fract(t);ivec2 z=ivec2(0);return mix(mix(texelFetch(simT,clamp(i,z,m),0),texelFetch(simT,clamp(i+ivec2(1,0),z,m),0),f.x),mix(texelFetch(simT,clamp(i+ivec2(0,1),z,m),0),texelFetch(simT,clamp(i+ivec2(1,1),z,m),0),f.x),f.y);}`;
const wallF=src.replace('uniform float hl,fl;','uniform float hl,fl;uniform highp sampler2D simT;uniform float top;uniform vec3 vA;'+SUV).replace('vec3 F=mix(','if(vP.z>-1.80&&vP.y<top){vec4 q4=sim(vP.xy);al*=.84;float nat=q4.w*smoothstep(.2,.7,vN.z);al*=mix(1.,.70,nat);al=mix(al,vA*.95,clamp(q4.y*.35+q4.z*.6,0.,.30)*nat);r=mix(r,.22,nat*smoothstep(0.,.15,q4.x+.05*nat));}vec3 F=mix(').replace('smoothstep(.95,.25,vP.y+q*.35)*.30','smoothstep(1.2,.1,vP.y+q*.5)*.16');
const fageo=wgeo('hu',H0);
const fac=new T.Mesh(fageo,SM({uniforms:{...glow,...FU},side:T.DoubleSide,vertexShader:liftM.vertexShader,fragmentShader:wallF}));fac.frustumCulled=false;scene.add(fac);const facS=new T.Mesh(fageo,depthM);facS.frustumCulled=false;shStat.add(facS);
const worldF=src.replace(/float vuil=[^;]+;/,'float vuil=0.;').replace('vec3 F=mix(','if(vN.y>.9&&vP.y<.015&&vP.y>-.05){float g1=n3(vP*vec3(.55,1.,.9))+.35*n3(vP*vec3(2.3,1.,3.1)),g2=n3(vP*vec3(1.1,1.,1.9)+7.);al*=mix(.80,1.,smoothstep(.62,.66,g1));al=mix(al,al*vec3(1.22,1.10,.8),smoothstep(.62,.66,g2));al*=.93+.10*n3(vP*vec3(16.,1.,16.));}al*=.80;vec3 F=mix(').replace('(irr(N)*1.55*vM.w+','(irr(N)*1.42*vM.w+').replace('gl_FragColor=vec4(c,1.);','float mist=1.-exp(-max(-vP.z-6.,0.)*.026);c=mix(c,hor*.80,mist);gl_FragColor=vec4(c,1.);');const worldM=SM({uniforms:glow,side:T.FrontSide,vertexShader:liftM.vertexShader,fragmentShader:worldF});
const wmesh=(k,sha)=>{const m=new T.Mesh(wgeo(k),worldM);scene.add(m);if(sha){const d=new T.Mesh(m.geometry,depthM);shStat.add(d)}return m};const stM=wmesh('st',1),stS=shStat.children.at(-1),veM=wmesh('ve');
const wolken=[[-14,13,-34,1.9],[2,17,-40,2.5],[15,12.5,-36,2.1],[29,16,-42,2.7],[-30,17,-42,2.4]].map(([x,y,z,q])=>{const m=wmesh('wo');m.position.set(x,y,z);m.scale.setScalar(q);return m}),ballon=wmesh('ba');ballon.position.set(-3.4,9.4,-13);const draai=new T.Mesh(new T.BufferGeometry(),worldM);draai.frustumCulled=false;draai.position.set(8.4,5.0,-15);draai.visible=false;scene.add(draai);
const glassM=SM({transparent:true,depthWrite:false,premultipliedAlpha:true,uniforms:FU,vertexShader:`out vec3 vP;void main(){vec4 p=modelMatrix*vec4(position,1.);vP=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,fragmentShader:`precision highp float;`+G_ENV+G_LIT+`uniform sampler2D envT;uniform highp sampler2D simT;uniform float shine[8],schuim[8],ijs[8],room;uniform vec3 vA,vB;`+G_F+SUV+`in vec3 vP;out vec4 pc_fragColor;
#define gl_FragColor pc_fragColor
vec3 er(vec3 d,float l){float c=cos(rot),s=sin(rot);d=vec3(c*d.x-s*d.z,d.y,s*d.x+c*d.z);return textureLod(envT,vec2(atan(d.x,d.z)/6.2832+.5,asin(clamp(d.y,-1.,1.))/3.1416+.5),l).rgb*amb;}
void main(){int id;inWin(vP.xy,id);if(id<0)id=0;vec2 c=(vP.xy-raam[id].xy)/raam[id].zw;vec4 s=sim(vP.xy);float e=.045;float wx=sim(vP.xy+vec2(e,0.)).x-sim(vP.xy-vec2(e,0.)).x,wy=sim(vP.xy+vec2(0.,e)).x-sim(vP.xy-vec2(0.,e)).x;
 float tr=smoothstep(.02,.16,s.x);vec3 N=normalize(vec3(-vec2(wx,wy)*.9*tr,1.)),V=normalize(cameraPosition-vP);
 float sh_=shade(vP+vec3(0.,0.,.06),.006,60.),fr=.10+.90*pow(1.-max(dot(N,V),0.),4.);vec3 R=reflect(-V,N);
vec3 col=er(R,1.6)*(fr*.62);float A=.05+fr*.35+tr*.08;vec3 H=normalize(L+V);col+=Lc*sh_*pow(max(dot(N,H),0.),180.)*1.2*smoothstep(.16,.6,s.x);
 // vuil
 float n=nn(vP.xy*9.+3.)*.6+nn(vP.xy*31.)*.4,dk=s.y*(.60+.80*n);float a=1.-exp(-dk*3.4);vec3 dc=mix(vA,vB,n*.6)*mix(1.,.62,s.w);vec3 lit=irr(vec3(0.,0.,1.))+Lc*max(L.z,0.)*sh_;
 a*=.95;col=mix(col,dc*lit*.86,a);A=mix(A,1.,a);float br=clamp(s.z/(s.x+.10),0.,1.)*tr;br*=.62;col=mix(col,mix(vA,vB,.25)*.9*lit,br);A=mix(A,1.,br);
 col+=Lc*sh_*pow(max(dot(N,H),0.),90.)*.5*smoothstep(.16,.6,s.x);
 float st=shine[id];if(st<1.2){float b=c.x*.6+c.y*.35+2.0-st*3.6;col+=vec3(1.)*smoothstep(.22,.0,abs(b))*.9;vec2 q=abs(c-vec2(.55,.55));float k=max(0.,sin(st*2.6));col+=vec3(1.)*k*(smoothstep(.02,0.,q.x*q.y*8.)*smoothstep(.40,.0,q.x+q.y));}
 float yk=ijs[id];if(yk>0.){vec2 u=vP.xy*3.4;vec2 iu=floor(u);float b0=9.,b1=9.;vec2 cel=vec2(0.);for(int yy=-1;yy<=1;yy++)for(int xx=-1;xx<=1;xx++){vec2 c0=iu+vec2(float(xx),float(yy));vec2 o_=c0+.5+.42*vec2(sin(hh(c0)*40.),cos(hh(c0+3.)*40.))-u;float l_=length(o_);if(l_<b0){b1=b0;b0=l_;cel=c0;}else if(l_<b1)b1=l_;}
   float kr=smoothstep(.10,.02,b1-b0),h_=hh(cel+5.),ran=max(abs(c.x),abs(c.y)),mk=smoothstep(1.-yk*1.15-.12,1.-yk*1.15+.10,ran*.55+h_*.45);vec3 N2=normalize(vec3((hh(cel)-.5)*.7,(hh(cel+1.)-.5)*.7,1.));vec3 yc=mix(vec3(.42,.72,.96),vec3(.80,.93,1.),h_)*(irr(N2)*1.1+Lc*.45*sh_*max(dot(N2,L),0.))+er(reflect(-V,N2),1.)*.22+Lc*sh_*pow(max(dot(N2,H),0.),40.)*.6;yc=mix(yc,vec3(1.)*(irr(N2)+Lc*.3*sh_),kr*mix(.35,1.,1.-yk));col=mix(col,yc,mk*.90);A=mix(A,1.,mk*.90);}
  float sf=schuim[id];if(sf>.0){vec2 u=vP.xy*7.;u.y+=sf*3.;float b0=9.,b1=9.;vec2 iu=floor(u);for(int yy=-1;yy<=1;yy++)for(int xx=-1;xx<=1;xx++){vec2 c0=iu+vec2(float(xx),float(yy));vec2 o_=c0+.5+.36*vec2(sin(hh(c0)*40.),cos(hh(c0+3.)*40.))-u;float l_=length(o_)/(.55+.45*hh(c0+9.));if(l_<b0)b0=l_;}float rand=c.y*.5+.5+.10*sin(c.x*5.+sf*9.)+.06*sin(c.x*13.);float m_=smoothstep(rand-.04,rand+.02,min(1.,(1.-sf)*14.)*1.4*(sf*1.25))*step(.001,sf);vec3 w_=mix(vec3(1.),vec3(.62,.86,1.),smoothstep(.35,1.,b0))*(irr(normalize(vec3(0.,.5,1.)))*1.0+Lc*.45*sh_);col=mix(col,w_,m_);A=mix(A,1.,m_);}
 gl_FragColor=vec4(col,clamp(A,0.,1.));${G_OUT}}`});
const glasG=new T.Group();scene.add(glasG);
const ring=new T.Group();ring.position.z=-1.34;for(const[a,b,k,o]of[[.135,.235,0x12333b,.55],[.155,.215,0xffffff,.95],[0,.045,0xffffff,.95]]){const m=new T.Mesh(new T.RingGeometry(a,b,36),new T.MeshBasicMaterial({color:k,transparent:true,opacity:o,depthWrite:false,toneMapped:false}));m.renderOrder=6+(k?1:0);ring.add(m)}scene.add(ring);
const game={ok:Array(8).fill(false),trap:Array(8).fill(0),done:false,t:0,n:0};let rust=0,flowT=0;
function gameStep(dt){if(nh)rust=0;rust+=dt;flowT=Math.min(flowT+dt,.05);if(rust<7)while(flowT>=1/61){flowT-=1/60;flow()}else flowT=0;for(let i=0;i<8;i++){shineT[i]+=dt;pol[i]=Math.max(0,pol[i]-dt*.6)}
 if(++game.n%14===0&&rust<7.5){readClean();for(let i=0;i<WIN.length;i++){const st_=Math.floor(cleanV[i]*9);if(!game.ok[i]&&st_>(game.trap[i]||0)&&G.mode==='speel'){game.trap[i]=st_;geluid.trap(st_)}if(!game.ok[i]&&cleanV[i]>(LV.poort&&LV.poort[2]===i?.66:.86)){game.ok[i]=true;pol[i]=1;FU.vast.value[i]=1;shineT[i]=0;S.happy=1;raamKlaar(i);if(!Dt.open[i])Dt.rij.push(i)}else if(game.ok[i]&&pol[i]<=0&&cleanV[i]<(LV.duif||LV.slak||LV.baas?.76:.55)){game.ok[i]=false;FU.vast.value[i]=0;game.trap[i]=7}}}
 FU.room.value+=(nachtN-FU.room.value)*(1-Math.exp(-3*dt));spelStap(dt)}
// ---------- ogen ----------
const ER=.262,eyeC=[V3(.262,1.44,.475),V3(-.262,1.44,.475)],eyeU={gaze:{value:V3(0,0,1)},pup:{value:.5},lid:{value:0},low:{value:0},wor:{value:0},hInv:{value:new T.Matrix3()}};
const mkEyes=(eyeC,ER,eyeU,par)=>eyeC.map((c,i)=>{const m=new T.Mesh(new T.SphereGeometry(ER,56,40),SM({uniforms:{...eyeU,side:{value:i?-1:1},ga:{value:V3(0,0,1)}},vertexShader:`out vec3 vP,vN,vO;void main(){vec4 p=modelMatrix*vec4(position,1.);vP=p.xyz;vO=normalize(position);vN=mat3(modelMatrix)*normal;gl_Position=projectionMatrix*viewMatrix*p;}`,
fragmentShader:`precision highp float;`+G_ENV+G_LIT+`uniform sampler2D envT;uniform vec3 ga;uniform float pup,lid,low,side,wor;uniform vec3 lidC;uniform mat3 hInv;in vec3 vP,vN,vO;out vec4 pc_fragColor;
#define gl_FragColor pc_fragColor
float hs(float n){return fract(sin(n*12.9898)*43758.5);}float ns(float x){float i=floor(x),f=fract(x);return mix(hs(i),hs(i+1.),f*f*(3.-2.*f));}
vec3 er(vec3 d,float l){float c=cos(rot),s=sin(rot);d=vec3(c*d.x-s*d.z,d.y,s*d.x+c*d.z);return textureLod(envT,vec2(atan(d.x,d.z)/6.2832+.5,asin(clamp(d.y,-1.,1.))/3.1416+.5),l).rgb*amb;}
void main(){vec3 V=normalize(cameraPosition-vP),N=normalize(vN),n=normalize(vO),g=normalize(ga),Vl=normalize(hInv*V),Ll=normalize(hInv*L);
 vec3 x=normalize(cross(vec3(0.,1.,0.),g)),y=cross(g,x);vec2 q=vec2(dot(n,x),dot(n,y));float front=step(0.,dot(n,g));
 vec2 vq=vec2(dot(Vl,x),dot(Vl,y));float IR=.80;float edge=smoothstep(IR+.02,IR-.02,length(q));vec2 iq=q-vq*.13*edge*(1.-length(q)/IR*.6);float rr=length(iq)/IR,an=atan(iq.y,iq.x);
 float s=shade(vP,.006,60.);vec3 lv=lampP-vP,ll=normalize(lv);float at=1./(dot(lv,lv)+.25);
 vec3 dif=irr(N)+Lc*clamp((dot(N,L)+.25)/1.25,0.,1.)*mix(.35,1.,s)*.8+lampC*at*clamp((dot(N,ll)+.2)/1.2,0.,1.);
 vec3 scl=vec3(.90,.90,.88)*mix(.72,1.,smoothstep(1.,.35,length(q)));
 float fib=ns(an*9.+40.)*.5+ns(an*23.+90.)*.3+ns(an*51.+7.)*.2;vec3 ir=mix(vec3(.14,.045,.012),vec3(.46,.18,.04),smoothstep(.45,1.,rr)*.55+fib*.45);
 vec2 lq=vec2(dot(Ll,x),dot(Ll,y));float glow=smoothstep(.1,1.,dot(normalize(iq+1e-4),-normalize(lq+vec2(0.,.35))))*smoothstep(.35,.85,rr);ir+=vec3(.95,.45,.10)*glow*.6;
 ir*=mix(1.,.16,smoothstep(.80,1.,rr));float pd=smoothstep(pup+.035,pup-.035,rr);ir=mix(ir,vec3(.006,.005,.007),pd);
 vec3 c=mix(scl,ir,edge*front)*dif;
 float fr=.045+.955*pow(1.-max(dot(N,V),0.),5.);vec3 R=reflect(-V,N);c+=er(R,1.2)*fr*1.1;c+=Lc*s*smoothstep(.9975,.9990,dot(R,L))*4.;c+=lampC*at*smoothstep(.985,.990,dot(R,ll))*2.5;
 vec2 k1=q-vec2(-.24,.33)-lq*vec2(.10,.05),k2=q-vec2(.25,-.27);float cat=smoothstep(.150,.125,length(k1*vec2(1.,.86)))+.55*smoothstep(.066,.050,length(k2));c+=cat*front*(irr(vec3(0.,1.,0.))*.9+Lc*.35+lampC*at*.4+.06);
 float up=n.y+(.12+.42*wor)*n.x*side;float ul=mix(1.22,-.16,lid)-.22*n.x*n.x*(1.-lid);float lo=mix(-1.15,.42,low)-.70*n.x*n.x*low;
 float a1=smoothstep(ul-.012,ul+.012,up),a2=smoothstep(lo+.012,lo-.012,n.y);float ld=max(a1,a2);c*=mix(1.,.45,smoothstep(ul-.30,ul,up))*mix(1.,.7,smoothstep(lo+.15,lo,n.y));
 float fu=ns(n.x*70.+sin(n.y*30.)*2.)*.5+ns(n.x*150.+n.y*20.)*.5;vec3 lc=lidC*mix(.55,1.1,fu);float ln=max(smoothstep(.035,.0,abs(up-ul)),smoothstep(.03,.0,abs(n.y-lo))*step(.05,low));lc*=mix(1.,.25,ln);
 c=mix(c,1.25*lc*(irr(normalize(N+vec3(0.,.5,0.)))+Lc*max(dot(N,L),0.)*s+lampC*at*max(dot(N,ll),0.)),ld);
 gl_FragColor=vec4(c,1.);${G_OUT}}`}));m.position.copy(c);m.frustumCulled=false;par.add(m);return m});eyeU.lidC={value:V3(.80,.115,.065)};const eyes=mkEyes(eyeC,ER,eyeU,headG);
// ---------- omgeving en vloer ----------
const sky=new T.Mesh(new T.PlaneGeometry(2,2),SM({depthWrite:false,uniforms:{iv:{value:new T.Matrix4()}},vertexShader:`uniform mat4 iv;out vec3 d;void main(){vec4 p=iv*vec4(position.xy,1.,1.);d=p.xyz/p.w-cameraPosition;gl_Position=vec4(position.xy,1.,1.);}`,
 fragmentShader:`precision highp float;`+G_ENV+`uniform float amb;in vec3 d;out vec4 pc_fragColor;
#define gl_FragColor pc_fragColor
void main(){gl_FragColor=vec4(env(normalize(d),.5),1.);${G_OUT}}`}));sky.frustumCulled=false;sky.renderOrder=3;scene.add(sky);
const PU={padA:{value:V3()},padB:{value:V3()},padC:{value:V3()},gA:{value:V3()},gB:{value:V3()},gC:{value:V3()}};
const floor=new T.Mesh(new T.PlaneGeometry(70,3.3).rotateX(-Math.PI/2),SM({uniforms:PU,vertexShader:`out vec3 vP;void main(){vP=position+vec3(5.,0.,.36);gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.);}`,
 fragmentShader:`precision highp float;`+G_ENV+G_LIT+`uniform vec3 bo,padA,padB,padC;in vec3 vP;out vec4 pc_fragColor;
#define gl_FragColor pc_fragColor
float hz(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5);}
void main(){vec2 g=vP.xz*vec2(2.,2.6);g.x+=mod(floor(g.y),2.)*.5;vec2 id=floor(g),f=abs(fract(g)-.5);float vo=smoothstep(.5,.40,max(f.x,f.y*1.02));float tint=hz(id);
 vec3 al=mix(padA,padB,tint)*mix(.45,1.,vo)*(.94+.12*hz(floor(vP.xz*60.)));al=mix(al,padC,step(.86,hz(id+7.))*.5);
 vec2 e=fract(g)-.5;vec3 N=normalize(vec3(sign(e.x)*smoothstep(.34,.5,f.x)*.5,1.,sign(e.y)*smoothstep(.34,.5,f.y)*.5));float s=shade(vP,.010,60.);vec2 q=vP.xz-bo.xz;float ao=1.-.62*smoothstep(1.30,.55,length(pow(abs(q)/vec2(2.25,1.10),vec2(1.6))));ao*=mix(.6,1.,smoothstep(-1.29,-.95,vP.z));vec3 lv=lampP-vP;
 vec3 c=al*(irr(N)*1.25*ao+Lc*max(dot(N,L),0.)*s*ao+lampC*max(normalize(lv).y,0.)/(dot(lv,lv)+.25));gl_FragColor=vec4(c,1.);${G_OUT}}`}));floor.renderOrder=-5;scene.add(floor);
// ---------- gras: losse sprieten die meebuigen met de wind ----------
let grasM,GN=0;{const n=GN=Math.min(screen.width,screen.height)<700?5200:9000,g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-1,0,0,1,0,0,-.55,.55,0,.55,.55,0,0,1,0],3));g.setIndex([0,1,2,1,3,2,2,3,4]);const a=new Float32Array(n*4),b=new Float32Array(n*2);let k=0;while(k<n){const cx=-10+Math.random()*31,cz=2.35+Math.pow(Math.random(),1.5)*7.4,m=5+Math.random()*9|0;for(let i=0;i<m&&k<n;i++,k++){a.set([cx+(Math.random()-.5)*.42,cz+(Math.random()-.5)*.26,.10+Math.random()*.20,(Math.random()-.5)*1.1],k*4);b.set([Math.random(),Math.random()*6.28],k*2)}}
 g.setAttribute('g',new T.InstancedBufferAttribute(a,4));g.setAttribute('h',new T.InstancedBufferAttribute(b,2));g.instanceCount=n;const m=grasM=new T.Mesh(g,SM({uniforms:PU,side:T.DoubleSide,vertexShader:`uniform vec3 gA,gB,gC;in vec4 g;in vec2 h;uniform vec3 wind;uniform float time;out vec3 vP,vC;void main(){float y=position.y,k=g.w*.5+wind.x*.10+.10*sin(time*2.2+g.x*1.7+h.y*.4);vec3 p=vec3(g.x+position.x*.021+k*y*y*g.z*1.4,y*g.z,g.y);vP=p;vC=mix(mix(gA,gB,y),gC,h.x*y*.8);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
 fragmentShader:`precision highp float;`+G_ENV+G_LIT+`in vec3 vP,vC;out vec4 pc_fragColor;
#define gl_FragColor pc_fragColor
void main(){vec3 c=vC*(irr(vec3(0.,1.,0.))*1.1+Lc*(.18+.62*vast(vP)));gl_FragColor=vec4(c,1.);${G_OUT}}`}));m.frustumCulled=false;scene.add(m)}
// ---------- druppels ----------
const ND=1500,dropG=new T.InstancedBufferGeometry();{const s=new T.IcosahedronGeometry(1,1);dropG.setAttribute('position',s.attributes.position)}
const dA=new T.InstancedBufferAttribute(new Float32Array(ND*4),4),dV=new T.InstancedBufferAttribute(new Float32Array(ND*3),3);dA.setUsage(T.DynamicDrawUsage);dV.setUsage(T.DynamicDrawUsage);dropG.setAttribute('a',dA);dropG.setAttribute('v',dV);
const drops=new T.Mesh(dropG,SM({vertexShader:`in vec4 a;in vec3 v;out vec3 vP,vN;void main(){float sp=length(v);vec3 d=sp>.01?v/sp:vec3(0.,1.,0.);float st=1.+min(sp*.30,2.2);vec3 p=position;float k=dot(p,d);vec3 q=(p-d*k)/sqrt(st)+d*k*st;vP=a.xyz+q*a.w;vN=normalize((p-d*k)*sqrt(st)+d*k/st);gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.);}`,
 fragmentShader:`precision highp float;`+G_ENV+G_LIT+`in vec3 vP,vN;out vec4 pc_fragColor;
#define gl_FragColor pc_fragColor
void main(){vec3 N=normalize(vN),V=normalize(cameraPosition-vP);float f=.04+.96*pow(1.-max(dot(N,V),0.),4.);vec3 c=env(refract(-V,N,.72),0.)*vec3(.82,.95,1.)*.95+env(reflect(-V,N),0.)*f;c=mix(c,(zen*.5+hor*.6+Lc*.10)*vec3(.80,1.05,1.15),.45);c+=Lc*pow(max(dot(N,normalize(L+V)),0.),60.)*1.2;vec3 ll=normalize(lampP-vP);c+=lampC*pow(max(dot(N,normalize(ll+V)),0.),90.)*.5;gl_FragColor=vec4(c,1.);${G_OUT}}`}));drops.frustumCulled=false;scene.add(drops);
const dr=Array.from({length:ND},()=>({p:V3(0,-9,0),v:V3(),s:0,on:0,b:0}));let dn=0;
const drop=(p,v,s,b=0)=>{const d=dr[dn++%ND];d.p.copy(p);d.v.copy(v);d.s=s;d.on=1;d.b=b};
// lampbol
const bulb=new T.Mesh(new T.SphereGeometry(.07,20,14),new T.MeshBasicMaterial({color:new T.Color(6,4.6,2.6)}));bulb.visible=false;scene.add(bulb);
// ---------- licht ----------
const ENV=[
 {zen:[.08,.34,.86],hor:[.98,.66,.56],gnd:[.40,.38,.34],bld:[0,0,0],win:[0,0,0],sun:[.66,.42,.62],sc:[2.9,2.15,1.5],e:1.0,n:0},
 {zen:[.015,.27,.92],hor:[.26,.70,1.0],gnd:[.36,.42,.36],bld:[0,0,0],win:[0,0,0],sun:[.42,.76,.50],sc:[2.9,2.6,2.05],e:1.0,n:0},
 {zen:[.24,.19,.62],hor:[1.18,.52,.44],gnd:[.36,.26,.30],bld:[0,0,0],win:[0,0,0],sun:[-.52,.34,.62],sc:[3.1,1.95,1.25],e:1.0,n:.45},
 {zen:[.018,.05,.30],hor:[.09,.20,.55],gnd:[.05,.08,.17],bld:[0,0,0],win:[0,0,0],sun:[-.36,.66,.55],sc:[.50,.72,1.35],e:1.35,n:1}];
// lucht per wereld: zelfde dagritme, eigen kleur
const EB=ENV.map(e=>structuredClone(e)),zetLucht=w=>{const W=WERELDEN[w];EB.forEach((b,i)=>{let e=structuredClone(b);const m=(a,t)=>a.map((v,k)=>v+(t[k]*(Math.max(...a)/Math.max(...t))-v)*t[3]);if(W.lucht){e.zen=m(e.zen,W.lucht[0]);e.hor=m(e.hor,W.lucht[1])}if(W.zon)e.sc=e.sc.map((v,k)=>v*W.zon[k]);
 if(W.nacht){const v=[[.03,.03,.26],[.05,.03,.30],[.10,.04,.34],[.02,.04,.24]][i],h=[[.42,.10,.52],[.12,.24,.62],[.62,.14,.46],[.20,.10,.50]][i];e={...e,zen:v,hor:h,gnd:[.10,.08,.20],sun:[-.36,.66,.55],sc:[.95,.90,1.55],e:1.28,n:1}}
 if(W.ruimte)e={...e,zen:[.010,.012,.07],hor:[.10,.09,.30],gnd:[.46,.44,.60],sun:[[.66,.42,.62],[.42,.76,.5],[-.5,.4,.6],[.2,.8,.5]][i],sc:[2.7,2.55,2.6],e:1.08,n:.8};else if(!W.nacht)e.gnd=e.gnd.map((v,k)=>v+(e.hor[k]*.8-v)*.6);ENV[i]=e})};
let dagKlaar=false,dagVast=false,dag=.06,nachtN=0,dagT=9;const DAGDUUR=210;
let env=1;const cur={},KEYS=['zen','hor','gnd','bld','win','sun','sc'];for(const k of KEYS)cur[k]=V3(...ENV[1][k]);cur.e=ENV[1].e;
const envRT=new T.WebGLRenderTarget(512,256,{type:T.HalfFloatType,minFilter:T.LinearMipmapLinearFilter,magFilter:T.LinearFilter,generateMipmaps:true,wrapS:T.RepeatWrapping,depthBuffer:false}),lowRT=new T.WebGLRenderTarget(32,16,{type:FT,depthBuffer:false});
const zero={value:0},envM=sun=>SM({uniforms:{rot:zero},vertexShader:VS,fragmentShader:`precision highp float;`+G_ENV+`uniform vec2 sz;out vec4 o;void main(){vec2 u=gl_FragCoord.xy/sz;float a=(u.x-.5)*6.2832,e=(u.y-.5)*3.1416;o=vec4(min(env(vec3(sin(a)*cos(e),sin(e),cos(a)*cos(e)),${sun}),vec3(40.)),1.);}`});
const em1=envM('.4'),em2=envM('0.');em1.uniforms.sz={value:new T.Vector2(512,256)};em2.uniforms.sz={value:new T.Vector2(32,16)};
U.envT.value=envRT.texture;
function bakeEnv(){for(const[k,u]of[['zen','zen'],['hor','hor'],['gnd','gnd'],['bld','bld'],['win','win'],['sc','sunC']])U[u].value.copy(cur[k]);U.sunE.value.copy(cur.sun).normalize();
 pass(em1,envRT);pass(em2,lowRT);const b=f32?new Float32Array(2048):new Uint16Array(2048);renderer.readRenderTargetPixels(lowRT,0,0,32,16,b);
 sh.forEach(s=>s.set(0,0,0));for(let j=0;j<16;j++)for(let i=0;i<32;i++){const a=((i+.5)/32-.5)*6.2832,e=((j+.5)/16-.5)*Math.PI,x=Math.sin(a)*Math.cos(e),y=Math.sin(e),z=Math.cos(a)*Math.cos(e),w=Math.cos(e)*(6.2832/32)*(Math.PI/16),o=(j*32+i)*4;
  const c=[0,1,2].map(k=>f32?b[o+k]:T.DataUtils.fromHalfFloat(b[o+k])),q=[.2821,.4886*y,.4886*z,.4886*x,1.0925*x*y,1.0925*y*z,.3154*(3*z*z-1),1.0925*x*z,.5463*(x*x-y*y)];
  q.forEach((v,k)=>{sh[k].x+=c[0]*v*w;sh[k].y+=c[1]*v*w;sh[k].z+=c[2]*v*w})}}
let statD=true;const lcamS=new T.OrthographicCamera(-10,10,8.5,-8.5,.1,50),sRTS=new T.WebGLRenderTarget(2048,2048,{depthTexture:new T.DepthTexture(2048,2048,T.UnsignedIntType)});U.smapS.value=sRTS.depthTexture;
const lcam=new T.OrthographicCamera(-3.5,3.5,3.5,-3.5,.1,26),SZ=1536,sRT=new T.WebGLRenderTarget(SZ,SZ,{depthTexture:new T.DepthTexture(SZ,SZ,T.UnsignedIntType)});U.smap.value=sRT.depthTexture;
// ---------- skelet: gewrichten met veren ----------
const E=(s)=>[V3(s*.60,1.62,-.04),V3(s*.86,1.50,-.05),V3(s*1.16,1.12,-.03)];
const TRK=[V3(0,1.15,.5),V3(0,1.05,.8),V3(0,.95,1.02),V3(0,1.0,1.20),V3(0,1.17,1.27)];
const mk=(id,par,a,b,k,c,g=0)=>({id,par,a,l:b.clone().sub(a),k,c,g,x:b.clone(),v:V3(),pose:new T.Quaternion(),len:a.distanceTo(b)});
const J=[];for(let i=0;i<4;i++)J.push(mk(3+i,i?2+i:2,TRK[i],TRK[i+1],[260,210,170,150][i],[9,8,7,6][i]));
[1,-1].forEach((s,q)=>{const e=E(s);J.push(mk(7+q*2,2,e[0],e[1],150,6,3),mk(8+q*2,7+q*2,e[1],e[2],62,3.6,5))});
J.push(mk(11,0,V3(0,.5,-.55),V3(0,.6,-.98),210,7),mk(12,11,V3(0,.6,-.98),V3(0,.98,-1.2),130,5));
[1,-1].forEach((s,q)=>J.push(mk(13+q,0,V3(s*.66,.97,.2),V3(s*.84,.8,.55),150,8,3)));
[1,-1].forEach((s,q)=>J.push(mk(15+q,0,V3(s*.34,.34,0),V3(s*.36,.05,.17),520,16,0)));
const JB=Object.fromEntries(J.map(j=>[j.id,j]));
const S={fear:0,sw:0,aim:.7,aimT:.7,shk:0,p:V3(0,.0,0),v:V3(),ax:V3(),yaw:1.05,yv:0,tilt:new T.Vector2(),tv:new T.Vector2(),sq:0,sv:0,sl:V3(),slv:V3(),fat:.85,fatT:.85,fv:0,held:false,tgt:V3(),shakeT:0,squirt:false,happy:0,blink:0,nb:1.5,gaze:V3(0,0,1),gT:V3(0,0,1),ng:1,wet:0,bk:new T.Vector2(),bv:new T.Vector2(),t:0,crouch:0,scare:0,bob:0};
const m4=new T.Matrix4(),m5=new T.Matrix4(),q1=new T.Quaternion(),q2=new T.Quaternion(),e1=new T.Euler(),va=V3(),vb=V3(),vc=V3(),vd=V3(),ONE=V3(1,1,1);
const about=(out,par,piv,q,s=ONE,tr=null)=>{out.compose(tr?va.copy(piv).add(tr):piv,q,s);m5.makeTranslation(-piv.x,-piv.y,-piv.z);out.multiply(m5).premultiply(par)};
const PB=V3(0,.70,.03),PH=V3(0,1.0,0),PBK=V3(.10,1.95,-.07);
function body(dt){S.t+=dt;{const f=clamp((K.H-4.1)/1.5,0,1)*(1+Math.min(.5,Math.abs(K.th)*3+Math.abs(K.fx)*2));S.fear+=(Math.min(1,f)-S.fear)*(1-Math.exp(-3.2*dt))}const t=S.t,ril=S.fear*(.55+.45*Math.sin(S.t*2.3))*Math.sin(S.t*83),ov=vd.copy(S.v);
 lift(dt);S.p.set(0,.07,0).applyMatrix4(MB);if(!S.lp)S.lp=S.p.clone();S.v.copy(S.p).sub(S.lp).divideScalar(dt);S.lp.copy(S.p);
 S.ax.copy(S.v).sub(ov).divideScalar(dt);const ax=vb.copy(S.ax).clampLength(0,140);
 const air=false;S.sv-=clamp(ax.y,-40,40)*.085*dt*8;
 S.sv+=(-190*S.sq-11*S.sv)*dt;S.sq=clamp(S.sq+S.sv*dt,-.34,.30);S.sv-=S.fear*21*dt;
 S.tv.x+=((ax.z*.02-S.tilt.x)*70-S.tv.x*(air?3.2:9))*dt;S.tv.y+=((ax.x*-.022-S.tilt.y)*70-S.tv.y*(air?3.2:9))*dt;S.tilt.addScaledVector(S.tv,dt);S.tilt.clampLength(0,.24);
 S.slv.addScaledVector(ax,-.055*dt*6).addScaledVector(S.sl,-120*dt).multiplyScalar(Math.exp(-3.4*dt));S.sl.addScaledVector(S.slv,dt).clampLength(0,.13*(.35+S.fat));
 S.fv+=((S.fatT-S.fat)*60-S.fv*9)*dt;S.fat+=S.fv*dt;
 let sy=0,hy=0;S.shakeT=Math.max(0,S.shakeT-dt);const sk=S.shakeT>0?Math.min(1,S.shakeT*2.2)*Math.min(1,(1.7-S.shakeT)*5):0;U.shake.value=sk;S.shk=sk;if(sk){sy=Math.sin(t*32)*.34*sk;hy=Math.sin(t*32-1.1)*.42*sk}
 const br=Math.sin(t*2.1),kx=1-S.sq*.55;
 q1.setFromEuler(e1.set(S.tilt.x,0,-S.tilt.y+Math.sin(t*.9)*.012+K.th+ril*.016,'XYZ')).multiply(q2.setFromEuler(e1.set(0,S.yaw+sy,0,'YXZ')));
 bones[0].compose(vb.copy(S.p).add(vc.set(0,-Math.min(0,0),0)),q1,va.set(kx,1+S.sq,kx));
 const f=mix(.70,1.17,S.fat)*(1+br*.012);
 about(bones[1],bones[0],PB,q2.identity(),V3(f,mix(.90,1.06,S.fat),f),vc.copy(S.sl).applyQuaternion(q1.clone().invert()));
 // hoofd zakt iets in als de buik leeg is
 const dro=(1-S.fat)*.10;q2.setFromEuler(e1.set(dro+S.gaze.y*-.14+S.happy*.05-S.look*.0,S.gaze.x*.22+hy+ril*.03,Math.sin(t*.7)*.025+S.happy*Math.sin(t*3)*.05));
 about(bones[2],bones[0],PH,q2,V3(mix(.93,1.0,S.fat),1,mix(.93,1.0,S.fat)),vc.set(0,-(1-S.fat)*.05+br*.008,0));
 // houding
 S.bob=1;S.aim=mix(S.aim,S.aimT,1-Math.exp(-13*dt));const da=.80-S.aim+(S.squirt?0:.9*S.fear)+ril*.05;const sag=(1-S.fat)*.35;
 JB[3].pose.setFromEuler(e1.set(-.16+da*.15,.40,0));JB[4].pose.setFromEuler(e1.set(-.16+da*.28,.16,0));JB[5].pose.setFromEuler(e1.set(-.10+da*.32,0,0));JB[6].pose.setFromEuler(e1.set(.85+da*.25+Math.sin(t*1.7+1)*.08,0,0));
 for(const q of[0,1]){const s=q?-1:1;JB[7+q*2].pose.setFromEuler(e1.set(0,0,s*(.18*S.happy+.35*S.scare*(1-S.fear)-.42*S.fear+ril*.10-.35*(1-S.fat)*(1-S.fear)+Math.max(0,Math.sin(t*.8+q*2)-.93)*3)));JB[13+q].pose.setFromEuler(e1.set(-.55-.45*S.fear+ril*.08,0,s*(.35+.25*S.fear)+Math.sin(t*1.9+q)*.03));JB[15+q].pose.setFromEuler(e1.set(S.held?Math.sin(t*7+q*3)*.5:0,0,0))}
 JB[11].pose.setFromEuler(e1.set(0,Math.sin(t*(2+S.happy*8))*(.10+.42*S.happy),0));
 for(const j of J){const P=bones[j.par];const h=va.copy(j.a).applyMatrix4(P);const rl=vb.copy(j.l).applyQuaternion(j.pose);const rt=vc.copy(j.a).add(rl).applyMatrix4(P);const L=rt.distanceTo(h);
  j.v.addScaledVector(vd.copy(rt).sub(j.x),j.k*dt);j.v.multiplyScalar(Math.exp(-(j.c+(j.id>=3&&j.id<=6?13:0))*dt));j.v.y-=j.g*dt;j.v.addScaledVector(U.wind.value,dt*(j.id>=7&&j.id<=10?1.6:.2));if(gunHit&&j.id>=7&&j.id<=10)j.v.addScaledVector(U.gunD.value,dt*16*U.gun.value*(.7+.5*Math.sin(t*23+j.id)));
  const ox=vd.copy(j.x);j.x.addScaledVector(j.v,dt);const dd=j.x.clone().sub(h);const dl=dd.length()||1;dd.multiplyScalar(L/dl);
  const lim=j.id>=7&&j.id<=10?.62:j.id>=13?.8:1.1,rd=rt.sub(h).normalize(),cd=dd.clone().normalize(),an=rd.angleTo(cd);if(an>lim){cd.lerp(rd,1-lim/an).normalize();dd.copy(cd).multiplyScalar(L)}
  j.x.copy(h).add(dd);j.v.copy(j.x).sub(ox).divideScalar(dt).clampLength(0,40);
  m4.copy(P).invert();const loc=cd.transformDirection(m4),r0=j.l.clone().normalize();q2.setFromUnitVectors(r0,loc);about(bones[j.id],P,j.a,q2)}
 // emmer wiebelt los op zijn hoofd
 S.bv.x+=((S.ax.z*-.02-S.bk.x)*160-S.bv.x*6)*dt;S.bv.y+=((S.ax.x*.02+sy*1.2-S.bk.y)*160-S.bv.y*6)*dt;S.bk.addScaledVector(S.bv,dt).clampLength(0,.34);
}
// ---------- aanwijzen ----------
const ray=new T.Raycaster(),ndc=new T.Vector2(),hit={ok:false,p:V3(),n:V3()};
function pick(){hit.ok=false;let best=1e9;ray.setFromCamera(ndc,cam);const o=ray.ray.origin,d=ray.ray.direction;
 m4.copy(bones[0]).invert();const lo=o.clone().applyMatrix4(m4),ld=d.clone().transformDirection(m4),f=mix(.76,1,S.fat);
 for(const[c,r]of[[V3(0,.80,.03),V3(.93*f,.72,.90*f)],[V3(0,1.38,0),V3(.78,.66,.73)]]){const a=lo.clone().sub(c).divide(r),b=ld.clone().divide(r),A=b.dot(b),Bq=a.dot(b),C=a.dot(a)-1,q=Bq*Bq-A*C;if(q>0){const t=(-Bq-Math.sqrt(q))/A;const l=lo.clone().addScaledVector(ld,t),w=l.clone().applyMatrix4(bones[0]),D=w.distanceTo(o);if(t>0&&D<best){best=D;hit.ok=true;hit.p.copy(w);hit.n.copy(l.sub(c).divide(r).divide(r).normalize().transformDirection(bones[0]))}}}
 for(const[id,r]of[[4,.17],[5,.15],[6,.15],[7,.27],[8,.33],[9,.27],[10,.33],[13,.2],[14,.2],[12,.2]]){const c=JB[id].x.clone();if(id==8||id==10||id==7||id==9){const h=JB[id].a.clone().applyMatrix4(bones[JB[id].par]);c.lerp(h,.4)}const oc=o.clone().sub(c),b=oc.dot(d),q=b*b-oc.dot(oc)+r*r;if(q>0){const t=-b-Math.sqrt(q);if(t<best){best=t;hit.ok=true;hit.p.copy(o).addScaledVector(d,t);hit.n.copy(hit.p).sub(c).normalize()}}}
 return hit.ok}
const planeAt=(p)=>{const n=cam.getWorldDirection(vb.clone()),k=p.clone().sub(ray.ray.origin).dot(n)/ray.ray.direction.dot(n);return ray.ray.origin.clone().addScaledVector(ray.ray.direction,k)};
let mode='',gunHit=false,orb={t:.06,p:.035,tt:.06,pt:.035,z:.40,zt:.40},pinch=0,grab=0;const pts=new Map();
const setEnv=i=>{dag=i/4+.001;dagT=9};let envT=1;
const c=$('#c');const setN=e=>{const r=c.getBoundingClientRect();ndc.set((e.clientX-r.left)/r.width*2-1,1-(e.clientY-r.top)/r.height*2)};
const muur=()=>{ray.setFromCamera(ndc,cam);const o=ray.ray.origin,d=ray.ray.direction,k=(WZ-o.z)/d.z;return o.clone().addScaledVector(d,k)};
const mik=p=>{AT.x=clamp(p.x-STOPS[G.stop].col,-REIK,REIK);AT.y=clamp(p.y-tip.y,-3.6,3.0)};
c.addEventListener('pointerdown',e=>{geluid.start();try{c.setPointerCapture(e.pointerId)}catch{}pts.set(e.pointerId,[e.clientX,e.clientY]);if(pts.size>1){if(mode==='mik')spOn(false);mode='zoom';pinch=0;return}if(G.mode!=='speel')return;setN(e);ray.setFromCamera(ndc,cam);const p=planeAt(V3(K.x+.75,K.H+1,0)),m=muur();
 if(Math.abs(p.x-K.x-.6)<1.35&&Math.abs(p.y-K.H-1)<1.5){mode='hef';grab=K.Ht-p.y}else if(m.x>FX-.3&&m.x<FX+FW+.3&&m.y>1.2){mode='mik';mik(m);druk()}});
c.addEventListener('pointermove',e=>{if(!pts.has(e.pointerId))return;const p=pts.get(e.pointerId);p[0]=e.clientX;p[1]=e.clientY;
 if(pts.size>1){const a=[...pts.values()],d=Math.hypot(a[0][0]-a[1][0],a[0][1]-a[1][1]);if(pinch)orb.zt=clamp(orb.zt*pinch/d,.36,1.1);pinch=d;return}
 setN(e);if(mode==='hef'){ray.setFromCamera(ndc,cam);setH(planeAt(V3(K.x+.75,K.H+1,0)).y+grab,true)}else if(mode==='mik')mik(muur())});
for(const n of['pointerup','pointercancel'])c.addEventListener(n,e=>{pts.delete(e.pointerId);if(mode==='mik')spOn(false);if(!pts.size)mode=''});
c.addEventListener('wheel',e=>{e.preventDefault();orb.zt=clamp(orb.zt*Math.exp(e.deltaY*.001),.36,1.1)},{passive:false});
document.addEventListener('contextmenu',e=>e.preventDefault());
// hoogteregelaar: de knop blijft precies onder je vinger, ook als je hem naast het midden pakt
const hg_=$('#hoog'),kn=$('#hoog b');let hId=null,hOff=0,hVrij=236;
function setH(v,vinger){if(hId!==null&&!vinger)return;K.Ht=clamp(v,HMIN,HMAX);const q=(K.Ht-HMIN)/(HMAX-HMIN);hg_.setAttribute('aria-valuenow',Math.round(q*100));kn.style.transform=`translate3d(0,${((1-q)*hVrij).toFixed(1)}px,0)`}
const meetH=()=>{hVrij=Math.max(1,hg_.clientHeight-68);setH(K.Ht,true)};
hg_.addEventListener('pointerdown',e=>{if(hId!==null)return;e.preventDefault();geluid.start();hId=e.pointerId;try{hg_.setPointerCapture(hId)}catch{}const y=e.clientY-hg_.getBoundingClientRect().top-34,k=(1-(K.Ht-HMIN)/(HMAX-HMIN))*hVrij;hOff=Math.abs(y-k)<40?k-y:0;hBeweeg(e)});
const hBeweeg=e=>{if(e.pointerId!==hId)return;const y=e.clientY-hg_.getBoundingClientRect().top-34+hOff;setH(HMIN+(1-clamp(y/hVrij,0,1))*(HMAX-HMIN),true)};
hg_.addEventListener('pointermove',hBeweeg);for(const n of['pointerup','pointercancel','lostpointercapture'])hg_.addEventListener(n,e=>{if(e.pointerId===hId)hId=null});
const setA=()=>{};const sp=$('#spuit');let sx0=0,sy0=0;const spOn=v=>{S.squirt=v;sp.classList.toggle('on',v)};
const druk=()=>{if(G.mode!=='speel')return;if(S.fatT<=0){if(!G.vul){G.vul=1.95;G.gevuld++}return}spOn(true)};
let sId=null;sp.addEventListener('pointerdown',e=>{if(sId!==null)return;e.preventDefault();sId=e.pointerId;geluid.start();try{sp.setPointerCapture(e.pointerId)}catch{}sx0=e.clientX;sy0=e.clientY;druk()});
sp.addEventListener('pointermove',e=>{if(e.pointerId!==sId)return;AT.x=clamp(AT.x+(e.clientX-sx0)/62,-REIK,REIK);AT.y=clamp(AT.y-(e.clientY-sy0)/52,-3.6,3.0);sx0=e.clientX;sy0=e.clientY});
for(const n of['pointerup','pointercancel','lostpointercapture'])sp.addEventListener(n,e=>{if(e.pointerId===sId){sId=null;spOn(false)}});addEventListener('blur',()=>{sId=hId=null;spOn(false);for(const k in keys)delete keys[k]});
const keys={};addEventListener('keydown',e=>{if(/^Arrow| /.test(e.key)&&G.mode==='speel')e.preventDefault();keys[e.key.length>1?e.key:e.key.toLowerCase()]=1;if(e.key===' '&&!e.repeat&&G.mode==='speel')druk();if(!e.repeat&&e.key.toLowerCase()==='q')rijNaar(G.stop-1);if(!e.repeat&&e.key.toLowerCase()==='e')rijNaar(G.stop+1);if(e.key==='Escape')pauze(G.mode!=='pauze')});addEventListener('keyup',e=>{delete keys[e.key.length>1?e.key:e.key.toLowerCase()];if(e.key===' ')spOn(false)});
let schermNu='',raakT=0;for(const n of['pointerdown','pointermove','keydown'])addEventListener(n,()=>raakT=performance.now(),{passive:true,capture:true});
// instellingen en beginscherm
const ladeZet=v=>{$('#lade').hidden=!v;$('#tandwiel').setAttribute('aria-expanded',v)};$('#tandwiel').onclick=()=>ladeZet($('#lade').hidden);
{const ios=/iPhone|iPod/.test(navigator.userAgent),ipad=/iPad/.test(navigator.userAgent)||navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1,app=navigator.standalone||matchMedia('(display-mode:standalone),(display-mode:fullscreen)').matches,k=$('#thuisKnop'),d=$('#thuis'),deel='<path d="M12 15V3M8 7l4-4 4 4M7 11H5v10h14V11h-2"/>',plus='<path d="M4 4h16v16H4zM12 8v8M8 12h8"/>',punt='<path d="M5 12h.01M12 12h.01M19 12h.01" stroke-width="4"/>',vink='<path d="M5 12l5 5L20 7"/>';
 const st=a=>$('#stappen').innerHTML=a.map(([i,t])=>`<li><svg viewBox="0 0 24 24" aria-hidden="true">${i}</svg><span>${t}</span></li>`).join('');let vraag=null;let top=false;try{top=window===window.top}catch{}
 k.hidden=app||!top;if(ios)st([[deel,'Tap Share in Safari. Don\'t see it? Tap ••• first.'],[plus,'Choose “Add to Home Screen”.'],[vink,'Tap “Add”.']]);else if(ipad)st([[deel,'Tap Share at the top of Safari.'],[plus,'Choose “Add to Home Screen”.'],[vink,'Tap “Add”.']]);else st([[punt,'Open your browser menu.'],[plus,'Choose “Install” or “Add to Home screen”.'],[vink,'Confirm.']]);
 addEventListener('beforeinstallprompt',e=>{e.preventDefault();vraag=e;$('#zet').hidden=false;$('#stappen').hidden=true});addEventListener('appinstalled',()=>{k.hidden=true;d.hidden=true});
 k.onclick=()=>{d.hidden=false;rand();$('#thuisDicht').focus({preventScroll:true})};$('#thuisDicht').onclick=()=>{d.hidden=true;rand();k.focus({preventScroll:true})};d.onclick=e=>{if(e.target===d){d.hidden=true;rand()}};$('#zet').onclick=async()=>{const v=vraag;if(!v)return;v.prompt();const u=await v.userChoice;if(u.outcome==='accepted')d.hidden=true;vraag=null;$('#zet').hidden=true;$('#stappen').hidden=false}}
let voor='';const pauze=v=>{if(v){if(!/speel|rij/.test(G.mode))return;voor=G.mode;G.mode='pauze';spOn(false)}else if(G.mode==='pauze')G.mode=voor;scherm(G.mode==='pauze'?'stop':'spel')};
$('#pauze').onclick=()=>pauze(true);$('#verder').onclick=()=>pauze(false);$('#start').onclick=()=>veeg(som(op.gems)?()=>naarWerelden():()=>begin(0));$('#terug').onclick=()=>veeg(()=>naarWerelden(wKies));$('#terug2').onclick=$('#terug3').onclick=()=>veeg(naarTitel);$('#hoedKnop').onclick=()=>veeg(naarHoeden);
$('#opnieuw1').onclick=$('#opnieuw2').onclick=()=>veeg(()=>begin(LN));$('#naarLevels').onclick=$('#kLevels').onclick=()=>veeg(()=>naarLevels(LN/10|0));$('#volgende').onclick=()=>veeg(LN%10<9?()=>begin(LN+1):()=>naarWerelden(Math.min(7,(LN/10|0)+1)));
document.querySelectorAll('.gl').forEach(b=>b.onclick=()=>{geluid.start();geluid.zet(!geluid.aan)});document.querySelectorAll('.mz').forEach(b=>b.onclick=()=>{geluid.start();geluid.zetM(!geluid.muz)});
// Safari geeft pas geluid vrij bij het loslaten van een aanraking
for(const n of['touchend','pointerup','click'])document.addEventListener(n,()=>geluid.start(),{passive:true});for(const n of['gesturestart','gesturechange','dblclick'])document.addEventListener(n,e=>e.preventDefault(),{passive:false});
document.addEventListener('visibilitychange',()=>{if(document.hidden){pauze(true);geluid.c?.suspend?.()}});
// ---------- gordijnen: echte stof (massapunten met touwtjes ertussen) ----------
const NC=13,NR=13,ROD=.62,GH=1.36,CZ=-2.01,GK=[[1,.16,.14],[.98,.30,.52],[1,.50,.02],[.10,.45,1],[.35,.75,.10],[.60,.25,.95]];
const cIdx=[];for(let j=0;j<NR-1;j++)for(let i=0;i<NC-1;i++){const a=j*NC+i;cIdx.push(a,a+NC,a+1,a+1,a+NC,a+NC+1)}
const clothM=SM({side:T.DoubleSide,uniforms:{},vertexShader:`in vec2 uv2_;in vec3 kl;out vec3 vP,vN,vK;out vec2 vU;void main(){vP=position;vN=normal;vU=uv2_;vK=kl;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,
 fragmentShader:`precision highp float;`+G_ENV+G_LIT+`uniform float room;in vec3 vP,vN,vK;in vec2 vU;out vec4 pc_fragColor;
#define gl_FragColor pc_fragColor
void main(){vec3 V=normalize(cameraPosition-vP),N=normalize(vN);if(dot(N,V)<0.)N=-N;float st=step(.5,fract(vU.x*3.5+.25));vec3 al=mix(vec3(.86,.82,.74),vK*.85,st);al*=.94+.06*sin(vU.y*260.)*sin(vU.x*300.);al=mix(al,vec3(.80,.72,.56),step(.955,vU.y));
 float s=shade(vP+vec3(0.,0.,.03),.004,80.),nl=dot(N,L);vec3 c=al*(irr(N)*1.05+Lc*s*(max(nl,0.)+.30*max(-nl,0.)+.08)+al*vec3(.40,.30,.20));gl_FragColor=vec4(c,1.);${G_OUT}}`});
class Gordijn{constructor(w,s,k){const F=this.F=w[2];this.w=w;this.s=s;const n=NC*NR;this.p=new Float32Array(n*3);this.q=new Float32Array(n*3);this.t=0;this.wakker=false;this.pak=null;
  const uv=new Float32Array(n*2),kl=new Float32Array(n*3);for(let j=0;j<NR;j++)for(let i=0;i<NC;i++){const a=(j*NC+i)*3,u=i/(NC-1);this.p[a]=w[0]+s*(.99-.965*u)*F;this.p[a+1]=w[1]+ROD*F-j/(NR-1)*GH*F;this.p[a+2]=CZ+(i%2?.036:-.036)*(.6+.4*j/(NR-1));uv[(j*NC+i)*2]=u;uv[(j*NC+i)*2+1]=j/(NR-1);kl.set(k,a)}
  this.q.set(this.p);const d=(a,b)=>Math.hypot(this.p[a*3]-this.p[b*3],this.p[a*3+1]-this.p[b*3+1],this.p[a*3+2]-this.p[b*3+2]);this.c=[];for(let j=0;j<NR;j++)for(let i=0;i<NC;i++){const a=j*NC+i;if(i<NC-1)this.c.push([a,a+1,d(a,a+1),2]);if(j<NR-1)this.c.push([a,a+NC,d(a,a+NC),1]);if(i<NC-1&&j<NR-1){this.c.push([a,a+NC+1,d(a,a+NC+1),.25]);this.c.push([a+1,a+NC,d(a+1,a+NC),.25])}}
  const g=this.g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(this.p,3).setUsage(T.DynamicDrawUsage));g.setAttribute('uv2_',new T.BufferAttribute(uv,2));g.setAttribute('kl',new T.BufferAttribute(kl,3));g.setIndex(cIdx);g.computeVertexNormals();g.computeBoundingSphere();g.boundingSphere.radius+=.5;this.m=new T.Mesh(g,clothM);scene.add(this.m);this.p0=this.p.slice()}
 dicht(){this.p.set(this.p0);this.q.set(this.p0);this.wakker=false;this.pak=null;this.t=0;this.g.attributes.position.needsUpdate=true;this.g.computeVertexNormals()}
 stap(dt){if(!this.wakker)return;const p=this.p,q=this.q,s=this.s,w=this.w,F=this.F;this.t+=dt;if(this.t>5&&!this.pak){this.wakker=false;return}const dm=Math.exp(-1.5*dt),g=11*dt*dt;
  for(let j=0;j<NR;j++)for(let i=0;i<NC;i++){const a=(j*NC+i)*3,k=j?dm:(Math.abs(p[(j*NC+i)*3]-q[(j*NC+i)*3])<.0009?0:.62);const x=p[a],y=p[a+1],z=p[a+2];p[a]+=(x-q[a])*k;p[a+1]+=j?(y-q[a+1])*dm-g:0;p[a+2]+=j?(z-q[a+2])*dm:0;q[a]=x;q[a+1]=y;q[a+2]=z}
  for(let it=0;it<9;it++){for(const[a,b,L,k]of this.c){const A=a*3,B=b*3,dx=p[B]-p[A],dy=p[B+1]-p[A+1],dz=p[B+2]-p[A+2],l=Math.sqrt(dx*dx+dy*dy+dz*dz)||1e-6,f=k>=2&&l<L||k<1&&l<L?0:(l-L)/l*.5*Math.min(1,k),ta=a<NC,tb=b<NC,fa=ta?1:1,x=dx*f,y=dy*f,z=dz*f;p[A]+=x;p[B]-=x;if(!ta){p[A+1]+=y*(tb?2:1);p[A+2]+=z*(tb?2:1)}if(!tb){p[B+1]-=y*(ta?2:1);p[B+2]-=z*(ta?2:1)}}
   // ringen schuiven over de roede, op volgorde en nooit door elkaar
   for(let i=0;i<NC;i++){const a=i*3;p[a+1]=w[1]+ROD*F;p[a+2]=CZ+(i%2?.022:-.022);if(i===0)p[a]=w[0]+s*.99*F;else{const v=p[a-3],d=(v-p[a])*s;if(d<.022)p[a]=v-s*.022}}
   // de hand schuift de voorste ring mee, die duwt de rest voor zich uit
   if(this.pak){const e=(NC-1)*3,x=w[0]+s*Math.min(.72*F,Math.max((p[e]-w[0])*s,(this.pak.x-w[0])*s-.05));p[e]=x;for(let i=NC-2;i>0;i--){const a=i*3;if((p[a]-p[a+3])*s<.022)p[a]=p[a+3]+s*.022}}
   if(this.pak){for(let j=4;j<8;j++)for(let e=0;e<2;e++){const a=(j*NC+NC-1-e)*3,k=.8;p[a]+=(this.pak.x+s*e*.03-p[a])*k;p[a+1]+=(this.pak.y+(5.5-j)*.05-p[a+1])*k;p[a+2]+=(this.pak.z-p[a+2])*k}}
   for(let j=1;j<NR;j++)for(let i=0;i<NC;i++){const a=(j*NC+i)*3;if(p[a+2]>-1.955)p[a+2]=-1.955;if(p[a+2]<-2.10)p[a+2]=-2.10;const o=(p[a]-w[0])*s;if(o>1.18*F)p[a]=w[0]+s*1.18*F}}
  this.g.attributes.position.needsUpdate=true;this.g.computeVertexNormals()}}
let gord=[];
// ---------- bewoner Dot ----------
const DU={vel:{value:V3()},tijd:{value:0}};
const dvM=SM({uniforms:{...DU,dM:{value:new T.Matrix4()},lagen:{value:7}},vertexShader:`uniform mat4 dM;uniform vec3 vel;uniform float lagen;in vec3 aC;in vec4 aM;out vec3 vP,vN,vO,vC;out float vL,vA;void main(){float l=float(gl_InstanceID)/lagen;vec3 p=position+normal*l*.052;vec4 w=dM*vec4(p,1.);w.xyz+=(vec3(0.,-.018,0.)-vel*.012)*l*l;vP=w.xyz;vN=mat3(dM)*normal;vO=position;vC=aC;vA=aM.w;vL=l;gl_Position=projectionMatrix*viewMatrix*w;}`,
 fragmentShader:`precision highp float;`+G_ENV+G_LIT+`in vec3 vP,vN,vO,vC;in float vL,vA;out vec4 pc_fragColor;
#define gl_FragColor pc_fragColor
float h3(vec3 p){return fract(sin(dot(p,vec3(12.9898,78.233,37.719)))*43758.5);}
void main(){float h=h3(floor(vO*74.));if(vL>.01&&h<vL*1.02)discard;vec3 N=normalize(vN),V=normalize(cameraPosition-vP);vec3 al=pow(vC,vec3(2.2))*mix(.62,1.08,vL)*(.9+.2*h);float s=shade(vP+N*.02,.004,60.),nl=dot(N,L);vec3 lv=lampP-vP;
 vec3 c=al*(irr(N)*1.25*mix(.6,1.,vA)+Lc*s*clamp((nl+.3)/1.3,0.,1.))+al*Lc*s*pow(1.-max(dot(N,V),0.),3.)*.25+al*vec3(.66,.52,.36);gl_FragColor=vec4(c,1.);${G_OUT}}`});
const vachtGeo=P=>{const a=wgeo('dv',P),g=new T.InstancedBufferGeometry();for(const k in a.attributes)g.setAttribute(k,a.attributes[k]);g.setIndex(a.index);g.instanceCount=8;return g};let dvG=vachtGeo(H0);
const dv=new T.Mesh(dvG,dvM);dv.frustumCulled=false;scene.add(dv);
const deel=k=>{const g=new T.Group();g.matrixAutoUpdate=false;const m=new T.Mesh(wgeo(k,H0),worldM);m.frustumCulled=false;g.add(m);scene.add(g);return g};
const dk=deel('dk'),arm=[deel('d1'),deel('d1')],hnd=[deel('d2'),deel('d2')],mond=deel('dm'),dotG=new T.Group();dotG.matrixAutoUpdate=false;scene.add(dotG);
const dE={gaze:{value:V3(0,0,1)},pup:{value:.7},lid:{value:0},low:{value:0},wor:{value:0},lidC:{value:V3(.05,.62,.26)},hInv:{value:new T.Matrix3()}},dEyes=mkEyes([V3(.180,.26,.300),V3(-.180,.26,.300)],.152,dE,dotG);
const Dt={i:-1,t:0,rij:[],y:-1.5,v:0,x:0,sq:0,sv:0,aan:false,weg:false,h:[V3(),V3()],hd:[V3(),V3()],mo:0,bl:1,bk:0,ro:0,rv:0,open:Array(8).fill(false),oud:V3()};
const dotParts=[dv,dk,...arm,...hnd,mond,dotG];const dotToon=v=>dotParts.forEach(o=>o.visible=v);dotToon(false);
const DZ=-2.58,dMat=new T.Matrix4(),qx=new T.Quaternion(),X1=V3(1,0,0);
function dotStap(dt){const d=Dt;
 if(d.i<0){if(!d.rij.length)return;d.i=d.rij.shift();d.t=0;d.y=-1.5;d.v=0;d.aan=true;d.weg=false;d.ruk=false;dotToon(true);const w=WIN[d.i];for(const q of[0,1]){d.h[q].set(w[0],w[1]-1*w[2],-2.2)}}
 const w=WIN[d.i],F=w[2];d.t+=dt;const t=d.t;
 if(d.rij.length&&t>1.9&&!d.weg)d.weg=true;
 const hoog=d.weg?-1.55:t<.30?-1.15:-.20;d.v+=((hoog-d.y)*(d.weg?90:210)-d.v*(d.weg?13:12.5))*dt;const oy=d.y;d.y+=d.v*dt;d.sv+=(-260*d.sq-13*d.sv-(d.v)*3.2)*dt;d.sq=clamp(d.sq+d.sv*dt,-.16,.16);
 if(d.weg&&d.y<-1.45){d.i=-1;dotToon(false);return}
 const zwaai=t>1.15&&!d.weg,feest=G.mode==='eind';d.rv+=((zwaai?Math.sin(t*(feest?9:5.5))*(feest?.13:.07):0)-d.ro)*90*dt-d.rv*8*dt;d.ro+=d.rv*dt;
 dMat.compose(vb.set(w[0]+d.ro*.35,w[1]+d.y*F,DZ),qx.setFromEuler(e1.set(0,d.ro*.6+(zwaai&&!feest?-.18:0),-d.ro)),vc.set(1-d.sq*.6,1+d.sq,1-d.sq*.6).multiplyScalar(F));
 // handen: pakken de gordijnranden vast en rukken ze open
 const G2=gord[d.i];for(const q of[0,1]){const s=q?-1:1,h=d.h[q],doel=vd;
  if(t<.30)doel.set(w[0]+s*F*.055,w[1]+F*mix(-.8,.02,clamp(t/.26,0,1)),-2.035);
  else if(t<.86){const u=clamp((t-.30)/.40,0,1),e=u*u*(3-2*u);doel.set(w[0]+s*F*mix(.055,.86,e),w[1]+F*mix(.02,.17,Math.sin(e*3.1416)),-2.05);if(!d.ruk||!G2[q].pak){G2[q].wakker=true;G2[q].t=0;G2[q].pak=h}}
  else{if(G2[q].pak){G2[q].pak=null;d.ruk=true}if(feest)doel.set(w[0]+s*F*(.13+.10*Math.sin(t*22)),w[1]+F*.02,-2.06);else if(q===0&&t<3.6&&t>1.1)doel.set(w[0]+F*(.50+.09*Math.sin(t*13)),w[1]+F*.18,-2.08);else doel.set(w[0]+s*F*.38,w[1]-F*.60,-2.06)}
  if(d.weg)doel.set(w[0]+s*F*.3,w[1]+d.y-.2,-2.3);h.lerp(doel,1-Math.exp(-(t<.86?42:15)*dt));if(G2[q].pak)G2[q].pak=h}
 if(t>=.30&&!d.open[d.i]){d.open[d.i]=true;geluid.ruk()}
 for(const g of G2)g.stap(dt);
 // ogen: eerst knijpen tegen het licht, dan groot en blij
 d.bk-=dt;if(d.bk<-2.6)d.bk=.13+Math.random()*.02;const kn=d.bk>0?1:0,licht_=clamp((1.35-t)/.75,0,1);dE.lid.value=mix(dE.lid.value,Math.max(kn,licht_*.62),1-Math.exp(-26*dt));dE.low.value=mix(dE.low.value,Math.max(licht_*.45,feest?.75:t>1.4&&t<3.4?.42:0),1-Math.exp(-14*dt));dE.pup.value=mix(dE.pup.value,t<.9?.5:.80,1-Math.exp(-6*dt));
 d.mo=mix(d.mo,t<.5?.3:t<1.1?1.25:feest?1.2:.85,1-Math.exp(-16*dt));DU.vel.value.set(0,d.v,0)}
function dotPose(){if(Dt.i<0)return;const d=Dt;dvG.instanceCount=LODQ.px>520?6:4;dvM.uniforms.lagen.value=LODQ.px>520?5:3;dvM.uniforms.dM.value.copy(dMat);dk.matrix.copy(dMat);dotG.matrix.copy(dMat);dE.hInv.value.setFromMatrix4(m4.copy(dMat).invert());
 const kijk=vb.copy(S.p).add(vc.set(0,1.2,0)).applyMatrix4(m4).sub(vc.set(0,.26,.3)).normalize();kijk.z=Math.max(kijk.z,.75);kijk.normalize();dE.gaze.value.lerp(kijk,.12).normalize();dEyes.forEach((m,i)=>m.material.uniforms.ga.value.copy(dE.gaze.value).add(vc.set(i?.05:-.05,0,0)).normalize());
 mond.matrix.copy(dMat).multiply(TR3(0,.02,.425)).multiply(m5.makeScale(.62+.25*d.mo,.15+.85*d.mo,1));
 for(const q of[0,1]){const s=q?-1:1,A=V3(s*.40,-.16,.10).applyMatrix4(dMat),H=d.h[q].clone(),D=H.clone().sub(A);let l=D.length();const F=WIN[Dt.i][2],a=.36*F,b=.35*F;if(l>a+b-.01){H.copy(A).addScaledVector(D,(a+b-.01)/l);D.copy(H).sub(A);l=a+b-.01}const u=D.clone().divideScalar(l),k=(a*a-b*b+l*l)/(2*l),h=Math.sqrt(Math.max(0,a*a-k*k)),pole=V3(s*.8,-.7,-.2);pole.addScaledVector(u,-pole.dot(u)).normalize();const E=A.clone().addScaledVector(u,k).addScaledVector(pole,h);
  arm[q].matrix.compose(A,qx.setFromUnitVectors(X1,E.clone().sub(A).normalize()),vc.setScalar(F));hnd[q].matrix.compose(E,qx.setFromUnitVectors(X1,H.clone().sub(E).normalize()),vc.setScalar(F))}
 for(const o of[dk,dotG,mond,...arm,...hnd])o.matrixWorldNeedsUpdate=true}
// ---------- geluid, helemaal in code ----------
const geluid={aan:true,c:null,start(){if(this.c){if(this.c.state!=='running')this.c.resume?.().catch?.(()=>{});return}try{if(navigator.audioSession)navigator.audioSession.type='ambient';const c=this.c=new(window.AudioContext||window.webkitAudioContext)(),m=this.m=c.createGain();m.gain.value=this.aan?.8:0;m.connect(c.destination);this.mm=c.createGain();this.mm.gain.value=this.muz?.8:0;this.mm.connect(c.destination);const b=c.createBuffer(1,c.sampleRate*2,c.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;const n=c.createBufferSource();n.buffer=b;n.loop=true;this.nf=c.createBiquadFilter();this.nf.type='bandpass';this.nf.frequency.value=1500;this.nf.Q.value=.6;this.ng=c.createGain();this.ng.gain.value=0;n.connect(this.nf).connect(this.ng).connect(m);n.start();this.b=b;const o=c.createOscillator();o.type='triangle';this.mo=o;this.mg=c.createGain();this.mg.gain.value=0;const f=c.createBiquadFilter();f.type='lowpass';f.frequency.value=420;o.connect(f).connect(this.mg).connect(m);o.start();this.nt=c.currentTime+.1;this.k=0}catch{}},
 muz:true,zet(v){this.aan=v;if(this.m)this.m.gain.value=v?.8:0;document.querySelectorAll('.gl img').forEach(i=>i.src=`assets/ui/geluid${v?'':0}.webp`);bewaar()},zetM(v){this.muz=v;if(this.mm)this.mm.gain.value=v?.8:0;document.querySelectorAll('.mz img').forEach(i=>i.src=`assets/ui/muziek${v?'':0}.webp`);bewaar()},
 toon(f,t,d=.18,v=.10,ty='triangle',uit){const c=this.c;if(!c)return;const o=c.createOscillator(),g=c.createGain();o.type=ty;o.frequency.value=f;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.012);g.gain.exponentialRampToValueAtTime(.0008,t+d);o.connect(g).connect(uit||this.m);o.start(t);o.stop(t+d+.02)},
 veeg(){const c=this.c;if(!c)return;const t=c.currentTime,o=c.createOscillator(),g=c.createGain();o.type='sawtooth';o.frequency.setValueAtTime(900,t);o.frequency.linearRampToValueAtTime(1750,t+.34);o.frequency.linearRampToValueAtTime(1500,t+.42);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.022,t+.06);g.gain.linearRampToValueAtTime(0,t+.44);o.connect(g).connect(this.m);o.start(t);o.stop(t+.46)},
 ruk(){const c=this.c;if(!c)return;const n=c.createBufferSource(),f=c.createBiquadFilter(),g=c.createGain(),t=c.currentTime;n.buffer=this.b;f.type='highpass';f.frequency.setValueAtTime(900,t);f.frequency.linearRampToValueAtTime(3800,t+.32);g.gain.setValueAtTime(.0,t);g.gain.linearRampToValueAtTime(.16,t+.05);g.gain.exponentialRampToValueAtTime(.001,t+.42);n.connect(f).connect(g).connect(this.m);n.start(t,Math.random());n.stop(t+.45);[660,880,1175].forEach((f,i)=>this.toon(f,t+.42+i*.09,.3,.09))},
 gem(i){if(this.c)[1047,1319,1568,2093].forEach((f,k)=>this.toon(f*(1+i*.12),this.c.currentTime+k*.05,.5,.07,'sine'))},
 trap(n){const c=this.c;if(!c)return;const f=[523,587,659,784,880,1047,1175,1319,1568][Math.min(8,n)];this.toon(f,c.currentTime,.16,.045,'sine')},
 combo(n){const c=this.c;if(!c)return;const t=c.currentTime;[0,4,7,12].forEach((k,i)=>this.toon(523*Math.pow(2,(k+Math.min(n,6)*2)/12),t+i*.055,.42,.07,'sine'))},
 tik(v){const c=this.c;if(!c||c.currentTime<(this.tk||0))return;this.tk=c.currentTime+.05;this.toon(150+Math.random()*60,c.currentTime,.06,.05*v)},
 ratel(o){const c=this.c;if(c)this.toon(320+o*520,c.currentTime,.05,.06,'square')},klik(){const c=this.c;if(!c)return;const t=c.currentTime;[392,523,784].forEach((f,i)=>this.toon(f,t+i*.07,.3,.10));this.ruis(t,.12,1200,.16)},
 ruis(t,d,f,v,uit){const c=this.c,n=c.createBufferSource(),b=c.createBiquadFilter(),g=c.createGain();n.buffer=this.b;b.type='bandpass';b.frequency.value=f;b.Q.value=.8;g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.001,t+d);n.connect(b).connect(g).connect(uit||this.m);n.start(t,Math.random());n.stop(t+d+.02)},
 glij(a,b,d,v,ty='sine',w=0){const c=this.c;if(!c)return;const t=c.currentTime+w,o=c.createOscillator(),g=c.createGain();o.type=ty;o.frequency.setValueAtTime(a,t);o.frequency.exponentialRampToValueAtTime(b,t+d);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.015);g.gain.exponentialRampToValueAtTime(.001,t+d);o.connect(g).connect(this.m);o.start(t);o.stop(t+d+.02)},
 plop(){if(!this.c)return;this.glij(180,900,.16,.2);for(let i=0;i<9;i++)this.glij(500+Math.random()*700,1200+Math.random()*900,.07,.05,'sine',.08+i*.05);this.ruis(this.c.currentTime,.7,3200,.10)},plof(){this.glij(420,120,.16,.09,'sine')},
 duif(w){for(let i=0;i<(w?4:2);i++)this.glij(430,330,.16,.05,'triangle',i*.17);if(this.c)for(let i=0;i<8;i++)this.ruis(this.c.currentTime+i*.09,.06,700,.10)},
 dief(s,w){if(s==='duif'){this.duif(w);return}if(!this.c)return;const n=w?4:2;for(let i=0;i<n;i++){if(s==='meeuw')this.glij(1250,760,.17,.05,'sawtooth',i*.2);if(s==='pinguin')this.glij(300,520,.12,.07,'square',i*.15);if(s==='aap')this.glij(i%2?760:520,i%2?1100:900,.11,.07,'triangle',i*.13);if(s==='drone')this.glij(900-i*160,300,.13,.05,'square',i*.12)}},
 grom(v){if(!this.c)return;this.glij(130,62,.55,.16*v,'sawtooth');this.glij(97,48,.6,.10*v,'square',.05)},bonk(){if(!this.c)return;this.glij(150,42,.22,.26,'sine');this.ruis(this.c.currentTime,.14,300,.25)},zuig(){this.glij(140,520,1.1,.07,'sawtooth')},spuug(){this.glij(520,130,.18,.12,'square')},klets(){this.glij(360+Math.random()*160,190,.07,.06,'triangle')},
 boer(){for(let i=0;i<7;i++)this.glij(120-i*6,84-i*3,.09,.15,'sawtooth',i*.065)},hoera(){if(!this.c)return;const t=this.c.currentTime;[523,659,784,1047,784,1047,1319].forEach((f,i)=>{this.toon(f,t+i*.11,.34,.09,'triangle');this.toon(f/2,t+i*.11,.34,.05,'square')})},
 bel(i){const c=this.c;if(!c)return;const t=c.currentTime,f=[1047,1319,1568][i%3];this.toon(f,t,.9,.12,'sine');this.toon(f*2.76,t,.4,.04,'sine')},mis(){const c=this.c;if(!c)return;const t=c.currentTime;[330,262].forEach((f,i)=>this.toon(f,t+i*.14,.2,.08,'square'))},
 kraak(o){if(!this.c)return;this.ruis(this.c.currentTime,.07,2600+o*2200,.20);this.toon(1500+o*700,this.c.currentTime,.05,.03,'square')},ijs(){if(!this.c)return;const t=this.c.currentTime;this.ruis(t,.35,4200,.22);[2093,2637,3136,3520,2794].forEach((f,i)=>this.toon(f,t+.03+i*.04,.22,.035,'sine'))},
 pop(){if(!this.c)return;this.ruis(this.c.currentTime,.09,1500,.30);this.glij(700,170,.10,.14,'sine')},ton(){this.glij(140,70,.3,.16,'sine');[392,523,659,784].forEach((f,i)=>this.toon(f,(this.c?.currentTime||0)+.08+i*.06,.25,.07))},klapdicht(){this.glij(200,90,.09,.07,'square')},
 kwak(){for(const w of[0,.17]){this.glij(620,380,.13,.09,'sawtooth',w);this.glij(930,560,.13,.04,'square',w)}},
 wind(v){const c=this.c;if(!c)return;if(!this.wg){const n=c.createBufferSource();n.buffer=this.b;n.loop=true;this.wf=c.createBiquadFilter();this.wf.type='bandpass';this.wf.Q.value=2.2;this.wg=c.createGain();this.wg.gain.value=0;n.connect(this.wf).connect(this.wg).connect(this.m);n.start()}this.wg.gain.setTargetAtTime(Math.min(.12,v*.03),c.currentTime,.2);this.wf.frequency.setTargetAtTime(260+v*110,c.currentTime,.2)},
 stap(){const c=this.c;if(!c)return;const t=c.currentTime;this.ng.gain.setTargetAtTime(G.mode==='pauze'?0:(S.press||0)*.16,t,.04);this.nf.frequency.setTargetAtTime(900+1500*(S.press||0),t,.05);const v=Math.abs(K.vH)*.5+Math.abs(K.vx)*.4;this.mg.gain.setTargetAtTime(Math.min(.09,v*.09),t,.05);this.mo.frequency.setTargetAtTime(58+v*34,t,.08);
  // klein getokkeld deuntje
  if(this.nt<t-.5)this.nt=t+.05;while(this.nt<t+.15){const L=this.lied||WERELDEN[0],A=L.lied[(this.k>>3)%4],n=[0,2,1,3,2,1,3,2][this.k%8],zacht={square:.35,sawtooth:.32,sine:1.5,triangle:1}[L.klank];if(G.mode!=='pauze'){this.toon(A[n],this.nt,.34,.030*zacht,L.klank,this.mm);if(this.k%8===0)this.toon(A[0]/2,this.nt,.7,.05,'triangle',this.mm);if(this.k%4===2)this.toon(A[n]*2,this.nt+L.tempo/2,.16,.010,'sine',this.mm);if(G.mode==='speel'&&this.k%2===0)this.ruis(this.nt,.03,this.k%4?5200:2600,.018,this.mm)}this.nt+=(this.lied||WERELDEN[0]).tempo*(BA.aan&&BA.st!=='schoon'&&G.mode==='speel'?.80:1);this.k++}}};
// ---------- spelverloop ----------
let REIK=2.05;const STOPS=[],AT={x:0,y:.4},VJ=V3();
const G={mode:'titel',stop:0,gebruikt:0,vul:0,gevuld:0,t:0,uit:0,gems:3,raam:null,hulp:0,kt:9,kn:0};
const el={hud:$('#hud'),titel:$('#titel'),stop:$('#stop'),klaar:$('#klaar'),dim:$('#dim'),edels:[...document.querySelectorAll('#edels .gem')],prijs:[...document.querySelectorAll('#prijs .gem')],spuit:$('#spuit'),uitleg:$('#uitleg')};
const gemsNu=()=>G.gevuld?1:S.fatT>.333?3:2;
let stormO=0;
// levels: per huis eigen gevel, ramen, bewoner en obstakels
const DI=maakDingen({T,scene,shStat,geo:k=>wgeo(k,k.startsWith('pz_')?PPZ:PDI),mat:liftM,wolk:wgeo('wo'),FU,FX,geluid,game,pol,drop:(...a)=>drop(...a),plop:(a,b,r,w=1.1)=>{if(plops.length<12)plops.push([a,b,r,w])},dief:()=>WERELDEN[LV.w].dief,water(v){S.fatT=Math.min(1,S.fatT+v);S.happy=1;S.sv+=2},storm(v){const o=v>.02?v.toFixed(2):0;if(o!==stormO){stormO=o;$('#zand').style.opacity=o}},speelt:()=>G.mode==='speel',
 licht(){statD=true},roep:(t,p)=>roep(t,p),eendGepakt(p){op.eend[LN]=1;G.eend=true;bewaar();geluid.kwak();roep('Duck!',p,'geel')}});
// eindbaas: de vuillaag is dezelfde vorm, opgeblazen en brokkelig, en verdwijnt terwijl je spuit
const schilM=propM('mix(vA,vB*.8,n3(vO*4.5))*.78','0.','.30','float br=n3(vO*2.7)*.62+n3(vO*7.)*.38;if(br>leef)discard;al*=mix(1.15,.62,smoothstep(leef-.10,leef,br));');schilM.uniforms={...schilM.uniforms,leef:{value:1},tijd:{value:0},vA:FU.vA,vB:FU.vB};schilM.fragmentShader=schilM.fragmentShader.replace('in vec3 vP,vN,vO;','uniform float leef;uniform vec3 vA,vB;in vec3 vP,vN,vO;');
schilM.vertexShader=`uniform float tijd;out vec3 vP,vN,vO;float hv(vec3 p){return fract(sin(dot(p,vec3(12.99,78.23,37.72)))*43758.5);}float nv(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);float o=0.;for(int k=0;k<8;k++){vec3 q=vec3(k&1,(k>>1)&1,(k>>2)&1);vec3 w=mix(1.-f,f,q);o+=w.x*w.y*w.z*hv(i+q);}return o;}void main(){float q=nv(position*3.4+vec3(0.,tijd*.35,0.));vec3 p=position+normal*(.035+.15*q);p.y-=.05*q*(1.+sin(tijd*2.+position.x*5.));vec4 w=modelMatrix*vec4(p,1.);vP=w.xyz;vO=position;vN=mat3(modelMatrix)*normalize(normal+(q-.5)*.5);gl_Position=projectionMatrix*viewMatrix*w;}`;
const balkEl=$('#baas');let balkN='';
const BA=DI.baas=maakBaas({T,scene,shScene,mat:liftM,depthM,schil:schilM,mkEyes,geluid,D:DI,drop:(...a)=>drop(...a),plop:(a,b,r,w)=>{if(plops.length<12)plops.push([a,b,r,w])},roep:(...a)=>roep(...a),tijd:()=>S.t,speelt:()=>G.mode==='speel',stop:()=>G.stop,stops:()=>STOPS,bo:()=>rpB.copy(S.p).add(vb.set(0,1.3,0)),
 pak:async()=>{const P=await bazen(),c={};return k=>c[k]||(c[k]=wgeo(k,P))},schok(){K.vh-=.5;K.vfy-=1.2;S.scare=1},gewonnen(){S.happy=1;S.sv+=3},
 kleur(p,n,feest){for(let i=0;i<n;i++){const a=Math.random()*6.283,v=1+Math.random()*(feest?5:3);drop(p.clone().add(V3(0,0,.3)),V3(Math.cos(a)*v,Math.sin(a)*v+1,Math.random()*2.4),.025+Math.random()*.045,4)}},
 balk(h,n=''){const o=h>0;if(balkEl.hidden===o)balkEl.hidden=!o;if(!o)return;if(n!==balkN){balkN=n;balkEl.querySelector('b').textContent=n}balkEl.querySelector('i').style.transform=`scaleX(${h.toFixed(3)})`}}),rpB=V3();
const bewaar=()=>{op.g=geluid.aan;op.m=geluid.muz;try{localStorage.setItem('squeaky2',JSON.stringify(op))}catch{}};
let bezigMet=-1,wereldNu=-1;
function zetWereld(w,P){const W=WERELDEN[w];for(const[ms,k]of[[[stM,stS],'st'],[[veM],'ve'],[wolken,'wo'],[[ballon],'ba']]){const g=wgeo(k,P);ms[0].geometry.dispose();ms.forEach(m=>m.geometry=g)}draai.visible=!!P.dr;if(P.dr){draai.geometry.dispose();draai.geometry=wgeo('dr',P)}
 PU.padA.value.set(...W.pad[0]);PU.padB.value.set(...W.pad[1]);PU.padC.value.set(...W.pad[2]);PU.gA.value.set(...W.gras[0]);PU.gB.value.set(...W.gras[1]);PU.gC.value.set(...W.gras[2]);grasM.geometry.instanceCount=Math.min(GN,GN*W.gras[3]|0);grasM.visible=W.gras[3]>0;FU.vA.value.set(...W.vuil[0]);FU.vB.value.set(...W.vuil[1]);zetLucht(w);sneeuwV.visible=!!W.sneeuw;geluid.lied=W;dagKlaar=dagVast=false;dagT=9;statD=true;document.documentElement.dataset.w=w+1}
const sneeuwV=new T.InstancedMesh(new T.IcosahedronGeometry(.045,0),new T.MeshBasicMaterial({color:0xffffff}),90);sneeuwV.frustumCulled=false;sneeuwV.visible=false;scene.add(sneeuwV);const vl=Array.from({length:90},()=>[Math.random()*17-4,Math.random()*11,Math.random()*4-1.2,Math.random()*6,.4+Math.random()*.7]),vm=new T.Matrix4();
const sneeuwStap=dt=>{if(!sneeuwV.visible)return;vl.forEach((v,i)=>{v[3]+=dt;v[0]+=(Math.sin(v[3])*.3+DI.wind*.7)*dt;v[1]-=v[4]*dt;if(v[1]<0)v[1]=11;if(v[0]>13)v[0]=-4;if(v[0]<-4)v[0]=13;sneeuwV.setMatrixAt(i,vm.makeScale(v[4]*1.3,v[4]*1.3,v[4]*1.3).setPosition(v[0],v[1],v[2]))});sneeuwV.instanceMatrix.needsUpdate=true};
async function laadLevel(n){if(bezigMet===n)return;const P=await huis(n);const wn=LEVELS[n].w;if(wn!==wereldNu){const PW=await wereld(wn);wereldNu=wn;zetWereld(wn,PW)}bezigMet=LN=n;levelN++;LV=LEVELS[n];WIN=LV.ramen;const hoog=Math.max(...WIN.map(w=>w[1]));HMAX=Math.max(3.3,hoog-1.4);LV.zicht=Math.max(6.6,hoog+1.0,LV.baas?LV.top+1.2:0);LV.ruim=LV.pz||LV.baas?1:0;
 fac.geometry.dispose();fac.geometry=facS.geometry=wgeo('hu',P);statD=true;FU.top.value=LV.top;FU.taai.value=1/(1+.07*LV.w+.045*LV.n);FU.raam.value.forEach((v,i)=>WIN[i]?v.set(WIN[i][0],WIN[i][1],WW*WIN[i][2]/2,WH*WIN[i][2]/2):v.set(-99,-99,.1,.1));
 glasG.children.forEach(m=>m.geometry.dispose());glasG.clear();for(const w of WIN){const m=new T.Mesh(new T.PlaneGeometry(WW*w[2]+.04,WH*w[2]+.04),glassM);m.position.set(w[0],w[1],WZ+.03);m.renderOrder=4;glasG.add(m)}
 gord.flat().forEach(g=>{scene.remove(g.m);g.g.dispose()});gord=WIN.map((w,i)=>[1,-1].map(s=>new Gordijn(w,s,GK[(i+n)%GK.length])));
 dvG.dispose();dvG=dv.geometry=vachtGeo(P);for(const[g,k]of[[dk,'dk'],[arm[0],'d1'],[arm[1],'d1'],[hnd[0],'d2'],[hnd[1],'d2'],[mond,'dm']]){g.children[0].geometry.dispose();g.children[0].geometry=wgeo(k,P)}dE.lidC.value.set(...LV.lid);
 STOPS.length=0;for(const c of[...new Set(WIN.map(w=>w[0]))].sort((a,b)=>a-b))STOPS.push({x:c-(WIN.length>1?3.95:5.2),col:c,w:WIN.map((w,i)=>w[0]===c?i:-1).filter(i=>i>=0)});
 REIK=STOPS.length>1?2.05:3.1;level();if(LV.baas)await BA.zet(LV);if(n<79){huis(n+1).catch(()=>{});if(LEVELS[n+1].baas)bazen().catch(()=>{})}}
function level(){dirt();game.ok.fill(false);game.trap.fill(0);rust=0;plops.length=0;FU.vast.value.fill(0);game.done=false;game.t=0;gord.flat().forEach(g=>g.dicht());Dt.i=-1;Dt.rij.length=0;Dt.open.fill(false);dotToon(false);FU.schuim.value.fill(0);G.stop=0;G.gezien=new Set();G.klaarT=0;G.gebruikt=0;G.vul=0;G.gevuld=0;G.uit=0;G.t=0;G.kt=9;G.kn=0;G.eend=false;G.hulp=Math.min(3,op.mis[LN]||0);S.fatT=1;AT.x=0;AT.y=.4;DI.zet(LV,op.eend[LN]);if(BA.lv!==LV||BA.st!=='wacht')BA.zet(LV);cleanV.fill(0)}
const scherm=n=>{schermNu=n;el.titel.hidden=n!=='titel';$('#levels').hidden=n!=='levels';$('#hoeden').hidden=n!=='hoeden';$('#werelden').hidden=n!=='werelden';el.klaar.hidden=n!=='klaar';el.stop.hidden=n!=='stop';el.dim.classList.toggle('aan',n==='stop');el.hud.classList.toggle('uit',n!=='spel');rand()};
let bezig=false;function veeg(cb){if(bezig)return;bezig=true;const v=$('#veeg'),st=matchMedia('(prefers-reduced-motion:reduce)').matches?.02:1;geluid.start();v.animate([{transform:'translateY(-130%)'},{transform:'translateY(0%)'}],{duration:380*st,easing:'cubic-bezier(.4,0,.6,1)',fill:'forwards'}).onfinish=async()=>{v.dataset.op=1;rand();try{await cb()}catch(e){console.error(e);scherm('levels');toast('No connection. Try again.')}setTimeout(()=>{bezig=false;delete v.dataset.op;rand();geluid.veeg();v.animate([{transform:'translateY(0%)'},{transform:'translateY(130%)'}],{duration:520*st,easing:'cubic-bezier(.5,0,.3,1)',fill:'forwards'})},90)}}
async function begin(n=LN){geluid.start();await laadLevel(n);level();dag=LV.dag;dagT=9;dagVast=dagKlaar=false;G.mode='rij';G.tijd=0;K.x=-6.5;K.cx=-3.4;K.vx=2.4;S.lp=null;K.first=true;orb.z=orb.zt=1;setH(Math.min(HMAX,3.6));scherm('spel');const b=$('#bord');b.innerHTML=`<span class="num klein">${LV.baas?'Boss':`Level ${LEVELS[n].n+1}`}</span><span class="num">${LV.naam}</span>`;b.classList.remove('op');void b.offsetWidth;b.classList.add('op')}
function naarTitel(){ladeZet(false);level();G.mode='titel';K.x=K.cx=-2.6;K.vx=0;S.lp=null;K.first=true;orb.z=orb.zt=.40;setH(HMIN);totaal();scherm('titel')}
const totaal=()=>{document.querySelectorAll('.tg').forEach(e=>e.textContent=som(op.gems));document.querySelectorAll('.te').forEach(e=>e.textContent=som(op.eend));const n=HOEDEN.filter((h,i)=>i&&hoedOpen(i)).length;$('#hoedKnop').classList.toggle('nieuw',n>op.gezien)};
let wKies=0;
// wereldkaart: schuif door acht ansichtkaarten
function naarWerelden(w=eersteOpen()/10|0){naarTitel();wKies=w;const rij=$('#kaarten');rij.innerHTML=WERELDEN.map((W,i)=>{const o=wOpen(i),g=som(inW(i)),e=som(op.eend.slice(i*10,i*10+10)),nog=NODIG-(i?klaarW(i-1):0);return`<button class="kaart${o?'':' dicht'}" aria-label="${W.naam}${o?`, ${g} of 30 diamonds`:`, locked, finish ${nog} more levels in ${WERELDEN[i-1].naam}`}"><span class="foto"><img src="assets/ui/wereld${i+1}.webp" alt="" loading="lazy">${o?'':`<b class="num">${nog}</b>`}</span><span class="num naam">${W.naam}</span><span class="num stand">${o?`<i class="gem"></i>${g}/30<img src="assets/ui/eend.webp" alt="">${e}/10`:`${nog} more ${nog>1?'levels':'level'}`}</span></button>`}).join('');[...rij.children].forEach((k,i)=>k.onclick=()=>{geluid.start();if(wOpen(i))veeg(()=>naarLevels(i));else{k.classList.remove('nee');void k.offsetWidth;k.classList.add('nee');geluid.toon(190,geluid.c?.currentTime||0,.15,.12)}});scherm('werelden');const k=rij.children[w];rij.scrollLeft=k.offsetLeft-(rij.clientWidth-k.offsetWidth)/2}
function naarLevels(w=LN/10|0){naarTitel();wKies=w;$('#levels').dataset.w=w+1;$('#levels h2').textContent=WERELDEN[w].naam;$('#levels .te').textContent=som(op.eend.slice(w*10,w*10+10))+'/10';$('#tegels').innerHTML=LEVELS.slice(w*10,w*10+10).map((l,k)=>{const i=w*10+k,o=isOpen(i),g=op.gems[i];return`<button class="tegel${g?' af':o?' nu':''}${l.baas?' baas':''}" style="--i:${k}" aria-label="${o?`Level ${k+1}, ${l.naam}, ${g} of 3 diamonds`:`Level ${k+1}, locked`}"><img src="assets/ui/${o?'tegel':'tegel0'}.webp" alt="">${g?`<img class="wie" src="${l.baas?`assets/ui/baas${w+1}.webp`:self.BEW?.[i]||`assets/bew/${i+1}.webp`}" alt="${l.baas?l.naam:l.bewoner}">`:l.baas?`<img class="wie" src="assets/ui/baas${w+1}.webp" alt="">`:''}${o?`<span class="num">${k+1}</span><span class="rijtje">${[0,1,2].map(k=>`<i class="gem${k<g?'':' leeg'}"></i>`).join('')}</span>`:''}${op.eend[i]?'<img class="eendje" src="assets/ui/eend.webp" alt="Duck found">':''}</button>`}).join('');[...document.querySelectorAll('.tegel')].forEach((t,k)=>t.onclick=()=>{geluid.start();const i=w*10+k;if(isOpen(i))veeg(()=>begin(i));else{t.classList.remove('nee');t.style.animationDelay='0s';void t.offsetWidth;t.classList.add('nee');geluid.toon(190,geluid.c?.currentTime||0,.15,.12)}});scherm('levels')}
function naarHoeden(){naarTitel();op.gezien=HOEDEN.filter((h,i)=>i&&hoedOpen(i)).length;bewaar();const teken=()=>{$('#rek').innerHTML=HOEDEN.map((h,i)=>{const o=hoedOpen(i);return`<button class="hoed${o?'':' dicht'}${op.hoed===i?' op':''}" aria-label="${h.naam}${o?'':', locked'}" aria-pressed="${op.hoed===i}"><img src="assets/ui/hoed_${h.k}.webp" alt=""><span class="num">${o?h.naam:h.e?`<img src="assets/ui/eend.webp" alt="">${h.e}`:`<i class="gem"></i>${h.g}`}</span></button>`}).join('');[...document.querySelectorAll('.hoed')].forEach((b,i)=>b.onclick=()=>{geluid.start();if(!hoedOpen(i)){b.classList.remove('nee');void b.offsetWidth;b.classList.add('nee');return}op.hoed=i;zetHoed(i);S.sv+=2.4;S.bv.x+=3;geluid.combo(i);bewaar();teken()})};teken();scherm('hoeden');$('.hoed.op')?.scrollIntoView({inline:'center',block:'nearest'});orb.z=orb.zt=.40}
function einde(){G.mode='eind';G.t=0;spOn(false);G.gems=gemsNu();G.rest=S.fatT;el.hud.classList.add('uit');G.voorG=som(op.gems);G.voorK=klaarW(LN/10|0);G.voorH=HOEDEN.map((h,i)=>hoedOpen(i)&&!(h.e&&G.eend));op.gems[LN]=Math.max(op.gems[LN],G.gems);op.mis[LN]=G.gevuld?Math.min(3,(op.mis[LN]||0)+1):0;bewaar();G.nieuw=HOEDEN.findIndex((h,i)=>i&&hoedOpen(i)&&!(h.e?som(op.eend)-(G.eend?1:0)>=h.e:G.voorG>=h.g))}
function beloning(){const w=LN/10|0;G.wereldVrij=w<7&&G.voorK<NODIG&&klaarW(w)>=NODIG?w+1:0;const e=$('#vondst');e.classList.toggle('ja',!!op.eend[LN]);const n=$('#nieuw');n.hidden=!(G.nieuw>0);if(G.wereldVrij){n.hidden=false;n.innerHTML=`<img class="kaartje" src="assets/ui/wereld${G.wereldVrij+1}.webp" alt=""><span class="num">New world!</span>`;n.onclick=()=>veeg(()=>naarWerelden(G.wereldVrij))}else if(G.nieuw>0){n.onclick=()=>veeg(naarHoeden);n.innerHTML=`<img src="assets/ui/hoed_${HOEDEN[G.nieuw].k}.webp" alt=""><span class="num">New hat!</span>`}$('#volgende').setAttribute('aria-label',LN%10<9?'Next level':'World map')}
// korte uitroep op de plek waar het gebeurt
const rp=V3(),roep=(t,p,k='')=>{rp.copy(p);rp.z=Math.max(rp.z,-1.2);rp.project(cam);const e=document.createElement('span');e.className='roep num '+k;e.textContent=t;e.style.left=clamp((rp.x+1)*50,16,84)+'%';e.style.top=clamp((1-rp.y)*50,12,80)+'%';$('#roepen').append(e);setTimeout(()=>e.remove(),1300)};
const toast=t=>{const e=document.createElement('span');e.className='roep num';e.textContent=t;e.style.left='50%';e.style.top='50%';$('#stage').append(e);setTimeout(()=>e.remove(),2200)};
const LOF=['Clean!','Shiny!','Spotless!','Sparkling!','Squeaky!','Unstoppable!'];
function raamKlaar(i){G.kn=G.kt<11?G.kn+1:0;G.kt=0;geluid.combo(G.kn);roep(LOF[Math.min(G.kn,5)],rp.set(WIN[i][0],WIN[i][1]+.55,-1.2).clone(),G.kn>1?'geel':'')}
// eindscherm: diamanten slaan in, tellers lopen op, zeepbellen stijgen
const bc=$('#bellen'),bx=bc.getContext('2d');let bel=[];
function toonKlaar(){scherm('klaar');beloning();el.prijs.forEach(e=>e.classList.remove('in'));const t0=performance.now();for(let i=0;i<G.gems;i++)setTimeout(()=>{if(el.klaar.hidden)return;el.prijs[i].classList.add('in');setTimeout(()=>{geluid.gem(i);const q=el.prijs[i].getBoundingClientRect(),z=$('#stage').getBoundingClientRect();knal(q.left-z.left+q.width/2,q.top-z.top+q.height/2)},330)},900+i*420);
 const mm=t=>Math.floor(t/60)+':'+String(Math.floor(t%60)).padStart(2,'0');const tel=()=>{if(el.klaar.hidden)return;const u=clamp((performance.now()-t0-700)/900,0,1),e=1-(1-u)**3;$('#sw').textContent=Math.round(G.rest*100*e)+'%';$('#st').textContent=mm(G.tijd*e);if(u<1)requestAnimationFrame(tel)};tel();
 const W=bc.width=bc.clientWidth,H=bc.height=bc.clientHeight;bel=Array.from({length:26},()=>({x:Math.random()*W,y:H+Math.random()*H,r:8+Math.random()*26,v:40+Math.random()*70,f:Math.random()*6,s:0}));let l=performance.now();const lus=n=>{if(el.klaar.hidden)return;requestAnimationFrame(lus);const d=Math.min(.05,(n-l)/1000);l=n;bx.clearRect(0,0,W,H);bel=bel.filter(b=>{if(b.s){b.vy+=900*d;b.x+=b.vx*d;b.y+=b.vy*d;b.r-=d*9;bx.fillStyle=b.k;bx.strokeStyle='#0a1c54';bx.lineWidth=3;bx.beginPath();bx.arc(b.x,b.y,Math.max(0,b.r),0,7);bx.fill();bx.stroke();return b.r>1}b.y-=b.v*d;if(b.y<-40){b.y=H+40;b.x=Math.random()*W}const x=b.x+Math.sin(n*.001+b.f)*14;bx.beginPath();bx.arc(x,b.y,b.r,0,7);bx.fillStyle='rgba(255,255,255,.42)';bx.fill();bx.lineWidth=3;bx.strokeStyle='#fff';bx.stroke();bx.beginPath();bx.ellipse(x-b.r*.35,b.y-b.r*.4,b.r*.26,b.r*.14,-.7,0,7);bx.fillStyle='#fff';bx.fill();return true})};requestAnimationFrame(lus)}
const knal=(x,y)=>{for(let i=0;i<16;i++){const a=Math.random()*6.283,v=170+Math.random()*260;bel.push({s:1,x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v-160,r:5+Math.random()*8,k:['#35c3ff','#fff','#ff3b30','#7ee03a'][i%4]})}};
function rijNaar(i){if(G.mode!=='speel'||i<0||i>=STOPS.length||i===G.stop)return;spOn(false);G.stop=i;G.mode='rij';AT.x=0;AT.y=.6;geluid.klikje?.()}
const pijlL=$('#links'),pijlR=$('#rechts');pijlL.onclick=()=>rijNaar(G.stop-1);pijlR.onclick=()=>rijNaar(G.stop+1);function pijlen(){const l=G.stop<1,r=G.stop>STOPS.length-2,m=STOPS.length<2;if(pijlL.disabled!==l)pijlL.disabled=l;if(pijlR.disabled!==r)pijlR.disabled=r;const p=$('#rijden');if(p.hidden!==m)p.hidden=m}
function spelStap(dt){const st=STOPS[G.stop];
 if(G.mode==='titel'){K.u=0}else{const d=st.x-K.x;K.u=clamp(d*1.5,-1,1);if(G.mode==='rij'&&Math.abs(d)<.05&&Math.abs(K.vx)<.12){G.mode='speel';G.t=0}}
 if(G.mode==='rij')spOn(false);
 if(G.mode==='speel')G.tijd+=dt;if(G.mode!=='eind')G.getoond=false;
 if(G.mode==='speel'){G.t+=dt;G.kt+=dt;const ok=i=>game.ok[i];if(WIN.every((w,i)=>ok(i))&&BA.klaar()){G.klaarT=(G.klaarT||0)+dt;if(G.klaarT>1.5){G.klaarT=0;einde()}}else if(!LV.baas&&st.w.every(ok)&&!G.gezien?.has(G.stop)){G.klaarT=(G.klaarT||0)+dt;if(G.klaarT>1.5){G.klaarT=0;(G.gezien??=new Set()).add(G.stop);const n=STOPS.length;let k=1;while(k<n&&STOPS[(G.stop+k)%n].w.every(ok))k++;if(k<n)rijNaar((G.stop+k)%n)}}else G.klaarT=0;pijlen()}
 if(G.mode==='eind'){G.t+=dt;S.happy=1;orb.zt=.80;if(G.t>2.6&&!G.getoond){G.getoond=true;veeg(toonKlaar)}}
 // brandkraan vult Bo bij, dat kost een diamant
 if(G.vul>0){G.vul-=dt;S.fatT=Math.min(1,S.fatT+dt/1.9);const a=V3(1.55,.62,-1.36),b=tip,TT=.7;for(let i=0;i<4;i++){const v=b.clone().sub(a).divideScalar(TT);v.y+=DI.g/2*TT;drop(a,v.add(V3((Math.random()-.5)*.3,(Math.random()-.5)*.3,(Math.random()-.5)*.3)),.03+Math.random()*.03,3)}if(G.vul<=0)G.vul=0}
 el.spuit.classList.toggle('leeg',G.mode==='speel'&&S.fatT<=0&&!G.vul);const n=gemsNu();el.edels.forEach((e,i)=>e.classList.toggle('weg',i<3-n));
 DI.stap(dt);BA.stap(dt);sneeuwStap(dt);dotStap(dt);for(const g of gord.flat())if(g.wakker&&(Dt.i<0||!gord[Dt.i].includes(g)))g.stap(dt);
 wolken.forEach((m,i)=>{m.position.x+=dt*(.10+.03*i);if(m.position.x>42)m.position.x=-42});draai.rotation.z+=dt*.10;ballon.position.x+=dt*.06;ballon.position.y=9.4+Math.sin(S.t*.35)*.35;ballon.rotation.z=Math.sin(S.t*.5)*.03;if(ballon.position.x>16)ballon.position.x=-14;
 geluid.stap();meterTeken();uitleg(dt)}
const gc=$('#golf').getContext('2d');let mw=1,mv=0;
function meterTeken(){const x=S.fatT;mv+=((x-mw)*60-mv*7)*.016;mw+=mv*.016;const W=300,H=38;gc.fillStyle='#0a1c54';gc.fillRect(0,0,W,H);const e=mw*W;gc.fillStyle='#12b4ff';gc.beginPath();gc.moveTo(0,H);gc.lineTo(0,0);for(let y=0;y<=H;y+=3)gc.lineTo(Math.max(0,e+Math.sin(y*.22+S.t*6)*(1.5+Math.abs(mv)*14)),y);gc.lineTo(0,H);gc.fill();gc.fillStyle='#8be6ff';gc.fillRect(0,5,Math.max(0,e-8),6);gc.fillStyle='#ffd21f';gc.fillRect(W/3-1.5,0,3,H);gc.beginPath();gc.moveTo(W/3-7,0);gc.lineTo(W/3+7,0);gc.lineTo(W/3,9);gc.fill()}
let les=0,lt=0;function uitleg(dt){const u=el.uitleg;if(G.mode!=='speel'||les>2||LN>0){u.hidden=true;return}lt+=dt;const a=(les===0?el.spuit:$('#hoog')).getBoundingClientRect(),z=$('#stage').getBoundingClientRect();u.hidden=false;let x=a.left-z.left+a.width/2,y=a.top-z.top+a.height/2;
 if(les===0){const k=(lt*.8)%1;u.style.transform=`translate(${x}px,${y}px) scale(${k<.25?1.15-k*.6:1})`;if(S.squirt&&lt>1)gdr+=dt;if(gdr>1.1){les=1;lt=0;gdr=0}}
 else if(les===1){y+=Math.sin(lt*2.4)*a.height*.28;x-=0;u.style.transform=`translate(${x}px,${y}px)`;if(Math.abs(K.vH)>.4)gdr+=dt;if(gdr>.5){les=2;lt=0;gdr=0}}
 else{const b=el.spuit.getBoundingClientRect();x=b.left-z.left+b.width/2+Math.cos(lt*2.6)*30;y=b.top-z.top+b.height/2+Math.sin(lt*2.6)*30;u.style.transform=`translate(${x}px,${y}px)`;if(lt>4.5)les=3}}
let gdr=0;

// ---------- randen: kleur achter de balken van Safari volgt wat er echt boven- en onderin beeld staat ----------
const RAND={boven:'#29b3ff',onder:'#29b3ff',meta:$('meta[name="theme-color"]')};let randT=9,randBuf=null,randW=0,randS=null;
const hex=c=>'#'+c.map(v=>Math.round(clamp(v,0,255)).toString(16).padStart(2,'0')).join(''),dimK=c=>{const n=[10,42,134];return c.map((v,i)=>v+(n[i]-v)*.55)};
let lucht=[41,179,255],grond=[75,181,42];
function rand(){const n=$('#veeg').dataset.op?'veeg':!$('#levels').hidden?'levels':!$('#werelden').hidden?'werelden':!el.klaar.hidden?'klaar':!el.stop.hidden?'stop':'spel';let a,b;if(n==='veeg')a=b='#dff5ff';else if(!$('#thuis').hidden)a=b='#0a2a86';else if(!el.titel.hidden){a='#c9f1fb';b='#5bb81f'}else if(n==='werelden')a=b='#29b3ff';else if(n==='levels'){a=getComputedStyle($('#levels')).backgroundColor;b='#ffffff'}else if(n==='klaar')a=b='#ffc30f';else{a=hex(n==='stop'?dimK(lucht):lucht);b=hex(n==='stop'?dimK(grond):grond)}
 if(a===RAND.boven&&b===RAND.onder)return;RAND.boven=a;RAND.onder=b;const s=document.documentElement.style;s.setProperty('--edge-top-background',a);s.setProperty('--edge-bottom-background',b);RAND.meta?.setAttribute('content',a)}
// middelste kleur van de bovenste en onderste beeldrij, zonder op de videokaart te wachten
function randMeet(dt){randT+=dt;const g2=gl,w=g2.drawingBufferWidth;if(randS){const k=g2.clientWaitSync(randS,0,0);if(k===g2.TIMEOUT_EXPIRED)return;g2.deleteSync(randS);randS=null;const u=new Uint8Array(randW*8);g2.bindBuffer(g2.PIXEL_PACK_BUFFER,randBuf);g2.getBufferSubData(g2.PIXEL_PACK_BUFFER,0,u);g2.bindBuffer(g2.PIXEL_PACK_BUFFER,null);const med=o=>{const q=[];for(let i=0;i<randW;i+=4){const j=(o+i)*4;q.push([u[j],u[j+1],u[j+2]])}q.sort((a,b)=>a[0]+a[1]*2+a[2]-b[0]-b[1]*2-b[2]);return q[q.length>>1]};grond=med(0);lucht=med(randW);rand();return}
 if(randT<.35)return;randT=0;if(!randBuf)randBuf=g2.createBuffer();g2.bindFramebuffer(g2.FRAMEBUFFER,null);g2.bindBuffer(g2.PIXEL_PACK_BUFFER,randBuf);if(randW!==w){randW=w;g2.bufferData(g2.PIXEL_PACK_BUFFER,w*8,g2.STREAM_READ)}g2.readPixels(0,2,w,1,g2.RGBA,g2.UNSIGNED_BYTE,0);g2.readPixels(0,g2.drawingBufferHeight-3,w,1,g2.RGBA,g2.UNSIGNED_BYTE,w*4);g2.bindBuffer(g2.PIXEL_PACK_BUFFER,null);randS=g2.fenceSync(g2.SYNC_GPU_COMMANDS_COMPLETE,0);g2.flush()}
for(const n of['resize','pageshow'])addEventListener(n,()=>{randT=9;rand()});window.visualViewport?.addEventListener('resize',()=>{randT=9;rand()});
// ---------- per beeld ----------
let W=0,H=0,dpr=Math.min(devicePixelRatio||1,2),count=NH;const phone=Math.min(screen.width,screen.height)<700;if(phone)count=40000;const tablet=!phone&&navigator.maxTouchPoints>1;
// grote schermen: begrens het aantal beeldpunten, dat scheelt het meeste warmte
dpr=Math.min(dpr,Math.max(1,Math.sqrt((tablet?2.7e6:phone?2.4e6:4.2e6)/(innerWidth*innerHeight||1))));
const setCount=n=>{n=Math.round(n);count=n;hg.instanceCount=n;hgS.instanceCount=n;U.wid.value=Math.sqrt(NH/n);sg.instanceCount=Math.min(NH>>1,n/3|0)};const LODQ={cap:phone?40000:tablet?36000:64000,px:0};function vachtLOD(){const hh=Math.tan(cam.fov*Math.PI/360)*cam.position.distanceTo(S.p),px=1.1/hh*H*dpr;LODQ.px=px;const doel=clamp(px*px*.52,11000,LODQ.cap);if(Math.abs(doel-count)>count*.14)setCount(doel);hair.geometry=px<430?hgS:hg}setCount(count);
function size(){const r=$('#stage').getBoundingClientRect();if(r.width!==W||r.height!==H){W=r.width;H=r.height;renderer.setPixelRatio(dpr);renderer.setSize(W,H,false);cam.aspect=W/H;cam.updateProjectionMatrix();meetH()}}
function camera(dt){const k=1-Math.exp(-9*dt);orb.t+=(orb.tt-orb.t)*k;orb.p+=(orb.pt-orb.p)*k;orb.z+=(orb.zt-orb.z)*k;const hv=Math.tan(cam.fov*Math.PI/360),wide=W/H>1.05,cp=wide?.05:clamp(196/H,.12,.28),tp=clamp(92/H,.06,.2),base=Math.max((wide?5.6:LV.ruim&&G.mode!=='titel'?4.75:4.2)/(hv*cam.aspect),LV.zicht/(2*(1-tp-cp)*hv)),z=clamp((1-orb.z)/.6,0,1),dist=base*orb.z,hh=dist*hv;
 const ti=G.mode==='titel';K.sx+=(clamp((STOPS[G.stop].col-K.x-3.35)*.9+(G.stop?-.15:0),0,1.4)*(G.mode==='titel'?0:1)-K.sx)*(1-Math.exp(-2.2*dt));K.cx+=((G.mode==='eind'?5.2:K.x)-K.cx)*(1-Math.exp(-(G.mode==='eind'?1.6:3.2)*dt));
 const look=vc.set(!wide&&LV.ruim&&!ti?5.2+clamp((K.cx-2.2)*.3,-2.2,.2):K.cx+(wide?2.6:1.62+K.sx*.6),base*hv*(1-2*cp)-.25,0);if(G.mode==='eind')look.x=mix(look.x,wide?5.4:5.9,clamp(G.t,0,1));look.lerp(vb.set(K.cx+(ti?.62:.9),K.H+K.fy+(ti?1.0+hh*.10:1.0-hh*.1),0),Math.min(1,z*1.6));if(ti&&wide)look.x-=hh*cam.aspect*.46;
 cam.position.set(Math.sin(orb.t)*Math.cos(orb.p),Math.sin(orb.p),Math.cos(orb.t)*Math.cos(orb.p)).multiplyScalar(dist).add(look);cam.position.y=Math.max(.15,cam.position.y);cam.lookAt(look);cam.updateMatrixWorld();U.pix.value=2*hv/(H*dpr);
 sky.material.uniforms.iv.value.copy(cam.projectionMatrix).invert().premultiply(cam.matrixWorld)}
const tip=V3(),tdir=V3(),jdir=V3(0,.8,.6),ptip=V3();let zoom=0;const TF=.62;let emit=0,acc=0,wetT=0;
function fx(dt){ // gereedschap, druppels, blik
 U.wetS.value.w=0;U.finger.value.w=0;S.scare=Math.min(1,Math.abs(K.vH)*.35+Math.abs(K.vx)*.2);
 if(keys.ArrowUp)setH(K.Ht+dt*2.4);if(keys.ArrowDown)setH(K.Ht-dt*2.4);if(keys.w)AT.y=Math.min(3.0,AT.y+dt*2.6);if(keys.s)AT.y=Math.max(-3.6,AT.y-dt*2.6);if(keys.a)AT.x=Math.max(-REIK,AT.x-dt*2.6);if(keys.d)AT.x=Math.min(REIK,AT.x+dt*2.6);
if(G.vul){S.happy=Math.min(1,S.happy+dt*1.2);S.slv.y+=Math.sin(S.t*22)*dt*4}else S.happy=Math.max(0,S.happy-dt*.8);
 const nt=nachtN,lc=U.lampC.value;lc.lerp(vc.set(3.4,2.5,1.5).multiplyScalar(nt),1-Math.exp(-4*dt));U.lampP.value.set(K.x+3.1,.95,.35);glow.hl.value=mix(glow.hl.value,.5+nt*5,1-Math.exp(-4*dt));glow.fl.value=Math.abs(K.vH)>.08||Math.abs(K.vx)>.1?Math.pow(Math.max(0,Math.sin(S.t*9)),2):glow.fl.value*Math.exp(-6*dt);
 // eigen straal
 tip.copy(TRK[4]).add(V3(0,.09,.03)).applyMatrix4(bones[6]);tdir.set(Math.cos(S.aim+K.th),Math.sin(S.aim+K.th),0);if(S.fear>.02){const w=S.fear*(.05*Math.sin(S.t*37)+.05*Math.sin(S.t*11));tdir.set(Math.cos(S.aim+K.th+w),Math.sin(S.aim+K.th+w),0)}jdir.copy(tdir);
 // druk volgt de hoeveelheid water: volle buik = dikke, verre straal; bijna leeg = sputteren; leeg = nadruppelen
 S.press=0;if(!S.squirt)S.ramp=0;if(S.squirt&&!G.vul){S.ramp=Math.min(1,(S.ramp||0)+dt*5);const aim=S.ramp;const w=clamp(S.fat,0,1),full=Math.pow(w,.42);let pr=w>.012?mix(.36,1,full)*aim:0;
  if(w<.07&&pr){const g=Math.sin(S.t*19)+Math.sin(S.t*31+1);pr*=g>mix(.9,-1.2,w/.07)?1:.0;S.sv+=(Math.random()-.5)*dt*14}
  S.press=pr;{const u=Math.min(S.fatT,dt*(.020+.060*full)/(LV.cap*(1+.10*G.hulp)));S.fatT-=u;G.gebruikt+=u}
  emit+=dt*(pr>0?mix(60,900,pr*pr):S.fatT<=0?2.2:0);const sp=mix(1.6,6.6,pr),sz=mix(.018,.066,pr),wob=mix(.34,.16,pr);
  while(emit>1){emit--;if(!pr){drop(tip,V3(.3,-.1,(Math.random()-.5)*.2),.022);continue}
   const v=VJ.clone().multiplyScalar(.985+Math.random()*.03).add(V3((Math.random()-.5)*wob*1.5,(Math.random()-.5)*wob*1.5,(Math.random()-.5)*wob*.3)),k=Math.random();
   drop(tip.clone().lerp(ptip,k).addScaledVector(v,k*dt),v,sz*(.55+Math.random()*.6))}
  S.sv+=Math.sin(S.t*60)*dt*2*pr}
 ptip.copy(tip);K.jx=-Math.cos(S.aim)*S.press*7;K.jy=-Math.sin(S.aim)*S.press*5;S.yaw+=((S.squirt?1.38-.35*S.fear:1.05-.55*S.fear)-S.yaw)*(1-Math.exp(-7*dt));
 if(S.shakeT>0&&S.wet>.04){for(let i=0;i<4;i++){const a=Math.random()*6.283,y=.4+Math.random()*1.4,o=V3(Math.cos(a),0,Math.sin(a));drop(o.clone().multiplyScalar(.95).add(V3(0,y,0)).add(S.p),o.multiplyScalar(2.6+Math.random()*3).add(V3(0,1+Math.random()*2,0)),.010+Math.random()*.018)}S.wet*=Math.exp(-dt*1.2)}
 else if(S.wet>.08&&Math.random()<S.wet*dt*14){const a=Math.random()*6.283;drop(V3(Math.cos(a)*.7,.35,Math.sin(a)*.7).add(S.p),V3(),.016)}S.wet*=Math.exp(-dt*.02);
 // richten: jij kiest de plek op de muur, de straal zoekt de boog erheen
 {const q=1,bv=S.fear*.05;const tx=(STOPS[G.stop].col+AT.x)+Math.sin(S.t*13)*bv,ty=clamp(tip.y+AT.y+Math.cos(S.t*11)*bv,1.7,LV.top+1.25);const zT=BA.mik(tx,ty)??WZ;G.zT=zT;VJ.set((tx-tip.x)/TF*q,(ty-tip.y)/TF*q+DI.g/2*TF*mix(q,1,.4),(zT-tip.z)/TF);S.aimT=clamp(Math.atan2(VJ.y-1.2,Math.max(1.5,VJ.x)),-.45,1.25);
  const lx=tip.x+VJ.x*TF,ly=tip.y+VJ.y*TF-DI.g/2*TF*TF;ring.position.x+=(lx-ring.position.x)*.4;ring.position.y+=(ly-ring.position.y)*.4;ring.position.z=G.zT===WZ?-1.34:G.zT+.62;ring.visible=G.mode==='speel';ring.scale.setScalar(S.squirt?.85:1+.08*Math.sin(S.t*6))}
 if(G.vul)S.press=0;
 let n=0;for(const d of dr){if(!d.on)continue;d.v.y-=DI.g*dt;if(DI.wind&&d.b===0&&d.p.z>WZ+.1&&d.p.x>1)d.v.x+=DI.wind*dt;d.p.addScaledVector(d.v,dt);if(d.b!==3&&d.b!==4&&(d.p.z<-.55||LV.baas)&&d.p.x>FX-.2&&DI.raak(d)){dA.setXYZW(n,d.p.x,d.p.y,d.p.z,d.s);dV.setXYZ(n,d.v.x,d.v.y,d.v.z);n++;continue}if(d.p.y>=LV.top&&d.p.z<-1.45&&d.b!==4&&d.b!==3){d.b=4;d.v.set((Math.random()-.5)*2,.8+Math.random(),1+Math.random());d.s*=.5}
  if(d.b!==3&&d.v.y<0&&Math.abs(d.p.x-K.x)<2.05&&d.b!==4&&Math.abs(d.p.z)<.8&&d.p.y<1.3&&d.p.y>.6){d.b=3;d.v.set(d.v.x*.25+(Math.random()-.5)*1.4,.5+Math.random()*1.1,(Math.random()-.5)*2.2);d.s*=.6}
  if(d.p.z<WZ+.08&&d.b!==3&&d.b!==4&&d.p.x>FX&&d.p.x<FX+FW&&d.p.y<LV.top&&d.p.y>.02){DI.muur(d.p);if(nh<24)hits[nh++].set(d.p.x,d.p.y,.15+d.s*2.4,Math.min(1.3,d.s*22));if(Math.random()<.55){d.b=4;d.p.z=WZ+.10;d.v.set((Math.random()-.5)*2.6+d.v.x*.15,(Math.random()-.2)*2.2,.6+Math.random()*1.9);d.s*=.42}else{d.on=0;continue}}
  if(d.b===1){vb.copy(d.p).sub(S.p);vb.y-=1;if(vb.length()<.98){d.b=2;const nn=vb.normalize();d.v.copy(nn).multiplyScalar(.8+Math.random()*1.4).add(V3((Math.random()-.5),.6*Math.random(),(Math.random()-.5)));d.s*=.6}}
  if(d.p.y<.012){if(d.b===4){d.on=0;continue}if(d.s>.014&&d.v.y<-1.5&&Math.random()<.4){const k=d.s*.5;for(let i=0;i<2;i++)drop(V3(d.p.x,.02,d.p.z),V3((Math.random()-.5)*1.6,.6+Math.random()*1.2,(Math.random()-.5)*1.6),k,2)}d.on=0;continue}
  dA.setXYZW(n,d.p.x,d.p.y,d.p.z,d.s);dV.setXYZ(n,d.v.x,d.v.y,d.v.z);n++}dropG.instanceCount=n;drops.visible=n>0;dA.needsUpdate=dV.needsUpdate=true;
 // knipperen en kijken
 S.nb-=dt;if(S.nb<0){S.blink=1;S.nb=Math.random()<.2?.28:1.8+Math.random()*3.4}S.blink=Math.max(0,S.blink-dt*6.5);const bl=Math.sin(Math.min(1,S.blink)*Math.PI);
 const sh_=S.shakeT>.15?1:0,wetSq=0,wi=0;eyeU.lid.value=mix(eyeU.lid.value,Math.max(bl,sh_,wetSq,wi,S.happy*.10,(1-S.fat)*.22-S.scare,S.fear*(.38+.5*S.sq2)),1-Math.exp(-38*dt));eyeU.low.value=mix(eyeU.low.value,Math.max(S.happy*.95,sh_*.7,wetSq*.6),1-Math.exp(-14*dt));
 S.ng-=dt;const inv=m4.copy(bones[2]).invert();S.sq2=Math.max(0,(S.sq2||0)-dt*1.6);if(S.fear>.35){S.sw-=dt;if(S.sw<0){S.sw=1.3+Math.random()*1.4;S.bl=!S.bl;if(Math.random()<.35)S.sq2=1}
  if(Math.random()<S.fear*dt*7){const a=Math.random()*2.2-.2;drop(V3(Math.sin(a)*.72,1.75+Math.random()*.15,Math.cos(a)*.66).applyMatrix4(bones[2]),V3(Math.sin(a)*1.1,1.7+Math.random(),Math.cos(a)*1.0),.026,3)}}
 if(S.fear>.35&&S.bl){S.gT.set(.25,-.62,1);S.ng=.2}
 else if(S.squirt){S.gT.set(.12,Math.sin(S.aim)*.75-.1,1);S.ng=.3}
 else if(Math.abs(K.vH)>.35){S.gT.set(.1,Math.sign(K.vH)*.7,1);S.ng=.2}
 else if(S.ng<0){S.ng=.8+Math.random()*2.4;if(Math.random()<.62)S.gT.copy(cam.position).applyMatrix4(inv).sub(V3(0,1.44,.4));else S.gT.set((Math.random()-.5)*1.3,(Math.random()-.5)*.6,1)}
 const g=vb.copy(S.gT).normalize();g.z=Math.max(g.z,.72);g.normalize();S.gaze.lerp(g,1-Math.exp(-13*dt)).normalize();eyes.forEach((m,i)=>m.material.uniforms.ga.value.copy(S.gaze).add(vc.set(i?.05:-.05,0,0)).normalize());
 const lum=.2*U.Lc.value.x+.3*U.Lc.value.y+sh[0].y*.6+lc.x/(Math.max(1.5,U.lampP.value.distanceTo(S.p))**2+.25)*.35;eyeU.wor.value=S.fear;eyes.forEach(m=>m.scale.setScalar(1+.09*S.fear));eyeU.pup.value=mix(eyeU.pup.value,mix(clamp(.86-.15*lum+S.happy*.12+S.scare*.12,.62,.84),.36+.02*Math.sin(S.t*21),S.fear),1-Math.exp(-3.5*dt));
 eyeU.hInv.value.setFromMatrix4(m4.copy(bones[2]).invert());
 // licht
 // de dag schuift vanzelf door: ochtend, middag, avond, nacht
 dag=(dag+dt/DAGDUUR)%1;dagT+=dt;if(dagT>.4){dagT=0;const x=dag*4,i=Math.floor(x)%4,f=x-Math.floor(x),k=clamp((f-.35)/.65,0,1),u=k*k*(3-2*k),a=ENV[i],b=ENV[(i+1)%4];for(const q of KEYS)cur[q].set(...a[q]).lerp(vc.set(...b[q]),u);cur.e=mix(a.e,b.e,u);nachtN=mix(a.n,b.n,u);env=i;U.nachtK.value=clamp((nachtN-.5)*2,0,1);if(u>0&&u<1||!dagKlaar){dagKlaar=true;bakeEnv();statD=true}else if(u===0&&!dagVast){bakeEnv();statD=true;dagVast=true}if(u>0)dagVast=false}
 U.expo.value=cur.e;U.Lc.value.copy(cur.sc);const l=U.L.value.copy(cur.sun).normalize(),r=-U.rot.value,cx=Math.cos(r),sx=Math.sin(r);l.set(cx*l.x-sx*l.z,l.y,sx*l.x+cx*l.z);
 U.wind.value.set(Math.sin(S.t*.43)*1.3+DI.wind*1.4,0,Math.cos(S.t*.31)*.6)}
function draw(){
 headG.matrix.copy(bones[2]);tailG.matrix.copy(bones[12]);q1.setFromEuler(e1.set(S.bk.x,0,-S.bk.y));about(buckG.matrix,bones[2],PBK,q1);
 for(const g of[headG,tailG,buckG])g.matrixWorldNeedsUpdate=true;poseLift();dotPose();for(const[,g,m]of props){m.matrix.copy(g.matrix);m.matrixWorldNeedsUpdate=true}
 // vaste schaduwen maar een keer tekenen, bewegende schaduwen elk beeld (klein en scherp)
 U.bo.value.set(K.x,0,0);const stil=U.smapS.value,beweeg=sRT.depthTexture;
 if(statD||envT<1){statD=false;lcamS.position.copy(U.L.value).multiplyScalar(25).add(vb.set(5,4.2,-1.5));lcamS.lookAt(vb);lcamS.updateMatrixWorld();U.smatS.value.multiplyMatrices(lcamS.projectionMatrix,lcamS.matrixWorldInverse);U.smapS.value=null;U.smap.value=null;renderer.setRenderTarget(sRTS);renderer.clear();renderer.render(shStat,lcamS);U.smapS.value=sRTS.depthTexture}
 lcam.position.copy(U.L.value).multiplyScalar(12).add(vb.set(K.x+.35,Math.max(2.9,K.H*.5+1.3),0));lcam.lookAt(vb);lcam.updateMatrixWorld();U.smat.value.multiplyMatrices(lcam.projectionMatrix,lcam.matrixWorldInverse);
 U.smap.value=null;U.smapS.value=null;renderer.setRenderTarget(sRT);renderer.clear();renderer.render(shScene,lcam);stat.sch=renderer.info.render.triangles;U.smap.value=sRT.depthTexture;U.smapS.value=sRTS.depthTexture;
 renderer.setRenderTarget(null);renderer.render(scene,cam);stat.tri=renderer.info.render.triangles;stat.call=renderer.info.render.calls}
renderer.domElement.addEventListener('webglcontextlost',e=>{e.preventDefault();bewaar();location.reload()});
const stat={tri:0,sch:0,call:0};
const STEP=1/120;
function advance(dt){size();camera(dt);if(G.mode==='pauze'){S.press=0;geluid.stap();return}vachtLOD();fx(dt);gameStep(dt);acc=Math.min(acc+dt,STEP*4);while(acc>=STEP){acc-=STEP;for(let i=0;i<NB;i++)prev[i].copy(bones[i]);body(STEP);U.time.value=S.t;U.tub.value.copy(MB);U.tubI.value.copy(MB).invert();if(!window.__bo?.snel)simStep()}}
S.look=0;size();bakeEnv();K.x=K.cx=-2.6;setH(HMIN);await laadLevel(W0*10);if(!hoedOpen(op.hoed))op.hoed=0;zetHoed(op.hoed);naarTitel();if(op.g===false)geluid.zet(false);if(op.m===false)geluid.zetM(false);
for(let i=0;i<240;i++)body(STEP);for(let i=0;i<NB;i++)prev[i].copy(bones[i]);pass(initM,A);bind();camera(1);
let last=0,ft=16,tick=0,run=true;
let pauzeN=0,maat='';
function loop(now){if(!run)return;requestAnimationFrame(loop);if(document.hidden){last=now;return}
 // nooit meer dan 60 beelden per seconde, 30 als je stilzit te denken, en niets tekenen achter een dicht scherm
 const rustig=G.mode==='speel'&&!S.squirt&&!BA.aan&&!G.vul&&now-raakT>4000;if(now-last<(rustig?31:15.2))return;
 const dicht=/titel|levels|werelden|klaar/.test(schermNu);if(dicht){last=now;geluid.stap();ft=16.7;return}
 if(G.mode==='pauze'){const m=innerWidth+'x'+innerHeight;if(m!==maat){maat=m;pauzeN=0}if(++pauzeN>4){last=now;geluid.stap();ft=16.7;return}}else pauzeN=0;
 const dt=Math.min((now-last)/1000||.016,.05);last=now;advance(dt);draw();randMeet(dt);if(rustig){ft=16.7;return}
 // resolutie en vacht volgen de snelheid van het toestel, omlaag en weer omhoog
 ft=ft*.94+Math.min(dt,.05)*60;if(++tick>50){tick=0;if(ft>20.5){if(dpr>1.35)zetD(dpr-.2);else if(LODQ.cap>18000)LODQ.cap*=.8;else if(dpr>1)zetD(dpr-.15);goed=0}else if(ft<17.4&&++goed>5&&dpr<DM){zetD(dpr+.1);goed=0}
  if(proef)$('#proef').textContent=`${(1000/ft).toFixed(0)} beelden/s\n${(stat.tri/1000).toFixed(0)}k driehoeken\n${(stat.sch/1000).toFixed(0)}k schaduw\n${stat.call} opdrachten\n${(count/1000).toFixed(0)}k haren\nscherpte ${dpr.toFixed(2)}`}}
const DM=dpr,zetD=v=>{dpr=clamp(v,1,DM);W=0};let goed=0;const proef=/proef/.test(location.hash);$('#proef').hidden=!proef;
window.__bo={snel:0,scene,fac,rijNaar,BA,RAND,rand,randMeet,dotPose,nat(){rust=0},klaarFoto(i){FU.pol.value[i]=0;FU.shine.value[i]=9},FU,drops,get LV(){return LV},P,poseLift,go(){run=true;requestAnimationFrame(loop)},game,hits,cleanV,ring,G,AT,Dt,DI,scherm,veeg,toonKlaar,naarLevels,naarTitel,naarHoeden,laadLevel,zetHoed,op,LEVELS,einde,zetDag(v){dag=v;dagT=9;dagKlaar=false},stat,begin,druk,pauze,LODQ,STOPS,tip,renderer,S,U,K,orb,setH,spOn,advance,draw,cam,get WIN(){return WIN},get LN(){return LN},stop(){run=false},get count(){return count}};
$('#load').classList.add('weg');setTimeout(()=>$('#load')?.remove(),500);requestAnimationFrame(loop);
}catch(err){const l=$('#load')||$('#hint');l.textContent='Squeaky could not start on this device. Check your connection and reload. ('+err.message+')';console.error(err)}
