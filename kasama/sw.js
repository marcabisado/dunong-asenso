/* Kasama offline cache. Made by Dunong (https://dunong.org).
   Own scope (/kasama/) and own cache (kasama-vN): on update it deletes only its own old caches, never another app's. */
const C='kasama-v1';
/* /sahod/rates.js is the one rates file shared with Sahod: always fetched fresh when online, so both apps change together */
const CODE=['/kasama/app.js','/sahod/rates.js','/kasama/manifest.webmanifest'];
const FILES=['/kasama/',...CODE,'/kasama/kasama-icon.svg','/kasama/kasama-icon-192.png','/kasama/kasama-icon-512.png'];
const keep=(k,res)=>{if(res&&res.ok&&!res.redirected){const cp=res.clone();caches.open(C).then(c=>c.put(k,cp)).catch(()=>{})}return res};
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('kasama-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin)return;
 if(r.mode==='navigate'){if(!u.pathname.startsWith('/kasama/'))return;e.respondWith(fetch(r).then(res=>keep('/kasama/',res)).catch(()=>caches.match('/kasama/')));return}
 if(CODE.includes(u.pathname)){e.respondWith(fetch(r).then(res=>keep(u.pathname,res)).catch(()=>caches.match(u.pathname)));return}
 e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>keep(r,res))));});
