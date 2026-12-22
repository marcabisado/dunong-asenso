/* Tinda offline cache. Made by Dunong (https://dunong.org). */
const C='tinda-v16';
const FILES=['/tinda/','/tinda/app.js','/shared/asenso-safe.js','/shared/install-card.js','/tinda/manifest.webmanifest','/tinda/tinda-icon.svg','/tinda/tinda-icon.ico','/tinda/tinda-icon-192.png','/tinda/tinda-icon-512.png','/tinda/tinda-icon-maskable-512.png','/tinda/tinda-apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
 /* the app code is always fetched fresh when online, so an update never mixes old and new files */
 const pn=new URL(r.url).pathname;if(pn==='/tinda/app.js'||pn==='/shared/asenso-safe.js'){e.respondWith(fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(C).then(c=>c.put(pn,cp))}return res}).catch(()=>caches.match(pn)));return}
 if(r.mode==='navigate'){e.respondWith(fetch(r).then(res=>{const cp=res.clone();caches.open(C).then(c=>c.put('/tinda/',cp));return res}).catch(()=>caches.match('/tinda/')));return}
 e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}return res})));});
