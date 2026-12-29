// Rekenkern van de puzzels, zonder beeld. Dezelfde code maakt de levels, bewijst dat ze oplosbaar zijn en geeft in het spel een hint.
// Een mechaniek: {s:letter, t:soort, p:[x,y], k:kleur, als:voorwaarde, ijs}. Soorten: R rad, E emmer die leegloopt, H hendel, B klokken op volgorde, T trechter.
// Voorwaarden zijn letters: 'a' = mechaniek a staat aan, 'C' = hendel c staat naar rechts. 'ab' = allebei tegelijk.
export function logica(pz){const m=pz.m,ix={};m.forEach((q,i)=>ix[q.s]=i);const ramen=[...new Set([...pz.luik.map(l=>l[0]),...m.filter(q=>q.t==='T').flatMap(q=>q.naar.map(r=>r[0]))])],N=m.length;
 const L={m,ix,ramen};
 const geldt=L.geldt=(c,st)=>{for(const ch of c||''){const i=ix[ch.toLowerCase()],b=st>>i&1;if(m[i].t==='H'?(ch===ch.toLowerCase()?b:!b):!b)return false}return true};
 L.raamVrij=(r,st)=>{const l=pz.luik.find(l=>l[0]===r);if(l&&!geldt(l[1],st))return false;const T=m.filter(q=>q.t==='T'&&q.naar.some(n=>n[0]===r));return !T.length||T.some(q=>geldt(q.als,st)&&q.naar.some(n=>n[0]===r&&geldt(n[1],st)))};
 L.acties=(st,leeg)=>{const u=[];m.forEach((q,i)=>{const b=st>>i&1;if(q.t==='T')return;if(q.t==='E'&&b&&leeg)u.push({i,leeg:1,n:st^(1<<i)});if(b&&q.t!=='H')return;if(geldt(q.als,st))u.push({i,n:st^(1<<i)})});ramen.forEach((r,j)=>{if(!(st>>(N+j)&1)&&L.raamVrij(r,st))u.push({raam:r,n:st|1<<(N+j)})});return u};
 const vol=((1<<ramen.length)-1)<<N,klaar=st=>(st&vol)===vol;
 L.staat=(aan,schoon)=>{let s=0;aan.forEach((v,i)=>{if(v)s|=1<<i});ramen.forEach((r,j)=>{if(schoon(r))s|=1<<(N+j)});return s};
 // kortste oplossing, breedte eerst
 L.plan=(st=0)=>{if(klaar(st))return[];const van=new Map([[st,null]]);let rij=[st];while(rij.length){const nw=[];for(const s of rij)for(const a of L.acties(s)){if(van.has(a.n))continue;van.set(a.n,[s,a]);if(klaar(a.n)){const u=[];let q=a.n;while(van.get(q)){const[p,b]=van.get(q);u.unshift(b);q=p}return u}nw.push(a.n)}rij=nw}return null};
 // kan de speler zich nergens vastdraaien? vanuit elke bereikbare stand moet het einde haalbaar blijven
 L.veilig=()=>{const uit=new Map(),terug=new Map(),st=[0];uit.set(0,1);const eind=[];while(st.length){const s=st.pop();if(klaar(s))eind.push(s);for(const a of L.acties(s,true)){if(!terug.has(a.n))terug.set(a.n,[]);terug.get(a.n).push(s);if(!uit.has(a.n)){uit.set(a.n,1);st.push(a.n)}}}const goed=new Set(eind),r=[...eind];while(r.length)for(const p of terug.get(r.pop())||[])if(!goed.has(p)){goed.add(p);r.push(p)}return goed.size===uit.size?uit.size:0};
 return L}
