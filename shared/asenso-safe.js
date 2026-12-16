/* Dunong Asenso: keeping records safe. Made by Dunong (https://dunong.org).
   Shared by Puhunan and Tinda, which live on the same site and so can see each other's records on the same phone.
   This file only builds text, reads records and packs backup files. Each app shows the text in its own panels
   and saves only through its own code: nothing here writes to Tinda's database. The one thing it writes is the
   short cost and price list that Puhunan leaves for Tinda (see "live link" below), kept apart from both apps' records. */
"use strict";
(function(){
const LK='asenso-lang',BK='asenso-bk',PK='puhunan-v1',D=864e5;
const lang=()=>{try{const v=localStorage.getItem(LK);if(v==='en'||v==='tl')return v}catch(e){}return 'tl'};
const T=(tl,en)=>lang()==='en'?en:tl;
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const isIOS=()=>/iPhone|iPad|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
const standalone=()=>(window.matchMedia&&matchMedia('(display-mode: standalone)').matches)||navigator.standalone===true;
const GUIDE={tl:'/guides/paano-mag-backup-at-lumipat-sa-bagong-phone/',en:'/guides/en/back-up-and-move-to-a-new-phone/'};

/* ---------- reading the other app's records (read-only) ---------- */
function readPuhunan(){try{const raw=localStorage.getItem(PK);if(!raw)return null;const d=JSON.parse(raw);
  return d&&typeof d==='object'&&Array.isArray(d.prods)&&Array.isArray(d.ings)&&(d.prods.length||d.ings.length)?d:null}catch(e){return null}}
const T_LISTS=['products','customers','staff','suppliers','counts','mods'];
const T_RECS=['sales','credit','expenses','closes','invlog','shifts','timecards','orders','tickets','refunds'];
/* Opens Tinda's database without a version, so it never upgrades it, and cancels the open if the database does not
   exist yet, so Puhunan never creates an empty one. Returns the same object Tinda puts in its backup, or null. */
function readTinda(){return new Promise(res=>{let r,done=false;const end=v=>{if(!done){done=true;res(v)}};
  try{if(!window.indexedDB)return end(null);r=indexedDB.open('dunong-tinda')}catch(e){return end(null)}
  r.onupgradeneeded=()=>{try{r.transaction.abort()}catch(e){}};
  r.onerror=e=>{try{e.preventDefault()}catch(x){}end(null)};r.onblocked=()=>end(null);
  r.onsuccess=async()=>{const db=r.result;try{const names=Array.from(db.objectStoreNames);if(!names.includes('kv')){db.close();return end(null)}
    const all=s=>new Promise((ok,no)=>{const q=db.transaction(s).objectStore(s).getAll();q.onsuccess=()=>ok(q.result||[]);q.onerror=()=>no(q.error)});
    const m={};(await all('kv')).forEach(x=>{if(x&&x.k)m[x.k]=x.v});
    const d={app:'dunong-tinda',v:3,at:Date.now(),settings:Object.assign({},m.settings&&typeof m.settings==='object'?m.settings:{})};delete d.settings.sync;
    T_LISTS.forEach(k=>d[k]=Array.isArray(m[k])?m[k]:[]);
    for(const s of T_RECS)d[s]=names.includes(s)?await all(s):[];
    db.close();end(d.settings.setup&&(d.products.length||d.sales.length||d.customers.length||d.credit.length)?d:null)}
   catch(e){try{db.close()}catch(x){}end(null)}}})}

/* ---------- live link: Puhunan's costs and prices, followed by linked Tinda items ---------- */
/* After every save, Puhunan leaves each product's cost and price here, in centavos. Tinda reads the list when it
   opens, when it comes back to the screen and when Puhunan saves in another tab, and copies the values to the items
   that are linked to a Puhunan product. "at" changes only when a cost or price changes, so Tinda can tell old
   values from new ones. */
const FK='asenso-link';
function feedRead(){try{const d=JSON.parse(localStorage.getItem(FK)||'null');if(!d||typeof d!=='object'||!Array.isArray(d.items))return null;
  const c=v=>{const n=Math.round(+v);return isFinite(n)&&n>0?Math.min(n,1e9):0};
  return{at:+d.at||0,items:d.items.slice(0,500).filter(x=>x&&typeof x.id==='string'&&x.id).map(x=>({id:x.id.slice(0,40),name:String(x.name==null?'':x.name).slice(0,80),per:Math.max(1,Math.min(10000,Math.round(+x.per)||1)),cost:c(x.cost),price:c(x.price)}))}}catch(e){return null}}
function feedWrite(items){try{const old=feedRead();const sig=JSON.stringify(items);if(old&&JSON.stringify(old.items)===sig)return;
  localStorage.setItem(FK,JSON.stringify({v:1,at:Math.max(Date.now(),old?old.at+1:0),items}))}catch(e){}}

/* ---------- one backup file for both apps ---------- */
function pack(from,puhunan,tinda){return{app:'dunong-asenso',v:1,at:Date.now(),from,puhunan:puhunan||null,tinda:tinda||null}}
/* What a backup file holds: a combined file, an older Tinda file or an older Puhunan file. Locked files are opened first. */
function unpack(d){if(!d||typeof d!=='object')return null;
  if(d.app==='dunong-asenso'&&!d.enc)return{at:+d.at||0,puhunan:d.puhunan&&Array.isArray(d.puhunan.prods)?d.puhunan:null,tinda:d.tinda&&d.tinda.app==='dunong-tinda'&&Array.isArray(d.tinda.products)?d.tinda:null};
  if(d.app==='dunong-tinda'&&!d.enc)return{at:+d.at||0,puhunan:null,tinda:Array.isArray(d.products)?d:null};
  if(Array.isArray(d.prods)&&Array.isArray(d.ings))return{at:0,puhunan:d,tinda:null};
  return null}
const isLocked=d=>!!(d&&d.enc&&(d.app==='dunong-asenso'||d.app==='dunong-tinda'));
const b64=buf=>{const u=new Uint8Array(buf);let s='';for(let i=0;i<u.length;i+=0x8000)s+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(s)};
const unb64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
async function pwKey(pw,salt){const k=await crypto.subtle.importKey('raw',new TextEncoder().encode(pw),'PBKDF2',false,['deriveKey']);return crypto.subtle.deriveKey({name:'PBKDF2',hash:'SHA-256',salt,iterations:150000},k,{name:'AES-GCM',length:256},false,['encrypt','decrypt'])}
/* same lock as Tinda's password backups (AES-GCM, key from the password with PBKDF2) */
async function lock(json,pw,at){const salt=crypto.getRandomValues(new Uint8Array(16)),iv=crypto.getRandomValues(new Uint8Array(12));const ct=await crypto.subtle.encrypt({name:'AES-GCM',iv},await pwKey(pw,salt),new TextEncoder().encode(json));return JSON.stringify({app:'dunong-asenso',enc:1,at,salt:b64(salt),iv:b64(iv),data:b64(ct)})}
async function unlock(d,pw){const pt=await crypto.subtle.decrypt({name:'AES-GCM',iv:unb64(d.iv)},await pwKey(pw,unb64(d.salt)),unb64(d.data));return JSON.parse(new TextDecoder().decode(pt))}
const fileName=(store,date)=>'asenso-backup-'+(store?String(store).replace(/[^\w]+/g,'-').replace(/^-|-$/g,'').slice(0,30)+'-':'')+date+'.json';

/* A backup made in one app also covers the other app's records when it holds them. This small note, kept outside
   both apps' records, lets the other app know, so it does not nag about a backup that was already made. */
function noteBackup(parts){try{localStorage.setItem(BK,JSON.stringify({t:Date.now(),parts}))}catch(e){}}
function lastShared(part){try{const x=JSON.parse(localStorage.getItem(BK)||'null');return x&&Array.isArray(x.parts)&&x.parts.includes(part)?+x.t||0:0}catch(e){return 0}}

/* ---------- when to show the reminder ---------- */
/* s: {has, last (ms, 0 = never), changes, days, min, snooze (ms), stop, seen (ms when the first notice was shown)} */
function due(s,now){now=now||Date.now();if(!s.has)return null;
  if(!s.last&&!s.seen)return 'first';
  if(s.stop||now<(s.snooze||0)||(s.changes||0)<(s.min||1))return null;
  return now-(s.last||s.seen)>=s.days*D?'due':null}
function age(last,now){return last?Math.max(0,Math.floor(((now||Date.now())-last)/D)):Infinity}
/* level for the always-on status line: ok (within the reminder period), warn, or bad (never, or 3 periods late) */
function level(last,days){const a=age(last);return !last||a>=days*3?'bad':a>=days?'warn':'ok'}
function statusText(last,days){const a=age(last);
  if(!last)return'⚠️ '+T('Wala pang backup. Nasa phone na ito lang ang records mo.','No backup yet. Your records are only on this phone.');
  return(level(last,days)==='ok'?'✓ ':'⚠️ ')+T('Huling backup: ','Last backup: ')+(a===0?T('ngayon','today'):a===1?T('kahapon','yesterday'):a+T(' araw na',' days ago'))}

/* ---------- text ---------- */
const appName=a=>a==='tinda'?'Tinda':'Puhunan';
/* The reminder (pop-up). o: {app, kind:'first'|'due'|'info', last, utang (bool), other (bool: the other app has records)} */
function popupHTML(o){
  const risks=[T('nawala, nanakaw o nasira ang phone','the phone is lost, stolen or broken'),T('na-clear ang browser data, history o cache','browser data, history or cache is cleared'),T('na-reset o pinalitan ang phone','the phone is reset or replaced'),T('kusang nagbura ang phone dahil puno na ang storage','the phone deletes data on its own because storage is full')];
  if(isIOS()&&!standalone())risks.push(T('sa iPhone: mga 7 araw na hindi nabuksan sa Safari','on iPhone: about 7 days without opening it in Safari'));
  return'<p class="as-lead">'+T('Walang account ang libreng '+appName(o.app)+', kaya <b>nasa phone na ito lang</b> ang records mo. Walang kopya sa internet o sa Dunong. Hindi namin ito maibabalik kapag nawala.','The free '+appName(o.app)+' has no account, so your records are <b>only on this phone</b>. There is no copy online or with Dunong. We cannot bring them back if they are lost.')+'</p>'
   +(o.utang?'<p class="as-lead">'+T('Kasama rito ang listahan ng utang ng mga customer mo.','This includes the list of what your customers owe you.')+'</p>':'')
   +'<p class="as-lead"><b>'+T('Mawawala ang lahat kapag:','Everything is lost if:')+'</b></p><ul class="as-list">'+risks.map(r=>'<li>'+r+'</li>').join('')+'</ul>'
   +'<p class="as-lead">'+T('Ang backup ay isang maliit na file'+(o.other?' na kasama ang Puhunan at Tinda':'')+'. Itago ito <b>sa labas ng phone</b>: ipadala sa sarili sa Messenger, sa Google Drive o sa email. Gumawa ng bago kada linggo, o araw-araw kung marami kang benta o utang.','A backup is one small file'+(o.other?' with both Puhunan and Tinda':'')+'. Keep it <b>outside the phone</b>: send it to yourself on Messenger, to Google Drive or by email. Make a new one every week, or every day if you have many sales or credits.')+'</p>'}
function popupTitle(o){const a=age(o.last);return o.kind==='first'?T('💾 Mahalaga: i-backup ang records mo','💾 Important: back up your records'):!o.last?T('💾 Wala ka pang backup','💾 You have no backup yet'):o.kind==='due'?'💾 '+a+T(' araw nang walang backup',' days without a backup'):T('💾 Bakit kailangan ng backup','💾 Why you need a backup')}
const L={
  backupNow:()=>T('💾 I-backup ngayon','💾 Back up now'),
  move:()=>T('📱 Paano lumipat sa bagong phone','📱 How to move to a new phone'),
  later:()=>T('Mamaya na','Later'),
  stop:()=>T('Huwag nang ipaalala sa pop-up (makikita mo pa rin ang paalala sa loob ng app)','Do not remind me with a pop-up (you will still see the note inside the app)'),
  why:()=>T('Bakit?','Why?'),
  guide:()=>T('Basahin ang buong gabay ›','Read the full guide ›'),
  moveTitle:()=>T('📱 Paano lumipat sa bagong phone','📱 How to move to a new phone')
};
/* Steps to move to a new phone. Same steps in both apps. */
function moveHTML(app){const g=GUIDE[lang()];
  const steps=[
   T('<b>Sa lumang phone:</b> buksan ang Tinda o Puhunan at gumawa ng backup. Iisang file ito na kasama ang Tinda at Puhunan kung pareho mong ginagamit.','<b>On the old phone:</b> open Tinda or Puhunan and make a backup. It is one file with both Tinda and Puhunan if you use both.'),
   T('<b>Ipadala ang file sa sarili mo:</b> sa Messenger, Google Drive o email. Kung may password ang backup, isulat ito sa ligtas na lugar.','<b>Send the file to yourself:</b> on Messenger, Google Drive or by email. If the backup has a password, write it down somewhere safe.'),
   T('<b>Sa bagong phone:</b> buksan ang asenso.dunong.org/tinda/ o /puhunan/ sa browser na lagi mong gagamitin, gaya ng Chrome. Kung ilalagay sa Home Screen, ilagay muna bago mag-restore at doon na buksan.','<b>On the new phone:</b> open asenso.dunong.org/tinda/ or /puhunan/ in the browser you will always use, such as Chrome. If you will add it to the Home Screen, add it first, before restoring, and open it from there.'),
   T('<b>I-download ang backup file</b> mula sa Messenger, Drive o email papunta sa bagong phone.','<b>Download the backup file</b> from Messenger, Drive or email onto the new phone.'),
   T('<b>I-restore:</b> sa Tinda, Iba pa › I-restore mula sa backup (maibabalik din dito ang Puhunan). Sa Puhunan, Buwanang gastos › Data › Ibalik ang backup (Puhunan lang ang naibabalik doon, kaya i-restore din sa Tinda).','<b>Restore:</b> in Tinda, More › Restore from backup (Puhunan can be restored from there too). In Puhunan, Monthly costs › Data › Restore a backup (only Puhunan is restored there, so restore in Tinda too).'),
   T('<b>Suriin kung kumpleto:</b> paninda, utang, benta at produkto. Huwag munang burahin o i-reset ang lumang phone hangga\'t hindi kumpleto ang bago.','<b>Check that everything is there:</b> items, credit, sales and products. Do not delete or reset the old phone until the new one is complete.')];
  return'<ol class="as-steps">'+steps.map(s=>'<li>'+s+'</li>').join('')+'</ol>'
   +'<p class="as-lead"><b>'+T('Tandaan:','Remember:')+'</b> '+T('magkahiwalay ang records ng bawat browser. Ang Chrome, ang browser sa loob ng Facebook o Messenger, at ang app sa Home Screen ng iPhone ay may kanya-kanyang records. Buksan ang Tinda at Puhunan sa iisang paraan lang.','each browser keeps its own records. Chrome, the browser inside Facebook or Messenger, and an app on the iPhone Home Screen each have separate records. Always open Tinda and Puhunan the same way.')+'</p>'
   +'<p class="as-lead"><a href="'+g+'" target="_blank" rel="noopener">'+L.guide()+'</a></p>'}
/* Shown when the other app's records cannot be found on this phone. */
const notFound=other=>T('Walang nakitang '+appName(other)+' records sa browser na ito. Kung gumagamit ka ng '+appName(other)+', baka nasa ibang browser ito (hal. Chrome kumpara sa Facebook o Home Screen app). Buksan ang dalawang app sa iisang browser.','No '+appName(other)+' records were found in this browser. If you use '+appName(other)+', it may be in another browser (e.g. Chrome versus Facebook or a Home Screen app). Open both apps in the same browser.');

/* Small styles for the shared text; colours come from each app's own page. */
try{const s=document.createElement('style');s.textContent='.as-lead{margin:0 0 10px;line-height:1.5}.as-list,.as-steps{margin:0 0 12px;padding-left:22px;line-height:1.5}.as-list li,.as-steps li{margin:0 0 6px}.as-stop{display:flex;gap:10px;align-items:flex-start;margin:12px 0 4px;font-size:15px;line-height:1.4}.as-stop input{width:22px;height:22px;flex:none;margin:1px 0 0}';document.head.appendChild(s)}catch(e){}

window.AsensoSafe={T,lang,readPuhunan,readTinda,feedRead,feedWrite,pack,unpack,isLocked,lock,unlock,fileName,noteBackup,lastShared,due,age,level,statusText,popupHTML,popupTitle,moveHTML,notFound,L,GUIDE,isIOS,standalone,D};
})();
