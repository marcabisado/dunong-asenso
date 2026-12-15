/* Tinda offline cache. Made by Dunong (https://dunong.org). */
const C='tinda-v8';
const FILES=['/tinda/','/tinda/app.js','/tinda/manifest.webmanifest','/favicon.svg','/favicon.ico','/icon-192.png','/icon-512.png','/apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
 /* the app code is always fetched fresh when online, so an update never mixes old and new files */
 if(new URL(r.url).pathname==='/tinda/app.js'){e.respondWith(fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(C).then(c=>c.put('/tinda/app.js',cp))}return res}).catch(()=>caches.match('/tinda/app.js')));return}
 if(r.mode==='navigate'){e.respondWith(fetch(r).then(res=>{const cp=res.clone();caches.open(C).then(c=>c.put('/tinda/',cp));return res}).catch(()=>caches.match('/tinda/')));return}
 e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}return res})));});
