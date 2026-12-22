/* Tinda app. Made by Dunong (https://dunong.org). Kept in its own file so the page can forbid inline scripts. */
"use strict";
/* ========== Language ========== */
const LK='asenso-lang';
let lang=(()=>{try{const v=localStorage.getItem(LK);if(v==='en'||v==='tl')return v}catch(e){}return 'tl'})();
const tt=(en,tl)=>lang==='tl'?tl:en;
function applyAB(){document.querySelectorAll('[data-ab]').forEach(e=>e.hidden=e.dataset.ab!==lang);document.documentElement.lang=lang==='tl'?'fil':'en'}
function setLang(l){lang=l;try{localStorage.setItem(LK,l)}catch(e){}applyAB();if(st.settings&&st.settings.setup)renderAll()}

/* ========== Helpers ========== */
const $=s=>document.querySelector(s);
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const uid=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,7);
function peso(c){c=Math.round(c||0);const n=c<0;c=Math.abs(c);return(n?'−':'')+'₱'+(c/100).toLocaleString('en-PH',{minimumFractionDigits:c%100?2:0,maximumFractionDigits:2})}
function toC(v){const n=parseFloat(String(v==null?'':v).replace(/[^0-9.\-]/g,''));return isFinite(n)?Math.round(n*100):0}
const inC=c=>c?String(Math.round(c)/100):'';
function num(v){const n=parseFloat(String(v==null?'':v).replace(/[^0-9.\-]/g,''));return isFinite(n)?n:0}
const fq=q=>(Math.round(q*100)/100).toLocaleString('en-PH');
const dayKey=t=>{const d=new Date(t);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')};
const startOfDay=t=>{const d=new Date(t);d.setHours(0,0,0,0);return d.getTime()};
function fdate(t,withTime){const d=new Date(t);const o={month:'short',day:'numeric'};if(d.getFullYear()!==new Date().getFullYear())o.year='numeric';let s=d.toLocaleDateString(lang==='tl'?'fil-PH':'en-PH',o);if(withTime)s+=' '+d.toLocaleTimeString('en-PH',{hour:'numeric',minute:'2-digit'});return s}
function toast(m){const e=$('#toast');e.textContent=m;e.classList.add('on');clearTimeout(toast.t);toast.t=setTimeout(()=>e.classList.remove('on'),2200)}
function focusSoon(el){setTimeout(()=>{const a=document.activeElement;if(!a||a===document.body||!$('#sheetIn').contains(a))el.focus()},60)}
const sum=(a,f)=>a.reduce((s,x)=>s+(f?f(x):x),0);

/* ========== Storage (IndexedDB, all on this device) ========== */
const STORES=['kv','sales','credit','expenses','closes','invlog','shifts','timecards','orders','tickets','refunds'];
const RECS=['sales','credit','expenses','closes','invlog','shifts','timecards','orders','tickets','refunds'];/* append-style records, one IndexedDB store each */
const LISTS=['products','customers','staff','suppliers','counts','mods'];/* small lists kept in kv, synced item by item */
const DB={db:null,mem:false,
 open(){return new Promise(res=>{try{const r=indexedDB.open('dunong-tinda',3);
  r.onupgradeneeded=()=>{const d=r.result;STORES.forEach(n=>{if(!d.objectStoreNames.contains(n))d.createObjectStore(n,{keyPath:n==='kv'?'k':'id'})})};
  r.onsuccess=()=>{this.db=r.result;res()};r.onerror=()=>{this.mem=true;res()}}catch(e){this.mem=true;res()}})},
 all(s){if(this.mem)return Promise.resolve([]);return new Promise((res,rej)=>{const q=this.db.transaction(s).objectStore(s).getAll();q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)})},
 put(s,v,noSync){if(!noSync&&s!=='kv')Sync.mark(s,v.id);if(this.mem)return Promise.resolve();return new Promise((res,rej)=>{const tx=this.db.transaction(s,'readwrite');tx.objectStore(s).put(v);tx.oncomplete=res;tx.onerror=()=>{rej(tx.error);toast(tt('Could not save! Phone storage may be full.','Hindi na-save! Baka puno na ang storage ng phone.'))}})},
 del(s,id,noSync){if(!noSync)Sync.gone(s,id);if(this.mem)return Promise.resolve();return new Promise(res=>{const tx=this.db.transaction(s,'readwrite');tx.objectStore(s).delete(id);tx.oncomplete=res;tx.onerror=res})},
 clear(s){if(this.mem)return Promise.resolve();return new Promise(res=>{const tx=this.db.transaction(s,'readwrite');tx.objectStore(s).clear();tx.oncomplete=res;tx.onerror=res})}
};
const st={settings:{},products:[],customers:[],staff:[],suppliers:[],counts:[],sales:[],credit:[],expenses:[],closes:[],invlog:[],shifts:[],timecards:[],orders:[],tickets:[],refunds:[],mods:[]};
const saveKV=(k,noSync)=>{if(!noSync){if(LISTS.includes(k))Sync.markList(k);else if(k==='settings')Sync.markSettings()}return DB.put('kv',{k,v:st[k]})};
async function loadAll(){
 const kv=await DB.all('kv');kv.forEach(r=>st[r.k]=r.v);
 st.settings=st.settings||{};LISTS.forEach(k=>st[k]=st[k]||[]);
 for(const s of RECS)st[s]=(await DB.all(s)).sort((a,b)=>a.t-b.t);
 /* one-time: give every counted item a starting entry so stock = sum of its history (needed for multi-phone sync) */
 const seen=new Set(st.invlog.map(e=>e.pid));let changed=false;
 for(const p of st.products)if(p.track&&(p.stock||0)!==0&&!seen.has(p.id)){const e={id:uid(),t:p.t||Date.now(),pid:p.id,name:p.name,qty:p.stock,type:'start'};st.invlog.push(e);await DB.put('invlog',e);changed=true}
 if(changed)st.invlog.sort((a,b)=>a.t-b.t);
}

/* ========== Business types ========== */
const TYPES={sari:{em:'🏪',cats:['Inumin','Pagkain','Snacks','Kape','Sabon at panlinis','Load','Iba pa']},
 carinderia:{em:'🍛',cats:['Ulam','Kanin','Inumin','Merienda','Iba pa']},
 online:{em:'📦',cats:['Products','Shipping','Iba pa']},
 other:{em:'🛒',cats:['Products','Services','Iba pa']}};
const isCar=()=>st.settings.type==='carinderia';
const isOnline=()=>st.settings.type==='online';
const EMOJIS='🛒🥫🍚🍜🍝🥤🧃☕🍵🥛🧋🍞🥖🍬🍫🍭🍪🥜🍿🧂🧄🧅🥚🍳🧈🍗🍖🥩🐟🦐🦑🥓🌭🍔🍕🍟🍲🍛🥘🍢🍡🥟🍤🥗🥬🥦🥕🌽🍆🍅🍌🍍🥭🍉🍊🍎🧊🍦🎂🧁🍰🍮🧴🧼🧽🧻🪥🧹🪣🔋💡🕯️🔥⛽📱💳🎫✂️👕👗👟🧢🎒💄🪮🧸🎁📦🧾⭐'.match(/\p{Extended_Pictographic}️?/gu);
const EXP_CATS=[['Paninda / Restock','Stock / Restock'],['Kuryente','Electricity'],['Tubig','Water'],['Upa','Rent'],['Gasul / LPG','LPG / Gas'],['Sahod','Wages'],['Pamasahe / Delivery','Fare / Delivery'],['Iba pa','Other']];
const PAY={cash:['Cash','Cash'],gcash:['GCash','GCash'],maya:['Maya','Maya'],bank:['Bank','Bangko'],utang:['Credit (utang)','Utang'],other:['Other','Iba pa'],split:['Split (2 ways)','Hati (2 paraan)'],refund:['Refund','Refund']};
const PAY_MAIN=['cash','gcash','utang'];const PAY_SEL=['cash','gcash','maya','bank','utang','other','split'],SPLIT_M=['cash','gcash','maya','bank','utang','other'];
/* how a sale was paid, as {method: amount} */
function paidBy(s){const o={};if(s.pays)s.pays.forEach(p=>o[p.m]=(o[p.m]||0)+p.a);else if(s.pay==='utang'){o.cash=s.down||0;o.utang=s.total-(s.down||0)}else o[s.pay]=s.total;return o}
const refundsOf=id=>st.refunds.filter(r=>r.saleId===id);
const refundedQty=(s,i)=>sum(refundsOf(s.id),r=>sum(r.items.filter(x=>x.i===i),x=>x.qty));
/* Suki points: stored in centavos, 1 point = ₱1. Always added up from sales and refunds so phones agree. */
const loyaltyOn=()=>!!(st.settings.loyalty&&st.settings.loyalty.on);
function points(cid){const c=st.customers.find(x=>x.id===cid);return(c&&c.pts0||0)+sum(st.sales.filter(s=>s.cid===cid&&!s.void),s=>(s.pe||0)-(s.pu||0))-sum(st.refunds.filter(r=>r.cid===cid),r=>r.pb||0)}
const fpts=c=>fq(Math.max(0,c)/100);
const newOrder=ot=>({pay:'cash',recv:'',disc:'',fee:'',cid:'',otype:ot||'dine',note:'',down:'',pts:'',m1:'cash',m2:'gcash',a1:''});
const payName=k=>tt(...(PAY[k]||PAY.other));

/* ========== Product helpers ========== */
const P=id=>st.products.find(p=>p.id===id);
function unitsOf(p){return [{id:'',label:p.base||'pc',price:p.price,qty:1}].concat(p.units||[])}
function stockBadge(p){if(!p.track)return'';const s=p.stock||0;if(s<=0)return'<span class="st out">'+tt('Out','Ubos')+'</span>';const cls=s<=(p.low||0)?' low':'';return'<span class="st'+cls+'">'+fq(s)+'</span>'}
const lowItems=()=>st.products.filter(p=>p.track&&!p.hide&&(p.stock||0)<=(p.low||0));
const r2=n=>Math.round(n*1000)/1000;
/* Every stock change goes through here and is written to the inventory history.
   Stock is always the sum of an item's history, so phones can merge safely. */
const INV_TYPES={start:['Starting stock','Simulang stock'],sale:['Sold','Nabenta'],void:['Void (returned)','Void (ibinalik)'],restock:['Restock','Restock'],adjust:['Adjustment','Adjustment'],count:['Stock count','Bilang ng stock'],produce:['Cooked / made','Niluto / ginawa'],edit:['Edited','Binago'],refund:['Refund (returned)','Refund (ibinalik)'],menu:['Menu servings','Servings sa menu']};
const REASONS={damaged:['Damaged','Nasira'],expired:['Expired / spoiled','Expired / panis'],lost:['Lost / missing','Nawala'],own:['Own use','Ginamit sa bahay'],given:['Given away','Ibinigay / libre'],returned:['Returned to supplier','Ibinalik sa supplier'],found:['Found / extra','Nakita / sobra'],fix:['Correction','Pagtatama'],other:['Other','Iba pa']};
async function moveStock(p,qty,type,extra){if(!p||!qty)return null;qty=r2(qty);p.stock=r2((p.stock||0)+qty);
 const e=Object.assign({id:uid(),t:Date.now(),pid:p.id,name:p.name,qty,type,cost:p.cost||0},extra||{});const u=me();if(u){e.by=u.id;e.byName=u.name}
 st.invlog.push(e);await DB.put('invlog',e);return e}
function recomputeStock(){const m={};st.invlog.forEach(e=>{m[e.pid]=(m[e.pid]||0)+e.qty});st.sales.forEach(s=>{if(!s.void)s.items.forEach(i=>(i.mv||[]).forEach(([id,q])=>{m[id]=(m[id]||0)-q}))});st.refunds.forEach(r=>r.items.forEach(i=>(i.mv||[]).forEach(([id,q])=>{m[id]=(m[id]||0)+q})));st.products.forEach(p=>{if(p.track)p.stock=r2(m[p.id]||0)})}
/* full stock history: history rows plus the moves stored in sales */
function stockEvents(){const ev=st.invlog.slice();st.sales.forEach(s=>s.items.forEach(i=>(i.mv||[]).forEach(([id,q])=>{const p=P(id);const via=id!==i.pid?i.name:'';ev.push({id:s.id+id,t:s.t,pid:id,name:p?p.name:i.name,qty:-q,type:'sale',byName:s.byName,via,cost:p?p.cost:0});if(s.void)ev.push({id:s.id+id+'v',t:s.voidT||s.t,pid:id,name:p?p.name:i.name,qty:q,type:'void',byName:s.voidByName,via,cost:p?p.cost:0})})));st.refunds.forEach(r=>r.items.forEach(i=>(i.mv||[]).forEach(([id,q])=>{const p=P(id);ev.push({id:r.id+id,t:r.t,pid:id,name:p?p.name:i.name,qty:q,type:'refund',byName:r.byName,via:id!==i.pid?i.name:'',note:r.reason,cost:p?p.cost:0})})));return ev.sort((a,b)=>a.t-b.t)}
/* Recipe: ingredients used per 1 unit (base) of this item */
const recipeOf=p=>(p&&p.recipe||[]).filter(r=>P(r.pid)&&r.qty>0);
const recipeCost=p=>Math.round(sum(recipeOf(p),r=>(P(r.pid).cost||0)*r.qty));
/* ========== Variants ==========
 A variant (a flavor, color or size with its own price and stock) is its own item record, so it keeps its own price,
 cost, stock, barcode, tingi sizes, recipe and Puhunan link, and every report, sync and backup works on it as is.
 Variants of one item share p.vg (group id) and p.vgn (the item's name); p.vn is the variant's own name, and
 p.name is always vgn+' – '+vn, the same form the Loyverse import uses. Category and emoji are shared in the group. */
const vName=(g,v)=>String(g).trim()+' – '+String(v).trim();
const sibs=p=>p&&p.vg?st.products.filter(x=>x.vg===p.vg):(p?[p]:[]);
const gName=p=>p.vg&&p.vgn?p.vgn:p.name;
/* A to Z by name, without minding capital letters or accents, and with numbers in order (Item 2 before Item 10) */
const COLL=new Intl.Collator('fil',{sensitivity:'base',numeric:true});
const byName=(a,b)=>COLL.compare(String(a==null?'':a).trim(),String(b==null?'':b).trim()),nameCmp=(a,b)=>byName(a.name,b.name);
/* guess a variant name from an older item's name: "Halo-Halo Ube" in "Halo-Halo" is "Ube" */
function vGuess(gn,name){const g=String(gn).trim().toLowerCase(),n=String(name).trim();if(g&&n.toLowerCase().startsWith(g))return n.slice(g.length).replace(/^[\s\-–—:(,/]+|[\s)]+$/g,'').slice(0,30);return''}

/* ========== Categories ==========
 The owner's own list (settings.cats, in their order, kept on this phone) plus every category an item uses, so a
 category made on another phone shows up as soon as an item there uses it. Until the owner changes the list, the
 starting list for the business type is used. Names match without minding capital letters. */
const catEq=(a,b)=>String(a||'').trim().toLowerCase()===String(b||'').trim().toLowerCase();
function catList(){const own=Array.isArray(st.settings.cats)?st.settings.cats:(TYPES[st.settings.type]||TYPES.sari).cats;const out=[],seen=new Set();
 const add=c=>{c=String(c||'').trim();const k=c.toLowerCase();if(c&&!seen.has(k)){seen.add(k);out.push(c)}};
 own.forEach(add);st.products.map(p=>p.cat).filter(Boolean).sort(byName).forEach(add);return out}
const catCount=c=>st.products.filter(p=>catEq(p.cat,c)).length;
async function saveCats(list){st.settings.cats=list.slice(0,200);await saveKV('settings')}
/* adds a new category to the owner's list; returns its name, or the existing one with the same name */
async function newCat(name){name=String(name||'').trim().slice(0,30);if(!name)return'';const ex=catList().find(c=>catEq(c,name));if(ex)return ex;await saveCats(catList().concat([name]));return name}

/* ========== Staff, PINs and roles ========== */
const DEV=(()=>{let d;try{d=localStorage.getItem('tinda-dev');if(!d){d=uid();localStorage.setItem('tinda-dev',d)}}catch(e){d='dev'}return d})();
const ROLES={owner:['Owner','May-ari'],manager:['Manager','Manager'],cashier:['Cashier','Cashier']};
const staffOn=()=>st.staff.some(s=>s.active!==false&&s.role==='owner');
let meId='';try{localStorage.removeItem('tinda-user')}catch(e){}/* the PIN is asked again every time the app is opened */
const me=()=>staffOn()?st.staff.find(s=>s.id===meId&&s.active!==false)||null:null;
function setMe(id){meId=id||'';lastAct=Date.now()}
/* what each role may do; owners can do everything */
function can(x){if(!staffOn())return true;const u=me();if(!u)return false;if(u.role==='owner')return true;
 const mgr=['sell','credit','count','expense','items','stock','report','history','shift','suppliers','orders','labels','void','discount'];
 const cash=['sell','credit','count','expense','history','shift'].concat(u.canVoid?['void','discount']:[]);
 return(u.role==='manager'?mgr:cash).includes(x)}
const hex=b=>[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('');
/* PINs are stored as slow salted hashes (PBKDF2, 100,000 rounds), never as the PIN itself. */
async function hashOld(pin,salt){const b=new TextEncoder().encode(salt+':'+pin);try{return hex(await crypto.subtle.digest('SHA-256',b))}catch(e){let h=0;for(const c of b)h=(h*31+c)|0;return'x'+h}}
async function hashPin(pin,salt){try{const k=await crypto.subtle.importKey('raw',new TextEncoder().encode(String(pin)),'PBKDF2',false,['deriveBits']);return'p2$'+hex(await crypto.subtle.deriveBits({name:'PBKDF2',hash:'SHA-256',salt:new TextEncoder().encode(String(salt)),iterations:100000},k,256))}catch(e){return hashOld(pin,salt)}}
async function pinOk(pin,salt,stored){if(!stored)return false;return(String(stored).startsWith('p2$')?await hashPin(pin,salt):await hashOld(pin,salt))===stored}
const openShift=()=>st.shifts.find(s=>!s.closeT&&s.dev===DEV);
const stamp=o=>{const u=me();if(u){o.by=u.id;o.byName=u.name}const sh=openShift();if(sh)o.sh=sh.id;return o};

/* ========== Credit helpers ========== */
const C=id=>st.customers.find(c=>c.id===id);
function balance(cid){return sum(st.credit.filter(e=>e.cid===cid),e=>e.type==='utang'?e.amt:-e.amt)}
const totalCredit=()=>sum(st.customers,c=>Math.max(0,balance(c.id)));

/* ========== Cart ========== */
let cart=[];try{cart=JSON.parse(localStorage.getItem('tinda-cart')||'[]')}catch(e){cart=[]}
const saveCart=()=>{try{localStorage.setItem('tinda-cart',JSON.stringify(cart))}catch(e){}};
let order=newOrder();
function addToCart(p,u,q,mods){q=q||1;mods=mods||[];const key=p?p.id+'|'+(u.id||'')+(mods.length?'|'+mods.map(m=>m.id).join('+'):''):'custom|'+uid();
 const ex=cart.find(c=>c.key===key);if(ex)ex.qty+=q;else cart.push({key,pid:p?p.id:null,uid:u.id||'',name:p?p.name:u.label,label:[p&&unitsOf(p).length>1?u.label:''].concat(mods.map(m=>m.name)).filter(Boolean).join(', '),em:p?p.emoji:'➕',price:u.price+sum(mods,m=>m.price),cost:p?Math.round((p.cost||0)*(u.qty||1)):0,base:u.qty||1,qty:q});
 if(p&&p.vg&&!ex)cart[cart.length-1].g=p.vgn;
 saveCart();
 if(p&&p.track){const need=sum(cart.filter(c=>c.pid===p.id),c=>c.qty*c.base);if(need>(p.stock||0)){const left=fq(Math.max(0,p.stock||0));toast(tt('Heads up: stock shows only '+left+' left of '+p.name,'Paalala: '+left+' na lang ang stock ng '+p.name))}}
 renderCartBar();if(tab==='sell')bumpTile(p);}
function bumpTile(p){const g=$('#sellGrid');const t=g&&p&&(p.vg&&g.querySelector('[data-vg="'+CSS.escape(p.vg)+'"]')||g.querySelector('[data-item="'+p.id+'"]'));if(!t){if(g&&p)renderSellGrid();return}let q=t.querySelector('.qn');if(!q){q=document.createElement('span');q.className='qn';t.prepend(q)}
 q.textContent=fq(t.dataset.vg?sum(cart.filter(c=>{const x=P(c.pid);return x&&x.vg===p.vg}),c=>c.qty):sum(cart.filter(c=>c.pid===p.id),c=>c.qty))}
const cartTotal=()=>sum(cart,c=>c.price*c.qty);

/* ========== Navigation ========== */
let toolsOpen=false,payMore=false;
let sellSort='az';try{if(localStorage.getItem('tinda-sellsort')==='top')sellSort='top'}catch(e){}
let tab='sell',sellCat='',sellQ='',itemsFilter='all',itemsCat='',repByItem=false,repPeriod='today',creditQ='',repFrom=dayKey(Date.now()-6*864e5),repTo=dayKey(Date.now());
function go(t){tab=t;renderAll();window.scrollTo(0,0)}
function renderAll(){
 $('#bizName').textContent=st.settings.name||'Tinda';
 $('#langBtn').textContent=lang==='tl'?'EN':'TL';$('#langBtn').title=tt('Tagalog','English');
 const names={sell:tt('Sell','Benta'),credit:tt('Credit','Listahan'),items:tt('Items','Paninda'),report:tt('Report','Ulat'),more:tt('More','Iba pa')};
 const allow={sell:can('sell'),credit:can('credit'),items:true,report:can('report'),more:true};if(!allow[tab])tab=allow.sell?'sell':'more';
 document.querySelectorAll('#tabs button').forEach(b=>{b.hidden=!allow[b.dataset.tab];b.querySelector('span').textContent=names[b.dataset.tab];if(b.dataset.tab===tab)b.setAttribute('aria-current','page');else b.removeAttribute('aria-current')});
 $('#tabs').style.gridTemplateColumns='repeat('+Object.values(allow).filter(Boolean).length+',1fr)';
 const u=me();$('#userBtn').hidden=!u;if(u)$('#userBtn').textContent=(st.timecards.some(c=>c.sid===u.id&&!c.out)?'⏱ ':'👤 ')+u.name.split(' ')[0];
 ({sell:renderSell,credit:renderCredit,items:renderItems,report:renderReport,more:renderMore})[tab]();
 renderCartBar();
}
/* the shared home-screen invite (shared/install-card.js): after the first sale, and never on the Sell tab, where it would move the items under the seller's finger */
let ICARD=null;
function installCard(){if(!window.DunongInstall)return;
 if(!ICARD)ICARD=DunongInstall({box:$('#icard'),app:'Tinda',icon:'/tinda/tinda-icon-192.png',key:'tinda',lang:()=>lang,when:()=>st.sales.length>0&&tab!=='sell',
  why:{tl:'Mas mabilis buksan kapag may bumibili, at gumagana kahit walang internet.',en:'Faster to open when a customer is waiting, and it works without internet.'},
  iosNote:{tl:'May records ka na rito? Mag-backup muna. Hiwalay ang records ng naka-install na app sa iPhone, kaya i-restore mo roon ang backup.',en:'Already have records here? Back up first. On iPhone the installed app keeps its own records, so restore the backup there.'},
  inAppNote:{tl:'May records ka na rito? Mag-backup muna. Hindi kusang lilipat ang mga ito sa ibang browser.',en:'Already have records here? Back up first. They do not move to another browser by themselves.'}});
 else ICARD.draw()}
function renderCartBar(){installCard();const show=tab==='sell'&&cart.length>0;$('#cartbar').hidden=!show;if(show){const n=sum(cart,c=>c.qty);$('#cartBtn').innerHTML='<span>🧺 '+fq(n)+' '+tt(n===1?'item':'items','item')+'</span><span>'+peso(cartTotal())+' · '+tt('Pay','Bayaran')+' ›</span>'}}

/* ========== SELL ========== */
/* ---------- keeping records safe: status line, reminder pop-up, moving to a new phone (text in /shared/asenso-safe.js) ---------- */
const AS=window.AsensoSafe||null;
/* A backup made in Puhunan holds Tinda's records too; it counts as Tinda's backup. */
const bkLast=()=>Math.max(st.settings.lastBackup||0,AS?AS.lastShared('tinda'):0);
const bkHas=()=>st.products.some(p=>!p.hide)||st.sales.length>0||st.customers.length>0;
function bkChanges(){const l=bkLast();let n=0;['sales','credit','expenses','refunds'].forEach(k=>{const a=st[k];for(let i=a.length-1;i>=0&&a[i].t>l;i--)n++});return n}
/* pop-up choices are kept per phone, outside the synced records */
function bkPrefs(){try{const o=JSON.parse(localStorage.getItem('tinda-bkpop')||'{}');return o&&typeof o==='object'?o:{}}catch(e){return{}}}
function bkSetPrefs(o){try{localStorage.setItem('tinda-bkpop',JSON.stringify(Object.assign(bkPrefs(),o)))}catch(e){}}
function backupBanner(utang){if(!AS||!can('staff')||!bkHas())return'';const l=bkLast();
 return'<div class="bkst '+AS.level(l,3)+'"><span>'+esc(AS.statusText(l,3))+(utang?' '+esc(tt('Your credit list is only on this phone too.','Nasa phone na ito lang din ang listahan ng utang.')):'')+'</span><button class="btn sm" data-act="backup">💾 Backup</button><button class="lnk" data-act="bkWhy">'+esc(AS.L.why())+'</button></div>'}
/* kind: 'first' (first notice), 'due' (backup is old) or 'info' (opened by the person) */
function bkPopSheet(kind){if(!AS)return;const now=Date.now(),pr=bkPrefs();bkSetPrefs({seen:pr.seen||now,snz:now+864e5});
 const o={app:'tinda',kind:kind||'info',last:bkLast(),utang:st.credit.length>0,other:!!AS.readPuhunan()};
 openSheet('<div class="sh-h"><h2>'+esc(AS.popupTitle(o))+'</h2><button class="x" data-act="close">✕</button></div>'+AS.popupHTML(o)
  +'<label class="as-stop"><input type="checkbox" id="bpStop"'+(pr.stop?' checked':'')+'> <span>'+esc(AS.L.stop())+'</span></label>'
  +'<button class="btn full" id="bpB">'+esc(AS.L.backupNow())+'</button><button class="btn sec full" id="bpM" style="margin-top:8px">'+esc(AS.L.move())+'</button><button class="btn sec full" id="bpL" style="margin-top:8px">'+esc(AS.L.later())+'</button>',
  el=>{el.querySelector('#bpStop').onchange=e=>bkSetPrefs({stop:e.target.checked});el.querySelector('#bpB').onclick=()=>{closeSheet();doBackup()};el.querySelector('#bpM').onclick=()=>moveSheet();el.querySelector('#bpL').onclick=()=>closeSheet();setTimeout(()=>{try{el.querySelector('#bpB').focus({preventScroll:true})}catch(e){}},30)})}
function moveSheet(){if(!AS)return;openSheet('<div class="sh-h"><h2>'+esc(AS.L.moveTitle())+'</h2><button class="x" data-act="close">✕</button></div>'+AS.moveHTML('tinda')
  +(can('staff')?'<button class="btn full" data-act="backup">'+esc(AS.L.backupNow())+'</button><button class="btn sec full" data-act="restore" style="margin-top:8px">📂 '+tt('Restore from backup','I-restore mula sa backup')+'</button>':''))}
/* shown at start and when coming back to the app; never over a panel, a dialog, the lock screen or an unfinished sale */
function bkCheck(){if(!AS||!st.settings.setup||!can('staff')||$('#app').hidden||!$('#lock').hidden||!$('#sheet').hidden||!$('#dlg').hidden||cart.length)return;
 const pr=bkPrefs();const k=AS.due({has:bkHas(),last:bkLast(),changes:bkChanges(),days:3,min:3,snooze:+pr.snz||0,stop:!!pr.stop,seen:+pr.seen||0});if(k)bkPopSheet(k)}
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')setTimeout(bkCheck,500)});
window.addEventListener('storage',e=>{if(e.key==='asenso-bk'&&st.settings.setup&&!$('#app').hidden&&(tab==='sell'||tab==='credit'||tab==='more'))renderAll()});
function renderSell(){
 const v=$('#view');const prods=st.products.filter(p=>!p.hide&&!p.ing);
 if(!prods.length){v.innerHTML=iosBanner()+backupBanner()+'<div class="empty"><div class="em">'+(TYPES[st.settings.type]||TYPES.sari).em+'</div><h2>'+tt('Add your first items','Ilagay ang unang paninda')+'</h2><p>'+(isCar()?tt('Add your ulam, rice and drinks with their prices. Then tap them here to sell.','Ilagay ang mga ulam, kanin at inumin kasama ang presyo. Pindutin dito para magbenta.'):tt('Add what you sell with its price. Then tap items here to sell fast.','Ilagay ang paninda at presyo nito. Pindutin dito para mabilis magbenta.'))+'</p>'+(can('items')?'<button class="btn" data-act="newItem">+ '+tt('Add item','Magdagdag ng item')+'</button>':'<p>'+tt('Ask the owner or manager to add items.','Pakiusap sa may-ari o manager na maglagay ng paninda.')+'</p>')+'<p style="margin-top:14px"><button class="btn sec" data-act="custom">➕ '+tt('Sell a custom amount','Magbenta ng kahit anong halaga')+'</button></p></div>';return}
 const cats=catList().filter(c=>prods.some(p=>catEq(p.cat,c)));
 const hasBc='BarcodeDetector' in window;
 v.innerHTML=iosBanner()+backupBanner()+'<div class="row" style="margin-bottom:8px"><input type="search" id="sellQ" class="grow" placeholder="'+tt('Search or scan barcode','Hanapin o i-scan ang barcode')+'" value="'+esc(sellQ)+'" enterkeyhint="search" autocomplete="off">'+(hasBc?'<button class="btn sec" data-act="scanSell" aria-label="Scan" style="padding:0 14px">📷</button>':'')+'<button class="btn sec" data-act="tickets" aria-label="Open tickets" style="padding:0 12px">🧾'+(st.tickets.length?' '+st.tickets.length:'')+'</button></div>'
 +(TK(curTicket)?'<div class="banner" style="background:var(--tint);color:var(--ink)">🧾 <span><b>'+esc(TK(curTicket).name)+'</b> · '+tt('open ticket','open ticket')+'</span><button class="btn sm" data-act="ticketSave">'+tt('Save','I-save')+'</button></div>':'')
 +'<div class="chips" id="sellChips"><button class="chip" data-cat="" aria-pressed="'+(sellCat==='')+'">'+tt('All','Lahat')+'</button>'+(isCar()?'<button class="chip" data-cat="__menu" aria-pressed="'+(sellCat==='__menu')+'">🍲 '+tt('Today\'s menu','Menu ngayon')+'</button>':'')+cats.map(c=>'<button class="chip" data-cat="'+esc(c)+'" aria-pressed="'+(sellCat===c)+'">'+esc(c)+'</button>').join('')+'<button class="chip" data-act="sellSort" id="sellSort">'+(sellSort==='top'?'🔥 '+tt('Order: best sellers','Ayos: pinakamabenta'):'🔤 '+tt('Order: A–Z','Ayos: A–Z'))+'</button></div><div class="grid" id="sellGrid"></div>';
 renderSellGrid();
 const q=$('#sellQ');q.addEventListener('input',()=>{sellQ=q.value;renderSellGrid()});
 q.addEventListener('keydown',e=>{if(e.key==='Enter'){const code=q.value.trim();const p=code&&st.products.find(x=>x.barcode&&x.barcode===code&&!x.hide&&!x.ing);if(p){addToCart(p,unitsOf(p)[0]);q.value='';sellQ='';renderSellGrid();toast('✓ '+p.name)}else{const list=sellEntries();if(list.length===1){tapEntry(list[0]);q.value='';sellQ='';renderSellGrid()}}}});
}
function filteredSell(){const q=sellQ.trim().toLowerCase();return st.products.filter(p=>!p.hide&&!p.ing&&(sellCat===''||(sellCat==='__menu'?p.menu:catEq(p.cat,sellCat)))&&(!q||p.name.toLowerCase().includes(q)||(p.barcode||'')===q)).sort(nameCmp)}
/* items to show in Sell, with the variants of one item together as one tile */
function sellEntries(){const out=[],by={};
 filteredSell().forEach(p=>{if(p.vg){if(by[p.vg]){by[p.vg].ps.push(p);return}by[p.vg]={vg:p.vg,ps:[p]};out.push(by[p.vg])}else out.push({ps:[p]})});
 out.forEach(e=>{e.sold=sum(e.ps,p=>p.sold||0);e.name=e.ps.length>1?gName(e.ps[0]):e.ps[0].name});
 return out.sort((a,b)=>(sellSort==='top'?b.sold-a.sold:0)||byName(a.name,b.name))}
function tapEntry(e){if(e.ps.length>1)varPickSheet(e.vg);else tapItem(e.ps[0])}
function renderSellGrid(){const g=$('#sellGrid');if(!g)return;const list=sellEntries();
 const inCart=pid=>sum(cart.filter(c=>c.pid===pid),c=>c.qty);
 const MAXT=120,more=list.length-MAXT;
 g.innerHTML=list.slice(0,MAXT).map(e=>{if(e.ps.length>1){const ps=e.ps,f=ps[0];const n=sum(ps,x=>inCart(x.id));const out=ps.every(x=>x.track&&(x.stock||0)<=0);const lo=Math.min(...ps.map(x=>x.price));
   return'<button class="tile'+(out?' out':'')+'" data-vg="'+esc(e.vg)+'">'+(n?'<span class="qn">'+fq(n)+'</span>':'')+(out?'<span class="st out">'+tt('Out','Ubos')+'</span>':'<span class="st">'+ps.length+' '+tt('kinds','klase')+'</span>')+'<span class="em">'+EM(f.emoji)+'</span><span class="nm">'+esc(e.name)+'</span><span class="pr">'+peso(lo)+'+</span></button>'}
  const p=e.ps[0];const n=inCart(p.id);const us=unitsOf(p);const out=p.track&&(p.stock||0)<=0;
  return'<button class="tile'+(out?' out':'')+'" data-item="'+p.id+'">'+(n?'<span class="qn">'+fq(n)+'</span>':'')+stockBadge(p)+'<span class="em">'+EM(p.emoji)+'</span><span class="nm">'+esc(p.name)+'</span><span class="pr">'+peso(p.price)+(us.length>1||modsOf(p).length?'+':'')+'</span></button>'}).join('')
 +(more>0?'<div class="tile add" style="grid-column:1/-1;min-height:0;padding:12px">'+tt('+'+more+' more items. Search or pick a category to see them.','+'+more+' pang item. Mag-search o pumili ng kategorya para makita.')+'</div>':'')
 +'<button class="tile add" data-act="custom"><span class="em">➕</span><span class="nm">'+tt('Custom amount','Ibang halaga')+'</span></button>'
 +'<button class="tile add" data-act="newItem"><span class="em">＋</span><span class="nm">'+tt('New item','Bagong item')+'</span></button>';
 if(!can('items'))g.querySelectorAll('[data-act=newItem]').forEach(b=>b.remove());
}
function tapItem(p){const us=unitsOf(p);if(modsOf(p).length){modPickSheet(p);return}if(us.length===1){addToCart(p,us[0]);return}
 openSheet('<div class="sh-h"><h2>'+EM(p.emoji,'')+' '+esc(p.name)+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+tt('Which one?','Alin dito?')+'</p><div class="list">'+us.map((u,i)=>'<button class="li" data-unit="'+i+'"><span class="mid"><b>'+esc(u.label)+'</b>'+(p.track?'<small>'+tt('uses','bawas')+' '+fq(u.qty)+' '+esc(p.base||'pc')+'</small>':'')+'</span><span class="amt">'+peso(u.price)+'</span></button>').join('')+'</div>',
 el=>el.querySelectorAll('[data-unit]').forEach(b=>b.onclick=()=>{addToCart(p,us[+b.dataset.unit]);closeSheet()}))}
/* choose which variant to sell */
function varPickSheet(vg){const ps=st.products.filter(p=>p.vg===vg&&!p.hide&&!p.ing).sort((a,b)=>(a.t||0)-(b.t||0));if(!ps.length){closeSheet();return}const f=ps[0];
 openSheet('<div class="sh-h"><h2>'+EM(f.emoji,'')+' '+esc(gName(f))+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+tt('Which one?','Alin dito?')+'</p><div class="list">'+ps.map(p=>{const n=sum(cart.filter(c=>c.pid===p.id),c=>c.qty);const out=p.track&&(p.stock||0)<=0;
  return'<button class="li" data-vpick="'+p.id+'"><span class="mid"><b>'+esc(p.vn||p.name)+(n?' <span class="soft">×'+fq(n)+'</span>':'')+'</b>'+(p.track?'<small class="'+(out||(p.stock||0)<=(p.low||0)?'red':'')+'">'+(out?tt('Out of stock','Ubos na'):tt('stock ','stock ')+fq(p.stock||0)+' '+esc(p.base||'pc'))+'</small>':'')+'</span><span class="amt">'+peso(p.price)+(unitsOf(p).length>1||modsOf(p).length?'+':'')+'</span></button>'}).join('')+'</div>',
 el=>el.querySelectorAll('[data-vpick]').forEach(b=>b.onclick=()=>{const p=P(b.dataset.vpick);if(!p)return;const simple=unitsOf(p).length===1&&!modsOf(p).length;tapItem(p);if(simple)closeSheet()}))}
function customSheet(){openSheet('<div class="sh-h"><h2>➕ '+tt('Custom amount','Ibang halaga')+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+tt('For anything not in your list, like a service or a one-time item.','Para sa hindi nakalista, gaya ng serbisyo o minsanang item.')+'</p><label class="f"><span>'+tt('Amount','Halaga')+'</span><input type="number" inputmode="decimal" id="cAmt" min="0" step="0.01"></label><label class="f"><span>'+tt('What is it? (optional)','Ano ito? (optional)')+'</span><input type="text" id="cName" maxlength="60"></label><button class="btn full" id="cAdd">'+tt('Add to sale','Idagdag sa benta')+'</button>',
 el=>{const a=el.querySelector('#cAmt');focusSoon(a);el.querySelector('#cAdd').onclick=()=>{const c=toC(a.value);if(c<=0){a.focus();return}addToCart(null,{label:el.querySelector('#cName').value.trim()||tt('Other item','Iba pang item'),price:c,qty:1});closeSheet()}})}

/* ----- Checkout ----- */
function checkoutSheet(){if(!cart.length)return;
 if(staffOn()&&!openShift()){shiftOpenSheet(checkoutSheet);return}
 if(!can('discount'))order.disc='';
 if(isCar()&&!order.otype)order.otype='dine';
 const sub=cartTotal(),disc=toC(order.disc),fee=toC(order.fee);let total=Math.max(0,sub-disc+fee);
 const ptsBal=order.cid&&loyaltyOn()?Math.max(0,points(order.cid)):0;const pu=Math.min(toC(order.pts),ptsBal,total);total-=pu;
 const needCust=order.pay==='utang'||(order.pay==='split'&&(order.m1==='utang'||order.m2==='utang'));const a1=toC(order.a1);const tk=TK(curTicket);
 const recv=toC(order.recv);const custOpts=st.customers.slice().sort(nameCmp).map(c=>'<option value="'+c.id+'"'+(order.cid===c.id?' selected':'')+'>'+esc(c.name)+(balance(c.id)>0?' ('+peso(balance(c.id))+')':'')+'</option>').join('');
 const quick=[...new Set([total,Math.ceil(total/2000)*2000,Math.ceil(total/5000)*5000,Math.ceil(total/10000)*10000,Math.ceil(total/20000)*20000,Math.ceil(total/50000)*50000,100000])].filter(x=>x>=total&&x>0).sort((a,b)=>a-b).slice(0,5);
 const h='<div class="sh-h"><h2>🧺 '+(tk?esc(tk.name):tt('Checkout','Bayaran'))+'</h2><button class="x" data-act="close">✕</button></div>'
 +cart.map((c,i)=>'<div class="cl"><span style="font-size:22px">'+EM(c.em)+'</span><div class="mid"><b>'+esc(c.name)+(c.label?' · '+esc(c.label):'')+'</b><small>'+peso(c.price)+' × '+fq(c.qty)+' = <b>'+peso(c.price*c.qty)+'</b></small></div><div class="qty"><button data-q="'+i+'" data-d="-1" aria-label="minus">−</button><input type="number" inputmode="decimal" value="'+c.qty+'" data-qi="'+i+'" aria-label="qty"><button data-q="'+i+'" data-d="1" aria-label="plus">+</button></div></div>').join('')
 +(isCar()?'<div class="seg" style="margin-top:12px">'+[['dine',tt('Dine-in','Dine-in')],['take',tt('Take-out','Take-out')]].map(o=>'<button data-ot="'+o[0]+'" aria-pressed="'+(order.otype===o[0])+'">'+o[1]+'</button>').join('')+'</div>':'')
 +'<details style="margin:10px 0"'+(order.disc||order.fee||order.note?' open':'')+'><summary class="soft" style="cursor:pointer">'+(can('discount')?tt('Discount, delivery fee, note','Discount, delivery fee, note'):tt('Delivery fee, note','Delivery fee, note'))+'</summary><div class="row">'+(can('discount')?'<label class="f grow"><span>Discount</span><input type="number" inputmode="decimal" id="oDisc" value="'+esc(order.disc)+'"></label>':'')+'<label class="f grow"><span>'+tt('Delivery/shipping fee','Delivery/shipping fee')+'</span><input type="number" inputmode="decimal" id="oFee" value="'+esc(order.fee)+'"></label></div><label class="f"><span>'+tt('Note (e.g. address, table no.)','Note (hal. address, table no.)')+'</span><input type="text" id="oNote" value="'+esc(order.note)+'" maxlength="120"></label></details>'
 +(disc||fee||pu?'<div class="tot soft"><span>Subtotal</span><span>'+peso(sub)+'</span></div>':'')+(disc?'<div class="tot soft"><span>Discount</span><span>−'+peso(disc)+'</span></div>':'')+(pu?'<div class="tot soft"><span>⭐ Points</span><span>−'+peso(pu)+'</span></div>':'')+(fee?'<div class="tot soft"><span>Delivery</span><span>'+peso(fee)+'</span></div>':'')
 +'<div class="tot main"><span>Total</span><span>'+peso(total)+'</span></div>'
 +'<div class="pm">'+PAY_SEL.filter(k=>payMore||PAY_MAIN.includes(k)||order.pay===k).map(k=>'<button data-pay="'+k+'" aria-pressed="'+(order.pay===k)+'">'+payName(k)+'</button>').join('')+(payMore?'':'<button data-act="payMore" aria-expanded="false">⋯ '+tt('More ways','Iba pang paraan')+'</button>')+'</div>'
 +(order.pay==='cash'?'<label class="f"><span>'+tt('Cash received','Tinanggap na pera')+'</span><input type="number" inputmode="decimal" id="oRecv" value="'+esc(order.recv)+'" placeholder="'+inC(total)+'"></label><div class="quick">'+quick.map(q=>'<button data-recv="'+q+'">'+(q===total?tt('Exact','Eksakto'):peso(q))+'</button>').join('')+'</div>'+(order.recv!==''?'<div class="change'+(recv<total?' neg':'')+'"><span>'+(recv<total?tt('Short','Kulang'):tt('Change','Sukli'))+'</span><span>'+peso(Math.abs(recv-total))+'</span></div>':''):'')
 +(order.pay==='split'?'<div class="row"><label class="f grow"><span>'+tt('First payment','Unang bayad')+'</span><select id="oM1">'+SPLIT_M.map(k=>'<option value="'+k+'"'+(order.m1===k?' selected':'')+'>'+payName(k)+'</option>').join('')+'</select></label><label class="f grow"><span>'+tt('Amount','Halaga')+'</span><input type="number" inputmode="decimal" id="oA1" value="'+esc(order.a1)+'"></label></div><div class="row"><label class="f grow"><span>'+tt('Second payment','Ikalawang bayad')+'</span><select id="oM2">'+SPLIT_M.map(k=>'<option value="'+k+'"'+(order.m2===k?' selected':'')+'>'+payName(k)+'</option>').join('')+'</select></label><label class="f grow"><span>'+tt('Remaining','Natitira')+'</span><input type="text" readonly value="'+(a1>0&&a1<total?inC(total-a1):'')+'"></label></div>':'')
 +(needCust||isOnline()||order.cid||loyaltyOn()?'<label class="f"><span>'+tt('Customer','Customer / Suki')+(needCust?' *':' (optional)')+'</span><div class="row"><select id="oCust" class="grow"><option value="">'+tt('— choose —','— pumili —')+'</option>'+custOpts+'</select><button class="btn sec" data-act="newCustInline" style="padding:0 14px">+ '+tt('New','Bago')+'</button></div></label>':'')
 +(order.cid&&loyaltyOn()?'<p class="hint">⭐ '+tt('Points: ','Points: ')+'<b>'+fpts(points(order.cid))+'</b>'+(st.settings.loyalty.pct?' · '+tt('earns ','kikita ng ')+fpts(Math.floor(total*st.settings.loyalty.pct/100))+tt(' on this sale',' sa bentang ito'):'')+'</p>'+(ptsBal>0?'<label class="f"><span>'+tt('Use points as payment (₱)','Gamitin ang points pambayad (₱)')+'</span><div class="row"><input type="number" inputmode="decimal" id="oPts" class="grow" value="'+esc(order.pts)+'"><button class="btn sec" id="oPtsAll" style="padding:0 14px">'+tt('Use all','Lahat')+'</button></div></label>':''):'')
 +(order.pay==='utang'?'<label class="f"><span>'+tt('Down payment in cash (optional)','Paunang bayad na cash (optional)')+'</span><input type="number" inputmode="decimal" id="oDown" value="'+esc(order.down)+'"></label><p class="hint">'+tt('Credit to record: ','Ililista bilang utang: ')+'<b>'+peso(Math.max(0,total-toC(order.down)))+'</b></p>':'')
 +'<div class="row wrap" style="margin-top:12px"><button class="btn sec grow" data-act="ticketSave">🧾 '+(tk?tt('Save ticket (pay later)','I-save ang ticket (mamaya ang bayad)'):tt('Save as open ticket','I-save bilang open ticket'))+'</button>'+(tk&&sum(cart,c=>c.qty)>1?'<button class="btn sec" data-act="ticketSplit">✂️ '+tt('Split','Hatiin')+'</button>':'')+'</div>'
 +'<div class="row" style="margin-top:8px"><button class="btn red" data-act="clearCart">'+tt('Clear','I-clear')+'</button><button class="btn grow" id="oDone">✓ '+tt('Complete sale','Tapos na ang benta')+'</button></div>';
 openSheet(h,el=>{
  el.querySelectorAll('[data-q]').forEach(b=>b.onclick=()=>{const c=cart[+b.dataset.q];c.qty=Math.round((c.qty+(+b.dataset.d))*100)/100;if(c.qty<=0)cart.splice(+b.dataset.q,1);saveCart();if(!cart.length){closeSheet();renderAll()}else checkoutSheet()});
  el.querySelectorAll('[data-qi]').forEach(b=>b.onchange=()=>{const c=cart[+b.dataset.qi];const q=num(b.value);if(q<=0)cart.splice(+b.dataset.qi,1);else c.qty=q;saveCart();if(!cart.length){closeSheet();renderAll()}else checkoutSheet()});
  el.querySelectorAll('[data-pay]').forEach(b=>b.onclick=()=>{order.pay=b.dataset.pay;checkoutSheet()});
  el.querySelectorAll('[data-ot]').forEach(b=>b.onclick=()=>{order.otype=b.dataset.ot;checkoutSheet()});
  el.querySelectorAll('[data-recv]').forEach(b=>b.onclick=()=>{order.recv=inC(+b.dataset.recv);checkoutSheet()});
  const bind=(id,k)=>{const i=el.querySelector(id);if(i)i.onchange=()=>{order[k]=i.value;checkoutSheet()}};
  bind('#oDisc','disc');bind('#oFee','fee');bind('#oDown','down');bind('#oRecv','recv');bind('#oPts','pts');bind('#oA1','a1');bind('#oM1','m1');bind('#oM2','m2');
  const pa=el.querySelector('#oPtsAll');if(pa)pa.onclick=()=>{order.pts=inC(Math.min(ptsBal,total+pu));checkoutSheet()};
  const n=el.querySelector('#oNote');if(n)n.oninput=()=>order.note=n.value;
  const r=el.querySelector('#oRecv');if(r)r.oninput=()=>{order.recv=r.value;const ch=el.querySelector('.change');const rv=toC(r.value);if(ch&&r.value!==''){ch.className='change'+(rv<total?' neg':'');ch.innerHTML='<span>'+(rv<total?tt('Short','Kulang'):tt('Change','Sukli'))+'</span><span>'+peso(Math.abs(rv-total))+'</span>'}};
  const cs=el.querySelector('#oCust');if(cs)cs.onchange=()=>{order.cid=cs.value;order.pts='';checkoutSheet()};
  el.querySelector('#oDone').onclick=()=>completeSale(total,sub,disc,fee,pu);
 });
}
async function completeSale(...a){if(completeSale.busy)return;completeSale.busy=true;try{await completeSale2(...a)}finally{completeSale.busy=false}}
async function completeSale2(total,sub,disc,fee,pu){
 const n=document.querySelector('#oNote');if(n)order.note=n.value;
 const r=document.querySelector('#oRecv');if(r)order.recv=r.value;
 const split=order.pay==='split';const a1=toC(order.a1);
 if(split&&order.m1===order.m2){toast(tt('Choose two different ways to pay','Pumili ng dalawang magkaibang paraan ng bayad'));return}
 if(split&&(a1<=0||a1>=total)){toast(tt('Type the first amount (less than the total)','I-type ang unang halaga (mas mababa sa total)'));return}
 if((order.pay==='utang'||(split&&(order.m1==='utang'||order.m2==='utang')))&&!order.cid){toast(tt('Choose the customer for this credit','Piliin kung sino ang may utang'));return}
 if(order.pay==='cash'&&order.recv!==''&&toC(order.recv)<total){toast(tt('Cash received is less than the total','Kulang ang tinanggap na pera'));return}
 const cust=order.cid?C(order.cid):null;const down=order.pay==='utang'?Math.min(total,toC(order.down)):0;
 const sale={id:uid(),no:nextNo(),t:Date.now(),items:cart.map(c=>{const o={pid:c.pid,name:c.name,label:c.label,qty:c.qty,price:c.price,cost:c.cost,base:c.base};if(c.g)o.g=c.g;return o}),sub,disc,fee,total,pay:order.pay,dev:DEV,
  recv:order.pay==='cash'?(order.recv===''?total:toC(order.recv)):0,down,cid:cust?cust.id:'',cname:cust?cust.name:'',otype:isCar()?order.otype:'',note:order.note||''};
 sale.change=order.pay==='cash'?sale.recv-total:0;stamp(sale);
 if(split)sale.pays=[{m:order.m1,a:a1},{m:order.m2,a:total-a1}];
 if(cust&&loyaltyOn()){if(pu)sale.pu=pu;const pe=Math.floor(total*(st.settings.loyalty.pct||0)/100);if(pe)sale.pe=pe}
 const tkId=curTicket;if(TK(tkId))sale.tk=TK(tkId).name;
 sale.items.forEach((it,i)=>{const p=it.pid&&P(it.pid);if(p){p.sold=(p.sold||0)+it.qty;const mv=saleMoves(p,it.qty*it.base);if(mv.length){it.mv=mv;applyMoves(mv,-1)}}});
 st.sales.push(sale);await DB.put('sales',sale);await saveKV('products',true);
 const owe=paidBy(sale).utang||0;
 if(owe>0){const e=stamp({id:uid(),t:sale.t,cid:sale.cid,type:'utang',amt:owe,saleId:sale.id,note:sale.items.map(i=>i.name).slice(0,3).join(', ')});st.credit.push(e);await DB.put('credit',e)}
 if(tkId){setTicket('');if(TK(tkId)){st.tickets=st.tickets.filter(x=>x.id!==tkId);await DB.del('tickets',tkId)}}
 cart=[];saveCart();order=newOrder(order.otype);
 renderAll();sheetReset();receiptSheet(sale,true);
}
/* A sale keeps its own stock moves (item.mv = [[productId, qty], ...]) instead of writing history rows,
   so each sale is one record to sync. Counted items move their own stock; uncounted items with a recipe move their ingredients. */
function saleMoves(p,q){if(p.track)return[[p.id,q]];return recipeOf(p).filter(r=>P(r.pid).track).map(r=>[r.pid,r2(q*r.qty)])}
function applyMoves(mv,dir){mv.forEach(([id,q])=>{const x=P(id);if(x&&x.track)x.stock=r2((x.stock||0)+dir*q)})}
function nextNo(){let n=0;try{n=+localStorage.getItem('tinda-rno')||0}catch(e){}if(!n)n=st.sales.filter(x=>!x.dev||x.dev===DEV).length;n++;try{localStorage.setItem('tinda-rno',n)}catch(e){}return(st.settings.sync?DEV.slice(-2).toUpperCase()+'-':'')+String(n).padStart(6,'0')}
function receiptText(s){const S=st.settings;const L=[];L.push(S.name||'Tinda');if(S.address)L.push(S.address);if(S.phone)L.push(S.phone);L.push(fdate(s.t,true));if(s.no)L.push(tt('Receipt no. ','Resibo blg. ')+s.no);if(s.cname)L.push(tt('Customer: ','Customer: ')+s.cname);if(s.otype)L.push(s.otype==='dine'?'Dine-in':'Take-out');if(s.tk)L.push(s.tk);L.push('------------------------');
 s.items.forEach(i=>{L.push(fq(i.qty)+' x '+i.name+(i.label?' ('+i.label+')':''));L.push('    '+peso(i.price*i.qty))});
 L.push('------------------------');if(s.disc)L.push('Discount: −'+peso(s.disc));if(s.fee)L.push('Delivery: '+peso(s.fee));if(s.pu)L.push('Points: −'+peso(s.pu));L.push('TOTAL: '+peso(s.total));
 if(s.pays)s.pays.forEach(p=>L.push(payName(p.m)+': '+peso(p.a)));else if(s.pay==='cash'){L.push('Cash: '+peso(s.recv));L.push(tt('Change: ','Sukli: ')+peso(s.change))}else if(s.pay==='utang'){if(s.down)L.push(tt('Paid: ','Bayad: ')+peso(s.down));L.push(tt('On credit: ','Utang: ')+peso(s.total-s.down))}else L.push(tt('Paid via ','Bayad sa ')+payName(s.pay));
 if(s.pe)L.push('⭐ '+tt('Points earned: ','Points na nakuha: ')+fpts(s.pe)+' · '+tt('balance ','balanse ')+fpts(points(s.cid)));
 refundsOf(s.id).forEach(r=>{L.push('↩ REFUND '+fdate(r.t)+': −'+peso(r.amt)+' ('+(r.method==='utang'?tt('deducted from utang','ibinawas sa utang'):payName(r.method))+')');r.items.forEach(i=>L.push('    '+fq(i.qty)+' x '+i.name+(i.label?' ('+i.label+')':'')))});
 if(s.byName)L.push(tt('Cashier: ','Cashier: ')+s.byName);if(s.note)L.push('Note: '+s.note);if(s.void)L.push('*** VOID ***');L.push('');L.push(S.footer||tt('Thank you!','Salamat po!'));L.push(tt('This is not an official receipt.','Hindi ito opisyal na resibo.'));return L.join('\n')}
function receiptSheet(s,fresh){const txt=receiptText(s);
 openSheet('<div class="sh-h"><h2>'+(fresh?'✅ '+tt('Sale saved','Na-save ang benta'):'🧾 '+tt('Receipt','Resibo'))+'</h2><button class="x" data-act="close">✕</button></div>'
 +(fresh&&s.pay==='cash'&&s.change>0?'<div class="change"><span>'+tt('Change','Sukli')+'</span><span>'+peso(s.change)+'</span></div>':'')
 +'<div class="receipt" id="printArea">'+esc(txt)+'</div><div class="row wrap" style="margin-top:12px"><button class="btn sec" id="rShare">↗ '+tt('Share','I-share')+'</button><button class="btn sec" id="rPrint">🖨 '+tt('Print','I-print')+'</button>'+(!fresh&&!s.void&&can('void')?'<button class="btn sec" id="rRef">↩ '+tt('Refund','I-refund')+'</button>'+(refundsOf(s.id).length?'':'<button class="btn red" id="rVoid">'+tt('Void sale','I-void')+'</button>'):'')+'</div><button class="btn full" data-act="close" style="margin-top:8px">'+(fresh?tt('Next customer','Susunod na customer'):tt('Close','Isara'))+'</button>',
 el=>{el.querySelector('#rShare').onclick=()=>shareText(txt);el.querySelector('#rPrint').onclick=()=>window.print();const v=el.querySelector('#rVoid');if(v)v.onclick=()=>voidSale(s);const rf=el.querySelector('#rRef');if(rf)rf.onclick=()=>refundSheet(s)})}
async function voidSale(s){if(!await ask(tt('Void this sale? Stock will be returned and any credit from it removed.','I-void ang benta na ito? Ibabalik ang stock at tatanggalin ang utang mula rito.')))return;
 s.void=true;const u=me();if(u){s.voidBy=u.id;s.voidByName=u.name}s.voidT=Date.now();
 for(const i of s.items){const p=i.pid&&P(i.pid);if(p)p.sold=Math.max(0,(p.sold||0)-i.qty);if(i.mv)applyMoves(i.mv,1);else if(p&&p.track)p.stock=r2((p.stock||0)+i.qty*i.base)}
 for(const e of st.credit.filter(e=>e.saleId===s.id)){await DB.del('credit',e.id)}st.credit=st.credit.filter(e=>e.saleId!==s.id);
 await DB.put('sales',s);await saveKV('products',true);closeSheet();renderAll();toast(tt('Sale voided','Na-void ang benta'))}
async function shareText(txt){try{if(navigator.share){await navigator.share({text:txt});return}}catch(e){if(e&&e.name==='AbortError')return}
 try{await navigator.clipboard.writeText(txt);toast(tt('Copied. Paste it in Messenger or SMS.','Na-copy. I-paste sa Messenger o SMS.'))}catch(e){tell(tt('Copy this:','I-copy ito:'),txt)}}

/* ========== CREDIT (Listahan) ========== */
function renderCredit(){const v=$('#view');const q=creditQ.toLowerCase();
 const list=st.customers.map(c=>({c,b:balance(c.id),last:Math.max(0,...st.credit.filter(e=>e.cid===c.id).map(e=>e.t))})).filter(x=>!q||x.c.name.toLowerCase().includes(q)).sort((a,b)=>b.b-a.b||a.c.name.localeCompare(b.c.name));
 const owing=list.filter(x=>x.b>0).length;
 v.innerHTML='<h2>📒 '+tt('Credit list','Listahan ng utang')+'</h2>'+backupBanner(true)+'<div class="stats"><div class="stat hl"><small>'+tt('Total owed to you','Kabuuang utang sa iyo')+'</small><b class="red">'+peso(totalCredit())+'</b></div><div class="stat"><small>'+tt('Customers with balance','Suki na may balanse')+'</small><b>'+owing+'</b></div></div>'
 +'<div class="row" style="margin-bottom:10px"><input type="search" id="crQ" class="grow" placeholder="'+tt('Search name','Hanapin ang pangalan')+'" value="'+esc(creditQ)+'"><button class="btn" data-act="newCust">+ '+tt('Customer','Suki')+'</button></div>'
 +(list.length?'<div class="list">'+list.map(x=>'<button class="li" data-cust="'+x.c.id+'"><span class="em">👤</span><span class="mid"><b>'+esc(x.c.name)+'</b><small>'+(x.last?tt('Last: ','Huling galaw: ')+fdate(x.last):tt('No records yet','Wala pang record'))+(x.c.limit?' · limit '+peso(x.c.limit):'')+'</small></span><span class="amt '+(x.b>0?'red':'green')+'">'+(x.b>0?peso(x.b):tt('Paid','Bayad na'))+(x.c.limit&&x.b>x.c.limit?'<small>⚠ '+tt('over limit','lampas sa limit')+'</small>':'')+'</span></button>').join('')+'</div>'
  :'<div class="empty"><div class="em">📒</div><p>'+tt('No customers yet. Add a regular customer (suki) to start a credit list, or choose "Credit (utang)" when you checkout.','Wala pang suki. Magdagdag ng suki para magsimula ng listahan, o piliin ang "Utang" sa pagbayad.')+'</p></div>')
 +'<p class="hint">💡 '+tt('Tip: set a credit limit for each customer so utang does not grow too big.','Tip: lagyan ng limit ang bawat suki para hindi lumaki nang sobra ang utang.')+' <a class="green" href="'+tt('/guides/en/managing-customer-credit-utang/','/guides/paano-maglista-ng-utang/')+'">'+tt('Read the guide','Basahin ang gabay')+'</a></p>';
 const i=$('#crQ');i.oninput=()=>{creditQ=i.value;const pos=i.selectionStart;renderCredit();const n=$('#crQ');n.focus();n.setSelectionRange(pos,pos)};
}
function custForm(c,after){c=c||{};openSheet('<div class="sh-h"><h2>👤 '+(c.id?tt('Edit customer','I-edit ang suki'):tt('New customer','Bagong suki'))+'</h2><button class="x" data-act="close">✕</button></div><label class="f"><span>'+tt('Name','Pangalan')+'</span><input type="text" id="cuN" value="'+esc(c.name)+'" maxlength="50"></label><label class="f"><span>'+tt('Mobile number (optional)','Mobile number (optional)')+'</span><input type="tel" id="cuP" value="'+esc(c.phone)+'" maxlength="20" placeholder="09xx xxx xxxx"></label><label class="f"><span>'+tt('Credit limit (optional)','Limit ng utang (optional)')+'</span><input type="number" inputmode="decimal" id="cuL" value="'+inC(c.limit)+'"></label><label class="f"><span>'+tt('Note (optional)','Note (optional)')+'</span><input type="text" id="cuO" value="'+esc(c.note)+'" maxlength="100" placeholder="'+tt('e.g. pays every 15th','hal. nagbabayad tuwing a-15')+'"></label><div class="row">'+(c.id&&balance(c.id)===0&&can('stock')?'<button class="btn red" id="cuDel">'+tt('Delete','Burahin')+'</button>':'')+'<button class="btn grow" id="cuS">'+tt('Save','I-save')+'</button></div>',
 el=>{const n=el.querySelector('#cuN');focusSoon(n);el.querySelector('#cuS').onclick=async()=>{const name=n.value.trim();if(!name){n.focus();return}
  const isNew=!c.id;const o=isNew?{id:uid(),t:Date.now()}:C(c.id);o.name=name;o.phone=el.querySelector('#cuP').value.trim();o.limit=toC(el.querySelector('#cuL').value);o.note=el.querySelector('#cuO').value.trim();if(isNew)st.customers.push(o);await saveKV('customers');closeSheet();if(after)after(o);else{renderAll();if(!isNew)custSheet(o.id)}};
  const d=el.querySelector('#cuDel');if(d)d.onclick=async()=>{if(!await ask(tt('Delete this customer?','Burahin ang suki na ito?')))return;for(const e of st.credit.filter(e=>e.cid===c.id))await DB.del('credit',e.id);st.credit=st.credit.filter(e=>e.cid!==c.id);st.customers=st.customers.filter(x=>x.id!==c.id);await saveKV('customers');closeSheet();renderAll()}})}
function custSheet(id){const c=C(id);if(!c)return;const b=balance(id);const ents=st.credit.filter(e=>e.cid===id).sort((a,b)=>b.t-a.t);
 openSheet('<div class="sh-h"><h2>👤 '+esc(c.name)+'</h2><button class="x" data-act="close">✕</button></div>'
 +'<div class="stat hl" style="margin-bottom:10px"><small>'+tt('Balance','Balanse')+'</small><b class="'+(b>0?'red':'green')+'" style="font-size:28px">'+peso(b)+'</b>'+(c.limit?'<small>Limit: '+peso(c.limit)+'</small>':'')+(loyaltyOn()?'<small>⭐ '+fpts(points(id))+' points</small>':'')+(st.sales.some(s=>s.cid===id&&!s.void)?'<small>🛍 '+st.sales.filter(s=>s.cid===id&&!s.void).length+' '+tt('purchases','bili')+' · '+peso(sum(st.sales.filter(s=>s.cid===id&&!s.void),s=>s.total))+'</small>':'')+(c.phone?'<small>📱 '+esc(c.phone)+'</small>':'')+(c.note?'<small>📝 '+esc(c.note)+'</small>':'')+'</div>'
 +'<div class="row wrap" style="margin-bottom:12px"><button class="btn grow" id="cPay">💵 '+tt('Record payment','Magbayad')+'</button><button class="btn sec grow" id="cAddU">+ '+tt('Add credit','Dagdag utang')+'</button></div>'
 +'<div class="row wrap" style="margin-bottom:12px">'+(b>0?'<button class="btn ghost sm" id="cRem">💬 '+tt('Send reminder','Ipaalala')+'</button>':'')+'<button class="btn ghost sm" id="cStmt">🧾 '+tt('Statement','Statement')+'</button><button class="btn ghost sm" id="cEdit">✏️ '+tt('Edit','I-edit')+'</button></div>'
 +'<h3>'+tt('History','Kasaysayan')+'</h3>'+(ents.length?'<div class="list">'+ents.map(e=>'<div class="li"><span class="em">'+(e.type==='utang'?'📕':'💵')+'</span><span class="mid"><b>'+(e.type==='utang'?tt('Credit','Utang'):tt('Payment','Bayad')+(e.method&&e.method!=='cash'?' · '+payName(e.method):''))+'</b><small>'+fdate(e.t,true)+(e.note?' · '+esc(e.note):'')+'</small></span><span class="amt '+(e.type==='utang'?'red':'green')+'">'+(e.type==='utang'?'+':'−')+peso(e.amt)+'</span>'+(!e.saleId&&can('stock')?'<button class="x" data-delent="'+e.id+'" aria-label="delete" style="width:40px;height:40px;font-size:15px">✕</button>':'')+'</div>').join('')+'</div>':'<p class="soft">'+tt('No records yet.','Wala pang record.')+'</p>'),
 el=>{el.querySelector('#cPay').onclick=()=>entryForm(c,'bayad');el.querySelector('#cAddU').onclick=()=>entryForm(c,'utang');el.querySelector('#cEdit').onclick=()=>custForm(c);
  const r=el.querySelector('#cRem');if(r)r.onclick=()=>remindSheet(c);
  el.querySelector('#cStmt').onclick=()=>shareText(statementText(c));
  el.querySelectorAll('[data-delent]').forEach(x=>x.onclick=async()=>{if(!await ask(tt('Delete this entry?','Burahin ang entry na ito?')))return;await DB.del('credit',x.dataset.delent);st.credit=st.credit.filter(e=>e.id!==x.dataset.delent);custSheet(id);renderAll()})})}
function statementText(c){const ents=st.credit.filter(e=>e.cid===c.id).sort((a,b)=>a.t-b.t);let run=0;const L=[(st.settings.name||'Tinda'),tt('Statement for ','Statement para kay ')+c.name,fdate(Date.now()),'------------------------'];
 ents.forEach(e=>{run+=e.type==='utang'?e.amt:-e.amt;L.push(fdate(e.t)+'  '+(e.type==='utang'?tt('Credit','Utang')+' +':tt('Paid','Bayad')+' −')+peso(e.amt)+(e.note?' ('+e.note+')':''))});
 L.push('------------------------');L.push(tt('Balance: ','Balanse: ')+peso(run));return L.join('\n')}
function remindSheet(c){const b=balance(c.id);const S=st.settings.name||'';
 const msg=tt('Hi '+c.name+'! A friendly reminder from '+S+': your balance is '+peso(b)+' as of '+fdate(Date.now())+'. Thank you and God bless!','Hi '+c.name+'! Paalala lang po mula sa '+S+': ang balanse ninyo ay '+peso(b)+' as of '+fdate(Date.now())+'. Maraming salamat po!');
 openSheet('<div class="sh-h"><h2>💬 '+tt('Reminder','Paalala')+'</h2><button class="x" data-act="close">✕</button></div><label class="f"><span>'+tt('Message (you can edit it)','Mensahe (puwedeng baguhin)')+'</span><textarea id="rmT" rows="5">'+esc(msg)+'</textarea></label><div class="row wrap">'+(c.phone?'<a class="btn" id="rmS" href="#">📱 SMS</a>':'')+'<button class="btn sec" id="rmH">↗ '+tt('Share','I-share')+'</button></div><p class="hint">'+tt('Be kind and private: send it to the person only, never post it publicly.','Maging magalang at pribado: ipadala sa tao lang, huwag i-post sa publiko.')+'</p>',
 el=>{const tx=el.querySelector('#rmT');const s=el.querySelector('#rmS');if(s)s.onclick=e=>{e.preventDefault();location.href='sms:'+c.phone.replace(/[^0-9+]/g,'')+'?body='+encodeURIComponent(tx.value)};el.querySelector('#rmH').onclick=()=>shareText(tx.value)})}
function entryForm(c,type){const b=balance(c.id);
 openSheet('<div class="sh-h"><h2>'+(type==='bayad'?'💵 '+tt('Payment from ','Bayad ni ')+esc(c.name):'📕 '+tt('Add credit for ','Dagdag utang ni ')+esc(c.name))+'</h2><button class="x" data-act="close">✕</button></div>'
 +(type==='bayad'?'<p class="hint">'+tt('Balance: ','Balanse: ')+'<b>'+peso(b)+'</b></p>':'')+'<label class="f"><span>'+tt('Amount','Halaga')+'</span><input type="number" inputmode="decimal" id="enA"></label>'
 +(type==='bayad'?'<div class="quick">'+(b>0?'<button data-full="1">'+tt('Full','Buo')+' '+peso(b)+'</button>':'')+'</div><div class="pm">'+['cash','gcash','maya','bank'].map(k=>'<button data-m="'+k+'" aria-pressed="'+(k==='cash')+'">'+payName(k)+'</button>').join('')+'</div>':'')
 +'<label class="f"><span>'+tt('Note (optional)','Note (optional)')+'</span><input type="text" id="enN" maxlength="80" placeholder="'+(type==='utang'?tt('e.g. 1 kilo rice, sardines','hal. 1 kilo bigas, sardinas'):'')+'"></label><button class="btn full" id="enS">'+tt('Save','I-save')+'</button>',
 el=>{const a=el.querySelector('#enA');focusSoon(a);let m='cash';
  el.querySelectorAll('[data-m]').forEach(x=>x.onclick=()=>{m=x.dataset.m;el.querySelectorAll('[data-m]').forEach(y=>y.setAttribute('aria-pressed',y===x))});
  const f=el.querySelector('[data-full]');if(f)f.onclick=()=>a.value=inC(b);
  el.querySelector('#enS').onclick=async()=>{const amt=toC(a.value);if(amt<=0){a.focus();return}
   if(type==='utang'&&c.limit&&b+amt>c.limit&&!await ask(tt('This goes over the credit limit of ','Lalampas ito sa limit na ')+peso(c.limit)+'. '+tt('Continue?','Ituloy?')))return;
   const e=stamp({id:uid(),t:Date.now(),cid:c.id,type,amt,note:el.querySelector('#enN').value.trim()});if(type==='bayad')e.method=m;st.credit.push(e);await DB.put('credit',e);toast('✓ '+tt('Saved','Na-save'));custSheet(c.id);renderAll()}})}

/* ========== ITEMS (Paninda) ========== */
function renderItems(){const v=$('#view');const low=lowItems();const edit=can('items');
 let list=st.products.slice();if(itemsFilter==='low')list=low;else if(itemsFilter==='hidden')list=list.filter(p=>p.hide);else if(itemsFilter==='ing')list=list.filter(p=>p.ing&&!p.hide);else list=list.filter(p=>!p.hide);
 const base=list,cats=catList().filter(c=>base.some(p=>catEq(p.cat,c))),noCat=base.some(p=>!String(p.cat||'').trim());
 if(itemsCat&&!(itemsCat==='__none'?noCat:cats.some(c=>catEq(c,itemsCat))))itemsCat='';
 if(itemsCat)list=list.filter(p=>itemsCat==='__none'?!String(p.cat||'').trim():catEq(p.cat,itemsCat));
 /* A to Z by item name; the variants of one item stay together, in the order they were added */
 list.sort((a,b)=>byName(gName(a),gName(b))||String(a.vg||'').localeCompare(String(b.vg||''))||(a.vg&&a.vg===b.vg?(a.t||0)-(b.t||0):nameCmp(a,b)));
 const stockVal=sum(st.products.filter(p=>p.track&&!p.hide&&p.cost&&p.stock>0),p=>p.cost*p.stock);
 const tools=[['count','🔢',tt('Stock count','Bilang ng stock'),'count'],['adjust','✂️',tt('Adjust stock','I-adjust ang stock'),'stock'],['invhist','📜',tt('Stock history','Kasaysayan ng stock'),'stock'],['valuation','💎',tt('Stock value','Halaga ng stock'),'report'],['orders','📝',tt('Purchase orders','Order sa supplier'),'orders'],['suppliers','🚚',tt('Suppliers','Supplier'),'suppliers'],['labels','🏷',tt('Barcode labels','Barcode label'),'labels'],['mods','🧩','Add-ons','items']].concat(pzFeed()?[['pzlink','🔗',tt('Link with Puhunan','Ikabit sa Puhunan'),'items']]:[]).filter(x=>can(x[3]));
 v.innerHTML='<div class="row" style="margin-bottom:10px"><h2 class="grow" style="margin:0">📦 '+tt('Items & stock','Paninda at stock')+'</h2>'+(edit?'<button class="btn" data-act="newItem">+ '+tt('Item','Item')+'</button>':'')+'</div>'
 +(st.products.length&&can('report')?'<div class="stats"><div class="stat"><small>'+tt('Items','Bilang ng item')+'</small><b>'+st.products.filter(p=>!p.hide).length+'</b></div><button class="stat" data-act="valuation" style="text-align:left;font:inherit;color:inherit"><small>'+tt('Stock value (at cost)','Halaga ng stock (puhunan)')+' ›</small><b>'+peso(stockVal)+'</b></button></div>':'')
 +(st.products.length&&tools.length?'<button class="btn sec full" data-act="toolsT" aria-expanded="'+toolsOpen+'" style="margin-bottom:10px">🧰 '+tt('Stock tools','Mga tool sa stock')+' ('+tools.length+') '+(toolsOpen?'▴':'▾')+'</button>'+(toolsOpen?'<div class="tools">'+tools.map(x=>'<button data-act="'+x[0]+'"><b>'+x[1]+'</b>'+x[2]+'</button>').join('')+'</div>':''):'')
 +'<div class="chips"><button class="chip" data-if="all" aria-pressed="'+(itemsFilter==='all')+'">'+tt('All','Lahat')+'</button><button class="chip" data-if="low" aria-pressed="'+(itemsFilter==='low')+'">⚠ '+tt('Low / out','Paubos / ubos')+' ('+low.length+')</button>'+(isCar()&&edit?'<button class="chip" data-if="menu" aria-pressed="'+(itemsFilter==='menu')+'">🍲 '+tt('Set today\'s menu','I-set ang menu ngayon')+'</button>':'')+(st.products.some(p=>p.ing)?'<button class="chip" data-if="ing" aria-pressed="'+(itemsFilter==='ing')+'">🧂 '+tt('Ingredients','Sangkap')+'</button>':'')+(edit?'<button class="chip" data-if="hidden" aria-pressed="'+(itemsFilter==='hidden')+'">'+tt('Hidden','Nakatago')+'</button>':'')+'</div>'
 +(itemsFilter!=='menu'&&(cats.length||edit)&&st.products.length?'<div class="chips" id="itemCats" role="group" aria-label="'+tt('Categories','Kategorya')+'"><button class="chip" data-icat="" aria-pressed="'+(itemsCat==='')+'">'+tt('All categories','Lahat ng kategorya')+'</button>'+cats.map(c=>'<button class="chip" data-icat="'+esc(c)+'" aria-pressed="'+catEq(itemsCat,c)+'">'+esc(c)+'</button>').join('')+(noCat?'<button class="chip" data-icat="__none" aria-pressed="'+(itemsCat==='__none')+'">'+tt('No category','Walang kategorya')+'</button>':'')+(edit?'<button class="chip" data-act="cats">⚙️ '+tt('Edit categories','Ayusin ang kategorya')+'</button>':'')+'</div>':'')
 +(itemsFilter==='menu'?menuEditor(list.filter(p=>!p.ing)):(list.length?'<div class="list">'+list.map((p,ix)=>{const us=unitsOf(p);const rc=recipeOf(p).length;const head=p.vg&&!(ix&&list[ix-1].vg===p.vg);
  let h='';if(head){const g=sibs(p).filter(x=>!x.hide||itemsFilter==='hidden');const lo=Math.min(...g.map(x=>x.price)),hi=Math.max(...g.map(x=>x.price));
   h='<'+(edit?'button':'div')+' class="li vh"'+(edit?' data-vgrp="'+p.id+'"':'')+'><span class="em">'+EM(p.emoji)+'</span><span class="mid"><b>'+esc(gName(p))+'</b><small>'+esc([p.cat,g.length+' '+tt(g.length===1?'variant':'variants','variant')].filter(Boolean).join(' · '))+'</small></span><span class="amt">'+(p.ing?'':peso(lo)+(hi>lo?'–'+peso(hi):''))+(edit?'<small>'+tt('variants','variants')+' ›</small>':'')+'</span></'+(edit?'button':'div')+'>'}
  return h+'<button class="li'+(p.vg?' sub':'')+'" data-edit="'+p.id+'"><span class="em">'+(p.vg?'':EM(p.emoji))+'</span><span class="mid"><b>'+esc(p.vg?p.vn||p.name:p.name)+(p.menu&&isCar()?' 🍲':'')+(p.ing?' 🧂':'')+(p.pz?' 🔗':'')+'</b><small>'+esc([p.vg?'':p.cat,p.cost&&can('report')?tt('cost ','puhunan ')+peso(p.cost):'',p.cost&&p.price&&can('report')?tt('margin ','tubo ')+Math.round((p.price-p.cost)/p.price*100)+'%':'',us.length>1?us.length+' '+tt('prices','presyo'):'',rc?rc+' '+tt('ingredients','sangkap'):''].filter(Boolean).join(' · '))+'</small></span><span class="amt">'+(p.ing?'':peso(p.price))+(p.track?'<small class="'+((p.stock||0)<=(p.low||0)?'red':'')+'">'+tt('stock ','stock ')+fq(p.stock||0)+' '+esc(p.base||'pc')+'</small>':'')+'</span></button>'}).join('')+'</div>'
  :'<div class="empty"><div class="em">📦</div><p>'+(itemsFilter==='low'?tt('Nothing is running low. 👍','Walang paubos. 👍'):tt('No items here yet.','Wala pang item dito.'))+'</p></div>'))
 +(low.length&&itemsFilter==='low'?'<div class="row wrap"><button class="btn sec grow" id="shopList">🛍 '+tt('Share restock list','I-share ang listahan ng bibilhin')+'</button>'+(can('orders')?'<button class="btn grow" data-act="orders">📝 '+tt('Make purchase order','Gumawa ng order')+'</button>':'')+'</div>':'');
 const sl=$('#shopList');if(sl)sl.onclick=()=>shareText(restockListText(low));
 if(itemsFilter==='menu')bindMenuEditor();
}
function restockListText(low){const by={};low.forEach(p=>{const s=p.sup&&SUP(p.sup);const k=s?s.name+(s.phone?' ('+s.phone+')':''):tt('No supplier','Walang supplier');(by[k]=by[k]||[]).push(p)});
 return tt('Restock list','Bibilhin')+' – '+(st.settings.name||'')+'\n'+Object.entries(by).map(([k,ps])=>(Object.keys(by).length>1?'\n🚚 '+k+'\n':'')+ps.map(p=>'☐ '+p.name+' ('+tt('left: ','natitira: ')+fq(p.stock||0)+' '+(p.base||'pc')+')').join('\n')).join('\n')}
function menuEditor(list){return'<p class="hint" style="margin:0 0 8px">'+tt('Check what you cooked today and how many servings. Servings go down as you sell. Items with a recipe use "Cook" so their ingredients are deducted.','I-check ang niluto ngayon at ilang servings. Bababa ito habang nagbebenta. Ang may recipe ay gamitan ng "Magluto" para mabawas ang sangkap.')+'</p><div class="list">'+list.map(p=>'<div class="li"><input type="checkbox" data-mn="'+p.id+'" '+(p.menu?'checked':'')+' style="width:24px;height:24px;accent-color:var(--g)" aria-label="'+esc(p.name)+'"><span class="em">'+EM(p.emoji,'🍲')+'</span><span class="mid"><b>'+esc(p.name)+'</b><small>'+peso(p.price)+'</small></span><input type="number" inputmode="numeric" data-sv="'+p.id+'" value="'+(p.track?fq(p.stock||0).replace(/,/g,''):'')+'" placeholder="'+tt('servings','servings')+'" style="width:96px;min-height:40px"></div>').join('')+'</div><button class="btn full" id="mnSave">✓ '+tt('Save today\'s menu','I-save ang menu ngayon')+'</button><p class="hint">'+tt('Leave servings blank if you do not want to count them.','Iwanang blangko ang servings kung ayaw bilangin.')+'</p>'}
function bindMenuEditor(){$('#mnSave').onclick=async()=>{for(const c of document.querySelectorAll('[data-mn]')){const p=P(c.dataset.mn);p.menu=c.checked;const s=document.querySelector('[data-sv="'+p.id+'"]').value;if(s!==''){p.track=true;await moveStock(p,num(s)-(p.stock||0),'menu')}else{p.track=false}}await saveKV('products');sellCat='__menu';toast('✓ '+tt('Menu saved','Na-save ang menu'));go('sell')}}
function itemInfo(p){openSheet('<div class="sh-h"><h2>'+EM(p.emoji,'')+' '+esc(p.name)+'</h2><button class="x" data-act="close">✕</button></div><div class="list">'+unitsOf(p).map(u=>'<div class="li"><span class="mid"><b>'+esc(u.label)+'</b></span><span class="amt">'+peso(u.price)+'</span></div>').join('')+'</div>'+(p.track?'<p>'+tt('In stock: ','Stock: ')+'<b>'+fq(p.stock||0)+' '+esc(p.base||'pc')+'</b></p>':'')+(p.barcode?'<p class="hint">Barcode: '+esc(p.barcode)+'</p>':''))}
function itemForm(p){if(p&&!can('items')){itemInfo(p);return}const isNew=!p;p=p?JSON.parse(JSON.stringify(p)):{emoji:'🛒',cat:'',base:isCar()?'serving':'pc',price:0,cost:0,units:[],track:!isCar(),stock:0,low:isCar()?3:5,menu:isCar(),recipe:[]};p.recipe=p.recipe||[];
 const cats=catList();const isV=!isNew&&!!p.vg;const vs=isV?sibs(P(p.id)).sort((a,b)=>(a.t||0)-(b.t||0)):[];
 const ingOpts=sel=>'<option value="">'+tt('— choose —','— pumili —')+'</option>'+st.products.filter(x=>x.id!==p.id&&x.track&&!x.hide).sort(nameCmp).map(x=>'<option value="'+x.id+'"'+(x.id===sel?' selected':'')+'>'+esc(x.name)+' ('+esc(x.base||'pc')+')</option>').join('');
 const recRow=(r,i)=>'<div class="unit rec" data-rr="'+i+'"><label><small>'+tt('Ingredient','Sangkap')+'</small><select data-rf="pid">'+ingOpts(r.pid)+'</select></label><label><small>'+tt('Amount used','Gamit')+'</small><input type="number" inputmode="decimal" data-rf="qty" value="'+(r.qty||'')+'"></label><button type="button" class="x" data-rrx="'+i+'" aria-label="remove">✕</button></div>';
 const unitRow=(u,i)=>'<div class="unit" data-ur="'+i+'"><label><small>'+tt('Name (e.g. pack of 10)','Pangalan (hal. 1 pack)')+'</small><input type="text" data-uf="label" value="'+esc(u.label)+'" maxlength="30"></label><label><small>'+tt('Price','Presyo')+'</small><input type="number" inputmode="decimal" data-uf="price" value="'+inC(u.price)+'"></label><label><small>'+tt('Contains','Laman')+' ('+esc(p.base||'pc')+')</small><input type="number" inputmode="decimal" data-uf="qty" value="'+(u.qty||'')+'"></label><button type="button" class="x" data-urx="'+i+'" aria-label="remove">✕</button></div>';
 const pzf=pzFeed(),pzx=!isNew&&p.pz?pzOf(pzf,p.pz.id):null;let pzOff=false;
 const supOpts='<option value="">'+tt('— none —','— wala —')+'</option>'+st.suppliers.filter(s=>!s.del).map(s=>'<option value="'+s.id+'"'+(p.sup===s.id?' selected':'')+'>'+esc(s.name)+'</option>').join('');
 openSheet('<div class="sh-h"><h2>'+(isNew?'+ '+tt('New item','Bagong item'):'✏️ '+tt('Edit item','I-edit ang item'))+'</h2><button class="x" data-act="close">✕</button></div>'
 +(!isNew&&p.track?'<div class="row wrap" style="margin-bottom:6px"><button type="button" class="btn sec sm" id="itR">📥 Restock</button><button type="button" class="btn sec sm" id="itA">✂️ '+tt('Adjust','I-adjust')+'</button>'+(recipeOf(p).length?'<button type="button" class="btn sec sm" id="itCook">🍳 '+tt('Cook / make','Magluto / gumawa')+'</button>':'')+'<button type="button" class="btn sec sm" id="itHist">📜 '+tt('History','Kasaysayan')+'</button></div>':'')
 +(isV?'<label class="f"><span>'+tt('Item name (shared by its variants)','Pangalan ng item (pare-pareho sa variants)')+'</span><input type="text" id="itN" value="'+esc(p.vgn)+'" maxlength="50"></label>'
  +'<label class="f"><span>'+tt('Variant (e.g. Ube, Large, Red)','Variant (hal. Ube, Large, Pula)')+'</span><input type="text" id="itV" value="'+esc(p.vn)+'" maxlength="30"></label>'
  +'<div class="chips" role="group" aria-label="'+tt('Variants','Variants')+'">'+vs.map(x=>'<button type="button" class="chip" data-vsib="'+x.id+'" aria-pressed="'+(x.id===p.id)+'">'+esc(x.vn||x.name)+'</button>').join('')+'<button type="button" class="chip" id="itVA">🎨 '+tt('Edit variants','Ayusin ang variants')+'</button></div>'
 :'<label class="f"><span>'+tt('Name','Pangalan')+'</span><input type="text" id="itN" value="'+esc(p.name)+'" maxlength="50" placeholder="'+(isCar()?'Adobong manok':'Kape 3-in-1')+'"></label>')
 +'<div class="emojis" id="itE">'+EMOJIS.map(e=>'<button type="button" aria-pressed="'+(p.emoji===e)+'">'+e+'</button>').join('')+'</div>'
 +'<label class="chk"><input type="checkbox" id="itIng" '+(p.ing?'checked':'')+'> 🧂 '+tt('Ingredient or supply only (not sold, hidden from Sell)','Sangkap o supply lang (hindi ibinebenta, hindi lalabas sa Benta)')+'</label>'
 +'<label class="f"><span>'+tt('Category','Kategorya')+(isV?' <small>('+tt('same for all variants','pare-pareho sa lahat ng variant')+')</small>':'')+'</span><select id="itC"><option value="">'+tt('— no category —','— walang kategorya —')+'</option>'+cats.map(c=>'<option value="'+esc(c)+'"'+(catEq(c,p.cat)?' selected':'')+'>'+esc(c)+'</option>').join('')+'<option value="__new">＋ '+tt('New category…','Bagong kategorya…')+'</option></select></label>'
 +(isV?'':'<div id="itVW"><button type="button" class="btn sec sm" id="itVA">🎨 '+tt('Add variants (flavor, color, size)','Magdagdag ng variants (flavor, kulay, laki)')+'</button><p class="hint">'+tt('For kinds with their own price and stock, like Halo-Halo in Ube and Choco.','Para sa mga klaseng may sariling presyo at stock, gaya ng Halo-Halo na Ube at Choco.')+'</p></div>')
 +'<div class="row"><label class="f grow" id="itPL"><span>'+tt('Selling price','Presyo')+'</span><input type="number" inputmode="decimal" id="itP" value="'+inC(p.price)+'"></label><label class="f grow"><span>'+tt('Cost (puhunan)','Puhunan')+'</span><input type="number" inputmode="decimal" id="itK" value="'+inC(p.cost)+'" placeholder="optional"></label></div>'
 +'<p class="hint" id="itMg"></p>'
 +(!isNew&&p.pz?'<div class="card" id="itZ" style="margin:0 0 10px"><b>🔗 '+tt('Linked to Puhunan','Naka-link sa Puhunan')+'</b><small class="soft" style="display:block">'+(pzx?esc(pzName(pzx))+' · '+tt('cost ','puhunan ')+peso(pzx.cost)+' · '+tt('price ','presyo ')+peso(pzx.price):tt('This product is not in Puhunan in this browser, so the cost and price stay as they are.','Wala ang produktong ito sa Puhunan sa browser na ito, kaya hindi nagbabago ang puhunan at presyo.'))+'</small>'
  +'<label class="chk"><input type="checkbox" id="itZC"'+(p.pz.c!==false?' checked':'')+'> '+tt('Take the cost from Puhunan','Kunin ang puhunan mula sa Puhunan')+'</label><label class="chk"><input type="checkbox" id="itZP"'+(p.pz.p!==false?' checked':'')+'> '+tt('Take the price from Puhunan','Kunin ang presyo mula sa Puhunan')+'</label><a href="#" id="itZX" class="red">'+tt('Remove the link','Alisin ang link')+'</a></div>'
  :!isNew&&!p.ing&&pzf&&pzf.items.length&&can('items')?'<p class="hint"><a href="#" id="itZL">🔗 '+tt('Link to a product in Puhunan','Ikabit sa produkto sa Puhunan')+'</a></p>':'')
 +'<label class="f"><span>'+tt('Sold per (unit name)','Benta per (unit)')+'</span><input type="text" id="itB" value="'+esc(p.base||'pc')+'" maxlength="20" placeholder="pc, sachet, kilo, serving, gram"></label>'
 +'<div id="itSz"><h3>'+tt('Other sizes / prices (tingi, pack, bundle)','Ibang laki / presyo (tingi, pakete, bundle)')+'</h3><p class="hint">'+tt('Example: base unit is 1 piece at ₱2. Add "1 pack" at ₱20 that contains 12 pieces. Selling one pack takes 12 pieces from stock.','Halimbawa: 1 piraso ay ₱2. Idagdag ang "1 pack" na ₱20 na may lamang 12 piraso. Kapag nabenta ang isang pack, 12 piraso ang mababawas sa stock.')+'</p><div id="itU">'+(p.units||[]).map(unitRow).join('')+'</div><button type="button" class="btn sec sm" id="itUA">+ '+tt('Add size/price','Magdagdag ng presyo')+'</button>'
 +'<h3>🍳 '+tt('Recipe / ingredients (optional)','Recipe / sangkap (optional)')+'</h3><p class="hint">'+tt('What 1 '+esc(p.base||'unit')+' uses. If you count this item\'s stock, ingredients are deducted when you tap "Cook / make". If not, they are deducted on every sale. Add ingredients first as items with "Ingredient only" checked.','Ano ang gamit sa 1 '+esc(p.base||'unit')+'. Kung binibilang ang stock nito, mababawas ang sangkap kapag pinindot ang "Magluto". Kung hindi, mababawas sa bawat benta. Ilagay muna ang mga sangkap bilang item na naka-check ang "Sangkap lang".')+'</p><div id="itRc">'+p.recipe.map(recRow).join('')+'</div><button type="button" class="btn sec sm" id="itRA">+ '+tt('Add ingredient','Magdagdag ng sangkap')+'</button><p class="hint" id="itRcC"></p></div>'
 +'<label class="chk"><input type="checkbox" id="itT" '+(p.track?'checked':'')+'> '+tt('Count stock for this item','Bilangin ang stock nito')+'</label>'
 +'<div id="itTS" '+(p.track?'':'hidden')+'><div class="row"><label class="f grow"><span>'+tt('In stock now','Stock ngayon')+'</span><input type="number" inputmode="decimal" id="itS" value="'+r2(p.stock||0)+'"'+(isNew?'':' readonly title="Use Restock, Adjust or Stock count"')+'></label><label class="f grow"><span>'+tt('Warn when at or below','Babala kapag umabot sa')+'</span><input type="number" inputmode="decimal" id="itL" value="'+(p.low||0)+'"></label></div>'
 +(!isNew?'<p class="hint">'+tt('To change stock, use Restock, Adjust or Stock count so every change is recorded.','Para baguhin ang stock, gamitin ang Restock, Adjust o Bilang ng stock para may record ang bawat pagbabago.')+'</p>':'')
 +(st.suppliers.some(s=>!s.del)?'<label class="f"><span>'+tt('Usual supplier','Karaniwang supplier')+'</span><select id="itSup">'+supOpts+'</select></label>':'')+'</div>'
 +(isCar()?'<label class="chk"><input type="checkbox" id="itM" '+(p.menu?'checked':'')+'> 🍲 '+tt('On today\'s menu','Kasama sa menu ngayon')+'</label>':'')
 +(st.mods.length?'<h3>🧩 Add-ons</h3>'+st.mods.map(m=>'<label class="chk"><input type="checkbox" data-ms="'+m.id+'" '+((p.mods||[]).includes(m.id)?'checked':'')+'> <span>'+esc(m.name)+' <small class="soft">('+esc(m.opts.map(o=>o.name).join(', '))+')</small></span></label>').join(''):'')
 +'<label class="f"><span>Barcode (optional)</span><div class="row"><input type="text" id="itBC" class="grow" value="'+esc(p.barcode)+'" inputmode="numeric" maxlength="40">'+('BarcodeDetector' in window?'<button type="button" class="btn sec" id="itBS" style="padding:0 14px">📷</button>':'')+'<button type="button" class="btn sec" id="itBG" style="padding:0 12px" title="'+tt('Make a barcode','Gumawa ng barcode')+'">🏷</button></div></label>'
 +'<div class="row" style="margin-top:14px">'+(!isNew?'<button class="btn red" id="itH">'+(p.hide?tt('Unhide','Ipakita'):tt('Hide','Itago'))+'</button>':'')+'<button class="btn grow" id="itSave">'+tt('Save','I-save')+'</button></div>'
 +(!isNew?'<p class="hint">'+tt('Hidden items keep their sales history but do not show in Sell.','Ang nakatagong item ay may sales history pa rin pero hindi lalabas sa Benta.')+' <a href="#" id="itDel" class="red">'+tt('Delete forever','Burahin nang tuluyan')+'</a></p>':'')
 +(isV?'<p class="hint"><a href="#" id="itVX">'+tt('Make this a separate item (not a variant)','Gawing hiwalay na item (hindi variant)')+'</a></p>':''),
 el=>{const g=s=>el.querySelector(s);if(isNew)focusSoon(g('#itN'));
  const ingT=()=>{const on=g('#itIng').checked;g('#itPL').hidden=on;g('#itSz').hidden=on;if(g('#itVW'))g('#itVW').hidden=on;if(on){g('#itT').checked=true;g('#itTS').hidden=false}};g('#itIng').onchange=ingT;ingT();
  const readRec=()=>[...el.querySelectorAll('[data-rr]')].map(r=>({pid:r.querySelector('[data-rf=pid]').value,qty:num(r.querySelector('[data-rf=qty]').value)}));
  const recC=()=>{const rc=readRec().filter(r=>r.pid&&r.qty>0&&P(r.pid));const c=Math.round(sum(rc,r=>(P(r.pid).cost||0)*r.qty));g('#itRcC').innerHTML=rc.length?tt('Ingredient cost per ','Gastos sa sangkap kada ')+esc(g('#itB').value||'unit')+': <b>'+peso(c)+'</b> <a href="#" class="green" id="itRcU">'+tt('Use as cost','Gawing puhunan')+'</a>':'';const u=g('#itRcU');if(u)u.onclick=e=>{e.preventDefault();g('#itK').value=inC(c);mg()}};
  const bindR=()=>{el.querySelectorAll('[data-rrx]').forEach(x=>x.onclick=()=>{p.recipe=readRec();p.recipe.splice(+x.dataset.rrx,1);g('#itRc').innerHTML=p.recipe.map(recRow).join('');bindR()});el.querySelectorAll('[data-rr] select,[data-rr] input').forEach(i=>i.onchange=recC);recC()};bindR();
  g('#itRA').onclick=()=>{if(!st.products.some(x=>x.id!==p.id&&x.track&&!x.hide)){toast(tt('First add your ingredients as items that count stock.','Ilagay muna ang mga sangkap bilang item na may bilang ng stock.'));return}p.recipe=readRec();p.recipe.push({pid:'',qty:0});g('#itRc').innerHTML=p.recipe.map(recRow).join('');bindR()};
  const mg=()=>{const pr=toC(g('#itP').value),co=toC(g('#itK').value);g('#itMg').textContent=pr&&co&&!g('#itIng').checked?tt('Profit per unit: ','Tubo kada isa: ')+peso(pr-co)+' ('+Math.round((pr-co)/pr*100)+'% '+tt('margin','margin')+', '+Math.round((pr-co)/co*100)+'% markup)':''};mg();g('#itP').oninput=mg;g('#itK').oninput=mg;
  /* linked to Puhunan: a followed value is shown from Puhunan and cannot be typed over */
  const zx=()=>{const c=g('#itZC'),z=g('#itZP');if(!c||pzOff)return;g('#itK').readOnly=c.checked&&!!pzx;g('#itP').readOnly=z.checked&&!!pzx;if(pzx){if(c.checked)g('#itK').value=inC(pzx.cost);if(z.checked)g('#itP').value=inC(pzx.price)}mg()};
  if(g('#itZC')){g('#itZC').onchange=zx;g('#itZP').onchange=zx;zx();g('#itZX').onclick=e=>{e.preventDefault();pzOff=true;g('#itK').readOnly=false;g('#itP').readOnly=false;g('#itZ').innerHTML='<small>'+tt('The link will be removed when you save. The cost and price stay as they are.','Aalisin ang link pagka-save. Mananatili ang puhunan at presyo.')+'</small>'}}
  const zl=g('#itZL');if(zl)zl.onclick=e=>{e.preventDefault();pzSheet()};
  const cs=g('#itC');let csPrev=cs.value;cs.onchange=async()=>{if(cs.value!=='__new'){csPrev=cs.value;return}
   const n=await askText(tt('Name of the new category','Pangalan ng bagong kategorya'),{input:{max:30}});const c=n&&n.trim()?await newCat(n):'';
   if(!c){cs.value=csPrev;return}if(![...cs.options].some(o=>o.value===c)){const o=document.createElement('option');o.value=c;o.textContent=c;cs.insertBefore(o,cs.lastElementChild)}cs.value=c;csPrev=c};
  el.querySelectorAll('[data-vsib]').forEach(b=>b.onclick=()=>{if(b.dataset.vsib!==p.id)itemForm(P(b.dataset.vsib))});
  const vx=g('#itVX');if(vx)vx.onclick=async e=>{e.preventDefault();if(!await ask(tt('Make this a separate item? Its name stays "','Gawing hiwalay na item? Mananatili ang pangalang "')+p.name+tt('" and its sales and stock stay with it.','" at kasama pa rin ang benta at stock nito.')))return;const o=P(p.id);delete o.vg;delete o.vgn;delete o.vn;await saveKV('products');closeSheet();renderAll();toast('✓ '+tt('Saved','Na-save'))};
  g('#itE').onclick=e=>{const b=e.target.closest('button');if(!b)return;p.emoji=b.textContent;g('#itE').querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b))};
  const readUnits=()=>[...el.querySelectorAll('[data-ur]')].map(r=>({id:r.dataset.uid||uid(),label:r.querySelector('[data-uf=label]').value.trim(),price:toC(r.querySelector('[data-uf=price]').value),qty:num(r.querySelector('[data-uf=qty]').value)||1}));
  const bindU=()=>{el.querySelectorAll('[data-urx]').forEach(x=>x.onclick=()=>{p.units=readUnits();p.units.splice(+x.dataset.urx,1);g('#itU').innerHTML=p.units.map(unitRow).join('');tagU();bindU()})};
  const tagU=()=>el.querySelectorAll('[data-ur]').forEach((r,i)=>{if(p.units[i]&&p.units[i].id)r.dataset.uid=p.units[i].id});
  tagU();bindU();
  g('#itUA').onclick=()=>{p.units=readUnits();p.units.push({id:uid(),label:'',price:0,qty:0});g('#itU').innerHTML=p.units.map(unitRow).join('');tagU();bindU();el.querySelector('[data-ur="'+(p.units.length-1)+'"] input').focus()};
  g('#itT').onchange=()=>g('#itTS').hidden=!g('#itT').checked;
  const bs=g('#itBS');if(bs)bs.onclick=()=>scanBarcode(code=>{g('#itBC').value=code});
  g('#itBG').onclick=async()=>{if(g('#itBC').value.trim()&&!await ask(tt('Replace the current barcode with a new store code?','Palitan ang barcode ng bagong code ng tindahan?')))return;g('#itBC').value=newStoreCode()};
  const btn=(id,f)=>{const b=g(id);if(b)b.onclick=()=>f(P(p.id))};btn('#itR',restockForm);btn('#itA',adjustForm);btn('#itCook',cookForm);btn('#itHist',x=>invHistSheet(x.id));
  const h=g('#itH');if(h)h.onclick=async()=>{const o=P(p.id);o.hide=!o.hide;await saveKV('products');closeSheet();renderAll()};
  const d=g('#itDel');if(d)d.onclick=async e=>{e.preventDefault();if(!await ask(tt('Delete this item forever? Past sales stay in your reports.','Burahin nang tuluyan? Mananatili ang dating benta sa ulat.')))return;st.products=st.products.filter(x=>x.id!==p.id);Sync.gone('products',p.id);cart=cart.filter(c=>c.pid!==p.id);saveCart();await saveKV('products');closeSheet();renderAll()};
  const save=async()=>{const name=g('#itN').value.trim();const ing=g('#itIng').checked;const price=ing?0:toC(g('#itP').value);if(!name){g('#itN').focus();return null}if(!ing&&price<=0){g('#itP').focus();toast(tt('Enter the selling price','Ilagay ang presyo'));return null}
   const vIn=g('#itV'),vn=vIn?vIn.value.trim():'';if(vIn&&!vn){vIn.focus();toast(tt('Type the variant name','I-type ang pangalan ng variant'));return null}
   if(vIn&&vs.some(x=>x.id!==p.id&&catEq(x.vn,vn))){vIn.focus();toast(tt('Another variant already has this name','May ibang variant na may ganitong pangalan'));return null}
   const bc=g('#itBC').value.trim();if(bc&&st.products.some(x=>x.barcode===bc&&x.id!==p.id)){toast(tt('Another item already has this barcode','May ibang item na may ganitong barcode'));return null}
   const recipe=readRec().filter(r=>r.pid&&r.qty>0);
   const o=isNew?{id:uid(),t:Date.now(),sold:0,stock:0}:P(p.id);const sup=g('#itSup');
   const cv=g('#itC').value==='__new'?'':g('#itC').value.trim();
   Object.assign(o,{name:vIn?vName(name,vn):name,emoji:p.emoji||'🛒',cat:cv,price,cost:toC(g('#itK').value),base:g('#itB').value.trim()||'pc',units:ing?[]:readUnits().filter(u=>u.label&&u.price>0),track:g('#itT').checked,low:num(g('#itL').value),barcode:bc,menu:g('#itM')?g('#itM').checked:false,ing,recipe,mods:[...el.querySelectorAll('[data-ms]:checked')].map(x=>x.dataset.ms),sup:sup?sup.value:(o.sup||'')});
   if(o.pz){if(pzOff)delete o.pz;else if(g('#itZC')){o.pz.c=g('#itZC').checked;o.pz.p=g('#itZP').checked;if(pzx)o.pz.at=Math.max(+o.pz.at||0,pzf.at)}}
   if(vIn){o.vgn=name;o.vn=vn;sibs(o).forEach(x=>{if(x===o)return;x.vgn=name;x.name=vName(name,x.vn||'');x.cat=o.cat;x.emoji=o.emoji})}
   if(isNew)st.products.push(o);
   if(isNew&&o.track&&num(g('#itS').value))await moveStock(o,num(g('#itS').value),'start');
   await saveKV('products');return o};
  g('#itSave').onclick=async()=>{if(await save()){closeSheet();renderAll();toast('✓ '+tt('Saved','Na-save'))}};
  const va=g('#itVA');if(va)va.onclick=async()=>{const o=await save();if(!o)return;renderAll();if(isNew)sheetReset();varSheet(o.id)};
 })}
/* ========== Variants sheet ==========
 One table for all variants of an item: each row is its own item record (see "Variants" above). Opened from the item
 form or from the item's row in Items. Older separate items (like "Halo-Halo Ube") can be brought in as variants. */
function varSheet(id){if(!can('items')){toast(tt('Only the owner or manager can change items.','May-ari o manager lang ang puwedeng magbago ng item.'));return}
 const p0=P(id);if(!p0||p0.ing){closeSheet();return}
 const grp=sibs(p0).slice().sort((a,b)=>(a.t||0)-(b.t||0));const tpl=grp[0];
 let gn=gName(p0);let em=tpl.emoji||'🛒';let rows=grp.map(x=>({id:x.id,vn:x.vn||'',price:inC(x.price),cost:inC(x.cost)}));
 const fol=(x,k)=>!!(x&&x.pz&&x.pz[k]!==false&&pzOf(pzFeed(),x.pz.id));
 const draw=focusLast=>{
  const inGrp=new Set(rows.map(r=>r.id).filter(Boolean));
  const cand=st.products.filter(x=>!x.vg&&!x.ing&&!x.hide&&!inGrp.has(x.id)).sort((a,b)=>(catEq(b.cat,tpl.cat)-catEq(a.cat,tpl.cat))||nameCmp(a,b));
  const row=(r,i)=>{const x=r.id?P(r.id):null;const old=!!x&&(x.id===p0.id||!!(x.vg&&x.vg===p0.vg));const fp=fol(x,'p'),fc=fol(x,'c');
   return'<div class="unit vr" data-vr="'+i+'"><label><small>'+tt('Variant','Variant')+'</small><input type="text" data-vf="vn" value="'+esc(r.vn)+'" maxlength="30" placeholder="'+(i?tt('e.g. Choco','hal. Choco'):tt('e.g. Ube','hal. Ube'))+'"></label>'
   +'<label><small>'+tt('Price','Presyo')+'</small><input type="number" inputmode="decimal" data-vf="price" value="'+esc(r.price)+'"'+(fp?' readonly title="Puhunan"':'')+'></label>'
   +'<label><small>'+tt('Cost','Puhunan')+'</small><input type="number" inputmode="decimal" data-vf="cost" value="'+esc(r.cost)+'" placeholder="optional"'+(fc?' readonly title="Puhunan"':'')+'></label>'
   +(old?'<button type="button" class="x" data-ve="'+i+'" aria-label="'+tt('More settings for ','Iba pang setting ng ')+esc(r.vn||x.name)+'">✏️</button>':'<button type="button" class="x" data-vx="'+i+'" aria-label="'+tt('Remove ','Alisin ang ')+esc(r.vn||tt('this row','hilerang ito'))+'">✕</button>')
   +(!r.id&&tpl.track?'<label class="vst"><small>'+tt('Stock now','Stock ngayon')+' ('+esc(tpl.base||'pc')+')</small><input type="number" inputmode="decimal" data-vf="stock" value="'+esc(r.stock||'')+'"></label>':'')
   +(x?'<small class="vnote">'+esc([old?'':tt('was: ','dati: ')+x.name,x.track?tt('stock ','stock ')+fq(x.stock||0):'',x.hide?tt('hidden','nakatago'):'',fp||fc?'🔗 Puhunan':''].filter(Boolean).join(' · '))+'</small>':'')+'</div>'};
  openSheet('<div class="sh-h"><h2>🎨 '+tt('Variants','Variants')+'</h2><button class="x" data-act="close">✕</button></div>'
  +'<p class="hint">'+tt('Each variant has its own price, cost and stock, and shows as one item in Sell. All variants share the picture you pick here. Category and add-ons are copied from the item.','May sariling presyo, puhunan at stock ang bawat variant, at isang item lang ang lalabas sa Benta. Iisa ang larawan ng lahat ng variant, at dito ito pinipili. Kinokopya ang kategorya at add-ons mula sa item.')+'</p>'
  +'<label class="f"><span>'+tt('Item name','Pangalan ng item')+'</span><input type="text" id="vsN" value="'+esc(gn)+'" maxlength="50"></label>'
  +'<div class="emojis" id="vsE" role="group" aria-label="'+tt('Picture of the item','Larawan ng item')+'">'+EMOJIS.map(e=>'<button type="button" aria-pressed="'+(em===e)+'">'+e+'</button>').join('')+'</div>'
  +'<div id="vsR">'+rows.map(row).join('')+'</div><button type="button" class="btn sec sm" id="vsA">+ '+tt('Add variant','Magdagdag ng variant')+'</button>'
  +(cand.length?'<label class="f"><span>'+tt('Or bring in an item you already have','O isama ang item na mayroon ka na')+'</span><select id="vsX"><option value="">'+tt('— choose —','— pumili —')+'</option>'+cand.map(x=>'<option value="'+x.id+'">'+esc(x.name)+'</option>').join('')+'</select></label><p class="hint">'+tt('It keeps its sales history, stock and barcode.','Kasama pa rin ang sales history, stock at barcode nito.')+'</p>':'')
  +'<button class="btn full" id="vsS" style="margin-top:14px">'+tt('Save variants','I-save ang variants')+'</button>'
  +'<p class="hint">'+tt('To hide or delete a variant, tap ✏️ on its row. Use "Other sizes / prices" in an item instead when the sizes come from the same stock, like 1 pack = 12 pieces.','Para itago o burahin ang variant, pindutin ang ✏️ sa hilera nito. Gamitin ang "Ibang laki / presyo" ng item kapag iisang stock lang, gaya ng 1 pack = 12 piraso.')+'</p>',
  el=>{const g=q=>el.querySelector(q);
   const read=()=>{gn=g('#vsN').value;rows=[...el.querySelectorAll('[data-vr]')].map(d=>{const r=rows[+d.dataset.vr];const f=k=>{const i=d.querySelector('[data-vf='+k+']');return i?i.value:''};return Object.assign({},r,{vn:f('vn'),price:f('price'),cost:f('cost'),stock:f('stock')})})};
   g('#vsE').onclick=e=>{const b=e.target.closest('button');if(!b)return;em=b.textContent;g('#vsE').querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b))};
   g('#vsA').onclick=()=>{read();rows.push({id:'',vn:'',price:'',cost:'',stock:''});draw(true)};
   el.querySelectorAll('[data-vx]').forEach(b=>b.onclick=()=>{read();rows.splice(+b.dataset.vx,1);draw()});
   el.querySelectorAll('[data-ve]').forEach(b=>b.onclick=()=>{const r=rows[+b.dataset.ve];if(r&&P(r.id))itemForm(P(r.id))});
   const x=g('#vsX');if(x)x.onchange=()=>{const o=P(x.value);if(!o)return;read();rows.push({id:o.id,vn:vGuess(gn,o.name),price:inC(o.price),cost:inC(o.cost)});draw(true)};
   if(focusLast){const ins=el.querySelectorAll('[data-vr] [data-vf=vn]');const last=ins[ins.length-1];if(last)focusSoon(last)}else if(!rows.some(r=>r.vn))focusSoon(g('[data-vf=vn]'));
   g('#vsS').onclick=async()=>{read();const name=gn.trim();if(!name){g('#vsN').focus();toast(tt('Type the item name','I-type ang pangalan ng item'));return}
    const list=rows.filter(r=>r.id||String(r.vn).trim()||toC(r.price));if(!list.length){toast(tt('Add at least one variant','Magdagdag ng kahit isang variant'));return}
    const seen=new Set();for(const r of list){const vn=String(r.vn).trim();const x=r.id?P(r.id):null;const at=el.querySelector('[data-vr="'+rows.indexOf(r)+'"]');
     if(!vn){at.querySelector('[data-vf=vn]').focus();toast(tt('Type the name of each variant','I-type ang pangalan ng bawat variant'));return}
     if(seen.has(vn.toLowerCase())){at.querySelector('[data-vf=vn]').focus();toast(tt('Two variants have the same name','Magkapareho ang pangalan ng dalawang variant'));return}seen.add(vn.toLowerCase());
     if(!fol(x,'p')&&toC(r.price)<=0){at.querySelector('[data-vf=price]').focus();toast(tt('Enter the price of each variant','Ilagay ang presyo ng bawat variant'));return}}
    const vg=tpl.vg||uid();const done=[];
    for(const r of list){const vn=String(r.vn).trim().slice(0,30);let o=r.id?P(r.id):null;
     if(!o){o={id:uid(),t:Date.now()+done.length,sold:0,stock:0,emoji:em,base:tpl.base||'pc',units:[],track:!!tpl.track,low:tpl.low||0,barcode:'',menu:!!tpl.menu,ing:false,recipe:[],mods:(tpl.mods||[]).slice(),sup:tpl.sup||''};st.products.push(o);
      if(o.track&&num(r.stock))await moveStock(Object.assign(o,{name:vName(name,vn),cost:toC(r.cost)}),num(r.stock),'start')}
     Object.assign(o,{vg,vgn:name,vn,name:vName(name,vn),cat:tpl.cat||'',emoji:em});
     if(!fol(o,'p'))o.price=toC(r.price);if(!fol(o,'c'))o.cost=toC(r.cost);done.push(o)}
    await saveKV('products');sheetReset();closeSheet();renderAll();toast('✓ '+done.length+' '+tt(done.length===1?'variant saved':'variants saved','variant ang na-save'))}})};
 draw()}

/* ========== Categories sheet ========== */
function catSheet(){if(!can('items')){toast(tt('Only the owner or manager can change categories.','May-ari o manager lang ang puwedeng magbago ng kategorya.'));return}
 const cats=catList();
 openSheet('<div class="sh-h"><h2>🗂 '+tt('Categories','Kategorya')+'</h2><button class="x" data-act="close">✕</button></div>'
 +'<p class="hint">'+tt('Make your own categories, rename them, or put them in the order you like. They show as filters in Sell and Items. Rename one to the name of another to join them.','Gumawa ng sariling kategorya, palitan ang pangalan, o ayusin ang pagkakasunod. Lalabas ang mga ito bilang filter sa Benta at Paninda. Palitan ang pangalan para tumugma sa iba kung gusto mong pagsamahin.')+'</p>'
 +(cats.length?'<div class="list">'+cats.map((c,i)=>{const n=catCount(c);return'<div class="li"><span class="mid"><b>'+esc(c)+'</b><small>'+n+' '+tt(n===1?'item':'items','item')+'</small></span>'
   +(i?'<button type="button" class="btn sec sm" data-cu="'+i+'" aria-label="'+tt('Move up ','Iakyat ang ')+esc(c)+'">↑</button>':'')
   +'<button type="button" class="btn sec sm" data-cr="'+i+'" aria-label="'+tt('Rename ','Palitan ang pangalan ng ')+esc(c)+'">✏️</button><button type="button" class="btn sec sm" data-cd="'+i+'" aria-label="'+tt('Delete ','Burahin ang ')+esc(c)+'">🗑</button></div>'}).join('')+'</div>'
  :'<p class="soft">'+tt('No categories yet.','Wala pang kategorya.')+'</p>')
 +'<button class="btn full" id="caAdd" style="margin-top:12px">+ '+tt('New category','Bagong kategorya')+'</button>',
 el=>{const again=()=>{renderAll();catSheet()};
  const move=async(from,to)=>{let n=0;for(const p of st.products)if(catEq(p.cat,from)){p.cat=to;n++}if(n)await saveKV('products');
   if(catEq(sellCat,from))sellCat=to;if(catEq(itemsCat,from))itemsCat=to;return n};
  el.querySelector('#caAdd').onclick=async()=>{const n=await askText(tt('Name of the new category','Pangalan ng bagong kategorya'),{input:{max:30}});if(!n||!n.trim())return;
   if(catList().some(c=>catEq(c,n))){toast(tt('You already have this category','Mayroon ka nang ganitong kategorya'));return}await newCat(n);again()};
  el.querySelectorAll('[data-cu]').forEach(b=>b.onclick=async()=>{const i=+b.dataset.cu;const l=catList();[l[i-1],l[i]]=[l[i],l[i-1]];await saveCats(l);again()});
  el.querySelectorAll('[data-cr]').forEach(b=>b.onclick=async()=>{const l=catList();const c=l[+b.dataset.cr];let n=await askText(tt('New name for ','Bagong pangalan ng ')+c,{input:{max:30,value:c}});if(n==null)return;n=n.trim().slice(0,30);if(!n||n===c)return;
   const ex=l.find(x=>catEq(x,n)&&x!==c);
   if(ex){if(!await ask(tt('Join "'+c+'" into "'+ex+'"? Its '+catCount(c)+(catCount(c)===1?' item moves':' items move')+' to "'+ex+'".','Pagsamahin ang "'+c+'" sa "'+ex+'"? Ililipat ang '+catCount(c)+' item nito sa "'+ex+'".')))return;await move(c,ex);await saveCats(l.filter(x=>x!==c))}
   else{await move(c,n);await saveCats(l.map(x=>x===c?n:x))}again()});
  el.querySelectorAll('[data-cd]').forEach(b=>b.onclick=async()=>{const l=catList();const c=l[+b.dataset.cd];const k=catCount(c);
   if(!await ask(k?tt('Delete the category "'+c+'"? Its '+k+(k===1?' item stays':' items stay')+', with no category.','Burahin ang kategoryang "'+c+'"? Mananatili ang '+k+' item nito, pero wala nang kategorya.'):tt('Delete the category "'+c+'"?','Burahin ang kategoryang "'+c+'"?'),{danger:true}))return;
   await move(c,'');await saveCats(l.filter(x=>x!==c));again()})})}

/* ========== Live link with Puhunan (same phone and browser) ==========
 After every save, Puhunan leaves each product's cost and price in this browser (AsensoSafe.feedRead, in centavos).
 An item linked to a Puhunan product keeps p.pz={id,c,p,at}: c and p say whether it follows the cost and the price
 (both on at first), and at is the time of the Puhunan list it last took values from. Values are taken only from a
 list newer than that, so a phone with an older copy of Puhunan never puts back old values that came by sync. */
const pzFeed=()=>AS&&AS.feedRead?AS.feedRead():null;
const pzOf=(f,id)=>f&&f.items.find(x=>x.id===id)||null;
const pzName=x=>x.name+(x.per>1?' ('+x.per+' pcs)':'');
let pzRun=false;
/* copies new Puhunan values to the linked items; returns how many items changed */
async function pzApply(){if(pzRun||!st.settings.setup)return 0;const f=pzFeed();if(!f)return 0;pzRun=true;let n=0,seen=0;
 try{for(const p of st.products){const z=p.pz;if(!z||!z.id||f.at<=(+z.at||0))continue;const x=pzOf(f,z.id);if(!x)continue;
   let ch=false;if(z.c!==false&&p.cost!==x.cost){p.cost=x.cost;ch=true}if(z.p!==false&&!p.ing&&x.price>0&&p.price!==x.price){p.price=x.price;ch=true}
   z.at=f.at;seen++;if(ch)n++}
  if(seen)await saveKV('products');
  if(n){toast('🔗 '+n+' '+tt(n===1?'item updated from Puhunan':'items updated from Puhunan','item ang na-update mula sa Puhunan'));
   const a=document.activeElement;if(!$('#app').hidden&&!(staffOn()&&!me())&&!(a&&$('#view').contains(a)&&a.matches('input,textarea,select')))renderAll()}}
 finally{pzRun=false}return n}
window.addEventListener('storage',e=>{if(e.key==='asenso-link')pzApply()});
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')pzApply()});
function pzSheet(){if(!can('items')){toast(tt('Only the owner or manager can link items.','May-ari o manager lang ang puwedeng mag-link ng item.'));return}
 const f=pzFeed();const head='<div class="sh-h"><h2>🔗 '+tt('Link with Puhunan','Ikabit sa Puhunan')+'</h2><button class="x" data-act="close">✕</button></div>';
 if(!f||!f.items.length){openSheet(head+'<p>'+(f?tt('Puhunan in this browser has no product with a cost and price yet. Finish a product in Puhunan first.','Wala pang produkto sa Puhunan sa browser na ito na may puhunan at presyo. Tapusin muna ang produkto sa Puhunan.'):esc(AS?AS.notFound('puhunan'):''))+'</p><p class="hint">'+tt('If you already use Puhunan, open it once in this browser so Tinda can see its products.','Kung gamit mo na ang Puhunan, buksan ito nang isang beses sa browser na ito para makita ng Tinda ang mga produkto.')+'</p><a class="btn full" href="/puhunan/">🧮 '+tt('Open Puhunan','Buksan ang Puhunan')+'</a>');return}
 const norm=t=>String(t||'').trim().toLowerCase().replace(/\s+/g,' ');
 const linked=id=>st.products.find(p=>p.pz&&p.pz.id===id)||null;
 const busy=p=>!!(p.pz&&pzOf(f,p.pz.id));
 const items=st.products.filter(p=>!p.ing).sort(nameCmp);
 const guessed=new Set();
 const guess=x=>{const a=norm(x.name),b=norm(pzName(x));const g=items.find(p=>!p.pz&&!guessed.has(p.id)&&(norm(p.name)===a||norm(p.name)===b));if(g)guessed.add(g.id);return g||null};
 const pick=f.items.map(x=>{const cur=linked(x.id);const g=cur?null:guess(x);return{x,cur,sel:cur?cur.id:g?g.id:''}});
 const orphans=st.products.filter(p=>p.pz&&!pzOf(f,p.pz.id));
 openSheet(head+'<p class="hint">'+tt('Pick the Tinda item that matches each Puhunan product. A linked item takes its cost and price from Puhunan by itself every time you change something there, so there is no need to export a file. Same-name matches are already picked; check them before you save.','Piliin ang item sa Tinda na katapat ng bawat produkto sa Puhunan. Ang naka-link na item ay kusang kukuha ng puhunan at presyo mula sa Puhunan tuwing may binago ka roon, kaya hindi na kailangang mag-export ng file. Napili na ang magkapareho ng pangalan; tingnan muna bago i-save.')+'</p>'
 +pick.map((r,i)=>'<div class="card" style="margin:0 0 8px"><b>'+esc(pzName(r.x))+'</b><small class="soft" style="display:block">Puhunan: '+tt('cost ','puhunan ')+peso(r.x.cost)+' · '+tt('price ','presyo ')+peso(r.x.price)+'</small><label class="f" style="margin:6px 0 0"><span>'+tt('Tinda item','Item sa Tinda')+'</span><select data-pz="'+i+'"><option value="">'+tt('— not linked —','— hindi naka-link —')+'</option><option value="+"'+'>+ '+tt('Add as a new item','Idagdag bilang bagong item')+'</option>'
  +items.filter(p=>p.id===r.sel||!busy(p)).map(p=>'<option value="'+p.id+'"'+(p.id===r.sel?' selected':'')+'>'+esc(p.name)+(p.hide?' ('+tt('hidden','nakatago')+')':'')+'</option>').join('')+'</select></label><small class="hint" data-pzn="'+i+'"></small></div>').join('')
 +(orphans.length?'<p class="hint">'+tt('Linked, but no longer in Puhunan here, so they stay as they are: ','Naka-link pero wala na sa Puhunan dito, kaya hindi na nagbabago: ')+esc(orphans.map(p=>p.name).join(', '))+'</p>':'')
 +'<p class="hint">'+tt('To keep your own price for an item, open it in Items and turn off "Take the price from Puhunan".','Para manatili ang sarili mong presyo sa isang item, buksan ito sa Paninda at i-off ang "Kunin ang presyo mula sa Puhunan".')+'</p>'
 +'<button class="btn full" id="pzGo">'+tt('Save links','I-save ang link')+'</button>',
 el=>{const note=i=>{const s=el.querySelector('[data-pz="'+i+'"]'),n=el.querySelector('[data-pzn="'+i+'"]'),r=pick[i],v=s.value,p=v&&v!=='+'?P(v):null;
   n.textContent=v==='+'?tt('A new item at ','Bagong item na ')+peso(r.x.price)+'.':!v?(r.cur?tt('The link will be removed. The item keeps its cost and price now.','Aalisin ang link. Mananatili ang puhunan at presyo ng item ngayon.'):''):r.cur&&r.cur.id===v?'✓ '+tt('Linked','Naka-link')+(r.cur.pz.p===false?' · '+tt('keeps its own price','sariling presyo'):''):p?(p.price===r.x.price&&(p.cost||0)===r.x.cost?tt('Same cost and price as Puhunan.','Pareho ang puhunan at presyo sa Puhunan.'):tt('Price becomes ','Magiging ')+peso(r.x.price)+tt(' and cost ',' ang presyo at ')+peso(r.x.cost)+tt(' (now ',' ang puhunan (ngayon: ')+peso(p.price)+tt(' and ',' at ')+peso(p.cost||0)+').'):''};
  pick.forEach((r,i)=>{note(i);el.querySelector('[data-pz="'+i+'"]').onchange=()=>note(i)});
  el.querySelector('#pzGo').onclick=async()=>{const sels=pick.map((r,i)=>({r,v:el.querySelector('[data-pz="'+i+'"]').value}));
   const used=sels.map(x=>x.v).filter(v=>v&&v!=='+');if(new Set(used).size!==used.length){toast(tt('One Tinda item can follow only one Puhunan product.','Isang produkto lang sa Puhunan ang puwedeng sundan ng isang item sa Tinda.'));return}
   const f2=pzFeed()||f;let linkedN=0,added=0,removed=0;
   for(const {r,v} of sels){const x=pzOf(f2,r.x.id)||r.x;const cur=linked(x.id);if(cur&&cur.id===v)continue;
    if(cur){delete cur.pz;if(!v)removed++}
    if(v==='+'){st.products.push({id:uid(),t:Date.now(),sold:0,stock:0,name:pzName(x).slice(0,50),emoji:'🛒',cat:'Puhunan',price:x.price,cost:x.cost,base:x.per>1?'pack':isCar()?'serving':'pc',units:[],track:false,low:0,barcode:'',menu:isCar(),ing:false,hide:false,recipe:[],pz:{id:x.id,c:true,p:true,at:f2.at}});added++}
    else if(v){const p=P(v);if(!p)continue;p.pz={id:x.id,c:true,p:true,at:f2.at};p.cost=x.cost;p.price=x.price;linkedN++}}
   await saveKV('products');closeSheet();renderAll();
   toast('✓ '+[linkedN?linkedN+' '+tt('linked','naka-link'):'',added?added+' '+tt('added','nadagdag'):'',removed?removed+' '+tt('unlinked','tinanggalan ng link'):''].filter(Boolean).join(' · ')||'✓ '+tt('Saved','Na-save'))}})}
const SUP=id=>st.suppliers.find(s=>s.id===id);
function supSelect(sel){return'<option value="">'+tt('— none —','— wala —')+'</option>'+st.suppliers.filter(s=>!s.del).sort(nameCmp).map(s=>'<option value="'+s.id+'"'+(s.id===sel?' selected':'')+'>'+esc(s.name)+'</option>').join('')}
function restockForm(p){if(!can('stock')){toast(tt('Only the owner or manager can restock.','May-ari o manager lang ang puwedeng mag-restock.'));return}
 openSheet('<div class="sh-h"><h2>📥 Restock: '+esc(p.name)+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+tt('Now in stock: ','Stock ngayon: ')+fq(p.stock||0)+' '+esc(p.base||'pc')+'</p><label class="f"><span>'+tt('How many did you add? ','Ilan ang idinagdag? ')+'('+esc(p.base||'pc')+')</span><input type="number" inputmode="decimal" id="rsQ"></label><label class="f"><span>'+tt('Total amount paid (optional)','Kabuuang ibinayad (optional)')+'</span><input type="number" inputmode="decimal" id="rsC"></label>'
 +'<label class="f"><span>Supplier</span><div class="row"><select id="rsSup" class="grow">'+supSelect(p.sup)+'</select><button type="button" class="btn sec" id="rsNS" style="padding:0 14px">+ '+tt('New','Bago')+'</button></div></label>'
 +'<label class="chk"><input type="checkbox" id="rsE" checked> '+tt('Record as expense','Itala bilang gastos')+'</label><label class="chk"><input type="checkbox" id="rsU" checked> '+tt('Update cost per unit from this purchase','I-update ang puhunan kada isa mula rito')+'</label><button class="btn full" id="rsS">'+tt('Add stock','Idagdag ang stock')+'</button>',
 el=>{const q=el.querySelector('#rsQ');focusSoon(q);
  el.querySelector('#rsNS').onclick=()=>supForm(null,s=>{p.sup=s.id;restockForm(p)});
  el.querySelector('#rsS').onclick=async()=>{const n=num(q.value);if(n<=0){q.focus();return}const c=toC(el.querySelector('#rsC').value);const sup=el.querySelector('#rsSup').value;
  if(c>0&&el.querySelector('#rsU').checked)p.cost=Math.round(c/n);if(sup)p.sup=sup;
  await moveStock(p,n,'restock',{sup,paid:c});await saveKV('products');
  if(c>0&&el.querySelector('#rsE').checked){const e=stamp({id:uid(),t:Date.now(),cat:'Paninda / Restock',amt:c,note:p.name+' ×'+fq(n)+(sup&&SUP(sup)?' · '+SUP(sup).name:''),cash:true});st.expenses.push(e);await DB.put('expenses',e)}
  closeSheet();renderAll();toast('✓ '+tt('Stock added','Nadagdagan ang stock'))}})}
function adjustForm(p){if(!can('stock'))return;const tracked=st.products.filter(x=>x.track&&!x.hide).sort(nameCmp);if(!tracked.length){toast(tt('No items count stock yet.','Wala pang item na may bilang ng stock.'));return}
 let dir=-1,reason='damaged';
 openSheet('<div class="sh-h"><h2>✂️ '+tt('Adjust stock','I-adjust ang stock')+'</h2><button class="x" data-act="close">✕</button></div>'
 +'<label class="f"><span>Item</span><select id="ajP">'+tracked.map(x=>'<option value="'+x.id+'"'+(p&&x.id===p.id?' selected':'')+'>'+esc(x.name)+' ('+fq(x.stock||0)+' '+esc(x.base||'pc')+')</option>').join('')+'</select></label>'
 +'<div class="seg"><button data-dir="-1" aria-pressed="true">− '+tt('Remove','Bawasan')+'</button><button data-dir="1" aria-pressed="false">+ '+tt('Add','Dagdagan')+'</button></div>'
 +'<label class="f"><span id="ajQL"></span><input type="number" inputmode="decimal" id="ajQ"></label>'
 +'<span class="hint" style="display:block;font-weight:600">'+tt('Reason','Dahilan')+'</span><div class="pm" id="ajR"></div>'
 +'<label class="f"><span>'+tt('Note (optional)','Note (optional)')+'</span><input type="text" id="ajN" maxlength="80"></label><p class="hint" id="ajV"></p><button class="btn full" id="ajS">'+tt('Save adjustment','I-save')+'</button>',
 el=>{const g=s=>el.querySelector(s);const cur=()=>P(g('#ajP').value);
  const rs=()=>{const keys=dir<0?['damaged','expired','lost','own','given','returned','fix','other']:['found','fix','returned','other'];if(!keys.includes(reason))reason=keys[0];g('#ajR').innerHTML=keys.map(k=>'<button data-r="'+k+'" aria-pressed="'+(k===reason)+'">'+tt(...REASONS[k])+'</button>').join('');el.querySelectorAll('[data-r]').forEach(b=>b.onclick=()=>{reason=b.dataset.r;rs()});lbl()};
  const lbl=()=>{const x=cur();g('#ajQL').textContent=(dir<0?tt('How many to remove','Ilan ang ibabawas'):tt('How many to add','Ilan ang idadagdag'))+' ('+(x.base||'pc')+')';const q=num(g('#ajQ').value);g('#ajV').textContent=q&&x.cost?tt('Value at cost: ','Halaga sa puhunan: ')+peso(x.cost*q)+(dir<0?tt(' (counted as stock loss)',' (bibilangin na lugi sa stock)'):''):''};
  el.querySelectorAll('[data-dir]').forEach(b=>b.onclick=()=>{dir=+b.dataset.dir;el.querySelectorAll('[data-dir]').forEach(y=>y.setAttribute('aria-pressed',y===b));rs()});
  g('#ajP').onchange=lbl;g('#ajQ').oninput=lbl;rs();focusSoon(g('#ajQ'));
  g('#ajS').onclick=async()=>{const q=num(g('#ajQ').value);if(q<=0){g('#ajQ').focus();return}const x=cur();await moveStock(x,dir*q,'adjust',{reason,note:g('#ajN').value.trim()});await saveKV('products',true);closeSheet();renderAll();toast('✓ '+tt('Stock adjusted','Na-adjust ang stock'))}})}
function cookForm(p){if(!can('stock'))return;const rc=recipeOf(p);
 openSheet('<div class="sh-h"><h2>🍳 '+tt('Cook / make: ','Magluto / gumawa: ')+esc(p.name)+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+tt('Adds to this item\'s stock and takes the ingredients from their stock.','Madadagdag sa stock nito at mababawas ang mga sangkap sa stock nila.')+'</p><label class="f"><span>'+tt('How many did you make? ','Ilan ang nagawa? ')+'('+esc(p.base||'pc')+')</span><input type="number" inputmode="decimal" id="ckQ"></label><div class="card" id="ckL"></div><label class="chk"><input type="checkbox" id="ckU" checked> '+tt('Update cost from ingredients','I-update ang puhunan mula sa sangkap')+'</label><button class="btn full" id="ckS">'+tt('Save','I-save')+'</button>',
 el=>{const q=el.querySelector('#ckQ');focusSoon(q);const show=()=>{const n=num(q.value)||0;el.querySelector('#ckL').innerHTML=rc.map(r=>{const i=P(r.pid);const need=r.qty*n;return'<div class="tot"><span>'+esc(i.name)+'</span><span class="'+(need>(i.stock||0)?'red':'')+'">−'+fq(need)+' '+esc(i.base||'pc')+' <small class="soft">/ '+fq(i.stock||0)+'</small></span></div>'}).join('')+'<div class="tot soft"><span>'+tt('Ingredient cost per ','Gastos kada ')+esc(p.base||'unit')+'</span><span>'+peso(recipeCost(p))+'</span></div>'};q.oninput=show;show();
  el.querySelector('#ckS').onclick=async()=>{const n=num(q.value);if(n<=0){q.focus();return}const short=rc.filter(r=>r.qty*n>(P(r.pid).stock||0));if(short.length&&!await ask(tt('Stock shows not enough of: ','Kulang ang stock ng: ')+short.map(r=>P(r.pid).name).join(', ')+'. '+tt('Continue anyway?','Ituloy pa rin?')))return;
   const ref=uid();for(const r of rc)await moveStock(P(r.pid),-r.qty*n,'produce',{ref,via:p.name});
   if(el.querySelector('#ckU').checked&&recipeCost(p))p.cost=recipeCost(p);await moveStock(p,n,'produce',{ref});await saveKV('products');closeSheet();renderAll();toast('✓ '+tt('Stock updated','Na-update ang stock'))}})}
/* ----- Stock count (full or partial) ----- */
function countSheet(){const tracked=st.products.filter(p=>p.track&&!p.hide).sort((a,b)=>byName(a.cat,b.cat)||nameCmp(a,b));
 if(!tracked.length){toast(tt('No items count stock yet.','Wala pang item na may bilang ng stock.'));return}
 const cats=[...new Set(tracked.map(p=>p.cat||tt('Other','Iba pa')))];let cat='',q='';const vals={};
 const showExp=can('stock');
 openSheet('<div class="sh-h"><h2>🔢 '+tt('Stock count','Bilang ng stock')+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+tt('Count what is really on the shelf and type it in. Count everything (full) or only some items (partial). Items you leave blank are not changed.','Bilangin ang talagang nasa estante at i-type. Puwedeng lahat (buo) o ilan lang (partial). Hindi babaguhin ang iniwang blangko.')+'</p>'
 +'<input type="search" id="ctQ" placeholder="'+tt('Search item','Hanapin ang item')+'"><div class="chips" style="margin-top:8px"><button class="chip" data-cc="" aria-pressed="true">'+tt('All','Lahat')+'</button>'+cats.map(c=>'<button class="chip" data-cc="'+esc(c)+'" aria-pressed="false">'+esc(c)+'</button>').join('')+'</div><div class="list" id="ctL"></div><p class="hint" id="ctN"></p><button class="btn full" id="ctS">'+tt('Save count','I-save ang bilang')+'</button>'
 +(st.counts.length?'<h3>'+tt('Past counts','Nakaraang bilang')+'</h3><div class="list">'+st.counts.slice().sort((a,b)=>b.t-a.t).slice(0,10).map(c=>{const d=sum(c.items,i=>(i.cnt-i.exp)*(i.cost||0));return'<button class="li" data-pc="'+c.id+'"><span class="mid"><b>'+fdate(c.t,true)+' · '+(c.full?tt('Full','Buo'):tt('Partial','Partial'))+'</b><small>'+c.items.length+' item · '+c.items.filter(i=>i.cnt!==i.exp).length+' '+tt('with difference','may diperensya')+(c.byName?' · '+esc(c.byName):'')+'</small></span><span class="amt '+(d<0?'red':'green')+'">'+(showExp?(d>=0?'+':'')+peso(d):'')+'</span></button>'}).join('')+'</div>':''),
 el=>{const L=el.querySelector('#ctL');
  const draw=()=>{const ql=q.toLowerCase();const list=tracked.filter(p=>(!cat||(p.cat||tt('Other','Iba pa'))===cat)&&(!ql||p.name.toLowerCase().includes(ql)||(p.barcode||'')===q));
   L.innerHTML=list.map(p=>'<div class="li"><span class="em">'+EM(p.emoji)+'</span><span class="mid"><b>'+esc(p.name)+'</b><small>'+(showExp?tt('System: ','Sa app: ')+fq(p.stock||0)+' ':'')+esc(p.base||'pc')+'</small></span><input type="number" inputmode="decimal" data-ct="'+p.id+'" value="'+(vals[p.id]!=null?vals[p.id]:'')+'" placeholder="'+tt('count','bilang')+'" style="width:96px;min-height:40px"></div>').join('')||'<p class="soft" style="padding:12px">—</p>';
   L.querySelectorAll('[data-ct]').forEach(i=>i.oninput=()=>{if(i.value==='')delete vals[i.dataset.ct];else vals[i.dataset.ct]=i.value;note()})};
  const note=()=>{const ids=Object.keys(vals);const diff=ids.filter(id=>num(vals[id])!==r2(P(id).stock||0));el.querySelector('#ctN').textContent=ids.length+' / '+tracked.length+' '+tt('counted','nabilang')+(showExp&&ids.length?' · '+diff.length+' '+tt('with difference','may diperensya'):'')};
  el.querySelector('#ctQ').oninput=e=>{q=e.target.value.trim();draw()};
  el.querySelectorAll('[data-cc]').forEach(b=>b.onclick=()=>{cat=b.dataset.cc;el.querySelectorAll('[data-cc]').forEach(y=>y.setAttribute('aria-pressed',y===b));draw()});
  el.querySelectorAll('[data-pc]').forEach(b=>b.onclick=()=>countView(st.counts.find(c=>c.id===b.dataset.pc)));
  draw();note();
  el.querySelector('#ctS').onclick=async()=>{const ids=Object.keys(vals);if(!ids.length){toast(tt('Type at least one count','Mag-type ng kahit isang bilang'));return}
   const rec=stamp({id:uid(),t:Date.now(),full:ids.length===tracked.length,items:[]});
   for(const id of ids){const p=P(id);const exp=r2(p.stock||0),cnt=num(vals[id]);rec.items.push({pid:id,name:p.name,exp,cnt,cost:p.cost||0});if(cnt!==exp)await moveStock(p,cnt-exp,'count',{ref:rec.id})}
   delete rec.sh;st.counts.push(rec);await saveKV('counts');await saveKV('products',true);closeSheet();renderAll();countView(rec)}})}
function countView(c){const d=sum(c.items,i=>(i.cnt-i.exp)*(i.cost||0));const showExp=can('stock');
 openSheet('<div class="sh-h"><h2>🔢 '+fdate(c.t,true)+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+(c.full?tt('Full count','Buong bilang'):tt('Partial count','Partial na bilang'))+(c.byName?' · '+esc(c.byName):'')+'</p>'
 +(showExp?'<div class="stat hl" style="margin-bottom:10px"><small>'+tt('Difference at cost','Diperensya sa puhunan')+'</small><b class="'+(d<0?'red':'green')+'">'+(d>=0?'+':'')+peso(d)+'</b></div>':'')
 +'<div class="list">'+c.items.slice().sort((a,b)=>Math.abs(b.cnt-b.exp)-Math.abs(a.cnt-a.exp)).map(i=>'<div class="li"><span class="mid"><b>'+esc(i.name)+'</b><small>'+(showExp?tt('System ','Sa app ')+fq(i.exp)+' · ':'')+tt('counted ','binilang ')+fq(i.cnt)+'</small></span>'+(showExp?'<span class="amt '+(i.cnt<i.exp?'red':i.cnt>i.exp?'green':'soft')+'">'+(i.cnt===i.exp?'✓':(i.cnt>i.exp?'+':'')+fq(i.cnt-i.exp))+'</span>':'')+'</div>').join('')+'</div>')}
/* ----- Inventory history ----- */
function invHistSheet(pid,type){pid=pid||'';type=type||'';const all=stockEvents();const items=[...new Set(all.map(e=>e.pid))].map(id=>P(id)||{id,name:(all.find(e=>e.pid===id)||{}).name}).sort(nameCmp);
 const list=all.filter(e=>(!pid||e.pid===pid)&&(!type||e.type===type)).slice().reverse();
 openSheet('<div class="sh-h"><h2>📜 '+tt('Stock history','Kasaysayan ng stock')+'</h2><button class="x" data-act="close">✕</button></div>'
 +'<div class="row"><select id="ihP" class="grow"><option value="">'+tt('All items','Lahat ng item')+'</option>'+items.map(p=>'<option value="'+p.id+'"'+(p.id===pid?' selected':'')+'>'+esc(p.name)+'</option>').join('')+'</select><select id="ihT" class="grow"><option value="">'+tt('All changes','Lahat ng galaw')+'</option>'+Object.keys(INV_TYPES).map(k=>'<option value="'+k+'"'+(k===type?' selected':'')+'>'+tt(...INV_TYPES[k])+'</option>').join('')+'</select></div>'
 +(pid&&P(pid)?'<p class="hint">'+tt('Now in stock: ','Stock ngayon: ')+'<b>'+fq(P(pid).stock||0)+' '+esc(P(pid).base||'pc')+'</b></p>':'')
 +(list.length?'<div class="list" style="margin-top:8px">'+list.slice(0,300).map(e=>'<div class="li"><span class="mid"><b>'+(pid?'':esc(e.name)+' · ')+tt(...(INV_TYPES[e.type]||INV_TYPES.edit))+(e.reason?' · '+tt(...(REASONS[e.reason]||REASONS.other)):'')+'</b><small>'+fdate(e.t,true)+(e.byName?' · '+esc(e.byName):'')+(e.sup&&SUP(e.sup)?' · '+esc(SUP(e.sup).name):'')+(e.via?' · '+esc(e.via):'')+(e.note?' · '+esc(e.note):'')+'</small></span><span class="amt '+(e.qty<0?'red':'green')+'">'+(e.qty>0?'+':'')+fq(e.qty)+'</span></div>').join('')+'</div>'+(list.length>300?'<p class="hint">'+tt('Showing the latest 300. Download CSV for everything.','Huling 300 lang. I-download ang CSV para sa lahat.')+'</p>':''):'<p class="soft">'+tt('No stock changes yet.','Wala pang galaw ng stock.')+'</p>')
 +'<button class="btn sec full" id="ihCsv" style="margin-top:8px">⬇ CSV</button>',
 el=>{el.querySelector('#ihP').onchange=e=>invHistSheet(e.target.value,type);el.querySelector('#ihT').onchange=e=>invHistSheet(pid,e.target.value);
  el.querySelector('#ihCsv').onclick=()=>csvOut('tinda-stock-history',[['Date','Time','Item','Change','Type','Reason','Cost each','By','Supplier','Note']].concat(list.slice().reverse().map(e=>[dayKey(e.t),new Date(e.t).toLocaleTimeString('en-PH'),e.name,e.qty,e.type,e.reason||'',(e.cost||0)/100,e.byName||'',e.sup&&SUP(e.sup)?SUP(e.sup).name:'',[e.via,e.note].filter(Boolean).join(' ')])))})}
/* ----- Valuation ----- */
function valuationSheet(){const list=st.products.filter(p=>p.track&&!p.hide&&(p.stock||0)>0).map(p=>({p,c:(p.cost||0)*p.stock,r:p.ing?0:p.price*p.stock})).sort((a,b)=>b.c-a.c);
 const tc=sum(list,x=>x.c),tr=sum(list,x=>x.r),noCost=list.filter(x=>!x.p.cost).length;
 openSheet('<div class="sh-h"><h2>💎 '+tt('Stock value','Halaga ng stock')+'</h2><button class="x" data-act="close">✕</button></div>'
 +'<div class="stats"><div class="stat hl"><small>'+tt('At cost (puhunan)','Sa puhunan')+'</small><b>'+peso(tc)+'</b></div><div class="stat hl"><small>'+tt('At selling price','Sa presyo ng benta')+'</small><b>'+peso(tr)+'</b></div><div class="stat"><small>'+tt('Possible profit','Posibleng tubo')+'</small><b class="green">'+peso(tr-sum(list.filter(x=>!x.p.ing),x=>x.c))+'</b></div><div class="stat"><small>'+tt('Items in stock','Item na may stock')+'</small><b>'+list.length+'</b></div></div>'
 +(noCost?'<p class="hint">⚠ '+noCost+' '+tt('items have no cost entered, so they count as ₱0.','item ang walang puhunan, kaya ₱0 ang bilang.')+'</p>':'')
 +'<div class="list">'+list.map(x=>'<div class="li"><span class="em">'+EM(x.p.emoji)+'</span><span class="mid"><b>'+esc(x.p.name)+'</b><small>'+fq(x.p.stock)+' '+esc(x.p.base||'pc')+' × '+peso(x.p.cost||0)+(tc?' · '+Math.round(x.c/tc*100)+'%':'')+'</small></span><span class="amt">'+peso(x.c)+(x.r?'<small>'+tt('sells for ','benta ')+peso(x.r)+'</small>':'')+'</span></div>').join('')+'</div><button class="btn sec full" id="vCsv">⬇ CSV</button>',
 el=>el.querySelector('#vCsv').onclick=()=>csvOut('tinda-stock-value',[['Item','Category','Stock','Unit','Cost each','Value at cost','Price','Value at price']].concat(list.map(x=>[x.p.name,x.p.cat||'',x.p.stock,x.p.base||'pc',(x.p.cost||0)/100,x.c/100,x.p.ing?'':x.p.price/100,x.r/100]))))}
function csvOut(name,rows){const q=v=>'"'+String(v==null?'':v).replace(/"/g,'""')+'"';dl(name+'-'+dayKey(Date.now())+'.csv','﻿'+rows.map(r=>r.map(q).join(',')).join('\r\n'),'text/csv')}

/* ========== Suppliers and purchase orders ========== */
function suppliersSheet(){const list=st.suppliers.filter(s=>!s.del).sort(nameCmp);
 const paid=id=>sum(st.invlog.filter(e=>e.type==='restock'&&e.sup===id),e=>e.paid||0);
 openSheet('<div class="sh-h"><h2>🚚 '+tt('Suppliers','Supplier')+'</h2><button class="x" data-act="close">✕</button></div><button class="btn full" id="spN">+ '+tt('Add supplier','Magdagdag ng supplier')+'</button>'
 +(list.length?'<div class="list" style="margin-top:10px">'+list.map(s=>'<button class="li" data-sp="'+s.id+'"><span class="em">🚚</span><span class="mid"><b>'+esc(s.name)+'</b><small>'+esc([s.phone,s.note,st.products.filter(p=>p.sup===s.id&&!p.hide).length+' item'].filter(Boolean).join(' · '))+'</small></span><span class="amt">'+peso(paid(s.id))+'<small>'+tt('bought','nabili')+'</small></span></button>').join('')+'</div>':'<p class="soft">'+tt('No suppliers yet. Add the stores, agents or palengke stalls you buy from.','Wala pang supplier. Idagdag ang tindahan, ahente o pwesto sa palengke na binibilhan mo.')+'</p>'),
 el=>{el.querySelector('#spN').onclick=()=>supForm(null,()=>suppliersSheet());el.querySelectorAll('[data-sp]').forEach(b=>b.onclick=()=>supView(SUP(b.dataset.sp)))})}
function supView(s){const buys=st.invlog.filter(e=>e.type==='restock'&&e.sup===s.id).slice().reverse();const items=st.products.filter(p=>p.sup===s.id&&!p.hide);
 openSheet('<div class="sh-h"><h2>🚚 '+esc(s.name)+'</h2><button class="x" data-act="close">✕</button></div>'+(s.phone?'<p>📱 <a class="green" href="tel:'+esc(s.phone.replace(/[^0-9+]/g,''))+'">'+esc(s.phone)+'</a></p>':'')+(s.note?'<p class="hint">'+esc(s.note)+'</p>':'')
 +'<div class="row wrap"><button class="btn sec grow" id="svE">✏️ '+tt('Edit','I-edit')+'</button>'+(can('orders')?'<button class="btn grow" id="svO">📝 '+tt('New order','Bagong order')+'</button>':'')+'</div>'
 +'<h3>'+tt('Items from this supplier','Mga item mula rito')+'</h3>'+(items.length?'<div class="list">'+items.map(p=>'<div class="li"><span class="em">'+EM(p.emoji)+'</span><span class="mid"><b>'+esc(p.name)+'</b><small>'+tt('cost ','puhunan ')+peso(p.cost||0)+(p.track?' · stock '+fq(p.stock||0):'')+'</small></span></div>').join('')+'</div>':'<p class="soft">'+tt('Set "Usual supplier" on an item, or pick this supplier when you restock.','Itakda ang "Karaniwang supplier" sa item, o piliin ito kapag nag-restock.')+'</p>')
 +'<h3>'+tt('Purchases','Mga binili')+'</h3>'+(buys.length?'<div class="list">'+buys.slice(0,50).map(e=>'<div class="li"><span class="mid"><b>'+esc(e.name)+' +'+fq(e.qty)+'</b><small>'+fdate(e.t)+'</small></span><span class="amt">'+(e.paid?peso(e.paid):'')+'</span></div>').join('')+'</div>':'<p class="soft">—</p>'),
 el=>{el.querySelector('#svE').onclick=()=>supForm(s,()=>supView(SUP(s.id)));const o=el.querySelector('#svO');if(o)o.onclick=()=>orderForm({sup:s.id})})}
function supForm(s,after){s=s||{};openSheet('<div class="sh-h"><h2>🚚 '+(s.id?tt('Edit supplier','I-edit ang supplier'):tt('New supplier','Bagong supplier'))+'</h2><button class="x" data-act="close">✕</button></div><label class="f"><span>'+tt('Name','Pangalan')+'</span><input type="text" id="sfN" value="'+esc(s.name)+'" maxlength="50" placeholder="'+tt('e.g. Puregold, Mang Tonyo (agent)','hal. Puregold, Mang Tonyo (ahente)')+'"></label><label class="f"><span>'+tt('Mobile number (optional)','Mobile number (optional)')+'</span><input type="tel" id="sfP" value="'+esc(s.phone)+'" maxlength="20"></label><label class="f"><span>'+tt('Note (optional)','Note (optional)')+'</span><input type="text" id="sfO" value="'+esc(s.note)+'" maxlength="100" placeholder="'+tt('e.g. delivers every Tuesday','hal. nagde-deliver tuwing Martes')+'"></label><div class="row">'+(s.id?'<button class="btn red" id="sfD">'+tt('Delete','Burahin')+'</button>':'')+'<button class="btn grow" id="sfS">'+tt('Save','I-save')+'</button></div>',
 el=>{const n=el.querySelector('#sfN');focusSoon(n);el.querySelector('#sfS').onclick=async()=>{const name=n.value.trim();if(!name){n.focus();return}const o=s.id?SUP(s.id):{id:uid(),t:Date.now()};Object.assign(o,{name,phone:el.querySelector('#sfP').value.trim(),note:el.querySelector('#sfO').value.trim()});if(!s.id)st.suppliers.push(o);await saveKV('suppliers');closeSheet();if(after)after(o)};
  const d=el.querySelector('#sfD');if(d)d.onclick=async()=>{if(!await ask(tt('Delete this supplier? Past purchases stay in the stock history.','Burahin ang supplier? Mananatili ang dating binili sa kasaysayan.')))return;SUP(s.id).del=true;await saveKV('suppliers');closeSheet();suppliersSheet()}})}
const ORD={open:['Ordered','Naka-order'],received:['Received','Natanggap'],cancelled:['Cancelled','Kinansela']};
function ordersSheet(){const list=st.orders.slice().sort((a,b)=>(a.status==='open'?0:1)-(b.status==='open'?0:1)||b.t-a.t);
 openSheet('<div class="sh-h"><h2>📝 '+tt('Purchase orders','Order sa supplier')+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+tt('List what to buy, send it to your supplier, then tap Receive when it arrives. Stock and costs update by themselves.','Ilista ang bibilhin, ipadala sa supplier, at pindutin ang Natanggap pagdating. Kusang mag-a-update ang stock at puhunan.')+'</p><button class="btn full" id="poN">+ '+tt('New order','Bagong order')+'</button>'
 +(list.length?'<div class="list" style="margin-top:10px">'+list.slice(0,60).map(o=>'<button class="li" data-po="'+o.id+'"><span class="em">'+(o.status==='open'?'📝':o.status==='received'?'✅':'✖️')+'</span><span class="mid"><b>'+esc(o.supName||tt('No supplier','Walang supplier'))+'</b><small>'+fdate(o.t)+' · '+o.lines.length+' item · '+tt(...ORD[o.status])+'</small></span><span class="amt">'+peso(sum(o.lines,l=>(l.cost||0)*l.qty))+'</span></button>').join('')+'</div>':''),
 el=>{el.querySelector('#poN').onclick=()=>orderForm({});el.querySelectorAll('[data-po]').forEach(b=>b.onclick=()=>orderView(st.orders.find(o=>o.id===b.dataset.po)))})}
function orderForm(o){const isNew=!o.id;o=JSON.parse(JSON.stringify(o));o.lines=o.lines||[];
 const items=st.products.filter(p=>p.track&&!p.hide).sort(nameCmp);
 const row=(l,i)=>'<div class="unit" data-ol="'+i+'" style="grid-template-columns:2fr .8fr 1fr 40px"><label><small>Item</small><select data-of="pid"><option value="">—</option>'+items.map(p=>'<option value="'+p.id+'"'+(p.id===l.pid?' selected':'')+'>'+esc(p.name)+'</option>').join('')+'</select></label><label><small>'+tt('Qty','Dami')+'</small><input type="number" inputmode="decimal" data-of="qty" value="'+(l.qty||'')+'"></label><label><small>'+tt('Cost each','Puhunan kada isa')+'</small><input type="number" inputmode="decimal" data-of="cost" value="'+inC(l.cost)+'"></label><button type="button" class="x" data-olx="'+i+'">✕</button></div>';
 openSheet('<div class="sh-h"><h2>📝 '+(isNew?tt('New order','Bagong order'):tt('Edit order','I-edit ang order'))+'</h2><button class="x" data-act="close">✕</button></div>'
 +'<label class="f"><span>Supplier</span><div class="row"><select id="ofS" class="grow">'+supSelect(o.sup)+'</select><button type="button" class="btn sec" id="ofNS" style="padding:0 14px">+ '+tt('New','Bago')+'</button></div></label>'
 +'<div id="ofL">'+o.lines.map(row).join('')+'</div><div class="row wrap"><button type="button" class="btn sec sm" id="ofA">+ Item</button><button type="button" class="btn sec sm" id="ofLow">⚠ '+tt('Add low-stock items','Idagdag ang paubos')+'</button></div>'
 +'<label class="f"><span>Note</span><input type="text" id="ofNote" value="'+esc(o.note)+'" maxlength="100"></label><p class="tot main"><span>Total</span><span id="ofT"></span></p><button class="btn full" id="ofSave">'+tt('Save order','I-save ang order')+'</button>',
 el=>{const g=s=>el.querySelector(s);
  const read=()=>[...el.querySelectorAll('[data-ol]')].map(r=>({pid:r.querySelector('[data-of=pid]').value,qty:num(r.querySelector('[data-of=qty]').value),cost:toC(r.querySelector('[data-of=cost]').value)}));
  const tot=()=>g('#ofT').textContent=peso(sum(read(),l=>l.cost*l.qty));
  const draw=()=>{g('#ofL').innerHTML=o.lines.map(row).join('');el.querySelectorAll('[data-olx]').forEach(x=>x.onclick=()=>{o.lines=read();o.lines.splice(+x.dataset.olx,1);draw()});el.querySelectorAll('[data-ol] select').forEach(s=>s.onchange=()=>{const p=P(s.value);const c=s.closest('[data-ol]').querySelector('[data-of=cost]');if(p&&!c.value)c.value=inC(p.cost);tot()});el.querySelectorAll('[data-ol] input').forEach(i=>i.oninput=tot);tot()};draw();
  g('#ofNS').onclick=()=>{o.lines=read();o.note=g('#ofNote').value;supForm(null,s=>{o.sup=s.id;orderForm(o)})};
  g('#ofA').onclick=()=>{o.lines=read();o.lines.push({pid:'',qty:0,cost:0});draw()};
  g('#ofLow').onclick=()=>{o.lines=read();const sug={};insights().reorder.forEach(x=>sug[x.p.id]=x.buy);const sup=g('#ofS').value;const have=new Set(o.lines.map(l=>l.pid));lowItems().filter(p=>(!sup||!p.sup||p.sup===sup)&&!have.has(p.id)).forEach(p=>o.lines.push({pid:p.id,qty:(sug[p.id]||Math.max(1,Math.ceil((p.low||0)*2-(p.stock||0)))),cost:p.cost||0}));if(o.lines.length===have.size)toast(tt('No other low-stock items','Wala nang ibang paubos'));draw()};
  g('#ofSave').onclick=async()=>{const lines=read().filter(l=>l.pid&&l.qty>0).map(l=>Object.assign(l,{name:P(l.pid).name,base:P(l.pid).base||'pc'}));if(!lines.length){toast(tt('Add at least one item','Magdagdag ng kahit isang item'));return}
   const sup=g('#ofS').value;const rec=isNew?stamp({id:uid(),t:Date.now(),status:'open'}):st.orders.find(x=>x.id===o.id);delete rec.sh;Object.assign(rec,{sup,supName:sup&&SUP(sup)?SUP(sup).name:'',lines,note:g('#ofNote').value.trim()});
   if(isNew)st.orders.push(rec);await DB.put('orders',rec);orderView(rec)}})}
function orderText(o){const S=SUP(o.sup);return[(st.settings.name||'Tinda')+' – '+tt('Order','Order'),fdate(o.t),S?tt('To: ','Para kay: ')+S.name:'','------------------------'].filter(Boolean).concat(o.lines.map(l=>'• '+fq(l.qty)+' '+l.base+' '+l.name)).concat(o.note?['','Note: '+o.note]:[]).concat(['',tt('Thank you!','Salamat po!')]).join('\n')}
function orderView(o){const S=SUP(o.sup);
 openSheet('<div class="sh-h"><h2>📝 '+esc(o.supName||tt('Order','Order'))+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+fdate(o.t,true)+' · '+tt(...ORD[o.status])+(o.byName?' · '+esc(o.byName):'')+(o.recvT?' · '+tt('received ','natanggap ')+fdate(o.recvT):'')+'</p>'
 +(o.status==='open'?'<p class="hint">'+tt('Change the quantities if what arrived is different.','Baguhin ang dami kung iba ang dumating.')+'</p>':'')
 +'<div class="list">'+o.lines.map((l,i)=>'<div class="li"><span class="mid"><b>'+esc(l.name)+'</b><small>'+peso(l.cost)+' / '+esc(l.base)+'</small></span>'+(o.status==='open'?'<input type="number" inputmode="decimal" data-rq="'+i+'" value="'+l.qty+'" style="width:84px;min-height:40px">':'<span class="amt">'+fq(l.got!=null?l.got:l.qty)+'</span>')+'</div>').join('')+'</div>'
 +'<div class="tot main"><span>Total</span><span>'+peso(sum(o.lines,l=>(l.cost||0)*(l.got!=null?l.got:l.qty)))+'</span></div>'
 +(o.status==='open'?'<label class="chk"><input type="checkbox" id="ovE" checked> '+tt('Record as expense','Itala bilang gastos')+'</label><label class="chk"><input type="checkbox" id="ovK"> '+tt('Paid from the store\'s cash drawer','Kinuha sa kaha ng tindahan')+'</label><div class="row wrap"><button class="btn sec" id="ovSh">↗ '+tt('Send to supplier','Ipadala sa supplier')+'</button>'+(S&&S.phone?'<button class="btn sec" id="ovSms">📱 SMS</button>':'')+'<button class="btn sec" id="ovEd">✏️</button></div><div class="row" style="margin-top:10px"><button class="btn red" id="ovX">'+tt('Cancel order','Kanselahin')+'</button><button class="btn grow" id="ovR">✅ '+tt('Received','Natanggap')+'</button></div>':'<button class="btn sec full" id="ovSh">↗ '+tt('Share','I-share')+'</button>'),
 el=>{const g=s=>el.querySelector(s);g('#ovSh').onclick=()=>shareText(orderText(o));const sm=g('#ovSms');if(sm)sm.onclick=()=>{location.href='sms:'+S.phone.replace(/[^0-9+]/g,'')+'?body='+encodeURIComponent(orderText(o))};
  const ed=g('#ovEd');if(ed)ed.onclick=()=>orderForm(o);
  const x=g('#ovX');if(x)x.onclick=async()=>{if(!await ask(tt('Cancel this order?','Kanselahin ang order?')))return;o.status='cancelled';await DB.put('orders',o);ordersSheet()};
  const r=g('#ovR');if(r)r.onclick=async()=>{let paid=0;for(const i of el.querySelectorAll('[data-rq]')){const l=o.lines[+i.dataset.rq];l.got=num(i.value);const p=P(l.pid);if(p&&l.got>0){if(l.cost)p.cost=l.cost;if(o.sup)p.sup=o.sup;await moveStock(p,l.got,'restock',{sup:o.sup,paid:l.cost*l.got,ref:o.id})}paid+=(l.cost||0)*l.got}
   o.status='received';o.recvT=Date.now();await DB.put('orders',o);await saveKV('products');
   if(paid>0&&g('#ovE').checked){const e=stamp({id:uid(),t:Date.now(),cat:'Paninda / Restock',amt:paid,note:tt('Order','Order')+(o.supName?' · '+o.supName:''),cash:g('#ovK').checked});st.expenses.push(e);await DB.put('expenses',e)}
   closeSheet();renderAll();toast('✓ '+tt('Stock added','Nadagdagan ang stock'))}})}

/* ========== Barcode labels (EAN-13) ========== */
const EAN_L=['0001101','0011001','0010011','0111101','0100011','0110001','0101111','0111011','0110111','0001011'];
const EAN_G=EAN_L.map(c=>c.split('').reverse().map(b=>b==='1'?'0':'1').join(''));
const EAN_R=EAN_L.map(c=>c.split('').map(b=>b==='1'?'0':'1').join(''));
const EAN_P=['LLLLLL','LLGLGG','LLGGLG','LLGGGL','LGLLGG','LGGLLG','LGGGLL','LGLGLG','LGLGGL','LGGLGL'];
const eanCheck=d12=>{let s=0;for(let i=0;i<12;i++)s+=+d12[i]*(i%2?3:1);return String((10-s%10)%10)};
function eanNorm(c){c=String(c||'').trim();if(/^\d{12}$/.test(c)&&eanCheck('0'+c)===c[11])return'0'+c;if(/^\d{13}$/.test(c)&&eanCheck(c)===c[12])return c;return''}
function newStoreCode(){let c;do{c='20';for(let i=0;i<10;i++)c+=Math.floor(Math.random()*10);c+=eanCheck(c)}while(st.products.some(p=>p.barcode===c));return c}
function ean13Svg(code){const c=eanNorm(code);if(!c)return'';const par=EAN_P[+c[0]];let bits='101';for(let i=1;i<7;i++)bits+=(par[i-1]==='L'?EAN_L:EAN_G)[+c[i]];bits+='01010';for(let i=7;i<13;i++)bits+=EAN_R[+c[i]];bits+='101';
 const guard=i=>i<3||(i>=45&&i<50)||i>=92;let r='';for(let i=0;i<95;i++)if(bits[i]==='1')r+='<rect x="'+(i+11)+'" y="0" width="1" height="'+(guard(i)?54:48)+'"/>';
 const tx=(x,s)=>'<text x="'+x+'" y="62" font-size="10" font-family="monospace" text-anchor="middle">'+s+'</text>';
 return'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 117 64" class="ean" shape-rendering="crispEdges"><rect width="117" height="64" fill="#fff"/><g fill="#000">'+r+'</g>'+tx(5,c[0])+tx(35,c.slice(1,7))+tx(81,c.slice(7))+'</svg>'}
function labelsSheet(){const items=st.products.filter(p=>!p.hide&&!p.ing).sort(nameCmp);const pick={};let size='a4',q='';
 openSheet('<div class="sh-h"><h2>🏷 '+tt('Barcode labels','Barcode label')+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+tt('Pick items and how many labels. Items without a barcode get a store code (starts with 20) that Tinda can scan.','Piliin ang item at ilang label. Ang walang barcode ay bibigyan ng code ng tindahan (nagsisimula sa 20) na kayang i-scan ng Tinda.')+'</p>'
 +'<div class="seg"><button data-sz="a4" aria-pressed="true">'+tt('A4 sticker sheet','A4 sticker sheet')+'</button><button data-sz="roll" aria-pressed="false">'+tt('58mm receipt printer','58mm na printer')+'</button></div>'
 +'<label class="chk"><input type="checkbox" id="lbP" checked> '+tt('Show price','Ipakita ang presyo')+'</label><input type="search" id="lbQ" placeholder="'+tt('Search item','Hanapin ang item')+'"><div class="list" id="lbL" style="margin-top:8px"></div><button class="btn full" id="lbGo">🖨 '+tt('Preview and print','Tingnan at i-print')+'</button>',
 el=>{const L=el.querySelector('#lbL');
  const draw=()=>{const ql=q.toLowerCase();L.innerHTML=items.filter(p=>!ql||p.name.toLowerCase().includes(ql)).map(p=>'<div class="li"><span class="em">'+EM(p.emoji)+'</span><span class="mid"><b>'+esc(p.name)+'</b><small>'+(eanNorm(p.barcode)?esc(p.barcode):p.barcode?tt('barcode not EAN-13, a store code will be added','hindi EAN-13, lalagyan ng code ng tindahan'):tt('no barcode yet','wala pang barcode'))+'</small></span><input type="number" inputmode="numeric" data-lb="'+p.id+'" value="'+(pick[p.id]||'')+'" placeholder="0" style="width:72px;min-height:40px"></div>').join('');
   L.querySelectorAll('[data-lb]').forEach(i=>i.oninput=()=>{const n=Math.min(200,Math.floor(num(i.value)));if(n>0)pick[i.dataset.lb]=n;else delete pick[i.dataset.lb]})};
  el.querySelector('#lbQ').oninput=e=>{q=e.target.value.trim();draw()};draw();
  el.querySelectorAll('[data-sz]').forEach(b=>b.onclick=()=>{size=b.dataset.sz;el.querySelectorAll('[data-sz]').forEach(y=>y.setAttribute('aria-pressed',y===b))});
  el.querySelector('#lbGo').onclick=async()=>{const ids=Object.keys(pick);if(!ids.length){toast(tt('Type how many labels for at least one item','Ilagay kung ilang label sa kahit isang item'));return}const price=el.querySelector('#lbP').checked;
   let made=0;for(const id of ids){const p=P(id);if(!eanNorm(p.barcode)){if(p.barcode&&!await ask(p.name+': '+tt('replace barcode ','palitan ang barcode na ')+p.barcode+tt(' with a printable store code?',' ng code na puwedeng i-print?')))continue;p.barcode=newStoreCode();made++}}if(made)await saveKV('products');
   const one=p=>'<div class="lbl"><b>'+esc(p.name)+'</b>'+(price?'<span>'+peso(p.price)+'</span>':'')+ean13Svg(p.barcode)+'</div>';
   const html=ids.filter(id=>eanNorm(P(id).barcode)).map(id=>one(P(id)).repeat(pick[id])).join('');
   openSheet('<div class="sh-h"><h2>🏷 '+tt('Labels','Label')+'</h2><button class="x" data-act="close">✕</button></div><div id="printArea" class="labels '+size+'">'+html+'</div><div class="row" style="margin-top:12px"><button class="btn sec" id="lbB">‹ '+tt('Back','Bumalik')+'</button><button class="btn grow" id="lbPr">🖨 '+tt('Print','I-print')+'</button></div><p class="hint">'+tt('Tip: in the print window set margins to "None" and scale to 100%.','Tip: sa print window, gawing "None" ang margins at 100% ang scale.')+'</p>',
    e2=>{e2.querySelector('#lbB').onclick=labelsSheet;e2.querySelector('#lbPr').onclick=()=>{document.body.classList.add('pl');window.print()}})}})}
window.addEventListener('afterprint',()=>document.body.classList.remove('pl'));

/* ========== Lock screen, staff, shifts, timecards ========== */
let lockSel='',pinBuf='',pinFails=0,pinWait=0;
function showLock(){const L=$('#lock');L.hidden=false;$('#app').hidden=true;closeSheet();const list=st.staff.filter(s=>s.active!==false);
 if(lockSel&&!list.some(s=>s.id===lockSel))lockSel='';const u=lockSel&&st.staff.find(s=>s.id===lockSel);
 L.innerHTML='<div class="lk"><p class="soft" style="margin:0">'+esc(st.settings.name||'Tinda')+'</p><h2>'+(u?'🔒 '+esc(u.name):tt('Who is using Tinda?','Sino ang gagamit ng Tinda?'))+'</h2>'
 +(u?'<div class="dots">'+[0,1,2,3,4,5].slice(0,u.pl||Math.max(4,pinBuf.length)).map(i=>'<i class="'+(i<pinBuf.length?'on':'')+'"></i>').join('')+'</div><p class="hint" id="lkMsg">'+tt('Enter your PIN','Ilagay ang PIN mo')+'</p><div class="pad">'+[1,2,3,4,5,6,7,8,9,'‹',0,'✓'].map(k=>'<button data-k="'+k+'">'+k+'</button>').join('')+'</div><button class="btn ghost sm" id="lkBack" style="margin-top:12px">'+tt('Not you?','Hindi ikaw?')+'</button>'+(u.role==='owner'?' <button class="btn ghost sm" id="lkForgot" style="margin-top:12px">'+tt('Forgot PIN?','Nakalimutan ang PIN?')+'</button>':'')
  :'<div class="list" style="text-align:left">'+list.sort((a,b)=>(a.role==='owner'?0:1)-(b.role==='owner'?0:1)||a.name.localeCompare(b.name)).map(s=>'<button class="li" data-who="'+s.id+'"><span class="em">'+(s.role==='owner'?'👑':s.role==='manager'?'🧑‍💼':'🧑')+'</span><span class="mid"><b>'+esc(s.name)+'</b><small>'+tt(...ROLES[s.role])+(st.timecards.some(c=>c.sid===s.id&&!c.out)?' · ⏱ '+tt('timed in','naka-time in'):'')+'</small></span><span>›</span></button>').join('')+'</div>')
 +'<p class="made"><button class="btn ghost sm" data-setlang2="'+(lang==='tl'?'en':'tl')+'">'+(lang==='tl'?'English':'Tagalog')+'</button></p></div>';
 L.querySelectorAll('[data-who]').forEach(b=>b.onclick=()=>{lockSel=b.dataset.who;pinBuf='';showLock()});
 const sl=L.querySelector('[data-setlang2]');sl.onclick=()=>{setLang(sl.dataset.setlang2);showLock()};
 const bk=L.querySelector('#lkBack');if(bk)bk.onclick=()=>{lockSel='';pinBuf='';showLock()};
 const fg=L.querySelector('#lkForgot');if(fg)fg.onclick=()=>forgotPin(u);
 L.querySelectorAll('[data-k]').forEach(b=>b.onclick=()=>pinKey(b.dataset.k));}
async function pinKey(k){const u=st.staff.find(x=>x.id===lockSel);if(!u)return;const msg=t=>{const m=$('#lkMsg');if(m)m.textContent=t};
 if(Date.now()<pinWait){msg(tt('Too many tries. Wait ','Sobrang daming mali. Maghintay ng ')+Math.ceil((pinWait-Date.now())/1000)+'s');return}
 if(k==='‹'){pinBuf=pinBuf.slice(0,-1);showLock();return}
 const full=u.pl||6;
 if(k!=='✓'&&pinBuf.length<full){pinBuf+=k;showLock()}
 if(k!=='✓'&&pinBuf.length<full&&!(!u.pl&&pinBuf.length>=4))return;
 if(pinBuf.length<4){if(k==='✓')msg(tt('At least 4 numbers','Kahit 4 na numero'));return}
 const ok=await pinOk(pinBuf,u.salt,u.pin);
 if(ok){const typed=pinBuf;pinFails=0;pinBuf='';lockSel='';setMe(u.id);if(!String(u.pin).startsWith('p2$')){u.pin=await hashPin(typed,u.salt);saveKV('staff')}if(u.role==='owner')Sync.trust(u.id,typed);$('#lock').hidden=true;$('#app').hidden=false;tab=can('sell')?'sell':'more';renderAll();toast(tt('Hi ','Hi ')+u.name+'!');
  if(u.role!=='owner'&&!st.timecards.some(c=>c.sid===u.id&&!c.out))setTimeout(async()=>{if(await ask(tt('Time in now?','Mag-time in na?')))timeInOut()},300);return}
 if(k==='✓'||pinBuf.length>=full){pinFails++;pinBuf='';if(pinFails>=5){pinWait=Date.now()+30000;pinFails=0}showLock();msg(tt('Wrong PIN','Mali ang PIN'));if(navigator.vibrate)navigator.vibrate(120)}}
async function forgotPin(u){const code=await askText(tt('Type the recovery code you wrote down when you turned on PINs','I-type ang recovery code na isinulat mo nang i-on ang PIN'),{input:{max:12}});if(!code)return;
 if(!await pinOk(code.trim().toUpperCase(),u.salt,u.rec)){tell(tt('That recovery code is not correct.','Mali ang recovery code.'));return}
 const p=await askNewPin(u.name);if(!p)return;u.pin=await hashPin(p,u.salt);u.pl=p.length;await saveKV('staff');setMe(u.id);lockSel='';$('#lock').hidden=true;$('#app').hidden=false;renderAll();toast('✓ '+tt('PIN changed','Napalitan ang PIN'))}
function lockNow(){setMe('');lockSel='';showLock()}
function userSheet(){const u=me();if(!u)return;const tc=st.timecards.find(c=>c.sid===u.id&&!c.out);const sh=openShift();
 openSheet('<div class="sh-h"><h2>'+(u.role==='owner'?'👑':'🧑')+' '+esc(u.name)+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+tt(...ROLES[u.role])+(tc?' · ⏱ '+tt('timed in since ','naka-time in mula ')+new Date(tc.in).toLocaleTimeString('en-PH',{hour:'numeric',minute:'2-digit'}):'')+'</p>'
 +'<div class="list"><button class="li" id="usT"><span class="em">⏱</span><span class="mid"><b>'+(tc?tt('Time out','Time out'):tt('Time in','Time in'))+'</b><small>'+tt('For your work hours','Para sa oras ng trabaho mo')+'</small></span><span>›</span></button>'
 +(can('shift')?'<button class="li" data-act="kaha"><span class="em">💰</span><span class="mid"><b>'+(sh?tt('Close shift (cash count)','Isara ang shift (bilang ng kaha)'):tt('Open shift','Buksan ang shift'))+'</b><small>'+(sh?tt('Opened ','Binuksan ')+fdate(sh.openT,true)+' · '+esc(sh.byName||''):tt('Start the cash drawer for this phone','Simulan ang kaha sa phone na ito'))+'</small></span><span>›</span></button>':'')
 +'<button class="li" id="usPin"><span class="em">🔑</span><span class="mid"><b>'+tt('Change my PIN','Palitan ang PIN ko')+'</b></span><span>›</span></button>'
 +'<button class="li" id="usLock"><span class="em">🔒</span><span class="mid"><b>'+tt('Lock / switch user','I-lock / palit ng user')+'</b><small>'+tt('Do this before you leave the phone','Gawin ito bago iwan ang phone')+'</small></span><span>›</span></button></div>',
 el=>{el.querySelector('#usT').onclick=()=>{timeInOut();userSheet()};el.querySelector('#usLock').onclick=lockNow;
  el.querySelector('#usPin').onclick=async()=>{const old=await pinDialog(tt('Your current PIN','Ang kasalukuyang PIN mo'));if(old==null)return;if(!await pinOk(old,u.salt,u.pin)){tell(tt('Wrong PIN','Mali ang PIN'));return}const p=await askNewPin(u.name);if(!p)return;u.pin=await hashPin(p,u.salt);u.pl=p.length;await saveKV('staff');toast('✓ '+tt('PIN changed','Napalitan ang PIN'))}})}
async function timeInOut(){const u=me();if(!u)return;const tc=st.timecards.find(c=>c.sid===u.id&&!c.out);
 if(tc){tc.out=Date.now();await DB.put('timecards',tc);toast('⏱ '+tt('Timed out. Worked ','Time out. Nagtrabaho ng ')+hrs(tc.out-tc.in))}
 else{const c={id:uid(),t:Date.now(),in:Date.now(),sid:u.id,name:u.name,dev:DEV};st.timecards.push(c);await DB.put('timecards',c);toast('⏱ '+tt('Timed in','Naka-time in'))}renderAll()}
const hrs=ms=>{const m=Math.round(ms/60000);return Math.floor(m/60)+'h '+String(m%60).padStart(2,'0')+'m'};
function staffSheet(){if(!staffOn()){openSheet('<div class="sh-h"><h2>👥 '+tt('Cashiers and PINs','Cashier at PIN')+'</h2><button class="x" data-act="close">✕</button></div>'
  +'<p>'+tt('Give each person who uses Tinda their own name and PIN. You will see who made each sale, each shift\'s cash count, and their work hours.','Bigyan ng sariling pangalan at PIN ang bawat gumagamit ng Tinda. Makikita mo kung sino ang nagbenta, ang bilang ng kaha bawat shift, at oras ng trabaho nila.')+'</p><ul class="hint" style="font-size:14px"><li><b>'+tt('Owner','May-ari')+'</b>: '+tt('everything','lahat')+'</li><li><b>Manager</b>: '+tt('selling, items, stock, reports, suppliers. Not settings, staff or backup.','benta, paninda, stock, ulat, supplier. Hindi settings, staff o backup.')+'</li><li><b>Cashier</b>: '+tt('selling, credit, expenses, stock count and own shift. You choose if they can void and give discounts.','benta, utang, gastos, bilang ng stock at sariling shift. Ikaw ang pipili kung puwede silang mag-void at mag-discount.')+'</li></ul>'
  +'<label class="f"><span>'+tt('Your name (owner)','Pangalan mo (may-ari)')+'</span><input type="text" id="owN" maxlength="30" value="'+esc(tt('Owner','May-ari'))+'"></label><button class="btn full" id="owGo">🔑 '+tt('Set my owner PIN','I-set ang PIN ko')+'</button>',
  el=>el.querySelector('#owGo').onclick=async()=>{const name=el.querySelector('#owN').value.trim();if(!name)return;const pin=await askNewPin(name);if(!pin)return;
   const salt=uid()+uid();const rc=Array.from({length:8},()=>'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'[Math.floor(Math.random()*32)]).join('');
   const o={id:uid(),t:Date.now(),name,role:'owner',salt,pin:await hashPin(pin,salt),pl:pin.length,rec:await hashPin(rc,salt),active:true};st.staff.push(o);await saveKV('staff');setMe(o.id);
   openSheet('<div class="sh-h"><h2>✅ '+tt('PIN is on','Naka-on na ang PIN')+'</h2></div><p>'+tt('Write down this recovery code and keep it somewhere safe. You need it if you forget your owner PIN.','Isulat ang recovery code na ito at itago nang mabuti. Kailangan mo ito kapag nakalimutan mo ang PIN mo.')+'</p><p class="big" style="text-align:center;letter-spacing:3px;user-select:all">'+rc+'</p><button class="btn full" id="rcOk">'+tt('I wrote it down','Naisulat ko na')+'</button>',e2=>e2.querySelector('#rcOk').onclick=()=>{renderAll();staffSheet()})});return}
 const list=st.staff.slice().sort((a,b)=>(a.active===false)-(b.active===false)||(a.role==='owner'?0:1)-(b.role==='owner'?0:1)||a.name.localeCompare(b.name));
 openSheet('<div class="sh-h"><h2>👥 '+tt('Staff','Staff')+'</h2><button class="x" data-act="close">✕</button></div><button class="btn full" id="sfAdd">+ '+tt('Add cashier or manager','Magdagdag ng cashier o manager')+'</button>'
 +'<div class="list" style="margin-top:10px">'+list.map(s=>'<button class="li" data-st="'+s.id+'"'+(s.active===false?' style="opacity:.5"':'')+'><span class="em">'+(s.role==='owner'?'👑':s.role==='manager'?'🧑‍💼':'🧑')+'</span><span class="mid"><b>'+esc(s.name)+'</b><small>'+tt(...ROLES[s.role])+(s.role==='cashier'&&s.canVoid?' · '+tt('can void/discount','puwedeng mag-void/discount'):'')+(s.active===false?' · '+tt('inactive','hindi aktibo'):'')+'</small></span><span>›</span></button>').join('')+'</div>'
 +'<label class="f"><span>'+tt('Lock by itself when not used for','Kusang mag-lock kapag hindi nagamit nang')+'</span><select id="sfAL">'+[[1,'1 min'],[5,'5 min'],[15,'15 min'],[30,'30 min'],[0,tt('Never','Hindi kailanman')]].map(o=>'<option value="'+o[0]+'"'+(autoMin()===o[0]?' selected':'')+'>'+o[1]+'</option>').join('')+'</select></label>'
 +'<button class="btn sec full" id="sfTc">⏱ '+tt('Work hours (timecards)','Oras ng trabaho')+'</button><p class="hint">'+tt('PINs stop other people from using the app on this phone. They are saved on the phone, so keep backups.','Pinipigilan ng PIN ang ibang tao na gamitin ang app sa phone na ito. Naka-save ito sa phone, kaya mag-backup.')+'</p>'
 +'<h3 class="red">'+tt('Turn off','I-off')+'</h3><button class="btn red full" id="sfOff">'+tt('Turn off cashiers and PINs','I-off ang cashier at PIN')+'</button>',
 el=>{el.querySelector('#sfAdd').onclick=()=>staffForm();el.querySelectorAll('[data-st]').forEach(b=>b.onclick=()=>staffForm(st.staff.find(s=>s.id===b.dataset.st)));el.querySelector('#sfTc').onclick=()=>timecardsSheet();el.querySelector('#sfAL').onchange=async e=>{st.settings.autolock=+e.target.value;await saveKV('settings')};
  el.querySelector('#sfOff').onclick=async()=>{if(!await ask(tt('Turn off PINs? Anyone with this phone can then use everything. Past cashier records stay.','I-off ang PIN? Magagamit na ng kahit sino ang lahat. Mananatili ang dating record ng cashier.')))return;st.staff.forEach(s=>{if(s.role==='owner')s.active=false});await saveKV('staff');setMe('');closeSheet();renderAll()}})}
function staffForm(s){const isNew=!s;s=s||{role:'cashier',active:true};const owner=s.role==='owner';
 openSheet('<div class="sh-h"><h2>'+(isNew?'+ '+tt('New staff','Bagong staff'):'✏️ '+esc(s.name))+'</h2><button class="x" data-act="close">✕</button></div><label class="f"><span>'+tt('Name','Pangalan')+'</span><input type="text" id="sfN" value="'+esc(s.name)+'" maxlength="30"></label>'
 +(owner?'':'<div class="seg">'+['cashier','manager'].map(r=>'<button data-rl="'+r+'" aria-pressed="'+(s.role===r)+'">'+tt(...ROLES[r])+'</button>').join('')+'</div><label class="chk" id="sfVL"><input type="checkbox" id="sfV" '+(s.canVoid?'checked':'')+'> '+tt('Can void sales and give discounts','Puwedeng mag-void at mag-discount')+'</label>')
 +(isNew?'<label class="f"><span>PIN (4–6 '+tt('digits','numero')+')</span><input type="password" inputmode="numeric" id="sfP" maxlength="6" autocomplete="off"></label><p class="hint">'+tt('Tell the person their PIN privately. They can change it later.','Sabihin nang pribado ang PIN. Puwede nilang palitan ito.')+'</p>':'<button class="btn sec full" id="sfRP">🔑 '+tt('Set a new PIN','Bagong PIN')+'</button>')
 +(!isNew&&!owner?'<label class="chk"><input type="checkbox" id="sfA" '+(s.active!==false?'checked':'')+'> '+tt('Active (can log in)','Aktibo (puwedeng mag-login)')+'</label>':'')
 +'<button class="btn full" id="sfS" style="margin-top:10px">'+tt('Save','I-save')+'</button>',
 el=>{let role=s.role;const vl=el.querySelector('#sfVL');const sv=()=>{if(vl)vl.hidden=role!=='cashier'};sv();
  el.querySelectorAll('[data-rl]').forEach(b=>b.onclick=()=>{role=b.dataset.rl;el.querySelectorAll('[data-rl]').forEach(y=>y.setAttribute('aria-pressed',y===b));sv()});
  const rp=el.querySelector('#sfRP');if(rp)rp.onclick=async()=>{const p=await askNewPin(s.name);if(!p)return;const o=st.staff.find(x=>x.id===s.id);o.pin=await hashPin(p,o.salt);o.pl=p.length;await saveKV('staff');toast('✓ '+tt('PIN changed','Napalitan ang PIN'))};
  el.querySelector('#sfS').onclick=async()=>{const name=el.querySelector('#sfN').value.trim();if(!name){el.querySelector('#sfN').focus();return}
   if(isNew){const pin=el.querySelector('#sfP').value.trim();if(!/^\d{4,6}$/.test(pin)){toast(tt('The PIN must be 4 to 6 numbers.','Dapat 4 hanggang 6 na numero ang PIN.'));return}
    const salt=uid()+uid();st.staff.push({id:uid(),t:Date.now(),name,role,salt,pin:await hashPin(pin,salt),pl:pin.length,canVoid:el.querySelector('#sfV').checked,active:true})}
   else{const o=st.staff.find(x=>x.id===s.id);o.name=name;if(!owner){o.role=role;o.canVoid=el.querySelector('#sfV').checked;o.active=el.querySelector('#sfA').checked}}
   await saveKV('staff');staffSheet()}})}
function timecardsSheet(k){k=k||'week';const now=Date.now(),t0=startOfDay(now),d=new Date(t0);const wd=(d.getDay()+6)%7;
 const R={week:[t0-wd*864e5,now+1],lweek:[t0-(wd+7)*864e5,t0-wd*864e5],month:periodRange('month'),lmonth:periodRange('lmonth')}[k];
 const list=st.timecards.filter(c=>c.in>=R[0]&&c.in<R[1]).sort((a,b)=>b.in-a.in);const by={};list.forEach(c=>{by[c.name]=(by[c.name]||0)+((c.out||now)-c.in)});
 openSheet('<div class="sh-h"><h2>⏱ '+tt('Work hours','Oras ng trabaho')+'</h2><button class="x" data-act="close">✕</button></div><div class="chips">'+[['week',tt('This week','Ngayong linggo')],['lweek',tt('Last week','Nakaraang linggo')],['month',tt('This month','Ngayong buwan')],['lmonth',tt('Last month','Nakaraang buwan')]].map(x=>'<button class="chip" data-tk="'+x[0]+'" aria-pressed="'+(k===x[0])+'">'+x[1]+'</button>').join('')+'</div>'
 +'<div class="card">'+(Object.keys(by).length?Object.entries(by).map(([n,ms])=>'<div class="tot"><span>'+esc(n)+'</span><b>'+hrs(ms)+'</b></div>').join(''):'<p class="soft">—</p>')+'</div>'
 +(list.length?'<div class="list">'+list.map(c=>'<div class="li"><span class="mid"><b>'+esc(c.name)+'</b><small>'+fdate(c.in)+' · '+new Date(c.in).toLocaleTimeString('en-PH',{hour:'numeric',minute:'2-digit'})+' – '+(c.out?new Date(c.out).toLocaleTimeString('en-PH',{hour:'numeric',minute:'2-digit'}):tt('still in','naka-time in pa'))+'</small></span><span class="amt">'+hrs((c.out||now)-c.in)+'</span>'+(!c.out&&can('staff')?'<button class="x" data-tco="'+c.id+'" title="Time out" style="width:40px;height:40px;font-size:15px">⏹</button>':'')+'</div>').join('')+'</div>':'')
 +'<button class="btn sec full" id="tcCsv">⬇ CSV</button>',
 el=>{el.querySelectorAll('[data-tk]').forEach(b=>b.onclick=()=>timecardsSheet(b.dataset.tk));
  el.querySelectorAll('[data-tco]').forEach(b=>b.onclick=async()=>{const c=st.timecards.find(x=>x.id===b.dataset.tco);c.out=Date.now();await DB.put('timecards',c);timecardsSheet(k)});
  el.querySelector('#tcCsv').onclick=()=>csvOut('tinda-timecards',[['Name','Date','Time in','Time out','Hours']].concat(list.slice().reverse().map(c=>[c.name,dayKey(c.in),new Date(c.in).toLocaleTimeString('en-PH'),c.out?new Date(c.out).toLocaleTimeString('en-PH'):'',c.out?Math.round((c.out-c.in)/36e5*100)/100:''])))})}
/* ----- Shifts (one cash drawer per phone) ----- */
function shiftCash(sh){const sales=st.sales.filter(s=>s.sh===sh.id&&!s.void);
 const cashSales=sum(sales,s=>paidBy(s).cash||0);const cashRef=sum(st.refunds.filter(r=>r.sh===sh.id&&r.method==='cash'),r=>r.amt);
 const cashIn=sum(st.credit.filter(e=>e.sh===sh.id&&e.type==='bayad'&&(e.method||'cash')==='cash'),e=>e.amt);
 const cashOut=sum(st.expenses.filter(e=>e.sh===sh.id&&e.cash!==false),e=>e.amt);
 return{cashSales,cashIn,cashOut,cashRef,n:sales.length,total:sum(sales,s=>s.total),expected:sh.start+cashSales+cashIn-cashOut-cashRef}}
function shiftOpenSheet(after){const last=st.shifts.filter(s=>s.dev===DEV&&s.closeT).pop();
 openSheet('<div class="sh-h"><h2>💰 '+tt('Open shift','Buksan ang shift')+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+tt('Count the cash in the drawer before you start selling.','Bilangin ang pera sa kaha bago magsimulang magbenta.')+'</p><label class="f"><span>'+tt('Starting cash (panukli)','Panimulang pera (panukli)')+'</span><input type="number" inputmode="decimal" id="soS" value="'+inC(last?Math.max(0,last.counted-(last.out||0)):(st.settings.startCash||0))+'"></label><button class="btn full" id="soGo">'+tt('Open shift','Buksan ang shift')+'</button>',
 el=>{const i=el.querySelector('#soS');focusSoon(i);el.querySelector('#soGo').onclick=async()=>{const sh={id:uid(),t:Date.now(),openT:Date.now(),dev:DEV,start:toC(i.value)};const u=me();if(u){sh.by=u.id;sh.byName=u.name}st.shifts.push(sh);await DB.put('shifts',sh);toast('✓ '+tt('Shift opened','Bukas na ang shift'));if(after)after();else{closeSheet();renderAll()}}})}
function shiftSheet(){const sh=openShift();const see=can('report');
 if(!sh){if(!see){shiftOpenSheet();return}}
 const c=sh?shiftCash(sh):null;
 const past=st.shifts.filter(s=>s.closeT&&(see||s.dev===DEV)).sort((a,b)=>b.closeT-a.closeT).slice(0,20);
 openSheet('<div class="sh-h"><h2>💰 '+tt('Shift and cash count','Shift at bilang ng kaha')+'</h2><button class="x" data-act="close">✕</button></div>'
 +(sh?'<p class="hint">'+tt('Opened ','Binuksan ')+fdate(sh.openT,true)+(sh.byName?' · '+esc(sh.byName):'')+' · '+c.n+' '+tt('sales','benta')+'</p>'
  +(see?'<div class="tot"><span>'+tt('Starting cash','Panimulang pera')+'</span><b>'+peso(sh.start)+'</b></div><div class="tot"><span>+ '+tt('Cash sales','Cash na benta')+'</span><b>'+peso(c.cashSales)+'</b></div><div class="tot"><span>+ '+tt('Credit payments in cash','Bayad-utang na cash')+'</span><b>'+peso(c.cashIn)+'</b></div><div class="tot"><span>− '+tt('Expenses paid from the drawer','Gastos mula sa kaha')+'</span><b>'+peso(c.cashOut)+'</b></div>'+(c.cashRef?'<div class="tot"><span>− '+tt('Cash refunds','Refund na cash')+'</span><b>'+peso(c.cashRef)+'</b></div>':'')+'<div class="tot main"><span>'+tt('Expected cash','Dapat na laman')+'</span><span>'+peso(c.expected)+'</span></div>':'<p class="hint">'+tt('Count all the cash in the drawer and type the total.','Bilangin ang lahat ng pera sa kaha at i-type ang kabuuan.')+'</p>')
  +'<label class="f"><span>'+tt('Actual cash counted','Aktwal na binilang')+'</span><input type="number" inputmode="decimal" id="scC"></label><div id="scD"></div><label class="f"><span>'+tt('Cash taken out to keep (optional, e.g. deposit)','Perang kinuha para itabi (optional, hal. deposito)')+'</span><input type="number" inputmode="decimal" id="scO"></label><button class="btn full" id="scGo">'+tt('Close shift','Isara ang shift')+'</button>'
  :'<button class="btn full" id="scOpen">'+tt('Open shift','Buksan ang shift')+'</button>')
 +(past.length?'<h3>'+tt('Past shifts','Nakaraang shift')+'</h3><div class="list">'+past.map(s=>{const d=s.counted-s.expected;return'<div class="li"><span class="mid"><b>'+fdate(s.openT,true)+' – '+new Date(s.closeT).toLocaleTimeString('en-PH',{hour:'numeric',minute:'2-digit'})+'</b><small>'+esc([s.byName,s.closedByName&&s.closedByName!==s.byName?'→ '+s.closedByName:''].filter(Boolean).join(' '))+(see?' · '+tt('expected ','dapat ')+peso(s.expected)+' · '+tt('counted ','binilang ')+peso(s.counted):'')+'</small></span>'+(see?'<span class="amt '+(d<0?'red':'green')+'">'+(d===0?'✓':(d>0?'+':'')+peso(d))+'</span>':'')+'</div>'}).join('')+'</div>':''),
 el=>{const o=el.querySelector('#scOpen');if(o)o.onclick=()=>shiftOpenSheet();const go=el.querySelector('#scGo');if(!go)return;const cc=el.querySelector('#scC');focusSoon(cc);
  cc.oninput=()=>{if(!see||cc.value===''){el.querySelector('#scD').innerHTML='';return}const d=toC(cc.value)-c.expected;el.querySelector('#scD').innerHTML='<div class="change'+(d<0?' neg':'')+'"><span>'+(d===0?tt('Exact! 🎉','Eksakto! 🎉'):d<0?tt('Short','Kulang'):tt('Over','Sobra'))+'</span><span>'+peso(Math.abs(d))+'</span></div>'};
  go.onclick=async()=>{if(cc.value===''){cc.focus();return}const x=shiftCash(sh);Object.assign(sh,{closeT:Date.now(),counted:toC(cc.value),expected:x.expected,cashSales:x.cashSales,cashIn:x.cashIn,cashOut:x.cashOut,cashRef:x.cashRef,out:toC(el.querySelector('#scO').value)});const u=me();if(u){sh.closedBy=u.id;sh.closedByName=u.name}
   await DB.put('shifts',sh);st.settings.startCash=Math.max(0,sh.counted-sh.out);await saveKV('settings',true);closeSheet();renderAll();
   toast('✓ '+tt('Shift closed','Sarado na ang shift')+(see?' · '+(sh.counted-sh.expected===0?tt('exact','eksakto'):(sh.counted-sh.expected<0?tt('short ','kulang '):tt('over ','sobra '))+peso(Math.abs(sh.counted-sh.expected))):''))}})}

/* ========== Multi-phone sync (Cloudflare Worker + D1) ==========
   Each change is queued by id and pushed in small batches; other phones pull everything newer than their cursor.
   Stock is never sent as a number: every phone adds up the same stock history and sales. */
const SYNC_URL='';/* set by the deploy workflow, e.g. https://tinda-sync.example.workers.dev */
const SHARED=['name','type','address','phone','footer','loyalty','autolock'];
const Sync={q:{},n:0,snap:{},last:0,busy:false,t:null,err:'',
 on(){return!!(SYNC_URL&&st.settings.sync&&st.settings.sync.token)},
 init(){try{this.q=JSON.parse(localStorage.getItem('tinda-syncq')||'{}');this.snap=JSON.parse(localStorage.getItem('tinda-snap')||'{}')}catch(e){this.q={};this.snap={}}this.n=Math.max(0,...Object.values(this.q).map(Number).filter(isFinite))},
 tick(){this.n=Math.max(this.n+1,Date.now());return this.n},/* queue stamps are the time of the change */
 save(){try{localStorage.setItem('tinda-syncq',JSON.stringify(this.q));localStorage.setItem('tinda-snap',JSON.stringify(this.snap))}catch(e){}},
 key:(k,id)=>k+'|'+id,
 mark(k,id){if(!this.on())return;this.q[this.key(k,id)]=this.tick();this.save();this.soon()},
 gone(k,id){this.mark(k,id)},
 sig(k,o){if(k==='products'){const c=Object.assign({},o);delete c.stock;delete c.sold;return JSON.stringify(c)}return JSON.stringify(o)},
 markList(k){if(!this.on())return;const ids=new Set();for(const o of st[k]){ids.add(o.id);const s=this.sig(k,o);if(this.snap[this.key(k,o.id)]!==s){this.snap[this.key(k,o.id)]=s;this.q[this.key(k,o.id)]=this.tick()}}
  for(const key of Object.keys(this.snap))if(key.startsWith(k+'|')&&!ids.has(key.slice(k.length+1))){delete this.snap[key];this.q[key]=this.tick()}this.save();this.soon()},
 shared(){const o={};SHARED.forEach(k=>o[k]=st.settings[k]==null?'':st.settings[k]);return o},
 markSettings(){if(!this.on())return;const s=JSON.stringify(this.shared());if(this.snap['settings|s']!==s){this.snap['settings|s']=s;this.q['settings|s']=this.tick();this.save();this.soon()}},
 markAll(){RECS.forEach(k=>st[k].forEach(o=>this.q[this.key(k,o.id)]=this.tick()));this.snap={};LISTS.forEach(k=>this.markList(k));this.markSettings();this.save()},
 soon(){clearTimeout(this.t);this.t=setTimeout(()=>this.run(),1500)},
 find(k,id){if(k==='settings')return this.shared();const o=st[k].find(x=>x.id===id);if(!o)return null;if(k==='products'){const c=Object.assign({},o);delete c.sold;return c}return o},
 async api(path,body){const S=st.settings.sync||{};const r=await fetch(SYNC_URL+path,{method:body?'POST':'GET',headers:Object.assign({'content-type':'application/json'},S.token?{authorization:'Bearer '+S.token}:{}),body:body?JSON.stringify(body):undefined});
  let j={};try{j=await r.json()}catch(e){}if(r.status===401&&S.token){this.err='revoked';await this.disconnect(true)}if(!r.ok)throw new Error(j.error||('HTTP '+r.status));return j},
 dot(){const d=$('#syncDot');if(!d)return;d.hidden=!this.on();if(!this.on())return;const pend=Object.keys(this.q).length;d.textContent=this.err?'⚠️':this.busy||pend?'🔄':'☁️';d.title=this.err?tt('Not synced: ','Hindi na-sync: ')+this.err:pend?pend+' '+tt('changes waiting','pagbabagong naghihintay'):tt('Synced','Naka-sync')},
 async run(){if(!this.on()||this.busy)return;if(!navigator.onLine){this.err=tt('offline','offline');this.dot();return}this.busy=true;this.dot();
  try{await this.push();await this.pull();this.err='';this.last=Date.now()}catch(e){this.err=String(e.message||e)}finally{this.busy=false;this.dot()}},
 async push(){for(let guard=0;guard<500;guard++){const keys=Object.keys(this.q).slice(0,150);if(!keys.length)return;const sent={};const recs=[];
   for(const key of keys){const i=key.indexOf('|');const k=key.slice(0,i),id=key.slice(i+1);sent[key]=this.q[key];recs.push({k,id,u:sent[key]>1e12?sent[key]:Date.now(),d:this.find(k,id)})}
   const pr=await this.api('/push',{recs,now:Date.now()});
   if(pr.denied&&pr.denied.length){pr.denied.forEach(x=>{delete this.q[x]});st.settings.sync.cursor=0;toast(tt('Staff and store settings can only be changed by the owner, logged in on this phone while online.','Ang staff at settings ng tindahan ay mababago lang ng may-ari na naka-login sa phone na ito habang online.'))}for(const key of keys)if(this.q[key]===sent[key])delete this.q[key];this.save();this.dot()}},
 async pull(){const S=st.settings.sync;let changed=false,stock=false;
  for(let guard=0;guard<200;guard++){const j=await this.api('/pull?since='+(S.cursor||0));
   for(const r of j.recs||[]){const key=this.key(r.k,r.id);if(this.q[key])continue;changed=true;
    if(r.k==='settings'){if(r.d){SHARED.forEach(k=>{if(r.d[k]!==''||k!=='autolock')st.settings[k]=r.d[k]});this.snap[key]=JSON.stringify(this.shared())}continue}
    if(LISTS.includes(r.k)){const a=st[r.k];const i=a.findIndex(x=>x.id===r.id);if(!r.d){if(i>=0)a.splice(i,1);delete this.snap[key]}else{const o=Object.assign({},r.d);if(r.k==='products'){o.sold=i>=0?a[i].sold||0:0;stock=true}if(i>=0)a[i]=o;else a.push(o);this.snap[key]=this.sig(r.k,o)}continue}
    if(RECS.includes(r.k)){const a=st[r.k];const i=a.findIndex(x=>x.id===r.id);if(!r.d){if(i>=0)a.splice(i,1);await DB.del(r.k,r.id,true)}else{if(i>=0)a[i]=r.d;else a.push(r.d);await DB.put(r.k,r.d,true)}if(r.k==='invlog'||r.k==='sales'||r.k==='refunds')stock=true}}
   S.cursor=j.cursor||S.cursor||0;if(!j.more)break}
  if(changed){RECS.forEach(k=>st[k].sort((a,b)=>a.t-b.t));if(stock)recomputeStock();for(const k of LISTS)await saveKV(k,true);await saveKV('settings',true);this.save();
   const a=document.activeElement;if(st.settings.setup&&!(a&&$('#view').contains(a)&&a.matches('input,textarea,select'))){if(staffOn()&&!me())showLock();else if(!$('#app').hidden)renderAll()}}
  else await saveKV('settings',true)},
 /* after the owner types their PIN, the server marks this phone as an owner phone */
 async trust(id,pin){if(!this.on()||!navigator.onLine)return;try{await this.run();await this.api('/device/trust',{staffId:id,pin})}catch(e){}},
 async disconnect(revoked){const S=st.settings.sync;delete st.settings.sync;this.q={};this.snap={};this.save();await saveKV('settings',true);this.dot();if(revoked)toast(tt('This phone was removed from the online store.','Tinanggal ang phone na ito sa online na tindahan.'));return S}
};
Sync.init();
setInterval(()=>{if(document.visibilityState==='visible')Sync.run()},20000);
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')Sync.run()});
window.addEventListener('online',()=>Sync.run());
function syncSheet(){const S=st.settings.sync;
 if(!SYNC_URL){openSheet('<div class="sh-h"><h2>🔄 '+tt('Use on many phones','Gamitin sa maraming phone')+'</h2><button class="x" data-act="close">✕</button></div><p>'+tt('Coming soon: share one store across several phones with a store PIN.','Malapit na: isang tindahan sa maraming phone gamit ang store PIN.')+'</p>');return}
 if(S&&S.token){const pend=Object.keys(Sync.q).length;
  openSheet('<div class="sh-h"><h2>🔄 '+tt('Online store','Online na tindahan')+'</h2><button class="x" data-act="close">✕</button></div>'
  +'<div class="stat hl" style="margin-bottom:10px"><small>Store ID</small><b style="letter-spacing:1px">'+esc(S.code)+'</b><small>'+tt('Other phones join with this Store ID and the store PIN.','Ang ibang phone ay sasali gamit ang Store ID at store PIN.')+'</small></div>'
  +'<p class="hint">'+(Sync.err?'⚠️ '+esc(Sync.err):Sync.last?'☁️ '+tt('Last synced ','Huling sync ')+new Date(Sync.last).toLocaleTimeString('en-PH',{hour:'numeric',minute:'2-digit'}):'')+(pend?' · '+pend+' '+tt('changes waiting','naghihintay'):'')+'</p>'
  +'<div class="row wrap"><button class="btn grow" id="syNow">🔄 '+tt('Sync now','I-sync ngayon')+'</button><button class="btn sec grow" id="syShare">↗ '+tt('Share Store ID','I-share ang Store ID')+'</button></div>'
  +'<h3>'+tt('Phones','Mga phone')+'</h3><div class="list" id="syDev"><p class="soft" style="padding:12px">…</p></div>'
  +'<button class="btn sec full" id="syPin">🔑 '+tt('Change store PIN','Palitan ang store PIN')+'</button>'
  +'<h3 class="red">'+tt('Leave','Umalis')+'</h3><button class="btn red full" id="syOff">'+tt('Stop syncing this phone','Itigil ang sync sa phone na ito')+'</button><p class="hint">'+tt('Records already on this phone stay here. The online store keeps working for the other phones.','Mananatili sa phone na ito ang records. Tuloy pa rin ang online na tindahan sa ibang phone.')+'</p>'
  +'<button class="btn ghost full" id="syDel" style="color:var(--red)">🗑 '+tt('Delete the online copy of this store','Burahin ang online na kopya ng tindahan')+'</button><p class="hint">'+tt('Removes every record and every phone from the online store. Records on each phone stay on that phone.','Buburahin ang lahat ng records at phone sa online na tindahan. Mananatili ang records sa bawat phone.')+'</p>',
  async el=>{el.querySelector('#syNow').onclick=async()=>{await Sync.run();toast(Sync.err?'⚠️ '+Sync.err:'✓ '+tt('Synced','Na-sync'));syncSheet()};
   el.querySelector('#syShare').onclick=()=>shareText(tt('Join our store in Tinda (asenso.dunong.org/tinda). Store ID: ','Sumali sa tindahan namin sa Tinda (asenso.dunong.org/tinda). Store ID: ')+S.code+tt('. Ask me for the store PIN.','. Itanong sa akin ang store PIN.'));
   el.querySelector('#syPin').onclick=async()=>{const pi={type:'password',mode:'numeric',max:10};const old=await askText(tt('Current store PIN','Kasalukuyang store PIN'),{input:pi});if(!old)return;const n=await askText(tt('New store PIN (6 to 10 numbers)','Bagong store PIN (6 hanggang 10 numero)'),{input:pi});if(!n)return;if(!/^\d{6,10}$/.test(n)){tell(tt('Use 6 to 10 numbers.','Gumamit ng 6 hanggang 10 numero.'));return}
    if(await askText(tt('Type the new store PIN again','I-type ulit ang bagong store PIN'),{input:pi})!==n){tell(tt('The PINs do not match.','Hindi magkapareho ang PIN.'));return}
    try{await Sync.api('/store/pin',{old,pin:n});toast('✓ '+tt('Store PIN changed','Napalitan ang store PIN'))}catch(e){tell(e.message)}};
   el.querySelector('#syDel').onclick=async()=>{const pin=await askText(tt('To delete the online store, type the store PIN','Para burahin ang online na tindahan, i-type ang store PIN'),{input:{type:'password',mode:'numeric',max:10},danger:true,yes:tt('Delete','Burahin')});if(!pin)return;
    try{await Sync.api('/store/delete',{pin});await Sync.disconnect();closeSheet();renderAll();toast('✓ '+tt('Online copy deleted','Nabura ang online na kopya'))}catch(e){tell(e.message)}};
   el.querySelector('#syOff').onclick=async()=>{if(!await ask(tt('Stop syncing this phone?','Itigil ang sync sa phone na ito?')))return;try{await Sync.api('/devices/revoke',{self:true})}catch(e){}await Sync.disconnect();closeSheet();renderAll()};
   try{const j=await Sync.api('/devices');const box=el.querySelector('#syDev');if(!box)return;box.innerHTML=(j.devices||[]).map(d=>'<div class="li"><span class="em">📱</span><span class="mid"><b>'+esc(d.name||'Phone')+(d.me?' · '+tt('this phone','ito'):'')+'</b><small>'+tt('joined ','sumali ')+fdate(d.created)+'</small></span>'+(d.me?'':'<button class="btn red sm" data-rv="'+d.id+'">'+tt('Remove','Alisin')+'</button>')+'</div>').join('');
    box.querySelectorAll('[data-rv]').forEach(b=>b.onclick=async()=>{if(!await ask(tt('Remove this phone? It will stop syncing right away. Use this for a lost phone.','Alisin ang phone? Titigil agad ang sync nito. Gamitin ito sa nawalang phone.')))return;await Sync.api('/devices/revoke',{id:+b.dataset.rv});syncSheet()})}catch(e){const box=el.querySelector('#syDev');if(box)box.innerHTML='<p class="soft" style="padding:12px">'+esc(e.message)+'</p>'}});return}
 openSheet('<div class="sh-h"><h2>🔄 '+tt('Use on many phones','Gamitin sa maraming phone')+'</h2><button class="x" data-act="close">✕</button></div>'
 +'<p>'+tt('Put your store online so all your phones share the same items, sales, utang, stock and cashiers. Each phone still works without internet and syncs when it is back online.','Ilagay online ang tindahan para pareho ang paninda, benta, utang, stock at cashier sa lahat ng phone mo. Gumagana pa rin ang bawat phone kahit walang internet at magsi-sync pagbalik ng internet.')+'</p>'
 +'<label class="f"><span>'+tt('Store PIN (6 to 10 numbers)','Store PIN (6 hanggang 10 numero)')+'</span><input type="password" inputmode="numeric" id="syP" maxlength="10" autocomplete="off"></label><label class="f"><span>'+tt('Type it again','I-type ulit')+'</span><input type="password" inputmode="numeric" id="syP2" maxlength="10" autocomplete="off"></label>'
 +'<p class="hint">'+tt('Only people who know the Store ID and this PIN can add a phone. It is different from the cashier PINs.','Ang may alam lang ng Store ID at PIN na ito ang makakapagdagdag ng phone. Iba ito sa PIN ng cashier.')+'</p><button class="btn full" id="syGo">☁️ '+tt('Put my store online','Ilagay online ang tindahan')+'</button>'
 +'<h3>'+tt('Joining another phone\'s store?','Sasali sa tindahan ng ibang phone?')+'</h3><button class="btn sec full" id="syJoin">'+tt('Join with Store ID','Sumali gamit ang Store ID')+'</button>',
 el=>{el.querySelector('#syJoin').onclick=()=>joinSheet();el.querySelector('#syGo').onclick=async()=>{const p=el.querySelector('#syP').value.trim();if(!/^\d{6,10}$/.test(p)){toast(tt('Use 6 to 10 numbers.','Gumamit ng 6 hanggang 10 numero.'));return}if(p!==el.querySelector('#syP2').value.trim()){toast(tt('The PINs do not match.','Hindi magkapareho ang PIN.'));return}
  const b=el.querySelector('#syGo');b.disabled=true;b.textContent='…';
  try{const j=await Sync.api('/store/create',{name:st.settings.name||'Tinda',pin:p,dev:DEV,devName:devName()});st.settings.sync={code:j.code,token:j.token,cursor:0};await saveKV('settings',true);Sync.markAll();await Sync.run();renderAll();syncSheet();toast('✓ '+tt('Your store is online','Online na ang tindahan mo'))}
  catch(e){b.disabled=false;b.textContent=tt('Put my store online','Ilagay online ang tindahan');tell(tt('Could not connect: ','Hindi maka-connect: ')+e.message)}}})}
const devName=()=>{const u=navigator.userAgent;const m=u.match(/\(([^;)]+);([^;)]+)/);return(/Android/.test(u)?(u.match(/Android[^;]*;\s*([^;)]+)/)||[])[1]||'Android':/iPhone|iPad/.test(u)?(u.match(/iPhone|iPad/)||[])[0]:m?m[1]:'Computer').trim().slice(0,40)};
function joinSheet(){openSheet('<div class="sh-h"><h2>🔄 '+tt('Join a store','Sumali sa tindahan')+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+tt('Get the Store ID and store PIN from the owner.','Kunin ang Store ID at store PIN sa may-ari.')+'</p><label class="f"><span>Store ID</span><input type="text" id="jnC" autocapitalize="none" autocomplete="off" placeholder="alingnena-4821"></label><label class="f"><span>'+tt('Store PIN','Store PIN')+'</span><input type="password" inputmode="numeric" id="jnP" maxlength="10" autocomplete="off"></label>'
 +(st.sales.length||st.products.length?'<p class="hint red">⚠ '+tt('Records now on this phone will be replaced by the store\'s records. Back up first if you need them.','Papalitan ng records ng tindahan ang nasa phone na ito ngayon. Mag-backup muna kung kailangan.')+'</p>':'')+'<button class="btn full" id="jnGo">'+tt('Join','Sumali')+'</button>',
 el=>{focusSoon(el.querySelector('#jnC'));el.querySelector('#jnGo').onclick=async()=>{const code=el.querySelector('#jnC').value.trim().toLowerCase(),pin=el.querySelector('#jnP').value.trim();if(!code||!pin)return;const b=el.querySelector('#jnGo');b.disabled=true;b.textContent='…';
  try{const j=await fetch(SYNC_URL+'/store/join',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({code,pin,dev:DEV,devName:devName()})}).then(async r=>{const x=await r.json().catch(()=>({}));if(!r.ok)throw new Error(x.error||('HTTP '+r.status));return x});
   for(const s of STORES)await DB.clear(s);LISTS.forEach(k=>st[k]=[]);RECS.forEach(k=>st[k]=[]);cart=[];saveCart();Sync.q={};Sync.snap={};Sync.save();setMe('');
   st.settings={setup:true,name:j.name,type:'sari',sync:{code:j.code,token:j.token,cursor:0},created:Date.now()};await saveKV('settings',true);
   await Sync.run();if(Sync.err)throw new Error(Sync.err);closeSheet();toast('✓ '+tt('Joined ','Sumali sa ')+(st.settings.name||''));start()}
  catch(e){b.disabled=false;b.textContent=tt('Join','Sumali');tell(tt('Could not join: ','Hindi makasali: ')+e.message)}}})}

/* ========== Add-ons (modifiers) ========== */
const modsOf=p=>(p.mods||[]).map(id=>st.mods.find(m=>m.id===id)).filter(m=>m&&m.opts&&m.opts.length);
function modPickSheet(p){const us=unitsOf(p),ms=modsOf(p);let ui=0;const pick=new Set();
 openSheet('<div class="sh-h"><h2>'+EM(p.emoji,'')+' '+esc(p.name)+'</h2><button class="x" data-act="close">✕</button></div>'
 +(us.length>1?'<div class="pm" style="grid-template-columns:repeat(auto-fill,minmax(130px,1fr))">'+us.map((u,i)=>'<button data-unit="'+i+'" aria-pressed="'+(i===0)+'">'+esc(u.label)+' · '+peso(u.price)+'</button>').join('')+'</div>':'')
 +ms.map(m=>'<h3>'+esc(m.name)+'</h3><div class="pm" style="grid-template-columns:repeat(auto-fill,minmax(130px,1fr))">'+m.opts.map(o=>'<button data-mo="'+m.id+'|'+o.id+'" aria-pressed="false">'+esc(o.name)+(o.price?' +'+peso(o.price):'')+'</button>').join('')+'</div>').join('')
 +'<button class="btn full" id="mpAdd" style="margin-top:10px"></button>',
 el=>{const chosen=()=>ms.flatMap(m=>m.opts.filter(o=>pick.has(m.id+'|'+o.id)).map(o=>({id:o.id,name:o.name,price:o.price||0})));
  const upd=()=>{el.querySelector('#mpAdd').textContent=tt('Add to sale','Idagdag sa benta')+' · '+peso(us[ui].price+sum(chosen(),o=>o.price))};upd();
  el.querySelectorAll('[data-unit]').forEach(b=>b.onclick=()=>{ui=+b.dataset.unit;el.querySelectorAll('[data-unit]').forEach(y=>y.setAttribute('aria-pressed',y===b));upd()});
  el.querySelectorAll('[data-mo]').forEach(b=>b.onclick=()=>{const k=b.dataset.mo;if(pick.has(k))pick.delete(k);else pick.add(k);b.setAttribute('aria-pressed',pick.has(k));upd()});
  el.querySelector('#mpAdd').onclick=()=>{addToCart(p,us[ui],1,chosen());closeSheet()}})}
function modsSheet(){openSheet('<div class="sh-h"><h2>🧩 Add-ons</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+tt('Groups of choices you can add to an item when selling, like "Extra" (extra rice +₱15, egg +₱12) or "Sugar level". After making a group, open an item and check the group under Add-ons.','Mga grupo ng pagpipilian na puwedeng idagdag sa item habang nagbebenta, gaya ng "Extra" (extra rice +₱15, itlog +₱12) o "Tamis". Pagkagawa ng grupo, buksan ang item at i-check ang grupo sa Add-ons.')+'</p><button class="btn full" id="mdN">+ '+tt('New add-on group','Bagong grupo ng add-on')+'</button>'
 +(st.mods.length?'<div class="list" style="margin-top:10px">'+st.mods.map(m=>'<button class="li" data-md="'+m.id+'"><span class="em">🧩</span><span class="mid"><b>'+esc(m.name)+'</b><small>'+esc(m.opts.map(o=>o.name+(o.price?' +'+peso(o.price):'')).join(', '))+'</small></span><span class="amt"><small>'+st.products.filter(p=>(p.mods||[]).includes(m.id)).length+' item</small></span></button>').join('')+'</div>':''),
 el=>{el.querySelector('#mdN').onclick=()=>modForm();el.querySelectorAll('[data-md]').forEach(b=>b.onclick=()=>modForm(st.mods.find(m=>m.id===b.dataset.md)))})}
function modForm(m){const isNew=!m;m=m?JSON.parse(JSON.stringify(m)):{name:'',opts:[{id:uid(),name:'',price:0}]};
 const row=(o,i)=>'<div class="unit rec" data-or="'+i+'" data-oid="'+o.id+'"><label><small>'+tt('Choice','Pagpipilian')+'</small><input type="text" data-f="name" value="'+esc(o.name)+'" maxlength="30"></label><label><small>'+tt('Added price','Dagdag na presyo')+'</small><input type="number" inputmode="decimal" data-f="price" value="'+inC(o.price)+'" placeholder="0"></label><button type="button" class="x" data-orx="'+i+'">✕</button></div>';
 openSheet('<div class="sh-h"><h2>🧩 '+(isNew?tt('New add-on group','Bagong grupo ng add-on'):tt('Edit add-on group','I-edit ang grupo'))+'</h2><button class="x" data-act="close">✕</button></div><label class="f"><span>'+tt('Group name','Pangalan ng grupo')+'</span><input type="text" id="mfN" value="'+esc(m.name)+'" maxlength="30" placeholder="Extra"></label><div id="mfO"></div><button type="button" class="btn sec sm" id="mfA">+ '+tt('Add choice','Magdagdag ng pagpipilian')+'</button>'
 +(isNew?'':'<p class="hint">'+tt('Used by: ','Gamit ng: ')+esc(st.products.filter(p=>(p.mods||[]).includes(m.id)).map(p=>p.name).join(', ')||'—')+'</p>')
 +'<div class="row" style="margin-top:12px">'+(isNew?'':'<button class="btn red" id="mfD">'+tt('Delete','Burahin')+'</button>')+'<button class="btn grow" id="mfS">'+tt('Save','I-save')+'</button></div>',
 el=>{const g=s=>el.querySelector(s);const read=()=>[...el.querySelectorAll('[data-or]')].map(r=>({id:r.dataset.oid,name:r.querySelector('[data-f=name]').value.trim(),price:Math.max(0,toC(r.querySelector('[data-f=price]').value))}));
  const draw=()=>{g('#mfO').innerHTML=m.opts.map(row).join('');el.querySelectorAll('[data-orx]').forEach(x=>x.onclick=()=>{m.opts=read();m.opts.splice(+x.dataset.orx,1);draw()})};draw();if(isNew)focusSoon(g('#mfN'));
  g('#mfA').onclick=()=>{m.opts=read();m.opts.push({id:uid(),name:'',price:0});draw();el.querySelector('[data-or="'+(m.opts.length-1)+'"] input').focus()};
  g('#mfS').onclick=async()=>{const name=g('#mfN').value.trim();const opts=read().filter(o=>o.name);if(!name){g('#mfN').focus();return}if(!opts.length){toast(tt('Add at least one choice','Maglagay ng kahit isang pagpipilian'));return}
   if(isNew)st.mods.push({id:uid(),t:Date.now(),name,opts});else Object.assign(st.mods.find(x=>x.id===m.id),{name,opts});await saveKV('mods');modsSheet()};
  const d=g('#mfD');if(d)d.onclick=async()=>{if(!await ask(tt('Delete this add-on group? Past sales are not changed.','Burahin ang grupong ito? Hindi mababago ang dating benta.')))return;st.mods=st.mods.filter(x=>x.id!==m.id);st.products.forEach(p=>{if(p.mods)p.mods=p.mods.filter(x=>x!==m.id)});await saveKV('mods');await saveKV('products');modsSheet()}})}

/* ========== Open tickets (saved orders) ========== */
let curTicket='';try{curTicket=localStorage.getItem('tinda-ticket')||''}catch(e){}
const setTicket=id=>{curTicket=id||'';try{localStorage.setItem('tinda-ticket',curTicket)}catch(e){}};
const TK=id=>st.tickets.find(t=>t.id===id);
const tkTotal=t=>sum(t.items,c=>c.price*c.qty);
async function saveTicket(name){let t=TK(curTicket);if(!t){t=stamp({id:uid(),t:Date.now(),name:name||tt('Ticket','Ticket')});delete t.sh;st.tickets.push(t);setTicket(t.id)}else if(name)t.name=name;
 Object.assign(t,{items:JSON.parse(JSON.stringify(cart)),note:order.note||'',otype:order.otype||'',cid:order.cid||'',u:Date.now()});await DB.put('tickets',t);return t}
function unloadCart(){cart=[];saveCart();setTicket('');order=newOrder(order.otype)}
async function ticketSave(){if(!cart.length)return;
 if(TK(curTicket)){const t=await saveTicket();unloadCart();closeSheet();renderAll();toast('🧾 '+tt('Saved: ','Na-save: ')+t.name);return}
 const used=new Set(st.tickets.map(t=>t.name));const sug=[];for(let i=1;sug.length<8&&i<40;i++){const n=(isCar()?'Table ':tt('Order ','Order '))+i;if(!used.has(n))sug.push(n)}
 openSheet('<div class="sh-h"><h2>🧾 '+tt('Save as open ticket','I-save bilang open ticket')+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+tt('The order is kept so the customer can add more and pay later. Stock is deducted when it is paid.','Itatago ang order para makapagdagdag pa ang customer at magbayad mamaya. Mababawas ang stock kapag nabayaran.')+'</p><label class="f"><span>'+tt('Name (table, customer or order no.)','Pangalan (mesa, customer o order no.)')+'</span><input type="text" id="tkN" maxlength="30"></label><div class="quick">'+sug.map(n=>'<button data-tn="'+esc(n)+'">'+esc(n)+'</button>').join('')+'</div><button class="btn full" id="tkS">'+tt('Save ticket','I-save ang ticket')+'</button>',
 el=>{const n=el.querySelector('#tkN');focusSoon(n);const go=async name=>{name=(name||'').trim();if(!name){n.focus();return}setTicket('');const t=await saveTicket(name);unloadCart();closeSheet();renderAll();toast('🧾 '+tt('Saved: ','Na-save: ')+t.name)};
  el.querySelectorAll('[data-tn]').forEach(b=>b.onclick=()=>go(b.dataset.tn));el.querySelector('#tkS').onclick=()=>go(n.value)})}
function ticketsSheet(){const list=st.tickets.slice().sort((a,b)=>a.t-b.t);
 openSheet('<div class="sh-h"><h2>🧾 '+tt('Open tickets','Mga open ticket')+'</h2><button class="x" data-act="close">✕</button></div>'
 +(list.length?'<div class="list">'+list.map(t=>'<div class="li"><button data-tk="'+t.id+'" style="all:unset;cursor:pointer;flex:1;display:block"><b>'+esc(t.name)+(t.id===curTicket?' · '+tt('open now','bukas ngayon'):'')+'</b><small style="display:block;color:var(--soft);font-size:13px">'+esc(t.items.map(i=>fq(i.qty)+'× '+i.name).join(', ').slice(0,70))+'</small><small style="display:block;color:var(--soft);font-size:13px">'+fdate(t.t,true)+(t.byName?' · '+esc(t.byName):'')+'</small></button><span class="amt">'+peso(tkTotal(t))+'</span>'+(list.length>1?'<button class="x" data-tkm="'+t.id+'" title="'+tt('Merge','Pagsamahin')+'" style="width:40px;height:40px;font-size:15px">🔗</button>':'')+(can('void')?'<button class="x" data-tkx="'+t.id+'" title="'+tt('Delete','Burahin')+'" style="width:40px;height:40px;font-size:15px">🗑</button>':'')+'</div>').join('')+'</div><p class="hint">'+tt('Tap a ticket to open it, add items or take payment. 🔗 joins it into another ticket.','Pindutin ang ticket para buksan, magdagdag o maningil. 🔗 para isama sa ibang ticket.')+'</p>'
  :'<div class="empty"><div class="em">🧾</div><p>'+tt('No open tickets. Add items to a sale, then tap "Save ticket" to keep it for later.','Walang open ticket. Maglagay ng item sa benta, tapos pindutin ang "I-save ang ticket" para itabi muna.')+'</p></div>'),
 el=>{el.querySelectorAll('[data-tk]').forEach(b=>b.onclick=()=>openTicket(b.dataset.tk));
  el.querySelectorAll('[data-tkm]').forEach(b=>b.onclick=()=>mergeSheet(b.dataset.tkm));
  el.querySelectorAll('[data-tkx]').forEach(b=>b.onclick=async()=>{const t=TK(b.dataset.tkx);if(!await ask(tt('Delete ticket "','Burahin ang ticket na "')+t.name+'"?'))return;st.tickets=st.tickets.filter(x=>x.id!==t.id);await DB.del('tickets',t.id);if(curTicket===t.id)unloadCart();renderAll();ticketsSheet()})})}
async function openTicket(id){if(id===curTicket){closeSheet();checkoutSheet();return}
 if(cart.length){if(TK(curTicket))await saveTicket();else{toast(tt('Finish or save the current sale first','Tapusin o i-save muna ang kasalukuyang benta'));return}}
 const t=TK(id);if(!t)return;cart=JSON.parse(JSON.stringify(t.items));saveCart();setTicket(id);order=newOrder(t.otype||order.otype);order.note=t.note||'';order.cid=t.cid||'';closeSheet();tab='sell';renderAll()}
function mergeSheet(id){const t=TK(id);const others=st.tickets.filter(x=>x.id!==id);
 openSheet('<div class="sh-h"><h2>🔗 '+tt('Merge ','Isama ang ')+esc(t.name)+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+tt('Choose the ticket to move these items into.','Piliin ang ticket na paglilipatan ng mga item.')+'</p><div class="list">'+others.map(o=>'<button class="li" data-mg="'+o.id+'"><span class="mid"><b>'+esc(o.name)+'</b></span><span class="amt">'+peso(tkTotal(o))+'</span></button>').join('')+'</div>',
 el=>el.querySelectorAll('[data-mg]').forEach(b=>b.onclick=async()=>{if(TK(curTicket)){await saveTicket();unloadCart()}const a=TK(id),o=TK(b.dataset.mg);if(!a||!o)return;
  a.items.forEach(c=>{const ex=o.items.find(x=>x.key===c.key&&x.price===c.price);if(ex)ex.qty=r2(ex.qty+c.qty);else o.items.push(c)});o.note=[o.note,a.note].filter(Boolean).join(' / ');o.u=Date.now();
  st.tickets=st.tickets.filter(x=>x.id!==id);await DB.put('tickets',o);await DB.del('tickets',id);renderAll();ticketsSheet();toast('🔗 '+tt('Merged into ','Naisama sa ')+o.name)}))}
function splitSheet(){const t=TK(curTicket);if(!t)return;
 openSheet('<div class="sh-h"><h2>✂️ '+tt('Split ticket','Hatiin ang ticket')+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+tt('Type how many of each item to move to a new ticket, for example when people at one table pay separately.','I-type kung ilan sa bawat item ang ililipat sa bagong ticket, halimbawa kapag hiwalay magbabayad ang magkasama sa mesa.')+'</p><div class="list">'+cart.map((c,i)=>'<div class="li"><span class="mid"><b>'+esc(c.name)+(c.label?' · '+esc(c.label):'')+'</b><small>'+fq(c.qty)+' × '+peso(c.price)+'</small></span><input type="number" inputmode="decimal" data-sp="'+i+'" placeholder="0" min="0" max="'+c.qty+'" style="width:76px;min-height:40px"></div>').join('')+'</div><button class="btn full" id="spGo">'+tt('Move to a new ticket','Ilipat sa bagong ticket')+'</button>',
 el=>el.querySelector('#spGo').onclick=async()=>{const q=cart.map((c,i)=>Math.max(0,Math.min(c.qty,num(el.querySelector('[data-sp="'+i+'"]').value))));
  if(!q.some(x=>x>0))return;if(cart.every((c,i)=>q[i]>=c.qty)){toast(tt('Leave at least one item on this ticket','Mag-iwan ng kahit isang item sa ticket na ito'));return}
  const moved=cart.map((c,i)=>Object.assign({},c,{qty:q[i]})).filter(c=>c.qty>0);cart.forEach((c,i)=>c.qty=r2(c.qty-q[i]));cart=cart.filter(c=>c.qty>0);saveCart();await saveTicket();
  let n=2;while(st.tickets.some(x=>x.name===t.name+' ('+n+')'))n++;const nt=stamp({id:uid(),t:Date.now(),name:t.name+' ('+n+')',items:moved,note:'',otype:t.otype||'',cid:'',u:Date.now()});delete nt.sh;st.tickets.push(nt);await DB.put('tickets',nt);
  renderAll();checkoutSheet();toast('✂️ '+tt('New ticket: ','Bagong ticket: ')+nt.name)})}

/* ========== Refunds and returns ========== */
function refundSheet(s){const ratio=s.sub?Math.max(0,(s.total-(s.fee||0))/s.sub):1;const left=s.items.map((it,i)=>r2(it.qty-refundedQty(s,i)));
 const maxAmt=s.total-sum(refundsOf(s.id),r=>r.amt);
 if(!left.some(q=>q>0)||maxAmt<=0){toast(tt('Everything in this sale was already refunded','Na-refund na ang lahat sa bentang ito'));return}
 const owes=s.cid&&balance(s.cid)>0;const meths=['cash','gcash','maya','bank','other'].concat(s.cid&&C(s.cid)?['utang']:[]);
 let method=s.pays?'cash':s.pay==='utang'?(owes?'utang':'cash'):meths.includes(s.pay)?s.pay:'cash';let touched=false;
 openSheet('<div class="sh-h"><h2>↩ '+tt('Refund / return','Refund / balik')+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+tt('Type how many of each item the customer is returning.','I-type kung ilan sa bawat item ang ibinabalik ng customer.')+'</p>'
 +'<div class="list">'+s.items.map((it,i)=>left[i]>0?'<div class="li"><span class="mid"><b>'+esc(it.name)+(it.label?' · '+esc(it.label):'')+'</b><small>'+tt('can refund ','puwedeng i-refund ')+fq(left[i])+' × '+peso(Math.round(it.price*ratio))+'</small></span><input type="number" inputmode="decimal" data-rf="'+i+'" placeholder="0" style="width:76px;min-height:40px"></div>':'').join('')+'</div>'
 +'<button class="btn sec sm" id="rfAll">'+tt('Refund everything','I-refund lahat')+'</button>'
 +'<label class="chk"><input type="checkbox" id="rfSt" checked> '+tt('Put the items back in stock (uncheck if damaged or spoiled)','Ibalik ang item sa stock (alisin ang check kung sira o panis)')+'</label>'
 +'<span class="hint" style="display:block;font-weight:600">'+tt('Give the money back as','Paano ibabalik ang pera')+'</span><div class="pm" id="rfM"></div>'
 +'<label class="f"><span>'+tt('Amount to refund','Halagang ire-refund')+'</span><input type="number" inputmode="decimal" id="rfA"></label><label class="f"><span>'+tt('Reason (optional)','Dahilan (optional)')+'</span><input type="text" id="rfR" maxlength="80"></label><button class="btn full" id="rfS">↩ '+tt('Save refund','I-save ang refund')+'</button>',
 el=>{const g=x=>el.querySelector(x);const qty=i=>{const inp=g('[data-rf="'+i+'"]');return inp?Math.max(0,Math.min(left[i],num(inp.value))):0};
  const calc=()=>Math.min(maxAmt,Math.round(s.items.reduce((a,it,i)=>a+it.price*qty(i)*ratio,0)));
  const upd=()=>{if(!touched)g('#rfA').value=inC(calc())};
  const dm=()=>{g('#rfM').innerHTML=meths.map(k=>'<button data-m="'+k+'" aria-pressed="'+(k===method)+'">'+(k==='utang'?tt('Deduct from utang','Ibawas sa utang'):payName(k))+'</button>').join('');el.querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{method=b.dataset.m;dm()})};dm();
  el.querySelectorAll('[data-rf]').forEach(i=>i.oninput=upd);g('#rfA').oninput=()=>touched=true;
  g('#rfAll').onclick=()=>{el.querySelectorAll('[data-rf]').forEach(i=>i.value=left[+i.dataset.rf]);touched=false;upd()};
  g('#rfS').onclick=async()=>{const amt=Math.min(maxAmt,toC(g('#rfA').value));const restock=g('#rfSt').checked;const items=[];
   s.items.forEach((it,i)=>{const q=qty(i);if(q<=0)return;const p=it.pid&&P(it.pid);const mv=!restock?[]:it.mv?it.mv.map(([id,x])=>[id,r2(x*q/it.qty)]):(p&&p.track?[[p.id,r2(q*(it.base||1))]]:[]);items.push({i,pid:it.pid,name:it.name,label:it.label,qty:q,price:it.price,cost:it.cost||0,mv})});
   if(!items.length){toast(tt('Type how many to refund','I-type kung ilan ang ire-refund'));return}if(amt<=0&&!await ask(tt('Refund amount is ₱0. Continue?','₱0 ang refund. Ituloy?')))return;
   items.forEach(x=>{const p=x.pid&&P(x.pid);if(p)p.sold=Math.max(0,(p.sold||0)-x.qty);applyMoves(x.mv,1)});
   const rec=stamp({id:uid(),t:Date.now(),saleId:s.id,cid:s.cid||'',items,amt,method,restock,reason:g('#rfR').value.trim(),dev:DEV,pb:s.pe&&s.total?Math.floor(s.pe*amt/s.total):0});
   st.refunds.push(rec);await DB.put('refunds',rec);await saveKV('products',true);
   if(method==='utang'&&amt>0){const e=stamp({id:uid(),t:rec.t,cid:s.cid,type:'bayad',amt,method:'refund',refundId:rec.id,saleId:s.id,note:tt('Refund','Refund')});st.credit.push(e);await DB.put('credit',e)}
   renderAll();receiptSheet(s);toast('↩ '+tt('Refunded ','Na-refund ang ')+peso(amt))}})}

/* ========== Import from Loyverse or CSV ========== */
function parseCSV(txt){txt=txt.replace(/^﻿/,'');const nl=txt.indexOf('\n');const first=nl>0?txt.slice(0,nl):txt;const cnt=d=>first.split(d).length;const d=cnt(';')>cnt(',')?';':cnt('\t')>cnt(',')?'\t':',';
 const rows=[];let row=[],cur='',q=false;for(let i=0;i<txt.length;i++){const c=txt[i];if(q){if(c==='"'){if(txt[i+1]==='"'){cur+='"';i++}else q=false}else cur+=c}else if(c==='"')q=true;else if(c===d){row.push(cur);cur=''}else if(c==='\n'){row.push(cur);rows.push(row);row=[];cur=''}else if(c!=='\r')cur+=c}
 if(cur!==''||row.length){row.push(cur);rows.push(row)}return rows.filter(r=>r.some(x=>x.trim()!==''))}
function csvKind(rows){const H=rows[0].map(h=>h.trim().toLowerCase());const has=re=>H.some(h=>re.test(h));
 if(has(/price|presyo|^sku$|^handle$/))return'items';if(has(/name|pangalan/)&&has(/phone|mobile|e-?mail|points|customer/))return'customers';return''}
function csvStores(rows){return[...new Set(rows[0].map(h=>(h.match(/\[(.+)\]\s*$/)||[])[1]).filter(Boolean))]}
function mapItems(rows,store){const H=rows[0].map(h=>h.trim());const col=re=>H.findIndex(h=>re.test(h));const scol=re=>H.findIndex(h=>re.test(h)&&(!store||h.indexOf('['+store+']')>=0||h.indexOf('[')<0));
 const c={name:col(/^(item )?name$|^pangalan$/i),vcol:col(/^variant( name)?$/i),sku:col(/^sku$/i),handle:col(/^handle$/i),cat:col(/^category$|^kategorya$/i),cost:col(/^cost$|^puhunan$/i),bar:col(/^barcode$/i),w:col(/sold by weight/i),track:col(/^track stock$/i),unit:col(/^unit$/i),
  pS:H.findIndex(h=>/^price\s*\[/i.test(h)&&(!store||h.indexOf('['+store+']')>=0)),pD:col(/^(default |selling )?price$|^presyo$/i),stock:scol(/^in stock|^stock$/i),low:scol(/^low stock/i),avail:scol(/^available for sale/i),iSku:col(/sku of included item/i),iQty:col(/quantity of included item/i)};
 const opts=H.map((h,i)=>/^option \d value$/i.test(h)?i:-1).filter(i=>i>=0);const v=(r,i)=>i>=0&&r[i]!=null?String(r[i]).trim():'';const yes=x=>/^(y|yes|true|1)$/i.test(x);
 const items=[];let last=null;
 for(const r of rows.slice(1)){let name=v(r,c.name);const sku=v(r,c.sku),handle=v(r,c.handle),inc=v(r,c.iSku);let ov=opts.map(i=>v(r,i)).filter(Boolean).join(' / ');const vv=v(r,c.vcol);
  const isComp=inc&&last&&(!name||(sku&&sku===last.sku));
  if(!isComp){if(!name&&last&&handle&&handle===last.handle&&ov)name=last.baseName;if(!name)continue;
   const pr=v(r,c.pS)||v(r,c.pD);const stock=v(r,c.stock);
   if(vv&&!ov)ov=vv;const vh=ov?(handle||'name:'+name.toLowerCase()):'';
   last={sku,handle,vh,baseName:name,name:ov?vName(name,ov):name,vn:ov,cat:v(r,c.cat),price:/variable/i.test(pr)?0:Math.max(0,toC(pr)),cost:Math.max(0,toC(v(r,c.cost))),barcode:v(r,c.bar),track:c.track>=0?yes(v(r,c.track)):stock!=='',stock:num(stock),low:num(v(r,c.low)),base:yes(v(r,c.w))?'kg':(v(r,c.unit)||'pc'),avail:c.avail<0||!/^(n|no|false|0)$/i.test(v(r,c.avail)),comps:[]};items.push(last)}
  if(inc&&last)last.comps.push({sku:inc,qty:num(v(r,c.iQty))||1})}
 return items}
function mapCustomers(rows){const H=rows[0].map(h=>h.trim());const col=re=>H.findIndex(h=>re.test(h));const v=(r,i)=>i>=0&&r[i]!=null?String(r[i]).trim():'';
 const c={name:col(/customer name|^name$|^full name$|^pangalan$/i),first:col(/^first name$/i),lastn:col(/^last name$/i),phone:col(/phone|mobile|contact/i),email:col(/e-?mail/i),note:col(/^note/i),pts:col(/points/i),code:col(/customer code/i)};
 return rows.slice(1).map(r=>({name:v(r,c.name)||[v(r,c.first),v(r,c.lastn)].filter(Boolean).join(' '),phone:v(r,c.phone),note:[v(r,c.note),v(r,c.email),v(r,c.code)].filter(Boolean).join(' · ').slice(0,100),pts:Math.max(0,Math.round(num(v(r,c.pts))*100))})).filter(x=>x.name)}
function importSheet(){openSheet('<div class="sh-h"><h2>📥 '+tt('Import from Loyverse or CSV','Mag-import mula sa Loyverse o CSV')+'</h2><button class="x" data-act="close">✕</button></div>'
 +'<p>'+tt('Bring your items, stock and customers into Tinda without typing them again.','Ilipat ang paninda, stock at mga suki sa Tinda nang hindi na tina-type ulit.')+'</p>'
 +'<h3>'+tt('From Loyverse','Mula sa Loyverse')+'</h3><ol class="hint" style="font-size:14px;padding-left:1.3em"><li>'+tt('On a computer or phone browser, log in to the Loyverse Back Office (r.loyverse.com).','Sa browser ng computer o phone, mag-login sa Loyverse Back Office (r.loyverse.com).')+'</li><li>'+tt('Go to Items › Item list and tap Export. For customers, go to Customers and tap Export.','Pumunta sa Items › Item list at pindutin ang Export. Para sa suki, pumunta sa Customers at pindutin ang Export.')+'</li><li>'+tt('Choose the downloaded CSV file below. Import items first, then customers.','Piliin sa ibaba ang na-download na CSV file. Unahin ang items, tapos ang customers.')+'</li></ol>'
 +'<h3>'+tt('From Excel or Google Sheets','Mula sa Excel o Google Sheets')+'</h3><p class="hint">'+tt('Use our template, fill it in and save it as CSV.','Gamitin ang template namin, punan at i-save bilang CSV.')+' <a href="#" class="green" id="imT">'+tt('Download items template','I-download ang template ng items')+'</a> · <a href="#" class="green" id="imTC">'+tt('customers template','template ng suki')+'</a></p>'
 +'<input type="file" id="imF" accept=".csv,text/csv,text/plain" hidden><button class="btn full" id="imGo">📂 '+tt('Choose CSV file','Pumili ng CSV file')+'</button><p class="hint">'+tt('The file is read on this phone only. Sales history from Loyverse is not imported.','Sa phone na ito lang binabasa ang file. Hindi kasama ang sales history ng Loyverse.')+'</p>',
 el=>{el.querySelector('#imT').onclick=e=>{e.preventDefault();dl('tinda-items-template.csv','﻿Name,Variant,Category,Price,Cost,Stock,Low stock,Barcode,Unit\r\nKape 3-in-1,,Kape,12,9.50,50,10,,pc\r\nBigas,,Pagkain,58,52,25,5,,kilo\r\nHalo-Halo,Ube,Merienda,70,35,,,,cup\r\nHalo-Halo,Choco,Merienda,65,32,,,,cup\r\n','text/csv')};
  el.querySelector('#imTC').onclick=e=>{e.preventDefault();dl('tinda-customers-template.csv','﻿Name,Phone,Note,Points\r\nAling Maria,09171234567,Nagbabayad tuwing a-15,0\r\n','text/csv')};
  const f=el.querySelector('#imF');el.querySelector('#imGo').onclick=()=>{f.value='';f.click()};
  f.onchange=async()=>{const file=f.files[0];if(!file)return;let rows;try{rows=parseCSV(await file.text())}catch(e){rows=[]}
   const kind=rows.length>1?csvKind(rows):'';if(!kind){tell(tt('This file does not look like an items or customers list. The first row must have column names like Name and Price.','Mukhang hindi listahan ng items o suki ang file na ito. Dapat may pangalan ng column sa unang hilera, gaya ng Name at Price.'));return}
   if(kind==='items')importItemsPreview(rows,file.name);else importCustPreview(rows,file.name)}})}
const findDup=it=>st.products.find(p=>(it.barcode&&p.barcode===it.barcode)||(it.sku&&p.sku===it.sku)||p.name.trim().toLowerCase()===it.name.toLowerCase());
function importItemsPreview(rows,fname,store){const stores=csvStores(rows);store=store||stores[0]||'';const items=mapItems(rows,store);const dups=items.filter(findDup).length;const noPrice=items.filter(i=>!i.price&&!i.comps.length).length;
 openSheet('<div class="sh-h"><h2>📥 '+tt('Import items','Mag-import ng items')+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+esc(fname)+'</p>'
 +(stores.length>1?'<label class="f"><span>'+tt('Which store\'s prices and stock?','Presyo at stock ng aling tindahan?')+'</span><select id="ipS">'+stores.map(s=>'<option'+(s===store?' selected':'')+'>'+esc(s)+'</option>').join('')+'</select></label>':'')
 +'<div class="stats"><div class="stat hl"><small>'+tt('Items found','Nakitang item')+'</small><b>'+items.length+'</b></div><div class="stat"><small>'+tt('Already in Tinda','Nasa Tinda na')+'</small><b>'+dups+'</b></div><div class="stat"><small>'+tt('With stock count','May bilang ng stock')+'</small><b>'+items.filter(i=>i.track).length+'</b></div><div class="stat"><small>'+tt('With recipe (composite)','May recipe (composite)')+'</small><b>'+items.filter(i=>i.comps.length).length+'</b></div></div>'
 +(noPrice?'<p class="hint">⚠ '+noPrice+' '+tt('items have no fixed price. They are imported at ₱0, so set their price after.','item ang walang takdang presyo. ₱0 ang import nila, kaya ilagay ang presyo pagkatapos.')+'</p>':'')
 +'<div class="list" style="max-height:220px;overflow:auto">'+items.slice(0,60).map(i=>'<div class="li"><span class="mid"><b>'+esc(i.name)+'</b><small>'+esc([i.cat,i.track?'stock '+fq(i.stock):'',findDup(i)?tt('already in Tinda','nasa Tinda na'):''].filter(Boolean).join(' · '))+'</small></span><span class="amt">'+peso(i.price)+'</span></div>').join('')+'</div>'+(items.length>60?'<p class="hint">+'+(items.length-60)+' '+tt('more','pa')+'</p>':'')
 +(dups?'<label class="chk"><input type="checkbox" id="ipU"> '+tt('Update price, cost and category of items already in Tinda (stock is not changed)','I-update ang presyo, puhunan at kategorya ng item na nasa Tinda na (hindi gagalawin ang stock)')+'</label>':'')
 +'<button class="btn full" id="ipGo"'+(items.length?'':' disabled')+'>'+tt('Import ','I-import ang ')+items.length+' '+tt(items.length===1?'item':'items','item')+'</button>',
 el=>{const s=el.querySelector('#ipS');if(s)s.onchange=()=>importItemsPreview(rows,fname,s.value);
  el.querySelector('#ipGo').onclick=async()=>{const b=el.querySelector('#ipGo');b.disabled=true;b.textContent='…';const upd=el.querySelector('#ipU')&&el.querySelector('#ipU').checked;let added=0,updated=0,skipped=0;const bySku={};const usedAsComp=new Set(items.flatMap(i=>i.comps.map(c=>c.sku)));
   /* rows that are variants of one item (same Loyverse handle, or same name with a Variant column) share one group */
   const vgBy={};items.forEach(it=>{const ex=it.vh&&findDup(it);if(ex&&ex.vg)vgBy[it.vh]=ex.vg});const grp=(o,it)=>{if(!it.vh||o.ing)return;o.vg=vgBy[it.vh]||(vgBy[it.vh]=uid());o.vgn=it.baseName.slice(0,50);o.vn=it.vn.slice(0,30);o.name=vName(o.vgn,o.vn)};
   for(const it of items){const ex=findDup(it);if(ex){if(it.sku)bySku[it.sku]=ex;if(upd){if(it.price)ex.price=it.price;if(it.cost)ex.cost=it.cost;if(it.cat)ex.cat=it.cat;if(it.sku&&!ex.sku)ex.sku=it.sku;if(!ex.vg)grp(ex,it);updated++}else skipped++;continue}
    const comp=it.comps.length>0;const o={id:uid(),t:Date.now(),sold:0,stock:0,name:it.name.slice(0,50),emoji:'🛒',cat:it.cat.slice(0,30),price:it.price,cost:it.cost,base:it.base.slice(0,20),units:[],track:comp?false:it.track,low:it.low,barcode:it.barcode&&!st.products.some(p=>p.barcode===it.barcode)?it.barcode:'',menu:false,ing:!it.price&&usedAsComp.has(it.sku),hide:!it.avail&&!usedAsComp.has(it.sku),recipe:[],sku:it.sku,_c:it.comps};grp(o,it);
    st.products.push(o);if(it.sku)bySku[it.sku]=o;added++;if(o.track&&it.stock){const e={id:uid(),t:Date.now(),pid:o.id,name:o.name,qty:r2(it.stock),type:'start',cost:o.cost};o.stock=e.qty;st.invlog.push(e);await DB.put('invlog',e)}}
   st.products.forEach(p=>{if(p._c){p.recipe=p._c.map(c=>bySku[c.sku]&&bySku[c.sku].track?{pid:bySku[c.sku].id,qty:c.qty}:null).filter(Boolean);delete p._c}});
   await saveKV('products');renderAll();sheetReset();
   openSheet('<div class="sh-h"><h2>✅ '+tt('Import done','Tapos na ang import')+'</h2><button class="x" data-act="close">✕</button></div><div class="card"><div class="tot"><span>'+tt('Items added','Nadagdag na item')+'</span><b>'+added+'</b></div>'+(updated?'<div class="tot"><span>'+tt('Updated','Na-update')+'</span><b>'+updated+'</b></div>':'')+(skipped?'<div class="tot"><span>'+tt('Skipped (already in Tinda)','Nilaktawan (nasa Tinda na)')+'</span><b>'+skipped+'</b></div>':'')+'</div><p class="hint">'+tt('Check a few items in the Items tab. Loyverse variants came in as variants of one item, each with its own price and stock. Modifiers are set up again under Items › Add-ons.','Tingnan ang ilang item sa tab na Paninda. Pumasok ang variants ng Loyverse bilang variants ng iisang item, may sariling presyo at stock ang bawat isa. Ang modifiers ay ise-set up ulit sa Paninda › Add-ons.')+'</p><div class="row wrap"><button class="btn sec grow" data-act="import">📥 '+tt('Import another file','Mag-import pa')+'</button><button class="btn grow" data-act="close">OK</button></div>')}})}
function importCustPreview(rows,fname){const list=mapCustomers(rows);const dup=c=>st.customers.some(x=>x.name.trim().toLowerCase()===c.name.toLowerCase()&&(x.phone||'')===(c.phone||''));const fresh=list.filter(c=>!dup(c));const withPts=fresh.filter(c=>c.pts>0).length;
 openSheet('<div class="sh-h"><h2>📥 '+tt('Import customers','Mag-import ng suki')+'</h2><button class="x" data-act="close">✕</button></div><p class="hint">'+esc(fname)+'</p><div class="stats"><div class="stat hl"><small>'+tt('New customers','Bagong suki')+'</small><b>'+fresh.length+'</b></div><div class="stat"><small>'+tt('Already in Tinda','Nasa Tinda na')+'</small><b>'+(list.length-fresh.length)+'</b></div></div>'
 +(withPts?'<p class="hint">⭐ '+withPts+' '+tt('have a points balance. It is kept as their starting points.','ang may points. Itatago ito bilang simulang points nila.')+(loyaltyOn()?'':' '+tt('Turn on Suki points in Store settings to use them.','I-on ang Suki points sa Settings ng tindahan para magamit.'))+'</p>':'')
 +'<div class="list" style="max-height:220px;overflow:auto">'+fresh.slice(0,60).map(c=>'<div class="li"><span class="mid"><b>'+esc(c.name)+'</b><small>'+esc(c.phone)+'</small></span>'+(c.pts?'<span class="amt">⭐ '+fpts(c.pts)+'</span>':'')+'</div>').join('')+'</div><button class="btn full" id="icGo"'+(fresh.length?'':' disabled')+'>'+tt('Import ','I-import ang ')+fresh.length+' '+tt('customers','suki')+'</button>',
 el=>el.querySelector('#icGo').onclick=async()=>{fresh.forEach(c=>st.customers.push({id:uid(),t:Date.now(),name:c.name.slice(0,50),phone:c.phone.slice(0,20),limit:0,note:c.note,pts0:c.pts}));await saveKV('customers');closeSheet();renderAll();toast('✓ '+fresh.length+' '+tt('customers imported','suki ang na-import'))})}

/* ========== Barcode scan (Android Chrome and others with BarcodeDetector) ========== */
async function scanBarcode(cb){let stream,stop=false;
 openSheet('<div class="sh-h"><h2>📷 Scan</h2><button class="x" data-act="close">✕</button></div><video class="scan" playsinline muted></video><p class="hint">'+tt('Point the camera at the barcode.','Itapat ang camera sa barcode.')+'</p>',async el=>{
  const v=el.querySelector('video');try{stream=await navigator.mediaDevices.getUserMedia({video:{facingMode:'environment'}});v.srcObject=stream;await v.play();
   const det=new BarcodeDetector();const loop=async()=>{if(stop||$('#sheet').hidden){stream.getTracks().forEach(t=>t.stop());return}try{const r=await det.detect(v);if(r.length){stop=true;stream.getTracks().forEach(t=>t.stop());closeSheet();if(navigator.vibrate)navigator.vibrate(60);cb(r[0].rawValue);return}}catch(e){}setTimeout(loop,250)};loop();
  }catch(e){el.querySelector('.hint').textContent=tt('Camera not available. You can type the barcode instead.','Hindi mabuksan ang camera. I-type na lang ang barcode.')}})}

/* ========== REPORT (Ulat) ========== */
function periodRange(k){const now=Date.now(),t0=startOfDay(now),d=new Date(t0);
 if(k==='today')return[t0,now+1];if(k==='yest')return[t0-864e5,t0];if(k==='7d')return[t0-6*864e5,now+1];
 if(k==='month'){d.setDate(1);return[d.getTime(),now+1]}if(k==='lmonth'){d.setDate(1);const e=d.getTime();d.setMonth(d.getMonth()-1);return[d.getTime(),e]}
 if(k==='year'){d.setMonth(0,1);return[d.getTime(),now+1]}
 if(k==='custom'){const f=new Date(repFrom+'T00:00:00').getTime(),t=new Date(repTo+'T00:00:00').getTime()+864e5;return[Math.min(f,t-864e5)||0,Math.max(t,f+864e5)||now+1]}return[0,now+1]}
function renderReport(){const v=$('#view');const[a,b]=periodRange(repPeriod);
 const sales=st.sales.filter(s=>!s.void&&s.t>=a&&s.t<b);const exps=st.expenses.filter(e=>e.t>=a&&e.t<b);const cr=st.credit.filter(e=>e.t>=a&&e.t<b);
 const refs=st.refunds.filter(r=>r.t>=a&&r.t<b);const refAmt=sum(refs,r=>r.amt);const ptsUsed=sum(sales,s=>s.pu||0);
 const total=sum(sales,s=>s.total)-refAmt;let cogs=-sum(refs.filter(r=>r.restock),r=>sum(r.items,i=>(i.cost||0)*i.qty)),noCost=0;const byItem={};
 sales.forEach(s=>{const rt=s.sub?Math.min(1,Math.max(0,(s.total-(s.fee||0))/s.sub)):1;s.items.forEach(i=>{if(i.cost)cogs+=i.cost*i.qty;else noCost+=i.price*i.qty*rt;const k=repByItem&&i.g?i.g:i.name+(i.label?' · '+i.label:'');const o=byItem[k]||(byItem[k]={q:0,amt:0});o.q+=i.qty;o.amt+=i.price*i.qty})});
 refs.forEach(r=>{const full=sum(r.items,i=>i.price*i.qty);if(full)r.items.forEach(i=>{if(!i.cost)noCost-=i.price*i.qty*r.amt/full})});noCost=Math.max(0,Math.round(noCost));
 const disc=sum(sales,s=>s.disc||0);const gross=total-cogs-noCost;const exp=sum(exps,e=>e.amt);const net=gross-exp;
 const byPay={};sales.forEach(s=>{const o=paidBy(s);for(const k in o)if(o[k])byPay[k]=(byPay[k]||0)+o[k]});refs.forEach(r=>{if(r.amt)byPay[r.method]=(byPay[r.method]||0)-r.amt});
 const collected=sum(cr.filter(e=>e.type==='bayad'),e=>e.amt),given=sum(cr.filter(e=>e.type==='utang'),e=>e.amt);
 const top=Object.entries(byItem).sort((x,y)=>y[1].amt-x[1].amt).slice(0,10);const topMax=top.length?top[0][1].amt:1;
 const P2=[['today',tt('Today','Ngayon')],['yest',tt('Yesterday','Kahapon')],['7d',tt('7 days','7 araw')],['month',tt('This month','Ngayong buwan')],['lmonth',tt('Last month','Nakaraang buwan')],['year',tt('This year','Ngayong taon')],['all',tt('All time','Lahat')],['custom','📅 '+tt('Choose dates','Pumili ng petsa')]];
 const losses=st.invlog.filter(e=>e.type==='adjust'&&e.qty<0&&e.t>=a&&e.t<b);const lossAmt=sum(losses,e=>-e.qty*(e.cost||0));const cntDiff=sum(st.invlog.filter(e=>e.type==='count'&&e.t>=a&&e.t<b),e=>e.qty*(e.cost||0));
 const byStaff={};if(st.staff.length)sales.forEach(s=>{const k=s.byName||tt('(no cashier)','(walang cashier)');const o=byStaff[k]||(byStaff[k]={n:0,amt:0,disc:0,voids:0});o.n++;o.amt+=s.total;o.disc+=s.disc||0});
 if(st.staff.length)st.sales.filter(s=>s.void&&s.t>=a&&s.t<b).forEach(s=>{const k=s.byName||tt('(no cashier)','(walang cashier)');(byStaff[k]=byStaff[k]||{n:0,amt:0,disc:0,voids:0}).voids++});
 const shifts=st.shifts.filter(s=>s.closeT&&s.closeT>=a&&s.closeT<b);
 v.innerHTML='<h2>📊 '+tt('Report','Ulat')+'</h2>'+insightsCard()+'<div class="chips">'+P2.map(p=>'<button class="chip" data-per="'+p[0]+'" aria-pressed="'+(repPeriod===p[0])+'">'+p[1]+'</button>').join('')+'</div>'
 +(repPeriod==='custom'?'<div class="row" style="margin-bottom:10px"><label class="f grow" style="margin:0"><span>'+tt('From','Mula')+'</span><input type="date" id="rpF" value="'+repFrom+'"></label><label class="f grow" style="margin:0"><span>'+tt('To','Hanggang')+'</span><input type="date" id="rpT" value="'+repTo+'"></label></div>':'')
 +'<div class="stats"><div class="stat hl"><small>'+tt('Sales','Benta')+'</small><b>'+peso(total)+'</b><small>'+sales.length+' '+tt(sales.length===1?'transaction':'transactions','transaksyon')+'</small></div>'
 +'<div class="stat hl"><small>'+tt('Gross profit','Tubo (bago gastos)')+'</small><b class="green">'+peso(gross)+'</b><small>'+(total?Math.round(gross/total*100)+'%':'')+'</small></div>'
 +'<div class="stat"><small>'+tt('Expenses','Gastos')+'</small><b class="red">'+peso(exp)+'</b></div>'
 +'<div class="stat"><small>'+tt('Net (profit − expenses)','Netong kita')+'</small><b class="'+(net<0?'red':'green')+'">'+peso(net)+'</b></div></div>'
 +(noCost?'<p class="hint" style="margin-top:-4px">⚠ '+tt('Some items have no cost (puhunan) entered, so ','May item na walang puhunan, kaya ')+peso(noCost)+tt(' of sales is not counted as profit. Add costs in Items for a true profit figure.',' ng benta ang hindi binilang na tubo. Ilagay ang puhunan sa Paninda para tama ang tubo.')+'</p>':'')
 +'<div class="card"><h3 style="margin-top:0">'+tt('How you were paid','Paano nagbayad')+'</h3>'+(Object.keys(byPay).length?Object.entries(byPay).map(([k,x])=>'<div class="tot"><span>'+payName(k)+'</span><b>'+peso(x)+'</b></div>').join(''):'<p class="soft">—</p>')+(disc?'<div class="tot soft"><span>'+tt('Discounts given','Discount na ibinigay')+'</span><span>'+peso(disc)+'</span></div>':'')+(ptsUsed?'<div class="tot soft"><span>⭐ '+tt('Points redeemed','Points na ginamit')+'</span><span>'+peso(ptsUsed)+'</span></div>':'')+(refs.length?'<div class="tot soft"><span>↩ '+tt('Refunds (already deducted)','Refund (naibawas na)')+' · '+refs.length+'</span><span>−'+peso(refAmt)+'</span></div>':'')+'</div>'
 +'<div class="card"><h3 style="margin-top:0">📒 '+tt('Credit','Utang')+'</h3><div class="tot"><span>'+tt('New credit given','Bagong utang')+'</span><b class="red">'+peso(given)+'</b></div><div class="tot"><span>'+tt('Payments collected','Nasingil')+'</span><b class="green">'+peso(collected)+'</b></div><div class="tot"><span>'+tt('Total still owed (all time)','Kabuuang utang ngayon')+'</span><b>'+peso(totalCredit())+'</b></div></div>'
 +'<div class="card"><h3 style="margin-top:0">🏆 '+tt('Best sellers','Pinakamabenta')+'</h3>'+(sales.some(s=>s.items.some(i=>i.g))?'<div class="chips"><button class="chip" data-rby="v" aria-pressed="'+!repByItem+'">'+tt('By variant','Bawat variant')+'</button><button class="chip" data-rby="i" aria-pressed="'+repByItem+'">'+tt('By item','Bawat item')+'</button></div>':'')+(top.length?top.map(([k,o])=>'<div style="margin:8px 0"><div class="tot" style="padding:0"><span>'+esc(k)+' <span class="soft">×'+fq(o.q)+'</span></span><b>'+peso(o.amt)+'</b></div><div class="bar"><i style="width:'+Math.max(3,o.amt/topMax*100)+'%"></i></div></div>').join(''):'<p class="soft">'+tt('No sales in this period.','Walang benta sa panahong ito.')+'</p>')+'</div>'
 +(Object.keys(byStaff).length?'<div class="card"><h3 style="margin-top:0">🧑 '+tt('By cashier','Bawat cashier')+'</h3>'+Object.entries(byStaff).sort((x,y)=>y[1].amt-x[1].amt).map(([k,o])=>'<div class="tot"><span>'+esc(k)+' <span class="soft">· '+o.n+' '+tt(o.n===1?'sale':'sales','benta')+(o.disc?' · disc '+peso(o.disc):'')+(o.voids?' · '+o.voids+' void':'')+'</span></span><b>'+peso(o.amt)+'</b></div>').join('')+'</div>':'')
 +(shifts.length?'<div class="card"><h3 style="margin-top:0">💰 '+tt('Shifts','Shift')+'</h3>'+shifts.map(s=>{const d=s.counted-s.expected;return'<div class="tot"><span>'+fdate(s.openT,true)+' <span class="soft">· '+esc(s.byName||'')+'</span></span><b class="'+(d<0?'red':'green')+'">'+(d===0?'✓':(d>0?'+':'')+peso(d))+'</b></div>'}).join('')+'<div class="tot soft"><span>'+tt('Total short / over','Kabuuang kulang / sobra')+'</span><span>'+peso(sum(shifts,s=>s.counted-s.expected))+'</span></div></div>':'')
 +(losses.length||cntDiff?'<div class="card"><h3 style="margin-top:0">📉 '+tt('Stock losses','Lugi sa stock')+'</h3>'+Object.entries(losses.reduce((m,e)=>{m[e.reason||'other']=(m[e.reason||'other']||0)-e.qty*(e.cost||0);return m},{})).map(([r,x])=>'<div class="tot"><span>'+tt(...(REASONS[r]||REASONS.other))+'</span><b class="red">'+peso(x)+'</b></div>').join('')+(cntDiff?'<div class="tot"><span>'+tt('Stock count differences','Diperensya sa bilang ng stock')+'</span><b class="'+(cntDiff<0?'red':'green')+'">'+peso(cntDiff)+'</b></div>':'')+'<p class="hint">'+tt('At cost. Not included in the profit above.','Sa puhunan. Hindi kasama sa tubo sa itaas.')+'</p></div>':'')
 +(repPeriod==='today'&&!staffOn()?'<button class="btn full" data-act="kaha">💰 '+tt('Close the day (cash count)','Isara ang araw (bilang ng kaha)')+'</button>':'')
 +'<div class="row wrap" style="margin-top:10px"><button class="btn sec grow" data-act="history">🧾 '+tt('Sales history','Listahan ng benta')+'</button><button class="btn sec grow" data-act="csv">⬇ CSV</button></div>';
 bindRange();
}
function bindRange(){const f=$('#rpF'),t=$('#rpT');if(f){f.onchange=()=>{repFrom=f.value||repFrom;renderReport()};t.onchange=()=>{repTo=t.value||repTo;renderReport()}}}
function kahaSheet(){const t0=startOfDay(Date.now());const today=st.sales.filter(s=>!s.void&&s.t>=t0);const last=st.closes.filter(c=>c.t>=t0).pop();
 const cashSales=sum(today,s=>paidBy(s).cash||0);const cashRef=sum(st.refunds.filter(r=>r.t>=t0&&r.method==='cash'),r=>r.amt);
 const cashIn=sum(st.credit.filter(e=>e.t>=t0&&e.type==='bayad'&&(e.method||'cash')==='cash'),e=>e.amt);
 const cashOut=sum(st.expenses.filter(e=>e.t>=t0&&e.cash!==false),e=>e.amt);
 const calc=start=>start+cashSales+cashIn-cashOut-cashRef;
 openSheet('<div class="sh-h"><h2>💰 '+tt('Cash count','Bilang ng kaha')+'</h2><button class="x" data-act="close">✕</button></div>'
 +'<label class="f"><span>'+tt('Starting cash this morning (panukli)','Panimulang pera kaninang umaga (panukli)')+'</span><input type="number" inputmode="decimal" id="kS" value="'+inC(last?last.start:(st.settings.startCash||0))+'"></label>'
 +'<div class="tot"><span>+ '+tt('Cash sales','Cash na benta')+'</span><b>'+peso(cashSales)+'</b></div><div class="tot"><span>+ '+tt('Credit payments in cash','Bayad-utang na cash')+'</span><b>'+peso(cashIn)+'</b></div><div class="tot"><span>− '+tt('Expenses paid from the drawer','Gastos mula sa kaha')+'</span><b>'+peso(cashOut)+'</b></div>'+(cashRef?'<div class="tot"><span>− '+tt('Cash refunds','Refund na cash')+'</span><b>'+peso(cashRef)+'</b></div>':'')
 +'<div class="tot main"><span>'+tt('Expected cash','Dapat na laman')+'</span><span id="kE"></span></div>'
 +'<label class="f"><span>'+tt('Actual cash counted','Aktwal na binilang')+'</span><input type="number" inputmode="decimal" id="kC" value="'+(last?inC(last.counted):'')+'"></label><div id="kD"></div><button class="btn full" id="kSave">'+tt('Save cash count','I-save ang bilang')+'</button>'
 +(st.closes.length?'<h3>'+tt('Past counts','Nakaraang bilang')+'</h3><div class="list">'+st.closes.slice(-7).reverse().map(c=>'<div class="li"><span class="mid"><b>'+fdate(c.t)+'</b><small>'+tt('Expected ','Dapat ')+peso(c.expected)+' · '+tt('counted ','binilang ')+peso(c.counted)+'</small></span><span class="amt '+(c.counted-c.expected<0?'red':'green')+'">'+(c.counted-c.expected>=0?'+':'')+peso(c.counted-c.expected)+'</span></div>').join('')+'</div>':''),
 el=>{const s=el.querySelector('#kS'),c=el.querySelector('#kC');const up=()=>{const e=calc(toC(s.value));el.querySelector('#kE').textContent=peso(e);if(c.value!==''){const d=toC(c.value)-e;el.querySelector('#kD').innerHTML='<div class="change'+(d<0?' neg':'')+'"><span>'+(d===0?tt('Exact! 🎉','Eksakto! 🎉'):d<0?tt('Short','Kulang'):tt('Over','Sobra'))+'</span><span>'+peso(Math.abs(d))+'</span></div>'}else el.querySelector('#kD').innerHTML=''};s.oninput=up;c.oninput=up;up();
  el.querySelector('#kSave').onclick=async()=>{if(c.value===''){c.focus();return}const rec={id:last?last.id:uid(),t:Date.now(),start:toC(s.value),expected:calc(toC(s.value)),counted:toC(c.value)};st.closes=st.closes.filter(x=>x.id!==rec.id);st.closes.push(rec);await DB.put('closes',rec);st.settings.startCash=rec.start;await saveKV('settings');closeSheet();toast('✓ '+tt('Saved','Na-save'))}})}
function historySheet(){const list=(can('report')?st.sales:st.sales.filter(s=>s.dev===DEV&&s.t>Date.now()-2*864e5)).slice().reverse().slice(0,300);let lastDay='';
 openSheet('<div class="sh-h"><h2>🧾 '+tt('Sales history','Listahan ng benta')+'</h2><button class="x" data-act="close">✕</button></div>'+(list.length?list.map(s=>{const d=dayKey(s.t);let h='';if(d!==lastDay){lastDay=d;h='<h3>'+fdate(s.t)+'</h3>'}return h+'<button class="li card" style="margin:0 0 6px;padding:10px 12px" data-sale="'+s.id+'"><span class="mid"><b'+(s.void?' style="text-decoration:line-through"':'')+'>'+esc(s.items.map(i=>fq(i.qty)+'× '+i.name).join(', ').slice(0,60))+'</b><small>'+(s.no?'#'+esc(s.no)+' · ':'')+new Date(s.t).toLocaleTimeString('en-PH',{hour:'numeric',minute:'2-digit'})+' · '+payName(s.pay)+(s.cname?' · '+esc(s.cname):'')+(s.byName?' · '+esc(s.byName):'')+(s.void?' · VOID':'')+(refundsOf(s.id).length?' · ↩ refund':'')+'</small></span><span class="amt">'+peso(s.total)+'</span></button>'}).join(''):'<p class="soft">'+tt('No sales yet.','Wala pang benta.')+'</p>')+(st.sales.length>300?'<p class="hint">'+tt('Showing the latest 300. Download CSV for everything.','Huling 300 lang ang ipinapakita. I-download ang CSV para sa lahat.')+'</p>':''),
 el=>el.querySelectorAll('[data-sale]').forEach(b=>b.onclick=()=>receiptSheet(st.sales.find(s=>s.id===b.dataset.sale))))}
function downloadCSV(){const q=v=>'"'+String(v==null?'':v).replace(/"/g,'""')+'"';const rows=[['Date','Time','Receipt no.','Sale ID','Item','Size','Qty','Price','Line total','Cost','Payment','Customer','Order type','Sale total','Void','Cashier']];
 st.sales.forEach(s=>s.items.forEach(i=>{const d=new Date(s.t);rows.push([dayKey(s.t),d.toLocaleTimeString('en-PH'),s.no||'',s.id,i.name,i.label,i.qty,i.price/100,i.price*i.qty/100,i.cost?i.cost*i.qty/100:'',s.pay,s.cname,s.otype,s.total/100,s.void?'yes':'',s.byName||''])}));
 dl('tinda-sales-'+dayKey(Date.now())+'.csv','﻿'+rows.map(r=>r.map(q).join(',')).join('\r\n'),'text/csv');
 const er=[['Date','Category','Amount','Note','By']].concat(st.expenses.map(e=>[dayKey(e.t),e.cat,e.amt/100,e.note,e.byName||'']));
 if(st.expenses.length)setTimeout(()=>dl('tinda-expenses-'+dayKey(Date.now())+'.csv','﻿'+er.map(r=>r.map(q).join(',')).join('\r\n'),'text/csv'),600)}
function dl(name,data,type){const b=new Blob([data],{type});const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1000)}

/* ========== MORE ========== */
function renderMore(){const v=$('#view');const S=st.settings;const t0=startOfDay(Date.now());const expToday=sum(st.expenses.filter(e=>e.t>=t0),e=>e.amt);
 const li=(act,em,b,sm,ok)=>ok===false?'':'<button class="li" data-act="'+act+'"><span class="em">'+em+'</span><span class="mid"><b>'+b+'</b>'+(sm?'<small>'+sm+'</small>':'')+'</span><span>›</span></button>';
 const grp=(t,a)=>{const h=a.join('');return h?'<h3 class="gh">'+t+'</h3><div class="list">'+h+'</div>':''};const sh=openShift();const sy=S.sync;
 v.innerHTML='<h2>☰ '+tt('More','Iba pa')+'</h2>'
 +grp(tt('Every day','Araw-araw'),[li('expenses','💸',tt('Expenses','Gastos'),tt('Today: ','Ngayon: ')+peso(expToday),can('expense')),
  li('kaha','💰',staffOn()?tt('Shift and cash count','Shift at bilang ng kaha'):tt('Cash count','Bilang ng kaha'),staffOn()?(sh?tt('Shift open since ','Bukas ang shift mula ')+fdate(sh.openT,true):tt('No open shift on this phone','Walang bukas na shift sa phone na ito')):tt('Check if the drawer matches your sales','Tingnan kung tugma ang kaha sa benta'),can('shift')),
  li('history','🧾',tt('Sales history','Listahan ng benta'),tt('Receipts, void a sale','Resibo, mag-void ng benta'),can('history')),
  li('calc','🧮',tt('Price calculator','Kalkulador ng presyo'),tt('Set a price from your cost and target profit','Itakda ang presyo mula sa puhunan at tubo'))])
 +grp(tt('Stock and suppliers','Stock at supplier'),[li('count','🔢',tt('Stock count','Bilang ng stock'),tt('Full or partial count of the shelf','Buo o partial na bilang ng estante'),can('count')&&st.products.some(p=>p.track)),
  li('suppliers','🚚',tt('Suppliers','Supplier'),tt('Who you buy from and what you bought','Binibilhan mo at mga nabili'),can('suppliers')),
  li('orders','📝',tt('Purchase orders','Order sa supplier'),st.orders.filter(o=>o.status==='open').length+' '+tt('open','bukas'),can('orders')),
  li('labels','🏷',tt('Barcode labels','Barcode label'),tt('Print price and barcode stickers','Mag-print ng sticker na may presyo at barcode'),can('labels'))])
 +grp(tt('Team and phones','Mga tao at phone'),[li('staff','👥',tt('Cashiers and PINs','Cashier at PIN'),staffOn()?st.staff.filter(s=>s.active!==false).length+' '+tt('people','tao'):tt('Off · give each person their own PIN','Naka-off · bigyan ng sariling PIN ang bawat isa'),can('staff')),
  li('timecards','⏱',tt('Work hours','Oras ng trabaho'),tt('Time in and time out records','Record ng time in at time out'),staffOn()&&can('report')&&!can('staff')),
  li('sync','🔄',tt('Use on many phones','Gamitin sa maraming phone'),sy&&sy.code?tt('Store ID: ','Store ID: ')+esc(sy.code)+(Sync.last?' · '+tt('synced ','na-sync ')+new Date(Sync.last).toLocaleTimeString('en-PH',{hour:'numeric',minute:'2-digit'}):''):tt('Store name and PIN, shared by all your phones','Pangalan ng tindahan at PIN, para sa lahat ng phone mo'),can('staff'))])
 +grp(tt('Your records','Mga record mo'),[li('backup','💾',tt('Back up records','I-backup ang records'),(bkLast()?tt('Last backup: ','Huling backup: ')+fdate(bkLast()):tt('Never backed up','Hindi pa nakaka-backup'))+(AS&&AS.readPuhunan()?' · '+tt('Puhunan included','kasama ang Puhunan'):''),can('staff')),
  li('move','📱',tt('Move to a new phone','Lipat sa bagong phone'),tt('Steps to bring your records along','Paano dalhin ang records mo'),can('staff')),
  li('import','📥',tt('Import from Loyverse or CSV','Mag-import mula sa Loyverse o CSV'),tt('Bring in items, stock and customers','Ilipat ang paninda, stock at suki'),can('staff')),
  li('pzlink','🔗',tt('Link with Puhunan','Ikabit sa Puhunan'),(n=>n?n+' '+tt(n===1?'item follows':'items follow','item ang sumusunod')+tt(' Puhunan\'s cost and price',' sa puhunan at presyo ng Puhunan'):tt('Costs and prices follow Puhunan by themselves','Kusang sumusunod ang puhunan at presyo sa Puhunan'))(st.products.filter(p=>p.pz).length),can('items')),
  li('restore','📂',tt('Restore from backup','I-restore mula sa backup'),tt('Move records to a new phone','Ilipat sa bagong phone'),can('staff')),
  li('csv','⬇',tt('Download sales as CSV','I-download ang benta (CSV)'),tt('Open in Excel or Google Sheets','Buksan sa Excel o Google Sheets'),can('report'))])
 +'<h3 class="gh">'+tt('Settings and help','Settings at tulong')+'</h3><div class="list">'+li('settings','⚙️',tt('Store settings','Settings ng tindahan'),esc(S.name||''),can('staff'))
 +li('install','📲',tt('Install on home screen','Ilagay sa home screen'),tt('Opens like an app, even offline','Bubukas na parang app, kahit offline'))
 +(staffOn()?li('lock','🔒',tt('Lock / switch user','I-lock / palit ng user'),''):'')
 +'<a class="li" href="'+tt('/guides/en/','/guides/')+'" style="color:inherit;text-decoration:none"><span class="em">📚</span><span class="mid"><b>'+tt('Business guides','Mga gabay sa negosyo')+'</b><small>'+tt('Utang, pricing, inventory, cashiers and more','Utang, presyo, imbentaryo, cashier at iba pa')+'</small></span><span>›</span></a>'
 +'<a class="li" href="/" style="color:inherit;text-decoration:none"><span class="em">🌱</span><span class="mid"><b>Dunong Asenso</b><small>'+tt('More free money and business tools','Iba pang libreng tools sa pera at negosyo')+'</small></span><span>›</span></a></div>'
 +'<p class="hint">🔒 '+(sy&&sy.code?tt('Your records are on this phone and synced to your store\'s private online copy, shared only with phones that know the store PIN.','Nasa phone na ito ang records mo at naka-sync sa pribadong online na kopya ng tindahan mo, para lang sa mga phone na alam ang store PIN.'):tt('Your records are saved only on this phone or computer. Nothing is sent to us. Back up regularly.','Nasa phone o computer na ito lang ang records mo. Walang ipinapadala sa amin. Mag-backup palagi.'))+' <a class="green" href="/privacy/">Privacy</a></p>'
 +'<span class="made"><a href="https://dunong.org" target="_blank" rel="noopener">Made by Dunong</a> · '+tt('Free forever for small businesses','Libre para sa maliliit na negosyo')+' · Tinda '+VER+'</span>';
}
function expensesSheet(){const list=st.expenses.filter(e=>can('report')||e.sh&&openShift()&&e.sh===openShift().id||e.by===meId).slice().reverse().slice(0,100);
 openSheet('<div class="sh-h"><h2>💸 '+tt('Expenses','Gastos')+'</h2><button class="x" data-act="close">✕</button></div>'
 +'<div class="pm" id="exC">'+EXP_CATS.map((c,i)=>'<button data-ec="'+i+'" aria-pressed="'+(i===0)+'">'+(lang==='tl'?c[0]:c[1])+'</button>').join('')+'</div>'
 +'<div class="row"><label class="f grow"><span>'+tt('Amount','Halaga')+'</span><input type="number" inputmode="decimal" id="exA"></label><label class="f grow"><span>Note</span><input type="text" id="exN" maxlength="60"></label></div>'
 +'<label class="chk"><input type="checkbox" id="exK" checked> '+tt('Paid from the store\'s cash drawer','Kinuha sa kaha ng tindahan')+'</label><button class="btn full" id="exS">+ '+tt('Add expense','Idagdag ang gastos')+'</button>'
 +'<h3>'+tt('Recent','Pinakabago')+'</h3>'+(list.length?'<div class="list">'+list.map(e=>'<div class="li"><span class="mid"><b>'+esc(e.cat)+'</b><small>'+fdate(e.t,true)+(e.note?' · '+esc(e.note):'')+(e.byName?' · '+esc(e.byName):'')+'</small></span><span class="amt red">'+peso(e.amt)+'</span>'+(can('stock')?'<button class="x" data-delx="'+e.id+'" style="width:40px;height:40px;font-size:15px" aria-label="delete">✕</button>':'')+'</div>').join('')+'</div>':'<p class="soft">'+tt('No expenses yet.','Wala pang gastos.')+'</p>'),
 el=>{let cat=0;el.querySelectorAll('[data-ec]').forEach(b=>b.onclick=()=>{cat=+b.dataset.ec;el.querySelectorAll('[data-ec]').forEach(x=>x.setAttribute('aria-pressed',x===b))});
  el.querySelector('#exS').onclick=async()=>{const a=toC(el.querySelector('#exA').value);if(a<=0){el.querySelector('#exA').focus();return}const e=stamp({id:uid(),t:Date.now(),cat:EXP_CATS[cat][0],amt:a,note:el.querySelector('#exN').value.trim(),cash:el.querySelector('#exK').checked});st.expenses.push(e);await DB.put('expenses',e);toast('✓ '+tt('Saved','Na-save'));expensesSheet();renderAll()};
  el.querySelectorAll('[data-delx]').forEach(b=>b.onclick=async()=>{if(!await ask(tt('Delete this expense?','Burahin ang gastos na ito?')))return;await DB.del('expenses',b.dataset.delx);st.expenses=st.expenses.filter(e=>e.id!==b.dataset.delx);expensesSheet();renderAll()})})}
function calcSheet(){openSheet('<div class="sh-h"><h2>🧮 '+tt('Price calculator','Kalkulador ng presyo')+'</h2><button class="x" data-act="close">✕</button></div>'
 +'<label class="f"><span>'+tt('Cost of the whole pack/box','Puhunan sa buong pack/kahon')+'</span><input type="number" inputmode="decimal" id="pcC"></label><label class="f"><span>'+tt('Pieces inside','Ilang piraso ang laman')+'</span><input type="number" inputmode="decimal" id="pcN" value="1"></label><label class="f"><span>'+tt('Markup you want (%)','Gustong patong (%)')+'</span><input type="number" inputmode="decimal" id="pcM" value="15"></label><div class="card" id="pcR"></div><p class="hint">'+tt('Markup is added on top of cost. 15% markup on ₱10 = ₱11.50. Many sari-sari stores use about 10–20%, but check what nearby stores charge.','Ang patong (markup) ay idinadagdag sa puhunan. 15% sa ₱10 = ₱11.50. Maraming sari-sari store ang nasa 10–20%, pero tingnan din ang presyo sa kalapit na tindahan.')+'</p>',
 el=>{const f=()=>{const c=num(el.querySelector('#pcC').value),n=num(el.querySelector('#pcN').value)||1,m=num(el.querySelector('#pcM').value);const per=c/n,pr=per*(1+m/100);const r=Math.ceil(pr*4)/4;
  el.querySelector('#pcR').innerHTML=c?'<div class="tot"><span>'+tt('Cost per piece','Puhunan kada piraso')+'</span><b>'+peso(per*100)+'</b></div><div class="tot"><span>'+tt('Price with markup','Presyo na may patong')+'</span><b>'+peso(pr*100)+'</b></div><div class="tot main"><span>'+tt('Suggested price','Mungkahing presyo')+'</span><span class="green">'+peso(Math.ceil(pr)*100)+'</span></div><p class="hint">'+tt('Profit per piece at that price: ','Tubo kada piraso sa presyong iyan: ')+peso((Math.ceil(pr)-per)*100)+' · '+tt('per pack: ','sa buong pack: ')+peso((Math.ceil(pr)-per)*n*100)+'</p>':'<p class="soft">'+tt('Enter your cost.','Ilagay ang puhunan.')+'</p>'};el.querySelectorAll('input').forEach(i=>i.oninput=f);f();focusSoon(el.querySelector('#pcC'))})}
function settingsSheet(){const S=st.settings;
 openSheet('<div class="sh-h"><h2>⚙️ '+tt('Store settings','Settings ng tindahan')+'</h2><button class="x" data-act="close">✕</button></div>'
 +'<label class="f"><span>'+tt('Store name','Pangalan ng tindahan')+'</span><input type="text" id="sN" value="'+esc(S.name)+'" maxlength="60"></label>'
 +'<span class="hint" style="display:block;font-weight:600">'+tt('Business type','Uri ng negosyo')+'</span><div class="types" id="sT">'+Object.keys(TYPES).map(k=>'<button type="button" data-type="'+k+'" aria-pressed="'+(S.type===k)+'"><b>'+TYPES[k].em+'</b>'+({sari:'Sari-sari store',carinderia:'Carinderia',online:'Online seller',other:tt('Other','Iba pa')})[k]+'</button>').join('')+'</div>'
 +'<label class="f"><span>'+tt('Address (for receipts, optional)','Address (sa resibo, optional)')+'</span><input type="text" id="sA" value="'+esc(S.address)+'" maxlength="100"></label><label class="f"><span>'+tt('Contact number (optional)','Contact number (optional)')+'</span><input type="tel" id="sP" value="'+esc(S.phone)+'" maxlength="30"></label><label class="f"><span>'+tt('Receipt message','Mensahe sa resibo')+'</span><input type="text" id="sF" value="'+esc(S.footer)+'" maxlength="80" placeholder="'+tt('Thank you!','Salamat po!')+'"></label>'
 +'<label class="chk"><input type="checkbox" id="sLy" '+(loyaltyOn()?'checked':'')+'> ⭐ '+tt('Suki points (rewards for regular customers)','Suki points (gantimpala sa mga suki)')+'</label><label class="f"><span>'+tt('Points earned for every ₱100 spent (1 point = ₱1 off)','Points sa bawat ₱100 na binili (1 point = ₱1 na bawas)')+'</span><input type="number" inputmode="decimal" id="sLp" value="'+((S.loyalty&&S.loyalty.pct)||1)+'"></label>'
 +'<div class="seg">'+[['tl','Tagalog'],['en','English']].map(l=>'<button data-sl="'+l[0]+'" aria-pressed="'+(lang===l[0])+'">'+l[1]+'</button>').join('')+'</div>'
 +'<button class="btn full" id="sS">'+tt('Save','I-save')+'</button><h3 class="red">'+tt('Danger zone','Delikado')+'</h3><button class="btn red full" id="sWipe">'+tt('Delete ALL records on this phone','Burahin ang LAHAT ng records sa phone na ito')+'</button>',
 el=>{let ty=S.type;el.querySelectorAll('[data-type]').forEach(b=>b.onclick=()=>{ty=b.dataset.type;el.querySelectorAll('[data-type]').forEach(x=>x.setAttribute('aria-pressed',x===b))});
  el.querySelectorAll('[data-sl]').forEach(b=>b.onclick=()=>{setLang(b.dataset.sl);settingsSheet()});
  el.querySelector('#sS').onclick=async()=>{Object.assign(S,{name:el.querySelector('#sN').value.trim()||S.name,type:ty,address:el.querySelector('#sA').value.trim(),phone:el.querySelector('#sP').value.trim(),footer:el.querySelector('#sF').value.trim(),loyalty:{on:el.querySelector('#sLy').checked,pct:Math.max(0,Math.min(50,num(el.querySelector('#sLp').value)))}});await saveKV('settings');closeSheet();renderAll();toast('✓ '+tt('Saved','Na-save'))};
  el.querySelector('#sWipe').onclick=async()=>{if(!await ask(tt('Delete ALL items, sales, credit and expenses on this phone? This cannot be undone. Back up first!','Burahin ang LAHAT ng paninda, benta, utang at gastos sa phone na ito? Hindi na maibabalik. Mag-backup muna!')))return;if(await askText(tt('Type DELETE to confirm','I-type ang DELETE para ituloy'),{danger:true})!=='DELETE')return;for(const s of STORES)await DB.clear(s);localStorage.removeItem('tinda-cart');location.reload()}})}
async function doBackup(){const pw=await askText(tt('Password for this backup (optional)','Password ng backup (optional)'),{msg:tt('The backup file holds all your records. With a password, nobody can read it without that password. Leave it blank for no password. If you forget the password, the backup cannot be opened.','Nasa backup file ang lahat ng records mo. Kapag may password, walang makakabasa nito kung wala ang password. Iwanang blangko kung ayaw ng password. Kapag nakalimutan ang password, hindi na mabubuksan ang backup.'),input:{type:'password',max:60},yes:tt('Make backup','Gumawa ng backup')});if(pw===null)return;
 if(pw&&await askText(tt('Type the password again','I-type ulit ang password'),{input:{type:'password',max:60}})!==pw){tell(tt('The passwords do not match.','Hindi magkapareho ang password.'));return}
 const data={app:'dunong-tinda',v:3,at:Date.now(),settings:Object.assign({},st.settings,{sync:undefined})};LISTS.concat(RECS).forEach(k=>data[k]=st[k]);
 /* one file for both apps: Puhunan's records on this phone go in too */
 const puh=AS?AS.readPuhunan():null;
 const name=AS?AS.fileName(st.settings.name||'store',dayKey(Date.now())):'tinda-backup-'+(st.settings.name||'store').replace(/[^\w]+/g,'-').slice(0,30)+'-'+dayKey(Date.now())+'.json';let json=JSON.stringify(AS?AS.pack('tinda',puh,data):data);
 if(pw){try{json=AS?await AS.lock(json,pw,data.at):await encryptBackup(json,pw,data.at)}catch(e){tell(tt('This browser cannot lock the backup with a password. Try again without one.','Hindi kayang lagyan ng password ng browser na ito ang backup. Subukan nang walang password.'));return}}
 st.settings.lastBackup=Date.now();await saveKV('settings',true);if(AS)AS.noteBackup(puh?['tinda','puhunan']:['tinda']);bkSetPrefs({snz:0});
 try{const f=new File([json],name,{type:'application/json'});if(navigator.canShare&&navigator.canShare({files:[f]})&&await ask(tt('Share the backup file (for example to Google Drive, Messenger or email)?','I-share ang backup file (halimbawa sa Google Drive, Messenger o email)?'),{yes:tt('Share','I-share'),no:tt('Just download','I-download lang')})){await navigator.share({files:[f],title:name});toast('✓ Backup');renderAll();return}}catch(e){if(e&&e.name==='AbortError'){renderAll();return}}
 dl(name,json,'application/json');toast((puh?tt('Puhunan included. ','Kasama ang Puhunan. '):'')+tt('Backup downloaded. Send it to yourself on Messenger, Google Drive or email.','Na-download ang backup. Ipadala ito sa sarili sa Messenger, Google Drive o email.'));renderAll()}
function doRestore(){const f=$('#fileIn');f.value='';f.onchange=async()=>{const file=f.files[0];if(!file)return;let d;
  try{d=JSON.parse(await file.text());if(!d||!(d.app==='dunong-tinda'||d.app==='dunong-asenso'||(AS&&AS.unpack(d))))throw 0}catch(e){tell(tt('This file is not a Tinda backup.','Hindi ito backup ng Tinda.'));return}
  if(d.enc){const pw=await askText(tt('Password of this backup','Password ng backup na ito'),{input:{type:'password',max:60}});if(pw==null)return;try{d=await decryptBackup(d,pw)}catch(e){tell(tt('Wrong password, or the file is damaged.','Mali ang password, o sira ang file.'));return}}
  const u=AS?AS.unpack(d):(d&&d.app==='dunong-tinda'?{tinda:d,puhunan:null}:null);
  if(u&&!u.tinda&&u.puhunan){if(await ask(tt('This backup holds Puhunan only. Restore it to Puhunan on this phone?','Puhunan lang ang laman ng backup na ito. Ibalik ito sa Puhunan sa phone na ito?')+(AS.readPuhunan()?' '+tt('This replaces what is in Puhunan now.','Papalitan nito ang nasa Puhunan ngayon.'):''),{danger:true}))restorePuhunan(u.puhunan);return}
  d=u&&u.tinda;
  if(!d||!Array.isArray(d.sales)||!Array.isArray(d.products)){tell(tt('This file is not a Tinda backup.','Hindi ito backup ng Tinda.'));return}
  if(!await ask(tt('Replace everything on this phone with this backup from ','Palitan ang lahat ng nasa phone ng backup na ito mula ')+fdate(d.at,true)+'?',{danger:true}))return;
  const keepSync=st.settings.sync;for(const x of STORES)await DB.clear(x);for(const k of ['settings'].concat(LISTS)){st[k]=d[k]&&typeof d[k]==='object'?d[k]:(k==='settings'?{}:[]);if(k!=='settings'&&!Array.isArray(st[k]))st[k]=[];await saveKV(k)}
  for(const x of RECS){st[x]=Array.isArray(d[x])?d[x].filter(r=>r&&typeof r==='object'&&typeof r.id==='string'):[];for(const r of st[x])await DB.put(x,r)}
  if(keepSync)st.settings.sync=keepSync;else delete st.settings.sync;st.settings.setup=true;await saveKV('settings');await loadAll();setMe('');closeSheet();toast('✓ '+tt('Restored','Na-restore'));start();
  if(u.puhunan&&await ask(tt('The backup also has Puhunan records. Restore them to Puhunan too?','May Puhunan records din ang backup. Ibalik din sa Puhunan?')+(AS.readPuhunan()?' '+tt('This replaces what is in Puhunan now.','Papalitan nito ang nasa Puhunan ngayon.'):'')))restorePuhunan(u.puhunan)};f.click()}
/* Puhunan checks every field when it loads its records, so the saved copy is put back as it is. */
function restorePuhunan(p){try{localStorage.setItem('puhunan-v1',JSON.stringify(p));toast('✓ '+tt('Puhunan restored','Naibalik ang Puhunan'))}catch(e){tell(tt('Could not restore Puhunan: the browser storage is full.','Hindi naibalik ang Puhunan: puno na ang storage ng browser.'))}}
let installEvt=null;window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();installEvt=e});
async function doInstall(){if(installEvt){installEvt.prompt();installEvt=null;return}
 openSheet('<div class="sh-h"><h2>📲 '+tt('Install','I-install')+'</h2><button class="x" data-act="close">✕</button></div><p><b>Android (Chrome):</b> '+tt('tap the ⋮ menu, then "Add to Home screen" or "Install app".','pindutin ang ⋮ menu, tapos "Add to Home screen" o "Install app".')+'</p><p><b>iPhone (Safari):</b> '+tt('tap Share ⬆, then "Add to Home Screen".','pindutin ang Share ⬆, tapos "Add to Home Screen".')+' '+tt('Already have records here? Back up first, then restore the backup inside the installed app: on iPhone it keeps its own records.','May records ka na rito? Mag-backup muna, tapos i-restore ang backup sa loob ng na-install na app: hiwalay ang records nito sa iPhone.')+'</p><p class="hint">'+tt('After that, Tinda opens from your home screen and works without internet.','Pagkatapos, bubukas ang Tinda mula sa home screen at gagana kahit walang internet.')+'</p>')}

/* ========== Panels (sheets), dialogs, back button ========== */
const VER='2026.12.14';
/* Icons come from saved data, so only short plain emoji are ever put on screen. */
const EM=(e,d)=>typeof e==='string'&&e.length>0&&e.length<=14&&!/[<>&"'`=\\\/\s]/.test(e)?e:(d==null?'🛒':d);
const SHEET_FNS=['customSheet','checkoutSheet','receiptSheet','custForm','custSheet','remindSheet','entryForm','itemInfo','itemForm','restockForm','adjustForm','cookForm','countSheet','countView','invHistSheet','valuationSheet','suppliersSheet','supView','supForm','ordersSheet','orderForm','orderView','labelsSheet','userSheet','staffSheet','staffForm','timecardsSheet','shiftOpenSheet','shiftSheet','syncSheet','joinSheet','modPickSheet','modsSheet','modForm','ticketsSheet','mergeSheet','splitSheet','refundSheet','importSheet','importItemsPreview','importCustPreview','kahaSheet','historySheet','expensesSheet','calcSheet','settingsSheet','insightsSheet','backupSheet','bkPopSheet','moveSheet','pzSheet','varPickSheet','varSheet','catSheet'];
let shStack=[],shCur=null,shOpened=false,shFocus=null,shDirty=false,shDown=false;
/* Each panel function is wrapped so the app knows which panel is open and can go back one step. */
SHEET_FNS.forEach(n=>{const f=window[n];if(typeof f!=='function')return;window[n]=function(...a){const prev=shCur;shCur={fn:n,args:a};try{return f.apply(this,a)}finally{shCur=prev}}});
function sheetReset(){shStack=[]}
function openSheet(html,bind){const s=$('#sheet'),i=$('#sheetIn');const ent=shCur?{fn:shCur.fn,args:shCur.args}:{fn:null};
 if(s.hidden){shStack=[];shFocus=document.activeElement}
 const at=ent.fn?shStack.findIndex(x=>x.fn===ent.fn):-1;if(at>=0)shStack.length=at;shStack.push(ent);
 i.innerHTML=html;shDirty=false;s.hidden=false;document.body.style.overflow='hidden';
 const h=i.querySelector('h2');if(h){h.id='shT';i.setAttribute('aria-labelledby','shT')}else i.removeAttribute('aria-labelledby');
 const x=i.querySelector('.sh-h .x[data-act=close]');if(x){const deep=shStack.filter(e=>e.fn).length>1;x.setAttribute('aria-label',deep?tt('Back','Bumalik'):tt('Close','Isara'));if(deep)x.textContent='‹'}
 if(bind)bind(i);i.scrollTop=0;shOpened=true;hOpen();
 if(!i.contains(document.activeElement))try{i.focus({preventScroll:true})}catch(e){}}
function closeSheet(){const was=!$('#sheet').hidden;$('#sheet').hidden=true;shDirty=false;$('#sheetIn').innerHTML='';document.body.style.overflow='';shStack=[];hClose();
 if(was){if(tab==='sell'&&!$('#app').hidden)renderSellGrid();try{if(shFocus&&document.contains(shFocus))shFocus.focus({preventScroll:true})}catch(e){}}}
/* Go back one panel; close when there is nothing to go back to. */
function sheetBack(){if($('#sheet').hidden)return;shStack.pop();
 while(shStack.length){const e=shStack.pop();if(!e.fn)continue;const keep=shStack.slice();shOpened=false;try{window[e.fn].apply(null,e.args)}catch(err){}
  if(shOpened)return;shStack=keep}
 closeSheet()}
/* A tap on the dark area outside a panel closes it, but only when the press also started there.
   Dragging to select text in a field and letting go outside the panel must not close it. */
$('#sheetIn').addEventListener('input',e=>{if(e.target.type!=='search')shDirty=true});
$('#sheet').addEventListener('pointerdown',e=>{shDown=e.target.id==='sheet'});
$('#sheet').addEventListener('click',e=>{const out=e.target.id==='sheet'&&shDown;shDown=false;if(out)sheetAway(closeSheet)});
/* Leaving by a tap outside or Escape asks first when something was typed, so an entry is not lost by accident. */
function sheetAway(go){if(!shDirty){go();return}
 ask(tt('Close without saving what you typed?','Isara nang hindi sine-save ang nilagay mo?'),{yes:tt('Close','Isara'),no:tt('Keep editing','Ituloy')}).then(y=>{if(y)go()})}
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&$('#dlg').hidden&&!$('#sheet').hidden)sheetAway(sheetBack)});

/* In-app dialogs (instead of browser pop-ups). Each returns a promise. */
function dlg(o){return new Promise(res=>{const d=$('#dlg');const prev=document.activeElement;const inp=o.input;
 d.innerHTML='<div class="dlg-in" role="alertdialog" aria-modal="true" aria-labelledby="dlgT"><p id="dlgT" class="dlg-t">'+esc(o.title||'')+'</p>'+(o.msg?'<p class="dlg-m">'+esc(o.msg)+'</p>':'')
 +(inp?'<input id="dlgI" type="'+(inp.type||'text')+'"'+(inp.mode?' inputmode="'+inp.mode+'"':'')+' maxlength="'+(inp.max||60)+'" autocomplete="'+(inp.type==='password'?'new-password':'off')+'" autocapitalize="off" value="'+esc(inp.value||'')+'" placeholder="'+esc(inp.ph||'')+'">':'')
 +'<div class="row" style="margin-top:16px">'+(o.cancel===false?'':'<button class="btn sec grow" id="dlgN">'+esc(o.no||tt('Cancel','Huwag muna'))+'</button>')+'<button class="btn grow'+(o.danger?' red':'')+'" id="dlgY">'+esc(o.yes||'OK')+'</button></div></div>';
 d.hidden=false;const i=d.querySelector('#dlgI');
 const done=v=>{d.hidden=true;d.innerHTML='';document.removeEventListener('keydown',key,true);try{if(prev&&document.contains(prev))prev.focus({preventScroll:true})}catch(e){}res(v)};
 const key=e=>{if(e.key==='Escape'){e.stopPropagation();e.preventDefault();done(inp?null:false)}else if(e.key==='Enter'){e.stopPropagation();e.preventDefault();done(i?i.value:true)}};document.addEventListener('keydown',key,true);
 d.querySelector('#dlgY').onclick=()=>done(i?i.value:true);const n=d.querySelector('#dlgN');if(n)n.onclick=()=>done(inp?null:false);
 d.dataset.cancel='1';d._cancel=()=>done(inp?null:false);
 setTimeout(()=>{try{(i||d.querySelector('#dlgY')).focus()}catch(e){}},30)})}
const ask=(title,o)=>dlg(Object.assign({title,yes:tt('Yes','Oo'),no:tt('No','Hindi')},o||{}));
const tell=(title,msg)=>dlg({title,msg,cancel:false});
const askText=(title,o)=>dlg(Object.assign({title,input:{}},o||{}));
/* Masked PIN pad. Resolves to the PIN, or null when cancelled. */
function pinDialog(title){return new Promise(res=>{const d=$('#dlg');let buf='';
 const done=v=>{d.hidden=true;d.innerHTML='';document.removeEventListener('keydown',key,true);res(v)};
 const press=k=>{if(k==='‹')buf=buf.slice(0,-1);else if(k==='✓'){if(buf.length>=4){done(buf);return}draw(tt('At least 4 numbers','Kahit 4 na numero'));return}else if(buf.length<6)buf+=k;draw()};
 const key=e=>{if(e.key==='Escape'){e.stopPropagation();done(null)}else if(/^\d$/.test(e.key))press(e.key);else if(e.key==='Backspace')press('‹');else if(e.key==='Enter'){e.preventDefault();e.stopPropagation();press('✓')}};
 const draw=msg=>{d.innerHTML='<div class="dlg-in" role="dialog" aria-modal="true" aria-label="'+esc(title)+'" style="text-align:center"><p class="dlg-t">'+esc(title)+'</p><div class="dots">'+[0,1,2,3,4,5].map(i=>'<i class="'+(i<buf.length?'on':'')+'"></i>').join('')+'</div><p class="hint">'+esc(msg||tt('4 to 6 numbers, then ✓','4 hanggang 6 na numero, tapos ✓'))+'</p><div class="pad">'+[1,2,3,4,5,6,7,8,9,'‹',0,'✓'].map(k=>'<button data-pk="'+k+'" aria-label="'+(k==='‹'?'Delete':k==='✓'?'OK':k)+'">'+k+'</button>').join('')+'</div><button class="btn ghost sm" id="pdX" style="margin-top:14px">'+tt('Cancel','Huwag muna')+'</button></div>';
  d.querySelectorAll('[data-pk]').forEach(b=>b.onclick=()=>press(b.dataset.pk));d.querySelector('#pdX').onclick=()=>done(null)};
 d._cancel=()=>done(null);document.addEventListener('keydown',key,true);d.hidden=false;draw()})}
async function askNewPin(name){const a=await pinDialog(tt('New PIN for ','Bagong PIN para kay ')+name);if(a==null)return null;const b=await pinDialog(tt('Type the PIN again','I-type ulit ang PIN'));if(b==null)return null;
 if(a!==b){await tell(tt('The PINs do not match.','Hindi magkapareho ang PIN.'));return null}return a}

/* Phone back button: closes a dialog, then goes back one panel, then returns to Sell, then asks before leaving. */
/* One history entry stands for "a panel is open". Changes are applied one at a time, because history.back() finishes later. */
let hHas=false,hWant=false,hBusy=false,hBase=false;
function hSyncNow(){if(hBusy)return;if(hWant&&!hHas){try{history.pushState({tinda:'sheet'},'');hHas=true}catch(e){}}else if(!hWant&&hHas){hHas=false;hBusy=true;try{history.back()}catch(e){hBusy=false}}}
function hOpen(){hWant=true;hSyncNow()}
function hClose(){hWant=false;setTimeout(hSyncNow,0)}
function hRebase(){if(!hBase&&!hHas&&!hBusy){try{history.pushState({tinda:'base'},'');hBase=true}catch(e){}}}
function hInit(){try{history.replaceState({tinda:'root'},'');history.pushState({tinda:'base'},'');hBase=true}catch(e){}}
window.addEventListener('popstate',()=>{
 if(hBusy){hBusy=false;hSyncNow();return}
 const d=$('#dlg');
 if(!d.hidden){if(d._cancel)d._cancel();if(hHas){hHas=false;hSyncNow()}else{hBase=false;hRebase()}return}
 if(hHas){hHas=false;if(!$('#sheet').hidden)sheetBack();return}
 hBase=false;
 if(!$('#lock').hidden||!$('#welcome').hidden){setTimeout(hRebase,2500);return}
 if(tab!=='sell'&&can('sell')){go('sell');hRebase();return}
 toast(tt('Press back again to leave Tinda','Pindutin ulit ang back para lumabas sa Tinda'));setTimeout(hRebase,2500)});

/* A second tap on the same button within half a second is ignored, so nothing is saved twice. */
let lastClk={el:null,t:0};
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('button,a.btn');if(!b||b.matches('[data-q],[data-k],[data-pk],[data-item],[data-mo],[data-unit],[data-recv]'))return;
 const now=Date.now();if(lastClk.el===b&&now-lastClk.t<500){e.stopImmediatePropagation();e.preventDefault();return}lastClk={el:b,t:now}},true);

/* Auto-lock when PINs are on and nobody has touched the app for a while. */
let lastAct=Date.now();['pointerdown','keydown'].forEach(n=>document.addEventListener(n,()=>{lastAct=Date.now()},true));
const autoMin=()=>st.settings.autolock==null?5:+st.settings.autolock;
function idleCheck(){if(staffOn()&&me()&&autoMin()>0&&Date.now()-lastAct>autoMin()*60000){const d=$('#dlg');if(!d.hidden&&d._cancel)d._cancel();lockNow()}}
setInterval(idleCheck,15000);document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')idleCheck()});
document.addEventListener('keydown',e=>{if($('#lock').hidden||!$('#dlg').hidden||!lockSel)return;if(/^\d$/.test(e.key))pinKey(e.key);else if(e.key==='Backspace')pinKey('‹');else if(e.key==='Enter')pinKey('✓')});

/* ========== Backup with optional password ========== */
const b64=buf=>{const u=new Uint8Array(buf);let s='';for(let i=0;i<u.length;i+=0x8000)s+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(s)};
const unb64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
async function pwKey(pw,salt){const k=await crypto.subtle.importKey('raw',new TextEncoder().encode(pw),'PBKDF2',false,['deriveKey']);return crypto.subtle.deriveKey({name:'PBKDF2',hash:'SHA-256',salt,iterations:150000},k,{name:'AES-GCM',length:256},false,['encrypt','decrypt'])}
async function encryptBackup(json,pw,at){const salt=crypto.getRandomValues(new Uint8Array(16)),iv=crypto.getRandomValues(new Uint8Array(12));const ct=await crypto.subtle.encrypt({name:'AES-GCM',iv},await pwKey(pw,salt),new TextEncoder().encode(json));return JSON.stringify({app:'dunong-tinda',enc:1,at,salt:b64(salt),iv:b64(iv),data:b64(ct)})}
async function decryptBackup(d,pw){const pt=await crypto.subtle.decrypt({name:'AES-GCM',iv:unb64(d.iv)},await pwKey(pw,unb64(d.salt)),unb64(d.data));return JSON.parse(new TextDecoder().decode(pt))}

/* ========== Tips: what needs attention ========== */
function insights(){const now=Date.now(),D=864e5;const dem={},last={};
 st.sales.forEach(s=>{if(s.void)return;s.items.forEach(i=>(i.mv||[]).forEach(([id,q])=>{if(s.t>=now-14*D)dem[id]=(dem[id]||0)+q;if(s.t>(last[id]||0))last[id]=s.t}))});
 const first=st.sales.length?st.sales[0].t:now;const span=Math.min(14,(now-first)/D);
 const reorder=span<3?[]:st.products.filter(p=>p.track&&!p.hide&&dem[p.id]>0).map(p=>{const perDay=dem[p.id]/span;return{p,perDay,days:Math.max(0,(p.stock||0))/perDay,buy:Math.ceil(perDay*7-Math.max(0,p.stock||0))}}).filter(x=>x.days<3&&x.buy>0).sort((a,b)=>a.days-b.days);
 const slow=st.products.filter(p=>p.track&&!p.hide&&!p.ing&&(p.stock||0)>0&&(p.t||0)<now-30*D&&(last[p.id]||0)<now-30*D).map(p=>({p,val:(p.cost||0)*p.stock,days:last[p.id]?Math.floor((now-last[p.id])/D):null})).sort((a,b)=>b.val-a.val);
 const overdue=st.customers.map(c=>{const b=balance(c.id);if(b<=0)return null;const es=st.credit.filter(e=>e.cid===c.id);const pays=es.filter(e=>e.type==='bayad');const since=pays.length?pays[pays.length-1].t:(es[0]?es[0].t:now);return{c,bal:b,days:Math.floor((now-since)/D),paid:pays.length>0}}).filter(x=>x&&x.days>=30).sort((a,b)=>b.bal-a.bal);
 const hrs=new Array(24).fill(0);let n14=0;st.sales.forEach(s=>{if(!s.void&&s.t>=now-14*D){hrs[new Date(s.t).getHours()]+=s.total;n14++}});
 let peak=null;if(n14>=20){let best=0;for(let h=0;h<23;h++){const v=hrs[h]+hrs[h+1];if(v>best){best=v;peak=h}}}
 const t0=startOfDay(now),el=now-t0;const today=sum(st.sales.filter(s=>!s.void&&s.t>=t0),s=>s.total);const lw=sum(st.sales.filter(s=>!s.void&&s.t>=t0-7*D&&s.t<t0-7*D+el),s=>s.total);
 return{reorder,slow,overdue,peak,hrs,today,lw,slowVal:sum(slow,x=>x.val),overVal:sum(overdue,x=>x.bal)}}
const hourName=h=>{const x=h%24;return(x%12||12)+(x<12?' AM':' PM')};
function insightsCard(){const I=insights();const L=[];
 if(I.reorder.length)L.push('🛒 '+I.reorder.length+' '+tt(I.reorder.length===1?'item will run out within 3 days':'items will run out within 3 days','item ang mauubos sa loob ng 3 araw'));
 if(I.overdue.length)L.push('📒 '+I.overdue.length+' '+tt('customers with utang unpaid for 30+ days','suki ang may utang na 30+ araw nang walang bayad')+' ('+peso(I.overVal)+')');
 if(I.slow.length)L.push('🐢 '+peso(I.slowVal)+' '+tt('is tied up in '+I.slow.length+' items that have not sold for 30 days','ang nakatengga sa '+I.slow.length+' item na 30 araw nang hindi nabebenta'));
 if(I.peak!=null)L.push('⏰ '+tt('Busiest time: ','Pinakamabenta: ')+hourName(I.peak)+' – '+hourName(I.peak+2));
 if(I.lw>0&&I.today>0&&Math.abs(I.today-I.lw)/I.lw>=.05){const d=Math.round((I.today-I.lw)/I.lw*100);L.push((d>=0?'📈 ':'📉 ')+tt('Today so far is ','Ngayong araw ay ')+(d>=0?'+':'')+d+'% '+tt('vs the same time last week','kumpara sa parehong oras noong nakaraang linggo'))}
 if(!L.length)return'';
 return'<button class="card tips" data-act="insights"><h3 style="margin:0 0 6px">💡 '+tt('Worth a look','Mga dapat tingnan')+' ›</h3>'+L.map(x=>'<div>'+esc(x)+'</div>').join('')+'</button>'}
function insightsSheet(){const I=insights();
 openSheet('<div class="sh-h"><h2>💡 '+tt('Worth a look','Mga dapat tingnan')+'</h2><button class="x" data-act="close">✕</button></div>'
 +'<h3>🛒 '+tt('Buy soon','Bilhin na')+'</h3>'+(I.reorder.length?'<p class="hint">'+tt('Based on what sold in the last 14 days. "Buy" covers about one week.','Batay sa nabenta sa huling 14 na araw. Ang "bilhin" ay pang-isang linggo.')+'</p><div class="list">'+I.reorder.slice(0,30).map(x=>'<div class="li"><span class="em">'+EM(x.p.emoji)+'</span><span class="mid"><b>'+esc(x.p.name)+'</b><small>'+tt('stock ','stock ')+fq(x.p.stock||0)+' · '+tt('sells about ','mga ')+fq(Math.round(x.perDay*10)/10)+tt(' a day',' kada araw')+' · '+(x.days<1?tt('runs out today','mauubos ngayon'):tt('lasts ','tatagal ng ')+Math.floor(x.days)+tt(' more days',' araw pa'))+'</small></span><span class="amt">'+tt('buy ','bilhin ')+fq(x.buy)+'</span></div>').join('')+'</div>'+(can('orders')?'<button class="btn full" id="inPO">📝 '+tt('Make a purchase order from this','Gumawa ng order mula rito')+'</button>':''):'<p class="soft">'+tt('Nothing is about to run out. Tinda needs about 3 days of sales with stock counting on to suggest what to buy.','Walang malapit maubos. Kailangan ng Tinda ng mga 3 araw na benta na may bilang ng stock para makapagmungkahi.')+'</p>')
 +'<h3>📒 '+tt('Utang to follow up','Utang na dapat singilin')+'</h3>'+(I.overdue.length?'<div class="list">'+I.overdue.slice(0,30).map(x=>'<button class="li" data-cust="'+x.c.id+'"><span class="em">👤</span><span class="mid"><b>'+esc(x.c.name)+'</b><small>'+x.days+' '+(x.paid?tt('days since the last payment','araw mula sa huling bayad'):tt('days with no payment','araw nang walang bayad'))+'</small></span><span class="amt red">'+peso(x.bal)+'</span></button>').join('')+'</div>':'<p class="soft">'+tt('No utang older than 30 days. 👍','Walang utang na lampas 30 araw. 👍')+'</p>')
 +'<h3>🐢 '+tt('Slow items','Mabagal na paninda')+'</h3>'+(I.slow.length?'<p class="hint">'+tt('In stock but not sold for 30 days. Consider a lower price, a bundle, or buying less next time.','May stock pero 30 araw nang hindi nabebenta. Puwedeng babaan ang presyo, i-bundle, o bawasan ang bibilhin sa susunod.')+'</p><div class="list">'+I.slow.slice(0,30).map(x=>'<button class="li" data-edit="'+x.p.id+'"><span class="em">'+EM(x.p.emoji)+'</span><span class="mid"><b>'+esc(x.p.name)+'</b><small>'+fq(x.p.stock)+' '+esc(x.p.base||'pc')+' · '+(x.days==null?tt('never sold','hindi pa nabenta'):x.days+' '+tt('days since last sale','araw mula huling benta'))+'</small></span><span class="amt">'+peso(x.val)+'</span></button>').join('')+'</div>':'<p class="soft">'+tt('No slow items found.','Walang nakitang mabagal na paninda.')+'</p>')
 +(I.peak!=null?'<h3>⏰ '+tt('Sales by hour (last 14 days)','Benta kada oras (huling 14 na araw)')+'</h3><div class="hbar">'+I.hrs.map((v,h)=>({v,h})).filter(x=>x.v>0).map(x=>'<div><span>'+hourName(x.h)+'</span><i style="width:'+Math.max(2,Math.round(x.v/Math.max(...I.hrs)*100))+'%"></i><b>'+peso(Math.round(x.v/14))+'</b></div>').join('')+'</div><p class="hint">'+tt('Average sales per day in each hour.','Karaniwang benta kada araw sa bawat oras.')+'</p>':''),
 el=>{const po=el.querySelector('#inPO');if(po)po.onclick=()=>orderForm({lines:I.reorder.map(x=>({pid:x.p.id,qty:x.buy,cost:x.p.cost||0}))})})}
function iosBanner(){let off=0;try{off=+localStorage.getItem('tinda-ios')||0}catch(e){}const ios=/iPhone|iPad|iPod/.test(navigator.userAgent)&&!navigator.standalone;if(!ios||Date.now()-off<7*864e5)return'';
 return'<div class="banner">📲 <span>'+tt('On iPhone, add Tinda to your Home Screen. If you do not, Safari may delete your records after a week without use.','Sa iPhone, ilagay ang Tinda sa Home Screen. Kung hindi, puwedeng burahin ng Safari ang records mo pagkalipas ng isang linggong hindi nagamit.')+'</span><button class="btn sm" data-act="install">'+tt('How','Paano')+'</button><button class="x" data-act="iosOk" aria-label="'+tt('Dismiss','Isara')+'">✕</button></div>'}
document.addEventListener('click',e=>{const a=e.target.closest('[data-act]');
 if(a){const k=a.dataset.act;e.preventDefault();
  if(k==='close')sheetBack();else if(k==='newItem')itemForm();else if(k==='custom')customSheet();else if(k==='clearCart'){ask(TK(curTicket)?tt('Close this ticket without saving the changes? The ticket stays in Open tickets.','Isara ang ticket nang hindi sine-save ang binago? Mananatili ito sa Open tickets.'):tt('Remove all items from this sale?','Alisin lahat ng item sa benta na ito?')).then(y=>{if(y){unloadCart();closeSheet();renderAll()}})}
  else if(k==='insights')insightsSheet();else if(k==='payMore'){payMore=!payMore;checkoutSheet()}else if(k==='iosOk'){try{localStorage.setItem('tinda-ios',Date.now())}catch(e){}renderAll()}else if(k==='toolsT'){toolsOpen=!toolsOpen;renderItems()}else if(k==='sellSort'){sellSort=sellSort==='top'?'az':'top';try{localStorage.setItem('tinda-sellsort',sellSort)}catch(e){}renderSell()}
  else if(k==='tickets')ticketsSheet();else if(k==='ticketSave')ticketSave();else if(k==='ticketSplit')splitSheet();else if(k==='mods')modsSheet();else if(k==='cats')catSheet();else if(k==='import')importSheet();else if(k==='pzlink')pzSheet();
  else if(k==='newCust')custForm(null,c=>{renderAll();custSheet(c.id)});else if(k==='newCustInline')custForm(null,c=>{order.cid=c.id;checkoutSheet()});
  else if(k==='backup'){if(!$('#sheet').hidden)closeSheet();doBackup()}else if(k==='restore'){if(!$('#sheet').hidden)closeSheet();doRestore()}else if(k==='bkWhy')bkPopSheet('info');else if(k==='move')moveSheet();else if(k==='csv')downloadCSV();else if(k==='kaha'){if(staffOn())shiftSheet();else kahaSheet()}else if(k==='history')historySheet();
  else if(k==='count')countSheet();else if(k==='adjust')adjustForm();else if(k==='invhist')invHistSheet();else if(k==='valuation')valuationSheet();else if(k==='orders')ordersSheet();else if(k==='suppliers')suppliersSheet();else if(k==='labels')labelsSheet();else if(k==='staff')staffSheet();else if(k==='timecards')timecardsSheet();else if(k==='sync')syncSheet();else if(k==='expenses')expensesSheet();else if(k==='settings')settingsSheet();else if(k==='calc')calcSheet();else if(k==='install')doInstall();else if(k==='lock')lockNow();
  else if(k==='scanSell')scanBarcode(code=>{const p=st.products.find(x=>x.barcode===code&&!x.hide);if(p){addToCart(p,unitsOf(p)[0]);toast('✓ '+p.name)}else{toast(tt('No item with barcode ','Walang item na may barcode ')+code)}});
  return}
 const t=e.target.closest('[data-tab]');if(t){go(t.dataset.tab);return}
 const vt=e.target.closest('[data-vg]');if(vt){varPickSheet(vt.dataset.vg);return}
 const it=e.target.closest('[data-item]');if(it){tapItem(P(it.dataset.item));return}
 const ch=e.target.closest('[data-cat]');if(ch){sellCat=ch.dataset.cat;renderSell();return}
 const cu=e.target.closest('[data-cust]');if(cu){custSheet(cu.dataset.cust);return}
 const ed=e.target.closest('[data-edit]');if(ed){itemForm(P(ed.dataset.edit));return}
 const fi=e.target.closest('[data-if]');if(fi){itemsFilter=fi.dataset.if;renderItems();return}
 const ic=e.target.closest('[data-icat]');if(ic){itemsCat=ic.dataset.icat;renderItems();return}
 const vh=e.target.closest('[data-vgrp]');if(vh){varSheet(vh.dataset.vgrp);return}
 const rb=e.target.closest('[data-rby]');if(rb){repByItem=rb.dataset.rby==='i';renderReport();return}
 const pe=e.target.closest('[data-per]');if(pe){repPeriod=pe.dataset.per;renderReport();return}
});
$('#cartBtn').onclick=()=>checkoutSheet();
$('#langBtn').onclick=()=>setLang(lang==='tl'?'en':'tl');
$('#userBtn').onclick=()=>userSheet();
document.querySelectorAll('[data-setlang]').forEach(b=>b.onclick=()=>setLang(b.dataset.setlang));

/* ========== Start ========== */
let setupType='sari';
$('#setupTypes').onclick=e=>{const b=e.target.closest('[data-type]');if(!b)return;setupType=b.dataset.type;$('#setupTypes').querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b))};
$('#setupForm').onsubmit=async e=>{e.preventDefault();const n=$('#setupName').value.trim();if(!n)return;st.settings={...st.settings,name:n,type:setupType,setup:true,created:Date.now()};await saveKV('settings');if(setupType==='carinderia')sellCat='';start()};
['#setupRestore','#setupRestore2'].forEach(s=>$(s).onclick=e=>{e.preventDefault();doRestore()});
document.querySelectorAll('[data-join]').forEach(a=>a.onclick=e=>{e.preventDefault();joinSheet()});
async function start(){applyAB();if(!SYNC_URL)document.querySelectorAll('[data-sync]').forEach(e=>e.remove());Sync.dot();
 if(!st.settings.setup){$('#welcome').hidden=false;$('#app').hidden=true;return}
 $('#welcome').hidden=true;$('#app').hidden=false;pzApply();
 if(isCar()&&st.products.some(p=>p.menu))sellCat='__menu';
 if(staffOn()&&!me()){showLock();return}
 $('#lock').hidden=true;renderAll();setTimeout(bkCheck,800);
 if(DB.mem)toast(tt('Private mode: records will NOT be saved.','Private mode: HINDI mase-save ang records.'));
}
(async()=>{applyAB();await DB.open();await loadAll();
 try{if(navigator.storage&&navigator.storage.persist)navigator.storage.persist()}catch(e){}
 hInit();start();
 if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('sw.js').catch(()=>{});
 Sync.run();
})();
