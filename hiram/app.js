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
  calc();renderRows();plan();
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

// ---------- true cost calculator ----------
const FREQ={day:1,week:7,biweek:14,semi:MONTH/2,month:MONTH};
function mode(){return document.querySelector('input[name=mode]:checked').value}
function syncFields(){
  const m=mode(),once=$('freq').value==='once';
  $('fa').hidden=m!=='a';$('fb').hidden=m!=='b';
  $('w-days').hidden=!once;$('w-n').hidden=once;
}
function line(k,v,strong){
  const r=el('div',{class:'row'+(strong?' big':'')});
  r.append(el('span',null,k),el('b',null,v));return r;
}
function calc(){
  syncFields();
  const out=$('res');out.textContent='';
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
