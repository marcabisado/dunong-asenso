/* Sahod offline cache. Made by Dunong (https://dunong.org).
   Own scope (/sahod/) and own cache (sahod-vN): on update it deletes only its own old caches, never another app's. */
const C='sahod-v2';
const CODE=['/sahod/app.js','/sahod/lang.js','/sahod/rates.js','/sahod/manifest.webmanifest'];
const FILES=['/sahod/',...CODE,'/sahod/sahod-icon.svg','/sahod/sahod-icon.ico','/sahod/sahod-apple-touch-icon.png','/sahod/sahod-icon-192.png','/sahod/sahod-icon-512.png','/sahod/sahod-icon-maskable-512.png'];
const keep=(k,res)=>{if(res&&res.ok&&!res.redirected){const cp=res.clone();caches.open(C).then(c=>c.put(k,cp)).catch(()=>{})}return res};
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('sahod-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin)return;
 /* the page: network first, so a rate update shows at once; the saved copy when offline */
 if(r.mode==='navigate'){if(!u.pathname.startsWith('/sahod/'))return;e.respondWith(fetch(r).then(res=>keep('/sahod/',res)).catch(()=>caches.match('/sahod/')));return}
 /* app code and rates: network first too, so old and new files never mix */
 if(CODE.includes(u.pathname)){e.respondWith(fetch(r).then(res=>keep(u.pathname,res)).catch(()=>caches.match(u.pathname)));return}
 /* icons and other static files: cache first */
 e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>keep(r,res))));});
