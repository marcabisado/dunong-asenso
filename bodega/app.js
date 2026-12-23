/* Bodega: inventory para sa kompanya, contractor, opisina at simbahan. Made by Dunong (https://dunong.org).
   Hindi ito pambenta: ang Tinda (/tinda/) ang para sa tindahan. Dito, lumalabas ang stock sa tao, project o ministry, hindi sa benta.
   TEST VERSION (hakbang 1 ng claude/bodega-plan.md): isang phone pa lang. Naka-save ang records sa browser (IndexedDB `dunong-bodega`).
   Hugis na pang-sync na ang data: bawat galaw ay sariling entry na may sariling id at hindi na binabago (binabaligtad lang ng bagong entry),
   at ang stock ay kabuuan ng mga galaw, hindi isang numerong ini-edit. */
'use strict';
let LANG = 'tl'; try { if (typeof localStorage !== 'undefined' && localStorage.getItem('asenso-lang') === 'en') LANG = 'en'; } catch (e) {}
const tx = (tl, en) => LANG === 'en' ? en : tl;

/* ============ PURE NA LOGIC (walang DOM; ginagamit din ng tests) ============ */
const q3 = n => { n = Math.round((+n || 0) * 1000) / 1000; return n === 0 ? 0 : n; };
const MAXQ = 1e9;
const TYPES = ['in', 'out', 'xfer', 'lend', 'ret', 'adj', 'count', 'rev'];
const REASONS = ['sira', 'nawala', 'expired', 'mali', 'iba'];
const key = (item, loc) => item + '|' + loc;
// Stock = kabuuan ng q ng lahat ng galaw kada item at lugar
function stockOf(moves) { const m = new Map(); for (const x of moves) { const k = key(x.item, x.loc); m.set(k, q3((m.get(k) || 0) + x.q)); } return m; }
// Mga hiram na hindi pa naisasauli: bawat 'lend' na may natitira pa
function openLoans(moves) {
  const back = new Map(), dead = new Set();
  for (const x of moves) { if (x.t === 'ret' && x.ref) back.set(x.ref, q3((back.get(x.ref) || 0) + x.q)); if (x.t === 'rev' && x.rev) dead.add(x.rev); }
  const out = [];
  for (const x of moves) if (x.t === 'lend' && !dead.has(x.id)) { const left = q3(-x.q - (back.get(x.id) || 0)); if (left > 0) out.push({ id: x.id, item: x.item, loc: x.loc, who: x.who || '', due: x.due || '', at: x.at, qty: q3(-x.q), left }); }
  return out;
}
// Antas ng isang item sa isang lugar: 'out' (ubos), 'low' (kulang na), o '' (ayos)
function level(qty, min) { if (qty <= 0) return min > 0 || qty < 0 ? 'out' : ''; return min > 0 && qty <= min ? 'low' : ''; }
function parseQty(v) { const n = +String(v ?? '').replace(/,/g, '').trim(); return isFinite(n) && n >= 0 && n <= MAXQ && String(v ?? '').trim() !== '' ? q3(n) : null; }
const isoDay = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
if (typeof module !== 'undefined') module.exports = { q3, stockOf, openLoans, level, parseQty, isoDay };

/* ============ APP ============ */
if (typeof document !== 'undefined') (function () {
const DBN = 'dunong-bodega', TABS = ['buod', 'items', 'galaw', 'bilang', 'lugar', 'iba'];
const $ = id => document.getElementById(id);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const uid = () => { const a = new Uint8Array(9); crypto.getRandomValues(a); return Array.from(a, b => b.toString(36).padStart(2, '0')).join('').slice(0, 14); };
const fq = n => q3(n).toLocaleString('en-PH', { maximumFractionDigits: 3 });
const peso = n => '₱' + (+n || 0).toLocaleString('en-PH', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const today = () => new Date();
const txt = (v, n) => String(v ?? '').replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, n);
const BUWAN = () => LANG === 'en' ? ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'] : ['Ene', 'Peb', 'Mar', 'Abr', 'May', 'Hun', 'Hul', 'Ago', 'Set', 'Okt', 'Nob', 'Dis'];
const fd = ms => { const d = new Date(ms); return BUWAN()[d.getMonth()] + ' ' + d.getDate() + (d.getFullYear() !== today().getFullYear() ? ', ' + d.getFullYear() : ''); };
const fdt = ms => { const d = new Date(ms); return fd(ms) + ' ' + String(d.getHours()).padStart(2, '0') + ':' + String(d.getMinutes()).padStart(2, '0'); };
const fday = s => { const [y, m, d] = s.split('-').map(Number); return fd(new Date(y, m - 1, d).getTime()); };
const UNITS = ['pc', 'box', 'pack', 'set', 'kg', 'sako', 'litro', 'galon', 'metro', 'rolyo', 'bote', 'ream', 'pares', 'lata'];

/* ---------- records ---------- */
const newMeta = () => ({ id: 'meta', co: '', me: '', sample: false, bkAt: 0, chg: 0, dev: uid() });
let S = { meta: newMeta(), locs: [], items: [], moves: [] };
let STK = new Map(), MEM = false, BROKEN = false, READY = false;
const U = { tab: 'buod', arg: [], edit: null, arm: null, f: { q: '', loc: '', cat: '', low: false }, g: { t: 'in', item: '', loc: '', to: '', loan: '' }, hist: { t: '', loc: '', n: 30 }, cnt: null, pend: null, n: 60 };

function cleanLoc(d) { if (!d || typeof d !== 'object') return null; const id = txt(d.id, 20), name = txt(d.name, 60); return /^[a-z0-9]{6,20}$/.test(id) && name ? { id, name, arch: d.arch === true, u: +d.u > 0 ? +d.u : 0, c: +d.c > 0 ? +d.c : 0 } : null; }
function cleanItem(d) {
  if (!d || typeof d !== 'object') return null; const id = txt(d.id, 20), name = txt(d.name, 80); if (!/^[a-z0-9]{6,20}$/.test(id) || !name) return null;
  const min = {}; if (d.min && typeof d.min === 'object') for (const k of Object.keys(d.min).slice(0, 200)) { const v = parseQty(d.min[k]); if (/^[a-z0-9]{6,20}$/.test(k) && v > 0) min[k] = v; }
  const cost = +d.cost; return { id, name, cat: txt(d.cat, 40), unit: txt(d.unit, 16) || 'pc', code: txt(d.code, 40), cost: isFinite(cost) && cost > 0 && cost <= 1e9 ? Math.round(cost * 100) / 100 : 0, min, arch: d.arch === true, u: +d.u > 0 ? +d.u : 0, c: +d.c > 0 ? +d.c : 0 };
}
function cleanMove(d) {
  if (!d || typeof d !== 'object') return null; const id = txt(d.id, 20), q = +d.q, at = +d.at;
  if (!/^[a-z0-9]{6,20}$/.test(id) || !TYPES.includes(d.t) || !isFinite(q) || Math.abs(q) > MAXQ || !(at > 0) || !/^[a-z0-9]{6,20}$/.test(String(d.item)) || !/^[a-z0-9]{6,20}$/.test(String(d.loc))) return null;
  const m = { id, t: d.t, at, item: String(d.item), loc: String(d.loc), q: q3(q), by: txt(d.by, 40) };
  if (d.who) m.who = txt(d.who, 60); if (d.note) m.note = txt(d.note, 140); if (/^[a-z0-9]{6,20}$/.test(String(d.ref || ''))) m.ref = String(d.ref); if (/^[a-z0-9]{6,20}$/.test(String(d.rev || ''))) m.rev = String(d.rev);
  if (/^\d{4}-\d\d-\d\d$/.test(String(d.due || ''))) m.due = d.due; if (REASONS.includes(d.rsn)) m.rsn = d.rsn; if (d.t === 'count') { const c = parseQty(d.cnt); if (c !== null) m.cnt = c; }
  return m;
}
function cleanMeta(d) { const m = newMeta(); if (d && typeof d === 'object') { m.co = txt(d.co, 60); m.me = txt(d.me, 40); m.sample = d.sample === true; m.bkAt = +d.bkAt > 0 ? +d.bkAt : 0; m.chg = Math.min(+d.chg > 0 ? +d.chg : 0, 1e7); if (/^[a-z0-9]{6,20}$/.test(String(d.dev))) m.dev = d.dev; } return m; }
function cleanAll(d) {
  if (!d || typeof d !== 'object' || !Array.isArray(d.locs) || !Array.isArray(d.items) || !Array.isArray(d.moves)) return null;
  const made = (a, b) => a.c - b.c || (a.id < b.id ? -1 : 1);
  const locs = d.locs.slice(0, 500).map(cleanLoc).filter(Boolean).sort(made), ids = new Set(locs.map(l => l.id)); if (!locs.length) return null;
  const items = d.items.slice(0, 50000).map(cleanItem).filter(Boolean).sort(made), iids = new Set(items.map(i => i.id)), seen = new Set();
  const moves = d.moves.slice(0, 2e6).map(cleanMove).filter(m => m && ids.has(m.loc) && iids.has(m.item) && !seen.has(m.id) && seen.add(m.id)).sort((a, b) => a.at - b.at || (a.id < b.id ? -1 : 1));
  return { meta: cleanMeta(d.meta), locs, items, moves };
}

/* ---------- IndexedDB: 'recs' (meta, lugar, item) at 'moves' (mga galaw). Kapag hindi magamit, memory lang at may babala. ---------- */
let DB = null;
function openDB() { return new Promise(res => { try { const r = indexedDB.open(DBN, 1); r.onupgradeneeded = () => { const d = r.result; if (!d.objectStoreNames.contains('recs')) d.createObjectStore('recs', { keyPath: 'id' }); if (!d.objectStoreNames.contains('moves')) d.createObjectStore('moves', { keyPath: 'id' }); }; r.onsuccess = () => res(r.result); r.onerror = () => res(null); r.onblocked = () => res(null); } catch (e) { res(null); } }); }
function allOf(store) { return new Promise(res => { try { const r = DB.transaction(store).objectStore(store).getAll(); r.onsuccess = () => res(r.result || []); r.onerror = () => res([]); } catch (e) { res([]); } }); }
function put(recs, moves) { if (!DB) return; try { const tx = DB.transaction(['recs', 'moves'], 'readwrite'); for (const r of recs || []) tx.objectStore('recs').put(r); for (const m of moves || []) tx.objectStore('moves').put(m); tx.onerror = tx.onabort = () => toast(tx2('Hindi na-save sa phone. Mag-backup ngayon.', 'Could not save on this phone. Back up now.')); } catch (e) { toast(tx2('Hindi na-save sa phone. Mag-backup ngayon.', 'Could not save on this phone. Back up now.')); } }
function replaceAll() { return new Promise(res => { if (!DB) return res(); try { const tx = DB.transaction(['recs', 'moves'], 'readwrite'), a = tx.objectStore('recs'), b = tx.objectStore('moves'); a.clear(); b.clear(); a.put(S.meta); for (const l of S.locs) a.put(recLoc(l)); for (const i of S.items) a.put(recItem(i)); for (const m of S.moves) b.put(m); tx.oncomplete = () => res(); tx.onerror = tx.onabort = () => res(); } catch (e) { res(); } }); }
const tx2 = tx;
const recLoc = l => Object.assign({ k: 'loc' }, l, { id: 'L' + l.id }), recItem = i => Object.assign({ k: 'item' }, i, { id: 'I' + i.id });
const saveMeta = () => put([S.meta]);
function touch() { S.meta.chg = (S.meta.chg || 0) + 1; saveMeta(); }
function rebuild() { STK = stockOf(S.moves); }
const L = id => S.locs.find(l => l.id === id), I = id => S.items.find(i => i.id === id);
const liveLocs = () => S.locs.filter(l => !l.arch), liveItems = () => S.items.filter(i => !i.arch);
const qty = (item, loc) => STK.get(key(item, loc)) || 0;
const total = item => q3(S.locs.reduce((a, l) => a + qty(item, l.id), 0));
function addMoves(list) { for (const m of list) { S.moves.push(m); const k = key(m.item, m.loc); STK.set(k, q3((STK.get(k) || 0) + m.q)); } put(null, list); touch(); }
const mk = (t, item, loc, q, extra) => Object.assign({ id: uid(), t, at: Date.now(), item, loc, q: q3(q), by: S.meta.me || '' }, extra || {});
function alerts() { const out = []; for (const i of liveItems()) for (const l of liveLocs()) { const q = qty(i.id, l.id), min = i.min[l.id] || 0, lv = level(q, min); if (lv) out.push({ i, l, q, min, lv }); } return out.sort((a, b) => (a.lv === b.lv ? 0 : a.lv === 'out' ? -1 : 1) || a.i.name.localeCompare(b.i.name)); }

function sample() {
  const now = Date.now(), day = 864e5, l1 = { id: 'smplmain01', name: tx('Main bodega', 'Main storeroom'), arch: false, u: now, c: 1 }, l2 = { id: 'smplsite02', name: tx('Site A', 'Site A'), arch: false, u: now, c: 2 };
  const it = (id, name, cat, unit, cost, m1, m2) => ({ id, name, cat, unit, code: '', cost, min: Object.assign({}, m1 ? { smplmain01: m1 } : {}, m2 ? { smplsite02: m2 } : {}), arch: false, u: now, c: +id.slice(-2) });
  const items = [it('smplitem01', tx('Semento (40 kg)', 'Cement (40 kg)'), tx('Materyales', 'Materials'), 'sako', 265, 20, 10), it('smplitem02', tx('Pako 2"', 'Nails 2"'), tx('Materyales', 'Materials'), 'kg', 95, 5, 2), it('smplitem03', tx('Monobloc na upuan', 'Monobloc chairs'), tx('Gamit', 'Equipment'), 'pc', 380, 0, 0), it('smplitem04', tx('Bond paper (A4)', 'Bond paper (A4)'), tx('Opisina', 'Office'), 'ream', 240, 4, 0), it('smplitem05', tx('Extension cord', 'Extension cord'), tx('Gamit', 'Equipment'), 'pc', 450, 2, 0)];
  const mv = (n, t, item, loc, q, ago, x) => Object.assign({ id: 'smplmove' + String(n).padStart(2, '0'), t, at: now - ago * day, item, loc, q, by: '' }, x || {});
  const moves = [mv(1, 'in', 'smplitem01', 'smplmain01', 60, 9), mv(2, 'in', 'smplitem02', 'smplmain01', 12, 9), mv(3, 'in', 'smplitem03', 'smplmain01', 100, 9), mv(4, 'in', 'smplitem04', 'smplmain01', 6, 9), mv(5, 'in', 'smplitem05', 'smplmain01', 5, 9),
    mv(6, 'xfer', 'smplitem01', 'smplmain01', -30, 6, { ref: 'smplxfer01' }), mv(7, 'xfer', 'smplitem01', 'smplsite02', 30, 6, { ref: 'smplxfer01' }), mv(8, 'out', 'smplitem01', 'smplsite02', -22, 4, { who: tx('Project: Bahay Reyes', 'Project: Reyes house') }),
    mv(9, 'out', 'smplitem01', 'smplmain01', -12, 3, { who: tx('Project: Bakod', 'Project: Fence') }), mv(10, 'out', 'smplitem04', 'smplmain01', -3, 2, { who: tx('Opisina', 'Office') }), mv(11, 'lend', 'smplitem03', 'smplmain01', -40, 8, { who: tx('Brgy. San Roque', 'Brgy. San Roque'), due: isoDay(new Date(now - 2 * day)) }),
    mv(12, 'lend', 'smplitem05', 'smplmain01', -2, 1, { who: 'Kuya Jun', due: isoDay(new Date(now + 5 * day)) }), mv(13, 'out', 'smplitem05', 'smplmain01', -3, 1, { who: tx('Site A', 'Site A'), note: tx('Para sa mixer', 'For the mixer') })];
  const m = newMeta(); m.sample = true; m.co = tx('Halimbawang Kompanya', 'Sample Company');
  return { meta: m, locs: [l1, l2], items, moves };
}
function toast(m) { const t = $('toast'); t.textContent = m; t.style.display = 'block'; clearTimeout(toast.t); toast.t = setTimeout(() => t.style.display = 'none', 2600); }
try { if ('serviceWorker' in navigator && location.pathname.indexOf('/bodega/') === 0) navigator.serviceWorker.register('/bodega/sw.js', { scope: '/bodega/' }).catch(() => {}); } catch (e) {}

/* ---------- mga salita ---------- */
const TN = () => ({ in: tx('Pasok', 'Stock in'), out: tx('Labas', 'Issue'), xfer: tx('Lipat', 'Transfer'), lend: tx('Pahiram', 'Lend'), ret: tx('Sauli', 'Return'), adj: tx('Ayos', 'Adjust'), count: tx('Bilang', 'Count'), rev: tx('Binaligtad', 'Reversed') });
const RN = () => ({ sira: tx('Sira', 'Damaged'), nawala: tx('Nawala', 'Lost'), expired: tx('Expired', 'Expired'), mali: tx('Mali ang naitala', 'Wrong entry'), iba: tx('Iba pa', 'Other') });
const lvPill = lv => lv === 'out' ? `<span class="pill bad">${tx('Ubos', 'Out')}</span>` : lv === 'low' ? `<span class="pill warn">${tx('Kulang na', 'Low')}</span>` : '';
const opt = (v, label, cur) => `<option value="${esc(v)}"${String(v) === String(cur) ? ' selected' : ''}>${esc(label)}</option>`;
const locOpts = (cur, all) => (all ? opt('', tx('Lahat ng lugar', 'All locations'), cur) : '') + liveLocs().map(l => opt(l.id, l.name, cur)).join('');
const empty = m => `<p class="muted">${m}</p>`;

/* ---------- BUOD ---------- */
function vBuod() {
  const al = alerts(), lo = al.filter(a => a.lv === 'low').length, ou = al.filter(a => a.lv === 'out').length, loans = openLoans(S.moves), td = isoDay(today()), late = loans.filter(x => x.due && x.due < td);
  const val = liveItems().reduce((a, i) => a + Math.max(0, total(i.id)) * i.cost, 0), hasCost = liveItems().some(i => i.cost > 0);
  const recent = S.moves.slice().sort((a, b) => b.at - a.at).slice(0, 8);
  $('v-buod').innerHTML = `
  <div class="row"><h2>${esc(S.meta.co || tx('Buod', 'Summary'))}</h2><span class="muted small">${liveLocs().length} ${tx('lugar', liveLocs().length === 1 ? 'location' : 'locations')}</span></div>
  <div class="btns"><a class="btn primary" href="#galaw/in">＋ ${tx('Pasok', 'Stock in')}</a><a class="btn" href="#galaw/out">− ${tx('Labas', 'Issue')}</a><a class="btn" href="#galaw/xfer">⇄ ${tx('Lipat', 'Transfer')}</a><a class="btn" href="#galaw/lend">${tx('Pahiram', 'Lend')}</a></div>
  <div class="tiles">
    <div class="tile"><b>${liveItems().length}</b>${tx('items', 'items')}</div>
    <div class="tile${lo ? ' warn' : ''}"><b>${lo}</b>${tx('kulang na', 'running low')}</div>
    <div class="tile${ou ? ' bad' : ''}"><b>${ou}</b>${tx('ubos na', 'out of stock')}</div>
    <div class="tile${late.length ? ' bad' : ''}"><b>${loans.length}</b>${tx('nakahiram pa', 'still lent out')}<small>${late.length ? late.length + ' ' + tx('lampas na sa petsa', 'overdue') : ''}</small></div>
    ${hasCost ? `<div class="tile"><b>${peso(val)}</b>${tx('halaga ng stock', 'stock value')}</div>` : ''}
  </div>
  <div class="card"><h3>${tx('Mga babala', 'Alerts')}</h3>
    ${al.length ? `<div class="list" id="alist">${al.slice(0, 40).map(a => `<a class="item ${a.lv === 'out' ? 'over' : 'soon'}" href="#galaw/in/${a.i.id}/${a.l.id}"><div><b>${esc(a.i.name)}</b> ${lvPill(a.lv)}<br><span class="small muted">${esc(a.l.name)}${a.min ? ' · ' + tx('min', 'min') + ' ' + fq(a.min) : ''}</span></div><span class="qty${a.q < 0 ? ' neg' : ''}">${fq(a.q)} ${esc(a.i.unit)}</span></a>`).join('')}</div>${al.length > 40 ? `<p class="small muted">${tx('at', 'and')} ${al.length - 40} ${tx('pa. Tingnan sa Items › Kulang lang.', 'more. See Items › Low only.')}</p>` : ''}` : empty(tx('Walang kulang o ubos. Lagyan ng min level ang item para may babala.', 'Nothing is low or out. Give an item a minimum level to get alerts.'))}
  </div>
  ${loans.length ? `<div class="card"><h3>${tx('Hiniram na hindi pa naisasauli', 'Lent out, not yet returned')}</h3><div class="list" id="loans">${loans.sort((a, b) => (a.due || '9') < (b.due || '9') ? -1 : 1).map(x => { const i = I(x.item), od = x.due && x.due < td; return `<a class="item${od ? ' over' : ''}" href="#galaw/ret/${x.id}"><div><b>${esc(i ? i.name : '?')}</b> ${od ? `<span class="pill bad">${tx('Lampas na', 'Overdue')}</span>` : ''}<br><span class="small muted">${esc(x.who || tx('walang pangalan', 'no name'))}${x.due ? ' · ' + tx('isasauli', 'due back') + ' ' + fday(x.due) : ''}</span></div><span class="qty">${fq(x.left)} ${esc(i ? i.unit : '')}</span></a>`; }).join('')}</div></div>` : ''}
  <div class="card"><div class="row"><h3>${tx('Pinakahuling galaw', 'Latest movements')}</h3><a href="#galaw" class="small">${tx('Lahat', 'All')}</a></div>${recent.length ? `<div class="list">${recent.map(moveRow).join('')}</div>` : empty(tx('Wala pang galaw.', 'No movements yet.'))}</div>`;
}
function moveRow(m, withBtn) {
  const i = I(m.item), l = L(m.loc), n = TN(), dead = withBtn && S.moves.some(x => x.rev === m.id), canRev = withBtn === true && m.t !== 'rev' && !m.rev && !dead && !(m.t === 'xfer' && m.q > 0);
  let what = n[m.t]; if (m.t === 'xfer') what += m.q < 0 ? ' ' + tx('palabas', 'out') : ' ' + tx('papasok', 'in'); if (m.t === 'adj' && m.rsn) what += ': ' + RN()[m.rsn]; if (m.t === 'count') what += m.cnt !== undefined ? ' (' + tx('nabilang', 'counted') + ' ' + fq(m.cnt) + ')' : '';
  return `<div class="item"><div><b>${esc(i ? i.name : '?')}</b><br><span class="small muted">${esc(what)} · ${esc(l ? l.name : '?')}${m.who ? ' · ' + esc(m.who) : ''}${m.due ? ' · ' + tx('isasauli', 'due') + ' ' + fday(m.due) : ''}${m.note ? ' · ' + esc(m.note) : ''} · ${fdt(m.at)}${m.by ? ' · ' + esc(m.by) : ''}${dead ? ' · <b>' + tx('binaligtad na', 'reversed') + '</b>' : ''}</span></div><span class="qty ${m.q < 0 ? 'neg' : m.q > 0 ? 'pos' : ''}">${m.q > 0 ? '+' : ''}${fq(m.q)}</span>${canRev ? `<div style="grid-column:1/-1"><button class="link small" data-act="rev" data-id="${m.id}">${U.arm === 'rev' + m.id ? tx('Pindutin ulit para baligtarin', 'Tap again to reverse') : tx('Baligtarin', 'Reverse')}</button></div>` : ''}</div>`;
}

/* ---------- ITEMS ---------- */
function cats() { return [...new Set(S.items.map(i => i.cat).filter(Boolean))].sort((a, b) => a.localeCompare(b)); }
function itemRows() {
  const f = U.f, q = f.q.trim().toLowerCase(); let list = liveItems().filter(i => (!q || (i.name + ' ' + i.code + ' ' + i.cat).toLowerCase().includes(q)) && (!f.cat || i.cat === f.cat));
  const lv = i => { let worst = ''; for (const l of (f.loc ? [L(f.loc)].filter(Boolean) : liveLocs())) { const v = level(qty(i.id, l.id), i.min[l.id] || 0); if (v === 'out') return 'out'; if (v) worst = v; } return worst; };
  if (f.low) list = list.filter(i => lv(i));
  list.sort((a, b) => a.name.localeCompare(b.name));
  if (!list.length) return empty(liveItems().length ? tx('Walang tumugma.', 'Nothing matches.') : tx('Wala pang item. Pindutin ang ＋ Bagong item.', 'No items yet. Tap ＋ New item.'));
  return `<div class="list">${list.slice(0, U.n).map(i => { const n = f.loc ? qty(i.id, f.loc) : total(i.id); return `<a class="item" href="#items/${i.id}"><div><b>${esc(i.name)}</b> ${lvPill(lv(i))}<br><span class="small muted">${esc([i.cat, i.code].filter(Boolean).join(' · ') || '—')}</span></div><span class="qty${n < 0 ? ' neg' : ''}">${fq(n)} ${esc(i.unit)}</span></a>`; }).join('')}</div>${list.length > U.n ? `<button data-act="more">${tx('Ipakita pa', 'Show more')} (${list.length - U.n})</button>` : ''}`;
}
function itemForm(i) {
  const n = !i; i = i || { id: '', name: '', cat: '', unit: 'pc', code: '', cost: 0, min: {} };
  return `<form class="card" id="iform" data-id="${i.id}"><h3>${n ? tx('Bagong item', 'New item') : tx('Baguhin ang item', 'Edit item')}</h3><div class="grid">
    <label>${tx('Pangalan', 'Name')}<input id="i-name" maxlength="80" required value="${esc(i.name)}" autocomplete="off"></label>
    <label>${tx('Kategorya (opsyonal)', 'Category (optional)')}<input id="i-cat" maxlength="40" list="dl-cat" value="${esc(i.cat)}" autocomplete="off"></label>
    <label>${tx('Unit', 'Unit')}<input id="i-unit" maxlength="16" list="dl-unit" value="${esc(i.unit)}" autocomplete="off"></label>
    <label>${tx('Code o barcode (opsyonal)', 'Code or barcode (optional)')}<input id="i-code" maxlength="40" value="${esc(i.code)}" autocomplete="off"></label>
    <label>${tx('Halaga kada unit, ₱ (opsyonal)', 'Cost per unit, ₱ (optional)')}<input id="i-cost" inputmode="decimal" value="${i.cost || ''}" autocomplete="off"></label></div>
    <datalist id="dl-cat">${cats().map(c => `<option value="${esc(c)}">`).join('')}</datalist><datalist id="dl-unit">${UNITS.map(c => `<option value="${c}">`).join('')}</datalist>
    <div class="scroll" tabindex="0" role="region" aria-label="${tx('Bawat lugar', 'Per location')}"><table><thead><tr><th>${tx('Lugar', 'Location')}</th>${n ? `<th class="num">${tx('Stock ngayon', 'Stock now')}</th>` : ''}<th class="num">${tx('Min level (babala)', 'Min level (alert)')}</th></tr></thead><tbody>
    ${liveLocs().map(l => `<tr><td>${esc(l.name)}</td>${n ? `<td class="num count"><input inputmode="decimal" data-open="${l.id}" aria-label="${tx('Stock ngayon sa', 'Stock now at')} ${esc(l.name)}" autocomplete="off"></td>` : ''}<td class="num count"><input inputmode="decimal" data-min="${l.id}" value="${i.min[l.id] || ''}" aria-label="${tx('Min level sa', 'Min level at')} ${esc(l.name)}" autocomplete="off"></td></tr>`).join('')}</tbody></table></div>
    <p class="small muted">${tx('Kapag umabot o bumaba sa min level ang stock sa lugar na iyon, lalabas ito sa Mga babala.', 'When stock at that location reaches or falls below the min level, it shows under Alerts.')}</p>
    <div class="btns"><button class="primary">${tx('I-save', 'Save')}</button><button type="button" data-act="cancel">${tx('Huwag na', 'Cancel')}</button></div></form>`;
}
function vItems() {
  const id = U.arg[0], v = $('v-items');
  if (id === 'new' || (id && U.edit === id && I(id))) { v.innerHTML = itemForm(id === 'new' ? null : I(id)); const f = $('i-name'); if (f) f.focus(); return; }
  const i = id && I(id);
  if (i) {
    const hist = S.moves.filter(m => m.item === i.id).sort((a, b) => b.at - a.at);
    v.innerHTML = `<p><a href="#items">‹ ${tx('Lahat ng items', 'All items')}</a></p>
    <div class="card"><div class="row"><h2>${esc(i.name)}</h2><span class="qty${total(i.id) < 0 ? ' neg' : ''}" id="itotal">${fq(total(i.id))} ${esc(i.unit)}</span></div>
      <p class="small muted">${esc([i.cat, i.code, i.cost ? peso(i.cost) + ' / ' + i.unit : ''].filter(Boolean).join(' · ') || '—')}${i.arch ? ' · <b>' + tx('Naka-archive', 'Archived') + '</b>' : ''}</p>
      <div class="scroll" tabindex="0" role="region" aria-label="${tx('Stock kada lugar', 'Stock per location')}"><table><thead><tr><th>${tx('Lugar', 'Location')}</th><th class="num">Stock</th><th class="num">Min</th><th></th></tr></thead><tbody>
      ${S.locs.filter(l => !l.arch || qty(i.id, l.id)).map(l => { const q = qty(i.id, l.id); return `<tr><td>${esc(l.name)}</td><td class="num${q < 0 ? ' neg' : ''}">${fq(q)}</td><td class="num">${i.min[l.id] ? fq(i.min[l.id]) : '—'}</td><td>${lvPill(level(q, i.min[l.id] || 0))}</td></tr>`; }).join('')}</tbody></table></div>
      <div class="btns">${i.arch ? '' : `<a class="btn primary" href="#galaw/in/${i.id}">＋ ${tx('Pasok', 'Stock in')}</a><a class="btn" href="#galaw/out/${i.id}">− ${tx('Labas', 'Issue')}</a><a class="btn" href="#galaw/xfer/${i.id}">⇄ ${tx('Lipat', 'Transfer')}</a><button data-act="edit" data-id="${i.id}">${tx('Baguhin', 'Edit')}</button>`}<button data-act="arch" data-id="${i.id}" class="${i.arch ? '' : 'danger'}">${i.arch ? tx('Ibalik', 'Restore') : U.arm === 'arch' + i.id ? tx('Pindutin ulit para i-archive', 'Tap again to archive') : tx('I-archive', 'Archive')}</button></div></div>
    <div class="card"><h3>${tx('Stock card', 'Stock card')}</h3>${hist.length ? `<div class="list">${hist.slice(0, U.hist.n).map(m => moveRow(m)).join('')}</div>${hist.length > U.hist.n ? `<button data-act="morehist">${tx('Ipakita pa', 'Show more')}</button>` : ''}` : empty(tx('Wala pang galaw.', 'No movements yet.'))}</div>`;
    return;
  }
  const arch = S.items.filter(x => x.arch);
  v.innerHTML = `<div class="row"><h2>Items</h2><a class="btn primary" href="#items/new">＋ ${tx('Bagong item', 'New item')}</a></div>
  <div class="card"><div class="grid">
    <label>${tx('Hanapin', 'Search')}<input id="f-q" type="search" value="${esc(U.f.q)}" placeholder="${tx('pangalan, code o kategorya', 'name, code or category')}" autocomplete="off"></label>
    <label>${tx('Lugar', 'Location')}<select id="f-loc">${locOpts(U.f.loc, true)}</select></label>
    <label>${tx('Kategorya', 'Category')}<select id="f-cat">${opt('', tx('Lahat', 'All'), U.f.cat)}${cats().map(c => opt(c, c, U.f.cat)).join('')}</select></label></div>
    <label class="chk"><input type="checkbox" id="f-low"${U.f.low ? ' checked' : ''}>${tx('Kulang o ubos lang', 'Low or out only')}</label>
    <div id="ilist">${itemRows()}</div></div>
  ${arch.length ? `<details class="card"><summary>${tx('Naka-archive', 'Archived')} (${arch.length})</summary><div class="list">${arch.map(i => `<a class="item" href="#items/${i.id}"><div>${esc(i.name)}</div><span class="muted">${fq(total(i.id))} ${esc(i.unit)}</span></a>`).join('')}</div></details>` : ''}`;
}

/* ---------- GALAW ---------- */
function loanLabel(x) { const i = I(x.item); return (i ? i.name : '?') + ' · ' + (x.who || tx('walang pangalan', 'no name')) + ' · ' + fq(x.left) + ' ' + (i ? i.unit : ''); }
function hintText() {
  const g = U.g; if (g.t === 'ret') { const x = openLoans(S.moves).find(o => o.id === g.loan); return x ? tx('Hindi pa naisasauli: ', 'Not yet returned: ') + fq(x.left) + ' ' + (I(x.item) || {}).unit : ''; }
  const i = I(g.item), l = L(g.loc); if (!i || !l) return ''; let s = tx('May ', 'There ' + (qty(i.id, l.id) === 1 ? 'is ' : 'are ')) + fq(qty(i.id, l.id)) + ' ' + i.unit + tx(' sa ', ' at ') + l.name;
  if (g.t === 'xfer' && L(g.to)) s += ' · ' + fq(qty(i.id, g.to)) + tx(' sa ', ' at ') + L(g.to).name; return s + '.';
}
function vGalaw() {
  const g = U.g, n = TN(), locs = liveLocs(), loans = openLoans(S.moves), parties = [...new Set(S.moves.filter(m => m.who).map(m => m.who))].slice(-200);
  if (!L(g.loc) || L(g.loc).arch) g.loc = locs[0] ? locs[0].id : ''; if (g.t === 'xfer' && (!L(g.to) || g.to === g.loc || L(g.to).arch)) g.to = (locs.find(l => l.id !== g.loc) || {}).id || '';
  if (g.t === 'ret' && !loans.some(x => x.id === g.loan)) g.loan = loans[0] ? loans[0].id : '';
  const it = I(g.item), seg = ['in', 'out', 'xfer', 'lend', 'ret', 'adj'].map(t => `<button type="button" data-type="${t}" aria-pressed="${g.t === t}">${n[t]}</button>`).join('');
  const who = g.t === 'out' ? tx('Kanino o saang project / ministry', 'To whom, or which project / ministry') : tx('Sino ang humiram', 'Who borrowed it');
  let body;
  if (g.t === 'ret') body = loans.length ? `<label>${tx('Aling hiram ang isinasauli', 'Which loan is being returned')}<select id="g-loan">${loans.map(x => opt(x.id, loanLabel(x), g.loan)).join('')}</select></label>
      <label>${tx('Ilan ang isinauli', 'How many came back')}<input id="g-qty" inputmode="decimal" autocomplete="off" value="${fq((loans.find(x => x.id === g.loan) || {}).left || 0).replace(/,/g, '')}"></label>
      <label>${tx('Saang lugar ibinalik', 'Returned to which location')}<select id="g-loc">${locOpts((loans.find(x => x.id === g.loan) || {}).loc)}</select></label>` : `<p class="note">${tx('Walang nakahiram ngayon.', 'Nothing is lent out right now.')}</p>`;
  else body = `<label>Item<input id="g-item" list="dl-items" value="${esc(it ? it.name : '')}" placeholder="${tx('i-type ang pangalan', 'type the name')}" autocomplete="off"></label><datalist id="dl-items">${liveItems().slice().sort((a, b) => a.name.localeCompare(b.name)).map(i => `<option value="${esc(i.name)}">`).join('')}</datalist>
      <label>${g.t === 'xfer' ? tx('Galing sa', 'From') : tx('Lugar', 'Location')}<select id="g-loc">${locOpts(g.loc)}</select></label>
      ${g.t === 'xfer' ? `<label>${tx('Papunta sa', 'To')}<select id="g-to">${locs.filter(l => l.id !== g.loc).map(l => opt(l.id, l.name, g.to)).join('')}</select></label>` : ''}
      ${g.t === 'adj' ? `<label>${tx('Dagdag o bawas', 'Add or take away')}<select id="g-dir"><option value="-1">${tx('Bawas (−)', 'Take away (−)')}</option><option value="1">${tx('Dagdag (+)', 'Add (+)')}</option></select></label><label>${tx('Dahilan', 'Reason')}<select id="g-rsn">${REASONS.map(r => opt(r, RN()[r], 'sira')).join('')}</select></label>` : ''}
      <label>${tx('Ilan', 'How many')}${it ? ' (' + esc(it.unit) + ')' : ''}<input id="g-qty" inputmode="decimal" autocomplete="off"></label>
      ${g.t === 'out' || g.t === 'lend' ? `<label>${who}<input id="g-who" maxlength="60" list="dl-who" autocomplete="off"></label><datalist id="dl-who">${parties.map(p => `<option value="${esc(p)}">`).join('')}</datalist>` : ''}
      ${g.t === 'lend' ? `<label>${tx('Kailan isasauli (opsyonal)', 'Due back (optional)')}<input id="g-due" type="date" min="${isoDay(today())}"></label>` : ''}`;
  const h = U.hist; let hist = S.moves.filter(m => (!h.t || m.t === h.t) && (!h.loc || m.loc === h.loc)).sort((a, b) => b.at - a.at);
  const canXfer = locs.length > 1;
  $('v-galaw').innerHTML = `<h2>${tx('Galaw ng stock', 'Stock movements')}</h2>
  <form class="card" id="gform"><div class="seg" role="group" aria-label="${tx('Uri ng galaw', 'Kind of movement')}">${seg}</div>
    ${g.t === 'xfer' && !canXfer ? `<p class="note warn">${tx('Kailangan ng dalawang lugar para makapaglipat. Magdagdag sa', 'A transfer needs two locations. Add one under')} <a href="#lugar">${tx('Lugar', 'Locations')}</a>.</p>` : !liveItems().length && g.t !== 'ret' ? `<p class="note">${tx('Wala pang item.', 'No items yet.')} <a href="#items/new">${tx('Magdagdag ng item', 'Add an item')}</a>.</p>` : `<div class="grid">${body}
      ${g.t !== 'ret' || loans.length ? `<label>${tx('Tala (opsyonal)', 'Note (optional)')}<input id="g-note" maxlength="140" autocomplete="off"></label>` : ''}</div>
    <p class="small hint" id="g-hint" role="status">${esc(hintText())}</p>
    ${g.t !== 'ret' || loans.length ? `<div class="btns"><button class="primary" id="g-save">${U.arm === 'neg' ? tx('Kulang ang stock. Pindutin ulit para ituloy', 'Not enough stock. Tap again to go on') : tx('I-save ang galaw', 'Save movement')}</button></div>` : ''}`}
  </form>
  <div class="card"><h3>${tx('Kasaysayan', 'History')}</h3><div class="grid"><label>${tx('Uri', 'Kind')}<select id="h-t">${opt('', tx('Lahat', 'All'), h.t)}${TYPES.map(t => opt(t, n[t], h.t)).join('')}</select></label><label>${tx('Lugar', 'Location')}<select id="h-loc">${locOpts(h.loc, true)}</select></label></div>
    ${hist.length ? `<div class="list" id="hist">${hist.slice(0, h.n).map(m => moveRow(m, true)).join('')}</div>${hist.length > h.n ? `<button data-act="morehist">${tx('Ipakita pa', 'Show more')} (${hist.length - h.n})</button>` : ''}` : empty(tx('Wala pang galaw.', 'No movements yet.'))}</div>`;
}
function saveMove() {
  const g = U.g, v = id => $(id) ? $(id).value : '', note = txt(v('g-note'), 140), q = parseQty(v('g-qty')), x = {};
  if (note) x.note = note;
  if (q === null || q <= 0) return toast(tx('Ilagay kung ilan (numero na higit sa 0).', 'Enter how many (a number above 0).'));
  if (g.t === 'ret') {
    const o = openLoans(S.moves).find(l => l.id === g.loan); if (!o) return; if (q > o.left) return toast(tx('Higit iyan sa hindi pa naisasauli (', 'That is more than what is still out (') + fq(o.left) + ').');
    const loc = L(v('g-loc')) ? v('g-loc') : o.loc; addMoves([mk('ret', o.item, loc, q, Object.assign(x, { ref: o.id, who: o.who }))]); done(tx('Naitala ang sauli', 'Return recorded')); return;
  }
  const name = v('g-item').trim().toLowerCase(), it = liveItems().find(i => i.name.toLowerCase() === name), loc = v('g-loc');
  if (!it) return toast(tx('Piliin ang item mula sa listahan.', 'Pick the item from the list.'));
  if (!L(loc)) return;
  const who = txt(v('g-who'), 60); if (who) x.who = who;
  let list;
  if (g.t === 'in') list = [mk('in', it.id, loc, q, x)];
  else if (g.t === 'adj') { const dir = v('g-dir') === '1' ? 1 : -1; x.rsn = REASONS.includes(v('g-rsn')) ? v('g-rsn') : 'iba'; list = [mk('adj', it.id, loc, dir * q, x)]; }
  else if (g.t === 'xfer') { const to = v('g-to'); if (!L(to) || to === loc) return toast(tx('Pumili ng ibang lugar na paglilipatan.', 'Choose a different location to move to.')); const ref = uid(); list = [mk('xfer', it.id, loc, -q, Object.assign({ ref }, x)), mk('xfer', it.id, to, q, Object.assign({ ref }, x))]; }
  else { if (g.t === 'lend') { if (!who) return toast(tx('Ilagay kung sino ang humiram.', 'Enter who borrowed it.')); if (/^\d{4}-\d\d-\d\d$/.test(v('g-due'))) x.due = v('g-due'); } list = [mk(g.t, it.id, loc, -q, x)]; }
  if (list[0].q < 0 && qty(it.id, loc) + list[0].q < 0 && U.arm !== 'neg') { U.arm = 'neg'; $('g-save').textContent = tx('Kulang ang stock. Pindutin ulit para ituloy', 'Not enough stock. Tap again to go on'); $('g-hint').textContent = tx('May ', 'Only ') + fq(qty(it.id, loc)) + ' ' + it.unit + tx(' lang sa ', ' at ') + L(loc).name + tx('. Kung itutuloy, magiging negatibo ang stock: bilangin ulit pagkatapos.', '. If you go on, stock goes negative: count again afterwards.'); return; }
  addMoves(list); g.item = it.id; done(TN()[g.t] + ': ' + fq(q) + ' ' + it.unit + ' ' + it.name);
}
function done(msg) { if (S.meta.sample) { S.meta.sample = false; saveMeta(); } U.arm = null; render(); toast(msg); }
function reverse(id) {
  const m = S.moves.find(x => x.id === id); if (!m || m.t === 'rev' || m.rev || S.moves.some(x => x.rev === id)) return;
  const rows = m.t === 'xfer' && m.ref ? S.moves.filter(x => x.t === 'xfer' && x.ref === m.ref) : [m];
  if (m.t === 'lend' && S.moves.some(x => x.t === 'ret' && x.ref === m.id)) return toast(tx('May naisauli na rito. Baligtarin muna ang sauli.', 'Part of this was already returned. Reverse the return first.'));
  addMoves(rows.map(r => mk('rev', r.item, r.loc, -r.q, { rev: r.id, note: TN()[r.t] })));
  if (m.t === 'ret') { /* bumabalik sa pagkakahiram ang isinauli */ const last = S.moves[S.moves.length - 1]; last.t = 'ret'; last.ref = m.ref; delete last.note; put(null, [last]); }
  done(tx('Nabaligtad ang galaw', 'Movement reversed'));
}

/* ---------- BILANG (stock count) ---------- */
const CKEY = 'bodega-count-draft';
function loadDraft() { if (U.cnt) return; try { const d = JSON.parse(localStorage.getItem(CKEY) || 'null'); if (d && L(d.loc) && d.v && typeof d.v === 'object') U.cnt = { loc: d.loc, cat: txt(d.cat, 40), v: d.v }; } catch (e) {} }
const saveDraft = () => { try { if (U.cnt) localStorage.setItem(CKEY, JSON.stringify(U.cnt)); else localStorage.removeItem(CKEY); } catch (e) {} };
function vBilang() {
  loadDraft(); const c = U.cnt, v = $('v-bilang');
  if (!c) { v.innerHTML = `<h2>${tx('Bilang ng stock', 'Stock count')}</h2><form class="card" id="cstart"><p>${tx('Bilangin ang aktuwal na laman ng isang lugar. Ang hindi mo lalagyan ng bilang ay hindi magagalaw, kaya puwedeng ilang item lang.', 'Count what is really in one location. Anything you leave blank is not touched, so you can count just a few items.')}</p><div class="grid"><label>${tx('Lugar', 'Location')}<select id="c-loc">${locOpts('')}</select></label><label>${tx('Kategorya', 'Category')}<select id="c-cat">${opt('', tx('Lahat', 'All'), '')}${cats().map(x => opt(x, x, '')).join('')}</select></label></div><div class="btns"><button class="primary">${tx('Simulan ang bilang', 'Start counting')}</button></div></form>`; return; }
  const list = liveItems().filter(i => !c.cat || i.cat === c.cat).sort((a, b) => a.name.localeCompare(b.name)), filled = list.filter(i => parseQty(c.v[i.id]) !== null).length;
  v.innerHTML = `<h2>${tx('Bilang', 'Count')}: ${esc(L(c.loc).name)}${c.cat ? ' · ' + esc(c.cat) : ''}</h2>
  <form class="card" id="cform"><p class="small muted">${tx('Isulat ang nabilang. Iwanang blangko ang hindi binilang. Naka-save ang sinusulat mo sa phone na ito kahit isara ang app.', 'Type what you counted. Leave blank what you did not count. What you type stays on this phone even if you close the app.')}</p>
    ${list.length ? `<div class="scroll" tabindex="0" role="region" aria-label="${tx('Mga item', 'Items')}"><table><thead><tr><th>Item</th><th class="num">${tx('Nasa record', 'On record')}</th><th class="num">${tx('Nabilang', 'Counted')}</th></tr></thead><tbody>${list.map(i => `<tr><td>${esc(i.name)}<br><span class="small muted">${esc(i.unit)}</span></td><td class="num">${fq(qty(i.id, c.loc))}</td><td class="num count"><input inputmode="decimal" data-cnt="${i.id}" value="${esc(c.v[i.id] ?? '')}" aria-label="${tx('Nabilang na', 'Counted')} ${esc(i.name)}" autocomplete="off"></td></tr>`).join('')}</tbody></table></div>` : empty(tx('Walang item dito.', 'No items here.'))}
    <p class="small" id="c-n" role="status">${filled} ${tx('sa', 'of')} ${list.length} ${tx('ang may bilang', 'counted')}</p>
    <div class="btns"><button class="primary">${tx('I-save ang bilang', 'Save the count')}</button><button type="button" data-act="cdrop" class="danger">${U.arm === 'cdrop' ? tx('Pindutin ulit para itapon', 'Tap again to discard') : tx('Itapon ang bilang na ito', 'Discard this count')}</button></div></form>`;
}
function saveCount() {
  const c = U.cnt; if (!c || !L(c.loc)) return; const ref = uid(), list = []; let diff = 0, bad = 0;
  for (const i of liveItems()) { if (c.cat && i.cat !== c.cat) continue; const raw = c.v[i.id]; if (raw === undefined || String(raw).trim() === '') continue; const n = parseQty(raw); if (n === null) { bad++; continue; } const d = q3(n - qty(i.id, c.loc)); if (d) diff++; list.push(mk('count', i.id, c.loc, d, { cnt: n, ref })); }
  if (bad) return toast(bad + tx(' ang hindi mabasang numero. Ayusin muna.', ' could not be read as a number. Fix them first.'));
  if (!list.length) return toast(tx('Wala ka pang nailalagay na bilang.', 'You have not entered any count yet.'));
  addMoves(list); U.cnt = null; saveDraft(); done(list.length + tx(' item ang nabilang, ', ' counted, ') + diff + tx(' ang may pagkakaiba', ' with a difference'));
}

/* ---------- LUGAR ---------- */
function vLugar() {
  $('v-lugar').innerHTML = `<h2>${tx('Mga lugar', 'Locations')}</h2><p class="muted">${tx('Bodega, site, opisina, annex ng simbahan: bawat isa ay may sariling stock at sariling min level.', 'Storeroom, site, office, church annex: each has its own stock and its own minimum levels.')}</p>
  <div class="card"><div class="list" id="llist">${S.locs.map(l => { const n = liveItems().filter(i => qty(i.id, l.id) !== 0).length; return U.edit === 'L' + l.id ? `<form class="item" id="lform" data-id="${l.id}"><label>${tx('Pangalan ng lugar', 'Location name')}<input id="l-name" maxlength="60" value="${esc(l.name)}" autocomplete="off"></label><div class="btns"><button class="primary">${tx('I-save', 'Save')}</button><button type="button" data-act="cancel">${tx('Huwag na', 'Cancel')}</button></div></form>` : `<div class="item"><div><b>${esc(l.name)}</b>${l.arch ? ' <span class="pill">' + tx('Naka-archive', 'Archived') + '</span>' : ''}<br><span class="small muted">${n} ${tx('item na may stock', n === 1 ? 'item in stock' : 'items in stock')}</span></div><div class="btns">${l.arch ? '' : `<button data-act="ledit" data-id="${l.id}">${tx('Palitan ang pangalan', 'Rename')}</button>`}<button data-act="larch" data-id="${l.id}">${l.arch ? tx('Ibalik', 'Restore') : tx('I-archive', 'Archive')}</button></div></div>`; }).join('')}</div></div>
  <form class="card" id="lnew"><h3>${tx('Magdagdag ng lugar', 'Add a location')}</h3><label>${tx('Pangalan ng lugar', 'Location name')}<input id="ln-name" maxlength="60" autocomplete="off" placeholder="${tx('hal. Site B', 'e.g. Site B')}"></label><div class="btns"><button class="primary">${tx('Idagdag', 'Add')}</button></div></form>`;
}

/* ---------- IBA PA: pangalan, backup, export, tungkol ---------- */
const hasRecords = () => !S.meta.sample && (S.items.length > 0 || S.moves.length > 0);
function bkLevel() { const m = S.meta; if (!m.bkAt) return 'bad'; const days = (Date.now() - m.bkAt) / 864e5; return m.chg === 0 || days < 3 ? 'ok' : days < 10 ? 'warn' : 'bad'; }
function bkText() { const m = S.meta; if (!m.bkAt) return tx('Wala pang backup. Nasa phone na ito lang ang records ng Bodega.', 'No backup yet. Bodega\'s records are only on this phone.'); const d = Math.floor((Date.now() - m.bkAt) / 864e5); return tx('Huling backup: ', 'Last backup: ') + (d === 0 ? tx('ngayong araw', 'today') : d + tx(' araw na ang nakalipas', d === 1 ? ' day ago' : ' days ago')) + (m.chg ? ' · ' + m.chg + tx(' pagbabago mula noon', m.chg === 1 ? ' change since' : ' changes since') : ''); }
const bkJson = () => JSON.stringify({ app: 'dunong-bodega', v: 1, at: new Date().toISOString(), meta: S.meta, locs: S.locs, items: S.items, moves: S.moves });
function download(name, text, type) { const a = document.createElement('a'), u = URL.createObjectURL(new Blob([text], { type })); a.href = u; a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 4000); }
function bkDownload() { download('bodega-backup-' + isoDay(today()) + '.json', bkJson(), 'application/json'); S.meta.bkAt = Date.now(); S.meta.chg = 0; saveMeta(); render(); toast(tx('Na-download ang backup. Itago ito sa labas ng phone (Google Drive, email, o ibang phone).', 'Backup downloaded. Keep it outside this phone (Google Drive, email or another phone).')); }
function bkRead(text) { let d = null; try { d = JSON.parse(text); } catch (e) {} const c = d && d.app === 'dunong-bodega' ? cleanAll(d) : null; if (!c) return toast(tx('Hindi ito backup ng Bodega.', 'That is not a Bodega backup.')); U.pend = c; render(); const b = $('bkyes'); if (b) b.focus(); }
async function bkApply() { const c = U.pend; U.pend = null; c.meta.sample = false; c.meta.dev = S.meta.dev; c.meta.bkAt = Date.now(); c.meta.chg = 0; S = c; rebuild(); U.cnt = null; saveDraft(); if (BROKEN) { DB = await openDB(); BROKEN = false; } replaceAll().then(() => { render(); toast(tx('Naibalik ang backup.', 'Backup restored.')); }); }
const cell = v => { v = String(v ?? ''); if (/^[=+\-@\t\r]/.test(v)) v = "'" + v; return /[",\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; };
function csvStock() { const rows = [['Item', 'Category', 'Unit', 'Code', 'Location', 'Stock', 'Min level', 'Cost per unit']]; for (const i of liveItems()) for (const l of liveLocs()) rows.push([i.name, i.cat, i.unit, i.code, l.name, qty(i.id, l.id), i.min[l.id] || '', i.cost || '']); return '\ufeff' + rows.map(r => r.map(cell).join(',')).join('\r\n'); }
function csvMoves() { const n = TN(), rows = [['Date', 'Kind', 'Item', 'Location', 'Quantity', 'To / from', 'Due back', 'Reason', 'Note', 'By']]; for (const m of S.moves.slice().sort((a, b) => a.at - b.at)) rows.push([new Date(m.at).toISOString(), n[m.t], (I(m.item) || {}).name, (L(m.loc) || {}).name, m.q, m.who || '', m.due || '', m.rsn ? RN()[m.rsn] : '', m.note || '', m.by || '']); return '\ufeff' + rows.map(r => r.map(cell).join(',')).join('\r\n'); }
function vIba() {
  const m = S.meta, p = U.pend;
  $('v-iba').innerHTML = `<h2>${tx('Iba pa', 'More')}</h2>
  ${p ? `<div class="card note warn" id="bkask"><b>${tx('Ibalik ang backup na ito?', 'Restore this backup?')}</b><p>${esc(p.meta.co || '—')}: ${p.items.length} items, ${p.locs.length} ${tx('lugar', 'locations')}, ${p.moves.length} ${tx('galaw', 'movements')}. ${tx('Papalitan nito ang lahat ng nasa phone na ito ngayon.', 'It replaces everything on this phone now.')}</p><div class="btns"><button class="primary" id="bkyes" data-act="bkyes">${tx('Oo, ibalik', 'Yes, restore')}</button><button data-act="bkno">${tx('Huwag', 'No')}</button></div></div>` : ''}
  <div class="card"><h3>${tx('Kompanya o simbahan', 'Company or church')}</h3><div class="grid"><label>${tx('Pangalan', 'Name')}<input id="m-co" maxlength="60" value="${esc(m.sample ? '' : m.co)}" autocomplete="off"></label><label>${tx('Pangalan mo (lalabas sa bawat galaw)', 'Your name (shown on each movement)')}<input id="m-me" maxlength="40" value="${esc(m.me)}" autocomplete="off"></label></div></div>
  <div class="card" id="backup"><h3>Backup</h3>
    <p class="note warn"><b>${tx('Test version ito: isang phone pa lang.', 'This is a test version: one phone only.')}</b> ${tx('Nasa browser ng phone na ito lang ang records. Mawawala ang mga ito kapag nabura ang browser data, nasira o nawala ang phone. Mag-download ng backup at itago sa labas ng phone.', 'The records live only in this phone\'s browser. They are lost if the browser data is cleared, or the phone breaks or goes missing. Download a backup and keep it outside the phone.')}</p>
    <p class="small">${esc(bkText())}</p>
    <div class="btns"><button class="primary" data-act="bkfile">${tx('I-download ang backup file', 'Download the backup file')}</button><label class="btn" for="bkpick">${tx('Ibalik mula sa backup file', 'Restore from a backup file')}</label><input type="file" id="bkpick" accept=".json,application/json" hidden></div>
    <div class="btns"><button data-act="csvstock">${tx('Listahan ng stock (CSV)', 'Stock list (CSV)')}</button><button data-act="csvmoves">${tx('Lahat ng galaw (CSV)', 'All movements (CSV)')}</button></div></div>
  <div class="card prose"><h3>${tx('Tinda o Bodega?', 'Tinda or Bodega?')}</h3><p>${tx('<b>Nagbebenta ka?</b> Gamitin ang <a href="/tinda/">Tinda</a>: may cart, sukli, resibo at utang ng suki. <b>Nag-iimbak at naglalabas ng gamit at materyales?</b> Bodega ito: lumalabas ang stock sa tao, project o ministry, nalilipat sa ibang lugar, at napapahiram.', '<b>Do you sell?</b> Use <a href="/tinda/">Tinda</a>: it has a cart, change, receipts and customer credit. <b>Do you store and give out supplies and materials?</b> That is Bodega: stock goes out to a person, project or ministry, moves between locations, and can be lent.')}</p></div>
  <div class="card prose"><h3>${tx('Ano pa ang darating', 'What is coming')}</h3><ul><li>${tx('Suppliers at purchase orders', 'Suppliers and purchase orders')}</li><li>${tx('Payables at receivables na may due dates', 'Payables and receivables with due dates')}</li><li>${tx('Maraming tao sa iisang kompanya: sync, roles at notification sa phone', 'Many people in one company: sync, roles and phone notifications')}</li></ul><p class="small muted">${tx('May napansin o gustong idagdag? Sabihin kay Dunong.', 'Noticed something or want a feature? Tell Dunong.')}</p></div>
  <div class="card"><h3>${tx('Burahin lahat', 'Delete everything')}</h3><p class="small muted">${tx('Buburahin ang lahat ng item, lugar at galaw sa phone na ito. Hindi na maibabalik kung walang backup.', 'Deletes every item, location and movement on this phone. It cannot be brought back without a backup.')}</p><div class="btns"><button class="danger" data-act="wipe">${U.arm === 'wipe' ? tx('Pindutin ulit para burahin lahat', 'Tap again to delete everything') : tx('Burahin lahat', 'Delete everything')}</button></div></div>`;
}

/* ---------- render at events ---------- */
const VIEWS = { buod: vBuod, items: vItems, galaw: vGalaw, bilang: vBilang, lugar: vLugar, iba: vIba };
const TABN = () => ({ buod: tx('Buod', 'Summary'), items: 'Items', galaw: tx('Galaw', 'Movements'), bilang: tx('Bilang', 'Count'), lugar: tx('Lugar', 'Locations'), iba: tx('Iba pa', 'More') });
function setLang(l) { LANG = l === 'en' ? 'en' : 'tl'; try { localStorage.setItem('asenso-lang', LANG); } catch (e) {} if (S.meta.sample) { const dev = S.meta.dev; S = sample(); S.meta.dev = dev; rebuild(); } render(); }
function chrome() {
  document.documentElement.lang = LANG === 'en' ? 'en' : 'fil';
  $('eco').innerHTML = tx('📦 <b>Para ito sa nag-iimbak at naglalabas ng gamit at materyales.</b> Nagbebenta ka sa tindahan? Gamitin ang <a href="/tinda/">Tinda</a>.', '📦 <b>This is for storing and giving out supplies and materials.</b> Selling in a store? Use <a href="/tinda/">Tinda</a>.');
  $('credit').innerHTML = tx('Bahagi ng <a href="/">Dunong Asenso</a>: <b>Bodega</b> · <a href="/tinda/">Tinda</a> · <a href="/puhunan/">Puhunan</a> · <a href="/kasama/">Kasama</a> · <a href="/sahod/">Sahod</a> · <a href="/hiram/">Hiram</a><br>Gawa ng <a href="https://dunong.org">Dunong</a>. Libre.', 'Part of <a href="/">Dunong Asenso</a>: <b>Bodega</b> · <a href="/tinda/">Tinda</a> · <a href="/puhunan/">Puhunan</a> · <a href="/kasama/">Kasama</a> · <a href="/sahod/">Sahod</a> · <a href="/hiram/">Hiram</a><br>Made by <a href="https://dunong.org">Dunong</a>. Free.');
  document.querySelector('.tabs').setAttribute('aria-label', tx('Mga bahagi', 'Sections')); $('tagline').textContent = tx('Inventory ng gamit at materyales ng kompanya at simbahan', 'Inventory of supplies and materials for companies and churches');
  const n = TABN(); document.querySelectorAll('.tabs a').forEach(a => { a.textContent = n[a.getAttribute('href').slice(1)]; });
  document.querySelectorAll('[data-setlang]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.setlang === LANG)));
}
function route() {
  let raw = location.hash.slice(1); try { raw = decodeURIComponent(raw); } catch (e) { raw = ''; } const p = raw.slice(0, 200).split('/'); U.tab = TABS.includes(p[0]) ? p[0] : 'buod'; U.arg = p.slice(1);
  if (U.tab === 'galaw' && U.arg[0]) { const t = U.arg[0]; if (['in', 'out', 'xfer', 'lend', 'ret', 'adj'].includes(t)) { U.g.t = t; if (t === 'ret') { if (U.arg[1]) U.g.loan = U.arg[1]; } else { if (I(U.arg[1])) U.g.item = U.arg[1]; if (L(U.arg[2])) U.g.loc = U.arg[2]; } } }
}
function render() {
  if (!READY) return; chrome();
  document.querySelectorAll('.tabs a').forEach(a => a.getAttribute('href') === '#' + U.tab ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  TABS.forEach(t => $('v-' + t).classList.toggle('on', t === U.tab));
  $('banner').innerHTML = (S.meta.sample ? '<div class="banner"><span><b>' + tx('Halimbawa lang ang nakikita mo.', 'You are looking at sample data.') + '</b> ' + tx('Subukan mo muna, o magsimula sa sarili mong listahan.', 'Try it out, or start your own list.') + '</span><button data-act="start">' + tx('Burahin ang halimbawa at magsimula', 'Clear the sample and start') + '</button></div>' : '') + (BROKEN ? '<div class="banner"><span><b>' + tx('Hindi mabasa ang records ng Bodega sa phone na ito.', 'Bodega\'s records on this phone could not be read.') + '</b> ' + tx('Hindi namin ginalaw ang mga ito. Ibalik ang huli mong backup sa Iba pa, o sabihan si Dunong.', 'We left them untouched. Restore your latest backup under More, or tell Dunong.') + '</span></div>' : '') + (MEM ? '<div class="banner"><span>' + tx('Hindi makapag-save ang browser na ito (private o naka-block ang storage). Mawawala ang ilalagay mo pagsara.', 'This browser cannot save (private mode or storage is blocked). What you enter is lost when you close it.') + '</span></div>' : '');
  $('bkline').innerHTML = hasRecords() && U.tab !== 'iba' ? `<p class="note ${bkLevel() === 'ok' ? '' : bkLevel() === 'bad' ? 'bad' : 'warn'} small bkline"><span>${esc(bkText())}</span>${bkLevel() === 'ok' ? '' : `<a class="btn" href="#iba">${tx('I-backup', 'Back up')}</a>`}</p>` : '';
  VIEWS[U.tab]();
}
function go(h) { if (location.hash === '#' + h) { route(); render(); } else location.hash = h; window.scrollTo(0, 0); }
function arm(k) { if (U.arm === k) { U.arm = null; return true; } U.arm = k; render(); return false; }
function start() { const dev = S.meta.dev; S = { meta: newMeta(), locs: [{ id: uid(), name: tx('Main bodega', 'Main storeroom'), arch: false, u: Date.now(), c: Date.now() }], items: [], moves: [] }; S.meta.dev = dev; rebuild(); U.cnt = null; saveDraft(); U.g = { t: 'in', item: '', loc: '', to: '', loan: '' }; return replaceAll(); }

document.addEventListener('click', e => {
  const lg = e.target.closest('[data-setlang]'); if (lg) { setLang(lg.dataset.setlang); return; }
  const ty = e.target.closest('[data-type]'); if (ty) { U.g.t = ty.dataset.type; U.arm = null; render(); const b = document.querySelector('[data-type="' + U.g.t + '"]'); if (b) b.focus(); return; }
  const b = e.target.closest('[data-act]'); if (!b) return;
  const a = b.dataset.act, id = b.dataset.id;
  if (a === 'start') start().then(() => { go('items/new'); toast(tx('Malinis na. Idagdag ang una mong item.', 'All clear. Add your first item.')); });
  else if (a === 'cancel') { U.edit = null; if (U.tab === 'items' && U.arg[0] === 'new') go('items'); else render(); }
  else if (a === 'edit') { U.edit = id; render(); }
  else if (a === 'more') { U.n += 100; $('ilist').innerHTML = itemRows(); }
  else if (a === 'morehist') { U.hist.n += 60; render(); }
  else if (a === 'arch') { const i = I(id); if (!i) return; if (!i.arch && total(i.id) !== 0) return toast(tx('May stock pa ito. Ilabas o ayusin muna hanggang 0.', 'It still has stock. Issue or adjust it down to 0 first.')); if (i.arch || arm('arch' + id)) { i.arch = !i.arch; i.u = Date.now(); put([recItem(i)]); touch(); render(); } }
  else if (a === 'rev') { if (arm('rev' + id)) reverse(id); }
  else if (a === 'cdrop') { if (arm('cdrop')) { U.cnt = null; saveDraft(); render(); } }
  else if (a === 'ledit') { U.edit = 'L' + id; render(); const f = $('l-name'); if (f) f.focus(); }
  else if (a === 'larch') { const l = L(id); if (!l) return; if (!l.arch) { if (liveLocs().length < 2) return toast(tx('Kailangan ng kahit isang lugar.', 'At least one location is needed.')); if (S.items.some(i => qty(i.id, l.id) !== 0)) return toast(tx('May stock pa rito. Ilipat muna sa ibang lugar.', 'There is still stock here. Transfer it elsewhere first.')); } l.arch = !l.arch; l.u = Date.now(); put([recLoc(l)]); touch(); render(); }
  else if (a === 'bkfile') bkDownload();
  else if (a === 'bkyes') { if (U.pend) bkApply(); }
  else if (a === 'bkno') { U.pend = null; render(); }
  else if (a === 'csvstock') download('bodega-stock-' + isoDay(today()) + '.csv', csvStock(), 'text/csv');
  else if (a === 'csvmoves') download('bodega-galaw-' + isoDay(today()) + '.csv', csvMoves(), 'text/csv');
  else if (a === 'wipe') { if (arm('wipe')) { const dev = S.meta.dev; S = sample(); S.meta.dev = dev; rebuild(); U.cnt = null; saveDraft(); replaceAll().then(() => { go('buod'); toast(tx('Nabura na. Halimbawa ulit ang nakikita.', 'Deleted. Showing the sample again.')); }); } }
});
document.addEventListener('submit', e => {
  e.preventDefault(); const f = e.target.id;
  if (f === 'gform') saveMove();
  else if (f === 'cform') saveCount();
  else if (f === 'cstart') { if (!L($('c-loc').value)) return; U.cnt = { loc: $('c-loc').value, cat: $('c-cat').value, v: {} }; saveDraft(); render(); }
  else if (f === 'iform') {
    const id = e.target.dataset.id, old = id && I(id), name = txt($('i-name').value, 80);
    if (!name) return toast(tx('Ilagay ang pangalan ng item.', 'Enter the item name.'));
    if (S.items.some(x => x.id !== id && !x.arch && x.name.toLowerCase() === name.toLowerCase())) return toast(tx('May item nang ganyan ang pangalan.', 'An item with that name already exists.'));
    const costRaw = $('i-cost').value.trim(), cost = costRaw === '' ? 0 : parseQty(costRaw); if (cost === null) return toast(tx('Hindi mabasa ang halaga.', 'Could not read the cost.'));
    const min = Object.assign({}, old ? old.min : {}); let bad = false;
    e.target.querySelectorAll('[data-min]').forEach(x => { const r = x.value.trim(); if (r === '') delete min[x.dataset.min]; else { const n = parseQty(r); if (n === null) bad = true; else if (n > 0) min[x.dataset.min] = n; else delete min[x.dataset.min]; } });
    const open = []; e.target.querySelectorAll('[data-open]').forEach(x => { const r = x.value.trim(); if (r !== '') { const n = parseQty(r); if (n === null) bad = true; else if (n > 0) open.push([x.dataset.open, n]); } });
    if (bad) return toast(tx('May numerong hindi mabasa.', 'A number could not be read.'));
    const it = { id: id || uid(), name, cat: txt($('i-cat').value, 40), unit: txt($('i-unit').value, 16) || 'pc', code: txt($('i-code').value, 40), cost: Math.round(cost * 100) / 100, min, arch: false, u: Date.now(), c: old ? old.c : Date.now() };
    if (old) S.items[S.items.indexOf(old)] = it; else S.items.push(it);
    put([recItem(it)]); if (open.length) addMoves(open.map(([loc, n]) => mk('in', it.id, loc, n, { note: tx('Panimulang stock', 'Opening stock') }))); else touch();
    U.edit = null; if (S.meta.sample) { S.meta.sample = false; saveMeta(); } toast(tx('Na-save ang ', 'Saved ') + it.name); go('items/' + it.id);
  }
  else if (f === 'lform' || f === 'lnew') {
    const id = e.target.dataset.id, name = txt($(f === 'lform' ? 'l-name' : 'ln-name').value, 60);
    if (!name) return toast(tx('Ilagay ang pangalan ng lugar.', 'Enter the location name.'));
    if (S.locs.some(l => l.id !== id && l.name.toLowerCase() === name.toLowerCase())) return toast(tx('May lugar nang ganyan ang pangalan.', 'A location with that name already exists.'));
    let l; if (id) { l = L(id); l.name = name; l.u = Date.now(); } else { l = { id: uid(), name, arch: false, u: Date.now(), c: Math.max(Date.now(), ...S.locs.map(x => x.c + 1)) }; S.locs.push(l); }
    put([recLoc(l)]); touch(); U.edit = null; if (S.meta.sample) { S.meta.sample = false; saveMeta(); } render(); toast(tx('Na-save ang ', 'Saved ') + name);
  }
});
document.addEventListener('change', e => {
  const t = e.target, id = t.id;
  if (id === 'f-loc') { U.f.loc = t.value; $('ilist').innerHTML = itemRows(); }
  else if (id === 'f-cat') { U.f.cat = t.value; $('ilist').innerHTML = itemRows(); }
  else if (id === 'f-low') { U.f.low = t.checked; $('ilist').innerHTML = itemRows(); }
  else if (id === 'g-loc' && U.g.t !== 'ret') { U.g.loc = t.value; U.arm = null; if (U.g.t === 'xfer') { keep(); render(); } else $('g-hint').textContent = hintText(); }
  else if (id === 'g-to') { U.g.to = t.value; $('g-hint').textContent = hintText(); }
  else if (id === 'g-loan') { U.g.loan = t.value; render(); }
  else if (id === 'g-item') { pickItem(t.value); }
  else if (id === 'h-t') { U.hist.t = t.value; U.hist.n = 30; render(); }
  else if (id === 'h-loc') { U.hist.loc = t.value; U.hist.n = 30; render(); }
  else if (id === 'm-co') { S.meta.co = txt(t.value, 60); if (S.meta.sample) S.meta.sample = false; touch(); render(); }
  else if (id === 'm-me') { S.meta.me = txt(t.value, 40); touch(); }
  else if (id === 'bkpick') { const f = t.files && t.files[0]; if (!f) return; if (f.size > 60e6) { toast(tx('Masyadong malaki ang file para maging backup ng Bodega.', 'That file is too large to be a Bodega backup.')); t.value = ''; return; } const r = new FileReader(); r.onload = () => bkRead(String(r.result || '')); r.onerror = () => toast(tx('Hindi mabasa ang file.', 'Could not read the file.')); r.readAsText(f); }
});
function pickItem(v) { const n = String(v).trim().toLowerCase(), it = liveItems().find(i => i.name.toLowerCase() === n); U.g.item = it ? it.id : ''; U.arm = null; const h = $('g-hint'); if (h) h.textContent = hintText(); }
// Itabi ang nai-type na bago mag-render ulit ang form ng galaw
function keep() { const vals = {}; ['g-qty', 'g-who', 'g-note', 'g-due'].forEach(k => { if ($(k)) vals[k] = $(k).value; }); setTimeout(() => Object.keys(vals).forEach(k => { if ($(k)) $(k).value = vals[k]; }), 0); }
document.addEventListener('input', e => {
  const t = e.target, id = t.id;
  if (id === 'f-q') { U.f.q = t.value; U.n = 60; $('ilist').innerHTML = itemRows(); }
  else if (id === 'g-item') pickItem(t.value);
  else if (id === 'g-qty' && U.arm === 'neg') { U.arm = null; $('g-save').textContent = tx('I-save ang galaw', 'Save movement'); $('g-hint').textContent = hintText(); }
  else if (t.dataset.cnt && U.cnt) { U.cnt.v[t.dataset.cnt] = t.value; saveDraft(); const n = document.querySelectorAll('[data-cnt]'), f = [...n].filter(x => parseQty(x.value) !== null).length; $('c-n').textContent = f + ' ' + tx('sa', 'of') + ' ' + n.length + ' ' + tx('ang may bilang', 'counted'); }
});
addEventListener('hashchange', () => { U.edit = null; U.arm = null; U.hist.n = 30; route(); render(); });

/* ---------- simula ---------- */
(async function boot() {
  DB = await openDB(); let loaded = null;
  if (DB) { const recs = await allOf('recs'), moves = await allOf('moves'); if (recs.length) loaded = cleanAll({ meta: recs.find(r => r.id === 'meta'), locs: recs.filter(r => r.k === 'loc').map(r => Object.assign({}, r, { id: String(r.id).slice(1) })), items: recs.filter(r => r.k === 'item').map(r => Object.assign({}, r, { id: String(r.id).slice(1) })), moves });
    // May laman pero hindi mabasa: huwag galawin ang nasa phone, para may maisalba pa
    if (recs.length && !loaded) { BROKEN = true; DB = null; } }
  else MEM = true;
  if (loaded) S = loaded; else { S = sample(); }
  if (S.meta.sample) { const dev = S.meta.dev; S = sample(); S.meta.dev = dev; }
  rebuild(); if (!loaded && !BROKEN) await replaceAll();
  try { if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => {}); } catch (e) {}
  READY = true; route(); render(); document.documentElement.dataset.ready = '1';
})();
window.BODEGA = { get state() { return S; }, qty, total, alerts, openLoans: () => openLoans(S.moves), stockOf, level, parseQty, q3, bkJson, csvStock };
})();
