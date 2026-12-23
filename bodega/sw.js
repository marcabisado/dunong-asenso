/* Bodega offline cache. Made by Dunong (https://dunong.org).
   Own scope (/bodega/) and own cache (bodega-vN): on update it deletes only its own old caches, never another app's. */
const C='bodega-v2';
const CODE=['/bodega/app.js','/bodega/manifest.webmanifest'];
const FILES=['/bodega/',...CODE,'/bodega/bodega-icon.svg','/bodega/bodega-icon-192.png','/bodega/bodega-icon-512.png'];
const keep=(k,res)=>{if(res&&res.ok&&!res.redirected){const cp=res.clone();caches.open(C).then(c=>c.put(k,cp)).catch(()=>{})}return res};
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('bodega-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin)return;
 if(r.mode==='navigate'){if(!u.pathname.startsWith('/bodega/'))return;e.respondWith(fetch(r).then(res=>keep('/bodega/',res)).catch(()=>caches.match('/bodega/')));return}
 if(CODE.includes(u.pathname)){e.respondWith(fetch(r).then(res=>keep(u.pathname,res)).catch(()=>caches.match(u.pathname)));return}
 e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>keep(r,res))));});
