/* Kasama: payroll para sa nagpapasahod ng kasambahay o ng maliit na negosyo. Made by Dunong (https://dunong.org).
   Partner ng Sahod (/sahod/, para sa empleyado). Lahat ng rate ay galing sa /sahod/rates.js. Naka-save ang records sa browser lang. */
'use strict';
/* ============ WIKA: Tagalog o English (parehong setting ng ibang Dunong Asenso apps) ============ */
let LANG = 'tl'; try { if (typeof localStorage !== 'undefined' && localStorage.getItem('asenso-lang') === 'en') LANG = 'en'; } catch (e) {}
const tx = (tl, en) => LANG === 'en' ? en : tl;
/* ============ RATES ============
   Walang rate na nakasulat dito. Lahat ay galing sa /sahod/rates.js, ang parehong file na gamit ng Sahod (para sa empleyado).
   Kapag may bagong circular o wage order, doon lang mag-update at sabay na magbabago ang Sahod at Kasama. Tingnan ang RATES.md. */
const SR = (typeof window !== 'undefined' && window.SAHOD_RATES) || globalThis.SAHOD_RATES;
const RATES = { asOf: SR.checked, kasLine: SR.kasambahay.employerPaysAllBelow, coverMonths: SR.kasambahay.coverageAfterMonths,
  sss: { ee: SR.sss.eeRate, er: SR.sss.erRate, step: SR.sss.mscStep, mscMinKas: SR.kasambahay.mscMin, mscMinEmp: SR.sss.mscMin, mscMax: SR.sss.mscMax, ecLow: SR.sss.ecLow, ecHigh: SR.sss.ecHigh, ecCut: SR.sss.ecHighFrom },
  ph: { rate: SR.philhealth.rate, floor: SR.philhealth.floor, ceil: SR.philhealth.ceiling, eeShare: SR.philhealth.eeShare },
  hdmf: { cap: SR.pagibig.mfs, eeLow: SR.pagibig.eeLowRate, lowLimit: SR.pagibig.lowLimit, ee: SR.pagibig.eeRate, er: SR.pagibig.erRate, due: SR.pagibig.due },
  taxFreeMonth: SR.taxMonthly[1][0], d13: SR.thirteenth.deadline };
const MINW = SR.kasambahay.minWage;
const ROLES_TL = ['Pangkalahatang kasambahay','Yaya','Kusinera / Kusinero','Labandera / Plantsadora','Hardinero','Iba pa'], ROLES_EN = ['General househelp','Nanny (yaya)','Cook','Laundry and ironing','Gardener','Other'];
let ROLES = LANG === 'en' ? ROLES_EN : ROLES_TL;
const MINW_EN = { VIIIa: 'Region VIII: cities and 1st class municipalities', VIIIb: 'Region VIII: other municipalities', IXa: 'Region IX: cities and 1st class municipalities', IXb: 'Region IX: other municipalities', NIRb: 'Negros Oriental and Siquijor' };
const mwName = r => (LANG === 'en' && MINW_EN[r[0]]) || r[1];
const BUWAN_TL = ['Enero','Pebrero','Marso','Abril','Mayo','Hunyo','Hulyo','Agosto','Setyembre','Oktubre','Nobyembre','Disyembre'], BUWAN_EN = ['January','February','March','April','May','June','July','August','September','October','November','December'];
let BUWAN = LANG === 'en' ? BUWAN_EN : BUWAN_TL;

/* ============ PURE NA COMPUTATION ============ */
const r2 = n => Math.round((n + Number.EPSILON) * 100) / 100;
const clamp = (n, a, b) => Math.min(b, Math.max(a, n));
const rs = n => Math.round(n * 100) / 100; // parehong rounding ng peso() sa Sahod, para tugma ang bawat kaltas hanggang sentimo
function contrib(kind, wage) {
  // Parehong formula ng Sahod (sssFor, phFor, piFor sa /sahod/app.js). Ang dagdag lang dito ay ang patakaran sa kasambahay.
  wage = Math.max(0, +wage || 0);
  const kas = kind === 'kas', low = kas && wage < RATES.kasLine, s = RATES.sss, h = RATES.hdmf;
  const msc = clamp(s.step * Math.floor((wage + s.step / 2) / s.step), kas ? s.mscMinKas : s.mscMinEmp, s.mscMax);
  const ec = msc >= s.ecCut ? s.ecHigh : s.ecLow;
  const sssEE = low ? 0 : rs(msc * s.ee);
  const sssER = rs(msc * (s.ee + s.er) - sssEE);
  const phRaw = clamp(wage, RATES.ph.floor, RATES.ph.ceil) * RATES.ph.rate, phTot = rs(phRaw);
  const phEE = low ? 0 : rs(phRaw * RATES.ph.eeShare), phER = rs(phTot - phEE);
  const fund = Math.min(wage, h.cap), eeRate = wage <= h.lowLimit ? h.eeLow : h.ee;
  const hEE = low ? 0 : rs(fund * eeRate), hER = rs(fund * h.er + (low ? fund * eeRate : 0));
  return { msc, low, sssEE, sssER, ec, phEE, phER, hEE, hER,
    ee: rs(sssEE + phEE + hEE), er: rs(sssER + ec + phER + hER) };
}
const ZERO = { msc: 0, low: false, sssEE: 0, sssER: 0, ec: 0, phEE: 0, phER: 0, hEE: 0, hER: 0, ee: 0, er: 0 };
const pd = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d || 1); };
const iso = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
const ym = d => iso(d).slice(0, 7);
const lastDay = (y, m) => new Date(y, m + 1, 0);           // m: 0-11
function addMonths(d, n) { const x = new Date(d.getFullYear(), d.getMonth() + n, 1); const ld = lastDay(x.getFullYear(), x.getMonth()).getDate(); x.setDate(Math.min(d.getDate(), ld)); return x; }
function nextWorkday(d) { const x = new Date(d); while (x.getDay() === 0 || x.getDay() === 6) x.setDate(x.getDate() + 1); return x; }
const periodEnd = p => { const d = pd(p + '-01'); return lastDay(d.getFullYear(), d.getMonth()); };
// Sakop na ba ng mandatory coverage sa period na ito? Kasambahay: pagkatapos ng 1 buwang serbisyo. Empleyado: mula unang araw.
// May petsa ng pag-alis (w.end) ang taong umalis na: walang sahod at contributions pagkatapos nito, at naka-prorate ang huling buwan.
const endOf = w => w.end ? pd(w.end) : null;
function worksIn(w, p) { const en = endOf(w); return pd(w.start) <= periodEnd(p) && (!en || en >= pd(p + '-01')); }
function covered(w, p) { if (!worksIn(w, p)) return false; if (w.kind !== 'kas') return true; const en = endOf(w), last = en && en < periodEnd(p) ? en : periodEnd(p); return addMonths(pd(w.start), RATES.coverMonths) <= last; }
function basicFor(w, p) { if (!worksIn(w, p)) return 0; const st = pd(w.start), en = endOf(w), dim = periodEnd(p).getDate();
  const from = ym(st) === p ? st.getDate() : 1, to = en && ym(en) === p ? en.getDate() : dim, days = to - from + 1;
  return days >= dim ? +w.wage : r2(w.wage * Math.max(0, days) / dim); }
// Nakapagserbisyo na ba nang hindi bababa sa 1 buwan (kailangan para sa 13th month pay)?
function servedMonth(w, asOf) { const en = endOf(w) || asOf, x = new Date(en); x.setDate(x.getDate() + 1); return addMonths(pd(w.start), 1) <= x; }
/* Huling bayad sa taong umalis. o: {why, unpaid (null = kuwentahin), paid13, forfeit, other, vale}.
   Kasambahay (RA 10361 Sek. 32): tinanggal nang walang makatarungang dahilan = dagdag na katumbas ng 15 araw na sahod;
   umalis nang walang makatarungang dahilan = puwedeng hindi ibigay ang hindi pa bayad na sahod na hindi hihigit sa 15 araw. */
function finalPay(w, slips, o) {
  o = o || {}; const en = endOf(w); if (!en) return null;
  const year = en.getFullYear(), lastP = ym(en), kas = w.kind === 'kas', mine = slips.filter(s => s.wid === w.id);
  let auto = 0; for (const s of mine) if (!s.paid) auto += Math.max(0, +s.net || 0);
  if (!mine.some(s => s.period === lastP)) auto += Math.max(0, basicFor(w, lastP) - (covered(w, lastP) ? contrib(w.kind, w.wage).ee : 0));
  auto = r2(auto);
  const unpaid = o.unpaid == null || o.unpaid === '' ? auto : Math.max(0, +o.unpaid || 0);
  const eligible = servedMonth(w), th = o.paid13 || !eligible ? 0 : thirteenth(w, slips, year, true).amount;
  const half = r2(w.wage * 15 / 30);
  const indemnity = kas && o.why === 'unjust' ? half : 0;
  const forfeit = kas && o.why === 'left' && o.forfeit ? r2(Math.min(unpaid, half)) : 0;
  const other = Math.max(0, +o.other || 0), vale = Math.max(0, +o.vale || 0);
  return { year, auto, unpaid: r2(unpaid), eligible, th, half, indemnity, forfeit, other: r2(other), vale: r2(vale), total: r2(Math.max(0, unpaid + th + indemnity - forfeit + other - vale)) };
}
function minWage(region, on) { const r = MINW.find(x => x[0] === region); if (!r) return null; let cur = null, next = null; for (const [d, v] of r[2]) { if (pd(d) <= on) cur = { d, v }; else if (!next) next = { d, v }; } return { name: mwName(r), cur, next }; }
// Due date ng remittance para sa isang buwan (p = 'YYYY-MM')
function dueDates(emp, p) {
  const d = pd(p + '-01'), y = d.getFullYear(), m = d.getMonth(), nm = new Date(y, m + 1, 1), ny = nm.getFullYear(), nmm = nm.getMonth();
  let sss, sssKey = 'sss|' + p, sssLabel = BUWAN[m] + ' ' + y;
  if (emp.sssFreq === 'q' && emp.type === 'bahay') { const q = Math.floor(m / 3), qe = new Date(y, q * 3 + 3, 1); sss = lastDay(qe.getFullYear(), qe.getMonth()); sssKey = 'sss|' + y + '-Q' + (q + 1); sssLabel = 'Q' + (q + 1) + ' ' + y; }
  else sss = lastDay(ny, nmm);
  let ph, phNote;
  if (emp.type === 'bahay') { ph = new Date(ny, nmm, 25); phNote = '' + tx('Household employer: hanggang ika-25','Household employer: on or before the 25th') + ''; }
  else if (emp.pen === '') { ph = new Date(ny, nmm, 15); phNote = '' + tx('Ilagay ang huling digit ng PEN sa Tao para sa tamang petsa (ika-11 hanggang ika-20)','Set the last digit of your PEN under People for the exact date (11th to 20th)') + ''; }
  else if (+emp.pen <= 4) { ph = new Date(ny, nmm, 15); phNote = '' + tx('PEN na nagtatapos sa 0-4: ika-11 hanggang ika-15','PEN ending in 0-4: 11th to 15th') + ''; }
  else { ph = new Date(ny, nmm, 20); phNote = '' + tx('PEN na nagtatapos sa 5-9: ika-16 hanggang ika-20','PEN ending in 5-9: 16th to 20th') + ''; }
  const L = (emp.letter || (emp.name || '').trim()[0] || '').toUpperCase();
  // Pag-IBIG: ang schedule ay nasa rates.js (nagbago noong Agosto 2026), ayon sa unang letra ng pangalan ng employer
  let sched = RATES.hdmf.due[0][1]; for (const [fromP, g] of RATES.hdmf.due) if (fromP <= p) sched = g;
  let gi = sched.length - 1; if (L >= 'A' && L <= 'Z') gi = sched.findIndex(g => L <= g[0]);
  const grp = sched[gi], first = gi ? String.fromCharCode(sched[gi - 1][0].charCodeAt(0) + 1) : 'A', range = first + '-' + grp[0] + (gi === sched.length - 1 ? tx(' o numero', ' or a number') : '');
  const hd = grp[2] || lastDay(ny, nmm).getDate(), hNote = range + tx(': ika-' + grp[1] + ' hanggang ' + (grp[2] ? 'ika-' + grp[2] : 'katapusan'), ': ' + grp[1] + ' to ' + (grp[2] || 'the end of the month'));
  return { sss: { date: nextWorkday(sss), key: sssKey, label: sssLabel, note: emp.sssFreq === 'q' && emp.type === 'bahay' ? '' + tx('Quarterly: katapusan ng buwan pagkatapos ng quarter','Quarterly: last day of the month after the quarter') + '' : '' + tx('Katapusan ng kasunod na buwan','Last day of the following month') + '' },
           ph: { date: nextWorkday(ph), key: 'ph|' + p, note: phNote },
           hdmf: { date: nextWorkday(new Date(ny, nmm, hd)), key: 'hdmf|' + p, note: hNote } };
}
function thirteenth(w, slips, year, withEstimate) {
  let saved = 0, est = 0; const have = new Set();
  for (const s of slips) if (s.wid === w.id && s.period.startsWith(year + '-')) { saved += +s.basic || 0; have.add(s.period); }
  if (withEstimate) for (let m = 0; m < 12; m++) { const p = year + '-' + String(m + 1).padStart(2, '0'); if (!have.has(p)) est += basicFor(w, p); }
  return { saved: r2(saved), est: r2(est), amount: r2((saved + est) / 12) };
}
if (typeof module !== 'undefined') module.exports = { contrib, covered, worksIn, basicFor, dueDates, thirteenth, finalPay, servedMonth, minWage, addMonths, pd, iso, RATES };

/* ============ APP ============ */
if (typeof document !== 'undefined') (function () {
const KEY = 'dunong-kasama-v1', TABS = ['buod', 'tao', 'sahod', 'bayarin', 'kontrata', 'gabay'];
const $ = id => document.getElementById(id);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const peso = n => '₱' + (+n || 0).toLocaleString('en-PH', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const fdate = d => BUWAN[d.getMonth()] + ' ' + d.getDate() + ', ' + d.getFullYear();
const fper = p => { const d = pd(p + '-01'); return BUWAN[d.getMonth()] + ' ' + d.getFullYear(); };
const uid = () => Math.random().toString(36).slice(2, 9);
const today = () => { const d = new Date(); d.setHours(0, 0, 0, 0); return d; };
const kindWord = w => w.kind === 'kas' ? 'Kasambahay' : tx('Empleyado', 'Employee');

function sample() {
  const t = today(), a = addMonths(t, -21), b = new Date(t); b.setDate(b.getDate() - 12);
  const w1 = { id: 'w1', name: '' + tx('Nena Cruz (halimbawa)','Nena Cruz (sample)') + '', kind: 'kas', role: ROLES[1], start: iso(a), wage: 8000, liveIn: true, reg: { sss: true, ph: false, hdmf: false } };
  const w2 = { id: 'w2', name: '' + tx('Liza Ramos (halimbawa)','Liza Ramos (sample)') + '', kind: 'kas', role: ROLES[2], start: iso(b), wage: 7800, liveIn: true, reg: { sss: false, ph: false, hdmf: false } };
  const slips = [-2, -1].map(n => { const p = ym(addMonths(new Date(t.getFullYear(), t.getMonth(), 1), n)); return makeSlip(w1, p, 8000, 0, 0, true, true); });
  return { sample: true, emp: { name: '' + tx('Pamilya Reyes (halimbawa)','Reyes family (sample)') + '', addr: 'Parañaque City', type: 'bahay', region: 'NCR', pen: '', letter: '', sssFreq: 'm' }, workers: [w1, w2], slips, paid: Object.fromEntries(['sss', 'ph', 'hdmf'].map(k => [k + '|' + slips[0].period, iso(t)])), meta: { bkAt: 0, chg: 0, seen: 0, snz: 0, nopop: false } };
}
const amount = v => { v = +v; return isFinite(v) && v > 0 ? r2(Math.min(v, 1e9)) : 0; }; // walang negative, walang NaN, may hangganan
function makeSlip(w, p, basic, extra, vale, cov, paid) {
  const c = cov ? contrib(w.kind, w.wage) : ZERO; basic = amount(basic); extra = amount(extra); vale = amount(vale);
  return { id: uid(), wid: w.id, period: p, wage: +w.wage, basic, extra, vale, cov: !!cov, c, net: r2(basic + extra - c.ee - vale), paid: !!paid, made: iso(today()) };
}
/* Bawat field ay sinusuri bago gamitin, galing man sa browser o sa backup na ni-paste o pinili. Ang hindi mabasa ay hindi tinatanggap,
   kaya hindi masisira ang app ng sirang record, at walang text mula sa backup na magiging HTML o id. */
const DAY = 864e5, BK_DAYS = 30, WHYS = ['agree', 'done', 'just', 'unjust', 'left'];
const FIN0 = () => ({ why: 'agree', unpaid: null, paid13: false, forfeit: false, other: 0, vale: 0, perf: '' });
function cleanData(d) {
  if (d && d.app === 'dunong-kasama' && d.data) d = d.data;
  if (!d || typeof d !== 'object' || !d.emp || typeof d.emp !== 'object' || !Array.isArray(d.workers) || !Array.isArray(d.slips)) return null;
  const str = (v, n) => (typeof v === 'string' || typeof v === 'number' ? String(v) : '').slice(0, n || 120);
  const amt = v => { v = +v; return isFinite(v) && v > 0 ? r2(Math.min(v, 1e9)) : 0; };
  const idOk = v => typeof v === 'string' && /^[A-Za-z0-9_-]{1,40}$/.test(v);
  const dateOk = v => typeof v === 'string' && /^(19|20)\d\d-\d\d-\d\d$/.test(v) && iso(pd(v)) === v;
  const perOk = v => typeof v === 'string' && /^(19|20)\d\d-(0[1-9]|1[0-2])$/.test(v);
  const e = d.emp, ids = new Set();
  const emp = { name: str(e.name), addr: str(e.addr, 200), type: e.type === 'negosyo' ? 'negosyo' : 'bahay', region: MINW.some(r => r[0] === e.region) ? e.region : MINW[0][0],
    pen: /^\d$/.test(String(e.pen)) ? String(e.pen) : '', letter: str(e.letter, 1).toUpperCase(), sssFreq: e.sssFreq === 'q' ? 'q' : 'm' };
  const workers = [];
  for (const w of d.workers.slice(0, 500)) {
    if (!w || typeof w !== 'object' || !idOk(w.id) || ids.has(w.id) || !dateOk(w.start)) continue; ids.add(w.id);
    const g = w.reg && typeof w.reg === 'object' ? w.reg : {};
    const x = { id: w.id, name: str(w.name) || '?', kind: w.kind === 'emp' ? 'emp' : 'kas', role: str(w.role, 80), start: w.start, wage: amt(w.wage), liveIn: w.liveIn !== false, reg: { sss: !!g.sss, ph: !!g.ph, hdmf: !!g.hdmf }, end: dateOk(w.end) && w.end >= w.start ? w.end : '' };
    if (x.end) { const f = w.fin && typeof w.fin === 'object' ? w.fin : {}; x.fin = { why: WHYS.includes(f.why) ? f.why : 'agree', unpaid: f.unpaid == null || f.unpaid === '' || !isFinite(+f.unpaid) ? null : amt(f.unpaid), paid13: !!f.paid13, forfeit: !!f.forfeit, other: amt(f.other), vale: amt(f.vale), perf: str(f.perf, 200) }; }
    workers.push(x);
  }
  const slips = [], sids = new Set();
  for (const s of d.slips.slice(0, 20000)) {
    if (!s || typeof s !== 'object' || !idOk(s.id) || sids.has(s.id) || !ids.has(s.wid) || !perOk(s.period)) continue; sids.add(s.id);
    const c0 = s.c && typeof s.c === 'object' ? s.c : {}, c = { low: !!c0.low };
    for (const k of ['msc', 'sssEE', 'sssER', 'ec', 'phEE', 'phER', 'hEE', 'hER']) c[k] = amt(c0[k]);
    c.ee = r2(c.sssEE + c.phEE + c.hEE); c.er = r2(c.sssER + c.ec + c.phER + c.hER);
    const basic = amt(s.basic), extra = amt(s.extra), vale = amt(s.vale);
    slips.push({ id: s.id, wid: s.wid, period: s.period, wage: amt(s.wage), basic, extra, vale, cov: !!s.cov, c, net: r2(basic + extra - c.ee - vale), paid: !!s.paid, made: dateOk(s.made) ? s.made : '' });
  }
  const paid = {};
  if (d.paid && typeof d.paid === 'object') for (const k of Object.keys(d.paid).slice(0, 5000)) if (/^[A-Za-z0-9|_-]{1,60}$/.test(k) && dateOk(d.paid[k])) paid[k] = d.paid[k];
  const m = d.meta && typeof d.meta === 'object' ? d.meta : {}, ms = v => { v = +v; return isFinite(v) && v > 0 ? v : 0; };
  return { sample: d.sample === true, emp, workers, slips, paid, meta: { bkAt: ms(m.bkAt), chg: Math.min(ms(m.chg), 1e6), seen: ms(m.seen), snz: ms(m.snz), nopop: m.nopop === true } };
}
let S = null;
try { const raw = localStorage.getItem(KEY); if (raw) { let d = null; try { d = JSON.parse(raw); } catch (e) {} S = cleanData(d);
  if (!S) try { localStorage.setItem(KEY + '-hindi-mabasa', raw); } catch (e) {} } } catch (e) {}
if (!S) S = sample();
if (!S.meta) S.meta = { bkAt: 0, chg: 0, seen: 0, snz: 0, nopop: false };
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} };
const U = { tab: 'buod', period: ym(today()), wid: null, edit: null, view: null, arm: null, est: true, pend: null, pop: null };
try { if ('serviceWorker' in navigator && location.pathname.indexOf('/kasama/') === 0) navigator.serviceWorker.register('/kasama/sw.js', { scope: '/kasama/' }).catch(() => {}); } catch (e) {}
const W = id => S.workers.find(w => w.id === id);
function toast(m) { const t = $('toast'); t.textContent = m; t.style.display = 'block'; clearTimeout(toast.t); toast.t = setTimeout(() => t.style.display = 'none', 2200); }
function copy(text, msg) { navigator.clipboard.writeText(text).then(() => toast(msg || '' + tx('Nakopya na','Copied') + ''), () => toast('' + tx('Hindi makopya. Piliin at kopyahin nang mano-mano.','Could not copy. Select the text and copy it by hand.') + '')); }
function printHtml(html) { $('printArea').innerHTML = html; try { window.print(); } catch (e) {} }

/* ---------- reminders ---------- */
function agencyTotals(p) {
  const t = { sss: 0, ph: 0, hdmf: 0, n: 0 };
  for (const w of S.workers) {
    const s = S.slips.find(x => x.wid === w.id && x.period === p);
    const c = s ? s.c : (covered(w, p) ? contrib(w.kind, w.wage) : null);
    if (!c || !c.er) continue;
    t.sss += c.sssEE + c.sssER + c.ec; t.ph += c.phEE + c.phER; t.hdmf += c.hEE + c.hER; t.n++;
  }
  return t;
}
function reminders() {
  const t = today(), out = [], seen = {}, first = new Date(t.getFullYear(), t.getMonth(), 1);
  for (let n = -2; n <= 0; n++) {
    const p = ym(addMonths(first, n)), tot = agencyTotals(p); if (!tot.n) continue;
    const dd = dueDates(S.emp, p);
    if (!seen[dd.sss.key]) seen[dd.sss.key] = { date: dd.sss.date, key: dd.sss.key, title: '' + tx('SSS para sa ','SSS for ') + '' + dd.sss.label, note: dd.sss.note, amount: 0, whole: false };
    const sq = seen[dd.sss.key];
    if (S.emp.sssFreq === 'q' && S.emp.type === 'bahay') { if (!sq.whole) { sq.whole = true; const d0 = pd(p + '-01'), q0 = Math.floor(d0.getMonth() / 3) * 3; for (let i = 0; i < 3; i++) sq.amount += agencyTotals(ym(new Date(d0.getFullYear(), q0 + i, 1))).sss; } }
    else sq.amount += tot.sss;
    out.push({ date: dd.ph.date, key: dd.ph.key, title: '' + tx('PhilHealth para sa ','PhilHealth for ') + '' + fper(p), note: dd.ph.note, amount: tot.ph });
    out.push({ date: dd.hdmf.date, key: dd.hdmf.key, title: '' + tx('Pag-IBIG para sa ','Pag-IBIG for ') + '' + fper(p), note: dd.hdmf.note, amount: tot.hdmf });
  }
  Object.values(seen).forEach(x => out.push(x));
  const y = t.getFullYear(), d13 = new Date(y, RATES.d13[1] - 1, RATES.d13[2]);
  // ang umalis bago ang Disyembre 24 ay binabayaran ng 13th month sa huling bayad niya, hindi rito
  const stay = S.workers.filter(w => !(w.end && pd(w.end) < d13));
  if (stay.length) out.push({ date: d13, key: '13|' + y, title: '13th month pay ' + y, note: '' + tx('Dapat maibigay nang hindi lalampas sa Disyembre 24','Must be paid on or before December 24') + '', amount: stay.reduce((a, w) => a + thirteenth(w, S.slips, y, true).amount, 0) });
  for (const w of S.workers) {
    const st = pd(w.start);
    if (w.end) { const en = pd(w.end), f = finalPay(w, S.slips, w.fin), due = w.kind === 'kas' ? en : new Date(en.getFullYear(), en.getMonth(), en.getDate() + 30);
      if ((t - en) / DAY <= 366) out.push({ date: due, key: 'fin|' + w.id, title: tx('Huling bayad kay ', 'Final pay for ') + w.name, note: w.kind === 'kas' ? tx('Ibigay sa pag-alis. Kasama ang 13th month pay hanggang sa huling araw', 'Pay on leaving. Includes 13th month pay up to the last day') : tx('Sa loob ng 30 araw mula sa pag-alis (DOLE Labor Advisory 06-20)', 'Within 30 days of leaving (DOLE Labor Advisory 06-20)'), amount: f.total });
      continue; }
    if (w.kind === 'kas') {
      const cov = addMonths(st, RATES.coverMonths), miss = ['sss', 'ph', 'hdmf'].filter(k => !w.reg[k]);
      if (miss.length) out.push({ date: cov, key: 'reg|' + w.id, auto: true, title: '' + tx('I-register si ','Register ') + '' + w.name, note: '' + tx('Mandatory na ang coverage pagkatapos ng 1 buwang serbisyo. Kulang pa: ','Coverage is mandatory after 1 month of service. Still missing: ') + '' + miss.map(k => ({ sss: 'SSS', ph: 'PhilHealth', hdmf: 'Pag-IBIG' }[k])).join(', ') });
      let ann = addMonths(st, 12); for (let k = 2; ann < t; k++) ann = addMonths(st, 12 * k);
      if ((ann - t) / 864e5 <= 45) out.push({ date: ann, key: 'sil|' + w.id + '|' + ann.getFullYear(), title: '' + tx('Anibersaryo ng serbisyo ni ','Service anniversary of ') + '' + w.name, note: '' + tx('May 5 araw na service incentive leave na may bayad kada taon pagkatapos ng 1 taon','5 days of paid service incentive leave a year, after 1 year of service') + '' });
    }
  }
  const mw = minWage(S.emp.region, t);
  if (mw && mw.next && S.workers.some(w => w.kind === 'kas')) out.push({ date: pd(mw.next.d), key: 'mw|' + mw.next.d, title: '' + tx('Bagong minimum na sahod: ','New minimum wage: ') + '' + peso(mw.next.v), note: mw.name + '' + tx('. I-adjust ang sahod kung mas mababa rito.','. Raise the wage if it is below this.') + '' });
  for (const r of out) { r.done = r.auto ? false : !!S.paid[r.key]; const days = Math.round((r.date - t) / 864e5); r.days = days; r.state = r.done ? 'ok' : days < 0 ? 'over' : days <= 7 ? 'soon' : ''; }
  return out.sort((a, b) => a.done - b.done || a.date - b.date);
}
function remHtml(r) {
  const when = r.done ? tx('Tapos na', 'Done') : r.days < 0 ? tx('Lampas na nang ' + (-r.days) + ' araw', 'Overdue by ' + (-r.days) + (r.days === -1 ? ' day' : ' days')) : r.days === 0 ? tx('Ngayong araw', 'Today') : tx('Sa loob ng ' + r.days + ' araw', 'In ' + r.days + (r.days === 1 ? ' day' : ' days'));
  return `<div class="item ${r.state === 'ok' ? '' : r.state}"><div><b>${esc(r.title)}</b> <span class="pill ${r.state === 'over' ? 'bad' : r.state === 'soon' ? 'warn' : r.state === 'ok' ? 'ok' : ''}">${when}</span><div class="small muted">${fdate(r.date)}. ${esc(r.note)}</div></div>
  <div class="num">${r.amount ? '<b>' + peso(r.amount) + '</b><br>' : ''}${r.auto ? '' : `<label class="chk small"><input type="checkbox" data-paid="${esc(r.key)}" ${r.done ? 'checked' : ''}${tx(`>Tapos na</label>`,`>Done</label>`)}`}</div></div>`;
}

/* ---------- views ---------- */
function vBuod() {
  const p = ym(today()); let net = 0, rem = 0, cost = 0;
  const rows = S.workers.filter(w => worksIn(w, p)).map(w => {
    const s = S.slips.find(x => x.wid === w.id && x.period === p), cov = s ? s.cov : covered(w, p), c = s ? s.c : (cov ? contrib(w.kind, w.wage) : ZERO);
    const basic = s ? s.basic + s.extra : basicFor(w, p), n = s ? s.net : r2(basic - c.ee);
    net += n; rem += c.ee + c.er; cost += basic + c.er;
    const mw = w.kind === 'kas' ? minWage(S.emp.region, today()) : null, under = mw && mw.cur && w.wage < mw.cur.v;
    return `<tr><td><b>${esc(w.name)}</b><div class="small muted">${esc(w.role)} ${cov ? '' : '<span class="pill">' + tx('wala pang 1 buwan','under 1 month') + '</span>'} ${under ? '<span class="pill bad">' + tx('mas mababa sa minimum na ','below the minimum of ') + '' + peso(mw.cur.v) + '</span>' : ''}</div></td><td class="num">${peso(basic)}</td><td class="num">${peso(c.ee)}</td><td class="num">${peso(c.er)}</td><td class="num"><b>${peso(n)}</b></td></tr>`;
  }).join('');
  const rs = reminders().filter(r => !r.done).slice(0, 5);
  $('v-buod').innerHTML = `
  <div class="row"><h2>${fper(p)}</h2><span class="muted small">${esc(S.emp.name)}</span></div>
  <div class="tiles">
    <div class="tile"><span class="small muted">${tx(`Iuuwing sahod (net)`,`Take-home pay (net)`)}</span><b>${peso(net)}</b></div>
    <div class="tile"><span class="small muted">${tx(`Ire-remit sa SSS, PhilHealth, Pag-IBIG`,`To remit to SSS, PhilHealth, Pag-IBIG`)}</span><b>${peso(rem)}</b></div>
    <div class="tile"><span class="small muted">${tx(`Kabuuang gastos ng employer`,`Total cost to the employer`)}</span><b>${peso(cost)}</b></div>
  </div>
  <div class="card"><h3>${tx(`Kailangang asikasuhin`,`Needs attention`)}</h3><div class="list">${rs.map(remHtml).join('') || '<p class="muted">' + tx('Wala pang nakabinbin. Magdagdag ng tao sa Tao.','Nothing pending. Add a person under People.') + '</p>'}</div><div><button class="link" data-go="bayarin">${tx(`Tingnan lahat ng bayarin`,`See all dues`)}</button></div></div>
  <div class="card"><h3>${tx(`Hatian ngayong buwan`,`This month, who pays what`)}</h3><div class="scroll" tabindex="0" role="region" aria-label="${tx('Talahanayan','Table')}"><table><thead><tr>${tx(`<th>Tao</th>`,`<th>Person</th>`)}${tx(`<th class="num">Sahod</th>`,`<th class="num">Wage</th>`)}<th class="num">${tx(`Kaltas sa kanya`,`Deducted from worker`)}</th><th class="num">${tx(`Ambag ng employer`,`Employer share`)}</th><th class="num">Net</th></tr></thead><tbody>${rows || '<tr><td colspan="5" class="muted">' + tx('Wala pang nakalista.','No one listed yet.') + '</td></tr>'}</tbody></table></div>
  <div class="btns"><button class="primary" data-go="sahod">${tx(`Gumawa ng payslip`,`Make a payslip`)}</button><button data-go="tao">${tx(`Magdagdag ng tao`,`Add a person`)}</button></div></div>`;
}

function workerForm(w) {
  w = w || { id: '', name: '', kind: S.emp.type === 'bahay' ? 'kas' : 'emp', role: ROLES[0], start: iso(today()), wage: '', liveIn: true, reg: {}, end: '' };
  return `<form class="card" id="wform" data-id="${esc(w.id)}"><h3>${w.id ? '' + tx('I-edit si ','Edit ') + '' + esc(w.name) : '' + tx('Bagong tao','New person') + ''}</h3><div class="grid">
  <label>${tx(`Buong pangalan`,`Full name`)}<input id="w-name" required maxlength="120" value="${esc(w.name)}"></label>
  <label${tx(`>Uri<select`,`>Type<select`)} id="w-kind"><option value="kas" ${w.kind === 'kas' ? 'selected' : ''}>Kasambahay</option><option value="emp" ${w.kind === 'emp' ? 'selected' : ''}>${tx(`Empleyado ng negosyo`,`Business employee`)}</option></select></label>
  <label${tx(`>Trabaho<input`,`>Job<input`)} id="w-role" list="roles" maxlength="80" value="${esc(w.role)}"><datalist id="roles">${ROLES.map(r => `<option value="${esc(r)}">`).join('')}</datalist></label>
  <label>${tx(`Petsa ng pagsisimula`,`Start date`)}<input id="w-start" type="date" required value="${esc(w.start)}"></label>
  <label>${tx(`Buwanang sahod (₱)`,`Monthly wage (₱)`)}<input id="w-wage" type="number" min="0" max="1000000000" step="0.01" required inputmode="decimal" value="${esc(w.wage)}"></label>
  <label${tx(`>Tirahan<select`,`>Living arrangement<select`)} id="w-live"><option value="1" ${w.liveIn ? 'selected' : ''}>Stay-in</option><option value="0" ${w.liveIn ? '' : 'selected'}>Stay-out</option></select></label>
  ${w.id ? `<label>${tx(`Petsa ng pag-alis (iwanang blangko kung nandito pa)`,`Last day of work (leave blank if still working)`)}<input id="w-end" type="date" value="${esc(w.end || '')}"></label>` : ''}</div>
  <div class="grid"><label class="chk"><input type="checkbox" id="w-sss" ${w.reg.sss ? 'checked' : ''}>${tx(`Naka-register na sa SSS`,`Registered with SSS`)}</label><label class="chk"><input type="checkbox" id="w-ph" ${w.reg.ph ? 'checked' : ''}>${tx(`Naka-register na sa PhilHealth`,`Registered with PhilHealth`)}</label><label class="chk"><input type="checkbox" id="w-hdmf" ${w.reg.hdmf ? 'checked' : ''}>${tx(`Naka-register na sa Pag-IBIG`,`Registered with Pag-IBIG`)}</label></div>
  <div class="btns"><button class="primary" type="submit"${tx(`>I-save</button>`,`>Save</button>`)}<button type="button" data-act="cancel"${tx(`>Kanselahin</button>`,`>Cancel</button>`)}</div></form>`;
}
function vTao() {
  const e = S.emp, t = today(), mw = minWage(e.region, t);
  const list = S.workers.map(w => {
    if (U.edit === w.id) return workerForm(w);
    const c = contrib(w.kind, w.wage), cov = addMonths(pd(w.start), RATES.coverMonths), gone = !!w.end && pd(w.end) < t, isCov = w.kind !== 'kas' || cov <= t || gone;
    const reg = k => `<span class="pill ${w.reg[k] ? 'ok' : 'bad'}">${{ sss: 'SSS', ph: 'PhilHealth', hdmf: 'Pag-IBIG' }[k]} ${w.reg[k] ? '✓' : tx('wala pa', 'not yet')}</span>`;
    const under = w.kind === 'kas' && !gone && mw && mw.cur && w.wage < mw.cur.v;
    return `<div class="card"><div class="row"><div><h3>${esc(w.name)}</h3><span class="small muted">${kindWord(w)}, ${esc(w.role)}, ${w.liveIn ? 'stay-in' : 'stay-out'}${tx(`. Nagsimula ${fdate(pd(w.start))}`,`. Started ${fdate(pd(w.start))}`)}</span></div><b class="num">${peso(w.wage)}${tx(`/buwan</b>`,`/month</b>`)}</div>
    <div class="btns">${reg('sss')}${reg('ph')}${reg('hdmf')}</div>
    ${w.end ? `<p class="note warn small">${gone ? tx('Umalis noong ', 'Left on ') : tx('Aalis sa ', 'Leaving on ')}${fdate(pd(w.end))}. <button class="link" data-act="gofin" data-id="${w.id}">${tx('Tingnan ang huling bayad', 'See the final pay')}</button></p>` : ''}
    ${isCov ? '' : `<p class="note small">${tx(`Mandatory ang SSS, PhilHealth at Pag-IBIG simula ${fdate(cov)} (1 buwan ng serbisyo). Puwede nang i-register ngayon.`,`SSS, PhilHealth and Pag-IBIG become mandatory on ${fdate(cov)} (1 month of service). You can register now.`)}</p>`}
    ${under ? `<p class="note warn small">${tx(`Mas mababa ang sahod sa minimum na ${peso(mw.cur.v)} sa ${esc(mw.name)}.`,`The wage is below the minimum of ${peso(mw.cur.v)} in ${esc(mw.name)}.`)}</p>` : ''}
    ${w.kind !== 'kas' && w.wage > RATES.taxFreeMonth ? `<p class="note small">${tx(`Lampas ${peso(RATES.taxFreeMonth)} kada buwan ang sahod, kaya maaaring may withholding tax. Hindi ito kinukuwenta ng Kasama: tingnan sa <a href="/sahod/">Sahod</a>.`, `The wage is above ${peso(RATES.taxFreeMonth)} a month, so withholding tax may apply. Kasama does not compute it: see <a href="/sahod/">Sahod</a>.`)}</p>` : ''}
    ${c.low ? '<p class="note small">' + tx('Sahod na mas mababa sa ₱5,000: employer ang magbabayad ng buong contributions, walang kaltas sa kasambahay.','Wage below ₱5,000: the employer pays all contributions, with no deduction from the kasambahay.') + '</p>' : ''}
    <div class="scroll" tabindex="0" role="region" aria-label="${tx('Talahanayan','Table')}"><table><thead><tr>${tx(`<th>Kada buwan</th>`,`<th>Per month</th>`)}<th class="num">${tx(`Kaltas sa kanya`,`Deducted from worker`)}</th><th class="num">${tx(`Ambag ng employer`,`Employer share`)}</th></tr></thead><tbody>
    <tr><td>SSS <span class="small muted">(MSC ${peso(c.msc)}${tx(`; kasama sa employer ang EC na `,`; the employer amount includes EC of `)}${peso(c.ec)})</span></td><td class="num">${peso(c.sssEE)}</td><td class="num">${peso(c.sssER + c.ec)}</td></tr>
    <tr><td>PhilHealth</td><td class="num">${peso(c.phEE)}</td><td class="num">${peso(c.phER)}</td></tr>
    <tr><td>Pag-IBIG</td><td class="num">${peso(c.hEE)}</td><td class="num">${peso(c.hER)}</td></tr>
    <tr class="total">${tx(`<td>Kabuuan</td>`,`<td>Total</td>`)}<td class="num">${peso(c.ee)}</td><td class="num">${peso(c.er)}</td></tr></tbody></table></div>
    <div class="btns"><button data-act="edit" data-id="${w.id}"${tx(`>I-edit</button>`,`>Edit</button>`)}${w.end ? '' : `<button data-act="leave" data-id="${w.id}">${tx('Aalis na o umalis na', 'Leaving or has left')}</button>`}<button class="danger" data-act="delw" data-id="${w.id}">${U.arm === 'w' + w.id ? '' + tx('Sigurado? Burahin pati payslips','Sure? This also deletes their payslips') + '' : tx('Burahin', 'Delete')}</button></div></div>`;
  }).join('');
  $('v-tao').innerHTML = `
  <div class="row">${tx(`<h2>Tao</h2>`,`<h2>People</h2>`)}${U.edit === 'new' ? '' : '<button class="primary" data-act="new">' + tx('Magdagdag ng tao','Add a person') + '</button>'}</div>
  ${U.edit === 'new' ? workerForm() : ''}${list || (U.edit ? '' : '<p class="muted">' + tx('Wala pang nakalista.','No one listed yet.') + '</p>')}
  <form class="card" id="eform"><h3>Employer</h3><div class="grid">
  <label>${tx(`Pangalan ng employer`,`Employer name`)}<input id="e-name" maxlength="120" value="${esc(e.name)}"></label>
  <label>Address<input id="e-addr" maxlength="200" value="${esc(e.addr)}"></label>
  <label>${tx(`Uri ng employer`,`Type of employer`)}<select id="e-type"><option value="bahay" ${e.type === 'bahay' ? 'selected' : ''}>${tx(`Sambahayan (household)`,`Household`)}</option><option value="negosyo" ${e.type === 'negosyo' ? 'selected' : ''}>${tx(`Maliit na negosyo`,`Small business`)}</option></select></label>
  <label>${tx(`Rehiyon (para sa minimum na sahod ng kasambahay)`,`Region (for the kasambahay minimum wage)`)}<select id="e-region">${MINW.map(r => `<option value="${r[0]}" ${e.region === r[0] ? 'selected' : ''}>${esc(mwName(r))}</option>`).join('')}</select></label>
  <label>${tx(`Bayad sa SSS`,`SSS payments`)}<select id="e-sssFreq"><option value="m" ${e.sssFreq === 'm' ? 'selected' : ''}>${tx(`Buwan-buwan`,`Monthly`)}</option><option value="q" ${e.sssFreq === 'q' ? 'selected' : ''}>${tx(`Kada quarter (household lang)`,`Quarterly (households only)`)}</option></select></label>
  <label>${tx(`Huling digit ng PhilHealth Employer No.`,`Last digit of PhilHealth Employer No.`)}<select id="e-pen"><option value="">${tx(`Hindi alam`,`Not sure`)}</option>${[0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(n => `<option ${e.pen === String(n) ? 'selected' : ''}>${n}</option>`).join('')}</select></label>
  <label>${tx(`Unang letra ng pangalan sa Pag-IBIG`,`First letter of the name on Pag-IBIG`)}<input id="e-letter" maxlength="1" value="${esc(e.letter)}" placeholder="${esc((e.name || '').trim()[0] || '')}"></label></div>
  <p class="small muted">${mw && mw.cur ? tx('Minimum na sahod ng kasambahay sa ' + esc(mw.name) + ': ' + peso(mw.cur.v) + ' kada buwan (mula ' + fdate(pd(mw.cur.d)) + ').', 'Kasambahay minimum wage in ' + esc(mw.name) + ': ' + peso(mw.cur.v) + ' a month (since ' + fdate(pd(mw.cur.d)) + ').') : ''} ${mw && mw.next ? tx('Magiging ' + peso(mw.next.v) + ' sa ' + fdate(pd(mw.next.d)) + '.', 'It becomes ' + peso(mw.next.v) + ' on ' + fdate(pd(mw.next.d)) + '.') : ''}</p></form>
  ${backupCard()}`;
}

/* ---------- backup: ang records ay nasa browser lang, kaya laging may paalala ---------- */
const hasRecords = () => !S.sample && (S.workers.length > 0 || S.slips.length > 0);
const bkAge = () => S.meta.bkAt ? Math.max(0, Math.floor((Date.now() - S.meta.bkAt) / DAY)) : Infinity;
const bkLevel = () => !S.meta.bkAt || bkAge() >= BK_DAYS * 3 ? 'bad' : bkAge() >= BK_DAYS ? 'warn' : 'ok';
function bkText() { const a = bkAge();
  if (!S.meta.bkAt) return '⚠️ ' + tx('Wala pang backup. Nasa browser na ito lang ang records mo.', 'No backup yet. Your records are only in this browser.');
  return (bkLevel() === 'ok' ? '✓ ' : '⚠️ ') + tx('Huling backup: ', 'Last backup: ') + (a === 0 ? tx('ngayon', 'today') : a === 1 ? tx('kahapon', 'yesterday') : a + tx(' araw na ang nakaraan', ' days ago')); }
function bkCount(d) { return tx(d.workers.length + ' tao at ' + d.slips.length + ' payslip', d.workers.length + (d.workers.length === 1 ? ' person and ' : ' people and ') + d.slips.length + (d.slips.length === 1 ? ' payslip' : ' payslips')); }
function bkRisks() { return '<ul><li>' + [tx('nawala, nanakaw o nasira ang phone', 'the phone is lost, stolen or broken'), tx('na-clear ang browser data, history o cache', 'browser data, history or cache is cleared'), tx('na-reset o pinalitan ang phone', 'the phone is reset or replaced'), tx('kusang nagbura ang phone dahil puno na ang storage', 'the phone deletes data on its own because storage is full'), tx('sa iPhone: mga 7 araw na hindi nabuksan sa Safari', 'on iPhone: about 7 days without opening it in Safari')].join('</li><li>') + '</li></ul>'; }
function backupCard() {
  const pend = U.pend ? `<div class="note warn" id="bkconfirm"><p><b>${tx('Papalitan ang records sa browser na ito.', 'This replaces the records in this browser.')}</b> ${tx('Ngayon: ', 'Now: ')}${bkCount(S)}. ${tx('Sa backup: ', 'In the backup: ')}${bkCount(U.pend)}.</p><div class="btns" style="margin-top:8px"><button class="danger" data-act="bkyes">${tx('Oo, palitan', 'Yes, replace')}</button><button data-act="bkno">${tx('Huwag', 'Cancel')}</button></div></div>` : '';
  return `<div class="card" id="backup"><h3>Backup</h3>
  <p class="note ${bkLevel() === 'ok' || !hasRecords() ? '' : 'warn'} small" id="bkstat">${hasRecords() ? esc(bkText()) : tx('Kapag may sarili ka nang records, dito makikita kung kailan ang huling backup.', 'Once you have your own records, the date of your last backup shows here.')}</p>
  <p class="small">${tx('Walang account ang Kasama, kaya <b>nasa browser na ito lang</b> ang listahan ng tao at payslips. Walang kopya sa internet o sa Dunong, at hindi namin ito maibabalik kapag nawala. Mawawala ang lahat kapag:', 'Kasama has no account, so the list of people and the payslips are <b>only in this browser</b>. There is no copy online or with Dunong, and we cannot bring them back if they are lost. Everything is lost if:')}</p>
  <div class="small prose">${bkRisks()}</div>
  <p class="small">${tx('Gumawa ng backup <b>pagkatapos ng bawat payslip</b> at itago ito sa labas ng phone: ipadala sa sarili sa Messenger, sa Google Drive o sa email. May pangalan at sahod ng mga tao ang file, kaya huwag ipasa sa iba.', 'Make a backup <b>after every payslip</b> and keep it outside the phone: send it to yourself on Messenger, to Google Drive or by email. The file holds names and wages, so do not pass it to others.')}</p>
  <div class="btns"><button class="primary" data-act="bkfile">💾 ${tx('I-download ang backup file', 'Download the backup file')}</button><button data-act="bkcopy">${tx('Kopyahin bilang text', 'Copy as text')}</button></div>
  <h3>${tx('Ibalik ang backup', 'Restore a backup')}</h3>
  <label>${tx('Piliin ang backup file', 'Choose the backup file')}<input type="file" id="bkpick" accept=".json,application/json,text/plain"></label>
  <label>${tx('O i-paste dito ang backup na text', 'Or paste the backup text here')}<textarea id="bk" rows="3"></textarea></label>
  <div class="btns"><button data-act="bkload">${tx('Ibalik mula sa na-paste', 'Restore from pasted text')}</button></div>
  ${pend}
  <details><summary><b>📱 ${tx('Paano lumipat sa bagong phone', 'How to move to a new phone')}</b></summary><ol class="small">
  <li>${tx('<b>Sa lumang phone:</b> pindutin ang I-download ang backup file.', '<b>On the old phone:</b> press Download the backup file.')}</li>
  <li>${tx('<b>Ipadala ang file sa sarili mo:</b> sa Messenger, Google Drive o email.', '<b>Send the file to yourself:</b> on Messenger, Google Drive or by email.')}</li>
  <li>${tx('<b>Sa bagong phone:</b> buksan ang asenso.dunong.org/kasama/ sa browser na lagi mong gagamitin, gaya ng Chrome. Kung ilalagay sa Home Screen, ilagay muna bago mag-restore at doon na buksan.', '<b>On the new phone:</b> open asenso.dunong.org/kasama/ in the browser you will always use, such as Chrome. If you will add it to the Home Screen, add it first, before restoring, and open it from there.')}</li>
  <li>${tx('<b>I-download ang backup file</b> papunta sa bagong phone, tapos piliin ito sa Tao › Ibalik ang backup.', '<b>Download the backup file</b> onto the new phone, then choose it under People › Restore a backup.')}</li>
  <li>${tx('<b>Suriin kung kumpleto</b> ang tao at payslips. Huwag munang burahin o i-reset ang lumang phone hangga\'t hindi kumpleto ang bago.', '<b>Check that everyone and every payslip is there.</b> Do not delete or reset the old phone until the new one is complete.')}</li></ol>
  <p class="small muted">${tx('Magkahiwalay ang records ng bawat browser. Ang Chrome, ang browser sa loob ng Facebook o Messenger, at ang app sa Home Screen ng iPhone ay may kanya-kanyang records. Buksan ang Kasama sa iisang paraan lang.', 'Each browser keeps its own records. Chrome, the browser inside Facebook or Messenger, and an app on the iPhone Home Screen each have separate records. Always open Kasama the same way.')}</p></details>
  <div class="btns"><button class="danger" data-act="wipe">${U.arm === 'wipe' ? '' + tx('Sigurado? Buburahin lahat','Sure? This deletes everything') + '' : '' + tx('Burahin lahat ng data','Delete all data') + ''}</button></div></div>`;
}
const bkJson = () => JSON.stringify({ app: 'dunong-kasama', v: 1, at: Date.now(), data: S });
function bkDone() { S.meta.bkAt = Date.now(); S.meta.chg = 0; S.meta.seen = S.meta.seen || Date.now(); save(); closePop(); render(); }
function bkDownload() {
  try { const a = document.createElement('a'), url = URL.createObjectURL(new Blob([bkJson()], { type: 'application/json' }));
    a.href = url; a.download = 'kasama-backup-' + iso(today()) + '.json'; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 4000);
    bkDone(); toast(tx('Na-download ang backup. Itago ito sa labas ng phone.', 'Backup downloaded. Keep it outside the phone.')); }
  catch (e) { toast(tx('Hindi ma-download dito. Gamitin ang Kopyahin bilang text.', 'Cannot download here. Use Copy as text.')); }
}
function bkRead(text) {
  let d = null; try { d = cleanData(JSON.parse(text)); } catch (e) {}
  if (!d) { toast(tx('Hindi mabasa ang backup. Piliin ang buong file o i-paste ang buong text.', 'Could not read the backup. Choose the whole file or paste the whole text.')); return; }
  d.sample = false;
  if (hasRecords()) { U.pend = d; render(); const c = $('bkconfirm'); if (c) c.scrollIntoView({ block: 'center' }); } else bkApply(d);
}
function bkApply(d) { S = d; U.pend = null; U.edit = null; U.view = null; U.wid = null; S.meta.bkAt = Date.now(); S.meta.chg = 0; S.meta.seen = S.meta.seen || Date.now(); save(); render(); toast(tx('Naibalik na ang backup: ', 'Backup restored: ') + bkCount(S)); }
/* Paalala (pop-up): unang beses kapag may sariling records na, tapos kapag lampas BK_DAYS araw na ang backup at may nabago.
   Isang beses lang kada araw ("Mamaya na"); ang "Huwag nang ipaalala" ay para sa pop-up lang, nananatili ang linya sa itaas. */
function popDue() { const m = S.meta, now = Date.now(); if (!hasRecords()) return null;
  if (!m.bkAt && !m.seen) return 'first';
  if (m.nopop || now < (m.snz || 0) || !(m.chg > 0)) return null;
  return now - (m.bkAt || m.seen) >= BK_DAYS * DAY ? 'due' : null; }
function showPop(kind) {
  if (U.pop) return; U.pop = kind; U.popFocus = document.activeElement;
  const a = bkAge(), title = kind === 'first' ? tx('Mahalaga: i-backup ang records mo', 'Important: back up your records') : !S.meta.bkAt ? tx('Wala ka pang backup', 'You have no backup yet') : a + tx(' araw nang walang backup', ' days without a backup');
  $('pop').innerHTML = `<div class="popcard" role="dialog" aria-modal="true" aria-labelledby="poptitle"><h2 id="poptitle">💾 ${esc(title)}</h2>
  <p>${tx('Walang account ang Kasama, kaya <b>nasa browser na ito lang</b> ang listahan ng tao at payslips. Hindi namin ito maibabalik kapag nawala. Mawawala ang lahat kapag:', 'Kasama has no account, so the list of people and the payslips are <b>only in this browser</b>. We cannot bring them back if they are lost. Everything is lost if:')}</p>
  <div class="prose">${bkRisks()}</div>
  <p>${tx('Ang backup ay isang maliit na file. Itago ito sa labas ng phone: sa Messenger, Google Drive o email.', 'A backup is one small file. Keep it outside the phone: on Messenger, Google Drive or email.')}</p>
  <div class="btns"><button class="primary" data-act="popbk">💾 ${tx('I-backup ngayon', 'Back up now')}</button><button data-act="poplater">${tx('Mamaya na', 'Later')}</button></div>
  <label class="chk small"><input type="checkbox" id="popstop">${tx('Huwag nang ipaalala sa pop-up (makikita mo pa rin ang paalala sa loob ng app)', 'Do not remind me with a pop-up (you will still see the note inside the app)')}</label></div>`;
  $('pop').hidden = false; const b = $('pop').querySelector('button'); if (b) b.focus();
}
function closePop(later) {
  if (!U.pop) return; const stop = $('popstop') && $('popstop').checked;
  S.meta.seen = S.meta.seen || Date.now(); if (stop) S.meta.nopop = true; if (later) S.meta.snz = Date.now() + DAY; save();
  U.pop = null; $('pop').hidden = true; $('pop').innerHTML = ''; try { U.popFocus && U.popFocus.focus && U.popFocus.focus(); } catch (e) {}
}

function slipDoc(s) {
  const w = W(s.wid) || { name: '' + tx('(nabura)','(deleted)') + '', role: '', kind: 'kas' }, c = s.c;
  return `<div class="doc"><h3>PAYSLIP</h3>
  <table><tbody><tr><td>Employer</td><td><b>${esc(S.emp.name)}</b><br>${esc(S.emp.addr)}</td></tr><tr><td>${kindWord(w)}</td><td><b>${esc(w.name)}</b><br>${esc(w.role)}</td></tr><tr><td>${tx(`Panahon ng sahod`,`Pay period`)}</td><td>${fper(s.period)}</td></tr></tbody></table>
  <table style="margin-top:12px"><tbody>
  <tr><td>${tx(`Sahod (basic)`,`Basic pay`)}</td><td class="num">${peso(s.basic)}</td></tr>
  ${s.extra ? `<tr><td>${tx(`Dagdag (overtime, bonus, iba pa)`,`Additions (overtime, bonus, others)`)}</td><td class="num">${peso(s.extra)}</td></tr>` : ''}
  <tr><td>${tx(`<b>Kabuuang kita</b>`,`<b>Gross pay</b>`)}</td><td class="num"><b>${peso(s.basic + s.extra)}</b></td></tr>
  <tr><td>${tx(`Kaltas: SSS`,`Deduction: SSS`)}</td><td class="num">${peso(c.sssEE)}</td></tr><tr><td>${tx(`Kaltas: PhilHealth`,`Deduction: PhilHealth`)}</td><td class="num">${peso(c.phEE)}</td></tr><tr><td>${tx(`Kaltas: Pag-IBIG`,`Deduction: Pag-IBIG`)}</td><td class="num">${peso(c.hEE)}</td></tr>
  ${s.vale ? `<tr><td>${tx(`Kaltas: bale / cash advance (may nakasulat na pahintulot)`,`Deduction: cash advance (with written consent)`)}</td><td class="num">${peso(s.vale)}</td></tr>` : ''}
  <tr class="total"><td>${tx(`IUUWING SAHOD (NET)`,`TAKE-HOME PAY (NET)`)}</td><td class="num">${peso(s.net)}</td></tr></tbody></table>
  <p style="margin-top:12px"><b>${tx(`Ambag ng employer (hindi kinakaltas sa sahod):`,`Employer share (not deducted from pay):`)}</b> SSS ${peso(c.sssER)} + EC ${peso(c.ec)}, PhilHealth ${peso(c.phER)}, Pag-IBIG ${peso(c.hER)}${tx(`. Kabuuan ${peso(c.er)}.`,`. Total ${peso(c.er)}.`)}</p>
  ${s.cov ? '' : '<p>' + tx('Wala pang contributions: hindi pa umaabot ng 1 buwan ang serbisyo sa panahong ito.','No contributions yet: service had not reached 1 month in this period.') + '</p>'}
  <p style="font-size:.85em">${tx(`Para sa manggagawa: puwede mong i-check ang kaltas na ito sa asenso.dunong.org/sahod`, `For the worker: you can check these deductions at asenso.dunong.org/sahod`)}</p>
  <div class="sign"><div>${tx(`Tinanggap ni: `,`Received by: `)}${esc(w.name)}${tx(`<br>Petsa:`,`<br>Date:`)}</div><div>${tx(`Binayaran ni: `,`Paid by: `)}${esc(S.emp.name)}${tx(`<br>Petsa:`,`<br>Date:`)}</div></div></div>`;
}
function slipText(s) {
  const w = W(s.wid) || { name: '', role: '' }, c = s.c, L = [];
  L.push('PAYSLIP - ' + fper(s.period), 'Employer: ' + S.emp.name, kindWord(w) + ': ' + w.name + ' (' + w.role + ')', '', '' + tx('Sahod (basic)','Basic pay') + ': ' + peso(s.basic));
  if (s.extra) L.push(tx('Dagdag: ', 'Additions: ') + peso(s.extra));
  L.push('' + tx('Kaltas SSS: ','Deduction SSS: ') + '' + peso(c.sssEE), '' + tx('Kaltas PhilHealth: ','Deduction PhilHealth: ') + '' + peso(c.phEE), '' + tx('Kaltas Pag-IBIG: ','Deduction Pag-IBIG: ') + '' + peso(c.hEE));
  if (s.vale) L.push('' + tx('Kaltas bale: ','Deduction, cash advance: ') + '' + peso(s.vale));
  L.push('' + tx('IUUWING SAHOD (NET)','TAKE-HOME PAY (NET)') + ': ' + peso(s.net), '', '' + tx('Ambag ng employer','Employer share') + ': SSS ' + peso(c.sssER) + ' + EC ' + peso(c.ec) + ', PhilHealth ' + peso(c.phER) + ', Pag-IBIG ' + peso(c.hER) + ' = ' + peso(c.er));
  L.push('', tx('I-check ang kaltas: asenso.dunong.org/sahod', 'Check the deductions: asenso.dunong.org/sahod'));
  return L.join('\n');
}
/* ---------- huling bayad (final pay) at katibayan ng paglilingkod ---------- */
const WHY = () => ({ agree: tx('Nagpaalam nang may abiso, o nagkasundo', 'Gave notice, or by agreement'), done: tx('Natapos ang kontrata', 'The contract ended'), just: tx('May makatarungang dahilan (Sek. 33 o 34 ng RA 10361)', 'For a just cause (Sec. 33 or 34 of RA 10361)'), unjust: tx('Tinanggal nang walang makatarungang dahilan', 'Dismissed without a just cause'), left: tx('Umalis nang walang makatarungang dahilan', 'Left without a justifiable reason') });
const WHY_EMP = () => ({ agree: tx('Nag-resign', 'Resigned'), done: tx('Natapos ang kontrata', 'The contract ended'), just: tx('Tinanggal ng employer', 'Terminated by the employer') });
function finRows(w) {
  const f = finalPay(w, S.slips, w.fin), rows = [];
  rows.push([tx('Sahod na hindi pa nababayaran', 'Wages not yet paid'), f.unpaid]);
  rows.push([f.eligible ? (w.fin.paid13 ? tx('13th month pay ' + f.year + ' (naibigay na)', '13th month pay ' + f.year + ' (already paid)') : tx('13th month pay ' + f.year + ', hanggang sa huling araw', '13th month pay ' + f.year + ', up to the last day')) : tx('13th month pay (wala pang 1 buwan ang serbisyo)', '13th month pay (under 1 month of service)'), f.th]);
  if (f.indemnity) rows.push([tx('Bayad-pinsala: katumbas ng 15 araw na sahod (Sek. 32)', 'Indemnity: equal to 15 days of wages (Sec. 32)'), f.indemnity]);
  if (f.forfeit) rows.push([tx('Hindi ibibigay: hindi pa bayad na sahod na hanggang 15 araw (Sek. 32)', 'Forfeited: unpaid wages of up to 15 days (Sec. 32)'), -f.forfeit]);
  if (f.other) rows.push([tx('Iba pang dapat bayaran', 'Other amounts due'), f.other]);
  if (f.vale) rows.push([tx('Bale o utang na ibabawas', 'Cash advance or loan deducted'), -f.vale]);
  return { f, rows };
}
function finCalc(w) {
  const { f, rows } = finRows(w), own = w.fin.unpaid != null && r2(w.fin.unpaid) !== f.auto;
  return `<div class="scroll" tabindex="0" role="region" aria-label="${tx('Talahanayan','Table')}"><table><tbody>${rows.map(([k, v]) => `<tr><td>${esc(k)}</td><td class="num">${v < 0 ? '− ' + peso(-v) : peso(v)}</td></tr>`).join('')}
  <tr class="total"><td>${tx('KABUUANG HULING BAYAD', 'TOTAL FINAL PAY')}</td><td class="num">${peso(f.total)}</td></tr></tbody></table></div>
  ${own ? `<p class="small muted">${tx('Kuwenta ng app sa hindi pa bayad na sahod: ', 'The app\'s own figure for unpaid wages: ')}${peso(f.auto)}. ${tx('Burahin ang laman ng kahon para ito ang gamitin.', 'Clear the box to use it.')}</p>` : ''}`;
}
function finCard(w) {
  const f = w.fin || (w.fin = FIN0()), kas = w.kind === 'kas', opts = kas ? WHY() : WHY_EMP(), en = pd(w.end), y = en.getFullYear();
  if (!opts[f.why]) f.why = 'agree';
  return `<div class="card" id="finalpay"><h3>${tx('Huling bayad kay ', 'Final pay for ')}${esc(w.name)}</h3>
  <p class="small muted">${tx('Huling araw: ', 'Last day: ')}${fdate(en)}. ${kas ? tx('Hindi puwedeng ipitin ang sahod ng kasambahay, kaya ibigay ang huling bayad sa mismong pag-alis.', 'A kasambahay\'s wages may not be withheld, so give the final pay on the day of leaving.') : tx('Dapat maibigay ang huling bayad ng empleyado sa loob ng 30 araw mula sa pag-alis (DOLE Labor Advisory 06-20).', 'An employee\'s final pay must be released within 30 days of leaving (DOLE Labor Advisory 06-20).')}</p>
  <div class="grid">
  <label>${tx('Dahilan ng pag-alis', 'Reason for leaving')}<select id="f-why">${Object.keys(opts).map(k => `<option value="${k}" ${f.why === k ? 'selected' : ''}>${esc(opts[k])}</option>`).join('')}</select></label>
  <label>${tx('Sahod na hindi pa nababayaran (₱)', 'Wages not yet paid (₱)')}<input id="f-unpaid" type="number" min="0" step="0.01" inputmode="decimal" value="${f.unpaid == null ? '' : f.unpaid}" placeholder="${finalPay(w, S.slips, f).auto}"></label>
  <label>${tx('Iba pang dapat bayaran (₱)', 'Other amounts due (₱)')}<input id="f-other" type="number" min="0" step="0.01" inputmode="decimal" value="${f.other || ''}"></label>
  <label>${tx('Bale o utang na ibabawas (₱)', 'Cash advance or loan to deduct (₱)')}<input id="f-vale" type="number" min="0" step="0.01" inputmode="decimal" value="${f.vale || ''}"></label>
  <label>${tx('Tungkol sa kanyang trabaho (para sa katibayan, opsyonal)', 'About their work (for the certificate, optional)')}<input id="f-perf" maxlength="200" value="${esc(f.perf)}" placeholder="${tx('Hal. Masipag at mapagkakatiwalaan.', 'E.g. Hardworking and trustworthy.')}"></label></div>
  <label class="chk"><input type="checkbox" id="f-paid13" ${f.paid13 ? 'checked' : ''}>${tx('Naibigay na ang 13th month pay niya para sa ' + y, 'Their 13th month pay for ' + y + ' has already been paid')}</label>
  ${kas && f.why === 'left' ? `<label class="chk"><input type="checkbox" id="f-forfeit" ${f.forfeit ? 'checked' : ''}>${tx('Huwag ibigay ang hindi pa bayad na sahod na hanggang 15 araw (pinapayagan ng Sek. 32, hindi sapilitan)', 'Do not pay unpaid wages of up to 15 days (allowed by Sec. 32, not required)')}</label>` : ''}
  <div id="f-calc">${finCalc(w)}</div>
  <label class="chk"><input type="checkbox" data-paid="fin|${w.id}" ${S.paid['fin|' + w.id] ? 'checked' : ''}>${tx('Naibigay na ang huling bayad', 'The final pay has been given')}</label>
  <div class="btns"><button class="primary" data-act="printfin">${tx('I-print ang pahayag ng huling bayad', 'Print the final pay statement')}</button><button data-act="copyfin">${tx('Kopyahin bilang text', 'Copy as text')}</button><button data-act="printcoe">${tx('I-print ang katibayan ng paglilingkod', 'Print the certificate of employment')}</button></div>
  <p class="small muted">${kas ? tx('Ang sahod na hindi pa bayad ay galing sa payslips na hindi pa namamarkahang bayad at sa naka-prorate na huling buwan. Ang 13th month pay ay kabuuang basic na sahod sa taon hanggang sa huling araw, hinati sa 12. Hindi napapalitan ng pera ang hindi nagamit na leave ng kasambahay (Sek. 29). Kapag humingi siya ng katibayan ng paglilingkod, ibigay sa loob ng 5 araw (Sek. 35). I-report din sa SSS, PhilHealth at Pag-IBIG na umalis na siya. <a href="/guides/pag-alis-ng-kasambahay-huling-sahod/">Basahin ang gabay</a>.', 'Unpaid wages come from payslips not yet marked as paid and from the prorated last month. 13th month pay is the total basic wage for the year up to the last day, divided by 12. A kasambahay\'s unused leave is not convertible to cash (Sec. 29). If they ask for a certificate of employment, give it within 5 days (Sec. 35). Also report the separation to SSS, PhilHealth and Pag-IBIG. <a href="/guides/en/kasambahay-final-pay-and-termination/">Read the guide</a>.') : tx('Ang sahod na hindi pa bayad ay galing sa payslips na hindi pa namamarkahang bayad at sa naka-prorate na huling buwan. Hindi kinukuwenta rito ang separation pay, ang bayad sa hindi nagamit na leave at ang tax: ilagay sa Iba pang dapat bayaran kung mayroon. Ibigay ang certificate of employment sa loob ng 3 araw mula sa paghingi. I-report din sa SSS, PhilHealth at Pag-IBIG na umalis na siya.', 'Unpaid wages come from payslips not yet marked as paid and from the prorated last month. Separation pay, unused leave pay and tax are not computed here: enter them under Other amounts due if any. Give the certificate of employment within 3 days of a request. Also report the separation to SSS, PhilHealth and Pag-IBIG.')}</p></div>`;
}
function finDoc(w) {
  const { f, rows } = finRows(w), opts = w.kind === 'kas' ? WHY() : WHY_EMP();
  return `<div class="doc"><h3>${tx('PAHAYAG NG HULING BAYAD', 'FINAL PAY STATEMENT')}</h3>
  <table><tbody><tr><td>Employer</td><td><b>${esc(S.emp.name)}</b><br>${esc(S.emp.addr)}</td></tr><tr><td>${kindWord(w)}</td><td><b>${esc(w.name)}</b><br>${esc(w.role)}</td></tr>
  <tr><td>${tx('Panahon ng paglilingkod', 'Period of service')}</td><td>${fdate(pd(w.start))} ${tx('hanggang', 'to')} ${fdate(pd(w.end))}</td></tr><tr><td>${tx('Dahilan ng pag-alis', 'Reason for leaving')}</td><td>${esc(opts[w.fin.why] || '')}</td></tr></tbody></table>
  <table style="margin-top:12px"><tbody>${rows.map(([k, v]) => `<tr><td>${esc(k)}</td><td class="num">${v < 0 ? '− ' + peso(-v) : peso(v)}</td></tr>`).join('')}
  <tr class="total"><td>${tx('KABUUANG HULING BAYAD', 'TOTAL FINAL PAY')}</td><td class="num">${peso(f.total)}</td></tr></tbody></table>
  <p style="margin-top:12px">${tx('Tinanggap ko ang kabuuang halagang nakasaad sa itaas.', 'I received the total amount stated above.')}</p>
  <div class="sign"><div>${tx(`Tinanggap ni: `,`Received by: `)}${esc(w.name)}${tx(`<br>Petsa:`,`<br>Date:`)}</div><div>${tx(`Binayaran ni: `,`Paid by: `)}${esc(S.emp.name)}${tx(`<br>Petsa:`,`<br>Date:`)}</div></div></div>`;
}
function finText(w) {
  const { f, rows } = finRows(w), L = [tx('PAHAYAG NG HULING BAYAD', 'FINAL PAY STATEMENT'), 'Employer: ' + S.emp.name, kindWord(w) + ': ' + w.name + ' (' + w.role + ')', tx('Paglilingkod: ', 'Service: ') + fdate(pd(w.start)) + tx(' hanggang ', ' to ') + fdate(pd(w.end)), ''];
  rows.forEach(([k, v]) => L.push(k + ': ' + (v < 0 ? '- ' + peso(-v) : peso(v))));
  L.push(tx('KABUUANG HULING BAYAD', 'TOTAL FINAL PAY') + ': ' + peso(f.total));
  return L.join('\n');
}
function coeDoc(w) {
  const e = S.emp, perf = (w.fin && w.fin.perf || '').trim();
  return `<div class="doc"><h3>${tx('KATIBAYAN NG PAGLILINGKOD', 'CERTIFICATE OF EMPLOYMENT')}</h3>
  <p>${tx('Pinatutunayan nito na si', 'This is to certify that')} <b>${esc(w.name)}</b> ${tx('ay naglingkod bilang', 'worked as')} ${esc(w.role)} ${tx(w.kind === 'kas' ? '(kasambahay) kay' : 'sa', w.kind === 'kas' ? '(kasambahay) for' : 'at')} <b>${esc(e.name)}</b>${e.addr ? ', ' + esc(e.addr) + ',' : ''} ${tx('mula', 'from')} ${fdate(pd(w.start))} ${tx('hanggang', 'to')} ${fdate(pd(w.end))}.</p>
  ${perf ? `<p>${esc(perf)}</p>` : ''}
  <p>${tx('Ibinibigay ang katibayang ito sa kanyang kahilingan, para sa anumang legal na layunin.', 'This certificate is issued at their request, for whatever lawful purpose it may serve.')}</p>
  <p>${tx('Nilagdaan ngayong ______________________ sa ', 'Signed on ______________________ at ')}${esc(e.addr || '________________')}.</p>
  <div class="sign"><div>${esc(e.name)}<br>Employer</div><div>${tx('Contact number', 'Contact number')}</div></div></div>`;
}
function finRead(w) {
  const g = id => $(id), f = w.fin || (w.fin = FIN0());
  if (g('f-why')) f.why = g('f-why').value;
  if (g('f-unpaid')) f.unpaid = g('f-unpaid').value.trim() === '' ? null : amount(g('f-unpaid').value);
  if (g('f-other')) f.other = amount(g('f-other').value);
  if (g('f-vale')) f.vale = amount(g('f-vale').value);
  if (g('f-perf')) f.perf = g('f-perf').value.slice(0, 200);
  if (g('f-paid13')) f.paid13 = g('f-paid13').checked;
  f.forfeit = g('f-forfeit') ? g('f-forfeit').checked : false;
}

function calcBox() {
  const w = W(U.wid); if (!w) return '';
  const basic = amount($('s-basic').value), extra = amount($('s-extra').value), vale = amount($('s-vale').value), cov = $('s-cov').checked;
  const c = cov ? contrib(w.kind, w.wage) : ZERO, net = r2(basic + extra - c.ee - vale);
  return `<div class="scroll" tabindex="0" role="region" aria-label="${tx('Talahanayan','Table')}"><table><tbody>
  <tr>${tx(`<td>Kabuuang kita</td>`,`<td>Gross pay</td>`)}<td class="num">${peso(basic + extra)}</td></tr>
  <tr><td>${tx(`Kaltas: SSS`,`Deduction: SSS`)}</td><td class="num">${peso(c.sssEE)}</td></tr><tr><td>${tx(`Kaltas: PhilHealth`,`Deduction: PhilHealth`)}</td><td class="num">${peso(c.phEE)}</td></tr><tr><td>${tx(`Kaltas: Pag-IBIG`,`Deduction: Pag-IBIG`)}</td><td class="num">${peso(c.hEE)}</td></tr>
  ${vale ? `<tr><td>${tx(`Kaltas: bale</td>`,`Deduction: cash advance</td>`)}<td class="num">${peso(vale)}</td></tr>` : ''}
  <tr class="total"><td>${tx(`Iuuwing sahod (net)`,`Take-home pay (net)`)}</td><td class="num">${peso(net)}</td></tr>
  <tr><td class="muted">${tx(`Ambag ng employer`,`Employer share`)}: SSS ${peso(c.sssER + c.ec)}, PhilHealth ${peso(c.phER)}, Pag-IBIG ${peso(c.hER)}</td><td class="num muted">${peso(c.er)}</td></tr>
  <tr><td class="muted">${tx(`Kabuuang gastos ng employer`,`Total cost to the employer`)}</td><td class="num"><b>${peso(basic + extra + c.er)}</b></td></tr></tbody></table></div>
  ${net < 0 ? '<p class="note warn small">' + tx('Negative ang net. Bawasan ang bale.','Net pay is negative. Reduce the cash advance.') + '</p>' : ''}`;
}
function vSahod() {
  if (!W(U.wid)) U.wid = S.workers[0] ? S.workers[0].id : null;
  const w = W(U.wid), p = U.period;
  let top = '<p class="muted">' + tx('Magdagdag muna ng tao sa Tao.','Add a person under People first.') + '</p>';
  if (w) {
    const ex = S.slips.find(x => x.wid === w.id && x.period === p), works = worksIn(w, p), cov = ex ? ex.cov : covered(w, p);
    top = `<div class="card"><div class="grid">
    ${tx(`<label>Para kay<select`,`<label>For<select`)} id="s-wid">${S.workers.map(x => `<option value="${x.id}" ${x.id === w.id ? 'selected' : ''}>${esc(x.name)}</option>`).join('')}</select></label>
    ${tx(`<label>Buwan<input`,`<label>Month<input`)} id="s-period" type="month" pattern="\\d{4}-\\d{2}" placeholder="2026-12" value="${p}"></label>
    <label>${tx(`Sahod na binayaran ngayong buwan (₱)`,`Wage paid this month (₱)`)}<input id="s-basic" type="number" min="0" step="0.01" inputmode="decimal" value="${ex ? ex.basic : basicFor(w, p)}"></label>
    <label>${tx(`Dagdag: overtime, bonus (₱)`,`Additions: overtime, bonus (₱)`)}<input id="s-extra" type="number" min="0" step="0.01" inputmode="decimal" value="${ex ? ex.extra : 0}"></label>
    <label>${tx(`Bale / cash advance na ibabawas (₱)`,`Cash advance to deduct (₱)`)}<input id="s-vale" type="number" min="0" step="0.01" inputmode="decimal" value="${ex ? ex.vale : 0}"></label></div>
    <label class="chk"><input type="checkbox" id="s-cov" ${cov ? 'checked' : ''}>${tx(`Isama ang SSS, PhilHealth at Pag-IBIG ngayong buwan`,`Include SSS, PhilHealth and Pag-IBIG this month`)}</label>
    ${!works ? (w.end && pd(w.end) < pd(p + '-01') ? tx('<p class="note warn small">Umalis na si ' + esc(w.name) + ' bago ang buwang ito.</p>', '<p class="note warn small">' + esc(w.name) + ' had already left before this month.</p>') : tx('<p class="note warn small">Hindi pa nagsisimula si ' + esc(w.name) + ' sa buwang ito.</p>', '<p class="note warn small">' + esc(w.name) + ' has not started yet in this month.</p>')) : ''}
    ${works && w.end && ym(pd(w.end)) === p ? '<p class="small muted">' + tx('Huling buwan: naka-prorate ang sahod hanggang sa huling araw (' + fdate(pd(w.end)) + '). Palitan kung iba ang usapan.', 'Last month: the wage is prorated up to the last day (' + fdate(pd(w.end)) + '). Change it if you agreed otherwise.') + '</p>' : ''}
    ${works && w.kind === 'kas' && !covered(w, p) ? '<p class="note small">' + tx('Wala pang 1 buwan ang serbisyo sa katapusan ng buwang ito, kaya hindi pa mandatory ang contributions. I-check ang kahon kung gusto nang simulan.','Service is under 1 month at the end of this month, so contributions are not yet mandatory. Tick the box if you want to start now.') + '</p>' : ''}
    ${works && ym(pd(w.start)) === p ? '<p class="small muted">' + tx('Unang buwan: naka-prorate ang sahod ayon sa araw mula nang magsimula. Palitan kung iba ang usapan.','First month: the wage is prorated by the days since the start date. Change it if you agreed otherwise.') + '</p>' : ''}
    <div id="s-calc"></div>
    <p class="small muted">${tx(`Nakabase ang contributions sa buwanang sahod na ${peso(w.wage)}. Ang bale ay puwede lang ibawas kung may nakasulat na pahintulot ng kasambahay.`,`Contributions are based on the monthly wage of ${peso(w.wage)}. A cash advance may be deducted only with the written consent of the kasambahay.`)}</p>
    <div class="btns"><button class="primary" data-act="saveslip">${ex ? '' + tx('I-update ang payslip','Update payslip') + '' : '' + tx('I-save ang payslip','Save payslip') + ''}</button></div></div>`;
  }
  const v = U.view && S.slips.find(s => s.id === U.view);
  const hist = S.slips.slice().sort((a, b) => b.period.localeCompare(a.period)).map(s => { const x = W(s.wid);
    return `<div class="item"><div><b>${esc(x ? x.name : '' + tx('(nabura)','(deleted)') + '')}</b> <span class="small muted">${fper(s.period)}</span> <span class="pill ${s.paid ? 'ok' : 'warn'}">${s.paid ? tx('Bayad na', 'Paid') : '' + tx('Hindi pa bayad','Not yet paid') + ''}</span></div><div class="num"><b>${peso(s.net)}</b></div>
    <div class="btns" style="grid-column:1/-1"><button data-act="view" data-id="${s.id}"${tx(`>Tingnan</button>`,`>View</button>`)}<button data-act="paid" data-id="${s.id}">${s.paid ? '' + tx('Ibalik sa hindi bayad','Mark as unpaid') + '' : '' + tx('Markahang bayad','Mark as paid') + ''}</button><button class="danger" data-act="dels" data-id="${s.id}">${U.arm === 's' + s.id ? tx('Sigurado?', 'Sure?') : tx('Burahin', 'Delete')}</button></div></div>`; }).join('');
  $('v-sahod').innerHTML = `${tx(`<h2>Sahod at payslip</h2>`,`<h2>Pay and payslips</h2>`)}${top}${w && w.end ? finCard(w) : ''}
  ${v ? `<div class="card" id="slipview"><div class="row"><h3>Payslip</h3><div class="btns"><button data-act="printslip"${tx(`>I-print</button>`,`>Print</button>`)}<button data-act="copyslip"${tx(`>Kopyahin bilang text</button>`,`>Copy as text</button>`)}<button data-act="closeview"${tx(`>Isara</button>`,`>Close</button>`)}</div></div>${slipDoc(v)}</div>` : ''}
  <div class="card"><h3>${tx(`Naka-save na payslips`,`Saved payslips`)}</h3><div class="list">${hist || '<p class="muted">' + tx('Wala pa.','None yet.') + '</p>'}</div><p class="small muted">${tx(`Itago ang kopya ng payslips nang 3 taon.`,`Keep copies of payslips for 3 years.`)}</p></div>`;
  if (w) $('s-calc').innerHTML = calcBox();
}

function vBayarin() {
  const rs = reminders(), y = today().getFullYear();
  const rows = S.workers.map(w => { const t = thirteenth(w, S.slips, y, U.est);
    return `<tr><td><b>${esc(w.name)}</b></td><td class="num">${peso(t.saved)}</td><td class="num">${U.est ? peso(t.est) : '-'}</td><td class="num"><b>${peso(t.amount)}</b></td></tr>`; }).join('');
  $('v-bayarin').innerHTML = `${tx(`<h2>Bayarin at due dates</h2>`,`<h2>Dues and due dates</h2>`)}
  <div class="card"><div class="list">${rs.map(remHtml).join('') || '<p class="muted">' + tx('Wala pang bayarin. Magdagdag ng tao sa Tao.','No dues yet. Add a person under People.') + '</p>'}</div>
  <p class="small muted">${tx(`Kapag Sabado o Linggo ang deadline, inilipat na ito sa kasunod na Lunes. Hindi kasama ang holidays, kaya i-check kung may pasok. Kasama sa halaga ang kaltas sa manggagawa at ambag ng employer. Bago ang schedule ng Pag-IBIG mula Agosto 2026 (Circular 499-2026): mas maaga na ito, at online na ang hulog sa Virtual Pag-IBIG for Employers (eSRS).`,`A deadline that falls on a Saturday or Sunday is moved to the following Monday. Holidays are not counted, so check whether offices are open. Amounts include the deduction from the worker and the employer share. Pag-IBIG has a new schedule from August 2026 (Circular 499-2026): it is earlier now, and remittances go online through Virtual Pag-IBIG for Employers (eSRS).`)}</p></div>
  <div class="card"><div class="row"><h3>13th month pay ${y}</h3><label class="chk small"><input type="checkbox" id="b-est" ${U.est ? 'checked' : ''}>${tx(`Isama ang tantiya sa buwang walang payslip`,`Include an estimate for months without a payslip`)}</label></div>
  <div class="scroll" tabindex="0" role="region" aria-label="${tx('Talahanayan','Table')}"><table><thead><tr>${tx(`<th>Tao</th>`,`<th>Person</th>`)}<th class="num">${tx(`Basic mula sa payslips`,`Basic pay from payslips`)}</th><th class="num"${tx(`>Tantiya</th>`,`>Estimate</th>`)}<th class="num">13th month</th></tr></thead><tbody>${rows || '<tr><td colspan="4" class="muted">' + tx('Wala pang nakalista.','No one listed yet.') + '</td></tr>'}</tbody></table></div>
  <p class="small muted">${tx(`Kuwenta: kabuuang basic na sahod na kinita sa taon, hinati sa 12. May karapatan dito ang kasambahay na nakapagserbisyo nang hindi bababa sa 1 buwan. Ibigay nang hindi lalampas sa Disyembre 24, o sa pag-alis kung aalis bago matapos ang taon.`,`Formula: total basic pay earned in the year, divided by 12. A kasambahay who has served at least 1 month is entitled to it. Pay it on or before December 24, or on leaving if the worker leaves before the year ends.`)}</p></div>`;
}

function contractDoc() {
  const w = W($('k-wid') ? $('k-wid').value : U.wid) || S.workers.find(x => x.kind === 'kas'); if (!w) return '';
  const g = id => ($(id) ? $(id).value.trim() : '') || '________________', e = S.emp, low = w.wage < RATES.kasLine;
  if (LANG === 'en') return contractEn(w, g, e, low);
  return `<div class="doc"><h3>KONTRATA SA PAGLILINGKOD</h3>
  <p>Ang kasunduang ito ay ginawa sa pagitan ni <b>${esc(e.name)}</b>, nakatira sa ${esc(e.addr || '________________')} (ang <b>Employer</b>), at ni <b>${esc(w.name)}</b>, nasa hustong gulang, na may permanenteng tirahan sa ${esc(g('k-addr'))} (ang <b>Kasambahay</b>), alinsunod sa Republic Act No. 10361 o Batas Kasambahay.</p>
  <p><b>1. Tungkulin.</b> Maglilingkod ang Kasambahay bilang ${esc(w.role)} na may sumusunod na gawain: ${esc(g('k-duties'))}.</p>
  <p><b>2. Tagal ng kontrata.</b> Magsisimula sa ${fdate(pd(w.start))} at tatagal nang ${esc(g('k-term'))}. Maaari itong i-renew kung pareho silang sang-ayon.</p>
  <p><b>3. Sahod.</b> ${peso(w.wage)} kada buwan, babayaran nang cash at direkta sa Kasambahay ${esc(g('k-payday'))}, at hindi bababa sa isang beses kada buwan. Magbibigay ang Employer ng payslip sa bawat bayad.</p>
  <p><b>4. Kaltas.</b> Walang ibabawas sa sahod maliban sa itinatakda ng batas${low ? '' : ' (bahagi ng Kasambahay sa SSS, PhilHealth at Pag-IBIG)'} at sa may nakasulat na pahintulot ng Kasambahay.${low ? ' Dahil mas mababa sa ₱5,000 ang buwanang sahod, sagot ng Employer ang buong contributions.' : ''}</p>
  <p><b>5. Oras ng pahinga.</b> May kabuuang hindi bababa sa walong (8) oras na pahinga araw-araw at dalawampu't apat (24) na oras na tuloy-tuloy na pahinga kada linggo. Araw ng pahinga: ${esc(g('k-rest'))}.</p>
  <p><b>6. Leave.</b> Pagkatapos ng ${tx(`isang (1) taon`,`one (1) year`)} ng serbisyo, may limang (5) araw na service incentive leave na may bayad kada taon.</p>
  <p><b>7. 13th month pay.</b> Ibibigay nang hindi lalampas sa Disyembre 24 ng bawat taon, katumbas ng 1/12 ng kabuuang basic na sahod sa loob ng taon.</p>
  <p><b>8. SSS, PhilHealth at Pag-IBIG.</b> Irerehistro at ihuhulog ng Employer ang contributions ng Kasambahay pagkatapos ng isang (1) buwan ng serbisyo.</p>
  <p><b>9. Tirahan, pagkain at tulong-medikal.</b> ${w.liveIn ? 'Stay-in ang Kasambahay. ' : 'Stay-out ang Kasambahay. '}Magbibigay ang Employer nang libre ng hindi bababa sa tatlong (3) sapat na kainan kada araw${w.liveIn ? ', makatao at maayos na tulugan,' : ''} at nararapat na pahinga at tulong kapag nagkasakit o nasaktan habang naglilingkod. Hindi ito ibabawas sa sahod.</p>
  <p><b>10. Dignidad at privacy.</b> Igagalang ang pagkatao at privacy ng Kasambahay. Malaya siyang makipag-ugnayan sa pamilya sa oras ng pahinga, at bibigyan ng pagkakataong makapag-aral kung nais niya.</p>
  <p><b>11. Gastos sa pagpunta.</b> Sagot ng Employer ang gastos sa pagpunta ng Kasambahay mula sa pinanggalingan. Walang recruitment fee na sisingilin sa Kasambahay.</p>
  <p><b>12. Utang o bale.</b> ${esc(g('k-loan'))}</p>
  <p><b>13. Pagwawakas.</b> Maaaring wakasan ng alinmang panig ang kontrata batay sa mga dahilang nakasaad sa Seksyon 33 at 34 ng RA 10361. Kung walang takdang tagal ang serbisyo, magbibigay ng abiso limang (5) araw bago ang pag-alis o pagpapaalis. Susundin ang Seksyon 32 tungkol sa bayad-pinsala kapag winakasan ang kontrata nang walang makatarungang dahilan.</p>
  <p><b>14. Hindi pagkakasundo.</b> Idudulog muna sa pinakamalapit na tanggapan ng DOLE para sa pag-aayos.</p>
  <p><b>15. Iba pang kasunduan.</b> ${esc(g('k-other'))}</p>
  <p>Nilagdaan sa ${esc(e.addr || '________________')} ngayong ______________________. Tatlong kopya: isa sa Employer, isa sa Kasambahay, at isa para sa barangay.</p>
  <div class="sign"><div>${esc(e.name)}<br>Employer</div><div>${esc(w.name)}<br>Kasambahay</div></div>
  <div class="sign">${tx(`<div>Saksi</div><div>Saksi</div>`,`<div>Witness</div><div>Witness</div>`)}</div></div>`;
}
function contractEn(w, g, e, low) {
  return `<div class="doc"><h3>EMPLOYMENT CONTRACT FOR A DOMESTIC WORKER</h3>
  <p>This agreement is made between <b>${esc(e.name)}</b>, residing at ${esc(e.addr || '________________')} (the <b>Employer</b>), and <b>${esc(w.name)}</b>, of legal age, with permanent address at ${esc(g('k-addr'))} (the <b>Kasambahay</b>), under Republic Act No. 10361, the Batas Kasambahay.</p>
  <p><b>1. Duties.</b> The Kasambahay will serve as ${esc(w.role)} with the following duties: ${esc(g('k-duties'))}.</p>
  <p><b>2. Term.</b> The contract starts on ${fdate(pd(w.start))} and runs for ${esc(g('k-term'))}. It may be renewed if both parties agree.</p>
  <p><b>3. Wage.</b> ${peso(w.wage)} a month, paid in cash directly to the Kasambahay ${esc(g('k-payday'))}, and at least once a month. The Employer will give a payslip with every payment.</p>
  <p><b>4. Deductions.</b> Nothing will be deducted from the wage except what the law requires${low ? '' : ' (the share of the Kasambahay in SSS, PhilHealth and Pag-IBIG)'} and what the Kasambahay has agreed to in writing.${low ? ' Because the monthly wage is below ₱5,000, the Employer pays all contributions.' : ''}</p>
  <p><b>5. Rest.</b> The Kasambahay is entitled to a total of at least eight (8) hours of rest every day and twenty-four (24) consecutive hours of rest every week. Rest day: ${esc(g('k-rest'))}.</p>
  <p><b>6. Leave.</b> After one (1) year of service, five (5) days of paid service incentive leave every year.</p>
  <p><b>7. 13th month pay.</b> Paid on or before December 24 of every year, equal to 1/12 of the total basic wage earned in the year.</p>
  <p><b>8. SSS, PhilHealth and Pag-IBIG.</b> The Employer will register the Kasambahay and remit contributions after one (1) month of service.</p>
  <p><b>9. Board, lodging and medical help.</b> ${w.liveIn ? 'The Kasambahay stays in. ' : 'The Kasambahay stays out. '}The Employer will provide, free of charge, at least three (3) adequate meals a day${w.liveIn ? ', humane sleeping arrangements,' : ''} and appropriate rest and help in case of illness or injury sustained during service. These will not be deducted from the wage.</p>
  <p><b>10. Dignity and privacy.</b> The person and privacy of the Kasambahay will be respected. The Kasambahay may communicate with family during free time and will be given the chance to study if desired.</p>
  <p><b>11. Deployment expenses.</b> The Employer pays the cost of bringing the Kasambahay from the place of origin. No recruitment fee will be charged to the Kasambahay.</p>
  <p><b>12. Loans or advances.</b> ${esc(g('k-loan'))}</p>
  <p><b>13. Termination.</b> Either party may end the contract for the causes stated in Sections 33 and 34 of RA 10361. If the service has no fixed term, five (5) days of notice will be given before leaving or dismissal. Section 32 on indemnity applies when the contract is ended without just cause.</p>
  <p><b>14. Disputes.</b> Any dispute will first be brought to the nearest DOLE office for settlement.</p>
  <p><b>15. Other agreements.</b> ${esc(g('k-other'))}</p>
  <p>Signed at ${esc(e.addr || '________________')} on ______________________. Three copies: one for the Employer, one for the Kasambahay, and one for the barangay.</p>
  <div class="sign"><div>${esc(e.name)}<br>Employer</div><div>${esc(w.name)}<br>Kasambahay</div></div>
  <div class="sign"><div>Witness</div><div>Witness</div></div></div>`;
}
function vKontrata() {
  const ks = S.workers.filter(w => w.kind === 'kas');
  if (!ks.length) { $('v-kontrata').innerHTML = '' + tx('<h2>Kontrata sa Paglilingkod</h2>','<h2>Employment contract</h2>') + '<p class="muted">' + tx('Magdagdag muna ng kasambahay sa Tao.','Add a kasambahay under People first.') + '</p>'; return; }
  $('v-kontrata').innerHTML = `${tx(`<h2>Kontrata sa Paglilingkod</h2>`,`<h2>Employment contract</h2>`)}
  <div class="card"><div class="grid">
  <label>Kasambahay<select id="k-wid">${ks.map(w => `<option value="${w.id}">${esc(w.name)}</option>`).join('')}</select></label>
  <label>${tx(`Permanenteng address ng kasambahay`,`Permanent address of the kasambahay`)}<input id="k-addr"></label>
  ${tx(`<label>Gawain<input`,`<label>Duties<input`)} id="k-duties" value="${tx(`paglilinis ng bahay, paglalaba, pagluluto at pag-aalaga ng bata`,`house cleaning, laundry, cooking and child care`)}"></label>
  ${tx(`<label>Tagal<input`,`<label>Term<input`)} id="k-term" value="${tx(`isang (1) taon`,`one (1) year`)}"></label>
  ${tx(`<label>Araw ng sahod<input`,`<label>Payday<input`)} id="k-payday" value="${tx(`tuwing katapusan ng buwan`,`at the end of every month`)}"></label>
  ${tx(`<label>Araw ng pahinga<input`,`<label>Rest day<input`)} id="k-rest" ${tx(`value="Linggo"`,`value="Sunday"`)}></label>
  ${tx(`<label>Utang o bale<input`,`<label>Loans or advances<input`)} id="k-loan" value="${tx(`Wala sa oras ng pagpirma.`,`None at the time of signing.`)}"></label>
  ${tx(`<label>Iba pang kasunduan<input`,`<label>Other agreements<input`)} id="k-other" ${tx(`value="Wala."`,`value="None."`)}></label></div>
  <div class="btns"><button data-act="printk"${tx(`>I-print</button>`,`>Print</button>`)}<button data-act="copyk"${tx(`>Kopyahin bilang text</button>`,`>Copy as text</button>`)}</div>
  <p class="small muted">${tx(`Draft ito na sumusunod sa mga hinihingi ng Seksyon 11 ng RA 10361. Dapat nasa wikang naiintindihan ng dalawang panig. May opisyal na standard form ang DOLE, at ang employer ang magrerehistro ng kasambahay sa barangay.`,`This is a draft that follows what Section 11 of RA 10361 requires. It must be in a language both parties understand. DOLE has an official standard form, and the employer registers the kasambahay with the barangay.`)}</p></div>
  <div id="k-doc"></div>`;
  $('k-doc').innerHTML = contractDoc();
}

function vGabay() {
  const mw = minWage(S.emp.region, today());
  $('v-gabay').innerHTML = `${tx(`<h2>Gabay</h2>`,`<h2>Guide</h2>`)}
  <div class="card prose"><h3>${tx(`Kasama para sa employer, Sahod para sa empleyado`, `Kasama for the employer, Sahod for the employee`)}</h3>
  <p>${tx(`Magkapareha ang dalawang app at iisang rates file ang binabasa nila (huling sinuri: ${RATES.asOf}), kaya pareho ang lalabas na kaltas sa dalawa.`, `The two apps are a pair and read one rates file (last checked: ${RATES.asOf}), so both show the same deductions.`)}</p><ul>
  <li>${tx(`<b>Kasama</b> (ito): para sa nagpapasahod. Listahan ng tao, payslip, hulog ng employer, due dates at kontrata.`, `<b>Kasama</b> (this app): for whoever pays the wages. A list of people, payslips, the employer share, due dates and a contract.`)}</li>
  <li>${tx(`<b><a href="/sahod/">Sahod</a></b>: para sa empleyado. Take-home pay kasama ang withholding tax, 13th month pay at tax nito, at Pag-IBIG MP2. Walang sine-save.`, `<b><a href="/sahod/">Sahod</a></b>: for the employee. Take-home pay with withholding tax, 13th month pay and its tax, and Pag-IBIG MP2. Nothing is saved.`)}</li></ul>
  <p class="small muted">${tx(`Puwedeng i-check ng manggagawa ang kaltas sa payslip niya sa <a href="/sahod/#kontribusyon">Sahod › Kontribusyon</a>.`, `A worker can check the deductions on their payslip in <a href="/sahod/#contributions">Sahod › Contributions</a>.`)}</p></div>
  <div class="card prose" id="mga-gabay"><h3>${tx(`Mga gabay na may sanggunian`,`Guides with references`)}</h3><ul><li>${tx(`<a href="/guides/paano-magpasahod-ng-kasambahay/">Paano magpasahod ng kasambahay nang tama</a>`, `<a href="/guides/en/how-to-pay-a-kasambahay/">How to pay a kasambahay correctly</a>`)}</li><li>${tx(`<a href="/guides/sss-philhealth-pag-ibig-ng-kasambahay/">SSS, PhilHealth at Pag-IBIG ng kasambahay: magkano at kailan</a>`, `<a href="/guides/en/kasambahay-sss-philhealth-pag-ibig-contributions/">SSS, PhilHealth and Pag-IBIG for a kasambahay: how much and when</a>`)}</li><li>${tx(`<a href="/guides/minimum-wage-ng-kasambahay/">Minimum na sahod ng kasambahay sa bawat rehiyon</a>`, `<a href="/guides/en/kasambahay-minimum-wage-by-region/">Kasambahay minimum wage in every region</a>`)}</li><li>${tx(`<a href="/guides/kontrata-ng-kasambahay/">Kontrata ng kasambahay: ano ang dapat nakasulat</a>`, `<a href="/guides/en/kasambahay-employment-contract/">Kasambahay contract: what it must say</a>`)}</li><li>${tx(`<a href="/guides/pag-alis-ng-kasambahay-huling-sahod/">Pag-alis ng kasambahay: abiso, huling sahod at 13th month pay</a>`, `<a href="/guides/en/kasambahay-final-pay-and-termination/">When a kasambahay leaves: notice, final pay and 13th month pay</a>`)}</li></ul></div>
  <div class="card prose"><h3>${tx(`Ano ang dapat matanggap ng kasambahay`,`What a kasambahay must receive`)}</h3><ul>
  <li>${tx(`Sahod na hindi bababa sa minimum ng rehiyon`,`A wage not below the regional minimum`)}${mw && mw.cur ? tx(' (' + peso(mw.cur.v) + ' sa ' + esc(mw.name) + ')', ' (' + peso(mw.cur.v) + ' in ' + esc(mw.name) + ')') : ''}${tx(`, bayad nang cash kahit isang beses kada buwan, may payslip.`,`, paid in cash at least once a month, with a payslip.`)}</li>
  ${tx(`<li>SSS, PhilHealth at Pag-IBIG pagkatapos ng 1 buwang serbisyo.</li>`,`<li>SSS, PhilHealth and Pag-IBIG after 1 month of service.</li>`)}
  <li>${tx(`13th month pay bago mag-Disyembre 24.`,`13th month pay on or before December 24.`)}</li>
  <li>${tx(`8 oras na pahinga araw-araw at 24 oras na tuloy-tuloy kada linggo.`,`8 hours of rest every day and 24 straight hours every week.`)}</li>
  <li>${tx(`5 araw na leave na may bayad kada taon pagkatapos ng 1 taon.`,`5 days of paid leave a year after 1 year.`)}</li>
  <li>${tx(`Libreng pagkain, maayos na tulugan kung stay-in, at tulong kapag nagkasakit.`,`Free meals, decent sleeping quarters if stay-in, and help when sick.`)}</li>
  <li>${tx(`Nakasulat na kontrata bago magsimula.`,`A written contract before starting.`)}</li></ul>
  <p class="small muted">${tx(`Ayon sa IRR ng Batas Kasambahay, hindi kasama sa depinisyon ng kasambahay ang family driver at ang paminsan-minsan lang na nagtatrabaho.`,`Under the IRR of the Batas Kasambahay, family drivers and people who work only occasionally are not covered by the definition of kasambahay.`)}</p></div>
  <div class="card prose"><h3>${tx(`Sino ang magbabayad ng contributions`,`Who pays the contributions`)}</h3>
  <p>${tx(`Kapag <b>mas mababa sa ₱5,000</b> ang buwanang sahod ng kasambahay, employer ang sasagot ng lahat. Kapag <b>₱5,000 pataas</b>, may bahagi ang kasambahay na kinakaltas sa sahod. Dahil ₱5,500 pataas na ang minimum sa lahat ng rehiyon, halos lahat ay nasa pangalawang kaso.`,`When the monthly wage of the kasambahay is <b>below ₱5,000</b>, the employer pays everything. At <b>₱5,000 or more</b>, the kasambahay has a share that is deducted from the wage. Since the minimum is now ₱5,500 or more in every region, almost everyone falls under the second case.`)}</p>
  <div class="scroll" tabindex="0" role="region" aria-label="${tx('Talahanayan','Table')}"><table><thead><tr><th></th>${tx(`<th>Kasambahay / empleyado</th>`,`<th>Kasambahay / employee</th>`)}<th>Employer</th></tr></thead><tbody>
  <tr><td>SSS</td>${tx(`<td>5% ng MSC</td>`,`<td>5% of MSC</td>`)}<td>${tx(`10% ng MSC, dagdag EC na ₱10 (₱30 kung MSC ₱15,000 pataas)`,`10% of MSC, plus EC of ₱10 (₱30 if MSC is ₱15,000 or more)`)}</td></tr>
  <tr><td>PhilHealth</td><td>2.5%</td><td>${tx(`2.5% (5% lahat; minimum na base ₱10,000, kaya ₱500 ang pinakamababa)`,`2.5% (5% in all; the minimum base is ₱10,000, so ₱500 is the lowest)`)}</td></tr>
  <tr><td>Pag-IBIG</td><td>${tx(`2% (1% kung ₱1,500 pababa)`,`2% (1% if ₱1,500 or less)`)}</td><td>${tx(`2% (hanggang ₱10,000 na sahod, kaya ₱200 ang pinakamataas)`,`2% (on up to ₱10,000 of wage, so ₱200 at most)`)}</td></tr></tbody></table></div>
  <p class="small muted">${tx(`MSC ang monthly salary credit ng SSS: ang sahod na ni-round sa pinakamalapit na ₱500, mula ₱1,000 (kasambahay) o ₱5,000 (empleyado) hanggang ₱35,000.`,`MSC is the SSS monthly salary credit: the wage rounded to the nearest ₱500, from ₱1,000 (kasambahay) or ₱5,000 (employee) up to ₱35,000.`)}</p></div>
  <div class="card prose"><h3>${tx(`Para sa maliit na negosyo`,`For small businesses`)}</h3><p>${tx(`Sa Tao, piliin ang Empleyado ng negosyo. Laging may kaltas ang empleyado sa SSS, PhilHealth at Pag-IBIG, at sakop na siya mula sa unang araw. Hindi kinukuwenta ng app na ito ang arawang minimum wage ng negosyo, at ang withholding tax ay nasa Sahod.`,`Under People, choose Business employee. An employee always has SSS, PhilHealth and Pag-IBIG deductions and is covered from day one. This app does not compute the daily minimum wage for businesses, and withholding tax is in Sahod.`)}</p></div>
  <div class="card prose"><h3>${tx(`Saan galing ang numero`,`Where the numbers come from`)}</h3><p>${tx(`Rates at minimum na sahod ayon sa pagkakaalam noong ${RATES.asOf}: SSS Circular 2024-006 at 2024-007, PhilHealth 5% premium, HDMF Circular 460 at Pag-IBIG Circular 499-2026, RA 10361, at regional wage orders ng NWPC. Nagbabago ang mga ito. Bago magbayad, i-check ang halaga sa sss.gov.ph, philhealth.gov.ph, pagibigfund.gov.ph at nwpc.dole.gov.ph. Gabay lang ang app na ito at hindi legal na payo.`,`Rates and minimum wages as last checked on ${RATES.asOf}: SSS Circular 2024-006 and 2024-007, the 5% PhilHealth premium, HDMF Circular 460 and Pag-IBIG Circular 499-2026, RA 10361, and NWPC regional wage orders. These change. Before paying, check the amounts at sss.gov.ph, philhealth.gov.ph, pagibigfund.gov.ph and nwpc.dole.gov.ph. This app is a guide only and is not legal advice.`)}</p></div>`;
}

/* ---------- render at events ---------- */
const VIEWS = { buod: vBuod, tao: vTao, sahod: vSahod, bayarin: vBayarin, kontrata: vKontrata, gabay: vGabay };
const TABN = () => ({ buod: tx('Buod', 'Summary'), tao: tx('Tao', 'People'), sahod: tx('Sahod', 'Pay'), bayarin: tx('Bayarin', 'Dues'), kontrata: tx('Kontrata', 'Contract'), gabay: tx('Gabay', 'Guide') });
function setLang(l) { LANG = l === 'en' ? 'en' : 'tl'; try { localStorage.setItem('asenso-lang', LANG); } catch (e) {} BUWAN = LANG === 'en' ? BUWAN_EN : BUWAN_TL; ROLES = LANG === 'en' ? ROLES_EN : ROLES_TL; if (S.sample) S = sample(); render(); }
function chrome() { document.documentElement.lang = LANG === 'en' ? 'en' : 'fil'; $('eco').innerHTML = tx('👥 <b>Para ito sa nagpapasahod.</b> Empleyado ka at gusto mong i-check ang sarili mong sahod at tax? Gamitin ang <a href="/sahod/">Sahod</a>. Parehong rates ang gamit ng dalawa.', '👥 <b>This is for employers.</b> An employee who wants to check their own pay and tax? Use <a href="/sahod/">Sahod</a>. Both apps use the same rates.'); $('credit').innerHTML = tx('Bahagi ng <a href="/">Dunong Asenso</a>: <a href="/sahod/">Sahod</a> para sa empleyado · <b>Kasama</b> para sa employer · <a href="/hiram/">Hiram</a> · <a href="/tinda/">Tinda</a> · <a href="/puhunan/">Puhunan</a><br>Gawa ng <a href="https://dunong.org">Dunong</a>. Libre, walang sign-up.', 'Part of <a href="/">Dunong Asenso</a>: <a href="/sahod/">Sahod</a> for employees · <b>Kasama</b> for employers · <a href="/hiram/">Hiram</a> · <a href="/tinda/">Tinda</a> · <a href="/puhunan/">Puhunan</a><br>Made by <a href="https://dunong.org">Dunong</a>. Free, no sign-up.'); document.querySelector('.tabs').setAttribute('aria-label', tx('Mga bahagi', 'Sections')); $('tagline').textContent = tx('Sahod, SSS, PhilHealth at Pag-IBIG ng kasambahay at maliit na negosyo', 'Pay, SSS, PhilHealth and Pag-IBIG for a kasambahay or a small business'); const n = TABN(); document.querySelectorAll('.tabs a').forEach(a => { a.textContent = n[a.getAttribute('href').slice(1)]; }); document.querySelectorAll('[data-setlang]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.setlang === LANG))); }
function render() {
  chrome();
  const h = location.hash.slice(1); U.tab = TABS.includes(h) ? h : 'buod';
  document.querySelectorAll('.tabs a').forEach(a => a.getAttribute('href') === '#' + U.tab ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  TABS.forEach(t => $('v-' + t).classList.toggle('on', t === U.tab));
  $('banner').innerHTML = S.sample ? '<div class="banner"><span><b>' + tx('Halimbawa lang ang nakikita mo.','You are looking at sample data.') + '</b> ' + tx('Hindi totoong tao ang nakalista.','The people listed are not real.') + '</span><button data-act="start">' + tx('Burahin ang halimbawa at magsimula','Clear the sample and start') + '</button></div>' : '';
  $('bkline').innerHTML = hasRecords() ? `<p class="note ${bkLevel() === 'ok' ? '' : bkLevel() === 'bad' ? 'bad' : 'warn'} small bkline"><span>${esc(bkText())}</span>${bkLevel() === 'ok' ? '' : `<button data-act="gobk">${tx('I-backup', 'Back up')}</button>`}</p>` : '';
  VIEWS[U.tab]();
  if (!U.pop && !U.edit && !U.pend) { const k = popDue(); if (k) showPop(k); }
}
document.addEventListener('keydown', e => { if (e.key === 'Escape' && U.pop) closePop(true); else if (e.key === 'Tab' && U.pop) { const f = [...$('pop').querySelectorAll('button,input')]; if (!f.length) return; const i = f.indexOf(document.activeElement); if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); } else if (!e.shiftKey && (i === f.length - 1 || i < 0)) { e.preventDefault(); f[0].focus(); } } });
function go(t) { if (location.hash === '#' + t) { U.keep = false; render(); } else location.hash = t; window.scrollTo(0, 0); }
function touch() { if (S.sample) { S.sample = false; } S.meta.chg = (S.meta.chg || 0) + 1; save(); }
function arm(k) { if (U.arm === k) { U.arm = null; return true; } U.arm = k; render(); return false; }

document.addEventListener('click', e => {
  const lg = e.target.closest('[data-setlang]'); if (lg) { setLang(lg.dataset.setlang); return; }
  const g = e.target.closest('[data-go]'); if (g) { go(g.dataset.go); return; }
  const b = e.target.closest('[data-act]'); if (!b) return;
  const a = b.dataset.act, id = b.dataset.id;
  if (a === 'start') { S = { sample: false, emp: { name: '', addr: '', type: 'bahay', region: 'NCR', pen: '', letter: '', sssFreq: 'm' }, workers: [], slips: [], paid: {}, meta: { bkAt: 0, chg: 0, seen: 0, snz: 0, nopop: false } }; save(); U.edit = 'new'; U.wid = null; U.view = null; U.keep = true; go('tao'); }
  else if (a === 'new') { U.edit = 'new'; render(); }
  else if (a === 'edit') { U.edit = id; render(); }
  else if (a === 'cancel') { U.edit = null; render(); }
  else if (a === 'delw') { if (arm('w' + id)) { S.workers = S.workers.filter(w => w.id !== id); S.slips = S.slips.filter(s => s.wid !== id); touch(); render(); } }
  else if (a === 'dels') { if (arm('s' + id)) { S.slips = S.slips.filter(s => s.id !== id); if (U.view === id) U.view = null; touch(); render(); } }
  else if (a === 'wipe') { if (arm('wipe')) { try { localStorage.removeItem(KEY); } catch (x) {} S = sample(); U.edit = null; U.view = null; render(); toast('' + tx('Nabura na. Halimbawa ulit ang nakikita.','Deleted. Showing the sample again.') + ''); } }
  else if (a === 'bkfile') bkDownload();
  else if (a === 'bkcopy') navigator.clipboard.writeText(bkJson()).then(() => { bkDone(); toast(tx('Nakopya ang backup. I-paste at itago ito sa labas ng phone.', 'Backup copied. Paste it somewhere outside the phone.')); }, () => toast(tx('Hindi makopya. Gamitin ang I-download ang backup file.', 'Could not copy. Use Download the backup file.')));
  else if (a === 'bkload') bkRead($('bk').value);
  else if (a === 'bkyes') { if (U.pend) bkApply(U.pend); }
  else if (a === 'bkno') { U.pend = null; render(); }
  else if (a === 'popbk') bkDownload();
  else if (a === 'poplater') closePop(true);
  else if (a === 'gobk') { go('tao'); const c = $('backup'); if (c) c.scrollIntoView({ block: 'start' }); }
  else if (a === 'saveslip') { const w = W(U.wid); if (!w) return; const s = makeSlip(w, U.period, $('s-basic').value, $('s-extra').value, $('s-vale').value, $('s-cov').checked, false); const ex = S.slips.find(x => x.wid === w.id && x.period === U.period); if (ex) { s.id = ex.id; s.paid = ex.paid; S.slips[S.slips.indexOf(ex)] = s; } else S.slips.push(s); U.view = s.id; touch(); render(); toast('' + tx('Na-save ang payslip','Payslip saved') + ''); const v = $('slipview'); if (v) v.scrollIntoView({ block: 'start' }); }
  else if (a === 'view') { U.view = id; render(); const v = $('slipview'); if (v) v.scrollIntoView({ block: 'start' }); }
  else if (a === 'closeview') { U.view = null; render(); }
  else if (a === 'paid') { const s = S.slips.find(x => x.id === id); if (s) { s.paid = !s.paid; touch(); render(); } }
  else if (a === 'printslip') { const s = S.slips.find(x => x.id === U.view); if (s) printHtml(slipDoc(s)); }
  else if (a === 'copyslip') { const s = S.slips.find(x => x.id === U.view); if (s) copy(slipText(s), '' + tx('Nakopya ang payslip','Payslip copied') + ''); }
  else if (a === 'leave') { U.edit = id; render(); const x = $('w-end'); if (x) { x.scrollIntoView({ block: 'center' }); x.focus(); } toast(tx('Ilagay ang petsa ng pag-alis, tapos I-save.', 'Enter the last day of work, then Save.')); }
  else if (a === 'gofin') { const w = W(id); if (!w || !w.end) return; U.wid = id; U.period = w.end.slice(0, 7); U.view = null; go('sahod'); const c = $('finalpay'); if (c) c.scrollIntoView({ block: 'start' }); }
  else if (a === 'printfin') { const w = W(U.wid); if (w && w.end) printHtml(finDoc(w)); }
  else if (a === 'printcoe') { const w = W(U.wid); if (w && w.end) printHtml(coeDoc(w)); }
  else if (a === 'copyfin') { const w = W(U.wid); if (w && w.end) copy(finText(w), tx('Nakopya ang huling bayad', 'Final pay copied')); }
  else if (a === 'printk') printHtml(contractDoc());
  else if (a === 'copyk') copy($('k-doc').innerText, '' + tx('Nakopya ang kontrata','Contract copied') + '');
});
document.addEventListener('submit', e => {
  e.preventDefault();
  if (e.target.id === 'wform') {
    const id = e.target.dataset.id, w = { id: id || uid(), name: $('w-name').value.trim(), kind: $('w-kind').value, role: $('w-role').value.trim() || ROLES[0], start: $('w-start').value, wage: amount($('w-wage').value), liveIn: $('w-live').value === '1', reg: { sss: $('w-sss').checked, ph: $('w-ph').checked, hdmf: $('w-hdmf').checked }, end: $('w-end') ? $('w-end').value : '' };
    if (!w.name || !/^(19|20)\d\d-\d\d-\d\d$/.test(w.start)) { toast(tx('Ilagay ang pangalan at tamang petsa ng pagsisimula.', 'Enter the name and a valid start date.')); return; }
    if (w.end && (!/^(19|20)\d\d-\d\d-\d\d$/.test(w.end) || w.end < w.start)) { toast(tx('Ang petsa ng pag-alis ay dapat kapareho o pagkatapos ng petsa ng pagsisimula.', 'The last day must be on or after the start date.')); return; }
    const old = id ? W(id) : null; if (w.end) w.fin = (old && old.fin) || FIN0();
    if (id) S.workers[S.workers.findIndex(x => x.id === id)] = w; else S.workers.push(w);
    U.edit = null; touch();
    if (w.end && !(old && old.end)) { U.wid = w.id; U.period = w.end.slice(0, 7); U.view = null; go('sahod'); toast(tx('Naitala ang pag-alis. Tingnan ang huling bayad sa ibaba.', 'Departure recorded. See the final pay below.')); const c = $('finalpay'); if (c) c.scrollIntoView({ block: 'start' }); return; }
    render(); toast('' + tx('Na-save si ','Saved ') + '' + w.name);
  }
});
document.addEventListener('change', e => {
  const t = e.target;
  if (t.dataset.paid) { if (t.checked) S.paid[t.dataset.paid] = iso(today()); else delete S.paid[t.dataset.paid]; touch(); render(); }
  else if (t.id === 's-wid') { U.wid = t.value; U.view = null; render(); }
  else if (/^f-(why|paid13|forfeit)$/.test(t.id)) { const w = W(U.wid); if (w && w.end) { finRead(w); touch(); render(); } }
  else if (/^f-/.test(t.id)) { const w = W(U.wid); if (w && w.end) { finRead(w); touch(); } }
  else if (t.id === 's-period') { const v = t.value.trim(); if (/^(19|20)\d\d-(0[1-9]|1[0-2])$/.test(v)) { U.period = v; U.view = null; render(); } else { t.value = U.period; toast(tx('Isulat ang buwan nang ganito: ', 'Write the month like this: ') + U.period); } }
  else if (t.id === 'b-est') { U.est = t.checked; render(); }
  else if (t.id === 'k-wid') $('k-doc').innerHTML = contractDoc();
  else if (t.id === 'bkpick') { const f = t.files && t.files[0]; if (!f) return; if (f.size > 5e6) { toast(tx('Masyadong malaki ang file para maging backup ng Kasama.', 'That file is too large to be a Kasama backup.')); t.value = ''; return; } const r = new FileReader(); r.onload = () => bkRead(String(r.result || '')); r.onerror = () => toast(tx('Hindi mabasa ang file.', 'Could not read the file.')); r.readAsText(f); }
  else if (t.id && t.id.startsWith('e-')) { const k = t.id.slice(2); S.emp[k] = k === 'letter' ? t.value.trim().toUpperCase() : t.value; touch(); render(); }
});
document.addEventListener('input', e => {
  const id = e.target.id || '';
  if (id === 'popstop' || id === 'bk' || id === 'bkpick') return;
  if (/^f-(unpaid|other|vale|perf)$/.test(id)) { const w = W(U.wid); if (w && w.end) { finRead(w); save(); $('f-calc').innerHTML = finCalc(w); } return; }
  if (/^s-(basic|extra|vale|cov)$/.test(id)) $('s-calc').innerHTML = calcBox();
  else if (id.startsWith('k-') && id !== 'k-wid') $('k-doc').innerHTML = contractDoc();
});
addEventListener('hashchange', () => { if (U.keep) U.keep = false; else U.edit = null; U.arm = null; U.pend = null; render(); });
render();
})();
