// Gravewick offline: the page comes fresh from the network when there is one, and from here when there is not
const C='gravewick-1',CORE=['./','app.webmanifest','icon-180.png','icon-192.png','icon-512.png','https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js'];
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>Promise.all(CORE.map(async u=>{try{const far=u.startsWith('http'),r=await fetch(new Request(u,far?{mode:'no-cors'}:{cache:'reload'}));if(r.ok||r.type==='opaque')await c.put(u,r)}catch{}}))))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('gravewick-')&&n!==C).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
const keep=async(q,r)=>{if(r&&(r.ok||r.type==='opaque')){const c=await caches.open(C);await c.put(q,r.clone())}return r};
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET')return;
  if(q.mode==='navigate'){const net=fetch(q).then(r=>keep('./',r));e.waitUntil(net.catch(()=>{}));
    e.respondWith((async()=>{const old=await caches.match('./');if(!old)return net;return Promise.race([net.catch(()=>old),new Promise(f=>setTimeout(()=>f(old),4000))])})());return}
  if(u.origin===location.origin||/(^|\.)(cdnjs\.cloudflare\.com|gstatic\.com|googleapis\.com)$/.test(u.hostname))e.respondWith(caches.match(q).then(h=>h||fetch(q).then(r=>keep(q,r))))});
