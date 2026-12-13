// Hiram: online loan calculator and payoff planner. Made by Dunong (https://dunong.org).
// Everything runs in the browser. The payoff list is kept in this browser's localStorage only.
'use strict';
const $=id=>document.getElementById(id);
const LK='asenso-lang',PK='hiram-plan';
const MONTH=30.4167;            // average days in a month
const CAP_AMT=10000, CAP_DAYS=4*MONTH+0.5, CAP_EIR=0.12, CAP_NOM=0.06;
let lang=document.documentElement.dataset.l==='en'?'en':'tl';
const L=(tl,en)=>lang==='en'?en:tl;

// ---------- language ----------
function applyLang(){
  document.documentElement.dataset.l=lang;
  document.documentElement.lang=lang==='tl'?'fil':'en';
  document.querySelectorAll('.lgb').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.l===lang)));
  document.querySelectorAll('option[data-tl]').forEach(o=>{o.textContent=lang==='en'?o.dataset.en:o.dataset.tl});
  document.querySelectorAll('[data-ph-tl]').forEach(e=>{e.placeholder=lang==='en'?e.dataset.phEn:e.dataset.phTl});
  calc();gov();renderRows();plan();
}
document.querySelectorAll('.lgb').forEach(b=>b.addEventListener('click',()=>{
  lang=b.dataset.l;try{localStorage.setItem(LK,lang)}catch(e){}applyLang();
}));

// ---------- helpers ----------
function num(el){
  const v=parseFloat(String(el.value||'').replace(/[₱,\s]/g,''));
  return isFinite(v)?v:NaN;
}
function peso(x){return '₱'+x.toLocaleString('en-PH',{minimumFractionDigits:2,maximumFractionDigits:2})}
function pct(x){
  const p=x*100;
  return (p>=100?Math.round(p).toLocaleString('en-PH'):p.toFixed(p<10?2:1))+'%';
}
function el(tag,attrs,text){
  const e=document.createElement(tag);
  if(attrs)for(const k in attrs){if(k==='class')e.className=attrs[k];else e.setAttribute(k,attrs[k])}
  if(text!=null)e.textContent=text;
  return e;
}
// rate per period r such that recv = sum_{k=1..n} pay/(1+r)^k
function irr(recv,pay,n){
  const pv=r=>{let s=0,f=1;for(let k=1;k<=n;k++){f/=(1+r);s+=pay*f}return s};
  let lo=0,hi=1;
  while(pv(hi)>recv&&hi<1e6)hi*=2;
  for(let i=0;i<200;i++){const m=(lo+hi)/2;if(pv(m)>recv)lo=m;else hi=m}
  return (lo+hi)/2;
}

// rate per month r for cash flows: recv now, payments [ [timeInMonths, amount], ... ]
function irrT(recv,flows){
  const pv=r=>flows.reduce((s,[t,a])=>s+a/Math.pow(1+r,t),0);
  let lo=0,hi=1;
  while(pv(hi)>recv&&hi<1e6)hi*=2;
  for(let i=0;i<200;i++){const m=(lo+hi)/2;if(pv(m)>recv)lo=m;else hi=m}
  return (lo+hi)/2;
}
// level payment for a diminishing-balance loan
function amort(P,r,n){return r>0?P*r/(1-Math.pow(1+r,-n)):P/n}
// collapsible month-by-month table
function schedule(P,r,n,pay,startMonth){
  const d=el('details',{class:'sched'});
  d.append(el('summary',null,L('Tingnan ang hulugan kada buwan','See the month-by-month schedule')));
  const t=el('table',{class:'t'});const th=el('tr');
  [L('Hulog #','Payment #'),L('Bayad','Payment'),L('Interes','Interest'),L('Principal','Principal'),L('Natitira','Balance')].forEach(h=>th.append(el('th',null,h)));
  const thead=el('thead');thead.append(th);t.append(thead);
  const tb=el('tbody');let bal=P;
  for(let k=1;k<=n;k++){
    const i=bal*r;let pr=pay-i;if(k===n)pr=bal;bal=Math.max(0,bal-pr);
    const tr=el('tr');[String(k+(startMonth||0)),peso(k===n?pr+i:pay),peso(i),peso(pr),peso(bal)].forEach(v=>tr.append(el('td',null,v)));tb.append(tr);
  }
  t.append(tb);const w=el('div',{class:'tw'});w.append(t);d.append(w);return d;
}

// ---------- tabs ----------
const tabs=[...document.querySelectorAll('[role=tab]')];
function showTab(t){
  tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',String(on));x.tabIndex=on?0:-1;$(x.getAttribute('aria-controls')).hidden=!on});
}
tabs.forEach((t,i)=>{
  t.addEventListener('click',()=>showTab(t));
  t.addEventListener('keydown',e=>{
    if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();const n=tabs[(i+(e.key==='ArrowRight'?1:tabs.length-1))%tabs.length];showTab(n);n.focus()}
  });
});
if(location.hash==='#plano'||location.hash==='#plan')showTab($('tab-plan'));
if(location.hash==='#sss'||location.hash==='#pagibig')showTab($('tab-gov'));

// ---------- true cost calculator ----------
const FREQ={day:1,week:7,biweek:14,semi:MONTH/2,month:MONTH};
function mode(){return document.querySelector('input[name=mode]:checked').value}
function syncFields(){
  const m=mode(),once=$('freq').value==='once';
  $('fa').hidden=m!=='a';$('fb').hidden=m!=='b';$('fc').hidden=m!=='c';$('sched').hidden=m==='c';
  $('w-days').hidden=!once;$('w-n').hidden=once;
}
function line(k,v,strong){
  const r=el('div',{class:'row'+(strong?' big':'')});
  r.append(el('span',null,k),el('b',null,v));return r;
}
function calc(){
  syncFields();
  const out=$('res');out.textContent='';
  if(mode()==='c'){calcC(out);return}
  const once=$('freq').value==='once';
  const n=once?1:Math.round(num($('n')));
  const per=once?num($('days')):FREQ[$('freq').value];
  let recv,pay,total,principal=NaN,nomMonthly=NaN;
  if(mode()==='a'){
    recv=num($('recv'));pay=num($('pay'));principal=num($('amtA'));
    total=pay*n;
  }else{
    const amt=num($('amt')),rate=num($('rate'))/100,unit=$('unit').value;
    const ded=num($('ded'))||0,add=num($('add'))||0;
    const days=n*per;
    const interest=unit==='day'?amt*rate*days:unit==='month'?amt*rate*days/MONTH:amt*rate;
    principal=amt;recv=amt-ded;total=amt+interest+add;pay=total/n;
    if(amt>0&&days>0)nomMonthly=interest/amt/(days/MONTH);
  }
  if(!(recv>0)||!(n>=1)||!(per>0)||!(total>0)||n>500){
    out.append(el('p',{class:'hint'},L('Ilagay ang mga numero sa itaas para makita ang tunay na gastos ng utang.','Fill in the numbers above to see what the loan really costs.')));
    return;
  }
  const days=n*per,cost=total-recv;
  const card=el('div',{class:'rcard'});
  if(cost<=0){
    card.append(el('p',{class:'big1'},L('Walang dagdag na bayad.','No extra cost.')),
      el('p',null,L('Ang babayaran mo ay hindi lalampas sa natanggap mo. Suriin muli kung tama ang mga numero.','You would pay back no more than you received. Check that the numbers are right.')));
    out.append(card);return;
  }
  const r=irr(recv,total/n,n);
  const monthly=r*MONTH/per,daily=r/per,yearly=monthly*12;
  card.append(el('p',{class:'lbl'},L('Tunay na interes (kasama ang fees)','True interest rate (fees included)')));
  card.append(el('p',{class:'big1'},L('mga ','about ')+pct(monthly)+L(' kada buwan',' a month')));
  card.append(el('p',{class:'sub1'},L('Katumbas ng mga ','Same as about ')+pct(daily)+L(' kada araw, o ',' a day, or ')+pct(yearly)+L(' kada taon',' a year')));
  const tb=el('div',{class:'lines'});
  tb.append(line(L('Perang natanggap mo','Cash you received'),peso(recv)));
  if(n>1)tb.append(line(L('Hulog','Each payment'),peso(total/n)+' × '+n));
  tb.append(line(L('Kabuuang babayaran','Total you pay back'),peso(total)));
  tb.append(line(L('Gastos ng utang (interes at fees)','Cost of the loan (interest and fees)'),peso(cost),true));
  tb.append(line(L('Sa bawat ₱1,000 na natanggap','For every ₱1,000 received'),peso(cost/recv*1000)));
  tb.append(line(L('Haba ng utang','Loan length'),Math.round(days)+L(' araw',' days')));
  card.append(tb);

  // bar comparison
  const scale=Math.max(monthly,CAP_EIR)*1.08;
  const bars=el('div',{class:'bars','aria-hidden':'true'});
  [[L('Ang loan na ito','This loan'),monthly,monthly>CAP_EIR?'bad':'you'],[L('Limit ng SEC (kasama fees)','SEC limit (with fees)'),CAP_EIR,'cap']].forEach(([k,v,c])=>{
    const b=el('div',{class:'bar'});b.append(el('span',null,k));
    const t=el('i',{class:c});t.style.width=Math.max(2,v/scale*100)+'%';
    const w=el('div',{class:'track'});w.append(t);b.append(w,el('b',null,pct(v)));bars.append(b);
  });
  card.append(bars);

  // verdict
  const p=isFinite(principal)&&principal>0?principal:recv;
  const inScope=p<=CAP_AMT&&days<=CAP_DAYS;
  const v=el('div',{class:'verdict'});
  if(inScope){
    const over=monthly>CAP_EIR+1e-9,nomOver=nomMonthly>CAP_NOM+1e-9,
      totOver=isFinite(principal)&&principal>0&&(total-principal)>principal;
    if(over||nomOver||totOver){
      v.classList.add('bad');
      v.append(el('b',null,L('⚠️ Mukhang lampas sa limit ng SEC','⚠️ This looks above the SEC limits')));
      const ul=el('ul');
      if(over)ul.append(el('li',null,L('Ang tunay na interes (kasama ang fees) ay lampas sa 12% kada buwan.','The true interest rate with fees is above 12% a month.')));
      if(nomOver)ul.append(el('li',null,L('Ang interes mismo ay lampas sa 6% kada buwan.','The interest alone is above 6% a month.')));
      if(totOver)ul.append(el('li',null,L('Ang kabuuang interes at fees ay higit pa sa halaga ng loan.','Total interest and fees are more than the loan amount.')));
      v.append(ul,el('p',null,L('Para sa loan na ₱10,000 pababa na hanggang 4 na buwan, mula Abril 1, 2026. Kung legit na lending company ito, puwede mo itong ireklamo sa SEC. Kung hindi pa ito tapos, huwag munang tanggapin ang loan.','For loans of ₱10,000 or less, up to 4 months, from April 1, 2026. If this is a registered lending company, you can report it to the SEC. If you have not taken the loan yet, think twice.')));
      const a=el('a',{href:L('/guides/hinaharass-ng-online-lending-app/','/guides/en/online-lending-app-harassment-your-rights/')},L('Paano magreklamo ›','How to report ›'));
      v.append(a);
    }else{
      v.classList.add('ok');
      v.append(el('b',null,L('✓ Pasok sa limit ng SEC','✓ Within the SEC limits')),
        el('p',null,L('Pasok ito sa 12% kada buwan na limit para sa loan na ₱10,000 pababa at hanggang 4 na buwan. Pero tandaan: ang ','This is within the 12% a month limit for loans of ₱10,000 or less, up to 4 months. But remember: ')+pct(monthly)+L(' kada buwan ay mahal pa rin. Ihambing muna sa SSS, Pag-IBIG o kooperatiba.',' a month is still expensive. Compare it with SSS, Pag-IBIG or a cooperative first.')));
    }
    if(!isFinite(principal)&&mode()==='a')v.append(el('p',{class:'hint'},L('Tip: ilagay ang halaga ng loan sa kontrata para masuri din ang ibang limit.','Tip: enter the loan amount in the contract to check the other limits too.')));
  }else{
    v.classList.add('info');
    v.append(el('b',null,L('Hindi sakop ng SEC limit','Not covered by the SEC limit')),
      el('p',null,L('Ang limit ay para lang sa loan na ₱10,000 pababa at hanggang 4 na buwan. Gamitin pa rin ang tunay na interes para ihambing ang mga alok: mas mababa, mas mabuti.','The limit covers only loans of ₱10,000 or less, up to 4 months. Still use the true rate to compare offers: lower is better.')));
  }
  card.append(v);
  card.append(el('p',{class:'hint'},L('Tantiya lang ito para makapaghambing. Hindi kasama ang multa sa late na bayad. Hindi ito legal na payo.','This is an estimate for comparing offers. Late penalties are not included. It is not legal advice.')));
  out.append(card);
}
document.querySelectorAll('#calc input,#calc select').forEach(e=>e.addEventListener('input',calc));

// diminishing balance (bank, coop, SSS, Pag-IBIG style)
function calcC(out){
  const P=num($('camt')),rv=num($('crate'))/100,n=Math.round(num($('cn'))),fee=num($('cfee'))||0;
  const r=$('cunit').value==='year'?rv/12:rv;
  if(!(P>0)||!(r>=0)||!(n>=1)||n>480||fee>=P){out.append(el('p',{class:'hint'},L('Ilagay ang halaga ng loan, interes at ilang buwan.','Enter the loan amount, interest and number of months.')));return}
  const pay=amort(P,r,n),total=pay*n,recv=P-fee,cost=total-recv;
  const card=el('div',{class:'rcard'});
  card.append(el('p',{class:'lbl'},L('Hulog kada buwan','Monthly payment')),el('p',{class:'big1'},peso(pay)));
  const m=cost>0?irrT(recv,Array.from({length:n},(_,k)=>[k+1,pay])):0;
  card.append(el('p',{class:'sub1'},L('Tunay na interes, kasama ang fees: mga ','True interest with fees: about ')+pct(m)+L(' kada buwan (',' a month (')+pct(m*12)+L(' kada taon)',' a year)')));
  const tb=el('div',{class:'lines'});
  tb.append(line(L('Perang matatanggap','Cash you receive'),peso(recv)),line(L('Hulog','Each payment'),peso(pay)+' × '+n),
    line(L('Kabuuang babayaran','Total you pay back'),peso(total)),line(L('Kabuuang interes','Total interest'),peso(total-P)),
    line(L('Gastos ng utang (interes at fees)','Cost of the loan (interest and fees)'),peso(cost),true));
  card.append(tb,schedule(P,r,n,pay));
  if(P<=CAP_AMT&&n<=4&&m>CAP_EIR+1e-9){const v=el('div',{class:'verdict bad'});v.append(el('b',null,L('⚠️ Mukhang lampas sa limit ng SEC','⚠️ This looks above the SEC limits')),el('p',null,L('Kung lending o financing company ito, lampas ito sa 12% kada buwan para sa loan na ₱10,000 pababa at hanggang 4 na buwan.','If this is a lending or financing company, it is above 12% a month for loans of ₱10,000 or less up to 4 months.')));card.append(v)}
  card.append(el('p',{class:'hint'},L('Ang interes ay kinukuwenta sa natitirang balanse bawat buwan (diminishing balance). Tantiya lang ito; ang lender ang may eksaktong halaga.','Interest is charged on the remaining balance each month (diminishing balance). This is an estimate; the lender has the exact figures.')));
  out.append(card);
}

// ---------- SSS and Pag-IBIG ----------
const SSS_RATE=0.08,SSS_RATE_COND=0.10,SSS_FEE=0.01,SSS_MSC_MAX=20000,SSS_MSC_MIN=5000,PI_RATE=0.014583;
function gov(){
  const which=document.querySelector('input[name=gov]:checked').value;
  $('gs').hidden=which!=='sss';$('gp').hidden=which!=='pi';
  const out=$('gres');out.textContent='';
  const card=el('div',{class:'rcard'});
  if(which==='sss'){
    const avg=num($('smsc')),cont=num($('scont')),two=$('stype').value==='2',cond=$('scond').checked;
    if(!(avg>0)){out.append(el('p',{class:'hint'},L('Ilagay ang average monthly salary credit mo (makikita sa My.SSS). Kung hindi mo alam, ilagay ang buwanang sahod mo.','Enter your average monthly salary credit (see My.SSS). If you do not know it, enter your monthly salary.')));return}
    const msc=Math.min(SSS_MSC_MAX,Math.max(SSS_MSC_MIN,Math.ceil(avg/500)*500));
    const v=el('div',{class:'verdict'});
    let mult=two?2:1;
    if(isFinite(cont)){
      if(cont<36){v.classList.add('bad');v.append(el('b',null,L('Hindi pa kwalipikado','Not eligible yet')),el('p',null,L('Kailangan ng 36 na posted na hulog para sa one-month loan.','A one-month loan needs 36 posted contributions.')));}
      else if(two&&cont<72){mult=1;v.classList.add('info');v.append(el('b',null,L('One-month loan lang muna','One-month loan only for now')),el('p',null,L('Kailangan ng 72 na posted na hulog para sa two-month loan. One-month loan ang kinuwenta.','A two-month loan needs 72 posted contributions. The one-month loan is shown.')));}
    }
    const rate=cond?SSS_RATE_COND:SSS_RATE,r=rate/12,P=msc*mult,n=24;
    // advance interest: from today to the end of next month (if approved today)
    const now=new Date(),end=new Date(now.getFullYear(),now.getMonth()+2,0);const days=Math.max(1,Math.round((end-now)/864e5));
    const adv=P*rate*days/365,fee=P*SSS_FEE,recv=P-fee-adv,pay=amort(P,r,n),total=pay*n;
    const a=days/MONTH,m=irrT(recv,Array.from({length:n},(_,k)=>[a+k+1,pay]));
    card.append(el('p',{class:'lbl'},L('Hulog kada buwan (24 na buwan)','Monthly payment (24 months)')),el('p',{class:'big1'},peso(pay)));
    card.append(el('p',{class:'sub1'},(mult===2?L('Two-month loan na ','Two-month loan of '):L('One-month loan na ','One-month loan of '))+peso(P)+L(' sa ',' at ')+(rate*100)+L('% kada taon','% a year')));
    const tb=el('div',{class:'lines'});
    tb.append(line(L('Halaga ng loan','Loan amount'),peso(P)),line(L('Service fee (1%)','Service fee (1%)'),'− '+peso(fee)),
      line(L('Advance na interes (tantiya, ','Advance interest (estimate, ')+days+L(' araw)',' days)'),'− '+peso(adv)),
      line(L('Perang matatanggap','Cash you receive'),peso(recv),true),line(L('Kabuuang babayaran','Total you pay back'),peso(total)),
      line(L('Tunay na interes, kasama ang fees','True interest with fees'),L('mga ','about ')+pct(m)+L(' kada buwan',' a month')));
    card.append(tb);if(v.childNodes.length)card.append(v);card.append(schedule(P,r,n,pay));
    card.append(el('p',{class:'hint'},L('Batay sa SSS Circular 2025-004. Ang bibilanging MSC ay hanggang ₱20,000 kaya hanggang ₱20,000 ang one-month loan at ₱40,000 ang two-month loan. Kailangan din ng 6 na hulog sa huling 12 buwan. Nasa Disclosure Statement ng SSS ang eksaktong halaga.','Based on SSS Circular 2025-004. The salary credit counted is at most ₱20,000, so a one-month loan is up to ₱20,000 and a two-month loan up to ₱40,000. You also need 6 contributions in the last 12 months. The SSS Disclosure Statement has the exact figures.')));
  }else{
    const tav=num($('ptav')),bal=num($('pbal'))||0,want=num($('pwant')),n=parseInt($('pterm').value,10);
    if(!(tav>0)){out.append(el('p',{class:'hint'},L('Ilagay ang Total Accumulated Value (TAV) mo. Makikita ito sa Virtual Pag-IBIG.','Enter your Total Accumulated Value (TAV). You can see it in Virtual Pag-IBIG.')));return}
    const max=Math.max(0,tav*0.9-bal),P=want>0?Math.min(want,max):max;
    if(!(P>0)){card.append(el('p',{class:'big1'},'₱0.00'),el('p',null,L('Wala pang mahihiram dahil sa natitirang balanse ng ibang short-term loan.','Nothing to borrow yet because of the balance on your other short-term loan.')));out.append(card);return}
    const r=PI_RATE,grace=P*r*2,pay=amort(P+grace,r,n),total=pay*n;
    const m=irrT(P,Array.from({length:n},(_,k)=>[k+3,pay]));
    card.append(el('p',{class:'lbl'},L('Hulog kada buwan (tantiya)','Monthly payment (estimate)')),el('p',{class:'big1'},peso(pay)));
    card.append(el('p',{class:'sub1'},n+L(' buwan, 1.4583% kada buwan. Unang bayad sa ikatlong buwan.',' months at 1.4583% a month. First payment in the third month.')));
    const tb=el('div',{class:'lines'});
    tb.append(line(L('Pinakamalaking puwedeng hiramin (90% ng TAV)','Most you can borrow (90% of TAV)'),peso(max)));
    if(bal>0)tb.append(line(L('Ibinawas na balanse ng ibang loan','Other loan balance deducted'),'− '+peso(bal)));
    tb.append(line(L('Halaga ng loan','Loan amount'),peso(P),true),line(L('Interes sa 2 buwang grace period','Interest during the 2-month grace period'),peso(grace)),
      line(L('Kabuuang babayaran','Total you pay back'),peso(total)),line(L('Kabuuang interes','Total interest'),peso(total-P)),
      line(L('Tunay na interes','True interest'),L('mga ','about ')+pct(m)+L(' kada buwan (',' a month (')+pct(m*12)+L(' kada taon)',' a year)')));
    card.append(tb,schedule(P+grace,r,n,pay,2));
    card.append(el('p',{class:'hint'},L('Tantiya ito batay sa 1.4583% kada buwan sa diminishing balance, at interes sa 2 buwang grace period na idinadagdag sa loan. Maaaring may kaunting diperensya sa eksaktong kuwenta ng Pag-IBIG, at puwede nilang babaan ang loan para hindi bumaba nang sobra ang take-home pay mo.','An estimate at 1.4583% a month on a diminishing balance, with the 2-month grace-period interest added to the loan. Pag-IBIG\'s exact figures may differ slightly, and they may lower the loan so your take-home pay does not drop too far.')));
  }
  out.append(card);
}
document.querySelectorAll('#govp input,#govp select').forEach(e=>e.addEventListener('input',gov));

// ---------- payoff planner ----------
let rows=[];
try{const s=JSON.parse(localStorage.getItem(PK)||'null');if(s&&Array.isArray(s.rows))rows=s.rows.slice(0,30);if(s){$('extra').value=s.extra||'';$('strat').value=s.strat==='small'?'small':'cost'}}catch(e){}
if(!rows.length)rows=[{name:'',bal:'',min:'',rate:''},{name:'',bal:'',min:'',rate:''}];
function save(){try{localStorage.setItem(PK,JSON.stringify({rows,extra:$('extra').value,strat:$('strat').value}))}catch(e){}}
function renderRows(){
  const box=$('debts');box.textContent='';
  rows.forEach((d,i)=>{
    const f=el('fieldset',{class:'debt'});
    f.append(el('legend',null,L('Utang ','Loan ')+(i+1)));
    const mk=(key,tl,en,ph,mode)=>{
      const w=el('label');w.append(el('span',null,L(tl,en)));
      const inp=el('input',{type:'text',autocomplete:'off',maxlength:'40'});
      if(mode)inp.setAttribute('inputmode','decimal');
      if(ph)inp.placeholder=ph;
      inp.value=d[key]||'';
      inp.addEventListener('input',()=>{d[key]=inp.value;save();plan()});
      w.append(inp);return w;
    };
    f.append(mk('name','Pangalan','Name',L('Hal. App A','e.g. App A')),
      mk('bal','Natitirang balanse ₱','Balance left ₱','0',1),
      mk('min','Hulog kada buwan ₱','Payment per month ₱','0',1),
      mk('rate','Dagdag na interes kada buwan %','Added interest per month %','0',1));
    const rm=el('button',{type:'button',class:'rm'},L('Alisin','Remove'));
    rm.addEventListener('click',()=>{rows.splice(i,1);if(!rows.length)rows.push({name:'',bal:'',min:'',rate:''});save();renderRows();plan()});
    f.append(rm);box.append(f);
  });
}
$('addrow').addEventListener('click',()=>{if(rows.length<30){rows.push({name:'',bal:'',min:'',rate:''});save();renderRows();plan();const ins=$('debts').querySelectorAll('fieldset:last-child input');if(ins[0])ins[0].focus()}});
['extra','strat'].forEach(id=>$(id).addEventListener('input',()=>{save();plan()}));

function simulate(debts,extra,strat,rollover){
  const ds=debts.map(d=>({...d,left:d.bal,done:0}));
  const order=ds.slice().sort(strat==='small'?(a,b)=>a.bal-b.bal||b.rate-a.rate:(a,b)=>b.rate-a.rate||a.bal-b.bal);
  const base=ds.reduce((s,d)=>s+d.min,0)+extra;
  let interest=0,paid=0;
  for(let m=1;m<=600;m++){
    const act=ds.filter(d=>d.left>0.005);
    act.forEach(d=>{const x=d.left*d.rate;d.left+=x;interest+=x});
    let budget=rollover?base:act.reduce((s,d)=>s+d.min,0);
    act.forEach(d=>{const p=Math.min(d.min,d.left);d.left-=p;budget-=p;paid+=p});
    if(rollover)for(const d of order){if(budget<=0.005)break;if(d.left<=0.005)continue;const p=Math.min(budget,d.left);d.left-=p;budget-=p;paid+=p}
    act.forEach(d=>{if(d.left<=0.005&&!d.done)d.done=m});
    if(ds.every(d=>d.left<=0.005))return{months:m,interest,paid,order:ds.slice().sort((a,b)=>a.done-b.done)};
  }
  return{stuck:true};
}
function monthName(m){
  const d=new Date();d.setDate(1);d.setMonth(d.getMonth()+m);
  return d.toLocaleDateString(lang==='en'?'en-PH':'fil-PH',{month:'short',year:'numeric'});
}
function plan(){
  const out=$('pres');out.textContent='';
  const debts=rows.map((d,i)=>({name:(d.name||'').trim()||L('Utang ','Loan ')+(i+1),bal:num({value:d.bal}),min:num({value:d.min}),rate:(num({value:d.rate})||0)/100}))
    .filter(d=>d.bal>0);
  const extra=Math.max(0,num($('extra'))||0);
  if(!debts.length){out.append(el('p',{class:'hint'},L('Ilagay ang balanse at hulog ng bawat utang para makita kung kailan ka matatapos.','Enter the balance and monthly payment of each loan to see when you will be done.')));return}
  if(debts.some(d=>!(d.min>0))){out.append(el('p',{class:'hint'},L('Lagyan ng hulog kada buwan ang bawat utang na may balanse.','Enter a monthly payment for every loan that has a balance.')));return}
  const res=simulate(debts,extra,$('strat').value,true);
  const card=el('div',{class:'rcard'});
  const need=debts.reduce((s,d)=>s+d.min,0)+extra;
  if(res.stuck){
    card.classList.add('badc');
    card.append(el('p',{class:'big1'},L('Hindi sapat ang hulog','The payments are not enough')),
      el('p',null,L('Sa ganitong hulog, lumalaki ang utang nang mas mabilis kaysa nababayaran. Kausapin ang lender para sa mas mahabang termino o mas mababang interes, at basahin ang gabay sa ibaba.','At these payments the debt grows faster than you pay it. Ask the lenders for a longer term or lower interest, and read the guide below.')));
    out.append(card);return;
  }
  card.append(el('p',{class:'lbl'},L('Bayad na ang lahat sa','All paid off by')));
  card.append(el('p',{class:'big1'},monthName(res.months)));
  card.append(el('p',{class:'sub1'},res.months+L(' buwan, kung ',' months, if you pay ')+peso(need)+L(' ang ibabayad mo kada buwan',' every month')));
  const ol=el('ol',{class:'order'});
  res.order.forEach(d=>{const li=el('li');li.append(el('b',null,d.name),el('span',null,' · '+L('tapos sa ','done in ')+monthName(d.done)));ol.append(li)});
  card.append(el('p',{class:'lbl'},L('Pagkakasunod ng matatapos','Order they get paid off')),ol);
  const tb=el('div',{class:'lines'});
  tb.append(line(L('Kabuuang ibabayad','Total you will pay'),peso(res.paid)));
  if(res.interest>0.005)tb.append(line(L('Dagdag na interes habang nagbabayad','Interest added while paying'),peso(res.interest)));
  if(extra>0){
    const b=simulate(debts,0,$('strat').value,false);
    if(b.stuck)tb.append(line(L('Kung hulog lang, walang extra','With payments only, no extra'),L('hindi matatapos','never finished')));
    else{
      tb.append(line(L('Kung hulog lang, walang extra','With payments only, no extra'),b.months+L(' buwan',' months')));
      if(b.interest-res.interest>0.5)tb.append(line(L('Matitipid mo sa interes','Interest you save'),peso(b.interest-res.interest),true));
    }
  }
  card.append(tb);
  card.append(el('p',{class:'hint'},L('Kapag natapos ang isang utang, ang hulog nito ay idadagdag sa susunod. Tantiya lang ito.','When one loan is done, its payment moves to the next one. This is an estimate.')));
  out.append(card);
}

applyLang();
