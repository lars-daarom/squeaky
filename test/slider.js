await b.begin(4);b.K.x=.5;b.snel=1;adv(3);
const st=performance.now();let log=[];const m=()=>{b.poseLift();const e=b.P.a2.matrix.elements,a=b.P.a1.matrix.elements;return[b.K.H,b.K.fy,Math.atan2(a[1],a[0]),Math.atan2(e[1],e[0]),e[12],e[13],b.tip.x,b.tip.y,b.cam.position.y]};
let pr=null,mx=Array(9).fill(0),at=Array(9).fill(0);
for(let i=0;i<900;i++){const t=i/60;b.setH(t<3?5.85:t<5?1.46:t<5.4?5.85:t<5.8?1.46:t<7?5.85:3.6+2.4*Math.sin(t*5));adv(1/60);const v=m();if(pr)v.forEach((x,k)=>{let d=Math.abs(x-pr[k]);if(k==2||k==3)d=Math.min(d,6.283-d);if(d>mx[k]){mx[k]=d;at[k]=t.toFixed(2)+'/H'+b.K.H.toFixed(2)}});pr=v}
window.__r='max per beeld: '+['H','fy','arm1','arm2','elleboogx','elleboogy','tipx','tipy','cam'].map((n,k)=>n+' '+mx[k].toFixed(3)+' @'+at[k]).join(' | ')+' '+((performance.now()-st)/900).toFixed(0)+'ms'
