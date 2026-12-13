/* Tinda sync API. Made by Dunong (https://dunong.org).
   A store has a code (like "alingnena-4821") and a store PIN. A phone that knows both gets a token.
   Records are opaque JSON; the server only orders them so phones can pull what is new. */
const KINDS = new Set(['settings', 'products', 'customers', 'staff', 'suppliers', 'counts',
  'sales', 'credit', 'expenses', 'closes', 'invlog', 'shifts', 'timecards', 'orders', 'tickets', 'refunds', 'mods']);
const MAX_PUSH = 200, PAGE = 1000, MAX_REC = 200000, ROWS_PER_STMT = 24;

export default {
  async fetch(req, env) {
    const origin = req.headers.get('origin') || '';
    const allowed = (env.ALLOWED_ORIGINS || '').split(',').map(s => s.trim());
    const cors = {
      'access-control-allow-origin': allowed.includes(origin) ? origin : allowed[0] || '*',
      'access-control-allow-headers': 'content-type, authorization',
      'access-control-allow-methods': 'GET, POST, OPTIONS',
      'access-control-max-age': '86400', 'vary': 'origin',
    };
    if (req.method === 'OPTIONS') return new Response(null, { headers: cors });
    const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { ...cors, 'content-type': 'application/json' } });
    try {
      const url = new URL(req.url);
      const p = url.pathname;
      const body = req.method === 'POST' ? await req.json().catch(() => ({})) : {};
      if (p === '/' || p === '/health') return json({ ok: true, app: 'tinda-sync' });
      if (p === '/store/create' && req.method === 'POST') return json(await createStore(env, body, req), 200);
      if (p === '/store/join' && req.method === 'POST') return json(await joinStore(env, body));

      const auth = await device(env, req);
      if (!auth) return json({ error: 'not signed in' }, 401);
      if (p === '/device/trust' && req.method === 'POST') return json(await trustDevice(env, auth, body));
      if (p === '/push' && req.method === 'POST') return json(await push(env, auth, body));
      if (p === '/pull') return json(await pull(env, auth, +url.searchParams.get('since') || 0));
      if (p === '/devices') return json(await devices(env, auth));
      if (p === '/devices/revoke' && req.method === 'POST') return json(await revoke(env, auth, body));
      if (p === '/store/pin' && req.method === 'POST') return json(await changePin(env, auth, body));
      if (p === '/store/delete' && req.method === 'POST') return json(await deleteStore(env, auth, body));
      return json({ error: 'not found' }, 404);
    } catch (e) {
      const status = e.status || 500;
      return json({ error: status === 500 ? 'server error' : e.message }, status);
    }
  },
};

const fail = (status, message) => Object.assign(new Error(message), { status });
const hex = buf => [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('');
const sha = async s => hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)));
const rand = n => hex(crypto.getRandomValues(new Uint8Array(n)));
/* PINs are kept as slow salted hashes (PBKDF2, 100,000 rounds). The app uses the same formula for staff PINs. */
async function pbkdf2(pin, salt) {
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(String(pin)), 'PBKDF2', false, ['deriveBits']);
  return 'p2$' + hex(await crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: new TextEncoder().encode(String(salt)), iterations: 100000 }, key, 256));
}
const pinHash = pbkdf2;
/* Phones that are not owner phones may not change these kinds once the store has an owner with a PIN. */
const OWNER_KINDS = new Set(['staff', 'settings']);
const OWNER_ONLY = 'Only the owner can do this. Log in with the owner PIN on this phone while online, then try again.';
async function hasOwner(env, storeId) {
  const { results } = await env.DB.prepare("SELECT data FROM records WHERE store_id = ? AND kind = 'staff' AND data IS NOT NULL").bind(storeId).all();
  return (results || []).some(r => { try { const d = JSON.parse(r.data); return d.role === 'owner' && d.active !== false; } catch (e) { return false; } });
}
const validPin = pin => /^\d{6,10}$/.test(String(pin || ''));
const clean = (s, n) => String(s || '').replace(/[\u0000-\u001f]/g, '').trim().slice(0, n);

async function newToken(env, storeId, body, trusted) {
  const token = rand(32);
  await env.DB.prepare('INSERT INTO devices (store_id, token_hash, dev, name, created, trusted) VALUES (?, ?, ?, ?, ?, ?)')
    .bind(storeId, await sha(token), clean(body.dev, 40), clean(body.devName, 40), Date.now(), trusted ? 1 : 0).run();
  return token;
}

async function createStore(env, body, req) {
  const name = clean(body.name, 60) || 'Tinda';
  if (!validPin(body.pin)) throw fail(400, 'Store PIN must be 6 to 10 numbers');
  const ip = req.headers.get('cf-connecting-ip') || 'x', day = new Date().toISOString().slice(0, 10);
  const lim = await env.DB.prepare('INSERT INTO creates (ip, day, n) VALUES (?, ?, 1) ON CONFLICT(ip, day) DO UPDATE SET n = n + 1 RETURNING n').bind(ip, day).first();
  if (lim && lim.n > 20) throw fail(429, 'Too many new stores today. Try again tomorrow.');
  const base = (name.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g, '').slice(0, 14)) || 'tindahan';
  const salt = rand(16), hash = await pinHash(body.pin, salt);
  for (let i = 0; i < 8; i++) {
    const code = base + '-' + String(1000 + Math.floor(Math.random() * 9000));
    const row = await env.DB.prepare('INSERT INTO stores (code, name, pin_hash, salt, created) VALUES (?, ?, ?, ?, ?) ON CONFLICT(code) DO NOTHING RETURNING id')
      .bind(code, name, hash, salt, Date.now()).first();
    if (row) return { code, name, token: await newToken(env, row.id, body, true) };
  }
  throw fail(500, 'Could not make a Store ID');
}

async function joinStore(env, body) {
  const code = clean(body.code, 40).toLowerCase();
  const s = await env.DB.prepare('SELECT id, code, name, pin_hash, salt, fails, lock_until FROM stores WHERE code = ?').bind(code).first();
  if (!s) throw fail(404, 'No store with that Store ID');
  const now = Date.now();
  if (s.lock_until > now) throw fail(429, 'Too many wrong PINs. Try again in ' + Math.ceil((s.lock_until - now) / 60000) + ' minutes.');
  if (await pinHash(String(body.pin || ''), s.salt) !== s.pin_hash) {
    const fails = s.fails + 1;
    await env.DB.prepare('UPDATE stores SET fails = ?, lock_until = ? WHERE id = ?')
      .bind(fails >= 5 ? 0 : fails, fails >= 5 ? now + 15 * 60000 : 0, s.id).run();
    throw fail(403, 'Wrong store PIN');
  }
  if (s.fails) await env.DB.prepare('UPDATE stores SET fails = 0 WHERE id = ?').bind(s.id).run();
  return { code: s.code, name: s.name, token: await newToken(env, s.id, body, !(await hasOwner(env, s.id))) };
}

async function device(env, req) {
  const m = (req.headers.get('authorization') || '').match(/^Bearer ([a-f0-9]{64})$/);
  if (!m) return null;
  return env.DB.prepare('SELECT id, store_id, trusted, fails, lock_until FROM devices WHERE token_hash = ?').bind(await sha(m[1])).first();
}

async function push(env, auth, body) {
  const recs = Array.isArray(body.recs) ? body.recs : [];
  if (!recs.length) return { ok: true, n: 0 };
  if (recs.length > MAX_PUSH) throw fail(413, 'Too many records at once');
  const sid = Number(auth.store_id);
  const rows = [], denied = [];
  /* Times come from the phone, so correct them by the difference between the phone's clock and ours,
     and never accept a time in the future. A phone with a wrong date cannot override the others. */
  const now = Date.now(), skew = Number.isFinite(Number(body.now)) ? now - Number(body.now) : 0;
  const restricted = !auth.trusted && recs.some(r => r && OWNER_KINDS.has(r.k)) && await hasOwner(env, sid);
  for (const r of recs) {
    if (!r || !KINDS.has(r.k) || typeof r.id !== 'string' || !r.id || r.id.length > 80) throw fail(400, 'Bad record');
    if (restricted && OWNER_KINDS.has(r.k)) { denied.push(r.k + '|' + r.id); continue; }
    const data = r.d == null ? null : JSON.stringify(r.d);
    if (data && data.length > MAX_REC) throw fail(413, 'Record too big');
    rows.push([r.k, r.id, Math.min(now, Math.floor((Number(r.u) || now) + skew)), data]);
  }
  if (!rows.length) return { ok: true, n: 0, denied };
  /* One transaction: take the next sequence number, then write. Later writes win (by time u). */
  const stmts = [env.DB.prepare('UPDATE stores SET seq = seq + 1 WHERE id = ?').bind(sid)];
  for (let i = 0; i < rows.length; i += ROWS_PER_STMT) {
    const part = rows.slice(i, i + ROWS_PER_STMT);
    const sql = 'INSERT INTO records (store_id, kind, id, u, seq, data) VALUES ' +
      part.map(() => `(${sid}, ?, ?, ?, (SELECT seq FROM stores WHERE id = ${sid}), ?)`).join(', ') +
      ' ON CONFLICT(store_id, kind, id) DO UPDATE SET u = excluded.u, seq = excluded.seq, data = excluded.data WHERE excluded.u >= records.u';
    stmts.push(env.DB.prepare(sql).bind(...part.flat()));
  }
  await env.DB.batch(stmts);
  return { ok: true, n: rows.length, denied };
}

async function pull(env, auth, since) {
  const { results } = await env.DB.prepare('SELECT kind, id, u, seq, data FROM records WHERE store_id = ? AND seq > ? ORDER BY seq LIMIT ?')
    .bind(auth.store_id, since, PAGE + 1).all();
  let rows = results || [], more = false;
  if (rows.length > PAGE) {
    /* a push is never split: drop the last, possibly partial, sequence number */
    more = true;
    const last = rows[rows.length - 1].seq;
    rows = rows.filter(r => r.seq !== last);
  }
  const cursor = rows.length ? rows[rows.length - 1].seq : since;
  return { recs: rows.map(r => ({ k: r.kind, id: r.id, u: r.u, d: r.data == null ? null : JSON.parse(r.data) })), cursor, more };
}

async function devices(env, auth) {
  const { results } = await env.DB.prepare('SELECT id, name, created, trusted FROM devices WHERE store_id = ? ORDER BY created').bind(auth.store_id).all();
  return { devices: (results || []).map(d => ({ ...d, me: d.id === auth.id })), owner: !!auth.trusted };
}

/* The owner types their PIN on a phone; if it matches the owner's staff record, that phone becomes an owner phone. */
async function trustDevice(env, auth, body) {
  if (auth.trusted) return { ok: true };
  const now = Date.now();
  if (auth.lock_until > now) throw fail(429, 'Too many wrong PINs. Try again later.');
  const row = await env.DB.prepare("SELECT data FROM records WHERE store_id = ? AND kind = 'staff' AND id = ?").bind(auth.store_id, clean(body.staffId, 80)).first();
  let d = null; try { d = row && row.data ? JSON.parse(row.data) : null; } catch (e) {}
  if (!d || d.role !== 'owner' || d.active === false || !String(d.pin || '').startsWith('p2$')) throw fail(403, OWNER_ONLY);
  if (await pbkdf2(String(body.pin || ''), d.salt) !== d.pin) {
    const fails = auth.fails + 1;
    await env.DB.prepare('UPDATE devices SET fails = ?, lock_until = ? WHERE id = ?').bind(fails >= 5 ? 0 : fails, fails >= 5 ? now + 15 * 60000 : 0, auth.id).run();
    throw fail(403, 'Wrong PIN');
  }
  await env.DB.prepare('UPDATE devices SET trusted = 1, fails = 0, lock_until = 0 WHERE id = ?').bind(auth.id).run();
  return { ok: true };
}

async function revoke(env, auth, body) {
  if (!body.self && !auth.trusted) throw fail(403, OWNER_ONLY);
  const id = body.self ? auth.id : Number(body.id);
  await env.DB.prepare('DELETE FROM devices WHERE id = ? AND store_id = ?').bind(id, auth.store_id).run();
  return { ok: true };
}

async function checkPin(env, auth, pin) {
  const s = await env.DB.prepare('SELECT pin_hash, salt FROM stores WHERE id = ?').bind(auth.store_id).first();
  if (!s || await pinHash(String(pin || ''), s.salt) !== s.pin_hash) throw fail(403, 'Wrong store PIN');
}

/* Deletes the store's online copy: every record, every phone's access, and the store itself. */
async function deleteStore(env, auth, body) {
  if (!auth.trusted) throw fail(403, OWNER_ONLY);
  await checkPin(env, auth, body.pin);
  const sid = auth.store_id;
  await env.DB.batch([
    env.DB.prepare('DELETE FROM records WHERE store_id = ?').bind(sid),
    env.DB.prepare('DELETE FROM devices WHERE store_id = ?').bind(sid),
    env.DB.prepare('DELETE FROM stores WHERE id = ?').bind(sid),
  ]);
  return { ok: true };
}

async function changePin(env, auth, body) {
  if (!auth.trusted) throw fail(403, OWNER_ONLY);
  if (!validPin(body.pin)) throw fail(400, 'Store PIN must be 6 to 10 numbers');
  const s = await env.DB.prepare('SELECT pin_hash, salt FROM stores WHERE id = ?').bind(auth.store_id).first();
  if (await pinHash(String(body.old || ''), s.salt) !== s.pin_hash) throw fail(403, 'Wrong current store PIN');
  const salt = rand(16);
  await env.DB.prepare('UPDATE stores SET pin_hash = ?, salt = ?, fails = 0 WHERE id = ?').bind(await pinHash(body.pin, salt), salt, auth.store_id).run();
  return { ok: true };
}
