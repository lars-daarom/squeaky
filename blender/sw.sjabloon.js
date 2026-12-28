// Squeaky werkt offline: de kern gaat meteen in de cache, werelden zodra je ze speelt.
const V='squeaky-__VERSIE__',KERN=__KERN__;
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(KERN)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n!==V).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
 e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(h=>h||fetch(e.request).then(r=>{if(r.ok){const k=r.clone();caches.open(V).then(c=>c.put(e.request,k))}return r}).catch(()=>e.request.mode==='navigate'?caches.match('./'):Response.error())))});
