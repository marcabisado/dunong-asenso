// Sahod: take-home pay, 13th month pay, SSS/PhilHealth/Pag-IBIG contributions and MP2. Made by Dunong (https://dunong.org).
// Everything runs in the browser. Nothing is sent or saved.
'use strict';
const $=id=>document.getElementById(id);
const LK='asenso-lang';
const R=window.SAHOD_RATES;
let lang=document.documentElement.dataset.l==='en'?'en':'tl';
const L=(tl,en)=>lang==='en'?en:tl;

// Reads an amount: allows ₱, commas, spaces and a trailing k (20k = 20,000). Anything else, or a negative, is not a number.
function num(el){const t=String(el.value||'').replace(/[₱,\s]/g,'');const m=/^(\d+\.?\d*|\.\d+)(k?)$/i.exec(t);if(!m)return NaN;const v=parseFloat(m[1])*(m[2]?1000:1);return isFinite(v)?v:NaN}
function peso(x){return '₱'+(Math.round(x*100)/100).toLocaleString('en-PH',{minimumFractionDigits:2,maximumFractionDigits:2})}
function el(tag,attrs,text){const e=document.createElement(tag);if(attrs)for(const k in attrs){if(k==='class')e.className=attrs[k];else e.setAttribute(k,attrs[k])}if(text!=null)e.textContent=text;return e}
function line(k,v,cls){const r=el('div',{class:'row'+(cls?' '+cls:'')});r.append(el('span',null,k),el('b',null,v));return r}
function hint(t){return el('p',{class:'hint'},t)}
// Sahod is for the employee; Kasama (/kasama/) is its partner app for the employer. Both read the same rates.js.
function toKasama(pay){
  const p=hint(L('Ikaw ba ang nagpapasahod, o may kasambahay ka? Gamitin ang ','Do you pay wages, or have a kasambahay? Use '));
  p.append(el('a',{href:'/kasama/'},'Kasama'),L(': payslip, hulog ng employer at due dates, gamit ang parehong rates.',': payslips, the employer share and due dates, using the same rates.'));
  const k=R.kasambahay;
  if(k&&pay>0&&pay<k.employerPaysAllBelow){const w=el('p',{class:'warnp'},L('Kasambahay ka ba? Kapag mas mababa sa '+peso(k.employerPaysAllBelow)+' ang buwanang sahod ng kasambahay, employer ang sasagot ng buong contribution at walang kaltas sa iyo. Makikita ang tamang hatian sa ','Are you a kasambahay? When the monthly wage of a kasambahay is below '+peso(k.employerPaysAllBelow)+', the employer pays every contribution and nothing is deducted from you. The right split is shown in '));w.append(el('a',{href:'/kasama/'},'Kasama'),'.');return [w,p]}
  return [p];
}

// ---------- rules ----------
function sssFor(comp){
  const s=R.sss;
  const msc=Math.min(s.mscMax,Math.max(s.mscMin,s.mscStep*Math.floor((comp+s.mscStep/2)/s.mscStep)));
  const reg=Math.min(msc,s.regularMax),mpf=msc-reg;
  const ec=msc>=s.ecHighFrom?s.ecHigh:s.ecLow;
  return {msc,reg,mpf,ee:msc*s.eeRate,eeReg:reg*s.eeRate,eeMpf:mpf*s.eeRate,er:msc*s.erRate,ec};
}
function phFor(basic){const p=R.philhealth;const base=Math.min(p.ceiling,Math.max(p.floor,basic));const total=base*p.rate;return {base,total,ee:total*p.eeShare,er:total-total*p.eeShare}}
function piFor(pay){const p=R.pagibig;const base=Math.min(p.mfs,pay);return {base,ee:base*(pay<=p.lowLimit?p.eeLowRate:p.eeRate),er:base*p.erRate}}
function taxFrom(table,x){let row=table[0];for(const t of table)if(x>t[0])row=t;return row[1]+(x-row[0])*row[2]}
function bracketRate(table,x){let r=0;for(const t of table)if(x>t[0])r=t[2];return r}

// ---------- language ----------
function applyLang(){
  document.documentElement.dataset.l=lang;document.documentElement.lang=lang==='tl'?'fil':'en';
  document.querySelectorAll('.lgb').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.l===lang)));
  document.querySelectorAll('option[data-tl]').forEach(o=>{o.textContent=lang==='en'?o.dataset.en:o.dataset.tl});
  all();
}
document.querySelectorAll('.lgb').forEach(b=>b.addEventListener('click',()=>{lang=b.dataset.l;try{localStorage.setItem(LK,lang)}catch(e){}applyLang()}));

// ---------- tabs ----------
const tabs=[...document.querySelectorAll('[role=tab]')];
function showTab(t){tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',String(on));x.tabIndex=on?0:-1;$(x.getAttribute('aria-controls')).hidden=!on})}
tabs.forEach((t,i)=>{t.addEventListener('click',()=>showTab(t));t.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();const n=tabs[(i+(e.key==='ArrowRight'?1:tabs.length-1))%tabs.length];showTab(n);n.focus()}})});
const HASH={'#13th-month':'tab-13','#kontribusyon':'tab-con','#contributions':'tab-con','#mp2':'tab-mp2'};
if(HASH[location.hash])showTab($(HASH[location.hash]));
window.addEventListener('hashchange',()=>{if(HASH[location.hash])showTab($(HASH[location.hash]))});

// ---------- 13th month season: Nov 1 to Dec 24 each year, open the 13th month tab first and show the deadline ----------
(function(){
  const now=new Date(),y=now.getFullYear(),today=new Date(y,now.getMonth(),now.getDate());
  const start=new Date(y,10,1),dl=new Date(y,11,24);
  if(today<start||today>dl)return;
  const left=Math.round((dl-today)/864e5);
  document.querySelectorAll('#s13 .s13d').forEach(e=>{const en=!!e.closest('[data-ab=en]');
    e.textContent=left===0?(en?' (today)':' (ngayon na)'):' ('+left+(en?(left===1?' day left)':' days left)'):' araw na lang)')});
  $('s13').hidden=false;
  if(!HASH[location.hash])showTab($('tab-13'));
})();

// ---------- take-home pay ----------
function net(){
  const out=$('nres');out.textContent='';
  const basic=num($('nbasic')),tAllow=num($('ntax'))||0,nAllow=num($('nnon'))||0,semi=$('nfreq').value==='semi',mwe=$('nmwe').checked;
  if(!(basic>0)){out.append(hint(L('Ilagay ang buwanang basic salary mo.','Enter your monthly basic salary.')));return}
  if(basic<2000){out.append(el('p',{class:'warnp'},L('Mukhang arawang sahod ito, hindi buwanan. Ilagay ang sahod mo sa isang buwan. Kung 6 na araw kada linggo ang pasok mo: ','This looks like a daily wage, not a monthly salary. Enter your pay for a whole month. If you work 6 days a week: ')+peso(basic)+' × 313 ÷ 12 = '+peso(basic*313/12)+'. '));const g=el('a',{href:lang==='en'?'/guides/en/daily-rate-to-monthly-salary/':'/guides/arawang-sahod-sa-buwanang-sahod/'},L('Paano kuwentahin','How to work it out'));out.lastChild.append(g);return}
  const sss=sssFor(basic+tAllow),ph=phFor(basic),pi=piFor(basic);
  const contrib=sss.ee+ph.ee+pi.ee;
  const taxable=Math.max(0,basic+tAllow-contrib);
  const tax=mwe?0:taxFrom(R.taxMonthly,taxable);
  const gross=basic+tAllow+nAllow,take=gross-contrib-tax;
  const card=el('div',{class:'rcard'});
  card.append(el('p',{class:'lbl'},L('Matatanggap mo kada buwan','Your take-home pay per month')),el('p',{class:'big1'},peso(take)));
  if(semi)card.append(el('p',{class:'sub1'},L('Mga ','About ')+peso(take/2)+L(' kada kinsenas (a-15 at a-30)',' each payday (15th and 30th)')));
  const tb=el('div',{class:'lines'});
  tb.append(line(L('Basic salary','Basic salary'),peso(basic)));
  if(tAllow)tb.append(line(L('Iba pang taxable na kita (OT, allowance)','Other taxable pay (overtime, allowances)'),peso(tAllow)));
  if(nAllow)tb.append(line(L('Non-taxable na allowance','Non-taxable allowances'),peso(nAllow)));
  tb.append(line('SSS'+(sss.eeMpf>0?L(' (kasama ang MPF)',' (including MPF)'):''),'− '+peso(sss.ee)),line('PhilHealth','− '+peso(ph.ee)),line('Pag-IBIG','− '+peso(pi.ee)),
    line(L('Withholding tax','Withholding tax')+(mwe?L(' (minimum wage, exempt)',' (minimum wage, exempt)'):''),'− '+peso(tax)),
    line(L('Kabuuang kaltas','Total deductions'),peso(contrib+tax)),line(L('Take-home pay','Take-home pay'),peso(take),'big'));
  card.append(tb);
  const d=el('details',{class:'more'});d.append(el('summary',null,L('Paano ito kinuwenta','How this was worked out')));
  const ul=el('ul');
  ul.append(el('li',null,L('Taxable na kita = basic + taxable na kita − SSS, PhilHealth at Pag-IBIG = ','Taxable pay = basic + taxable pay − SSS, PhilHealth and Pag-IBIG = ')+peso(taxable)),
    el('li',null,L('Tax: BIR monthly withholding table (TRAIN Law). Walang tax hanggang ₱20,833 kada buwan.','Tax: BIR monthly withholding table (TRAIN Law). No tax up to ₱20,833 a month.')),
    el('li',null,L('SSS: 5% ng Monthly Salary Credit na ','SSS: 5% of the Monthly Salary Credit of ')+peso(sss.msc)+'.'),
    el('li',null,L('PhilHealth: 2.5% ng basic salary (₱10,000 hanggang ₱100,000).','PhilHealth: 2.5% of basic salary (₱10,000 to ₱100,000).')),
    el('li',null,L('Pag-IBIG: 2% ng sahod, hanggang ₱200.','Pag-IBIG: 2% of pay, up to ₱200.')));
  d.append(ul);card.append(d);
  card.append(hint(L('Tantiya ito. Puwedeng iba nang kaunti ang payslip mo dahil sa absences, overtime o paraan ng employer mo sa paghati ng kaltas.','This is an estimate. Your payslip may differ a little because of absences, overtime, or how your employer splits deductions.')));
  toKasama(basic).forEach(x=>card.append(x));
  out.append(card);
}

// ---------- 13th month pay ----------
function thirteenth(){
  const out=$('tres');out.textContent='';
  const basic=num($('tbasic')),months=Math.min(12,Math.max(0,num($('tmonths')))),unpaid=num($('tunpaid'))||0,total=num($('ttotal')),other=num($('tother'))||0;
  let earned;
  if(total>0)earned=total;else if(basic>0&&months>0)earned=basic*months-unpaid;
  if(!(earned>0)){out.append(hint(L('Ilagay ang buwanang basic salary at ilang buwan ka nagtrabaho ngayong taon.','Enter your monthly basic salary and how many months you worked this year.')));return}
  const pay=earned/12,free=Math.max(0,R.thirteenth.taxFreeCap-other),taxablePart=Math.max(0,pay-free);
  const card=el('div',{class:'rcard'});
  card.append(el('p',{class:'lbl'},L('13th month pay mo','Your 13th month pay')),el('p',{class:'big1'},peso(pay)));
  const dl=R.thirteenth.deadline.slice();dl[0]=Math.max(dl[0],new Date().getFullYear());const MTL=['Enero','Pebrero','Marso','Abril','Mayo','Hunyo','Hulyo','Agosto','Setyembre','Oktubre','Nobyembre','Disyembre'],MEN=['January','February','March','April','May','June','July','August','September','October','November','December'];
  card.append(el('p',{class:'sub1'},L('Dapat matanggap hanggang '+MTL[dl[1]-1]+' '+dl[2]+', '+dl[0],'Due by '+MEN[dl[1]-1]+' '+dl[2]+', '+dl[0])));
  const tb=el('div',{class:'lines'});
  tb.append(line(L('Kabuuang basic salary ngayong taon','Total basic salary this year'),peso(earned)),line(L('÷ 12','÷ 12'),peso(pay),'big'),
    line(L('Walang tax (hanggang ₱90,000 kasama ang ibang bonus)','Tax-free (up to ₱90,000 with other bonuses)'),peso(Math.min(pay,free))));
  if(taxablePart>0){
    // Taxable pay for the year after SSS, PhilHealth and Pag-IBIG; the taxable part of the bonus is taxed on top of it.
    const mo=total>0?earned/12:basic,n=total>0?12:months,c=sssFor(mo).ee+phFor(mo).ee+piFor(mo).ee;
    const annual=Math.max(0,(mo-c)*n-(total>0?0:unpaid));
    const tax=taxFrom(R.taxAnnual,annual+taxablePart)-taxFrom(R.taxAnnual,annual);
    const rate=bracketRate(R.taxAnnual,annual+taxablePart);
    tb.append(line(L('May tax na bahagi','Taxable part'),peso(taxablePart)),line(L('Tantiyang tax dito','Estimated tax on it')+(tax>0?' ('+Math.round(rate*100)+'%)':''),peso(tax)));
  }else tb.append(line(L('Tax sa 13th month pay mo','Tax on your 13th month pay'),'₱0.00'));
  card.append(tb);
  if(months<12&&!(total>0))card.append(hint(L('Prorated ito dahil '+months+' buwan ka lang nagtrabaho ngayong taon. May karapatan din sa prorated na 13th month pay ang nag-resign o tinanggal sa trabaho.','This is prorated because you worked '+months+' months this year. Employees who resigned or were let go also get a prorated 13th month pay.')));
  card.append(hint(L('Para sa rank-and-file na empleyado sa pribadong kumpanya na nagtrabaho ng hindi bababa sa isang buwan. Basic salary lang ang binibilang: hindi kasama ang overtime, holiday pay, night differential at karamihan ng allowance.','For rank-and-file private-sector employees who worked at least one month. Only basic salary counts: overtime, holiday pay, night differential and most allowances are not included.')));
  out.append(card);
}

// ---------- contributions ----------
function contrib(){
  const out=$('cres');out.textContent='';
  const pay=num($('cpay'));
  if(!(pay>0)){out.append(hint(L('Ilagay ang buwanang sahod mo.','Enter your monthly salary.')));return}
  const s=sssFor(pay),ph=phFor(pay),pi=piFor(pay);
  const card=el('div',{class:'rcard'});
  const ee=s.ee+ph.ee+pi.ee,er=s.er+s.ec+ph.er+pi.er;
  card.append(el('p',{class:'lbl'},L('Kaltas sa sahod mo kada buwan','Taken from your pay each month')),el('p',{class:'big1'},peso(ee)));
  card.append(el('p',{class:'sub1'},L('Dagdag na hulog ng employer: ','Your employer adds: ')+peso(er)));
  const w=el('div',{class:'tw',tabindex:'0',role:'region','aria-label':L('Talahanayan','Table')}),t=el('table',{class:'t'});
  const head=el('tr');['',L('Ikaw','You'),'Employer',L('Kabuuan','Total')].forEach(h=>head.append(el('th',null,h)));
  const th=el('thead');th.append(head);t.append(th);
  const tb=el('tbody');
  const row=(k,a,b)=>{const r=el('tr');[k,peso(a),peso(b),peso(a+b)].forEach(v=>r.append(el('td',null,v)));tb.append(r)};
  row('SSS (Regular SS)',s.eeReg,s.reg*R.sss.erRate);
  if(s.mpf>0)row('SSS (MPF)',s.eeMpf,s.mpf*R.sss.erRate);
  row('SSS EC',0,s.ec);row('PhilHealth',ph.ee,ph.er);row('Pag-IBIG',pi.ee,pi.er);
  const tot=el('tr',{class:'tot'});[L('Kabuuan','Total'),peso(ee),peso(er),peso(ee+er)].forEach(v=>tot.append(el('td',null,v)));tb.append(tot);
  t.append(tb);w.append(t);card.append(w);
  const lines=el('div',{class:'lines'});
  lines.append(line(L('SSS Monthly Salary Credit','SSS Monthly Salary Credit'),peso(s.msc)),line(L('PhilHealth: batayang sahod','PhilHealth: salary base'),peso(ph.base)),line(L('Pag-IBIG: fund salary','Pag-IBIG: fund salary'),peso(pi.base)),
    line(L('Kaltas mo sa isang taon','Your share in a year'),peso(ee*12)));
  card.append(lines);
  card.append(hint(L('Para sa empleyado. Ang self-employed, voluntary at OFW ay may ibang patakaran sa paghulog.','For employees. Self-employed, voluntary and OFW members follow different rules.')));
  toKasama(pay).forEach(x=>card.append(x));
  out.append(card);
}

// ---------- MP2 ----------
function mp2(){
  const out=$('mres');out.textContent='';
  const m=Math.max(0,num($('mmonth'))||0),once=Math.max(0,num($('monce'))||0),rate=(num($('mrate'))||0)/100,comp=$('mpay').value==='comp',Y=R.mp2.years;
  if(!(m>0||once>0)){out.append(hint(L('Ilagay kung magkano ang ihuhulog mo kada buwan, o isang bagsakan.','Enter how much you will save each month, or a one-time amount.')));return}
  if(rate>0.2){out.append(el('p',{class:'warnp'},L('Mukhang mali ang dibidendo: '+(rate*100).toLocaleString('en-PH',{maximumFractionDigits:2})+'% kada taon. Nasa 5% hanggang 8% ito nitong mga nakaraang taon. Ang huling dineklara ay '+(R.mp2.rate*100).toFixed(2)+'%.','That dividend looks wrong: '+(rate*100).toLocaleString('en-PH',{maximumFractionDigits:2})+'% a year. It has been between 5% and 8% in recent years. The latest declared is '+(R.mp2.rate*100).toFixed(2)+'%.')));return}
  const warn=[];
  if(m>0&&m<R.mp2.min)warn.push(L('Ang pinakamababang hulog sa MP2 ay ₱500 bawat bayad.','The MP2 minimum is ₱500 per payment.'));
  if(once>0&&once<R.mp2.min)warn.push(L('Ang pinakamababang hulog sa MP2 ay ₱500 bawat bayad.','The MP2 minimum is ₱500 per payment.'));
  let bal=0,paidOut=0,saved=0;const rows=[];
  for(let y=1;y<=Y;y++){
    let d=bal*rate;
    if(y===1&&once>0){d+=once*rate;bal+=once;saved+=once}
    for(let mo=0;mo<12;mo++){d+=m*rate*(12-mo)/12}
    bal+=12*m;saved+=12*m;
    if(comp)bal+=d;else paidOut+=d;
    rows.push([y,saved,d,bal]);
  }
  const div=comp?bal-saved:paidOut;
  const card=el('div',{class:'rcard'});
  card.append(el('p',{class:'lbl'},L('Pagkatapos ng 5 taon','After 5 years')),el('p',{class:'big1'},peso(saved+div)));
  card.append(el('p',{class:'sub1'},L('Sa ','At ')+(rate*100).toFixed(2)+L('% kada taon, '+(comp?'compounded':'taunang payout'),'% a year, '+(comp?'compounded':'paid out yearly'))));
  const tb=el('div',{class:'lines'});
  tb.append(line(L('Kabuuang naipon mo','Total you saved'),peso(saved)),line(L('Kabuuang dibidendo (walang tax)','Total dividends (tax-free)'),peso(div),'big'));
  card.append(tb);
  const w=el('div',{class:'tw',tabindex:'0',role:'region','aria-label':L('Talahanayan','Table')}),t=el('table',{class:'t'});const h=el('tr');
  [L('Taon','Year'),L('Naipon','Saved'),L('Dibidendo','Dividend'),comp?L('Balanse','Balance'):L('Balanse (walang dibidendo)','Balance (dividends paid out)')].forEach(x=>h.append(el('th',null,x)));
  const th=el('thead');th.append(h);t.append(th);const tbody=el('tbody');
  rows.forEach(([y,s,d,b])=>{const r=el('tr');[String(y),peso(s),peso(d),peso(b)].forEach(v=>r.append(el('td',null,v)));tbody.append(r)});
  t.append(tbody);w.append(t);card.append(w);
  warn.forEach(x=>card.append(el('p',{class:'warnp'},x)));
  card.append(hint(L('Tantiya ito. Taon-taon idinedeklara ng Pag-IBIG ang dibidendo at hindi ito garantisado. Ang '+(R.mp2.rate*100).toFixed(2)+'% ay ang dibidendo para sa '+R.mp2.rateYear+'. Ipinapalagay dito na nagsisimula ang hulog sa Enero at isinasama ang dibidendo kada taon.','This is an estimate. Pag-IBIG declares the dividend every year and it is not guaranteed. '+(R.mp2.rate*100).toFixed(2)+'% is the dividend for '+R.mp2.rateYear+'. It assumes saving starts in January, with dividends credited yearly.')));
  out.append(card);
}

function all(){net();thirteenth();contrib();mp2()}
document.querySelectorAll('#netp input,#netp select').forEach(e=>e.addEventListener('input',net));
document.querySelectorAll('#thp input').forEach(e=>e.addEventListener('input',thirteenth));
document.querySelectorAll('#conp input').forEach(e=>e.addEventListener('input',contrib));
document.querySelectorAll('#mp2p input,#mp2p select').forEach(e=>e.addEventListener('input',mp2));
$('mrate').value=(R.mp2.rate*100).toFixed(2);
document.querySelectorAll('.ratesChecked').forEach(e=>e.textContent=R.checked);
applyLang();

// Home screen install and offline use (/sahod/sw.js, its own scope and cache). Registers only on the live https site,
// so local test runs stay uncached. The install button shows only when the browser offers an install.
(function(){
  if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('/sahod/sw.js',{scope:'/sahod/'}).catch(()=>{});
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
