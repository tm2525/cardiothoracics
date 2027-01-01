// Only used when the suite is hosted on its own web address. Fetches the newest copy, keeps it, and falls back to it with no signal.
const C='ct-suite-1';
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
e.respondWith(caches.open(C).then(async c=>{const k=u.origin+u.pathname,old=await c.match(k);if(old&&/\/hilum\/(data|vendor)|\/st4\/img\//.test(u.pathname))return old;
try{const r=await fetch(e.request);if(r.ok)c.put(k,r.clone()).catch(()=>{});return r}catch(x){if(old)return old;throw x}}))});
