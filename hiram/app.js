// Hiram: online loan calculator and payoff planner. Made by Dunong (https://dunong.org).
// Everything runs in the browser. The payoff list is kept in this browser's localStorage only.
'use strict';
const $=id=>document.getElementById(id);
const LK='asenso-lang',PK='hiram-plan';
const MONTH=30.4167;            // average days in a month
const RT=window.HIRAM_RATES;
const CAP_AMT=RT.sec.maxAmount, CAP_DAYS=RT.sec.maxMonths*MONTH+0.5, CAP_EIR=RT.sec.effectiveMonthly, CAP_NOM=RT.sec.nominalMonthly;
let lang=document.documentElement.dataset.l==='en'?'en':'tl';
const L=(tl,en)=>lang==='en'?en:tl;

// ---------- language ----------
function applyLang(){
  document.documentElement.dataset.l=lang;
  document.documentElement.lang=lang==='tl'?'fil':'en';
  document.querySelectorAll('.lgb').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.l===lang)));
  document.querySelectorAll('option[data-tl]').forEach(o=>{o.textContent=lang==='en'?o.dataset.en:o.dataset.tl});
  document.querySelectorAll('[data-ph-tl]').forEach(e=>{e.placeholder=lang==='en'?e.dataset.phEn:e.dataset.phTl});
  calc();gov();compare();renderRows();plan();
}
document.querySelectorAll('.lgb').forEach(b=>b.addEventListener('click',()=>{
  lang=b.dataset.l;try{localStorage.setItem(LK,lang)}catch(e){}applyLang();
}));

// ---------- helpers ----------
// Reads an amount the same way as Sahod: allows ₱, commas, spaces, a trailing % and a trailing k (20k = 20,000).
// Anything else (letters, two dots, a negative) is not a number, so a typo shows the hint instead of a wrong result.
function num(el){
  const t=String(el.value||'').replace(/[₱,\s%]/g,'');
  const m=/^(\d+\.?\d*|\.\d+)(k?)$/i.exec(t);if(!m)return NaN;
  const v=parseFloat(m[1])*(m[2]?1000:1);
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
  t.append(tb);const w=el('div',{class:'tw',tabindex:'0',role:'region','aria-label':L('Talahanayan','Table')});w.append(t);d.append(w);return d;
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
if(location.hash==='#ihambing'||location.hash==='#compare')showTab($('tab-cmp'));
if(['#sss','#pagibig','#calamity'].includes(location.hash)){showTab($('tab-gov'));const g={'#pagibig':'pi','#calamity':'sssc'}[location.hash];if(g)document.querySelector('input[name=gov][value='+g+']').checked=true}

// ---------- true cost calculator ----------
const FREQ={day:1,week:7,biweek:14,semi:MONTH/2,month:MONTH};
function mode(){return document.querySelector('input[name=mode]:checked').value}
function syncFields(){
  const m=mode(),once=$('freq').value==='once';
  $('fa').hidden=m!=='a';$('who').hidden=m==='c';$('fb').hidden=m!=='b';$('fc').hidden=m!=='c';$('sched').hidden=m==='c';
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
  const src=$('src').value,ld=$('ldate').value,pen=num($('pen'));
  const sized=p<=CAP_AMT&&days<=CAP_DAYS;
  const inScope=sized&&src==='lc'&&!(ld&&ld<RT.sec.start);
  const v=el('div',{class:'verdict'});
  if(inScope){
    const over=monthly>CAP_EIR+1e-9,nomOver=nomMonthly>CAP_NOM+1e-9,
      totOver=isFinite(principal)&&principal>0&&(total-principal)>principal,
      penOver=isFinite(pen)&&pen/100>RT.sec.penaltyMonthly+1e-9;
    if(over||nomOver||totOver||penOver){
      v.classList.add('bad');
      v.append(el('b',null,L('⚠️ Mukhang lampas sa limit ng SEC','⚠️ This looks above the SEC limits')));
      const ul=el('ul');
      if(over)ul.append(el('li',null,L('Ang tunay na interes (kasama ang fees) ay lampas sa 12% kada buwan.','The true interest rate with fees is above 12% a month.')));
      if(nomOver)ul.append(el('li',null,L('Ang interes mismo ay lampas sa 6% kada buwan.','The interest alone is above 6% a month.')));
      if(totOver)ul.append(el('li',null,L('Ang kabuuang interes at fees ay higit pa sa halaga ng loan.','Total interest and fees are more than the loan amount.')));
      if(penOver)ul.append(el('li',null,L('Ang multa sa late na bayad ay lampas sa 5% kada buwan.','The late penalty is above 5% a month.')));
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
    const why=[];
    if(src!=='lc')why.push(L('Ang limit ng SEC ay para lang sa lending company, financing company at kanilang online lending apps.','The SEC limit covers only lending companies, financing companies and their online lending apps.'));
    if(!sized)why.push(L('Ang limit ay para lang sa loan na ₱10,000 pababa at hanggang 4 na buwan.','The limit covers only loans of ₱10,000 or less, up to 4 months.'));
    if(ld&&ld<RT.sec.start)why.push(L('Ang limit ay para sa loan na ginawa, ni-renew o ni-restructure simula Abril 1, 2026.','The limit applies to loans made, renewed or restructured from April 1, 2026.'));
    v.append(el('b',null,L('Hindi sakop ng SEC limit','Not covered by the SEC limit')),el('p',null,why.join(' ')));
    if(src==='card')v.append(el('p',null,L('Para sa credit card, may sariling limit ang BSP: 3% kada buwan (36% kada taon) sa interes.','Credit cards have their own BSP limit: 3% a month (36% a year) in interest.')));
    v.append(el('p',null,L('Gamitin pa rin ang tunay na interes para ihambing ang mga alok: mas mababa, mas mabuti.','Still use the true rate to compare offers: lower is better.')));
  }
  card.append(v);
  card.append(el('p',{class:'hint'},L('Tantiya lang ito para makapaghambing. Hindi kasama ang multa sa late na bayad. Hindi ito legal na payo.','This is an estimate for comparing offers. Late penalties are not included. It is not legal advice.')));
  out.append(card);
}
document.querySelectorAll('#calc input,#calc select').forEach(e=>e.addEventListener('input',calc));
if(!$('ldate').value)$('ldate').value=new Date().toISOString().slice(0,10);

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
// SSS Salary or Calamity Loan. o: {avg, cont, two, cond, cal}. status: 'no' (too few contributions), 'one' (two-month not yet allowed)
function sssCalc(o){
  const R=o.cal?RT.sss.calamity:RT.sss.salary;
  const msc=Math.min(RT.sss.mscMax,Math.max(RT.sss.mscMin,Math.ceil(o.avg/RT.sss.mscStep)*RT.sss.mscStep));
  let mult=!o.cal&&o.two?2:1,status='';const minC=o.cal?R.minContrib:R.minContrib1;
  if(isFinite(o.cont)){
    if(o.cont<minC)status='no';
    else if(mult===2&&o.cont<R.minContrib2){mult=1;status='one'}
  }
  const rate=o.cond?R.rateCondonation:R.rate,r=rate/12,P=msc*mult,n=R.months;
  const now=new Date(),end=new Date(now.getFullYear(),now.getMonth()+2,0);const days=Math.max(1,Math.round((end-now)/864e5));
  const adv=P*rate*days/365,fee=P*R.fee,recv=P-fee-adv,pay=amort(P,r,n),total=pay*n;
  const m=irrT(recv,Array.from({length:n},(_,k)=>[days/MONTH+k+1,pay]));
  return {R,msc,mult,minC,status,rate,r,P,n,days,adv,fee,recv,pay,total,m};
}
// Pag-IBIG MPL or Calamity Loan. o: {tav, bal, want, n, cal}. Grace-period interest is added to the loan.
function piCalc(o){
  const R=o.cal?RT.pagibig.calamity:RT.pagibig.mpl;
  const max=Math.max(0,o.tav*R.maxShare-(o.bal||0)),P=o.want>0?Math.min(o.want,max):max;
  if(!(P>0))return {R,max,P:0};
  const r=o.cal?R.rateYearly/12:R.rateMonthly,g=R.graceMonths,grace=P*r*g,pay=amort(P+grace,r,o.n),total=pay*o.n;
  const m=irrT(P,Array.from({length:o.n},(_,k)=>[k+g+1,pay]));
  return {R,max,P,r,g,grace,pay,total,n:o.n,recv:P,m};
}
function gov(){
  const which=document.querySelector('input[name=gov]:checked').value;
  const isSSS=which==='sss'||which==='sssc',cal=which==='sssc'||which==='pic';
  $('gs').hidden=!isSSS;$('gp').hidden=isSSS;$('w-stype').hidden=cal;
  const out=$('gres');out.textContent='';
  const card=el('div',{class:'rcard'});
  if(cal){const w=el('div',{class:'verdict info'});w.append(el('b',null,L('Para lang sa lugar na may state of calamity','Only for areas under a state of calamity')),el('p',null,isSSS?L('Dapat nakarehistrong address mo, o ng employer mo, ay nasa lugar na idineklarang state of calamity. Ang SSS ang nag-aanunsyo ng panahon ng pag-apply.','Your registered address, or your employer\'s, must be in an area declared under a state of calamity. SSS announces the filing period.'):L('Dapat nakatira ka sa lugar na may state of calamity, at mag-apply sa loob ng '+RT.pagibig.calamity.filingDays+' araw mula sa deklarasyon.','You must live in an area under a state of calamity and apply within '+RT.pagibig.calamity.filingDays+' days of the declaration.')));card.append(w)}
  if(isSSS){
    const R=cal?RT.sss.calamity:RT.sss.salary;
    const avg=num($('smsc')),cont=num($('scont')),two=!cal&&$('stype').value==='2',cond=$('scond').checked;
    if(!(avg>0)){out.append(el('p',{class:'hint'},L('Ilagay ang average monthly salary credit mo (makikita sa My.SSS). Kung hindi mo alam, ilagay ang buwanang sahod mo.','Enter your average monthly salary credit (see My.SSS). If you do not know it, enter your monthly salary.')));return}
    const s=sssCalc({avg,cont,two,cond,cal});
    const {minC,mult,rate,r,P,n,days,adv,fee,recv,pay,total,m}=s;
    const v=el('div',{class:'verdict'});
    if(s.status==='no'){v.classList.add('bad');v.append(el('b',null,L('Hindi pa kwalipikado','Not eligible yet')),el('p',null,L('Kailangan ng '+minC+' na posted na hulog.','You need '+minC+' posted contributions.')));}
    else if(s.status==='one'){v.classList.add('info');v.append(el('b',null,L('One-month loan lang muna','One-month loan only for now')),el('p',null,L('Kailangan ng '+R.minContrib2+' na posted na hulog para sa two-month loan. One-month loan ang kinuwenta.','A two-month loan needs '+R.minContrib2+' posted contributions. The one-month loan is shown.')));}
    card.append(el('p',{class:'lbl'},L('Hulog kada buwan ('+n+' na buwan)','Monthly payment ('+n+' months)')),el('p',{class:'big1'},peso(pay)));
    card.append(el('p',{class:'sub1'},(cal?'SSS Calamity Loan ':(mult===2?L('Two-month loan na ','Two-month loan of '):L('One-month loan na ','One-month loan of ')))+peso(P)+L(' sa ',' at ')+Math.round(rate*1000)/10+L('% kada taon','% a year')));
    const tb=el('div',{class:'lines'});
    tb.append(line(L('Halaga ng loan','Loan amount'),peso(P)),line(L('Service fee','Service fee')+' ('+R.fee*100+'%)','− '+peso(fee)),
      line(L('Advance na interes (tantiya, ','Advance interest (estimate, ')+days+L(' araw)',' days)'),'− '+peso(adv)),
      line(L('Perang matatanggap','Cash you receive'),peso(recv),true),line(L('Kabuuang babayaran','Total you pay back'),peso(total)),
      line(L('Tunay na interes, kasama ang fees','True interest with fees'),L('mga ','about ')+pct(m)+L(' kada buwan',' a month')));
    card.append(tb);if(v.childNodes.length)card.append(v);card.append(schedule(P,r,n,pay));
    card.append(el('p',{class:'hint'},cal?L('Batay sa SSS Circular 2025-006. One-month na halaga lang ang Calamity Loan, hanggang ₱'+RT.sss.mscMax.toLocaleString('en-PH')+'. Ibinabawas din ang balanse ng dating calamity loan. Nasa Disclosure Statement ng SSS ang eksaktong halaga.','Based on SSS Circular 2025-006. A Calamity Loan is one month\'s salary credit, up to ₱'+RT.sss.mscMax.toLocaleString('en-PH')+'. Any earlier calamity loan balance is deducted too. The SSS Disclosure Statement has the exact figures.'):L('Batay sa SSS Circular 2025-004. Ang bibilanging MSC ay hanggang ₱20,000 kaya hanggang ₱20,000 ang one-month loan at ₱40,000 ang two-month loan. Kailangan din ng 6 na hulog sa huling 12 buwan. Nasa Disclosure Statement ng SSS ang eksaktong halaga.','Based on SSS Circular 2025-004. The salary credit counted is at most ₱20,000, so a one-month loan is up to ₱20,000 and a two-month loan up to ₱40,000. You also need 6 contributions in the last 12 months. The SSS Disclosure Statement has the exact figures.')));
  }else{
    const R=cal?RT.pagibig.calamity:RT.pagibig.mpl;
    const tav=num($('ptav')),bal=num($('pbal'))||0,want=num($('pwant')),n=parseInt($('pterm').value,10);
    if(!(tav>0)){out.append(el('p',{class:'hint'},L('Ilagay ang Total Accumulated Value (TAV) mo. Makikita ito sa Virtual Pag-IBIG.','Enter your Total Accumulated Value (TAV). You can see it in Virtual Pag-IBIG.')));return}
    const q=piCalc({tav,bal,want,n,cal});
    const {max,P}=q;
    if(!(P>0)){card.append(el('p',{class:'big1'},'₱0.00'),el('p',null,L('Wala pang mahihiram dahil sa natitirang balanse ng ibang short-term loan.','Nothing to borrow yet because of the balance on your other short-term loan.')));out.append(card);return}
    const {r,g,grace,pay,total,m}=q;
    const rateTxt=cal?(R.rateYearly*100).toFixed(2)+L('% kada taon','% a year'):(R.rateMonthly*100).toFixed(4)+L('% kada buwan','% a month');
    card.append(el('p',{class:'lbl'},L('Hulog kada buwan (tantiya)','Monthly payment (estimate)')),el('p',{class:'big1'},peso(pay)));
    card.append(el('p',{class:'sub1'},(cal?'Pag-IBIG Calamity Loan · ':'')+n+L(' buwan, ',' months at ')+rateTxt+'. '+L('Unang bayad sa ika-'+(g+1)+' na buwan.','First payment in month '+(g+1)+'.')));
    const tb=el('div',{class:'lines'});
    tb.append(line(L('Pinakamalaking puwedeng hiramin (90% ng TAV)','Most you can borrow (90% of TAV)'),peso(max)));
    if(bal>0)tb.append(line(L('Ibinawas na balanse ng ibang loan','Other loan balance deducted'),'− '+peso(bal)));
    tb.append(line(L('Halaga ng loan','Loan amount'),peso(P),true),line(L('Interes sa '+g+' buwang grace period','Interest during the '+g+'-month grace period'),peso(grace)),
      line(L('Kabuuang babayaran','Total you pay back'),peso(total)),line(L('Kabuuang interes','Total interest'),peso(total-P)),
      line(L('Tunay na interes','True interest'),L('mga ','about ')+pct(m)+L(' kada buwan (',' a month (')+pct(m*12)+L(' kada taon)',' a year)')));
    card.append(tb,schedule(P+grace,r,n,pay,g));
    card.append(el('p',{class:'hint'},L('Tantiya ito sa diminishing balance, na may interes sa grace period na idinadagdag sa loan. Maaaring may kaunting diperensya sa eksaktong kuwenta ng Pag-IBIG, at puwede nilang babaan ang loan para hindi bumaba nang sobra ang take-home pay mo.','An estimate on a diminishing balance, with grace-period interest added to the loan. Pag-IBIG\'s exact figures may differ slightly, and they may lower the loan so your take-home pay does not drop too far.')));
  }
  out.append(card);
}
document.querySelectorAll('#govp input,#govp select').forEach(e=>e.addEventListener('input',gov));
const ck=$('ratesChecked');if(ck)ck.textContent=RT.checked;

// ---------- compare: which loan is cheapest ----------
function compare(){
  const once=$('xfreq').value==='once';$('w-xdays').hidden=!once;$('w-xn').hidden=once;
  const out=$('xres');out.textContent='';
  const need=num($('xneed'));
  if(!(need>0)){out.append(el('p',{class:'hint'},L('Ilagay ang halagang kailangan mo, saka ang alam mo tungkol sa SSS, Pag-IBIG o isang alok.','Enter the amount you need, then what you know about your SSS, Pag-IBIG or an offer.')));return}
  const cal=$('xcal').checked,ok=[],no=[],miss=[];
  // one loan option: name, cash received, payment, count, months covered, true monthly rate
  const add=(o)=>{o.cost=o.total-o.recv;ok.push(o)};
  const avg=num($('xmsc')),cont=num($('xcont')),cond=$('xcond').checked;
  if(avg>0){
    const one=sssCalc({avg,cont,two:false,cond,cal:false}),two=sssCalc({avg,cont,two:true,cond,cal:false});
    if(one.status==='no')no.push(['SSS Salary Loan',L('Kailangan ng '+one.minC+' na posted na hulog.','Needs '+one.minC+' posted contributions.')]);
    else{
      const s=(one.P>=need||two.mult===1)?one:two;
      add({name:'SSS Salary Loan',sub:s.mult===2?'Two-month loan':'One-month loan',P:s.P,recv:s.recv,pay:s.pay,n:s.n,total:s.total,m:s.m,unit:L('buwan','months'),
        note:two.status==='one'?L('Two-month loan kapag may '+two.R.minContrib2+' na hulog na.','Two-month loan once you have '+two.R.minContrib2+' contributions.'):''});
    }
    if(cal){
      const c=sssCalc({avg,cont,two:false,cond,cal:true});
      if(c.status==='no')no.push(['SSS Calamity Loan',L('Kailangan ng '+c.minC+' na posted na hulog.','Needs '+c.minC+' posted contributions.')]);
      else add({name:'SSS Calamity Loan',P:c.P,recv:c.recv,pay:c.pay,n:c.n,total:c.total,m:c.m,unit:L('buwan','months')});
    }
  }else miss.push('SSS');
  const tav=num($('xtav')),pmo=num($('xpmo')),pbal=num($('xpbal'))||0,pn=parseInt($('xpterm').value,10);
  if(tav>0){
    const minS=RT.pagibig.mpl.minSavings;
    const kinds=[['Pag-IBIG Multi-Purpose Loan',false]];if(cal)kinds.push(['Pag-IBIG Calamity Loan',true]);
    for(const [nm,c] of kinds){
      if(isFinite(pmo)&&pmo<minS){no.push([nm,L('Kailangan ng '+minS+' buwang hulog sa Pag-IBIG.','Needs '+minS+' monthly Pag-IBIG savings.')]);continue}
      const q=piCalc({tav,bal:pbal,want:need,n:pn,cal:c});
      if(!(q.P>0)){no.push([nm,L('Wala pang mahihiram dahil sa balanse ng ibang short-term loan.','Nothing to borrow yet because of your other short-term loan balance.')]);continue}
      add({name:nm,P:q.P,recv:q.P,pay:q.pay,n:q.n,total:q.total,m:q.m,unit:L('buwan','months'),
        note:L('Unang bayad sa ika-'+(q.g+1)+' na buwan.','First payment in month '+(q.g+1)+'.')});
    }
  }else miss.push('Pag-IBIG');
  const xr=num($('xrecv')),xp=num($('xpay')),xn=once?1:Math.round(num($('xn'))),per=once?num($('xdays')):FREQ[$('xfreq').value];
  if(xr>0&&xp>0&&xn>=1&&xn<=500&&per>0){
    const total=xp*xn,nm=($('xname').value||'').trim().slice(0,40)||L('Ang alok mo','Your offer');
    const m=total>xr?irr(xr,xp,xn)*MONTH/per:0;
    add({name:nm,P:xr,recv:xr,pay:xp,n:xn,total,m,offer:true,days:xn*per});
  }
  if(!ok.length&&!no.length){out.append(el('p',{class:'hint'},L('Ilagay ang salary credit mo sa SSS, ang ipon mo sa Pag-IBIG, o ang detalye ng isang alok para maihambing.','Enter your SSS salary credit, your Pag-IBIG savings, or the details of an offer to compare.')));return}
  ok.sort((a,b)=>a.m-b.m||a.cost-b.cost);
  const card=el('div',{class:'rcard'});
  if(ok.length){
    const best=ok[0];
    const many=ok.length>1;
    card.append(el('p',{class:'lbl'},many?L('Pinakamura para sa iyo','Cheapest for you'):L('Ang puwede mong hiraman','Where you can borrow')),el('p',{class:'big1'},best.name),
      el('p',{class:'sub1'},L('Tunay na interes, kasama ang fees: mga ','True interest with fees: about ')+pct(best.m)+L(' kada buwan',' a month')));
    // bars: each option's true monthly rate against the SEC cap
    const scale=Math.max(CAP_EIR,...ok.map(o=>o.m))*1.08,bars=el('div',{class:'bars','aria-hidden':'true'});
    ok.concat([{name:L('Limit ng SEC sa maliit na online loan','SEC limit, small online loans'),m:CAP_EIR,cap:true}]).forEach(o=>{
      const b=el('div',{class:'bar'});b.append(el('span',null,o.name));
      const t=el('i',{class:o.cap?'cap':o.m>CAP_EIR?'bad':'you'});t.style.width=Math.max(2,o.m/scale*100)+'%';
      const w=el('div',{class:'track'});w.append(t);b.append(w,el('b',null,pct(o.m)));bars.append(b);
    });
    card.append(bars);
    const ol=el('ol',{class:'rank'});
    ok.forEach((o,i)=>{
      const li=el('li',{class:'opt'}),h=el('h3');
      h.append(document.createTextNode((i+1)+'. '+o.name));if(i===0&&many)h.append(el('span',{class:'tag'},L('Pinakamura','Cheapest')));
      li.append(h,el('p',{class:'rate'},L('mga ','about ')+pct(o.m)+L(' kada buwan',' a month')+' · '+pct(o.m*12)+L(' kada taon',' a year')));
      const tb=el('div',{class:'lines'});
      if(o.sub)tb.append(line(L('Uri','Type'),o.sub));
      tb.append(line(L('Perang matatanggap','Cash you receive'),peso(o.recv)),
        line(L('Hulog','Each payment'),peso(o.pay)+' × '+o.n+(o.offer?'':' '+o.unit)),
        line(L('Gastos ng utang (interes at fees)','Cost of the loan (interest and fees)'),peso(Math.max(0,o.cost)),true));
      li.append(tb);
      if(o.recv<need-0.5)li.append(el('p',{class:'warn'},L('Kulang ng ','Short by ')+peso(need-o.recv)+L(' sa kailangan mo.',' of what you need.')));
      if(o.offer&&o.P<=CAP_AMT&&o.days<=CAP_DAYS&&o.m>CAP_EIR+1e-9)li.append(el('p',{class:'warn'},L('⚠️ Mukhang lampas sa limit ng SEC na 12% kada buwan (kasama fees) kung lending o financing company ito.','⚠️ This looks above the SEC limit of 12% a month with fees, if it is a lending or financing company.')));
      if(o.note)li.append(el('p',{class:'hint'},o.note));
      ol.append(li);
    });
    card.append(ol);
  }
  if(no.length){
    const v=el('div',{class:'verdict info'});v.append(el('b',null,L('Hindi pa puwede','Not available yet')));
    const ul=el('ul');no.forEach(([k,t])=>{const li=el('li');li.append(el('b',null,k+': '),document.createTextNode(t));ul.append(li)});v.append(ul);card.append(v);
  }
  if(miss.length)card.append(el('p',{class:'hint'},L('Para maisama ang ','To include ')+miss.join(L(' at ',' and '))+L(', ilagay ang detalye sa itaas.',', fill in its details above.')));
  if(need<=CAP_AMT)card.append(el('p',{class:'hint'},L('Sa online lending app, ang pinakamataas na legal na singil para sa ₱10,000 pababa at hanggang 4 na buwan ay 12% kada buwan kasama ang fees, o ₱120 sa bawat ₱1,000 kada buwan.','From an online lending app, the most a loan of ₱10,000 or less, up to 4 months, may legally cost is 12% a month with fees, or ₱120 for every ₱1,000 a month.')));
  card.append(el('p',{class:'hint'},L('Inihahambing ang tunay na interes kada buwan dahil magkakaiba ang haba ng bawat loan. Mas mahaba ang hulugan, mas malaki ang kabuuang interes kahit mababa ang rate. Tantiya lang ito; ang SSS, Pag-IBIG o lender ang may eksaktong halaga.','The true monthly rate is compared because each loan runs for a different length of time. A longer loan adds up to more interest even at a low rate. These are estimates; SSS, Pag-IBIG or the lender has the exact figures.')));
  out.append(card);
}
document.querySelectorAll('#cmp input,#cmp select').forEach(e=>e.addEventListener('input',compare));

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

// read-only hook for the browser tests (tests/test_hiram.py)
window.HIRAM={irr,irrT,amort,sssCalc,piCalc,simulate,MONTH};

// Home screen install and offline use (/hiram/sw.js, its own scope and cache). Registers only on the live https site,
// so local test runs stay uncached. The install button shows only when the browser offers an install.
(function(){
  if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('/hiram/sw.js',{scope:'/hiram/'}).catch(()=>{});
  let ev=null;
  function show(){let p=document.getElementById('instp');
    if(!ev){if(p)p.remove();return}
    if(p)return;const t=document.querySelector('section.tool');if(!t)return;
    p=document.createElement('p');p.id='instp';p.style.cssText='text-align:center;margin:18px 16px 0';
    p.innerHTML='<button type="button" class="btn" id="inst" style="border:0;font:inherit;font-weight:600;cursor:pointer"><span data-ab="tl">📲 I-install sa home screen</span><span data-ab="en">📲 Install on the home screen</span></button>'
      +'<br><small style="color:var(--soft)"><span data-ab="tl">Gumagana kahit walang internet.</span><span data-ab="en">Works even without internet.</span></small>';
    t.after(p);
    p.querySelector('#inst').addEventListener('click',()=>{const e=ev;if(!e)return;e.prompt();(e.userChoice||Promise.resolve()).then(()=>{ev=null;show()}).catch(()=>{})});}
  window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();ev=e;show()});
  window.addEventListener('appinstalled',()=>{ev=null;show()});
})();
