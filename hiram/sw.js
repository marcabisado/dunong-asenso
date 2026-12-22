/* Hiram offline cache. Made by Dunong (https://dunong.org).
   Own scope (/hiram/) and own cache (hiram-vN): on update it deletes only its own old caches, never another app's. */
const C='hiram-v2';
const CODE=['/hiram/app.js','/hiram/lang.js','/hiram/rates.js','/hiram/manifest.webmanifest'];
const FILES=['/hiram/',...CODE,'/hiram/hiram-icon.svg','/hiram/hiram-icon.ico','/hiram/hiram-apple-touch-icon.png','/hiram/hiram-icon-192.png','/hiram/hiram-icon-512.png','/hiram/hiram-icon-maskable-512.png'];
const keep=(k,res)=>{if(res&&res.ok&&!res.redirected){const cp=res.clone();caches.open(C).then(c=>c.put(k,cp)).catch(()=>{})}return res};
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('hiram-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin)return;
 /* the page: network first, so a rate update shows at once; the saved copy when offline */
 if(r.mode==='navigate'){if(!u.pathname.startsWith('/hiram/'))return;e.respondWith(fetch(r).then(res=>keep('/hiram/',res)).catch(()=>caches.match('/hiram/')));return}
 /* app code and rates: network first too, so old and new files never mix */
 if(CODE.includes(u.pathname)){e.respondWith(fetch(r).then(res=>keep(u.pathname,res)).catch(()=>caches.match(u.pathname)));return}
 /* icons and other static files: cache first */
 e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>keep(r,res))));});
