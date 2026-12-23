"""Browser tests for Kasama (/kasama/), the payroll app for employers. Run: tests/run_kasama.sh [group]
Groups: accuracy, rules, leaving, reliability, backup, ui, ux (or part of a name).
Needs python3 with playwright, and Chrome or Playwright's Chromium. Optional: AXE=path/to/axe.min.js, SHOTS=folder.

Expected numbers are worked out here in plain Python, independently of kasama/app.js and sahod/rates.js.
A real rate change makes these fail on purpose: update the numbers here together with sahod/rates.js (see RATES.md).
The browser clock is fixed to Wednesday 2026-12-23 10:00 Manila unless a test sets another date."""
import asyncio, calendar, json, os, re, sys, time
from datetime import datetime, date, timezone, timedelta
from playwright.async_api import async_playwright

BASE = os.environ.get('BASE', 'http://127.0.0.1:8004')
AXE = os.environ.get('AXE', '')
SHOTS = os.environ.get('SHOTS', '')
ONLY = sys.argv[1] if len(sys.argv) > 1 else ''
MANILA = timezone(timedelta(hours=8))
NOW = datetime(2026, 12, 23, 10, 0, tzinfo=MANILA)
KEY = 'dunong-kasama-v1'
TABS = ['buod', 'tao', 'sahod', 'bayarin', 'kontrata', 'gabay']
BAD = re.compile(r'NaN|undefined|Infinity|\[object|null')
fails, warns = [], []

def check(cond, msg):
    if not cond:
        fails.append(msg); print('  FAIL', msg)
def warn(msg):
    warns.append(msg); print('  WARN', msg)
def peso(x): return '₱{:,.2f}'.format(x)
def at(y, m, d, h=10): return datetime(y, m, d, h, 0, tzinfo=MANILA)
def r2(x): return round(x + 1e-9, 2)

# ---------- reference rules (independent of the app) ----------
def ref(kind, wage):
    """SSS Circular 2024-006 (15%: 5% worker, 10% employer, EC 10/30) with the kasambahay table starting at MSC 1,000 (2024-007);
    PhilHealth 5% on 10,000-100,000 split in half; Pag-IBIG 2%+2% on up to 10,000 (1% for the worker at 1,500 or less);
    RA 10361 Sec. 30: under 5,000 a month the employer of a kasambahay pays everything."""
    kas = kind == 'kas'; low = kas and wage < 5000; lo = 1000 if kas else 5000
    if wage < lo + 250: msc = lo
    elif wage >= 34750: msc = 35000
    else: msc = lo + 500 * (int((wage - (lo + 250)) // 500) + 1)
    ec = 30 if msc >= 15000 else 10
    ph = min(100000, max(10000, wage)) * 0.05
    fund = min(10000, wage); h_ee = fund * (0.01 if wage <= 1500 else 0.02); h_er = fund * 0.02
    d = dict(msc=msc, ec=ec, sssEE=msc * .05, sssER=msc * .10, phEE=ph / 2, phER=ph / 2, hEE=h_ee, hER=h_er)
    if low:
        d.update(sssEE=0, sssER=msc * .15, phEE=0, phER=ph, hEE=0, hER=h_ee + h_er)
    d['ee'] = d['sssEE'] + d['phEE'] + d['hEE']; d['er'] = d['sssER'] + ec + d['phER'] + d['hER']
    return d

def next_workday(d):
    while d.weekday() >= 5: d += timedelta(days=1)
    return d
def month_end(y, m): return date(y, m, calendar.monthrange(y, m)[1])
def ref_due(emp, y, m):
    """SSS: last day of the following month (household employers may pay per quarter: last day of the month after the quarter).
    PhilHealth: household employer on or before the 25th (Circular 2015-016); others by the last digit of the PEN (15th or 20th).
    Pag-IBIG: by the first letter of the employer name. Periods up to July 2026 (HDMF Circular 275): A-D 14th, E-L 19th, M-Q 24th,
    R-Z and numbers the last day. From August 2026 (Circular 499-2026): A-F 7th, G-N 11th, O-Z and numbers 15th.
    A Saturday or Sunday moves to Monday."""
    ny, nm = (y + 1, 1) if m == 12 else (y, m + 1)
    if emp['type'] == 'bahay' and emp['sssFreq'] == 'q':
        qm = ((m - 1) // 3) * 3 + 3; qy, qn = (y + 1, 1) if qm == 12 else (y, qm + 1); sss = month_end(qy, qn)
    else: sss = month_end(ny, nm)
    if emp['type'] == 'bahay': ph = date(ny, nm, 25)
    elif emp['pen'] == '' or int(emp['pen']) <= 4: ph = date(ny, nm, 15)
    else: ph = date(ny, nm, 20)
    L = (emp['letter'] or emp['name'].strip()[:1]).upper()
    if (y, m) >= (2026, 8): hd = 7 if 'A' <= L <= 'F' else 11 if 'G' <= L <= 'N' else 15
    else: hd = 14 if 'A' <= L <= 'D' else 19 if 'E' <= L <= 'L' else 24 if 'M' <= L <= 'Q' else month_end(ny, nm).day
    return [next_workday(sss).isoformat(), next_workday(ph).isoformat(), next_workday(date(ny, nm, hd)).isoformat()]

# ---------- helpers ----------
async def block(route):
    u = route.request.url
    if u.startswith(BASE) or u.startswith('data:') or u.startswith('blob:'): await route.continue_()
    else: await route.abort()

META_SEEN = {'bkAt': 0, 'chg': 0, 'seen': 1, 'snz': 0, 'nopop': True}
def state(workers=None, slips=None, emp=None, paid=None, meta=None):
    e = {'name': 'Pamilya Santos', 'addr': 'Parañaque City', 'type': 'bahay', 'region': 'NCR', 'pen': '', 'letter': '', 'sssFreq': 'm'}
    e.update(emp or {})
    return {'sample': False, 'emp': e, 'workers': workers or [], 'slips': slips or [], 'paid': paid or {}, 'meta': meta or dict(META_SEEN)}
def worker(id_='w1', name='Ana Reyes', kind='kas', start='2026-03-02', wage=7800, **kw):
    w = {'id': id_, 'name': name, 'kind': kind, 'role': 'Yaya', 'start': start, 'wage': wage, 'liveIn': True, 'reg': {'sss': True, 'ph': True, 'hdmf': True}}
    w.update(kw); return w

async def fresh(ctx, hash_='', when=NOW, lang='tl', scheme=None, data=None, raw=None, width=None):
    """Opens Kasama with a fixed clock. data: a state object to store first; raw: a raw string to store instead; neither: the sample."""
    pg = await ctx.new_page()
    errs, reqs = [], []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'ERR_FAILED' not in m.text and 'Failed to load resource' not in m.text else None)
    pg.on('dialog', lambda d: (errs.append('native dialog: ' + d.message), asyncio.ensure_future(d.dismiss())))
    pg.on('request', lambda r: reqs.append(r.url))
    if scheme: await pg.emulate_media(color_scheme=scheme)
    if width: await pg.set_viewport_size({'width': width, 'height': 800})
    await pg.route('**/*', block)
    await pg.clock.set_fixed_time(when)
    await pg.goto(BASE + '/kasama/')
    store = raw if raw is not None else (json.dumps(data) if data is not None else None)
    await pg.evaluate("([k,l,v])=>{localStorage.clear();localStorage.setItem('asenso-lang',l);if(v!==null)localStorage.setItem(k,v)}", [KEY, lang, store])
    await pg.goto(BASE + '/kasama/' + hash_)
    await pg.reload()
    pg.errs, pg.reqs = errs, reqs
    return pg

async def go(pg, tab):
    await pg.evaluate("t=>{location.hash=t}", tab)
    await pg.wait_for_selector('#v-%s.on' % tab)
async def text(pg, sel='main'): return await pg.inner_text(sel)
async def stored(pg): return json.loads(await pg.evaluate("k=>localStorage.getItem(k)", KEY) or 'null')
async def clean_page(pg, where):
    for t in TABS:
        await go(pg, t)
        tx = await text(pg, 'body')
        m = BAD.search(tx)
        check(not m, '%s: no broken value on %s (%s)' % (where, t, tx[max(0, m.start() - 40):m.end() + 20].replace('\n', ' ') if m else ''))

# =====================================================================
# 1. ACCURACY: every amount against independent Python
# =====================================================================
async def t_accuracy(ctx):
    pg = await fresh(ctx, data=state())
    # every peso from 1 to 40,000 and beyond, both kinds, straight from the app's own function
    pays = list(range(1, 40001)) + list(range(40037, 130000, 37))
    got = await pg.evaluate("ps=>ps.map(p=>['kas','emp'].map(k=>{const c=contrib(k,p);return [c.msc,c.sssEE,c.sssER,c.ec,c.phEE,c.phER,c.hEE,c.hER,c.ee,c.er]}))", pays)
    bad = 0; first = ''
    for p, pair in zip(pays, got):
        for kind, g in zip(['kas', 'emp'], pair):
            r = ref(kind, p); exp = [r[k] for k in ['msc', 'sssEE', 'sssER', 'ec', 'phEE', 'phER', 'hEE', 'hER', 'ee', 'er']]
            ok = all(abs(a - b) <= 0.011 for a, b in zip(g, exp)) and abs((g[4] + g[5]) - (exp[4] + exp[5])) <= 0.006
            if not ok:
                bad += 1; first = first or '%s %s got %s expected %s' % (kind, p, g, [round(x, 2) for x in exp])
    check(not bad, 'contributions for every peso, kasambahay and employee (%d cases): %d differ. %s' % (len(pays) * 2, bad, first))
    await pg.close()

    # through the screens: add a kasambahay at the NCR minimum, read the split, save a payslip, read every total
    pg = await fresh(ctx)
    check('Halimbawa lang' in await text(pg, '#banner'), 'the sample is labelled as a sample')
    await pg.click('[data-act=start]')
    await pg.fill('#w-name', 'Ana Reyes'); await pg.fill('#w-start', '2026-03-02'); await pg.fill('#w-wage', '7800')
    await pg.check('#w-sss'); await pg.check('#w-ph'); await pg.check('#w-hdmf')
    await pg.click('#wform button[type=submit]')
    check(await pg.is_visible('#pop .popcard'), 'the first backup notice shows once there is a real record')
    await pg.click('[data-act=poplater]')
    await pg.fill('#e-name', 'Pamilya Santos'); await pg.dispatch_event('#e-name', 'change')
    t = await text(pg, '#v-tao')
    for want in ['MSC ₱8,000.00', '₱400.00', '₱810.00', 'EC na ₱10.00', '₱250.00', '₱156.00', '₱806.00', '₱1,216.00']:
        check(want in t, 'People: kasambahay at ₱7,800 shows %s' % want)
    check('mas mababa' not in t.lower() or 'minimum na ₱7,800' not in t, 'no below-minimum warning at exactly the NCR minimum')
    await go(pg, 'sahod')
    check(await pg.input_value('#s-basic') == '7800', 'payslip starts with the monthly wage (%s)' % await pg.input_value('#s-basic'))
    t = await text(pg, '#s-calc')
    for want in ['₱6,994.00', '₱1,216.00', '₱9,016.00']: check(want in t, 'Pay: preview shows %s' % want)
    await pg.fill('#s-extra', '500'); await pg.fill('#s-vale', '1000')
    t = await text(pg, '#s-calc'); check('₱6,494.00' in t and '₱9,516.00' in t, 'Pay: overtime and cash advance change net and cost (%s)' % t.replace('\n', ' ')[:200])
    await pg.fill('#s-extra', '0'); await pg.fill('#s-vale', '0')
    await pg.click('[data-act=saveslip]')
    t = await text(pg, '#slipview')
    for want in ['Ana Reyes', 'Disyembre 2026', '₱7,800.00', '₱400.00', '₱250.00', '₱156.00', '₱6,994.00', 'SSS ₱800.00 + EC ₱10.00', 'PhilHealth ₱250.00', 'Pag-IBIG ₱156.00', '₱1,216.00', 'asenso.dunong.org/sahod']:
        check(want in t, 'payslip shows %s' % want)
    await go(pg, 'buod')
    t = await text(pg, '#v-buod')
    for want in ['₱6,994.00', '₱2,022.00', '₱9,016.00']: check(want in t, 'Summary tile shows %s' % want)
    await go(pg, 'bayarin')
    t = await text(pg, '#v-bayarin')
    # December 2026 dues: SSS 1,210 by Jan 31 (a Sunday, so Feb 1), PhilHealth 500 by Jan 25, Pag-IBIG 312 by Jan 15 ("P" is in O-Z: 9th to 15th)
    for want in ['SSS para sa Disyembre 2026', 'Pebrero 1, 2027', '₱1,210.00', 'PhilHealth para sa Disyembre 2026', 'Enero 25, 2027', '₱500.00', 'Pag-IBIG para sa Disyembre 2026', 'Enero 15, 2027. O-Z o numero: ika-9 hanggang ika-15', '₱312.00']:
        check(want in t, 'Dues show %s' % want)
    # 13th month: the saved December payslip plus an estimate for the other months (March prorated from the 2nd: 30 of 31 days)
    est = r2(7800 * 30 / 31) + 7800 * 8; th = r2((7800 + est) / 12)
    check(peso(th) in t and peso(est) in t, '13th month from payslip and estimate: %s (estimate %s)' % (peso(th), peso(est)))
    await pg.uncheck('#b-est'); t = await text(pg, '#v-bayarin'); check(peso(650) in t, '13th month from saved payslips only: ₱650.00')
    check(not pg.errs, 'no page errors %s' % pg.errs[:3]); await pg.close()

    # kasambahay under ₱5,000: nothing deducted; employee at ₱25,000: usual split and a tax note; a first month under one month of service
    ws = [worker('a', 'Luz Low', wage=4800), worker('b', 'Ben Negosyo', kind='emp', wage=25000, start='2025-01-06'), worker('c', 'Nita Bago', start='2026-12-11', wage=7800)]
    pg = await fresh(ctx, '#tao', data=state(ws))
    cards = await pg.locator('#v-tao .card').all_inner_texts()
    low, emp, new = cards[0], cards[1], cards[2]
    for want in ['₱0.00', '₱760.00', '₱500.00', '₱192.00', '₱1,452.00', 'employer ang magbabayad ng buong contributions']: check(want in low, 'under ₱5,000: %s' % want)
    for want in ['₱1,250.00', '₱2,530.00', '₱625.00', '₱200.00', '₱2,075.00', '₱3,355.00', 'withholding tax']: check(want in emp, 'employee at ₱25,000: %s' % want)
    check('Enero 11, 2027' in new, 'new kasambahay: coverage becomes mandatory on Jan 11, 2027')
    await go(pg, 'sahod'); await pg.select_option('#s-wid', 'c')
    check(await pg.input_value('#s-basic') == str(r2(7800 * 21 / 31)), 'first month is prorated: 21 of 31 days (%s)' % await pg.input_value('#s-basic'))
    check(not await pg.is_checked('#s-cov'), 'no contributions in a month that ends before one month of service')
    t = await text(pg, '#s-calc'); check(peso(r2(7800 * 21 / 31)) in t, 'net equals the prorated wage when there are no contributions')
    await go(pg, 'buod'); t = await text(pg, '#v-buod')
    net = (4800) + (25000 - 2075) + r2(7800 * 21 / 31); rem = 1452 + 2075 + 3355; cost = 4800 + 1452 + 25000 + 3355 + r2(7800 * 21 / 31)
    for want in [peso(net), peso(rem), peso(cost)]: check(want in t, 'Summary for three people shows %s' % want)
    check('mas mababa sa minimum' in t, 'Summary flags a kasambahay wage below the regional minimum')
    await clean_page(pg, 'three people'); check(not pg.errs, 'no page errors %s' % pg.errs[:3]); await pg.close()

# =====================================================================
# 2. RULES: dates, coverage, minimum wage, reminders
# =====================================================================
async def t_rules(ctx):
    pg = await fresh(ctx, data=state())
    emps = [dict(name='Reyes', type='bahay', sssFreq='m', pen='', letter=''), dict(name='Reyes', type='bahay', sssFreq='q', pen='', letter=''),
            dict(name='Aling Nena Store', type='negosyo', sssFreq='m', pen='3', letter=''), dict(name='Zeta', type='negosyo', sssFreq='q', pen='7', letter='e'),
            dict(name='', type='negosyo', sssFreq='m', pen='', letter='M'), dict(name='7 Stars', type='bahay', sssFreq='m', pen='', letter='')]
    bad = 0; first = ''
    for e in emps:
        for y in range(2025, 2030):
            for m in range(1, 13):
                got = await pg.evaluate("([e,p])=>{const d=dueDates(e,p);return [iso(d.sss.date),iso(d.ph.date),iso(d.hdmf.date)]}", [e, '%d-%02d' % (y, m)])
                exp = ref_due(e, y, m)
                if got != exp: bad += 1; first = first or '%s %d-%02d got %s expected %s' % (e, y, m, got, exp)
    check(not bad, 'due dates for 6 kinds of employer, 2025 to 2029: %d differ. %s' % (bad, first))
    cov = await pg.evaluate("""()=>[covered({kind:'kas',start:'2026-12-01'},'2026-12'),covered({kind:'kas',start:'2026-11-30'},'2026-12'),covered({kind:'kas',start:'2026-12-02'},'2026-12'),
        covered({kind:'emp',start:'2026-12-31'},'2026-12'),covered({kind:'emp',start:'2027-01-01'},'2026-12'),covered({kind:'kas',start:'2027-01-31'},'2027-02'),covered({kind:'kas',start:'2028-01-31'},'2028-02')]""")
    check(cov == [False, True, False, True, False, True, True], 'coverage: kasambahay after one month of service, employee from day one (%s)' % cov)
    th = await pg.evaluate("""()=>[thirteenth({id:'a',kind:'kas',start:'2025-01-01',wage:7800},[],2026,true).amount,
        thirteenth({id:'a',kind:'kas',start:'2026-07-16',wage:6200},[],2026,true).amount,
        thirteenth({id:'a',kind:'kas',start:'2025-01-01',wage:8000},[{wid:'a',period:'2026-01',basic:7000},{wid:'a',period:'2026-02',basic:7000},{wid:'b',period:'2026-03',basic:9999},{wid:'a',period:'2025-12',basic:9999}],2026,true).amount,
        thirteenth({id:'a',kind:'kas',start:'2025-01-01',wage:8000},[{wid:'a',period:'2026-01',basic:7000}],2026,false).amount]""")
    exp = [7800.0, r2((r2(6200 * 16 / 31) + 6200 * 5) / 12), r2((14000 + 80000) / 12), r2(7000 / 12)]
    check(th == exp, '13th month: full year, mid-year start, payslips with a raise, payslips only (%s vs %s)' % (th, exp))
    mw = await pg.evaluate("""()=>[['NCR','2026-02-06'],['NCR','2026-02-07'],['III','2026-12-23'],['III','2026-12-30'],['CAR','2027-01-01'],['CAR','2027-01-02'],['BARMM','2026-12-23']].map(([r,d])=>{const m=minWage(r,pd(d));return [m.cur&&m.cur.v,m.next&&m.next.v]})""")
    check(mw == [[None, 7800], [7800, None], [6500, 7500], [7500, None], [6600, 7000], [7000, None], [5500, None]], 'minimum wage by date: NCR, Central Luzon, CAR, BARMM (%s)' % mw)
    await pg.close()

    # a minimum-wage increase a week away is announced; the wage is not yet below the minimum today
    pg = await fresh(ctx, '#bayarin', data=state([worker(wage=7000)], emp={'region': 'III'}))
    t = await text(pg, '#v-bayarin'); check('Bagong minimum na sahod: ₱7,500.00' in t and 'Disyembre 30, 2026' in t, 'Dues announce the new Central Luzon minimum of ₱7,500 on Dec 30')
    await go(pg, 'tao'); check('Mas mababa ang sahod sa minimum' not in await text(pg, '#v-tao'), 'a ₱7,000 wage is not below the Central Luzon minimum before Dec 30')
    await pg.close()
    pg = await fresh(ctx, '#tao', when=at(2026, 12, 30), data=state([worker(wage=7000)], emp={'region': 'III'}))
    check('Mas mababa ang sahod sa minimum na ₱7,500.00' in await text(pg, '#v-tao'), 'on Dec 30 the same wage is flagged as below the new minimum')
    await pg.close()

    # service anniversary: never on the day someone starts; shown when a real anniversary is within 45 days
    pg = await fresh(ctx, '#bayarin', data=state([worker('a', 'Bago Ngayon', start='2026-12-23'), worker('b', 'Bukas Pa', start='2027-01-04'), worker('c', 'Isang Taon', start='2026-01-10'), worker('d', 'Malayo Pa', start='2025-06-01')]))
    t = await text(pg, '#v-bayarin')
    check('Anibersaryo ng serbisyo ni Bago Ngayon' not in t and 'Anibersaryo ng serbisyo ni Bukas Pa' not in t, 'no "anniversary" for someone who starts today or later')
    check('Anibersaryo ng serbisyo ni Isang Taon' in t and 'Enero 10, 2027' in t, 'first anniversary on Jan 10, 2027 is shown')
    check('Anibersaryo ng serbisyo ni Malayo Pa' not in t, 'an anniversary more than 45 days away is not shown')
    check('I-register si' not in t, 'no registration reminder when everyone is registered')
    await pg.close()

    # quarterly SSS for a household: the amount is the whole quarter, whichever month you look from
    for when, months in [(at(2027, 1, 15), 'Q4 2026'), (at(2026, 12, 23), 'Q4 2026'), (at(2026, 11, 5), 'Q4 2026')]:
        pg = await fresh(ctx, '#bayarin', when=when, data=state([worker(start='2025-01-06')], emp={'sssFreq': 'q'}))
        rows = await pg.locator('#v-bayarin .item').all_inner_texts()
        row = [r for r in rows if 'SSS para sa ' + months in r]
        check(len(row) == 1 and '₱3,630.00' in row[0] and 'Pebrero 1, 2027' in row[0], 'quarterly SSS seen from %s: one line for %s of ₱3,630.00 due Feb 1, 2027 (%s)' % (when.date(), months, [r.replace('\n', ' ')[:90] for r in row]))
        await pg.close()

    # ticking "Done" is remembered and moves the line down; 13th month reminder uses this year's Dec 24
    pg = await fresh(ctx, '#bayarin', data=state([worker(start='2025-01-06')]))
    t = await text(pg, '#v-bayarin'); check('13th month pay 2026' in t and 'Disyembre 24, 2026' in t and 'Sa loob ng 1 araw' in t, '13th month reminder: Dec 24, 2026, in 1 day')
    await pg.locator('[data-paid="13|2026"]').check()
    check((await stored(pg))['paid'].get('13|2026') == '2026-12-23', 'ticking Done is saved with the date')
    await pg.close()
    pg = await fresh(ctx, '#bayarin', when=at(2027, 1, 4), data=state([worker(start='2025-01-06')]))
    check('13th month pay 2027' in await text(pg, '#v-bayarin'), 'in January the 13th month reminder is for the new year')
    await pg.close()

# =====================================================================
# 2b. LEAVING: end date, prorated last month, final pay, certificate
# =====================================================================
async def t_leaving(ctx):
    pg = await fresh(ctx, data=state())
    ee = 806.0  # kasambahay at 7,800: SSS 400 + PhilHealth 250 + Pag-IBIG 156
    mar = r2(7800 * 30 / 31)
    w = "{id:'a',kind:'kas',start:'2026-03-02',end:'2026-09-15',wage:7800}"
    got = await pg.evaluate("""()=>{const w=%s;const f=o=>finalPay(w,[],o);
      return [basicFor(w,'2026-09'),basicFor(w,'2026-10'),worksIn(w,'2026-10'),covered(w,'2026-09'),covered(w,'2026-10'),
        f({}).unpaid,f({}).th,f({}).total,f({why:'unjust'}).total,f({why:'left',forfeit:true}).total,f({why:'left'}).total,f({paid13:true}).total,f({other:500,vale:1000}).total,f({unpaid:100}).total,f({vale:1e9}).total]}""" % w)
    th = r2((mar + 7800 * 5 + 3900) / 12); unpaid = 3900 - ee
    exp = [3900, 0, False, True, False, unpaid, th, r2(unpaid + th), r2(unpaid + th + 3900), th, r2(unpaid + th), unpaid, r2(unpaid + th + 500 - 1000), r2(100 + th), 0]
    check(got == exp, 'final pay of a kasambahay who left on Sep 15 (prorated month, 13th month, indemnity, forfeiture, extras):\n      got %s\n      exp %s' % (got, exp))
    got = await pg.evaluate("""()=>{const w=%s;return [finalPay(w,[{wid:'a',period:'2026-08',basic:7800,net:6994,paid:false},{wid:'a',period:'2026-09',basic:3900,net:3094,paid:true},{wid:'b',period:'2026-08',basic:1,net:9999,paid:false}],{}).unpaid]}""" % w)
    check(got == [6994], 'unpaid wages come from this person\'s unpaid payslips; a paid last month adds nothing (%s)' % got)
    got = await pg.evaluate("""()=>[['2026-12-01','2026-12-20'],['2026-12-01','2026-12-31'],['2026-06-10','2026-06-19'],['2026-01-31','2026-02-28']].map(([s,e])=>{const w={id:'a',kind:'kas',start:s,end:e,wage:7800},f=finalPay(w,[],{});return [basicFor(w,e.slice(0,7)),covered(w,e.slice(0,7)),f.eligible,f.th]})""")
    exp = [[r2(7800 * 20 / 31), False, False, 0], [7800, False, True, 650], [2600, False, False, 0], [7800, True, True, r2((r2(7800 / 31) + 7800) / 12)]]
    check(got == exp, 'short service: under a month, exactly a month, start and end in one month, Jan 31 to Feb 28:\n      got %s\n      exp %s' % (got, exp))
    got = await pg.evaluate("()=>{const w={id:'a',kind:'emp',start:'2025-05-05',end:'2026-12-15',wage:18000},f=finalPay(w,[],{why:'unjust',forfeit:true});return [f.unpaid,f.th,f.indemnity,f.forfeit,f.total]}")
    b = r2(18000 * 15 / 31); exp = [r2(b - 1550), r2((18000 * 11 + b) / 12), 0, 0, r2(b - 1550 + r2((18000 * 11 + b) / 12))]
    check(got == exp, 'employee who left on Dec 15: no kasambahay indemnity or forfeiture (%s vs %s)' % (got, exp))
    await pg.close()

    # through the screens
    pg = await fresh(ctx, '#tao', data=state([worker()]))
    await pg.click('[data-act=leave]')
    await pg.fill('#w-end', '2026-02-01'); await pg.click('#wform button[type=submit]')
    check('dapat kapareho o pagkatapos' in await text(pg, '#toast') and not (await stored(pg))['workers'][0].get('end'), 'a last day before the start date is refused')
    await pg.fill('#w-end', '2026-12-15'); await pg.click('#wform button[type=submit]')
    await pg.wait_for_selector('#finalpay')
    dec = r2(7800 * 15 / 31); unpaid = r2(dec - ee); th = r2((mar + 7800 * 8 + dec) / 12)
    t = await text(pg, '#finalpay')
    for want in ['Huling bayad kay Ana Reyes', 'Disyembre 15, 2026', peso(unpaid), peso(th), peso(r2(unpaid + th))]: check(want in t, 'final pay card shows %s' % want)
    check(await pg.input_value('#s-basic') == str(dec), 'the last month\'s payslip is prorated to the last day (%s)' % await pg.input_value('#s-basic'))
    await pg.select_option('#f-why', 'unjust'); t = await text(pg, '#f-calc')
    check(peso(3900) in t and peso(r2(unpaid + th + 3900)) in t, 'dismissed without just cause adds 15 days of wages')
    await pg.select_option('#f-why', 'left'); check(peso(r2(unpaid + th)) in await text(pg, '#f-calc'), 'leaving without reason forfeits nothing unless the employer chooses to')
    await pg.check('#f-forfeit'); t = await text(pg, '#f-calc'); check('− ' + peso(unpaid) in t and t.strip().endswith(peso(th)), 'ticking the Sec. 32 box withholds the unpaid wages (up to 15 days)')
    await pg.select_option('#f-why', 'agree'); await pg.fill('#f-other', '500'); await pg.fill('#f-vale', '1000'); await pg.fill('#f-perf', 'Masipag <b>at</b> tapat.')
    total = r2(unpaid + th + 500 - 1000); check(peso(total) in await text(pg, '#f-calc'), 'other amounts and a cash advance change the total')
    await pg.evaluate("window.print=()=>{window.__printed=document.getElementById('printArea').innerText;window.__tags=document.querySelectorAll('#printArea b').length}")
    await pg.click('[data-act=printfin]'); pr = await pg.evaluate("window.__printed") or ''
    for want in ['PAHAYAG NG HULING BAYAD', 'Marso 2, 2026 hanggang Disyembre 15, 2026', peso(total), 'Tinanggap ko ang kabuuang halagang']: check(want in pr, 'printed statement has %s' % want)
    await pg.click('[data-act=printcoe]'); pr = await pg.evaluate("window.__printed") or ''
    for want in ['KATIBAYAN NG PAGLILINGKOD', 'Ana Reyes', 'Yaya', 'Pamilya Santos', 'mula Marso 2, 2026 hanggang Disyembre 15, 2026', 'Masipag <b>at</b> tapat.']: check(want in pr, 'certificate has %s' % want)
    await pg.reload(); await go(pg, 'tao'); t = await text(pg, '#v-tao')
    check('Umalis noong Disyembre 15, 2026' in t and 'Aalis na o umalis na' not in t, 'People shows that she has left')
    f = (await stored(pg))['workers'][0]['fin']; check(f['other'] == 500 and f['vale'] == 1000 and f['why'] == 'agree', 'final pay choices are saved (%s)' % f)
    await go(pg, 'bayarin'); t = await text(pg, '#v-bayarin')
    check('Huling bayad kay Ana Reyes' in t and peso(total) in t, 'Dues list the final pay')
    heads = await pg.locator('#v-bayarin .item b').all_inner_texts()
    check('13th month pay 2026' not in heads, 'no separate Dec 24 reminder for someone paid her 13th month in the final pay (%s)' % heads[:6])
    check(not any('Anibersaryo' in h or 'I-register' in h for h in heads), 'no anniversary or registration reminders for someone who left')
    await pg.locator('#v-bayarin [data-paid="fin|w1"]').check(); check((await stored(pg))['paid'].get('fin|w1') == '2026-12-23', 'the final pay can be ticked as given')
    check(not pg.errs, 'no page errors %s' % pg.errs[:3]); await pg.close()
    # two months later: nothing more is due for her, and she is off the month's summary
    pg = await fresh(ctx, '#bayarin', when=at(2027, 2, 10), data=state([worker(end='2026-12-15', fin={'why': 'agree'})]))
    heads = await pg.locator('#v-bayarin .item b').all_inner_texts()
    heads = [h for h in heads if not h.startswith('₱')]
    check(len(heads) == 4 and all('Disyembre 2026' in h or 'Huling bayad' in h for h in heads), 'after she left, only December dues and the final pay remain (%s)' % heads)
    await go(pg, 'buod'); check('Ana Reyes' not in await text(pg, '#v-buod table'), 'she is not on the February summary')
    await go(pg, 'sahod'); await pg.evaluate("()=>{const e=document.getElementById('s-period');e.value='2027-01';e.dispatchEvent(new Event('change',{bubbles:true}))}")
    check('Umalis na si Ana Reyes bago ang buwang ito' in await text(pg, '#v-sahod') and await pg.input_value('#s-basic') == '0', 'a payslip for a month after she left starts at zero with a note')
    await pg.click('[data-setlang=en]'); t = await text(pg, '#finalpay')
    for want in ['Final pay for Ana Reyes', 'Reason for leaving', 'TOTAL FINAL PAY', 'Print the certificate of employment']: check(want in t, 'English final pay card shows %s' % want)
    check(not [x for x in ['Huling', 'Kabuuang', 'Dahilan', 'Sahod na'] if x in t], 'no Tagalog left on the English final pay card')
    check(not pg.errs, 'no page errors %s' % pg.errs[:3]); await pg.close()
    # an employee: 30 days for the final pay, no kasambahay choices
    pg = await fresh(ctx, '#sahod', data=state([worker(kind='emp', wage=18000, start='2025-05-05', end='2026-12-15', fin={})], emp={'type': 'negosyo', 'name': 'Tindahan ni Aling Nena'}))
    t = await text(pg, '#finalpay'); check('30 araw' in t and await pg.locator('#f-why option').count() == 3 and peso(r2(b - 1550)) in t, 'employee final pay: 30-day note, three reasons, prorated net')
    await go(pg, 'bayarin'); check('Enero 14, 2027' in await text(pg, '#v-bayarin'), 'employee final pay is due 30 days after the last day (Jan 14, 2027)')
    await pg.close()

# =====================================================================
# 3. RELIABILITY: odd and hostile input, broken storage, nothing sent
# =====================================================================
HOSTILE = '<img src=x onerror="window.__x=1"><script>window.__x=1</script>"\'&lt;'
async def t_reliability(ctx):
    pg = await fresh(ctx, data=state([worker(name=HOSTILE, role=HOSTILE)], emp={'name': HOSTILE, 'addr': HOSTILE}))
    for t in TABS:
        await go(pg, t)
        if t == 'sahod': await pg.click('[data-act=saveslip]')
        check(await pg.evaluate("document.querySelectorAll('main img, main script, #pop img').length") == 0 and not await pg.evaluate("window.__x"), 'text typed as a name stays text on %s' % t)
    await go(pg, 'kontrata'); await pg.fill('#k-duties', HOSTILE)
    check(await pg.evaluate("document.querySelectorAll('#k-doc img').length") == 0 and '<img src=x' in await text(pg, '#k-doc'), 'contract shows typed HTML as plain text')
    check(not pg.errs, 'no page errors with hostile text %s' % pg.errs[:3]); await pg.close()

    # odd amounts typed into the payslip and the wage
    pg = await fresh(ctx, '#sahod', data=state([worker()]))
    for v in ['-500', '1e999', '0.005', '99999999999999', '', '7800.999']:
        for f in ['s-basic', 's-extra', 's-vale']:
            await pg.evaluate("([f,v])=>{const e=document.getElementById(f);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))}", [f, v])
            tx = await text(pg, '#s-calc'); check(not BAD.search(tx) and '₱-' not in tx.replace('IUUWING', '') or 'Negative' in tx, 'payslip preview stays sane with %s in %s (%s)' % (v, f, tx.replace('\n', ' ')[:80]))
        await pg.click('[data-act=saveslip]')
        s = (await stored(pg))['slips'][0]
        check(all(isinstance(s[k], (int, float)) and 0 <= s[k] <= 1e9 for k in ['basic', 'extra', 'vale']), 'saved payslip amounts are real numbers with %s (%s)' % (v, [s[k] for k in ['basic', 'extra', 'vale']]))
    await pg.evaluate("()=>{const e=document.getElementById('s-period');e.type='text';e.value='kahapon';e.dispatchEvent(new Event('change',{bubbles:true}))}")
    check(await pg.evaluate("document.getElementById('s-period').value") == '2026-12', 'the month field goes back to the last good month')
    for v in ['2026-13', '0000-01', '2026-1', '<b>']:
        await pg.evaluate("v=>{const e=document.getElementById('s-period');e.type='text';e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))}", v)
        check(await pg.evaluate("document.getElementById('s-period').value") == '2026-12', 'month "%s" is refused' % v)
    await clean_page(pg, 'after odd input'); check(not pg.errs, 'no page errors with odd amounts %s' % pg.errs[:3]); await pg.close()

    # broken or strange stored records must never leave a blank page
    w = worker()
    cases = {'not JSON': '{oops', 'a number': '5', 'null': 'null', 'empty object': '{}', 'no lists': json.dumps({'emp': {}}),
             'worker without reg or start': json.dumps({'emp': {}, 'workers': [{'id': 'x', 'name': 'A'}, None, 5, {'id': 'y', 'start': 'bukas', 'wage': 'marami'}], 'slips': [None, {'id': 's', 'wid': 'x'}]}),
             'slip without amounts': json.dumps({'emp': {'region': 'Mars', 'pen': 'x', 'type': 9}, 'workers': [w], 'slips': [{'id': 's1', 'wid': 'w1', 'period': '2026-11'}, {'id': 's2', 'wid': 'w1', 'period': '2026-99', 'c': 'x'}, {'id': 's3', 'wid': 'gone', 'period': '2026-10'}], 'paid': {'<b>': 'x', 'sss|2026-11': '2026-12-01'}}),
             'bad end date and choices': json.dumps({'emp': {'name': 'E'}, 'workers': [dict(w, end='2020-01-01', fin='x'), dict(w, id='w2', end='2026-12-01', fin={'why': '<b>', 'unpaid': 'x', 'other': -4, 'vale': 1e300, 'perf': 7})], 'slips': []}),
             'ids with quotes': json.dumps({'emp': {'name': 'E'}, 'workers': [dict(w, id='a"><img src=x onerror=window.__x=1>')], 'slips': []}),
             'huge and negative': json.dumps({'emp': {'name': 'E'}, 'workers': [dict(w, wage=-5), dict(w, id='w2', wage=1e308), dict(w, id='w3', start='2026-02-31'), dict(w, id='w4', start='9999-01-01')], 'slips': [{'id': 's1', 'wid': 'w1', 'period': '2026-11', 'basic': -1, 'extra': 'x', 'vale': 1e300, 'c': {'sssEE': -3, 'er': 'x'}}]})}
    for name, raw in cases.items():
        pg = await fresh(ctx, raw=raw)
        check(await pg.locator('.tabs a').count() == 6 and len(await text(pg, 'main')) > 80, 'stored "%s": the app still opens' % name)
        await clean_page(pg, 'stored "%s"' % name)
        check(not await pg.evaluate("window.__x") and await pg.evaluate("document.querySelectorAll('main img').length") == 0, 'stored "%s": nothing in it becomes HTML' % name)
        check(not pg.errs, 'stored "%s": no page errors %s' % (name, pg.errs[:2]))
        if name == 'not JSON': check(await pg.evaluate("k=>localStorage.getItem(k+'-hindi-mabasa')", KEY) == raw, 'an unreadable record is set aside, not thrown away')
        await go(pg, 'tao'); await pg.evaluate("document.getElementById('e-addr').value='Lungsod';document.getElementById('e-addr').dispatchEvent(new Event('change',{bubbles:true}))")
        cleaned = await stored(pg)
        if name == 'bad end date and choices':
            ww = cleaned['workers']; check(ww[0]['end'] == '' and 'fin' not in ww[0] and ww[1]['fin'] == {'why': 'agree', 'unpaid': None, 'paid13': False, 'forfeit': False, 'other': 0, 'vale': 1e9, 'perf': '7'}, 'a last day before the start is dropped and final pay choices are bounded (%s)' % ww[1].get('fin'))
        if name == 'huge and negative':
            st = [[w['id'], w['wage']] for w in cleaned['workers']]; check(st == [['w1', 0], ['w2', 1e9]], 'bad dates are dropped and amounts are bounded (%s)' % st)
        await pg.close()

    # storage blocked (private mode on some phones): the app still works for the visit
    pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.route('**/*', block); await pg.clock.set_fixed_time(NOW)
    await pg.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new DOMException('denied','SecurityError')}})")
    await pg.goto(BASE + '/kasama/')
    check('Nena Cruz' in await text(pg, 'main') and not errs, 'works with storage blocked %s' % errs[:2])
    await pg.close()

    # nothing leaves the phone: only this site is contacted (the analytics beacon is the one outside address, and it carries no records)
    pg = await fresh(ctx, data=state([worker()]))
    for t in TABS: await go(pg, t)
    out = sorted({re.sub(r'^(https?://[^/]+).*', r'\1', u) for u in pg.reqs if not u.startswith(BASE) and not u.startswith('blob:') and not u.startswith('data:')})
    check(out in ([], ['https://static.cloudflareinsights.com']), 'no outside address is contacted except the analytics script (%s)' % out)
    await pg.close()

# =====================================================================
# 4. BACKUP: file, restore, the always-on line and the reminder
# =====================================================================
async def t_backup(ctx):
    data = state([worker(), worker('w2', 'Ben Cruz', kind='emp', wage=18000, start='2025-05-05')], meta={'bkAt': 0, 'chg': 0, 'seen': 0, 'snz': 0, 'nopop': False})
    pg = await fresh(ctx, data=data)
    check(await pg.is_visible('#pop [role=dialog]') and 'Mahalaga: i-backup' in await text(pg, '#pop'), 'first notice when there are records and no backup')
    check(await pg.evaluate("document.activeElement&&document.activeElement.dataset.act") == 'popbk', 'the notice takes keyboard focus')
    await pg.keyboard.press('Escape')
    check(not await pg.is_visible('#pop'), 'Escape closes the notice')
    check('Wala pang backup' in await text(pg, '#bkline'), 'always-on line says there is no backup yet')
    await pg.reload(); check(not await pg.is_visible('#pop'), 'the notice does not come back the same day')
    await go(pg, 'sahod'); await pg.click('[data-act=saveslip]')
    async with pg.expect_download() as dl:
        await go(pg, 'tao'); await pg.click('[data-act=bkfile]')
    d = await dl.value
    check(d.suggested_filename == 'kasama-backup-2026-12-23.json', 'backup file name has the date (%s)' % d.suggested_filename)
    path = await d.path(); blob = json.load(open(path, encoding='utf-8'))
    check(blob.get('app') == 'dunong-kasama' and len(blob['data']['workers']) == 2 and len(blob['data']['slips']) == 1, 'the file holds the people and payslips')
    check('Huling backup: ngayon' in await text(pg, '#bkline') and 'warn' not in (await pg.get_attribute('#bkline p', 'class')), 'the line turns to "last backup: today"')
    before = await stored(pg)
    await pg.close()

    # a new phone: restore from the file, nothing to confirm because it only holds the sample
    pg = await fresh(ctx, '#tao')
    await pg.set_input_files('#bkpick', path)
    await pg.wait_for_function("k=>{try{return JSON.parse(localStorage.getItem(k)).sample===false}catch(e){return false}}", arg=KEY)
    after = await stored(pg)
    check(after['workers'] == before['workers'] and after['slips'] == before['slips'] and after['emp'] == before['emp'], 'restore on a new phone brings back every person and payslip exactly')
    check('Ana Reyes' in await text(pg, '#v-tao'), 'restored people are on the screen')
    # restoring over real records asks first, and Cancel keeps them
    other = state([worker('z', 'Ibang Tao')])
    await pg.fill('#bk', json.dumps(other)); await pg.click('[data-act=bkload]')
    check(await pg.is_visible('#bkconfirm') and '2 tao at 1 payslip' in await text(pg, '#bkconfirm') and '1 tao at 0 payslip' in await text(pg, '#bkconfirm'), 'restoring over real records shows what will be replaced')
    await pg.click('[data-act=bkno]')
    check(len((await stored(pg))['workers']) == 2, 'Cancel keeps the current records')
    await pg.fill('#bk', json.dumps(other)); await pg.click('[data-act=bkload]'); await pg.click('[data-act=bkyes]')
    check([w['name'] for w in (await stored(pg))['workers']] == ['Ibang Tao'], 'Yes replaces them')
    for junk in ['', 'hello', '{"emp":1}', '[]', '{"app":"dunong-asenso","puhunan":{}}', json.dumps({'emp': {}, 'workers': 'x', 'slips': []})]:
        await pg.fill('#bk', junk); await pg.click('[data-act=bkload]')
        check('Hindi mabasa ang backup' in await text(pg, '#toast') and [w['name'] for w in (await stored(pg))['workers']] == ['Ibang Tao'] and not await pg.is_visible('#bkconfirm'), 'a pasted "%s" is refused and nothing changes' % junk[:24])
    check(not pg.errs, 'no page errors during backup and restore %s' % pg.errs[:3]); await pg.close()

    # the reminder comes back after 30 days only if something changed; the tick box stops the pop-up but not the line
    day = 864e5; t0 = NOW.timestamp() * 1000
    def meta(**k): m = {'bkAt': 0, 'chg': 0, 'seen': 0, 'snz': 0, 'nopop': False}; m.update(k); return m
    for label, m, pop, cls in [('backup 5 days ago', meta(bkAt=t0 - 5 * day, chg=3, seen=1), False, 'ok'), ('backup 31 days ago, nothing changed', meta(bkAt=t0 - 31 * day, seen=1), False, 'warn'),
                               ('backup 31 days ago, 1 change', meta(bkAt=t0 - 31 * day, chg=1, seen=1), True, 'warn'), ('backup 31 days ago, snoozed', meta(bkAt=t0 - 31 * day, chg=1, seen=1, snz=t0 + 1000), False, 'warn'),
                               ('backup 31 days ago, do not remind', meta(bkAt=t0 - 31 * day, chg=1, seen=1, nopop=True), False, 'warn'), ('backup 95 days ago, do not remind', meta(bkAt=t0 - 95 * day, chg=1, seen=1, nopop=True), False, 'bad'),
                               ('never backed up, first notice seen 31 days ago', meta(seen=t0 - 31 * day, chg=2), True, 'bad')]:
        pg = await fresh(ctx, data=state([worker()], meta=m))
        check(await pg.is_visible('#pop [role=dialog]') == pop, '%s: pop-up %s' % (label, 'shown' if pop else 'not shown'))
        c = await pg.get_attribute('#bkline p', 'class'); got = 'bad' if ' bad' in c else 'warn' if ' warn' in c else 'ok'
        check(got == cls, '%s: the line is %s (%s)' % (label, cls, got))
        if label.endswith('1 change'):
            check('31 araw nang walang backup' in await text(pg, '#pop'), 'the reminder says how many days')
            await pg.check('#popstop'); await pg.click('[data-act=poplater]')
            check((await stored(pg))['meta']['nopop'] is True and await pg.is_visible('#bkline'), '"do not remind me" is saved and the line stays')
        await pg.close()
    pg = await fresh(ctx)
    check(not await pg.is_visible('#pop') and await text(pg, '#bkline') == '', 'no reminder and no line while only the sample is shown')
    await pg.close()

# =====================================================================
# 5. UI: small phones, dark mode, both languages, accessibility
# =====================================================================
async def axe(pg, where):
    if not AXE: return
    if not await pg.evaluate("!!window.axe"):
        src = open(AXE).read()
        await pg.route('**/__axe.js', lambda r: r.fulfill(body=src, content_type='application/javascript'))
        await pg.add_script_tag(url=BASE + '/__axe.js')
    res = await pg.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa']}).then(r=>r.violations.map(v=>v.id+': '+v.nodes.length+' '+v.nodes[0].html.slice(0,90)))")
    check(not res, 'axe WCAG A/AA, %s: %s' % (where, res))

async def t_ui(ctx):
    ws = [worker('a', 'Maria Concepcion Dela Cruz-Villanueva', wage=4800, end='2026-12-20', fin={'why': 'left', 'forfeit': True, 'other': 250.5, 'vale': 100, 'perf': 'Masipag at mapagkakatiwalaan sa lahat ng gawain sa bahay.'}), worker('b', 'Ben', kind='emp', wage=125000.55, start='2025-01-06'), worker('c', 'Nita', start='2026-12-11', reg={'sss': False, 'ph': False, 'hdmf': False})]
    for scheme in ['light', 'dark']:
        for lang in ['tl', 'en']:
            for width in [320, 768, 1280]:
                pg = await fresh(ctx, lang=lang, scheme=scheme, width=width, data=state(ws, emp={'name': 'Pamilya Santos-Villanueva ng Parañaque'}))
                for t in TABS:
                    await go(pg, t)
                    if t == 'sahod': await pg.click('[data-act=saveslip]')
                    if t == 'tao': await pg.click('[data-act=new]'); await pg.evaluate("document.querySelector('#backup details').open=true")
                    w = await pg.evaluate("document.documentElement.scrollWidth")
                    check(w <= width, 'no sideways scroll at %spx, %s %s %s (%s)' % (width, scheme, lang, t, w))
                    if width == 320:
                        over = await pg.evaluate("()=>[...document.querySelectorAll('main *, header *, nav *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>innerWidth+1&&!e.closest('.scroll')&&!e.closest('.tabs')}).map(e=>e.tagName+'.'+e.className).slice(0,3)")
                        check(not over, 'nothing sticks out at 320px, %s %s %s: %s' % (scheme, lang, t, over))
                        await axe(pg, '%s %s %s' % (scheme, lang, t))
                        if SHOTS:
                            os.makedirs(SHOTS, exist_ok=True); await pg.screenshot(path=os.path.join(SHOTS, 'kasama-%s-%s-%s.png' % (t, lang, scheme)), full_page=True)
                check(not pg.errs, 'no page errors %s %s %s: %s' % (scheme, lang, width, pg.errs[:2])); await pg.close()
            # the reminder pop-up on a small phone
            pg = await fresh(ctx, lang=lang, scheme=scheme, width=320, data=state(ws, meta={'bkAt': 0, 'chg': 0, 'seen': 0, 'snz': 0, 'nopop': False}))
            check(await pg.is_visible('#pop [role=dialog]'), 'pop-up shows (%s %s)' % (scheme, lang))
            box = await pg.locator('.popcard').bounding_box(); check(box['x'] >= 0 and box['x'] + box['width'] <= 320.5, 'pop-up fits a 320px screen (%s %s)' % (scheme, lang))
            await axe(pg, '%s %s pop-up' % (scheme, lang))
            if SHOTS: await pg.screenshot(path=os.path.join(SHOTS, 'kasama-pop-%s-%s.png' % (lang, scheme)))
            await pg.close()
    # the guides linked from Kasama's Guide tab, both languages: phone width, dark mode, accessibility, one main heading
    guides = []
    for lang in ['tl', 'en']:
        pg = await fresh(ctx, '#gabay', lang=lang, data=state(ws))
        guides += await pg.evaluate("[...document.querySelectorAll('#mga-gabay a')].map(a=>a.getAttribute('href'))")
        await pg.close()
    check(len(guides) == 10 and len(set(guides)) == 10, 'Kasama links to five guides in each language (%s)' % len(guides))
    for scheme in ['light', 'dark']:
        gp = await ctx.new_page(); await gp.emulate_media(color_scheme=scheme); await gp.route('**/*', block)
        await gp.set_viewport_size({'width': 320, 'height': 800}); errs = []; gp.on('pageerror', lambda e: errs.append(str(e)))
        for h in guides:
            r = await gp.goto(BASE + h); check(r.status == 200, 'guide %s opens' % h)
            w = await gp.evaluate("document.documentElement.scrollWidth"); check(w <= 320, 'guide %s has no sideways scroll at 320px, %s (%s)' % (h, scheme, w))
            check(await gp.locator('h1').count() == 1 and await gp.locator('ol.refs li').count() >= 3, 'guide %s has one main heading and a reference list' % h)
            tx = await gp.inner_text('main'); m = BAD.search(tx) or re.search(r'[{}]', tx)
            check(not m, 'guide %s has no broken value (%s)' % (h, tx[max(0, m.start() - 30):m.end() + 20] if m else ''))
            await axe(gp, 'guide %s %s' % (h, scheme))
            if SHOTS and scheme == 'light': await gp.screenshot(path=os.path.join(SHOTS, 'guide-%s.png' % h.strip('/').split('/')[-1]), full_page=True)
        check(not errs, 'no page errors on the guides: %s' % errs[:2]); await gp.close()
    pg = await fresh(ctx, width=320, data=state(ws))
    small = await pg.evaluate("()=>[...document.querySelectorAll('button,.tabs a')].filter(e=>e.offsetParent).map(e=>[e.textContent.trim().slice(0,18),Math.round(e.getBoundingClientRect().height)]).filter(x=>x[1]<36)")
    if small: warn('some buttons are under 36px tall: %s' % small[:4])
    await pg.close()

# =====================================================================
# 6. UX: language, links, contract, printing, page quality
# =====================================================================
async def t_ux(ctx):
    pg = await fresh(ctx, data=state([worker()]))
    for h in TABS:
        await pg.goto(BASE + '/kasama/#' + h); await pg.reload()
        check(await pg.evaluate("h=>document.getElementById('v-'+h).classList.contains('on')&&document.querySelector('.tabs a[aria-current=page]').getAttribute('href')==='#'+h", h), 'link #%s opens that tab' % h)
    await pg.goto(BASE + '/kasama/#walang-ganito'); await pg.reload(); check(await pg.evaluate("document.getElementById('v-buod').classList.contains('on')"), 'an unknown link opens Summary')
    await pg.click('[data-setlang=en]')
    check(await pg.evaluate("localStorage.getItem('asenso-lang')") == 'en' and await pg.evaluate("document.documentElement.lang") == 'en', 'English is remembered with the shared language setting')
    for t, word in [('buod', 'Take-home pay'), ('tao', 'Restore a backup'), ('sahod', 'Save payslip'), ('bayarin', 'Dues and due dates'), ('kontrata', 'EMPLOYMENT CONTRACT'), ('gabay', 'Who pays the contributions')]:
        await go(pg, t); tx = await text(pg, 'main'); check(word in tx, 'English %s tab shows "%s"' % (t, word))
        tl = [w for w in ['Iuuwing', 'Kaltas', 'Bayarin at', 'Tinanggap', 'kada buwan', 'Wala pang'] if w in tx]
        check(not tl, 'no Tagalog left on the English %s tab: %s' % (t, tl))
    await go(pg, 'bayarin'); check('In 1 day' in await text(pg, '#v-bayarin') and 'In 1 days' not in await text(pg, '#v-bayarin'), 'English says "In 1 day"')
    await pg.click('[data-setlang=tl]'); await go(pg, 'kontrata')
    t = await text(pg, '#k-doc')
    for want in ['KONTRATA SA PAGLILINGKOD', 'Pamilya Santos', 'Ana Reyes', '₱7,800.00 kada buwan', 'Marso 2, 2026', 'Republic Act No. 10361', 'bahagi ng Kasambahay sa SSS, PhilHealth at Pag-IBIG', 'Disyembre 24', 'limang (5) araw']:
        check(want in t, 'contract has %s' % want)
    await pg.fill('#k-rest', 'Sabado'); check('Araw ng pahinga: Sabado' in await text(pg, '#k-doc'), 'typing in the contract form updates the contract')
    await pg.evaluate("window.print=()=>{window.__printed=document.getElementById('printArea').innerText}")
    await pg.click('[data-act=printk]'); check('KONTRATA SA PAGLILINGKOD' in (await pg.evaluate("window.__printed") or ''), 'Print sends the contract to the printer page')
    links = await pg.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href'))")
    check('/sahod/' in links, 'Kasama links to Sahod')
    for h in sorted({l.split('#')[0] for l in links if l.startswith('/')}):
        r = await pg.request.get(BASE + h); check(r.status == 200, 'link %s works (%s)' % (h, r.status))
    title = await pg.title(); check(10 < len(title) <= 65, 'page title fits Google (%d): %s' % (len(title), title))
    desc = await pg.get_attribute('meta[name=description]', 'content'); check(desc and 70 <= len(desc) <= 220, 'page has a description (%d)' % len(desc or ''))
    og = await pg.get_attribute('meta[property="og:image"]', 'content'); r = await pg.request.get(BASE + '/' + og.split('/')[-1]); check(r.status == 200, 'share image exists (%s)' % og)
    rates = await pg.evaluate("SAHOD_RATES"); age = (date.today() - date.fromisoformat(rates['kasambahay']['minWageChecked'])).days
    if age > 45: warn('kasambahay minimum wages were last checked %d days ago: check nwpc.dole.gov.ph' % age)
    check(not pg.errs, 'no page errors %s' % pg.errs[:3]); await pg.close()
    r = await ctx.request.get(BASE + '/kasama/sw.js'); sw = await r.text()
    for f in re.findall(r"'(/[^']+)'", sw):
        rr = await ctx.request.get(BASE + f); check(rr.status == 200, 'offline file %s exists' % f)

GROUPS = [('accuracy', t_accuracy), ('rules', t_rules), ('leaving', t_leaving), ('reliability', t_reliability), ('backup', t_backup), ('ui', t_ui), ('ux', t_ux)]

async def main():
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe) if exe else await p.chromium.launch()
        for name, fn in GROUPS:
            if ONLY and ONLY not in name: continue
            print('-', name); n0 = len(fails); t0 = time.time()
            ctx = await b.new_context(viewport={'width': 390, 'height': 800}, timezone_id='Asia/Manila', locale='en-PH', service_workers='block', accept_downloads=True)
            try: await fn(ctx)
            except Exception as e: check(False, '%s crashed: %s' % (name, str(e)[:400]))
            await ctx.close()
            print('  %s (%.0fs)' % ('ok' if len(fails) == n0 else '%d failed' % (len(fails) - n0), time.time() - t0))
        await b.close()
    if warns: print('WARNINGS %d' % len(warns))
    print('FAILED %d' % len(fails) if fails else 'ALL PASSED')
    sys.exit(1 if fails else 0)

asyncio.run(main())
