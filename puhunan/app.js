// Puhunan: product costing and pricing for small food businesses. Made by Dunong (https://dunong.org).
// Everything runs in the browser. Records are kept in this browser's localStorage only.
'use strict';
(function(){
const $=id=>document.getElementById(id);
const SK='puhunan-v1',LK='asenso-lang';
const A=window.AsensoSafe||null;// shared backup text and checks (/shared/asenso-safe.js)
let tindaHas=false;
let lang=document.documentElement.dataset.l==='en'?'en':'tl';
const L=(tl,en)=>lang==='en'?en:tl;

// ================= units =================
// A measuring cup (tasa) is taken as 240 ml, a tablespoon (kutsara) 15 ml, a teaspoon (kutsarita) 5 ml.
const CUP=240;
const U={g:{k:'w',f:1},kg:{k:'w',f:1000},ml:{k:'v',f:1},L:{k:'v',f:1000},tasa:{k:'v',f:CUP},kutsara:{k:'v',f:15},kutsarita:{k:'v',f:5},pc:{k:'c',f:1},dosena:{k:'c',f:12},tray:{k:'c',f:30}};
const UL={g:['g','g'],kg:['kilo','kg'],ml:['ml','ml'],L:['litro','liter'],tasa:['tasa','cup'],kutsara:['kutsara','tbsp'],kutsarita:['kutsarita','tsp'],pc:['piraso','piece'],dosena:['dosena','dozen'],tray:['tray (30 piraso)','tray (30 pieces)'],pk:['buong pack o lata','whole pack or can']};
const BUY_UNITS=['g','kg','ml','L','pc','dosena','tray'];
const USE_UNITS=['g','kg','ml','L','tasa','kutsara','kutsarita','pc','dosena','pk'];
const ul=u=>UL[u]?(lang==='en'?UL[u][1]:UL[u][0]):u;
const BASE_NAME={w:['g','g'],v:['ml','ml'],c:['piraso','piece']};

// Common ingredients: usual pack size in the Philippines (check your label) and grams per 240 ml cup.
// Grams per cup come from the King Arthur Baking ingredient weight chart; "est" marks an estimate.
const PRESETS=[
 {n:['Harina (all-purpose flour)','All-purpose flour'],q:1,u:'kg',gc:120},
 {n:['Bread flour','Bread flour'],q:1,u:'kg',gc:120},
 {n:['Cake flour','Cake flour'],q:1,u:'kg',gc:120},
 {n:['Asukal na puti (white sugar)','White sugar'],q:1,u:'kg',gc:198},
 {n:['Asukal na pula (brown sugar)','Brown sugar'],q:1,u:'kg',gc:213},
 {n:['Powdered sugar','Powdered sugar'],q:500,u:'g',gc:113},
 {n:['Butter','Butter'],q:225,u:'g',gc:227},
 {n:['Margarine','Margarine'],q:225,u:'g',gc:227,est:1},
 {n:['Mantika (vegetable oil)','Vegetable oil'],q:1,u:'L',gc:198},
 {n:['Fresh milk','Fresh milk'],q:1,u:'L',gc:227},
 {n:['Condensada (condensed milk)','Condensed milk'],q:390,u:'g',gc:312},
 {n:['Evaporada (evaporated milk)','Evaporated milk'],q:370,u:'ml',gc:226},
 {n:['All-purpose cream','All-purpose cream'],q:250,u:'ml',gc:227,est:1},
 {n:['Itlog (eggs)','Eggs'],q:1,u:'tray',gp:50},
 {n:['Cocoa powder','Cocoa powder'],q:100,u:'g',gc:84,est:1},
 {n:['Chocolate chips','Chocolate chips'],q:500,u:'g',gc:170},
 {n:['Rolled oats','Rolled oats'],q:400,u:'g',gc:89},
 {n:['Cornstarch','Cornstarch'],q:400,u:'g',gc:112},
 {n:['Baking powder','Baking powder'],q:100,u:'g',gc:192},
 {n:['Baking soda','Baking soda'],q:100,u:'g',gc:288},
 {n:['Asin (salt)','Salt'],q:1,u:'kg',gc:288},
 {n:['Vanilla','Vanilla'],q:60,u:'ml',gc:224},
 {n:['Pulot (honey)','Honey'],q:250,u:'ml',gc:336},
 {n:['Desiccated coconut','Desiccated coconut'],q:250,u:'g',gc:85},
 {n:['Cream cheese','Cream cheese'],q:225,u:'g',gc:227},
 {n:['Peanut butter','Peanut butter'],q:340,u:'g',gc:270},
 {n:['Pasas (raisins)','Raisins'],q:200,u:'g',gc:149},
 {n:['Walnuts (tinadtad)','Walnuts, chopped'],q:100,u:'g',gc:113},
 {n:['Shortening','Shortening'],q:1,u:'kg',gc:184},
 {n:['Malagkit flour (glutinous rice flour)','Glutinous rice flour'],q:500,u:'g',gc:120},
 {n:['Rice flour','Rice flour'],q:500,u:'g',gc:142}
];

// ================= numbers =================
function num(v){const x=parseFloat(String(v==null?'':v).replace(/[₱,\s]/g,''));return isFinite(x)?x:NaN}
const FR={'½':.5,'⅓':1/3,'⅔':2/3,'¼':.25,'¾':.75,'⅛':.125};
// amounts like "2", "1.5", "1/2", "1 1/2", "1½", "¾"
function amt(v){
  let s=String(v==null?'':v).trim().replace(/,/g,'.');if(!s)return NaN;
  let extra=0;const last=s.slice(-1);if(FR[last]){extra=FR[last];s=s.slice(0,-1).trim();if(!s)return extra}
  let m=s.match(/^(\d+(?:\.\d+)?)\s+(\d+)\/(\d+)$/);if(m)return +m[1]+m[2]/m[3]+extra;
  m=s.match(/^(\d+)\/(\d+)$/);if(m)return m[2]>0?m[1]/m[2]+extra:NaN;
  const x=Number(s);return isFinite(x)?x+extra:NaN;
}
const pos=x=>isFinite(x)&&x>0;
function peso(x,d){if(!isFinite(x))return '—';d=d==null?2:d;return (x<0?'−':'')+'₱'+Math.abs(x).toLocaleString('en-PH',{minimumFractionDigits:d,maximumFractionDigits:d})}
function small(x){if(!isFinite(x))return '—';return x>=1?peso(x,2):x>=.01?peso(x,3):peso(x,4)}
function pct(x){if(!isFinite(x))return '—';const p=x*100;return (Math.abs(p)>=100?Math.round(p):Math.round(p*10)/10).toLocaleString('en-PH')+'%'}
function fq(x){if(!isFinite(x))return '—';return (Math.round(x*100)/100).toLocaleString('en-PH')}
function roundUp(x,step){if(!isFinite(x))return NaN;step=+step||0;if(step<=0)return Math.ceil(x*100-1e-6)/100;return Math.ceil(x/step-1e-9)*step}
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
const uid=p=>p+Date.now().toString(36)+Math.random().toString(36).slice(2,7);
const today=()=>new Date().toISOString().slice(0,10);

// ================= state =================
function blank(){return{v:1,set:{lpgPrice:'',lpgHours:'',kwh:'15.59',labor:'94.38',round:'1',fee:'0',ohMode:'batch'},meta:{lastBk:'',changes:'0',snooze:'',bkAt:'',seen:'',snz:'',nopop:''},ings:[],oh:[],prods:[],be:{days:'26',target:'',units:{},q:{fixed:'',price:'',vc:'',fee:'',days:'26',target:'',exp:'',cap:''}}}}
function load(){
  try{const raw=localStorage.getItem(SK);if(raw){const d=JSON.parse(raw);return clean(d)}}catch(e){}
  return blank();
}
const str=(v,n)=>String(v==null?'':v).slice(0,n||80);
const arr=v=>Array.isArray(v)?v:[];
// keep only the fields the app knows, as short strings, so an edited backup cannot break the app
function clean(d){
  const b=blank();if(!d||typeof d!=='object')return b;
  const s=d.set||{};for(const k in b.set)if(s[k]!=null)b.set[k]=str(s[k],20);
  if(!['batch','time','labor'].includes(b.set.ohMode))b.set.ohMode='batch';
  const mt=d.meta||{};for(const k in b.meta)if(mt[k]!=null)b.meta[k]=str(mt[k],20);
  b.ings=arr(d.ings).slice(0,2000).map(i=>({id:str(i.id,40)||uid('i'),name:str(i.name,80),type:i.type==='pack'?'pack':'ing',qty:str(i.qty,20),unit:BUY_UNITS.includes(i.unit)?i.unit:'g',price:str(i.price,20),gc:str(i.gc,20),gp:str(i.gp,20),note:str(i.note,120),gcm:i.gcm?'1':'',at:str(i.at,10),hist:arr(i.hist).slice(-12).map(h=>({p:str(h.p,20),d:str(h.d,10)}))}));
  b.oh=arr(d.oh).slice(0,200).map(o=>({id:str(o.id,40)||uid('o'),name:str(o.name,80),amt:str(o.amt,20),per:['m','y','eq'].includes(o.per)?o.per:'m',life:str(o.life,20)}));
  const P=['kind','yq','yu','ygc','name','made','rej','perPack','bpm','waste','emode','pre','mpl','cap','watts','duty','eman','hrs','rate','method','pct','fee','round','disc','comm','comp','price','costAt','sn','note'];
  b.prods=arr(d.prods).slice(0,500).map(p=>{const o={id:str(p.id,40)||uid('p')};P.forEach(k=>o[k]=str(p[k],k==='note'?400:80));
    if(o.kind!=='sub')o.kind='sell';if(!['g','kg','ml','L','pc'].includes(o.yu))o.yu='g';
    o.items=arr(p.items).slice(0,80).map(r=>({iid:str(r.iid,40),amt:str(r.amt,20),unit:USE_UNITS.includes(r.unit)?r.unit:'g'}));
    o.pack=arr(p.pack).slice(0,40).map(r=>({iid:str(r.iid,40),amt:str(r.amt,20),unit:USE_UNITS.includes(r.unit)?r.unit:'pc',per:['pc','pack','batch'].includes(r.per)?r.per:'pack'}));
    o.other=arr(p.other).slice(0,40).map(r=>({name:str(r.name,80),amt:str(r.amt,20)}));
    return o});
  const be=d.be&&typeof d.be==='object'?d.be:{};
  if(be.days!=null)b.be.days=str(be.days,10);if(be.target!=null)b.be.target=str(be.target,20);
  const bu=be.units&&typeof be.units==='object'?be.units:{};Object.keys(bu).slice(0,500).forEach(k=>{b.be.units[str(k,40)]=str(bu[k],20)});
  const q=be.q&&typeof be.q==='object'?be.q:{};for(const k in b.be.q)if(q[k]!=null)b.be.q[k]=str(q[k],20);
  return b;
}
let S=load();
let saveT=0,dirty=false;
function save(){dirty=true;clearTimeout(saveT);saveT=setTimeout(saveNow,250)}
function saveNow(quiet){clearTimeout(saveT);dirty=false;if(!quiet)S.meta.changes=String((+S.meta.changes||0)+1);try{localStorage.setItem(SK,JSON.stringify(S));linkFeed();if(!quiet&&typeof bkBar==='function'){bkBar();protect()}}catch(e){toast(L('Hindi na-save: puno na ang storage ng browser. Mag-backup at magbura ng luma.','Not saved: the browser storage is full. Make a backup and delete old items.'))}}
window.addEventListener('pagehide',()=>{if(dirty)saveNow()});
// live link to Tinda: after every save, each product's cost and price (centavos) is left in this browser for Tinda,
// which copies them to the items linked to these products (/shared/asenso-safe.js, feedWrite)
function linkFeed(){try{if(!A||!A.feedWrite)return;const items=[];
  sells().forEach(p=>{const r=compute(p);if(!r.ok||!isFinite(r.cpu)||!isFinite(r.price)||r.price<=0)return;
    items.push({id:p.id,name:String(p.name||'—').slice(0,80),per:r.perPack,cost:Math.max(0,Math.round(r.cpu*100)),price:Math.round(r.price*100)})});
  A.feedWrite(items)}catch(e){}}
// another tab changed the records: reload them so this tab never writes over newer data
window.addEventListener('storage',e=>{if(e.key!==SK)return;S=load();if(cur&&!PROD(cur))closeEditor(true);renderAll()});
const ING=id=>S.ings.find(i=>i.id===id);
const PROD=id=>S.prods.find(p=>p.id===id);
function newProd(){return{id:uid('p'),kind:'sell',yq:'',yu:'g',ygc:'',name:'',made:'',rej:'0',perPack:'1',bpm:'',waste:'3',emode:'lpg',pre:'10',mpl:'',cap:'',watts:'',duty:'100',eman:'',hrs:'',rate:'',method:'markup',pct:'50',fee:'',round:'',disc:'20',comm:'25',comp:'',price:'',costAt:'',sn:'',note:'',items:[],pack:[],other:[]}}

// ================= costing core =================
function baseQty(i){const u=U[i.unit];return u?num(i.qty)*u.f:NaN}
function kindOf(i){return U[i.unit]?U[i.unit].k:null}
// convert an amount in a recipe unit into the ingredient's own base unit (g, ml or piece)
function convert(i,a,unit){
  if(!(a>=0))return{err:'amt'};
  const bq=baseQty(i),k=kindOf(i);if(!pos(bq))return{err:'pack'};
  if(unit==='pk')return{q:a*bq};
  const u=U[unit];if(!u)return{err:'unit'};
  const x=a*u.f,gc=num(i.gc),gp=num(i.gp);
  if(u.k===k)return{q:x};
  let g;
  if(u.k==='w')g=x;else if(u.k==='v'){if(!pos(gc))return{err:'gc'};g=x/CUP*gc}else{if(!pos(gp))return{err:'gp'};g=x*gp}
  if(k==='w')return{q:g};
  if(k==='v'){if(!pos(gc))return{err:'gc'};return{q:g/gc*CUP}}
  if(!pos(gp))return{err:'gp'};return{q:g/gp};
}
function lineCost(i,a,unit){
  const r=convert(i,a,unit);if(r.err)return r;
  const p=num(i.price);if(!(p>=0))return{err:'price'};
  return{q:r.q,c:p*r.q/baseQty(i)};
}
const ERRS={amt:['Walang dami','No amount'],pack:['Walang laki ng pack','No pack size'],price:['Walang presyo','No price'],gc:['Kailangan ang timbang ng 1 tasa','Needs the weight of 1 cup'],gp:['Kailangan ang timbang ng 1 piraso','Needs the weight of 1 piece'],unit:['Maling sukat','Wrong unit'],gone:['Wala na sa listahan','No longer in the list'],cycle:['Ginagamit ang sarili nito','Uses itself'],suberr:['Kulang ang sub-recipe','Sub-recipe is incomplete']};
const errText=e=>ERRS[e]?L(ERRS[e][0],ERRS[e][1]):e;
function ohMonthly(o){const a=num(o.amt)||0;if(o.per==='y')return a/12;if(o.per==='eq')return pos(num(o.life))?a/num(o.life):0;return a}
function monthlyOH(){return S.oh.reduce((s,o)=>s+ohMonthly(o),0)}
const sells=()=>S.prods.filter(p=>p.kind!=='sub');
function totalBPM(){return sells().reduce((s,p)=>s+(pos(num(p.bpm))?num(p.bpm):0),0)}
// oven or stove minutes of one batch (preheat + loads × minutes per load)
function prodMins(p){if(p.emode==='none')return 0;const cap=num(p.cap),made=num(p.made);const loads=pos(cap)&&pos(made)?Math.ceil(made/cap-1e-9):1;return (Math.max(0,num(p.pre))||0)+loads*(Math.max(0,num(p.mpl))||0)}
// weight of one batch when sharing monthly costs: equal per batch, by oven/stove minutes, or by labor hours
function ohMode(){const m=S.set.ohMode;if(m==='batch')return 'batch';const tw=sells().reduce((s,p)=>s+(pos(num(p.bpm))?num(p.bpm)*ohUnit(p,m):0),0);return tw>0?m:'batch'}
function ohUnit(p,m){return m==='time'?prodMins(p):m==='labor'?Math.max(0,num(p.hrs))||0:1}
function ohPerBatch(p){const F=monthlyOH(),m=ohMode();if(!(F>0)||p.kind==='sub'||!pos(num(p.bpm)))return 0;const tw=sells().reduce((s,x)=>s+(pos(num(x.bpm))?num(x.bpm)*ohUnit(x,m):0),0);return tw>0?F*ohUnit(p,m)/tw:0}
function pctIn(v,def){const x=num(v);return isFinite(x)?Math.min(Math.max(x,0),99.9):def}

// a sub-recipe (dough, frosting, filling) used inside another product behaves like an ingredient:
// its "pack" is one batch of it (yield), and its "price" is that batch's cost
function subYield(p){return U[p.yu]?num(p.yq)*U[p.yu].f:NaN}
function src(iid,seen){
  if(!iid)return null;
  if(iid.slice(0,2)!=='s:')return ING(iid)||null;
  const sp=PROD(iid.slice(2));if(!sp||sp.kind!=='sub')return null;
  if(seen&&seen.has(sp.id))return{id:iid,name:sp.name||'—',sub:1,cycle:1};
  const rs=compute(sp,new Set(seen||[]));
  return{id:iid,name:sp.name||'—',sub:1,qty:sp.yq,unit:sp.yu,price:String(rs.total),gc:sp.ygc,gp:'',gcm:'1',bad:!rs.ok||rs.errs.length>0};
}
function compute(p,seen){
  seen=seen||new Set();seen.add(p.id);
  const st=S.set,r={errs:[],lines:[],plines:[],sub:p.kind==='sub'};
  let ing=0;
  p.items.forEach((it,ix)=>{const g=src(it.iid,seen);if(!g){if(it.iid)r.errs.push({ix,name:'?',err:'gone'});r.lines.push({ix,c:0,err:it.iid?'gone':'pick'});return}
    if(g.cycle||g.bad){const e=g.cycle?'cycle':'suberr';r.errs.push({ix,name:g.name,err:e});r.lines.push({ix,name:g.name,c:0,err:e});return}
    const lc=lineCost(g,amt(it.amt),it.unit);
    if(lc.err){r.errs.push({ix,name:g.name,err:lc.err});r.lines.push({ix,name:g.name,c:0,err:lc.err});return}
    ing+=lc.c;r.lines.push({ix,iid:g.id,name:g.name,c:lc.c,q:lc.q,unit:it.unit,sub:!!g.sub})});
  r.ing=ing;r.waste=pctIn(p.waste,0);r.ingW=ing*(1+r.waste/100);
  if(r.sub){
    r.cap=num(p.cap);r.loads=1;r.mins=prodMins(p);r.en=0;r.enNote='';
    if(p.emode==='lpg'){const tp=num(st.lpgPrice),th=num(st.lpgHours);if(pos(tp)&&pos(th))r.en=tp/(th*60)*r.mins;else if(r.mins>0)r.enNote='lpgset'}
    else if(p.emode==='elec'){const w=num(p.watts),k=num(st.kwh);const d=pctIn(p.duty,100)/100;if(pos(w)&&pos(k)){r.kwh=w/1000*r.mins/60*d;r.en=r.kwh*k}else if(r.mins>0)r.enNote='elecset'}
    else if(p.emode==='manual')r.en=Math.max(0,num(p.eman))||0;
    r.rate=pos(num(p.rate))?num(p.rate):Math.max(0,num(st.labor))||0;r.hrs=Math.max(0,num(p.hrs))||0;r.lab=r.hrs*r.rate;
    r.oth=p.other.reduce((s,o)=>s+(Math.max(0,num(o.amt))||0),0);r.pk=0;r.oh=0;
    r.var=r.ingW+r.en+r.lab+r.oth;r.total=r.var;r.yb=subYield(p);r.ok=pos(r.yb)&&p.items.length>0;r.perBase=r.ok?r.total/r.yb:NaN;
    return r;
  }
  r.made=num(p.made);r.rej=Math.max(0,num(p.rej)||0);r.good=r.made-r.rej;
  r.perPack=Math.max(1,Math.round(num(p.perPack))||1);r.packs=r.good/r.perPack;
  r.ok=pos(r.made)&&pos(r.good);
  // packaging
  let pk=0;
  p.pack.forEach((it,ix)=>{const g=ING(it.iid);if(!g){if(it.iid)r.errs.push({ix,pack:1,name:'?',err:'gone'});r.plines.push({ix,c:0,err:it.iid?'gone':'pick'});return}
    const a=amt(it.amt);const n=it.per==='pc'?r.good:it.per==='pack'?r.packs:1;
    const lc=lineCost(g,a*(r.ok?n:0),it.unit);
    if(lc.err){r.errs.push({ix,pack:1,name:g.name,err:lc.err});r.plines.push({ix,name:g.name,c:0,err:lc.err});return}
    pk+=lc.c;r.plines.push({ix,iid:g.id,name:g.name,c:lc.c,q:lc.q,each:r.ok&&n>0?lc.c/n:NaN})});
  r.pk=pk;
  // cooking energy
  r.cap=num(p.cap);r.loads=pos(r.cap)&&pos(r.made)?Math.ceil(r.made/r.cap-1e-9):1;
  r.mins=(Math.max(0,num(p.pre))||0)+r.loads*(Math.max(0,num(p.mpl))||0);
  r.en=0;r.enNote='';
  if(p.emode==='lpg'){const tp=num(st.lpgPrice),th=num(st.lpgHours);if(pos(tp)&&pos(th))r.en=tp/(th*60)*r.mins;else if(r.mins>0)r.enNote='lpgset'}
  else if(p.emode==='elec'){const w=num(p.watts),k=num(st.kwh);const d=pctIn(p.duty,100)/100;if(pos(w)&&pos(k)){r.kwh=w/1000*r.mins/60*d;r.en=r.kwh*k}else if(r.mins>0)r.enNote='elecset'}
  else if(p.emode==='manual')r.en=Math.max(0,num(p.eman))||0;
  // labor
  r.rate=pos(num(p.rate))?num(p.rate):Math.max(0,num(st.labor))||0;r.hrs=Math.max(0,num(p.hrs))||0;r.lab=r.hrs*r.rate;
  r.oth=p.other.reduce((s,o)=>s+(Math.max(0,num(o.amt))||0),0);
  // overhead shared by batches made in a month
  r.ohM=monthlyOH();r.tb=totalBPM();r.bpm=num(p.bpm);
  r.oh=ohPerBatch(p);r.ohMode=ohMode();
  r.var=r.ingW+r.pk+r.en+r.lab+r.oth;r.total=r.var+r.oh;
  r.cpc=r.ok?r.total/r.good:NaN;r.cpu=r.ok?r.total/r.packs:NaN;r.vpu=r.ok?r.var/r.packs:NaN;
  // price
  r.fee=pctIn(p.fee!==''?p.fee:st.fee,0)/100;
  r.step=p.round!==''&&isFinite(num(p.round))?num(p.round):num(st.round)||0;
  const m=Math.max(0,num(p.pct)||0)/100;r.m=m;r.method=p.method==='margin'?'margin':'markup';
  const base=r.method==='margin'?(m<1?r.cpu/(1-m):NaN):r.cpu*(1+m);
  r.sugg=roundUp(base/(1-r.fee),r.step);
  r.chosen=pos(num(p.price));r.price=r.chosen?num(p.price):r.sugg;
  r.net=r.price*(1-r.fee);r.profit=r.net-r.cpu;r.margin=r.price>0?r.profit/r.price:NaN;r.markup=r.cpu>0?r.profit/r.cpu:NaN;
  r.disc=pctIn(p.disc,0)/100;r.rprice=r.price*(1-r.disc);r.rprofit=r.rprice*(1-r.fee)-r.cpu;
  r.comm=pctIn(p.comm,0)/100;const keep=1-r.comm-r.fee;
  r.appSame=r.price*keep-r.cpu;r.appNeed=keep>0?roundUp((r.cpu+Math.max(r.profit,0))/keep,r.step):NaN;
  r.units=pos(r.bpm)&&r.ok?r.packs*r.bpm:NaN;r.profitM=r.profit*r.units;r.salesM=r.price*r.units;
  r.ohShare=r.oh*(pos(r.bpm)?r.bpm:0);const cm=r.net-r.vpu;r.cm=cm;
  r.be=r.ohShare>0?(cm>0?r.ohShare/cm:Infinity):0;
  r.comp=num(p.comp);
  r.costAt=num(p.costAt);
  return r;
}

// ================= checks: likely typos and rough estimates =================
function gramsOf(g,q){const k=kindOf(g);if(k==='w')return q;if(k==='v')return pos(num(g.gc))?q/CUP*num(g.gc):q;if(k==='c')return pos(num(g.gp))?q*num(g.gp):NaN;return NaN}
function checks(p,r){
  const out=[],add=(tl,en)=>out.push(L(tl,en));
  const items=r.lines.filter(l=>l.iid&&!l.err).map(l=>({l,g:src(l.iid)})).filter(x=>x.g);
  const unit=r.sub?'':r.perPack>1?L('pack','pack'):L('piraso','piece');
  items.forEach(({l,g})=>{if(g.sub)return;const bq=baseQty(g);
    if(bq>0&&l.q>40*bq)add('Napakarami ng '+g.name+': '+fq(l.q/bq)+' pack sa isang batch. Tama ba ang dami at sukat (gramo o kilo, kutsara o tasa)?','A lot of '+g.name+': '+fq(l.q/bq)+' packs in one batch. Are the amount and unit right (grams or kilos, spoon or cup)?');
    const k=kindOf(g),pb=perBase(g);
    if(k!=='c'&&isFinite(pb)){const perK=pb*1000,u=k==='v'?L('litro','liter'):L('kilo','kilo');
      if(perK>10000)add('Mukhang mahal ang '+g.name+': '+peso(perK,0)+' kada '+u+'. Tama ba ang laman ng pack (hal. 1 kilo at hindi 1 gramo)?',g.name+' looks expensive: '+peso(perK,0)+' per '+u+'. Is the pack size right (e.g. 1 kilo, not 1 gram)?');
      else if(perK>0&&perK<2)add('Mukhang mura ang '+g.name+': '+peso(perK,2)+' kada '+u+'. Tama ba ang presyo at laman ng pack?',g.name+' looks cheap: '+peso(perK,2)+' per '+u+'. Are the price and pack size right?')}
  });
  if(items.length>=3&&r.ing>0){const top=items.reduce((a,b)=>b.l.c>a.l.c?b:a);if(top.l.c/r.ing>.85)add('Ang '+top.g.name+' ay '+pct(top.l.c/r.ing)+' ng gastos sa sangkap. Kung hindi ito inaasahan, suriin ang dami o presyo nito.',top.g.name+' is '+pct(top.l.c/r.ing)+' of the ingredient cost. If that is unexpected, check its amount or price.')}
  let grams=0,known=0;items.forEach(({l,g})=>{const x=gramsOf(g,l.q);if(isFinite(x)){grams+=x;known+=l.c}});
  const enough=r.ing>0&&known/r.ing>.6;
  if(!r.sub&&pos(r.made)&&enough){const per=grams/r.made;
    if(per>3000)add('Mga '+fq(Math.round(per))+' g ng sangkap kada piraso. Tama ba ang bilang ng nagagawa o ang dami ng sangkap?','About '+fq(Math.round(per))+' g of ingredients per piece. Are the pieces made or the amounts right?');
    else if(per<1)add('Wala pang 1 g ng sangkap kada piraso. Tama ba ang bilang ng nagagawa o ang sukat (gramo o kilo)?','Less than 1 g of ingredients per piece. Are the pieces made or the units (grams or kilos) right?')}
  if(r.sub&&enough&&U[p.yu]&&U[p.yu].k==='w'&&pos(r.yb)){const ratio=r.yb/grams;
    if(ratio>2||ratio<.3)add('Ang dami ng nagagawa ('+fq(r.yb)+' g) ay malayo sa timbang ng mga sangkap (mga '+fq(Math.round(grams))+' g). Tama ba?','The yield ('+fq(r.yb)+' g) is far from the weight of the ingredients (about '+fq(Math.round(grams))+' g). Is it right?')}
  if(r.hrs>16)add('Higit 16 na oras ang paggawa ng isang batch. Tama ba ang oras?','Over 16 labor hours for one batch. Are the hours right?');
  if(num(p.mpl)>240)add('Higit 4 na oras kada salang. Tama ba ang minuto?','Over 4 hours per load. Are the minutes right?');
  if(!r.sub&&isFinite(r.markup)&&r.markup>4&&!r.errs.length)add('Napakalaki ng patong ('+pct(r.markup)+'). Baka may kulang na sangkap, packaging o gastos.','A very large markup ('+pct(r.markup)+'). An ingredient, packaging or cost may be missing.');
  // cup and spoon weights are estimates unless the seller weighed their own cup
  const cups=items.filter(({l,g})=>!g.sub&&kindOf(g)!=='v'&&!g.gcm&&(l.unit==='tasa'||l.unit==='kutsara'||l.unit==='kutsarita'));
  if(cups.length){const c=cups.reduce((a,x)=>a+x.l.c,0)*(1+r.waste/100),names=[...new Set(cups.map(x=>x.g.name))].join(', ');
    const per=!r.sub&&r.packs>0?c*.15/r.packs:NaN;
    add('Tasa o kutsara ang sukat ng '+names+'. Tantiya lang ang timbang ng 1 tasa, kaya puwedeng ±15% ang gastos nila'+(isFinite(per)?' (mga ±'+small(per)+' kada '+unit+')':' (mga ±'+peso(c*.15)+' kada batch)')+'. Timbangin ang isang tasa sa sarili mong kusina at ilagay sa sangkap, o isulat ang recipe sa gramo.',
        names+' '+(cups.length>1?'are':'is')+' measured in cups or spoons. The weight of 1 cup is an estimate, so their cost can be off by ±15%'+(isFinite(per)?' (about ±'+small(per)+' per '+unit+')':' (about ±'+peso(c*.15)+' per batch)')+'. Weigh a cup in your own kitchen and enter it on the ingredient, or write the recipe in grams.')}
  return out;
}

// ================= insights (optimization guide for this product) =================
function insights(p,r){
  const out=[],add=(lvl,tl,en)=>out.push({lvl,t:L(tl,en)});
  if(!r.ok)return out;
  const unit=r.perPack>1?L('pack','pack'):L('piraso','piece');
  if(r.price<=r.cpu)add('bad','Lugi ka sa presyong '+peso(r.price)+'. Ang gastos kada '+unit+' ay '+peso(r.cpu)+'.','You lose money at '+peso(r.price)+'. Your cost per '+unit+' is '+peso(r.cpu)+'.');
  else if(r.margin<.2)add('warn','Maliit ang tubo: '+pct(r.margin)+' lang ng presyo. Konting pagtaas ng sangkap, lugi na. Tingnan kung kaya ang mas mataas na presyo o mas mababang gastos.','Thin profit: only '+pct(r.margin)+' of the price. A small rise in ingredient prices would wipe it out. See if a higher price or lower costs are possible.');
  if(isFinite(r.costAt)&&r.costAt>0&&r.cpu>r.costAt*1.02)add('warn','Tumaas ang gastos mula nang itakda mo ang presyo: '+peso(r.costAt)+' noon, '+peso(r.cpu)+' ngayon (+'+pct(r.cpu/r.costAt-1)+'). Suriin ang presyo.','Your cost went up since you set the price: '+peso(r.costAt)+' then, '+peso(r.cpu)+' now (+'+pct(r.cpu/r.costAt-1)+'). Review your price.');
  if(pos(r.comp)){
    if(r.comp<r.cpu)add('bad','Mas mababa ang presyo ng kakumpitensya ('+peso(r.comp)+') kaysa sa gastos mo. Huwag sabayan ang presyo; ipakita kung bakit mas sulit ang iyo, o hanapan ng tipid ang recipe.','The competitor price ('+peso(r.comp)+') is below your cost. Do not match it; show why yours is worth more, or find savings in the recipe.');
    else if(r.price>r.comp*1.15)add('tip','Mas mahal ka nang '+pct(r.price/r.comp-1)+' kaysa kakumpitensya. Ayos lang kung mas malaki, mas masarap o mas maganda ang packaging mo; sabihin ito sa post at label.','You are '+pct(r.price/r.comp-1)+' above the competitor. That is fine if yours is bigger, tastier or better packed; say so in your posts and label.');
  }
  // biggest cost drivers
  const lines=r.lines.filter(l=>l.c>0).map(l=>({n:l.name,c:l.c*(1+r.waste/100)}));
  r.plines.filter(l=>l.c>0).forEach(l=>lines.push({n:l.name,c:l.c,pk:1}));
  lines.sort((a,b)=>b.c-a.c);
  const top=lines[0];
  if(top&&r.total>0&&top.c/r.total>=.2){
    add('tip','Pinakamalaking gastos: '+top.n+' ('+pct(top.c/r.total)+' ng buong batch). Dito pinakamalaki ang tipid: ihambing ang presyo sa palengke, grocery at online, bumili nang maramihan kung hindi masisira bago maubos, at timbangin para walang sobra.','Biggest cost: '+top.n+' ('+pct(top.c/r.total)+' of the batch). Savings here count most: compare prices at the market, grocery and online, buy in bulk if it will not spoil before you use it, and weigh it so nothing is over.');
  }
  const t3=lines.slice(0,3);
  if(t3.length&&pos(r.packs))add('tip','Kung tumaas nang 10% ang presyo: '+t3.map(x=>x.n+' +'+small(x.c*.1/r.packs)).join(', ')+' kada '+unit+'. Ilista ang presyo tuwing mamimili para makita agad.','If prices rise 10%: '+t3.map(x=>x.n+' +'+small(x.c*.1/r.packs)).join(', ')+' per '+unit+'. Record prices each time you shop so you notice early.');
  if(r.made>0&&r.rej/r.made>.05)add('warn','Mataas ang sira o tira: '+fq(r.rej)+' sa '+fq(r.made)+' ('+pct(r.rej/r.made)+'). Ang bawat sira ay pasanin ng natitirang piraso. Gumamit ng parehong scoop o timbang sa bawat piraso, i-check ang init ng oven gamit ang oven thermometer, at isulat ang standard na recipe.','High rejects: '+fq(r.rej)+' of '+fq(r.made)+' ('+pct(r.rej/r.made)+'). The good pieces carry the cost of every reject. Use the same scoop or weight per piece, check your oven heat with an oven thermometer, and write down a standard recipe.');
  if(r.total>0&&r.pk/r.total>.2)add('tip','Malaki ang packaging: '+pct(r.pk/r.total)+' ng gastos. Bumili ng packaging nang maramihan, gumamit ng isang label sa halip na marami, o mag-alok ng mas malaking pack (hal. 6 o 12) para mas mura ang packaging kada piraso.','Packaging is large: '+pct(r.pk/r.total)+' of the cost. Buy packaging in bulk, use one label instead of several, or offer a bigger pack (6 or 12) so packaging costs less per piece.');
  if(pos(r.cap)&&r.loads>0){const full=r.loads*r.cap,util=r.made/full;
    if(util<.85){const per=r.en/r.made,perFull=r.en/full;
      add('tip','Hindi puno ang huling salang sa oven: '+fq(r.made)+' piraso sa '+r.loads+' salang na kasya ang '+fq(full)+'. Gawing '+fq(full)+' piraso ang batch o bawasan ng isang salang. '+(r.en>0?'Bababa ang gastos sa gas o kuryente mula '+small(per)+' sa mga '+small(perFull)+' kada piraso.':''),'Your last oven load is not full: '+fq(r.made)+' pieces in '+r.loads+' loads that fit '+fq(full)+'. Make the batch '+fq(full)+' pieces or drop a load. '+(r.en>0?'Fuel cost per piece would fall from '+small(per)+' to about '+small(perFull)+'.':''))}}
  if(r.lab===0)add('warn','Walang bayad sa oras ng paggawa. Kahit ikaw ang gumagawa, isama ang oras mo; kung hindi, ang "tubo" ay sahod mo lang pala, at hindi mo kayang kumuha ng katulong paglaki ng order.','No labor cost. Even if you make it yourself, count your time; otherwise your "profit" is only your wage, and you cannot afford a helper when orders grow.');
  if(r.en===0&&p.emode!=='none'&&p.emode!=='manual'){
    if(r.enNote==='lpgset')add('warn','Hindi pa kasama ang gas. Ilagay ang presyo ng tangke at ilang oras ito tumatagal sa Buwanang gastos › Mga rate.','Gas is not counted yet. Enter the tank price and how many hours it lasts in Monthly costs › Rates.');
    else if(r.enNote==='elecset')add('warn','Hindi pa kasama ang kuryente. Ilagay ang watts ng oven (nasa label) at ang rate kada kWh.','Electricity is not counted yet. Enter the oven watts (on its label) and the rate per kWh.');
    else add('tip','Walang gastos sa pagluluto. Ilagay ang minuto sa oven o kalan para maisama ang gas o kuryente.','No cooking cost. Enter the oven or stove minutes so gas or electricity is counted.');}
  if(r.ohM===0)add('tip','Wala pang buwanang gastos (renta, internet, permit, pagkasira ng oven). Ilagay ito sa Buwanang gastos para kasama sa presyo.','No monthly costs yet (rent, internet, permits, oven wear). Add them in Monthly costs so your price covers them.');
  else if(!pos(r.bpm))add('warn','Ilagay kung ilang batch ang nagagawa mo kada buwan para maihati nang tama ang buwanang gastos.','Enter how many batches you make each month so monthly costs are shared correctly.');
  else if(isFinite(r.be)&&r.be>0&&isFinite(r.units)){
    if(r.be===Infinity)add('bad','Sa presyong ito, hindi kailanman mababawi ang buwanang gastos.','At this price, monthly costs are never covered.');
    else if(r.be>r.units)add('warn','Kailangan ng '+fq(Math.ceil(r.be))+' '+unit+' kada buwan para mabawi ang bahagi ng buwanang gastos, pero '+fq(r.units)+' lang ang plano mo. Dagdagan ang benta o itaas ang presyo.','You need '+fq(Math.ceil(r.be))+' '+unit+'s a month to cover this product\'s share of monthly costs, but you plan '+fq(r.units)+'. Sell more or raise the price.');}
  if(r.comm>0&&r.appSame<0)add('warn','Sa delivery app, lugi ka kung parehong presyo. Ilagay sa app ang mga '+peso(r.appNeed)+' para pareho ang tubo mo.','On a delivery app you lose money at the same price. List it at about '+peso(r.appNeed)+' to keep your profit.');
  return out;
}

// ================= language =================
function applyLang(){
  document.documentElement.dataset.l=lang;document.documentElement.lang=lang==='tl'?'fil':'en';
  document.querySelectorAll('.lgb').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.l===lang)));
  renderAll();
}
document.querySelectorAll('.lgb').forEach(b=>b.addEventListener('click',()=>{lang=b.dataset.l;try{localStorage.setItem(LK,lang)}catch(e){}applyLang()}));

// ================= small UI helpers =================
let toastT=0;
function toast(msg){const t=$('toast');t.textContent=msg;t.hidden=false;clearTimeout(toastT);toastT=setTimeout(()=>{t.hidden=true},3200)}
function ask(msg,ok){return new Promise(res=>{const d=$('cf');$('cfMsg').textContent=msg;$('cfOk').textContent=ok||L('Oo','Yes');$('cfNo').textContent=L('Huwag','Cancel');
  const done=v=>{d.close();$('cfOk').onclick=$('cfNo').onclick=null;res(v)};$('cfOk').onclick=()=>done(true);$('cfNo').onclick=()=>done(false);d.oncancel=e=>{e.preventDefault();done(false)};d.showModal()})}
function opt(v,label,sel){return '<option value="'+esc(v)+'"'+(sel?' selected':'')+'>'+esc(label)+'</option>'}
function dl(name,text,type){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type}));a.download=name;document.body.append(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},500)}
function perBase(i){const bq=baseQty(i),p=num(i.price);return pos(bq)&&p>=0?p/bq:NaN}
function ingSummary(i){
  const k=kindOf(i),pb=perBase(i);if(!isFinite(pb))return L('Kulang ang detalye','Missing details');
  const bn=BASE_NAME[k]?(lang==='en'?BASE_NAME[k][1]:BASE_NAME[k][0]):'';
  let s=small(pb)+' / '+bn;
  if(k==='w'&&pos(num(i.gc)))s+=' · '+peso(pb*num(i.gc))+' / '+ul('tasa');
  if(k==='v')s+=' · '+peso(pb*CUP)+' / '+ul('tasa');
  return s;
}

// ================= tabs and views =================
const tabs=[...document.querySelectorAll('[role=tab]')];
function showTab(t){tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',String(on));x.tabIndex=on?0:-1;$(x.getAttribute('aria-controls')).hidden=!on});if(cur)closeEditor(true);if(t.id==='tab-b')renderBE()}
tabs.forEach((t,i)=>{t.addEventListener('click',()=>showTab(t));t.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();const n=tabs[(i+(e.key==='ArrowRight'?1:tabs.length-1))%tabs.length];showTab(n);n.focus()}})});
let cur=null;// id of product open in the editor

function renderAll(){renderProds();renderIngs();renderOH();renderBE();bkBar();bkInfo();protect();if(cur&&PROD(cur))renderEditor();}

// ---------- product list ----------
// the shared home-screen invite (/shared/install-card.js): after the first product with a recipe
let icard=null;
function installCard(){if(!window.DunongInstall)return;
 if(!icard)icard=DunongInstall({box:$('icard'),app:'Puhunan',icon:'/puhunan/puhunan-icon-192.png',key:'puhunan',lang:()=>lang,when:()=>!cur&&S.prods.some(p=>p.items.length>0),
  why:{tl:'Isang tap na lang kapag nagbago ang presyo ng sangkap, at gumagana kahit walang internet.',en:'One tap away when ingredient prices change, and it works without internet.'},
  iosNote:{tl:'May records ka na rito? Mag-backup muna. Hiwalay ang records ng naka-install na app sa iPhone, kaya i-restore mo roon ang backup.',en:'Already have records here? Back up first. On iPhone the installed app keeps its own records, so restore the backup there.'},
  inAppNote:{tl:'May records ka na rito? Mag-backup muna. Hindi kusang lilipat ang mga ito sa ibang browser.',en:'Already have records here? Back up first. They do not move to another browser by themselves.'}});
 else icard.draw()}
function renderProds(){installCard();
  const box=$('plist');
  if(!S.prods.length){
    box.innerHTML='<div class="empty"><p><b>'+L('Wala pang produkto.','No products yet.')+'</b> '+L('Magdagdag ng produkto at ilagay ang recipe ng isang batch. Kukuwentahin ang gastos kada piraso at ang tamang presyo.','Add a product and enter the recipe for one batch. It works out the cost per piece and the right price.')+'</p><button type="button" class="ghost" id="sample">🍪 '+L('Subukan ang halimbawa: chocolate chip cookies','Try the example: chocolate chip cookies')+'</button></div>';
    return}
  const sell=S.prods.filter(p=>p.kind!=='sub'),subs=S.prods.filter(p=>p.kind==='sub');
  box.innerHTML=sell.map(p=>{const r=compute(p);const u=r.perPack>1?L('pack ng ','pack of ')+r.perPack:L('piraso','piece');
    const flag=!r.ok||r.errs.length?'<span class="pill warn">'+L('Kulang','Incomplete')+'</span>':r.price<=r.cpu?'<span class="pill bad">'+L('Lugi','Loss')+'</span>':r.margin<.2?'<span class="pill warn">'+L('Maliit ang tubo','Thin profit')+'</span>':'<span class="pill ok">'+pct(r.margin)+' '+L('tubo','margin')+'</span>';
    return '<button type="button" class="pcard" data-open="'+esc(p.id)+'"><span class="pn">'+esc(p.name||L('Walang pangalan','Untitled'))+'</span><span class="pm">'+L('Gastos','Cost')+' '+peso(r.cpu)+' · '+L('Presyo','Price')+' '+peso(r.price)+' <small>/ '+esc(u)+'</small></span>'+flag+'</button>'}).join('')
   +(subs.length?'<h3>'+L('Sub-recipe (pang-sangkap sa ibang produkto)','Sub-recipes (used inside other products)')+'</h3>'+subs.map(p=>{const r=compute(p);
     return '<button type="button" class="pcard" data-open="'+esc(p.id)+'"><span class="pn">'+esc(p.name||L('Walang pangalan','Untitled'))+'</span><span class="pm">'+L('Isang batch: ','One batch: ')+peso(r.total)+' · '+subPer(p,r)+'</span><span class="pill '+(r.ok&&!r.errs.length?'ok':'warn')+'">Sub-recipe</span></button>'}).join(''):'');
}
function subPer(p,r){if(!r.ok)return '—';const k=U[p.yu].k;return k==='c'?small(r.perBase)+' / '+L('piraso','piece'):peso(r.perBase*100)+' / 100 '+(k==='v'?'ml':'g')}
// ---------- ingredient library ----------
function renderIngs(){
  const box=$('ilist');const g=t=>S.ings.filter(i=>i.type===t).sort((a,b)=>a.name.localeCompare(b.name));
  const row=i=>{const h=i.hist&&i.hist.length?i.hist[i.hist.length-1]:null;const up=h&&num(h.p)>0&&num(i.price)!==num(h.p)?num(i.price)/num(h.p)-1:NaN;
    return '<button type="button" class="irow" data-ied="'+esc(i.id)+'"><span class="in">'+esc(i.name||'—')+'</span><span class="is">'+esc(fq(num(i.qty)))+' '+esc(ul(i.unit))+' · '+peso(num(i.price))+(isFinite(up)?' <span class="'+(up>0?'up':'down')+'">'+(up>0?'▲ +':'▼ ')+pct(up)+'</span>':'')+'</span><span class="ip">'+esc(ingSummary(i))+'</span></button>'};
  const a=g('ing'),b=g('pack');
  box.innerHTML='<h3>'+L('Sangkap','Ingredients')+' <small>('+a.length+')</small></h3>'+(a.length?a.map(row).join(''):'<p class="hint">'+L('Wala pa. Pindutin ang + Sangkap.','None yet. Tap + Ingredient.')+'</p>')
   +'<h3>Packaging <small>('+b.length+')</small></h3>'+(b.length?b.map(row).join(''):'<p class="hint">'+L('Wala pa. Hal. plastic pouch, kahon, sticker, ribbon.','None yet. E.g. plastic pouch, box, sticker, ribbon.')+'</p>');
}
// ---------- overhead and rates ----------
function renderOH(){
  const box=$('ohlist');
  box.innerHTML=S.oh.map((o,i)=>'<div class="ohrow" data-oi="'+i+'"><label class="f"><span>'+L('Gastos','Cost')+'</span><input type="text" data-ok="name" value="'+esc(o.name)+'" maxlength="80" placeholder="'+esc(L('hal. Internet','e.g. Internet'))+'"></label><label class="f"><span>'+L('Halaga','Amount')+'</span><input type="text" inputmode="decimal" data-ok="amt" value="'+esc(o.amt)+'" placeholder="₱"></label><label class="f"><span>'+L('Gaano kadalas','How often')+'</span><select data-ok="per">'+opt('m',L('Kada buwan','Monthly'),o.per==='m')+opt('y',L('Kada taon','Yearly'),o.per==='y')+opt('eq',L('Gamit (presyo ÷ buwan ng gamit)','Equipment (price ÷ months of use)'),o.per==='eq')+'</select></label><label class="f"'+(o.per==='eq'?'':' hidden')+'><span>'+L('Ilang buwan magagamit','Months of use')+'</span><input type="text" inputmode="numeric" data-ok="life" value="'+esc(o.life)+'" placeholder="36"></label><button type="button" class="rm" data-ohx="'+i+'" aria-label="'+esc(L('Alisin','Remove'))+'">✕</button></div>').join('');
  ohTotal();
  const st=S.set;['lpgPrice','lpgHours','kwh','labor','round','fee'].forEach(k=>{const e=$('s-'+k);if(e&&document.activeElement!==e)e.value=st[k]||''});
  rateHints();
}
function ohTotal(){
  const m=monthlyOH(),tb=totalBPM(),mode=ohMode(),want=S.set.ohMode;
  const rows=sells().filter(p=>pos(num(p.bpm)));
  let h='<div class="row big"><span>'+L('Kabuuang buwanang gastos','Total monthly costs')+'</span><b>'+peso(m)+'</b></div>'
   +'<label class="f" style="margin:10px 0"><span>'+L('Paano hahatiin sa mga produkto','How to share it across products')+'</span><select id="s-ohMode">'+opt('batch',L('Pantay kada batch','Equally per batch'),want==='batch')+opt('time',L('Ayon sa minuto sa oven o kalan','By oven or stove minutes'),want==='time')+opt('labor',L('Ayon sa oras ng paggawa','By labor hours'),want==='labor')+'</select><small>'+L('Kung matagal sa oven o mahirap gawin ang isang produkto, mas malaki ang dapat nitong pasanin.','A product that takes longer in the oven or more work should carry more.')+'</small></label>';
  if(want!=='batch'&&mode==='batch'&&rows.length)h+='<p class="hint">'+L('Wala pang minuto o oras sa mga produkto, kaya pantay kada batch muna.','Products have no minutes or hours yet, so it is shared equally per batch for now.')+'</p>';
  if(m>0&&rows.length)h+='<div class="tw" tabindex="0" role="region" aria-label="'+esc(L('Bahagi ng bawat produkto','Each product\'s share'))+'"><table class="t"><thead><tr><th>'+L('Produkto','Product')+'</th><th class="n">'+L('Batch/buwan','Batches/month')+'</th><th class="n">'+L('Kada batch','Per batch')+'</th><th class="n">'+L('Kada buwan','Per month')+'</th></tr></thead><tbody>'
   +rows.map(p=>{const b=ohPerBatch(p);return '<tr><td>'+esc(p.name||'—')+'</td><td class="n">'+fq(num(p.bpm))+'</td><td class="n">'+peso(b)+'</td><td class="n">'+peso(b*num(p.bpm))+'</td></tr>'}).join('')+'</tbody></table></div>';
  if(m>0&&!tb)h+='<p class="hint">'+L('Ilagay ang "Batch kada buwan" sa bawat produkto para maihati ito.','Enter "Batches a month" on each product so this can be shared.')+'</p>';
  $('ohsum').innerHTML=h;
}
function rateHints(){const tp=num(S.set.lpgPrice),th=num(S.set.lpgHours);$('lpgHint').textContent=pos(tp)&&pos(th)?L('Gastos sa gas: ','Gas cost: ')+small(tp/(th*60))+L(' kada minuto, ',' a minute, ')+peso(tp/th)+L(' kada oras',' an hour'):L('Halimbawa: kung ₱1,300 ang tangke at 20 oras ng pagbe-bake ang natatapos mo bago maubos, ilagay ang 1300 at 20.','Example: if a tank costs ₱1,300 and lasts 20 hours of baking, enter 1300 and 20.')}

// ================= product editor =================
function openEditor(id,push){cur=id;$('plist').hidden=true;installCard();$('pbar').hidden=true;$('ed').hidden=false;renderEditor();if(push!==false)try{history.pushState({ed:id},'')}catch(e){}window.scrollTo(0,$('ed').getBoundingClientRect().top+window.scrollY-10);const n=$('ed').querySelector('[data-f=name]');if(n&&!n.value)n.focus()}
function closeEditor(silent){cur=null;$('ed').hidden=true;$('ed').innerHTML='';$('plist').hidden=false;$('pbar').hidden=false;$('stick').hidden=true;renderProds();if(!silent&&history.state&&history.state.ed)history.back();if(!silent)setTimeout(checkPop,300)}
window.addEventListener('popstate',()=>{if(cur){cur=null;$('ed').hidden=true;$('ed').innerHTML='';$('plist').hidden=false;$('pbar').hidden=false;$('stick').hidden=true;renderProds()}});

function ingOptions(sel,type,self){
  const list=S.ings.filter(i=>i.type===type).sort((a,b)=>a.name.localeCompare(b.name));
  const subs=type==='ing'?S.prods.filter(x=>x.kind==='sub'&&x.id!==self).sort((a,b)=>(a.name||'').localeCompare(b.name||'')):[];
  return opt('',L('— Pumili —','— Choose —'),!sel)+list.map(i=>opt(i.id,i.name+' ('+fq(num(i.qty))+' '+ul(i.unit)+')',i.id===sel)).join('')
   +(subs.length?'<optgroup label="Sub-recipe">'+subs.map(x=>opt('s:'+x.id,(x.name||'—')+' ('+fq(num(x.yq))+' '+ul(x.yu)+')','s:'+x.id===sel)).join('')+'</optgroup>':'')
   +opt('__new',L('+ Bagong '+(type==='pack'?'packaging':'sangkap')+'…','+ New '+(type==='pack'?'packaging':'ingredient')+'…'),false);
}
function unitOptions(sel){return USE_UNITS.map(u=>opt(u,ul(u),u===sel)).join('')}
function fld(key,label,val,o){o=o||{};return '<label class="f'+(o.cls?' '+o.cls:'')+'"'+(o.hide?' hidden':'')+(o.id?' id="'+o.id+'"':'')+'><span>'+label+'</span><input type="text" data-f="'+key+'" value="'+esc(val)+'"'+(o.num!==false?' inputmode="'+(o.int?'numeric':'decimal')+'"':'')+' autocomplete="off"'+(o.ph?' placeholder="'+esc(o.ph)+'"':'')+(o.max?' maxlength="'+o.max+'"':'')+'>'+(o.hint?'<small>'+o.hint+'</small>':'')+'</label>'}

function renderEditor(){
  const p=PROD(cur);if(!p){closeEditor(true);return}
  const st=S.set,ed=$('ed'),sub=p.kind==='sub';
  const lr=(it,i)=>'<div class="line" data-row="items" data-i="'+i+'"><label class="f c-name"><span>'+L('Sangkap','Ingredient')+'</span><select data-k="iid">'+ingOptions(it.iid,'ing',p.id)+'</select></label><label class="f c-amt"><span>'+L('Dami','Amount')+'</span><input type="text" data-k="amt" value="'+esc(it.amt)+'" inputmode="decimal" autocomplete="off" placeholder="1 1/2"></label><label class="f c-unit"><span>'+L('Sukat','Unit')+'</span><select data-k="unit">'+unitOptions(it.unit)+'</select></label><output class="c-cost" data-lc="'+i+'"></output><button type="button" class="rm" data-rm="items" data-i="'+i+'" aria-label="'+esc(L('Alisin','Remove'))+'">✕</button></div>';
  const pr=(it,i)=>'<div class="line" data-row="pack" data-i="'+i+'"><label class="f c-name"><span>Packaging</span><select data-k="iid">'+ingOptions(it.iid,'pack')+'</select></label><label class="f c-amt"><span>'+L('Dami','Qty')+'</span><input type="text" data-k="amt" value="'+esc(it.amt)+'" inputmode="decimal" autocomplete="off" placeholder="1"></label><label class="f c-unit"><span>'+L('Kada','Per')+'</span><select data-k="per">'+opt('pc',L('piraso','piece'),it.per==='pc')+opt('pack','pack',it.per==='pack')+opt('batch','batch',it.per==='batch')+'</select></label><output class="c-cost" data-plc="'+i+'"></output><button type="button" class="rm" data-rm="pack" data-i="'+i+'" aria-label="'+esc(L('Alisin','Remove'))+'">✕</button></div>';
  const or=(it,i)=>'<div class="line two" data-row="other" data-i="'+i+'"><label class="f c-name"><span>'+L('Gastos','Cost')+'</span><input type="text" data-k="name" value="'+esc(it.name)+'" maxlength="80" placeholder="'+esc(L('hal. Pamasahe sa pamimili','e.g. Fare to buy supplies'))+'"></label><label class="f c-amt"><span>'+L('₱ kada batch','₱ per batch')+'</span><input type="text" data-k="amt" value="'+esc(it.amt)+'" inputmode="decimal" autocomplete="off"></label><button type="button" class="rm" data-rm="other" data-i="'+i+'" aria-label="'+esc(L('Alisin','Remove'))+'">✕</button></div>';
  const em=p.emode;let n=1;const sec=t=>'<fieldset><legend>'+(n++)+'. '+t+'</legend>';
  let h='<div class="edh"><button type="button" class="ghost" data-act="back">‹ '+L('Lahat ng produkto','All products')+'</button></div>'
  +'<fieldset class="sec1"><legend>'+(n++)+'. '+(sub?L('Sub-recipe at dami ng nagagawa','Sub-recipe and yield'):L('Produkto at dami ng nagagawa','Product and yield'))+'</legend><div class="grid">'
   +'<label class="f wide"><span>'+L('Uri','Type')+'</span><select data-f="kind">'+opt('sell',L('Produktong ibinebenta','A product I sell'),!sub)+opt('sub',L('Sub-recipe (dough, frosting, palaman, sauce)','Sub-recipe (dough, frosting, filling, sauce)'),sub)+'</select></label>'
   +fld('name',L('Pangalan','Name'),p.name,{num:false,max:80,ph:sub?L('hal. Buttercream frosting','e.g. Buttercream frosting'):L('hal. Chocolate chip cookies','e.g. Chocolate chip cookies'),cls:'wide'});
  if(sub)h+=fld('yq',L('Dami ng nagagawa sa isang batch','Amount one batch makes'),p.yq,{ph:'800',hint:L('Timbangin ang buong batch kung kaya.','Weigh the whole batch if you can.')})
     +'<label class="f"><span>'+L('Sukat','Unit')+'</span><select data-f="yu">'+['g','kg','ml','L','pc'].map(u=>opt(u,ul(u),u===p.yu)).join('')+'</select></label>'
     +fld('ygc',L('Timbang ng 1 tasa nito (gramo, opsyonal)','Weight of 1 cup of it (grams, optional)'),p.ygc,{hint:L('Para magamit ang tasa o kutsara nito sa ibang recipe.','Lets other recipes use cups or spoons of it.')});
  else h+=fld('made',L('Ilang piraso ang nagagawa sa isang batch','Pieces made per batch'),p.made,{int:1,ph:'48'})
   +fld('rej',L('Ilan ang karaniwang sira, tikim o bigay','Usual rejects, tastes or freebies'),p.rej,{int:1,ph:'0',hint:L('Hindi ito maibebenta, kaya ang gastos nila ay pasan ng iba.','These are not sold, so the others carry their cost.')})
   +fld('perPack',L('Ilang piraso kada pack na ibinebenta','Pieces in each pack you sell'),p.perPack,{int:1,ph:'1',hint:L('1 kung tingi-tingi.','1 if sold by the piece.')})
   +fld('bpm',L('Ilang batch kada buwan','Batches a month'),p.bpm,{ph:'8',hint:L('Para maihati ang buwanang gastos.','To share monthly costs.')});
  h+='</div>'+(sub?'<p class="hint">'+L('Lalabas ito sa listahan ng sangkap ng ibang produkto. Kapag nagbago ang presyo ng mga sangkap nito, magbabago rin ang lahat ng produktong gumagamit nito.','It will appear in the ingredient list of other products. When its ingredient prices change, every product using it updates.')+'</p>':'')+'</fieldset>'
  +sec(L('Sangkap para sa isang batch','Ingredients for one batch'))+'<p class="hint">'+L('Mas tama kung gramo ang gamit (timbangin). Kung tasa o kutsara, ginagamit ang karaniwang timbang ng 1 tasa ng sangkap na iyon. "Buong pack o lata" = ilang buong pack, hal. ½ lata ng condensada.','Grams are most accurate (weigh it). For cups or spoons, the usual weight of 1 cup of that ingredient is used. "Whole pack or can" = how many whole packs, e.g. ½ can of condensed milk.')+'</p>'
   +'<div class="lines">'+p.items.map(lr).join('')+'</div><button type="button" class="add" data-add="items">+ '+L('Sangkap','Ingredient')+'</button>'
   +'<div class="grid">'+fld('waste',L('Palugit sa sayang na sangkap (%)','Allowance for wasted ingredients (%)'),p.waste,{ph:'3',hint:L('Naiiwan sa bowl, natapon, natikman. Karaniwan 2–5%.','Left in the bowl, spilled, tasted. Usually 2–5%.')})+'</div></fieldset>';
  if(!sub)h+=sec('Packaging')+'<p class="hint">'+L('Kada piraso (hal. wax paper), kada pack (pouch, sticker, kahon) o kada batch (hal. tape).','Per piece (e.g. wax paper), per pack (pouch, sticker, box) or per batch (e.g. tape).')+'</p><div class="lines">'+p.pack.map(pr).join('')+'</div><button type="button" class="add" data-add="pack">+ Packaging</button></fieldset>';
  h+=sec(L('Pagluluto o pagbe-bake','Cooking or baking'))+'<div class="grid">'
   +'<label class="f"><span>'+L('Gamit','Uses')+'</span><select data-f="emode">'+opt('lpg','LPG (gas)',em==='lpg')+opt('elec',L('Kuryente (electric oven)','Electricity (electric oven)'),em==='elec')+opt('manual',L('Uling, kahoy o iba (₱ kada batch)','Charcoal, wood or other (₱ per batch)'),em==='manual')+opt('none',L('Wala (hindi niluluto)','None (not cooked)'),em==='none')+'</select></label>'
   +fld('pre',L('Minuto ng preheat','Preheat minutes'),p.pre,{int:1,ph:'10',hide:em==='manual'||em==='none'})
   +fld('mpl',sub?L('Minuto ng pagluluto','Cooking minutes'):L('Minuto kada salang','Minutes per load'),p.mpl,{int:1,ph:'12',hide:em==='manual'||em==='none'})
   +(sub?'':fld('cap',L('Ilang piraso ang kasya kada salang','Pieces that fit per load'),p.cap,{int:1,ph:'12',hint:L('Para malaman kung ilang salang, at kung puno ang oven.','To know how many loads, and if the oven is full.'),hide:em==='none'}))
   +fld('watts',L('Watts ng oven (nasa label)','Oven watts (on its label)'),p.watts,{int:1,ph:'1500',hide:em!=='elec'})
   +fld('duty',L('Bahagi ng oras na umiinit (%)','Share of time heating (%)'),p.duty,{ph:'100',hide:em!=='elec',hint:L('100% ang pinakaligtas. Kung sinukat mo sa metro, ilagay ang totoo.','100% is the safest. If you measured with the meter, enter the real figure.')})
   +fld('eman',L('₱ kada batch','₱ per batch'),p.eman,{hide:em!=='manual'})
  +'</div><p class="hint" id="enHint"></p></fieldset>'
  +sec(L('Oras ng paggawa (labor)','Labor'))+'<div class="grid">'
   +fld('hrs',L('Ilang oras ang isang batch (lahat ng gumagawa)','Hours per batch (all workers)'),p.hrs,{ph:'2',hint:L('Mula paghahanda hanggang pag-pack at paglinis.','From prep to packing and clean-up.')})
   +fld('rate',L('Bayad kada oras','Pay per hour'),p.rate,{ph:'₱ '+(st.labor||''),hint:L('Blangko = rate sa Buwanang gastos › Mga rate.','Blank = rate in Monthly costs › Rates.')})
  +'</div></fieldset>'
  +sec(L('Iba pang gastos kada batch','Other costs per batch'))+'<div class="lines">'+p.other.map(or).join('')+'</div><button type="button" class="add" data-add="other">+ '+L('Gastos','Cost')+'</button></fieldset>';
  if(!sub)h+=sec(L('Presyo','Price'))+'<div class="grid">'
   +'<label class="f"><span>'+L('Paraan','Method')+'</span><select data-f="method">'+opt('markup',L('Patong (markup) sa gastos','Markup on cost'),p.method!=='margin')+opt('margin',L('Tubo (margin) sa presyo','Margin on price'),p.method==='margin')+'</select></label>'
   +fld('pct',p.method==='margin'?L('Gustong tubo (%)','Target margin (%)'):L('Gustong patong (%)','Target markup (%)'),p.pct,{ph:'50'})
   +fld('fee',L('Bawas sa benta (%)','Taken from each sale (%)'),p.fee,{ph:st.fee||'0',hint:L('Hal. buwis na 3% o 8%, o fee ng GCash/card. Blangko = nasa Mga rate.','E.g. 3% or 8% tax, or GCash/card fees. Blank = from Rates.')})
   +'<label class="f"><span>'+L('Pag-round up ng presyo','Round the price up to')+'</span><select data-f="round">'+opt('',L('Gaya sa Mga rate','Same as Rates'),p.round==='')+opt('0',L('Sentimo','Centavo'),p.round==='0')+opt('0.25','₱0.25',p.round==='0.25')+opt('1','₱1',p.round==='1')+opt('5','₱5',p.round==='5')+opt('10','₱10',p.round==='10')+'</select></label>'
   +fld('comp',L('Presyo ng kakumpitensya (opsyonal)','Competitor price (optional)'),p.comp,{ph:'₱'})
   +fld('price',L('Presyong gagamitin mo','Price you will use'),p.price,{ph:L('Blangko = mungkahi','Blank = suggested'),id:'priceF'})
   +fld('disc',L('Diskwento sa reseller (%)','Reseller discount (%)'),p.disc,{ph:'20'})
   +fld('comm',L('Komisyon ng delivery app (%)','Delivery app commission (%)'),p.comm,{ph:'25'})
  +'</div><div class="btns"><button type="button" class="ghost" data-act="usesugg">'+L('Gamitin ang mungkahing presyo','Use the suggested price')+'</button></div></fieldset>';
  h+='<label class="f wide"><span>'+L('Tala (paraan, oven temp, supplier)','Notes (method, oven temp, supplier)')+'</span><textarea data-f="note" rows="3" maxlength="400">'+esc(p.note)+'</textarea></label>'
  +'<section class="res" aria-live="polite" id="res"></section>'
  +'<section class="shop"><h3>🛒 '+L('Listahan ng bibilhin','Shopping list')+'</h3><label class="f" style="max-width:220px"><span>'+L('Ilang batch ang gagawin','Batches to make')+'</span><input type="text" id="shopN" inputmode="numeric" value="1" autocomplete="off"></label><div id="shop"></div></section>'
  +'<div class="btns end">'+(sub?'':'<button type="button" class="ghost" data-act="print">🖨️ '+L('I-print ang costing sheet','Print the costing sheet')+'</button>')+'<button type="button" class="ghost" data-act="dup">'+L('Kopyahin','Duplicate')+'</button><button type="button" class="ghost danger" data-act="del">'+L('Burahin','Delete')+'</button></div>';
  ed.innerHTML=h;
  update();
}

function update(){
  const p=PROD(cur);if(!p)return;const r=compute(p);const ed=$('ed');
  r.lines.forEach(l=>{const o=ed.querySelector('[data-lc="'+l.ix+'"]');if(o){o.className='c-cost'+(l.err?' err':'');o.textContent=l.err==='pick'?'':l.err?errText(l.err):peso(l.c)}});
  r.plines.forEach(l=>{const o=ed.querySelector('[data-plc="'+l.ix+'"]');if(o){o.className='c-cost'+(l.err?' err':'');o.textContent=l.err==='pick'?'':l.err?errText(l.err):peso(l.c)+(isFinite(l.each)&&p.pack[l.ix].per!=='batch'?' ('+small(l.each)+' '+L('bawat isa','each')+')':'')}});
  const eh=$('enHint');if(eh){eh.textContent=p.emode==='none'?'':p.emode==='manual'?(pos(r.cap)&&!r.sub?r.loads+' '+L('salang','loads'):''):((r.sub?'':r.loads+' '+L('salang','load'+(r.loads>1?'s':''))+' · ')+fq(r.mins)+' '+L('minuto','minutes')+(r.en>0?' · '+peso(r.en):'')+(r.enNote==='lpgset'?' · '+L('Ilagay ang presyo at tagal ng tangke sa Mga rate.','Enter the tank price and hours in Rates.'):''))}
  $('res').innerHTML=r.sub?subResultHTML(p,r):resultHTML(p,r);
  shop(p,r);
  const sb=$('stick');sb.hidden=!r.ok||r.sub;if(r.ok&&!r.sub)sb.innerHTML='<span>'+L('Gastos','Cost')+' <b>'+peso(r.cpu)+'</b></span><span>'+L('Presyo','Price')+' <b>'+peso(r.price)+'</b></span><span>'+L('Tubo','Profit')+' <b class="'+(r.profit<0?'neg':'')+'">'+peso(r.profit)+'</b></span>';
}
function subResultHTML(p,r){
  if(!r.ok)return '<p class="hint">'+L('Ilagay ang pangalan, ang dami ng nagagawa sa isang batch, at ang mga sangkap.','Enter the name, how much one batch makes, and the ingredients.')+'</p>';
  const k=U[p.yu].k,used=S.prods.filter(x=>x.items.some(it=>it.iid==='s:'+p.id));
  let h='';
  if(r.errs.length)h+='<div class="verdict bad"><b>'+L('Hindi pa kumpleto ang kuwenta:','The cost is not complete yet:')+'</b><ul>'+r.errs.map(e=>'<li>'+esc(e.name)+': '+esc(errText(e.err))+'</li>').join('')+'</ul></div>';
  h+='<div class="rcard"><p class="lbl">'+L('Gastos ng isang batch','Cost of one batch')+' ('+fq(num(p.yq))+' '+esc(ul(p.yu))+')</p><p class="big1">'+peso(r.total)+'</p><p class="sub1">'+(k==='c'?L('Kada piraso: ','Per piece: ')+small(r.perBase):L('Kada 100 ','Per 100 ')+(k==='v'?'ml':'g')+': '+peso(r.perBase*100)+' · '+L('kada ','per ')+(k==='v'?'ml':'g')+': '+small(r.perBase))+(pos(num(p.ygc))?' · '+L('kada tasa: ','per cup: ')+peso(r.perBase*(k==='v'?CUP:num(p.ygc))):'')+'</p>'
   +'<div class="bars">'+bar(L('Sangkap','Ingredients')+(r.waste?' (+'+fq(r.waste)+'%)':''),r.ingW,r.total,'c1')+bar(p.emode==='elec'?L('Kuryente','Electricity'):p.emode==='lpg'?'Gas (LPG)':L('Pagluluto','Cooking'),r.en,r.total,'c3')+bar(L('Paggawa (labor)','Labor'),r.lab,r.total,'c4')+(r.oth?bar(L('Iba pa','Other'),r.oth,r.total,'c5'):'')+'</div></div>';
  h+='<div class="rcard"><p class="lbl">'+L('Ginagamit sa','Used in')+'</p><p style="margin:4px 0 0">'+(used.length?used.map(x=>esc(x.name||'—')).join(', '):L('Wala pa. Piliin ito bilang sangkap sa isang produkto.','Nothing yet. Pick it as an ingredient in a product.'))+'</p></div>';
  const chk=checks(p,r);if(chk.length)h+='<div class="rcard"><p class="lbl">🔎 '+L('Suriin','Check this')+'</p>'+chk.map(t=>'<div class="verdict info"><p>'+esc(t)+'</p></div>').join('')+'</div>';
  return h;
}

function bar(label,v,total,cls){const w=total>0?Math.max(0,Math.min(100,v/total*100)):0;return '<div class="bar"><span>'+label+'</span><span class="track"><i class="'+cls+'" style="width:'+w.toFixed(1)+'%"></i></span><b>'+peso(v)+'</b></div>'}
function row(k,v,cls){return '<div class="row'+(cls?' '+cls:'')+'"><span>'+k+'</span><b>'+v+'</b></div>'}
function resultHTML(p,r){
  if(!r.ok)return '<p class="hint">'+L('Ilagay ang pangalan, ilang piraso ang nagagawa, at ang mga sangkap para makita ang gastos.','Enter the name, pieces made and the ingredients to see the cost.')+(pos(r.made)&&!pos(r.good)?' '+L('Mas marami ang sira kaysa sa nagawa.','There are more rejects than pieces made.'):'')+'</p>';
  const unit=r.perPack>1?L('pack ('+r.perPack+' piraso)','pack ('+r.perPack+' pieces)'):L('piraso','piece');
  let h='';
  if(r.errs.length)h+='<div class="verdict bad"><b>'+L('Hindi pa kumpleto ang kuwenta:','The cost is not complete yet:')+'</b><ul>'+r.errs.map(e=>'<li>'+esc(e.name)+': '+esc(errText(e.err))+(e.err==='gc'||e.err==='gp'||e.err==='price'||e.err==='pack'?' — '+L('ayusin sa tab na Sangkap','fix it in the Ingredients tab'):'')+'</li>').join('')+'</ul></div>';
  h+='<div class="rcard"><p class="lbl">'+L('Gastos kada ','Cost per ')+esc(unit)+'</p><p class="big1">'+peso(r.cpu)+'</p><p class="sub1">'+(r.perPack>1?L('Kada piraso: ','Per piece: ')+peso(r.cpc)+' · ':'')+L('Buong batch: ','Whole batch: ')+peso(r.total)+' · '+fq(r.good)+L(' maibebentang piraso',' sellable pieces')+(r.perPack>1?' = '+fq(r.packs)+' pack':'')+'</p>'
   +'<div class="bars">'+bar(L('Sangkap','Ingredients')+(r.waste?' (+'+fq(r.waste)+'%)':''),r.ingW,r.total,'c1')+bar('Packaging',r.pk,r.total,'c2')+bar(p.emode==='elec'?L('Kuryente','Electricity'):p.emode==='lpg'?'Gas (LPG)':L('Pagluluto','Cooking'),r.en,r.total,'c3')+bar(L('Paggawa (labor)','Labor'),r.lab,r.total,'c4')+(r.oth?bar(L('Iba pa','Other'),r.oth,r.total,'c5'):'')+bar(L('Buwanang gastos (bahagi)','Monthly costs (share)'),r.oh,r.total,'c6')+'</div></div>';
  h+='<div class="rcard"><p class="lbl">'+L('Mungkahing presyo kada ','Suggested price per ')+esc(unit)+'</p><p class="big1">'+peso(r.sugg)+'</p><p class="sub1">'+(r.method==='margin'?L('Tubo na ','Margin of ')+pct(r.m)+L(' ng presyo',' of the price'):L('Patong na ','Markup of ')+pct(r.m)+L(' sa gastos',' on cost'))+(r.fee?L(', kasama ang ',', covering ')+pct(r.fee)+L(' na bawas sa benta',' taken from sales'):'')+(r.step?L(', ni-round up',', rounded up'):'')+'</p>'
   +'<div class="lines2">'+row(L('Presyong gagamitin','Price you will use')+(r.chosen?'':' ('+L('mungkahi','suggested')+')'),peso(r.price),'big')
   +(r.fee?row(L('Matitira pagkatapos ng bawas','Left after deductions'),peso(r.net)):'')
   +row(L('Tubo kada ','Profit per ')+esc(unit),'<span class="'+(r.profit<0?'neg':'pos')+'">'+peso(r.profit)+'</span>')
   +row(L('Tubo (margin) / Patong (markup)','Margin / Markup'),pct(r.margin)+' / '+pct(r.markup))
   +row(L('Tubo kada batch','Profit per batch'),peso(r.profit*r.packs))
   +(isFinite(r.units)?row(L('Sa ','At ')+fq(r.bpm)+L(' batch kada buwan',' batches a month'),fq(r.units)+' '+esc(unit)+' · '+L('benta ','sales ')+peso(r.salesM,0)+' · '+L('tubo ','profit ')+'<span class="'+(r.profitM<0?'neg':'pos')+'">'+peso(r.profitM,0)+'</span>'):'')
   +(r.ohShare>0?row(L('Break-even kada buwan','Break-even a month'),isFinite(r.be)?fq(Math.ceil(r.be))+' '+esc(unit):L('hindi maaabot','never')):'')
   +'</div><div class="btns"><button type="button" class="ghost" data-act="gobe">⚖️ '+L('Break-even ng buong negosyo ›','Break-even for the whole business ›')+'</button></div></div>';
  h+='<div class="rcard"><p class="lbl">'+L('Presyo sa iba\'t ibang bentahan','Prices for each sales channel')+'</p><div class="lines2">'
   +row(L('Diretso sa customer','Direct to customer'),peso(r.price)+' · '+L('tubo ','profit ')+'<span class="'+(r.profit<0?'neg':'pos')+'">'+peso(r.profit)+'</span>')
   +(r.disc?row(L('Reseller (−','Reseller (−')+pct(r.disc)+')',peso(r.rprice)+' · '+L('tubo ','profit ')+'<span class="'+(r.rprofit<0?'neg':'pos')+'">'+peso(r.rprofit)+'</span>'):'')
   +(r.comm?row(L('Delivery app, parehong presyo','Delivery app, same price'),L('tubo ','profit ')+'<span class="'+(r.appSame<0?'neg':'pos')+'">'+peso(r.appSame)+'</span>'):'')
   +(r.comm?row(L('Presyo sa app para pareho ang tubo','App price for the same profit'),peso(r.appNeed)):'')
   +'</div>'+(r.disc&&r.rprofit<r.profit*0.4?'<p class="hint">'+L('Para sa reseller, mas mababa ang tubo kada piraso pero mas marami ang benta at walang oras sa pagbebenta. Magtakda ng minimum na order.','With resellers you earn less per piece but sell more without spending time selling. Set a minimum order.')+'</p>':'')+'</div>';
  const chk=checks(p,r);
  if(chk.length)h+='<div class="rcard"><p class="lbl">🔎 '+L('Suriin','Check this')+'</p>'+chk.map(t=>'<div class="verdict info"><p>'+esc(t)+'</p></div>').join('')+'</div>';
  const ins=insights(p,r);
  if(ins.length)h+='<div class="rcard"><p class="lbl">💡 '+L('Gabay para sa produktong ito','Guide for this product')+'</p>'+ins.map(i=>'<div class="verdict '+(i.lvl==='bad'?'bad':i.lvl==='warn'?'info':'ok')+'"><p>'+esc(i.t)+'</p></div>').join('')+'<p class="hint"><a href="'+(lang==='en'?'/guides/en/how-to-lower-production-costs-small-food-business/':'/guides/paano-tipirin-ang-production-ng-maliit-na-food-business/')+'">'+L('Basahin ang gabay sa pagtitipid sa production ›','Read the guide to lowering production costs ›')+'</a></p></div>';
  if(r.chosen)h+='<div class="btns"><button type="button" class="ghost" data-act="setprice">✓ '+L('I-save ang gastos ngayon bilang batayan','Save today\'s cost as the baseline')+'</button></div><p class="hint">'+(isFinite(r.costAt)&&r.costAt>0?L('Batayang gastos: ','Baseline cost: ')+peso(r.costAt)+(p.sn?' ('+esc(p.sn)+')':'')+'. ':'')+L('Babalaan ka kapag tumaas ang gastos mula rito.','You will be warned when the cost rises from here.')+'</p>';
  return h;
}
function shop(p,r){
  const box=$('shop');if(!box)return;const n=Math.max(0,num($('shopN').value)||0);
  const need={};addNeed(r,n,need,new Set([p.id]));
  const ids=Object.keys(need);if(!ids.length||!n){box.innerHTML='';return}
  let tot=0;
  const rows=ids.map(id=>{const i=ING(id),bq=baseQty(i),packs=Math.ceil(need[id]/bq-1e-9),c=packs*(num(i.price)||0);tot+=c;const k=kindOf(i),bn=BASE_NAME[k]?(lang==='en'?BASE_NAME[k][1]:BASE_NAME[k][0]):'';
    return '<tr><td>'+esc(i.name)+'</td><td>'+fq(k==='c'?Math.ceil(need[id]-1e-9):need[id])+' '+esc(bn)+'</td><td>'+packs+' × '+esc(fq(num(i.qty)))+' '+esc(ul(i.unit))+'</td><td>'+peso(c)+'</td></tr>'}).join('');
  box.innerHTML='<div class="tw" tabindex="0" role="region" aria-label="'+esc(L('Listahan ng bibilhin','Shopping list'))+'"><table class="t"><thead><tr><th>'+L('Bibilhin','Item')+'</th><th>'+L('Kailangan','Needed')+'</th><th>'+L('Bilhin','Buy')+'</th><th>'+L('Halaga','Cost')+'</th></tr></thead><tbody>'+rows+'</tbody><tfoot><tr><th colspan="3">'+L('Kabuuan (buong pack)','Total (whole packs)')+'</th><th>'+peso(tot)+'</th></tr></tfoot></table></div><p class="hint">'+L('Kasama ang palugit sa sayang. Ang sobra sa pack ay magagamit sa susunod na batch.','Includes the waste allowance. What is left in the pack can be used next batch.')+'</p>';
}

function addNeed(r,f,need,seen){
  r.lines.forEach(l=>{if(!l.iid||!(l.q>0))return;
    if(l.sub){const sp=PROD(l.iid.slice(2));if(!sp||seen.has(sp.id))return;const ns=new Set(seen);ns.add(sp.id);addNeed(compute(sp),f*l.q*(1+r.waste/100)/subYield(sp),need,ns)}
    else need[l.iid]=(need[l.iid]||0)+l.q*(1+r.waste/100)*f});
  r.plines.forEach(l=>{if(l.iid&&l.q>0)need[l.iid]=(need[l.iid]||0)+l.q*f});
}
// ---------- editor events ----------
const ed=$('ed');
ed.addEventListener('input',e=>{
  const t=e.target,p=PROD(cur);if(!p)return;
  if(t.id==='shopN'){shop(p,compute(p));return}
  if(t.dataset.f){p[t.dataset.f]=t.value.slice(0,t.dataset.f==='note'?400:80);save();update();return}
  const rw=t.closest('[data-row]');if(rw&&t.dataset.k&&t.tagName!=='SELECT'){p[rw.dataset.row][+rw.dataset.i][t.dataset.k]=t.value.slice(0,80);save();update()}
});
ed.addEventListener('change',e=>{
  const t=e.target,p=PROD(cur);if(!p||t.tagName!=='SELECT')return;
  if(t.dataset.f){p[t.dataset.f]=t.value;save();if(t.dataset.f==='emode'||t.dataset.f==='method'||t.dataset.f==='kind'){renderEditor();const n=ed.querySelector('[data-f='+t.dataset.f+']');if(n)n.focus()}else update();return}
  const rw=t.closest('[data-row]');if(!rw)return;const list=p[rw.dataset.row],i=+rw.dataset.i;
  if(t.dataset.k==='iid'&&t.value==='__new'){t.value=list[i].iid||'';openIng(null,rw.dataset.row==='pack'?'pack':'ing',id=>{list[i].iid=id;const g=ING(id);if(rw.dataset.row==='pack'){list[i].unit='pc'}else if(g&&g.type==='ing'){list[i].unit=defUnit(g)}save();renderEditor()});return}
  list[i][t.dataset.k]=t.value;
  if(t.dataset.k==='iid'&&rw.dataset.row==='items'){const g=src(t.value);if(g&&!list[i].amt){list[i].unit=defUnit(g);const u=ed.querySelector('[data-row=items][data-i="'+i+'"] [data-k=unit]');if(u)u.value=list[i].unit}}
  save();update();
});
function defUnit(g){if(g.sub&&g.unit==='pc')return 'pc';if(g.sub)return g.unit==='kg'?'g':g.unit==='L'?'ml':g.unit;const k=kindOf(g);return k==='c'?'pc':k==='v'?'ml':'g'}
ed.addEventListener('click',async e=>{
  const b=e.target.closest('button');if(!b)return;const p=PROD(cur);if(!p)return;
  if(b.dataset.add){const k=b.dataset.add;p[k].push(k==='items'?{iid:'',amt:'',unit:'g'}:k==='pack'?{iid:'',amt:'1',unit:'pc',per:'pack'}:{name:'',amt:''});save();renderEditor();const rows=ed.querySelectorAll('[data-row='+k+']');const last=rows[rows.length-1];if(last){const f=last.querySelector('select,input');if(f)f.focus()}return}
  if(b.dataset.rm){p[b.dataset.rm].splice(+b.dataset.i,1);save();renderEditor();return}
  const a=b.dataset.act;
  if(a==='back')closeEditor();
  else if(a==='usesugg'){const r=compute(p);if(isFinite(r.sugg)){p.price=String(r.sugg);p.costAt=String(Math.round(r.cpu*10000)/10000);p.sn=today();save();renderEditor();toast(L('Itinakda ang presyo: ','Price set: ')+peso(r.sugg))}}
  else if(a==='setprice'){const r=compute(p);if(isFinite(r.cpu)){p.costAt=String(Math.round(r.cpu*10000)/10000);p.sn=today();save();update();toast(L('Na-save ang batayang gastos.','Baseline cost saved.'))}}
  else if(a==='dup'){const c=JSON.parse(JSON.stringify(p));c.id=uid('p');c.name=(p.name||'')+' ('+L('kopya','copy')+')';S.prods.push(c);save();cur=c.id;renderEditor();try{history.replaceState({ed:c.id},'')}catch(x){}toast(L('Nakopya.','Duplicated.'))}
  else if(a==='del'){const usedIn=p.kind==='sub'?S.prods.filter(x=>x.items.some(it=>it.iid==='s:'+p.id)):[];if(usedIn.length){toast(L('Ginagamit pa sa: ','Still used in: ')+usedIn.map(x=>x.name||'—').join(', '));return}
    if(await ask(L('Burahin ang "','Delete "')+(p.name||L('Walang pangalan','Untitled'))+'"?',L('Burahin','Delete'))){S.prods=S.prods.filter(x=>x.id!==p.id);delete S.be.units[p.id];saveNow();closeEditor();toast(L('Nabura.','Deleted.'))}}
  else if(a==='print')printSheet(p);
  else if(a==='gobe'){showTab($('tab-b'));$('tab-b').focus();window.scrollTo(0,$('pb').getBoundingClientRect().top+window.scrollY-80)}
});

// ---------- product list events ----------
$('plist').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.open)openEditor(b.dataset.open);else if(b.id==='sample')loadSample()});
$('newp').addEventListener('click',()=>{const p=newProd();S.prods.push(p);save();openEditor(p.id)});

// ================= ingredient dialog =================
let ingCb=null,ingId=null;
function openIng(id,type,cb){
  ingCb=cb||null;ingId=id;const d=$('dlg'),i=id?ING(id):{name:'',type:type||'ing',qty:'',unit:'g',price:'',gc:'',gp:'',note:'',hist:[]};
  const isPack=i.type==='pack';
  $('dlgT').textContent=id?L('I-edit','Edit'):isPack?L('Bagong packaging','New packaging'):L('Bagong sangkap','New ingredient');
  $('dlgBody').innerHTML='<fieldset class="seg"><legend class="lbl">'+L('Uri','Type')+'</legend><label><input type="radio" name="dty" value="ing"'+(isPack?'':' checked')+'> '+L('Sangkap','Ingredient')+'</label><label><input type="radio" name="dty" value="pack"'+(isPack?' checked':'')+'> Packaging</label></fieldset>'
   +'<label class="f" id="dPreW"'+(isPack||id?' hidden':'')+'><span>'+L('Pumili sa karaniwang sangkap (opsyonal)','Pick a common ingredient (optional)')+'</span><select id="dPre">'+opt('',L('— Wala —','— None —'),true)+PRESETS.map((x,k)=>opt(String(k),lang==='en'?x.n[1]:x.n[0],false)).join('')+'</select></label>'
   +'<label class="f"><span>'+L('Pangalan','Name')+'</span><input type="text" id="dName" maxlength="80" value="'+esc(i.name)+'" autocomplete="off"></label>'
   +'<div class="grid"><label class="f"><span>'+L('Laman ng pack na binili','Size of the pack you bought')+'</span><input type="text" id="dQty" inputmode="decimal" value="'+esc(i.qty)+'" autocomplete="off" placeholder="390"></label>'
   +'<label class="f"><span>'+L('Sukat','Unit')+'</span><select id="dUnit">'+BUY_UNITS.map(u=>opt(u,ul(u),u===i.unit)).join('')+'</select></label>'
   +'<label class="f"><span>'+L('Presyo ng buong pack','Price of the whole pack')+'</span><input type="text" id="dPrice" inputmode="decimal" value="'+esc(i.price)+'" autocomplete="off" placeholder="₱"></label></div>'
   +'<details id="dAdv"'+((num(i.gc)||num(i.gp))&&!isPack?' open':'')+(isPack?' hidden':'')+'><summary>'+L('Timbang para sa tasa, kutsara at piraso','Weights for cups, spoons and pieces')+'</summary><div class="grid"><label class="f"><span>'+L('Timbang ng 1 tasa (gramo)','Weight of 1 cup (grams)')+'</span><input type="text" id="dGc" inputmode="decimal" value="'+esc(i.gc)+'" autocomplete="off"><small>'+L('Para magamit ang tasa o kutsara kung binili nang kilo, o gramo kung binili nang ml.','Lets you use cups or spoons when bought by the kilo, or grams when bought by ml.')+'</small></label><label class="f"><span>'+L('Timbang ng 1 piraso (gramo)','Weight of 1 piece (grams)')+'</span><input type="text" id="dGp" inputmode="decimal" value="'+esc(i.gp)+'" autocomplete="off"><small>'+L('Hal. itlog na mga 50 g kung walang balat.','E.g. an egg is about 50 g without the shell.')+'</small></label></div><label class="chk"><input type="checkbox" id="dGcm"'+(i.gcm?' checked':'')+'> '+L('Tinimbang ko mismo ang 1 tasa','I weighed 1 cup myself')+'</label><p class="hint">'+L('Tip: para sa pinakatamang timbang, timbangin ang isang tasang sangkap sa sarili mong kusina.','Tip: for the most accurate weight, weigh one cup of the ingredient in your own kitchen.')+'</p></details>'
   +'<label class="f"><span>'+L('Saan binili (opsyonal)','Where bought (optional)')+'</span><input type="text" id="dNote" maxlength="120" value="'+esc(i.note)+'" autocomplete="off"></label>'
   +'<p class="prev" id="dPrev" aria-live="polite"></p><p class="hint" id="dWarn" aria-live="polite"></p>'
   +(id&&i.hist&&i.hist.length?'<details><summary>'+L('Dating presyo','Past prices')+'</summary><ul class="hist">'+i.hist.slice().reverse().map(h=>'<li>'+esc(h.d)+': '+peso(num(h.p))+'</li>').join('')+'</ul></details>':'');
  $('dlgDel').hidden=!id;
  const prev=()=>{const tmp={qty:$('dQty').value,unit:$('dUnit').value,price:$('dPrice').value,gc:$('dGc').value,gp:$('dGp').value};$('dPrev').textContent=ingSummary(tmp);
    const k=kindOf(tmp),pb=perBase(tmp),perK=pb*1000,u=k==='v'?L('litro','liter'):L('kilo','kilo');
    $('dWarn').textContent=k!=='c'&&isFinite(pb)&&perK>10000?'⚠ '+L('Mukhang mahal: '+peso(perK,0)+' kada '+u+'. Tama ba ang laman ng pack (hal. 1 kilo at hindi 1 gramo)?','Looks expensive: '+peso(perK,0)+' per '+u+'. Is the pack size right (e.g. 1 kilo, not 1 gram)?'):k!=='c'&&isFinite(pb)&&perK>0&&perK<2?'⚠ '+L('Mukhang mura: '+peso(perK,2)+' kada '+u+'. Tama ba ang presyo at laman?','Looks cheap: '+peso(perK,2)+' per '+u+'. Are the price and size right?'):''};
  $('dlgBody').oninput=e=>{if(e.target.id==='dGc')$('dGcm').checked=!!e.target.value.trim();prev()};$('dlgBody').onchange=e=>{
    if(e.target.id==='dPre'&&e.target.value!==''){const x=PRESETS[+e.target.value];$('dName').value=lang==='en'?x.n[1]:x.n[0];$('dQty').value=x.q;$('dUnit').value=x.u;$('dGc').value=x.gc||'';$('dGp').value=x.gp||'';$('dGcm').checked=false;$('dPrice').focus()}
    if(e.target.name==='dty'){const pk=e.target.value==='pack';$('dPreW').hidden=pk||!!id;$('dAdv').hidden=pk;if(pk&&!id)$('dUnit').value='pc'}
    prev()};
  prev();d.showModal();(id?$('dPrice'):$('dName')).focus();
}
$('dlgForm').addEventListener('submit',e=>{
  e.preventDefault();
  const name=$('dName').value.trim();
  if(!name){toast(L('Ilagay ang pangalan.','Enter a name.'));$('dName').focus();return}
  if(!pos(num($('dQty').value))){toast(L('Ilagay ang laman ng pack.','Enter the pack size.'));$('dQty').focus();return}
  if(!(num($('dPrice').value)>=0)){toast(L('Ilagay ang presyo.','Enter the price.'));$('dPrice').focus();return}
  const type=document.querySelector('input[name=dty]:checked').value;
  let i=ingId?ING(ingId):null;
  if(!i){i={id:uid('i'),hist:[]};S.ings.push(i)}
  else if(num(i.price)!==num($('dPrice').value)&&i.price!==''){i.hist=(i.hist||[]).concat({p:i.price,d:i.at||today()}).slice(-12)}
  Object.assign(i,{name:name.slice(0,80),type,qty:$('dQty').value.trim().slice(0,20),unit:$('dUnit').value,price:$('dPrice').value.trim().slice(0,20),gc:type==='pack'?'':$('dGc').value.trim().slice(0,20),gp:type==='pack'?'':$('dGp').value.trim().slice(0,20),note:$('dNote').value.trim().slice(0,120),gcm:type!=='pack'&&$('dGcm').checked&&$('dGc').value.trim()?'1':'',at:today()});
  saveNow();$('dlg').close();const cb=ingCb;ingCb=null;renderIngs();renderProds();if(cb)cb(i.id);else if(cur)renderEditor();
  toast(L('Na-save: ','Saved: ')+i.name);
});
$('dlgX').addEventListener('click',()=>{ingCb=null;$('dlg').close()});
$('dlgDel').addEventListener('click',async()=>{
  const i=ING(ingId);if(!i)return;
  const used=S.prods.filter(p=>p.items.some(r=>r.iid===i.id)||p.pack.some(r=>r.iid===i.id));
  if(used.length){toast(L('Ginagamit pa sa: ','Still used in: ')+used.map(p=>p.name||'—').join(', '));return}
  $('dlg').close();
  if(await ask(L('Burahin ang "','Delete "')+i.name+'"?',L('Burahin','Delete'))){S.ings=S.ings.filter(x=>x.id!==i.id);saveNow();renderIngs()}
});
$('newi').addEventListener('click',()=>openIng(null,'ing'));
$('newk').addEventListener('click',()=>openIng(null,'pack'));
$('ilist').addEventListener('click',e=>{const b=e.target.closest('[data-ied]');if(b)openIng(b.dataset.ied)});

// ================= overhead and rates events =================
$('ohlist').addEventListener('input',e=>{const t=e.target,rw=t.closest('[data-oi]');if(!rw||!t.dataset.ok||t.tagName==='SELECT')return;S.oh[+rw.dataset.oi][t.dataset.ok]=t.value.slice(0,80);save();ohTotal()});
$('ohlist').addEventListener('change',e=>{const t=e.target,rw=t.closest('[data-oi]');if(!rw||t.tagName!=='SELECT')return;S.oh[+rw.dataset.oi][t.dataset.ok]=t.value;save();renderOH()});
$('ohlist').addEventListener('click',e=>{const b=e.target.closest('[data-ohx]');if(!b)return;S.oh.splice(+b.dataset.ohx,1);save();renderOH()});
$('addoh').addEventListener('click',()=>{S.oh.push({id:uid('o'),name:'',amt:'',per:'m',life:''});save();renderOH();const r=$('ohlist').lastElementChild;if(r)r.querySelector('input').focus()});
$('rates').addEventListener('input',e=>{const k=e.target.id.replace('s-','');if(k in S.set){S.set[k]=e.target.value.slice(0,20);save();rateHints()}});
$('ohsum').addEventListener('change',e=>{if(e.target.id==='s-ohMode'){S.set.ohMode=e.target.value;save();ohTotal()}});
$('rates').addEventListener('change',e=>{const k=e.target.id.replace('s-','');if(k in S.set){S.set[k]=e.target.value;save()}});

// ================= data: backup, restore, export =================
function stamp(){return today()}
$('bk').addEventListener('click',()=>doBackup());
$('rs').addEventListener('click',()=>$('rsf').click());
$('rsf').addEventListener('change',async e=>{
  const f=e.target.files&&e.target.files[0];e.target.value='';if(!f)return;
  if(f.size>80e6){toast(L('Masyadong malaki ang file.','The file is too large.'));return}
  let d;try{d=JSON.parse(await f.text())}catch(x){toast(L('Hindi mabasa ang file. Backup ba ito ng Puhunan?','Cannot read the file. Is it a Puhunan backup?'));return}
  if(A&&A.isLocked(d)){const pw=await pwOpen();if(pw===null)return;try{d=await A.unlock(d,pw)}catch(x){toast(L('Mali ang password, o sira ang file.','Wrong password, or the file is damaged.'));return}}
  const u=A?A.unpack(d):(d&&Array.isArray(d.prods)&&Array.isArray(d.ings)?{puhunan:d,tinda:null}:null);
  if(!u||(!u.puhunan&&!u.tinda)){toast(L('Hindi ito backup ng Puhunan.','This is not a Puhunan backup.'));return}
  if(!u.puhunan){await info(L('Tinda lang ang laman ng backup na ito','This backup holds Tinda only'),L('Walang Puhunan records sa file na ito. Para maibalik ang Tinda, buksan ang Tinda › Iba pa › I-restore mula sa backup at piliin ang parehong file.','There are no Puhunan records in this file. To restore Tinda, open Tinda › More › Restore from backup and choose the same file.'),true);return}
  if(!await ask(L('Papalitan nito ang lahat ng nasa Puhunan ngayon. Ituloy?','This replaces everything in Puhunan now. Continue?'),L('Palitan','Replace')))return;
  S=clean(u.puhunan);saveNow();if(cur)closeEditor(true);renderAll();toast(L('Naibalik ang backup.','Backup restored.'));
  if(u.tinda)await info(L('May Tinda records din ang file','The file also has Tinda records'),L('Naibalik ang Puhunan. Para maibalik din ang Tinda, buksan ang Tinda › Iba pa › I-restore mula sa backup at piliin ang parehong file.','Puhunan is restored. To restore Tinda too, open Tinda › More › Restore from backup and choose the same file.'),true);
});
const csvq=v=>{let s=String(v==null?'':v);if(/^[=+\-@\t\r]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"'};
const csv=rows=>'﻿'+rows.map(r=>r.map(csvq).join(',')).join('\r\n');
const r2=x=>isFinite(x)?Math.round(x*100)/100:'';
$('xcsv').addEventListener('click',()=>{
  const rows=[['Product','Sold as','Pieces per batch','Sellable pieces','Ingredients','Packaging','Cooking','Labor','Other','Overhead share','Batch cost','Cost per piece','Cost per sale unit','Price','Profit per sale unit','Margin %','Markup %']];
  sells().forEach(p=>{const r=compute(p);rows.push([p.name,r.perPack>1?'pack of '+r.perPack:'piece',r.made,r.good,r2(r.ingW),r2(r.pk),r2(r.en),r2(r.lab),r2(r.oth),r2(r.oh),r2(r.total),r2(r.cpc),r2(r.cpu),r2(r.price),r2(r.profit),r2(r.margin*100),r2(r.markup*100)])});
  dl('puhunan-products-'+stamp()+'.csv',csv(rows),'text/csv');
});
// same columns as Tinda's item import template, so products can be added to Tinda with cost and price
$('xtinda').addEventListener('click',()=>{
  const rows=[['Name','Category','Price','Cost','Stock','Low stock','Barcode','Unit']];
  sells().forEach(p=>{const r=compute(p);if(!r.ok)return;rows.push([(p.name||'—')+(r.perPack>1?' ('+r.perPack+' pcs)':''),'Puhunan',r2(r.price),r2(r.cpu),'','','',r.perPack>1?'pack':'pc'])});
  dl('puhunan-para-sa-tinda-'+stamp()+'.csv',csv(rows),'text/csv');toast(L('I-import ito sa Tinda › Iba pa › Mag-import.','Import this in Tinda › More › Import.'));
});
$('wipe').addEventListener('click',async()=>{if(await ask(L('Burahin ang LAHAT ng produkto, sangkap at gastos sa phone na ito? Mag-backup muna kung kailangan.','Delete ALL products, ingredients and costs on this phone? Make a backup first if needed.'),L('Burahin lahat','Delete all'))){S=blank();saveNow();if(cur)closeEditor(true);renderAll();toast(L('Nabura lahat.','Everything deleted.'))}});

// ================= break-even =================
// Contribution per sale = price after deductions − variable cost (ingredients, packaging, cooking, labor, other).
// Monthly costs are covered by the planned sales mix: break-even = plan × (monthly costs ÷ planned contribution).
function bizBE(){
  const be=S.be,F=monthlyOH(),rows=[],bad=[],skip=[];let tcm=0,sales=0;
  sells().forEach(p=>{const r=compute(p);if(!r.ok||r.errs.length||!isFinite(r.cm)||!isFinite(r.price)){skip.push(p.name||'—');return}
    const v=be.units[p.id];const u=v!=null&&v!==''&&isFinite(num(v))?Math.max(0,num(v)):(isFinite(r.units)?r.units:0);
    if(r.cm<=0)bad.push(p.name||'—');tcm+=u*r.cm;sales+=u*r.price;rows.push({p,r,u})});
  const T=Math.max(0,num(be.target)||0),D=pos(num(be.days))?num(be.days):26;
  const k=F<=0?0:tcm>0?F/tcm:Infinity,kt=tcm>0?(F+T)/tcm:(F+T>0?Infinity:0);
  return{F,rows,tcm,sales,bad,skip,T,D,k,kt,profit:tcm-F};
}
const up1=x=>isFinite(x)?Math.ceil(x*10-1e-9)/10:NaN;
function renderBE(){
  const box=$('bebiz');if(!box)return;
  ['days','target'].forEach(k=>{const e=$('be-'+k);if(e&&document.activeElement!==e)e.value=S.be[k]||''});
  const b=bizBE();
  if(!b.rows.length){box.innerHTML='<p class="hint">'+L('Wala pang kumpletong produkto. Gumawa muna sa tab na Produkto, o gamitin ang Mabilisang kuwenta sa ibaba.','No complete products yet. Make one in the Products tab, or use the Quick calculator below.')+'</p>'+(b.skip.length?'<p class="hint">'+L('Kulang pa ang detalye: ','Still incomplete: ')+esc(b.skip.join(', '))+'</p>':'');renderQ();return}
  box.innerHTML='<div id="besum"></div><div class="tw" tabindex="0" role="region" aria-label="Break-even"><table class="t"><thead><tr><th>'+L('Produkto','Product')+'</th><th>'+L('Plano kada buwan','Planned a month')+'</th><th class="n">'+L('Natitira kada benta','Left per sale')+'</th><th class="n">'+L('Break-even kada buwan','Break-even a month')+'</th><th class="n">'+L('Kada araw','A day')+'</th><th class="n" data-bet>'+L('Para sa target','For the target')+'</th></tr></thead><tbody>'
   +b.rows.map(x=>{const r=x.r,v=S.be.units[x.p.id];return '<tr><td>'+esc(x.p.name||'—')+' <small class="hint">/ '+esc(r.perPack>1?L('pack','pack'):L('piraso','piece'))+'</small></td><td><input type="text" inputmode="decimal" autocomplete="off" data-beu="'+esc(x.p.id)+'" value="'+esc(v==null?'':v)+'" placeholder="'+esc(isFinite(r.units)?fq(r.units):'0')+'" aria-label="'+esc(L('Plano kada buwan: ','Planned a month: ')+(x.p.name||''))+'"></td><td class="n" data-bc="'+esc(x.p.id)+'"></td><td class="n" data-bb="'+esc(x.p.id)+'"></td><td class="n" data-bd="'+esc(x.p.id)+'"></td><td class="n" data-bt="'+esc(x.p.id)+'"></td></tr>'}).join('')
   +'</tbody></table></div><div id="benotes"></div>';
  beRefresh();renderQ();
}
function beRefresh(){
  const b=bizBE(),sum=$('besum');if(!sum)return;
  const fin=isFinite(b.k),showT=b.T>0;
  b.rows.forEach(x=>{const id=x.p.id,q=s=>document.querySelector('['+s+'="'+CSS.escape(id)+'"]');
    const be=x.u*b.k,bt=x.u*b.kt;
    q('data-bc').innerHTML='<span class="'+(x.r.cm<=0?'neg':'')+'">'+peso(x.r.cm)+'</span>';
    q('data-bb').textContent=fin?fq(Math.ceil(be-1e-9)):'—';
    q('data-bd').textContent=fin?fq(up1(be/b.D)):'—';
    q('data-bt').textContent=showT&&isFinite(b.kt)?fq(Math.ceil(bt-1e-9)):'—';q('data-bt').hidden=!showT});
  const th=document.querySelector('[data-bet]');if(th)th.hidden=!showT;
  let h='';const anyPlan=b.rows.some(x=>x.u>0);
  if(b.F<=0)h+='<div class="verdict info"><p>'+L('Wala pang buwanang gastos, kaya 0 ang break-even: may tubo ka sa bawat benta na mas mataas sa variable na gastos. Ilagay ang renta, internet, permit at gamit sa Buwanang gastos para maging tama ito.','No monthly costs yet, so break-even is 0: every sale above variable cost makes a profit. Enter rent, internet, permits and equipment in Monthly costs to make this accurate.')+'</p></div>';
  else if(!anyPlan)h+='<p class="hint">'+L('Ilagay ang plano kada buwan ng kahit isang produkto, o ang "Ilang batch kada buwan" sa produkto.','Enter a monthly plan for at least one product, or "Batches a month" on the product.')+'</p>';
  else if(!fin)h+='<div class="verdict bad"><p>'+L('Hindi mababawi ang buwanang gastos ('+peso(b.F)+') sa mga presyong ito: walang natitira sa benta pagkatapos ng variable na gastos.','Monthly costs ('+peso(b.F)+') can never be covered at these prices: nothing is left from sales after variable costs.')+'</p></div>';
  if(b.F>0&&anyPlan&&fin){
    const beS=b.sales*b.k;
    h+='<div class="rcard"><p class="lbl">'+L('Benta kada buwan para hindi malugi','Sales a month to break even')+'</p><p class="be-big">'+peso(beS,0)+'</p><p class="sub1">'+L('Mga ','About ')+peso(beS/b.D,0)+L(' kada araw sa ',' a day over ')+fq(b.D)+L(' araw',' days')+' · '+L('buwanang gastos ','monthly costs ')+peso(b.F)+'</p><div class="lines2">'
     +row(L('Sa plano mo: benta','At your plan: sales'),peso(b.sales,0))
     +row(L('Sa plano mo: tubo','At your plan: profit'),'<span class="'+(b.profit<0?'neg':'pos')+'">'+peso(b.profit,0)+'</span>')
     +row(b.k<=1?L('Puwedeng bumaba ang benta bago malugi','Sales can drop before a loss'):L('Kulang ang plano para hindi malugi','Your plan is short of break-even'),b.k<=1?pct(1-b.k):'+'+pct(b.k-1)+L(' pang benta',' more sales'))
     +(b.T>0&&isFinite(b.kt)?row(L('Benta para sa ₱','Sales for ₱')+fq(b.T)+L(' na tubo',' profit'),peso(b.sales*b.kt,0)+L(' kada buwan',' a month')+' · '+peso(b.sales*b.kt/b.D,0)+L(' kada araw',' a day')):'')
     +'</div></div>';}
  sum.innerHTML=h;
  let n='<p class="hint">'+L('Natitira kada benta = presyo (bawas ang fee o buwis) − variable na gastos (sangkap, packaging, gas, labor). Ito ang pambayad sa buwanang gastos at nagiging tubo. Ang break-even ng bawat produkto ay sumusunod sa halo ng plano mo.','Left per sale = price (less fees or tax) − variable cost (ingredients, packaging, gas, labor). It pays the monthly costs and then becomes profit. Each product\'s break-even follows your planned mix.')+'</p>';
  if(b.bad.length)n+='<div class="verdict bad"><p>'+L('Lugi ang bawat benta ng: ','Every sale loses money for: ')+esc(b.bad.join(', '))+L('. Itaas ang presyo o bawasan ang gastos nito.','. Raise its price or lower its cost.')+'</p></div>';
  if(b.skip.length)n+='<p class="hint">'+L('Hindi kasama dahil kulang ang detalye: ','Left out because details are missing: ')+esc(b.skip.join(', '))+'</p>';
  $('benotes').innerHTML=n;
}
// quick calculator, works without any saved data
const QK=['fixed','price','vc','fee','days','target','exp','cap'];
function quick(q){
  const F=Math.max(0,num(q.fixed)||0),P=num(q.price),V=num(q.vc),fee=pctIn(q.fee,0)/100,D=pos(num(q.days))?num(q.days):26,T=Math.max(0,num(q.target)||0),E=num(q.exp),C=Math.max(0,num(q.cap)||0);
  const o={F,P,V,fee,D,T,E,C};if(!pos(P)||!(V>=0))return o;
  o.cm=P*(1-fee)-V;if(o.cm<=0)return o;
  o.be=F>0?Math.ceil(F/o.cm-1e-9):0;o.beSales=o.be*P;
  if(T>0)o.tu=Math.ceil((F+T)/o.cm-1e-9);
  if(pos(E)){o.profit=E*o.cm-F;if(C>0)o.payback=o.profit>0?C/o.profit:Infinity}
  return o;
}
function renderQ(){
  const sel=$('q-from');if(!sel)return;
  const ok=sells().filter(p=>{const r=compute(p);return r.ok&&!r.errs.length});
  sel.innerHTML=opt('',L('— Pumili —','— Choose —'),true)+ok.map(p=>opt(p.id,p.name||'—',false)).join('');$('q-fromw').hidden=!ok.length;
  QK.forEach(k=>{const e=$('q-'+k);if(document.activeElement!==e)e.value=S.be.q[k]||''});
  qOut();
}
function qOut(){
  const o=quick(S.be.q),box=$('qres');
  if(!pos(o.P)||!(o.V>=0)){box.innerHTML='<p class="hint">'+L('Ilagay ang presyo at ang variable na gastos kada piraso o pack.','Enter the price and the variable cost per piece or pack.')+'</p>';return}
  if(!(o.cm>0)){box.innerHTML='<div class="verdict bad"><p>'+L('Lugi ang bawat benta: ','Every sale loses money: ')+peso(o.P*(1-o.fee))+L(' ang natitira sa presyo pero ',' is left from the price but the variable cost is ')+peso(o.V)+L(' ang variable na gastos. Hindi ito mababawi kahit gaano karami ang benta.','. More sales will not fix it.')+'</p></div>';return}
  let h='<div class="rcard"><p class="lbl">'+L('Break-even kada buwan','Break-even a month')+'</p><p class="be-big">'+fq(o.be)+' '+L('piraso o pack','pieces or packs')+'</p><p class="sub1">'+L('Benta na ','Sales of ')+peso(o.beSales,0)+' · '+L('mga ','about ')+fq(up1(o.be/o.D))+L(' kada araw sa ',' a day over ')+fq(o.D)+L(' araw',' days')+'</p><div class="lines2">'
   +row(L('Natitira kada benta','Left per sale'),peso(o.cm))
   +(o.tu?row(L('Para sa ₱','For ₱')+fq(o.T)+L(' na tubo',' profit'),fq(o.tu)+L(' kada buwan',' a month')+' · '+fq(up1(o.tu/o.D))+L(' kada araw',' a day')):'')
   +(isFinite(o.profit)?row(L('Tubo sa ','Profit at ')+fq(o.E)+L(' na benta',' sold'),'<span class="'+(o.profit<0?'neg':'pos')+'">'+peso(o.profit,0)+'</span>'):'')
   +(o.payback!=null?row(L('Mababawi ang puhunan sa simula','Start-up capital paid back in'),isFinite(o.payback)?fq(up1(o.payback))+L(' buwan',' months'):L('hindi, lugi pa','never, still a loss')):'')
   +'</div></div>';
  box.innerHTML=h;
}
$('pb').addEventListener('input',e=>{const t=e.target;
  if(t.dataset.beu){S.be.units[t.dataset.beu]=t.value.slice(0,20);save();beRefresh();return}
  if(t.id==='be-days'||t.id==='be-target'){S.be[t.id.slice(3)]=t.value.slice(0,20);save();beRefresh();return}
  if(t.id&&t.id.startsWith('q-')&&t.id!=='q-from'){S.be.q[t.id.slice(2)]=t.value.slice(0,20);save();qOut()}
});
$('q-from').addEventListener('change',e=>{const p=PROD(e.target.value);if(!p)return;const r=compute(p),q=S.be.q;
  q.price=String(Math.round(r.price*100)/100);q.vc=String(Math.round(r.vpu*100)/100);q.fee=String(Math.round(r.fee*1000)/10);
  const F=monthlyOH();if(F>0)q.fixed=String(Math.round(F*100)/100);if(isFinite(r.units))q.exp=String(Math.round(r.units*100)/100);
  save();e.target.value='';QK.forEach(k=>{$('q-'+k).value=q[k]||''});qOut()});

// ================= keeping records safe =================
// Records live only in this browser. Remind people to back up, ask the browser not to clear them,
// and offer to install the app (installed apps are not cleared by Safari's 7-day rule).
const hasData=()=>S.prods.length>0||S.ings.length>0;
const daysSince=d=>d?Math.max(0,Math.floor((Date.now()-Date.parse(d+'T00:00:00'))/864e5)):Infinity;
const isIOS=/iPhone|iPad|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
const standalone=()=>(window.matchMedia&&matchMedia('(display-mode: standalone)').matches)||navigator.standalone===true;
let persisted=null,installEvt=null;
function protect(){if(persisted!==null||!hasData()||!navigator.storage||!navigator.storage.persist)return;persisted=false;
  navigator.storage.persisted().then(x=>x||navigator.storage.persist()).then(x=>{persisted=!!x;bkInfo()}).catch(()=>{})}
window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();installEvt=e;bkInfo()});
window.addEventListener('appinstalled',()=>{installEvt=null;bkInfo()});
// how many products are linked in Tinda on this browser (read-only look at Tinda's records)
let tindaT=null;
function linkInfo(t){if(t!==undefined)tindaT=t;t=tindaT;const box=$('tlink');if(!box)return;const ids=new Set(S.prods.map(p=>p.id));
  const n=t&&Array.isArray(t.products)?t.products.filter(x=>x&&x.pz&&ids.has(x.pz.id)).length:0;
  box.hidden=!n;box.textContent=n?'✓ '+n+L(' produkto ang naka-link sa Tinda. Kusang sumusunod doon ang puhunan at presyo nila.',n===1?' product is linked in Tinda. Its cost and price follow this app there by themselves.':' products are linked in Tinda. Their cost and price follow this app there by themselves.'):''}
function bkInfo(){
  const box=$('bkinfo');if(!box)return;const d=S.meta.lastBk,n=daysSince(d);
  let h='<p>'+(d?L('Huling backup: ','Last backup: ')+esc(d)+' ('+(n===0?L('ngayon','today'):n+L(' araw na',' days ago'))+')':'⚠ '+L('Wala pang backup.','No backup yet.'))+'</p>';
  if(tindaHas)h+='<p>✓ '+L('Kasama sa backup ang Tinda records sa browser na ito.','Backups include the Tinda records in this browser.')+'</p>';
  if(persisted===true)h+='<p>✓ '+L('Pinayagan ng browser na huwag burahin ang records kapag kulang ang storage.','The browser agreed not to clear the records when storage runs low.')+'</p>';
  if(standalone())h+='<p>✓ '+L('Naka-install sa home screen.','Installed on the home screen.')+'</p>';
  else if(installEvt)h+='<p><button type="button" class="ghost" id="inst">📲 '+L('I-install sa home screen','Install on the home screen')+'</button></p>';
  else if(isIOS)h+='<p>📲 '+L('Sa iPhone, buksan ito sa Safari, pindutin ang Share, saka "Add to Home Screen". Kapag hindi naka-install, puwedeng burahin ng Safari ang records kung mga 7 araw na hindi nabubuksan.','On iPhone, open this in Safari, tap Share, then "Add to Home Screen". If not installed, Safari may clear the records after about 7 days without opening it.')+'</p>';
  box.innerHTML=h;linkInfo();
}
function bkBar(){
  const b=$('bkbar');if(!b)return;
  const show=hasData()&&(+S.meta.changes||0)>=3&&daysSince(S.meta.lastBk)>=7&&S.meta.snooze!==today();
  b.hidden=!show;const st=$('bkst');
  if(st){const on=hasData()&&!show&&!!A;st.hidden=!on;if(on){const last=lastMs();st.className='bkst '+A.level(last,7);st.innerHTML='<span>'+esc(A.statusText(last,7))+'</span><button type="button" class="ghost" data-bk="now">💾 Backup</button><button type="button" class="lnk" data-bk="why">'+esc(A.L.why())+'</button>'}else st.innerHTML=''}
  if(!show){b.innerHTML='';return}
  const d=S.meta.lastBk;
  b.innerHTML='<p><b>'+(d?daysSince(d)+L(' araw na mula sa huling backup.',' days since your last backup.'):L('Wala pang backup ang records mo.','Your records have no backup yet.'))+'</b> '+L('Nasa phone mo lang ang mga ito. Kapag nabura ang browser data o nawala ang phone, mawawala rin ang lahat.','They are only on your phone. If browser data is cleared or the phone is lost, everything is gone.')+(isIOS&&!standalone()?' '+L('Sa iPhone, puwede ring burahin ng Safari kung mga 7 araw na hindi nabubuksan, maliban kung naka-add sa Home Screen.','On iPhone, Safari may also clear it after about 7 days without opening, unless it is added to the Home Screen.'):'')+'</p><div class="btns"><button type="button" class="pri" data-bk="now">⬇️ '+L('I-backup ngayon','Back up now')+'</button><button type="button" class="ghost" data-bk="later">'+L('Mamaya','Later')+'</button><button type="button" class="lnk" data-bk="why">'+L('Bakit?','Why?')+'</button></div>';
}
async function doBackup(){
  saveNow(true);if(safeOpen())$('safe').close();
  const tin=A?await A.readTinda():null;tindaHas=!!tin;let pw='';
  if(tin){pw=await pwMake();if(pw===null)return}
  const at=Date.now();let text=A?JSON.stringify(A.pack('puhunan',S,tin)):JSON.stringify(S);
  if(pw){try{text=await A.lock(text,pw,at)}catch(x){toast(L('Hindi kayang lagyan ng password ng browser na ito ang backup. Subukan nang walang password.','This browser cannot lock the backup with a password. Try again without one.'));return}}
  const name=A?A.fileName('',stamp()):'puhunan-backup-'+stamp()+'.json';let shared=false;
  try{if(typeof File==='function'&&navigator.canShare&&window.matchMedia&&matchMedia('(pointer:coarse)').matches){const f=new File([text],name,{type:'application/json'});if(navigator.canShare({files:[f]})){await navigator.share({files:[f],title:'Asenso backup'});shared=true}}}
  catch(e){if(e&&e.name==='AbortError')return}
  if(!shared)dl(name,text,'application/json');
  S.meta.lastBk=today();S.meta.bkAt=String(at);S.meta.changes='0';S.meta.snooze='';S.meta.snz='';if(!S.meta.seen)S.meta.seen=String(at);saveNow(true);
  if(A)A.noteBackup(tin?['puhunan','tinda']:['puhunan']);bkBar();bkInfo();
  toast((tin?L('Kasama ang Tinda. ','Tinda included. '):'')+(shared?L('Naipadala ang backup. Itago ito sa Google Drive o Messenger, hindi lang sa phone.','Backup shared. Keep it in Google Drive or Messenger, not only on the phone.'):L('Na-download ang backup. Ipadala ito sa sarili sa Messenger, Google Drive o email.','Backup downloaded. Send it to yourself on Messenger, Google Drive or email.')));
}
// ---------- reminder pop-up, move-to-a-new-phone steps, small dialogs (text from /shared/asenso-safe.js) ----------
const safeOpen=()=>$('safe').open;
// The other app may have made a backup that holds Puhunan too: count it as Puhunan's backup.
function takeShared(){if(!A)return;const sh=A.lastShared('puhunan');if(sh&&sh>(+S.meta.bkAt||0)){S.meta.bkAt=String(sh);S.meta.lastBk=new Date(sh).toISOString().slice(0,10);S.meta.changes='0';saveNow(true)}}
function lastMs(){const own=+S.meta.bkAt||(S.meta.lastBk?Date.parse(S.meta.lastBk+'T00:00:00'):0)||0;return Math.max(own,A?A.lastShared('puhunan'):0)}
// opens the shared dialog; buttons: [[label, value, primary]]; resolves with the value (null when closed)
function safeDlg(title,body,buttons,onOpen){return new Promise(res=>{const d=$('safe');if(d.open)d.close();
  $('safeT').textContent=title;$('safeBody').innerHTML=body;
  $('safeBtns').innerHTML=buttons.map((b,i)=>'<button type="button" class="'+(b[2]?'pri':'ghost')+'" data-sv="'+i+'">'+esc(b[0])+'</button>').join('');
  let val=null;const fin=()=>{d.onclose=null;$('safeBtns').onclick=null;$('safeX').onclick=null;res(val)};
  $('safeBtns').onclick=e=>{const b=e.target.closest('[data-sv]');if(!b)return;const bt=buttons[+b.dataset.sv];if(bt[3]&&bt[3]()===false)return;val=bt[1];d.close()};
  $('safeX').onclick=()=>d.close();d.onclose=fin;d.showModal();const pb=$('safeBtns').querySelector('.pri');if(pb)pb.focus();if(onOpen)onOpen(d)})}
function info(title,text,toTinda){return safeDlg(title,'<p class="as-lead">'+esc(text)+'</p>',(toTinda?[[L('Buksan ang Tinda','Open Tinda'),'t',true]]:[]).concat([[L('Sige','OK'),'ok',!toTinda]])).then(v=>{if(v==='t')location.href='/tinda/'})}
// asks for an optional password when the backup holds Tinda's customers and credit; '' = no password, null = cancelled
function pwMake(){let pw='';return safeDlg(L('🔒 Password ng backup (optional)','🔒 Backup password (optional)'),
  '<p class="as-lead">'+L('Kasama sa backup ang Tinda records mo: benta, utang at pangalan ng customer. Kapag may password, walang makakabasa ng file kung wala ito. Iwanang blangko kung ayaw ng password. <b>Kapag nakalimutan ang password, hindi na mabubuksan ang backup.</b>','The backup includes your Tinda records: sales, credit and customer names. With a password, nobody can read the file without it. Leave it blank for no password. <b>If you forget the password, the backup cannot be opened.</b>')+'</p>'
  +'<label class="f"><span>'+L('Password','Password')+'</span><input type="password" id="pw1" maxlength="60" autocomplete="new-password"></label><label class="f"><span>'+L('I-type ulit','Type it again')+'</span><input type="password" id="pw2" maxlength="60" autocomplete="new-password"></label><p class="hint" id="pwE" role="alert"></p>',
  [[L('Gumawa ng backup','Make backup'),'ok',true,()=>{const a=$('pw1').value,b=$('pw2').value;if(a!==b){$('pwE').textContent=L('Hindi magkapareho ang password.','The passwords do not match.');return false}pw=a}],[L('Huwag muna','Cancel'),null]],()=>$('pw1').focus()).then(v=>v===null?null:pw)}
function pwOpen(){let pw='';return safeDlg(L('🔒 May password ang backup','🔒 This backup has a password'),'<label class="f"><span>'+L('Password ng backup','Backup password')+'</span><input type="password" id="pw1" maxlength="60" autocomplete="current-password"></label>',
  [[L('Buksan','Open'),'ok',true,()=>{pw=$('pw1').value}],[L('Huwag','Cancel'),null]],()=>$('pw1').focus()).then(v=>v===null?null:pw)}
async function showMove(){if(!A)return;const v=await safeDlg(A.L.moveTitle(),A.moveHTML('puhunan'),[[A.L.backupNow(),'bk',true],[L('Isara','Close'),null]]);if(v==='bk')doBackup()}
// kind: 'first' (first notice), 'due' (backup is old) or 'info' (opened by the person)
async function showPop(kind){if(!A)return;const m=S.meta,now=Date.now();
  if(!m.seen){m.seen=String(now);saveNow(true)}
  const tin=await A.readTinda();tindaHas=!!tin;const o={app:'puhunan',kind,last:lastMs(),other:tindaHas};
  const body=A.popupHTML(o)+'<label class="as-stop"><input type="checkbox" id="nopop"'+(m.nopop==='1'?' checked':'')+'> <span>'+A.L.stop()+'</span></label>';
  const v=await safeDlg(A.popupTitle(o),body,[[A.L.backupNow(),'bk',true,()=>{m.nopop=$('nopop').checked?'1':''}],[A.L.move(),'mv',false,()=>{m.nopop=$('nopop').checked?'1':''}],[A.L.later(),'later',false,()=>{m.nopop=$('nopop').checked?'1':''}]],d=>{const c=d.querySelector('#nopop');c.onchange=()=>{m.nopop=c.checked?'1':'';saveNow(true)}});
  if(v!=='bk')m.snz=String(now+864e5);saveNow(true);bkBar();
  if(v==='bk')doBackup();else if(v==='mv')showMove();
}
// shown at start, when coming back to the page, and after closing a product; never over another dialog
function checkPop(){if(!A||!hasData()||safeOpen()||$('dlg').open||$('cf').open)return;takeShared();const m=S.meta;
  const k=A.due({has:true,last:lastMs(),changes:+m.changes||0,days:7,min:3,snooze:+m.snz||0,stop:m.nopop==='1',seen:+m.seen||0});
  if(k)showPop(k)}
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')setTimeout(checkPop,400)});
window.addEventListener('storage',e=>{if(e.key==='asenso-bk'){takeShared();bkBar();bkInfo()}});
document.addEventListener('click',e=>{const b=e.target.closest('[data-bk],#inst');if(!b)return;
  if(b.id==='inst'){if(installEvt){installEvt.prompt();installEvt.userChoice.finally(()=>{installEvt=null;bkInfo()})}return}
  const k=b.dataset.bk;if(k==='now')doBackup();else if(k==='why')showPop('info');else if(k==='move')showMove();else{S.meta.snooze=today();saveNow(true);bkBar()}});

// ================= costing sheet (print) =================
function printSheet(p){
  const r=compute(p);if(!r.ok){toast(L('Kumpletuhin muna ang produkto.','Complete the product first.'));return}
  const unit=r.perPack>1?L('pack ('+r.perPack+' piraso)','pack ('+r.perPack+' pieces)'):L('piraso','piece');
  const tr=(a,b,c,d)=>'<tr><td>'+a+'</td><td>'+(b||'')+'</td><td>'+(c||'')+'</td><td class="n">'+d+'</td></tr>';
  let rows='<tr class="sh"><th colspan="4">A. '+L('Direktang materyales (sangkap)','Direct materials (ingredients)')+'</th></tr>';
  p.items.forEach((it,ix)=>{const g=src(it.iid),l=r.lines.find(x=>x.ix===ix);if(!g||g.cycle)return;rows+=tr(esc(g.name),esc(it.amt)+' '+esc(ul(it.unit)),peso(num(g.price))+' / '+esc(fq(num(g.qty)))+' '+esc(ul(g.unit)),l&&!l.err?peso(l.c):esc(errText(l?l.err:'')))});
  if(r.waste)rows+=tr(L('Palugit sa sayang','Waste allowance'),fq(r.waste)+'%','',peso(r.ingW-r.ing));
  rows+='<tr class="st"><td colspan="3">'+L('Kabuuang sangkap','Total ingredients')+'</td><td class="n">'+peso(r.ingW)+'</td></tr>';
  rows+='<tr class="sh"><th colspan="4">B. Packaging</th></tr>';
  p.pack.forEach((it,ix)=>{const g=ING(it.iid),l=r.plines.find(x=>x.ix===ix);if(!g)return;rows+=tr(esc(g.name),esc(it.amt)+' / '+esc(it.per==='pc'?L('piraso','piece'):it.per),peso(num(g.price))+' / '+esc(fq(num(g.qty)))+' '+esc(ul(g.unit)),l&&!l.err?peso(l.c):'—')});
  rows+='<tr class="st"><td colspan="3">'+L('Kabuuang packaging','Total packaging')+'</td><td class="n">'+peso(r.pk)+'</td></tr>';
  rows+='<tr class="sh"><th colspan="4">C. '+L('Direktang paggawa (labor)','Direct labor')+'</th></tr>'+tr(L('Oras ng paggawa','Labor hours'),fq(r.hrs)+' '+L('oras','hrs'),peso(r.rate)+' / '+L('oras','hr'),peso(r.lab));
  rows+='<tr class="sh"><th colspan="4">D. Overhead</th></tr>'+tr(p.emode==='elec'?L('Kuryente','Electricity'):p.emode==='lpg'?'Gas (LPG)':L('Pagluluto','Cooking'),p.emode==='none'?'':fq(r.mins)+' min','',peso(r.en));
  p.other.forEach(o=>{if(num(o.amt))rows+=tr(esc(o.name||L('Iba pa','Other')),'','',peso(num(o.amt)))});
  rows+=tr(L('Bahagi ng buwanang gastos','Share of monthly costs'),r.tb?peso(r.ohM)+(r.ohMode==='time'?L(', ayon sa minuto sa oven',', by oven minutes'):r.ohMode==='labor'?L(', ayon sa oras ng paggawa',', by labor hours'):' ÷ '+fq(r.tb)+' batch'):'','',peso(r.oh));
  rows+='<tr class="st"><td colspan="3">'+L('KABUUANG GASTOS NG BATCH','TOTAL BATCH COST')+'</td><td class="n">'+peso(r.total)+'</td></tr>';
  const sum='<table class="sum">'+[[L('Nagawa / sira / maibebenta','Made / rejects / sellable'),fq(r.made)+' / '+fq(r.rej)+' / '+fq(r.good)],[L('Gastos kada piraso','Cost per piece'),peso(r.cpc)],[L('Gastos kada ','Cost per ')+unit,peso(r.cpu)],[(r.method==='margin'?L('Gustong tubo','Target margin'):L('Patong','Markup'))+' · '+L('bawas sa benta','taken from sales'),pct(r.m)+' · '+pct(r.fee)],[L('Mungkahing presyo','Suggested price'),peso(r.sugg)],[L('Presyong gagamitin','Price used'),peso(r.price)],[L('Tubo kada ','Profit per ')+unit,peso(r.profit)+' ('+pct(r.margin)+')'],[L('Reseller','Reseller')+' (−'+pct(r.disc)+')',peso(r.rprice)],[L('Delivery app para pareho ang tubo','Delivery app for the same profit'),r.comm?peso(r.appNeed):'—']].map(x=>'<tr><td>'+x[0]+'</td><td class="n">'+x[1]+'</td></tr>').join('')+'</table>';
  $('sheet').innerHTML='<h1>'+L('Costing Sheet','Costing Sheet')+': '+esc(p.name||'—')+'</h1><p>'+L('Petsa','Date')+': '+today()+' · '+L('Para sa isang batch','For one batch')+'</p><table class="cs"><thead><tr><th>'+L('Gastos','Item')+'</th><th>'+L('Dami','Qty')+'</th><th>'+L('Presyo ng pack','Pack price')+'</th><th class="n">'+L('Halaga','Amount')+'</th></tr></thead><tbody>'+rows+'</tbody></table>'+sum+(p.note?'<p><b>'+L('Tala','Notes')+':</b> '+esc(p.note)+'</p>':'')+'<p class="ft">Puhunan · asenso.dunong.org/puhunan · Made by Dunong</p>';
  window.print();
}

// ================= example data =================
function loadSample(){
  const mk=(n,q,u,price,gc,gp,type)=>{const i={id:uid('i'),name:n,type:type||'ing',qty:String(q),unit:u,price:String(price),gc:gc?String(gc):'',gp:gp?String(gp):'',note:L('Halimbawang presyo lang','Example price only'),at:today(),hist:[]};S.ings.push(i);return i.id};
  const fl=mk(L('Harina (all-purpose flour)','All-purpose flour'),1,'kg',60,120),bs=mk('Baking soda',100,'g',30,288),sa=mk(L('Asin (salt)','Salt'),1,'kg',30,288),bu=mk('Butter',225,'g',145,227),
    ws=mk(L('Asukal na puti (white sugar)','White sugar'),1,'kg',85,198),br=mk(L('Asukal na pula (brown sugar)','Brown sugar'),1,'kg',80,213),eg=mk(L('Itlog (eggs)','Eggs'),1,'tray',240,0,50),va=mk('Vanilla',60,'ml',45,224),
    cc=mk('Chocolate chips',500,'g',230,170),po=mk(L('Plastic pouch','Plastic pouch'),100,'pc',120,0,0,'pack'),st=mk(L('Sticker na label','Sticker label'),100,'pc',150,0,0,'pack');
  const p=newProd();Object.assign(p,{name:L('Chocolate chip cookies (halimbawa)','Chocolate chip cookies (example)'),made:'48',rej:'2',perPack:'4',bpm:'8',waste:'3',emode:'lpg',pre:'10',mpl:'10',cap:'12',hrs:'2',method:'markup',pct:'60',
    items:[{iid:fl,amt:'2 1/4',unit:'tasa'},{iid:bs,amt:'1',unit:'kutsarita'},{iid:sa,amt:'1',unit:'kutsarita'},{iid:bu,amt:'1',unit:'pk'},{iid:ws,amt:'3/4',unit:'tasa'},{iid:br,amt:'3/4',unit:'tasa'},{iid:eg,amt:'2',unit:'pc'},{iid:va,amt:'1',unit:'kutsarita'},{iid:cc,amt:'2',unit:'tasa'}],
    pack:[{iid:po,amt:'1',unit:'pc',per:'pack'},{iid:st,amt:'1',unit:'pc',per:'pack'}],other:[]});
  S.prods.push(p);
  if(!num(S.set.lpgPrice)){S.set.lpgPrice='1300';S.set.lpgHours='20'}
  if(!S.oh.length)S.oh.push({id:uid('o'),name:L('Internet at load','Internet and load'),amt:'300',per:'m',life:''},{id:uid('o'),name:L('Oven (₱6,000, 3 taon)','Oven (₱6,000, 3 years)'),amt:'6000',per:'eq',life:'36'});
  saveNow();renderAll();openEditor(p.id);toast(L('Halimbawa lang ang mga presyo. Palitan ng sarili mong presyo.','Prices are examples only. Replace them with your own.'));
}

// test hook: pure costing functions, read-only
window.PUHUNAN={amt,convert,lineCost,roundUp,compute:p=>compute(p),state:()=>S,bizBE:()=>bizBE(),quick:q=>quick(q),checkPop:()=>checkPop(),linkFeed:()=>linkFeed()};

takeShared();applyLang();if(hasData())setTimeout(checkPop,600);// only for records that were there when the page opened, never over a product just started
linkFeed();
if(A)A.readTinda().then(t=>{tindaHas=!!t;bkInfo();linkInfo(t)});
if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('sw.js').catch(()=>{});
})();
