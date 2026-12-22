/* Puhunan offline cache. Made by Dunong (https://dunong.org). */
const C='puhunan-v9';
const FILES=['/puhunan/','/puhunan/app.js','/puhunan/lang.js','/shared/asenso-safe.js','/shared/install-card.js','/puhunan/manifest.webmanifest','/puhunan/puhunan-icon.svg','/puhunan/puhunan-icon.ico','/puhunan/puhunan-icon-192.png','/puhunan/puhunan-icon-512.png','/puhunan/puhunan-icon-maskable-512.png','/puhunan/puhunan-apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('puhunan-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin)return;
 /* app code and page are fetched fresh when online, so an update never mixes old and new files */
 if(u.pathname==='/puhunan/app.js'||u.pathname==='/puhunan/lang.js'||u.pathname==='/shared/asenso-safe.js'){e.respondWith(fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(C).then(c=>c.put(u.pathname,cp))}return res}).catch(()=>caches.match(u.pathname)));return}
 if(r.mode==='navigate'){e.respondWith(fetch(r).then(res=>{if(res.ok&&u.pathname.startsWith('/puhunan')){const cp=res.clone();caches.open(C).then(c=>c.put('/puhunan/',cp))}return res}).catch(()=>caches.match('/puhunan/')));return}
 e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}return res})));});
