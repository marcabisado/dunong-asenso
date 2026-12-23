/* Sahod (employee) and Kasama (employer) must give the same contributions, from the one rates file sahod/rates.js.
   node tests/payroll_parity.mjs   (no browser needed) */
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), rd = f => fs.readFileSync(path.join(ROOT, f), 'utf8');
let fails = 0; const ok = (c, l) => { console.log((c ? 'ok   ' : 'FAIL ') + l); if (!c) fails++; };
globalThis.window = {}; new Function('window', rd('sahod/rates.js'))(globalThis.window); const R = globalThis.SAHOD_RATES = globalThis.window.SAHOD_RATES;
/* Sahod's own rule functions, cut out of its app.js */
const s = rd('sahod/app.js'), rules = s.slice(s.indexOf('// ---------- rules ----------'), s.indexOf('// ---------- language ----------'));
const S = new Function('R', rules + '\nreturn {sssFor,phFor,piFor};')(R);
/* Kasama's pure functions */
const k = rd('kasama/app.js'), m = { exports: {} }; new Function('module', k)(m); const K = m.exports;
const c2 = n => Math.round(n * 100) / 100; /* the rounding in Sahod's peso() */
let bad = 0, n = 0, first = '';
const pays = []; for (let p = 1; p <= 40000; p++) pays.push(p); for (let p = 40037; p <= 130000; p += 37) pays.push(p);
for (const p of pays) for (const kind of ['emp', 'kas']) {
  if (kind === 'kas' && p < R.kasambahay.employerPaysAllBelow) continue; n++;
  const a = S.sssFor(p), b = S.phFor(p), c = S.piFor(p), x = K.contrib(kind, p);
  /* every deduction the worker sees is identical; the employer's PhilHealth share is the total less the worker's, so the two always add up to what is remitted */
  const same = x.msc === a.msc && x.sssEE === c2(a.ee) && x.phEE === c2(b.ee) && x.hEE === c2(c.ee) && x.sssER === c2(a.er) && x.ec === a.ec && x.hER === c2(c.er)
    && c2(x.phEE + x.phER) === c2(b.total) && Math.abs(x.phER - c2(b.er)) < 0.011;
  if (!same) { bad++; first = first || kind + ' ' + p; }
}
ok(!bad, `employee and kasambahay at ₱${R.kasambahay.employerPaysAllBelow.toLocaleString()} and up: every deduction in Kasama matches Sahod to the centavo (${n.toLocaleString()} cases${bad ? ', ' + bad + ' differ, first: ' + first : ''})`);
bad = 0;
for (let p = 1; p < R.kasambahay.employerPaysAllBelow; p++) { const x = K.contrib('kas', p), b = S.phFor(p), c = S.piFor(p);
  const msc = Math.min(R.sss.mscMax, Math.max(R.kasambahay.mscMin, R.sss.mscStep * Math.floor((p + R.sss.mscStep / 2) / R.sss.mscStep)));
  if (x.ee !== 0 || x.msc !== msc || x.sssER !== c2(msc * (R.sss.eeRate + R.sss.erRate)) || x.phER !== c2(b.total) || x.hER !== c2(c.ee + c.er)) bad++; }
ok(!bad, 'kasambahay below the line: nothing is deducted and the employer pays the full SSS, PhilHealth and Pag-IBIG amounts');
/* one place to update: change a rate in the shared object and both apps must move */
const keep = R.philhealth.rate; R.philhealth.rate = 0.06;
const K2 = (() => { const mm = { exports: {} }; new Function('module', k)(mm); return mm.exports; })();
ok(c2(S.phFor(20000).ee) === 600 && K2.contrib('emp', 20000).phEE === 600, 'changing the PhilHealth rate in rates.js changes both apps (₱20,000 → ₱600 each)'); R.philhealth.rate = keep;
/* Kasama keeps no rate of its own */
const pure = k.slice(0, k.indexOf('/* ============ APP ============ */'));
ok(!/\b0\.(05|10|1|02|01|03|04)\b|\b(35000|10000|100000|5000|1500|20833)\b/.test(pure.replace(/\/\*[\s\S]*?\*\/|\/\/[^\n]*/g, '')), 'no rate is typed in Kasama\'s calculation code');
ok(/src="\/sahod\/rates\.js"/.test(rd('kasama/index.html')) && /src="\/sahod\/rates\.js"/.test(rd('sahod/index.html')), 'both pages load /sahod/rates.js');
ok(/\/sahod\/rates\.js/.test(rd('kasama/sw.js')), 'Kasama keeps the shared rates file for offline use');
ok(/href="\/kasama\/"/.test(rd('sahod/index.html')) && /\/kasama\//.test(s), 'Sahod points to Kasama');
ok(/\/sahod\//.test(k.slice(k.indexOf('/* ============ APP ============ */'))), 'Kasama points to Sahod');
/* a few Kasama rules */
const w = { id: 'a', kind: 'kas', start: '2026-12-11', wage: 7800 };
ok(K.covered(w, '2026-12') === false && K.covered(w, '2027-01') === true, 'kasambahay coverage starts after ' + R.kasambahay.coverageAfterMonths + ' month of service');
ok(K.minWage('NCR', K.pd('2026-12-23')).cur.v === R.kasambahay.minWage[0][2][0][1], 'the minimum wage table comes from rates.js');
const d = K.dueDates({ type: 'bahay', sssFreq: 'm', pen: '', letter: '', name: 'Reyes' }, '2026-11');
ok(K.iso(d.sss.date) === '2026-12-31' && K.iso(d.ph.date) === '2026-12-25', 'due dates for a household employer');
ok(K.thirteenth({ id: 'a', kind: 'kas', start: '2026-07-01', wage: 6000 }, [{ wid: 'a', period: '2026-07', basic: 6000 }], 2026, true).amount === 3000, '13th month: half a year at ₱6,000 = ₱3,000');
console.log(fails ? fails + ' FAILED' : 'ALL PASSED'); process.exit(fails ? 1 : 0);
