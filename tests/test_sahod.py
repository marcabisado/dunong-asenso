"""Browser tests for Sahod (/sahod/). Run: tests/run_sahod.sh [group]
Groups: accuracy, reliability, intelligence, ui, ux, offline (or part of a name, e.g. "acc").
Needs python3 with playwright, and Chrome or Playwright's Chromium. Optional: AXE=path/to/axe.min.js,
SHOTS=folder to save screenshots of every tab for a human look.

Expected numbers are worked out here in plain Python, independently of sahod/app.js, and the
headline examples are pinned to the ones printed in the guides and the Sahod FAQ (₱20,000 → ₱18,300,
₱35,000 → ₱30,473.70, MP2 ₱1,000 a month → ₱71,842). A real rate change makes these fail on purpose:
update the numbers here together with sahod/rates.js and the guides (see RATES.md).
The browser clock is fixed to 2026-12-14 10:00 Manila unless a test sets another date."""
import asyncio, json, os, random, re, sys, time
from datetime import datetime, date, timezone, timedelta
from playwright.async_api import async_playwright

BASE = os.environ.get('BASE', 'http://127.0.0.1:8003')
AXE = os.environ.get('AXE', '')
SHOTS = os.environ.get('SHOTS', '')
ONLY = sys.argv[1] if len(sys.argv) > 1 else ''
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANILA = timezone(timedelta(hours=8))
NOW = datetime(2026, 12, 14, 10, 0, tzinfo=MANILA)
fails, warns = [], []

def check(cond, msg):
    if not cond:
        fails.append(msg); print('  FAIL', msg)

def warn(msg):
    warns.append(msg); print('  WARN', msg)

def near(a, b, tol=0.005):
    return a is not None and b is not None and abs(a - b) <= tol

def peso(x): return '₱{:,.2f}'.format(x)
def num(s):
    s = re.sub(r'[₱,\s−-]', '', s or '')
    try: return float(s)
    except ValueError: return None

# ---------- reference rules (independent of app.js) ----------
def ref_sss(comp):
    """SSS Circular 2024-006 table: MSC ₱5,000 below ₱5,250 of pay, then one ₱500 step per ₱500 of pay, top ₱35,000 from ₱34,750."""
    if comp < 5250: msc = 5000
    elif comp >= 34750: msc = 35000
    else: msc = 5500 + 500 * int((comp - 5250) // 500)
    reg = min(msc, 20000)
    return dict(msc=msc, ee=msc * 0.05, er=msc * 0.10, ec=30 if msc >= 15000 else 10, mpf=msc - reg)

def ref_ph(basic):
    base = min(100000, max(10000, basic))
    return dict(base=base, ee=base * 0.025, er=base * 0.025)

def ref_pi(pay):
    base = min(10000, pay)
    return dict(ee=base * (0.01 if pay <= 1500 else 0.02), er=base * 0.02)

MONTHLY = [(666667, 183541.80, .35), (166667, 33541.80, .30), (66667, 8541.80, .25), (33333, 1875, .20), (20833, 0, .15)]
ANNUAL = [(8000000, 2202500, .35), (2000000, 402500, .30), (800000, 102500, .25), (400000, 22500, .20), (250000, 0, .15)]
def ref_tax(x, table=MONTHLY):
    for over, base, rate in table:
        if x > over: return base + (x - over) * rate
    return 0.0

def ref_net(basic, taxable_extra=0, nontax=0, mwe=False):
    s, p, i = ref_sss(basic + taxable_extra), ref_ph(basic), ref_pi(basic)
    contrib = s['ee'] + p['ee'] + i['ee']
    taxable = max(0, basic + taxable_extra - contrib)
    tax = 0 if mwe else ref_tax(taxable)
    return dict(contrib=contrib, taxable=taxable, tax=tax, take=basic + taxable_extra + nontax - contrib - tax, sss=s, ph=p, pi=i)

def ref_mp2(monthly, once, rate, comp=True, years=5):
    bal = paid = saved = 0.0
    rows = []
    for y in range(years):
        d = bal * rate
        if y == 0 and once: d += once * rate; bal += once; saved += once
        d += sum(monthly * rate * (12 - m) / 12 for m in range(12))
        bal += 12 * monthly; saved += 12 * monthly
        if comp: bal += d
        else: paid += d
        rows.append((saved, d, bal))
    return dict(total=bal if comp else saved + paid, div=(bal - saved) if comp else paid, rows=rows)

# ---------- page helpers ----------
# Blocked analytics/fonts fail on purpose; asenso.dunong.org images are 'self' on the live site but not on localhost.
IGNORE = re.compile(r'net::ERR_FAILED|https://asenso\.dunong\.org/')
TABS = {'net': 'tab-net', '13': 'tab-13', 'con': 'tab-con', 'mp2': 'tab-mp2'}
RES = {'net': '#nres', '13': '#tres', 'con': '#cres', 'mp2': '#mres'}

PNG = bytes.fromhex('89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000d49444154789c6360000002000001e221bc330000000049454e44ae426082')
def block(route):
    """Keep tests offline: no analytics or fonts; Dunong logos from other sites get a stand-in image."""
    u = route.request.url
    if 'cloudflareinsights' in u or 'fonts.g' in u: return route.abort()
    if re.match(r'https://(asenso\.)?dunong\.org/.*\.png', u): return route.fulfill(body=PNG, content_type='image/png')
    return route.continue_()

async def fresh(ctx, hash_='', when=NOW, lang='tl', scheme=None, init=None):
    pg = await ctx.new_page()
    errs, reqs = [], []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and not IGNORE.search(m.text) else None)
    pg.on('dialog', lambda d: (errs.append('native dialog: ' + d.message), asyncio.ensure_future(d.dismiss())))
    pg.on('request', lambda r: reqs.append((r.method, r.url)))
    if scheme: await pg.emulate_media(color_scheme=scheme)
    if init: await pg.add_init_script(init)
    await pg.route('**/*', block)
    await pg.clock.set_fixed_time(when)
    await pg.goto(BASE + '/sahod/')
    await pg.evaluate("l=>{localStorage.clear();localStorage.setItem('asenso-lang',l)}", lang)
    await pg.goto(BASE + '/sahod/' + hash_)
    await pg.reload()
    pg.errs, pg.reqs = errs, reqs
    return pg

async def tab(pg, name):
    await pg.click('#' + TABS[name])

async def fill(pg, d):
    for k, v in d.items():
        await pg.fill('#' + k, v)

async def rows(pg, sel):
    """Result lines as [label, value] pairs, plus the headline under the key 'BIG'."""
    return await pg.evaluate("""s=>{const o={};const r=document.querySelector(s);
      r.querySelectorAll('.row').forEach(x=>{o[x.children[0].textContent.trim()]=x.children[1].textContent.trim()});
      const b=r.querySelector('.big1');o.BIG=b?b.textContent.trim():'';const sb=r.querySelector('.sub1');o.SUB=sb?sb.textContent.trim():'';
      o.TEXT=r.innerText;return o}""", sel)

def val(r, label):
    for k, v in r.items():
        if k.startswith(label): return num(v)
    return None

async def table(pg, sel):
    return await pg.evaluate("s=>[...document.querySelectorAll(s+' table tbody tr')].map(r=>[...r.children].map(c=>c.textContent.trim()))", sel)

# =====================================================================
# 1. ACCURACY: every number against independent math and the published examples
# =====================================================================
async def t_accuracy(ctx):
    pg = await fresh(ctx)
    # --- rule functions, swept over every peso from ₱0 to ₱40,000 plus the edges of every bracket ---
    pays = list(range(0, 40001, 1)) + [5249.99, 5250, 14749.99, 14750, 20249.99, 20250, 34749.99, 34750, 1500, 1500.01, 9999.99, 10000.01, 99999.99, 100000.01, 250000]
    got = await pg.evaluate("ps=>ps.map(p=>{const s=sssFor(p),h=phFor(p),i=piFor(p);return [s.msc,s.ee,s.er,s.ec,s.mpf,h.ee,i.ee,i.er]})", pays)
    bad = []
    for p, g in zip(pays, got):
        s, h, i = ref_sss(p), ref_ph(p), ref_pi(p)
        exp = [s['msc'], s['ee'], s['er'], s['ec'], s['mpf'], h['ee'], i['ee'], i['er']]
        if any(abs(a - b) > 1e-6 for a, b in zip(g, exp)): bad.append((p, g, exp))
    check(not bad, 'SSS/PhilHealth/Pag-IBIG match the official tables for %d pay levels; first mismatches: %s' % (len(pays), bad[:3]))
    xs = [i * 37.5 for i in range(0, 30000)] + [20833, 20833.01, 33333, 33333.01, 66667, 66667.01, 166667, 166667.01, 666667, 666667.01]
    got = await pg.evaluate("xs=>xs.map(x=>[taxFrom(SAHOD_RATES.taxMonthly,x),taxFrom(SAHOD_RATES.taxAnnual,x*12)])", xs)
    bad = [(x, g) for x, g in zip(xs, got) if abs(g[0] - ref_tax(x)) > 0.005 or abs(g[1] - ref_tax(x * 12, ANNUAL)) > 0.05]
    check(not bad, 'BIR monthly and annual withholding tax (TRAIN, 2023+) for %d amounts; first mismatches: %s' % (len(xs), bad[:3]))
    # brackets join up: no jump in tax at any bracket edge
    for over, base, rate in MONTHLY[:-1]:
        check(near(ref_tax(over), base, 0.05), 'monthly table has no jump at ₱%s' % over)
    check(await pg.evaluate("taxFrom(SAHOD_RATES.taxMonthly,20833)") == 0, 'no tax at exactly ₱20,833')

    # --- take-home pay on screen: the guide and FAQ examples ---
    await tab(pg, 'net')
    await pg.select_option('#nfreq', 'month')
    for basic, take, tax in [(20000, 18300.00, 0.00), (35000, 30473.70, 1701.30)]:
        await fill(pg, {'nbasic': str(basic), 'ntax': '', 'nnon': ''})
        r = await rows(pg, '#nres')
        check(num(r['BIG']) == take, 'take-home on ₱%s = %s as in the guide (%s)' % (basic, peso(take), r['BIG']))
        check(val(r, 'Withholding tax') == tax, 'tax on ₱%s = %s (%s)' % (basic, peso(tax), val(r, 'Withholding tax')))
    # random salaries, with taxable and non-taxable extras: each line, and the lines add up
    rnd = random.Random(7)
    cases = [(rnd.choice([5000, 12000, 18000, 21000, 28000, 45000, 90000, 150000, 400000, 800000]) + rnd.randint(0, 999), rnd.choice([0, 0, 1500, 6000]), rnd.choice([0, 0, 2000])) for _ in range(25)]
    for basic, ex, nt in cases:
        await fill(pg, {'nbasic': str(basic), 'ntax': str(ex) if ex else '', 'nnon': str(nt) if nt else ''})
        r = await rows(pg, '#nres'); e = ref_net(basic, ex, nt)
        ok = (near(val(r, 'SSS'), e['sss']['ee']) and near(val(r, 'PhilHealth'), e['ph']['ee']) and near(val(r, 'Pag-IBIG'), e['pi']['ee'])
              and near(val(r, 'Withholding tax'), round(e['tax'], 2), 0.006) and near(num(r['BIG']), round(e['take'], 2), 0.011))
        check(ok, 'take-home lines for basic ₱%s + ₱%s taxable + ₱%s non-taxable: expected %s, got %s' % (basic, ex, nt, peso(e['take']), r['BIG']))
        parts = basic + ex + nt - val(r, 'Kabuuang kaltas')
        check(near(parts, num(r['BIG']), 0.011), 'gross − total deductions = take-home on screen (₱%s)' % basic)

    # --- contributions tab: the 2026 contributions guide rows ---
    await tab(pg, 'con')
    for pay, sss_total, ph_ee, pi_ee in [(5000, 760, 250, 100), (10000, 1510, 250, 200), (15000, 2280, 375, 200), (20000, 3030, 500, 200), (25000, 3780, 625, 200), (35000, 5280, 875, 200), (40000, 5280, 1000, 200), (100000, 5280, 2500, 200), (150000, 5280, 2500, 200)]:
        await fill(pg, {'cpay': str(pay)})
        t = await table(pg, '#cres')
        d = {r[0]: [num(x) for x in r[1:]] for r in t}
        sss_sum = sum(v[2] for k, v in d.items() if k.startswith('SSS'))
        check(near(sss_sum, sss_total), 'SSS total (you + employer + EC) on ₱%s = ₱%s as in the guide (%s)' % (pay, sss_total, sss_sum))
        check(near(d['PhilHealth'][0], ph_ee) and near(d['PhilHealth'][1], ph_ee), 'PhilHealth ₱%s each on ₱%s' % (ph_ee, pay))
        check(near(d['Pag-IBIG'][0], pi_ee), 'Pag-IBIG ₱%s on ₱%s' % (pi_ee, pay))
        tot = [r for r in t if r[0] in ('Kabuuan', 'Total')][0]
        body = [v for k, v in d.items() if k not in ('Kabuuan', 'Total')]
        check(all(near(num(tot[c]), sum(v[c - 1] for v in body), 0.011) for c in (1, 2, 3)), 'contribution table total row adds up on ₱%s' % pay)
        check(all(near(v[0] + v[1], v[2], 0.011) for v in body), 'each row: you + employer = total on ₱%s' % pay)
        r = await rows(pg, '#cres')
        check(near(val(r, 'Kaltas mo sa isang taon'), 12 * num(tot[1]), 0.02), 'yearly share = 12 × monthly on ₱%s' % pay)

    # --- 13th month pay: the guide's examples ---
    await tab(pg, '13')
    for f, pay, msg in [({'tbasic': '10000', 'tmonths': '12'}, 10000, 'full year'),
                        ({'tbasic': '20000', 'tmonths': '6'}, 10000, 'prorated, started in July'),
                        ({'tbasic': '18000', 'tmonths': '12', 'tunpaid': '3000'}, 17750, 'with ₱3,000 unpaid absences'),
                        ({'tbasic': '', 'tmonths': '12', 'tunpaid': '', 'ttotal': '120000'}, 10000, 'from total basic salary')]:
        await fill(pg, {'tbasic': '', 'tunpaid': '', 'ttotal': '', 'tother': ''}); await fill(pg, f)
        r = await rows(pg, '#tres')
        check(num(r['BIG']) == pay, '13th month, %s = %s (%s)' % (msg, peso(pay), r['BIG']))
    # guide: ₱40,000 13th month + ₱60,000 other bonus → ₱10,000 taxable
    await fill(pg, {'tbasic': '40000', 'tmonths': '12', 'tunpaid': '', 'ttotal': '', 'tother': '60000'})
    r = await rows(pg, '#tres')
    check(val(r, 'May tax na bahagi') == 10000, '₱40,000 13th month + ₱60,000 bonus: ₱10,000 is taxable as in the guide (%s)' % val(r, 'May tax na bahagi'))
    check(val(r, 'Walang tax') == 30000, '... and ₱30,000 of the 13th month is tax-free (%s)' % val(r, 'Walang tax'))

    # --- MP2: the guide and FAQ example and other mixes ---
    await tab(pg, 'mp2')
    for m, once, rate, comp in [(1000, 0, 7.12, True), (1000, 0, 7.12, False), (500, 20000, 7.12, True), (0, 100000, 6.5, True), (2500, 0, 7.10, False)]:
        await fill(pg, {'mmonth': str(m) if m else '', 'monce': str(once) if once else '', 'mrate': str(rate)})
        await pg.select_option('#mpay', 'comp' if comp else 'annual')
        r = await rows(pg, '#mres'); e = ref_mp2(m, once, rate / 100, comp)
        check(near(num(r['BIG']), round(e['total'], 2), 0.011), 'MP2 ₱%s/month + ₱%s once at %s%% %s = %s (%s)' % (m, once, rate, 'compounded' if comp else 'paid out', peso(e['total']), r['BIG']))
        t = await table(pg, '#mres')
        check(len(t) == 5 and all(near(num(a[3]), round(b[2], 2), 0.011) for a, b in zip(t, e['rows'])), 'MP2 year-by-year table, %s/%s' % (m, once))
    await fill(pg, {'mmonth': '1000', 'monce': '', 'mrate': '7.12'}); await pg.select_option('#mpay', 'comp')
    r = await rows(pg, '#mres')
    check(round(num(r['BIG'])) == 71842, 'MP2 ₱1,000 a month at 7.12%% = about ₱71,842 as in the FAQ and guide (%s)' % r['BIG'])

    # --- the FAQ and guides repeat the right rates ---
    rates = await pg.evaluate("SAHOD_RATES")
    faq = open(os.path.join(ROOT, 'sahod/index.html'), encoding='utf-8').read()
    check('%.2f%%' % (rates['mp2']['rate'] * 100) in faq, 'FAQ shows the MP2 rate in rates.js (%.2f%%)' % (rates['mp2']['rate'] * 100))
    check('₱{:,}'.format(rates['thirteenth']['taxFreeCap']) in faq, 'FAQ shows the 13th month tax-free cap in rates.js')
    for g in ['kaltas-sa-sahod', 'en/salary-deductions-and-take-home-pay', 'sss-philhealth-pag-ibig-contribution', 'en/sss-philhealth-pag-ibig-contributions-2026']:
        t = open(os.path.join(ROOT, 'guides', g, 'index.html'), encoding='utf-8').read()
        check('₱35,000' in t and '₱5,000' in t, 'guide %s names the SSS MSC range ₱5,000–₱35,000' % g)
    check(not pg.errs, 'no page errors %s' % pg.errs)

# =====================================================================
# 2. RELIABILITY: odd input, fuzzing, privacy, storage failures, speed
# =====================================================================
JUNK = ['', ' ', 'abc', '-5000', '0', '0.0', '₱', ',', '1e999', 'NaN', 'Infinity', '12,34,5', '₱ 20 000', '20000.999', '٣٠٠٠٠',
        '9'*30, '<img src=x onerror=alert(1)>', '"; alert(1);//', '½', '20k', '  ₱20,000.00  ', '.5', '-0', '0x10', '1/2']
FIELDS = {'net': ['nbasic', 'ntax', 'nnon'], '13': ['tbasic', 'tmonths', 'tunpaid', 'ttotal', 'tother'], 'con': ['cpay'], 'mp2': ['mmonth', 'monce', 'mrate']}
BAD_TEXT = re.compile(r'NaN|Infinity|undefined|null|\[object|e\+\d|₱-|−\s*₱-')

async def t_reliability(ctx):
    pg = await fresh(ctx)
    # same amount written different ways gives the same answer
    await tab(pg, 'net')
    seen = set()
    for s in ['20000', '20,000', '₱20,000', '₱ 20 000', ' 20000.00 ', '20000.', '20k', '20K']:
        await fill(pg, {'nbasic': s}); seen.add((await rows(pg, '#nres'))['BIG'])
    check(len(seen) == 1, 'peso signs, commas and spaces are understood (%s)' % seen)
    # empty, zero and negative give a friendly hint, not a result
    for s in ['', '0', '-5000', 'abc', '20,000php', '1/2']:
        await fill(pg, {'nbasic': s})
        t = await pg.inner_text('#nres')
        check('₱' not in t and len(t) > 10, 'basic "%s" shows a hint instead of a result (%r)' % (s, t[:60]))
    # fuzz: random and hostile input in every field never shows NaN/Infinity/undefined, never runs injected code
    rnd = random.Random(11)
    for name, fields in FIELDS.items():
        await tab(pg, name)
        for _ in range(60):
            f = {k: rnd.choice(JUNK + [str(rnd.uniform(-1e6, 1e7)), str(rnd.randint(0, 200000))]) for k in fields}
            await fill(pg, f)
            if name == 'net': await pg.set_checked('#nmwe', rnd.random() < .3)
            if name == 'mp2': await pg.select_option('#mpay', rnd.choice(['comp', 'annual']))
            t = await pg.inner_text(RES[name])
            if BAD_TEXT.search(t):
                check(False, '%s tab shows broken text for %s: %r' % (name, f, BAD_TEXT.search(t).group(0))); break
    check(not await pg.evaluate("!!document.querySelector('img[src=x]')"), 'typed HTML is never inserted into the page')
    # very large salaries stay readable (no 1e+21 style numbers)
    await tab(pg, 'net'); await fill(pg, {'nbasic': '5000000000', 'ntax': '', 'nnon': ''})
    t = (await rows(pg, '#nres'))['BIG']
    check(re.fullmatch(r'₱[\d,]+\.\d\d', t or '') is not None, 'a ₱5 billion salary still prints a normal peso amount (%s)' % t)
    # every result is rounded to centavos
    allr = await pg.evaluate("[...document.querySelectorAll('#nres b')].map(b=>b.textContent)")
    check(all(re.fullmatch(r'(− )?₱[\d,]+\.\d\d', x) for x in allr), 'every amount has exactly two decimals: %s' % [x for x in allr if not re.fullmatch(r'(− )?₱[\d,]+\.\d\d', x)])
    # privacy: nothing typed ever leaves the phone. Allowed: GETs of this site's files and the Dunong logos.
    await tab(pg, 'net'); await fill(pg, {'nbasic': '23456.78', 'ntax': '', 'nnon': ''})
    sent = [r for r in pg.reqs if r[0] != 'GET' or not re.match(r'(%s|https://dunong\.org/assets/|https://asenso\.dunong\.org/|https://static\.cloudflareinsights|https://fonts\.g)' % re.escape(BASE), r[1])]
    check(not sent, 'nothing sent anywhere while typing: %s' % sent[:3])
    check(not [r for r in pg.reqs if '23456' in r[1]], 'typed amounts never appear in any web address')
    keys = await pg.evaluate("Object.keys(localStorage)")
    check(set(keys) <= {'asenso-lang'}, 'only the language is saved in the browser (%s)' % keys)
    check(await pg.evaluate("document.cookie") == '', 'no cookies')
    check(not pg.errs, 'no page errors during fuzzing: %s' % pg.errs[:3])
    # speed: a recalculation is instant even on a slow phone (4× CPU slowdown)
    cdp = await ctx.new_cdp_session(pg)
    await cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})
    ms = await pg.evaluate("()=>{const e=document.getElementById('nbasic');const t=performance.now();for(let i=0;i<200;i++){e.value=String(15000+i*97);e.dispatchEvent(new Event('input'))}return (performance.now()-t)/200}")
    check(ms < 16, 'one take-home recalculation takes under 16 ms on a slow phone (%.2f ms)' % ms)
    await cdp.send('Emulation.setCPUThrottlingRate', {'rate': 1})
    await pg.close()
    # still works when the browser blocks storage (private mode, some in-app browsers)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}})")
    await pg.route('**/*', block); await pg.clock.set_fixed_time(NOW)
    await pg.goto(BASE + '/sahod/')
    await pg.click('#tab-net'); await pg.fill('#nbasic', '20000')
    check(num((await rows(pg, '#nres'))['BIG']) == 18300 and not errs, 'works with storage blocked (%s)' % errs)
    await pg.click('.lgb[data-l=en]')
    check(await pg.evaluate("document.documentElement.lang") == 'en', 'language toggle works with storage blocked')
    await pg.close()
    # the main pages it links to exist
    pg = await fresh(ctx)
    links = await pg.evaluate("[...new Set([...document.querySelectorAll('a[href^=\"/\"]')].map(a=>a.getAttribute('href').split('#')[0]))]")
    missing = []
    for h in links:
        r = await pg.request.get(BASE + h)
        if r.status != 200: missing.append((h, r.status))
    check(not missing, 'every link on the page works: %s' % missing)
    # rates are kept fresh (warnings only: the dates move on by themselves)
    rates = await pg.evaluate("SAHOD_RATES")
    age = (date.today() - date.fromisoformat(rates['checked'])).days
    if age > 45: warn('sahod/rates.js was last checked %d days ago (%s): check the rates against RATES.md' % (age, rates['checked']))
    if rates['thirteenth']['deadline'][0] < date.today().year: warn('13th month deadline in rates.js is for %s: update it after DOLE\'s advisory' % rates['thirteenth']['deadline'][0])
    check(await pg.evaluate("[...document.querySelectorAll('.ratesChecked')].every(e=>e.textContent===SAHOD_RATES.checked)"), 'page shows the rates-checked date from rates.js')

# =====================================================================
# 3. INTELLIGENCE: does it handle real situations sensibly?
# =====================================================================
def at(y, m, d, h=10): return datetime(y, m, d, h, 0, tzinfo=MANILA)

async def t_intelligence(ctx):
    pg = await fresh(ctx)
    await tab(pg, 'net'); await pg.select_option('#nfreq', 'semi')
    # MPF only above an MSC of ₱20,000
    await fill(pg, {'nbasic': '20000'}); r = await rows(pg, '#nres')
    check(not any('MPF' in k for k in r), 'no MPF mention at ₱20,000')
    await fill(pg, {'nbasic': '30000'}); r = await rows(pg, '#nres')
    check(any('MPF' in k for k in r), 'MPF is mentioned at ₱30,000')
    # pay twice a month shows half
    check(peso(num(r['BIG']) / 2) in r['SUB'], 'kinsenas shows half the monthly take-home (%s)' % r['SUB'])
    await pg.select_option('#nfreq', 'month'); r = await rows(pg, '#nres')
    check(r['SUB'] == '', 'monthly pay hides the per-payday line')
    # minimum wage earners pay no income tax; SSS still counts overtime
    await fill(pg, {'nbasic': '25000', 'ntax': '4000'}); await pg.check('#nmwe'); r = await rows(pg, '#nres')
    check(val(r, 'Withholding tax') == 0 and 'exempt' in r['TEXT'], 'minimum wage earner: no withholding tax, and the screen says why')
    check(near(val(r, 'SSS'), ref_sss(29000)['ee']), 'overtime counts for SSS')
    await pg.uncheck('#nmwe')
    # non-taxable allowances add to pay without adding tax
    await fill(pg, {'nbasic': '40000', 'ntax': '', 'nnon': ''}); a = await rows(pg, '#nres')
    await fill(pg, {'nnon': '2000'}); b = await rows(pg, '#nres')
    check(val(a, 'Withholding tax') == val(b, 'Withholding tax') and near(num(b['BIG']) - num(a['BIG']), 2000), 'a ₱2,000 non-taxable allowance adds exactly ₱2,000')
    # tax gets explained
    check(await pg.locator('#nres details.more').count() == 1, '"How this was worked out" is offered')
    # someone who types a DAILY wage (e.g. ₱695 a day) must not get a negative take-home pay
    await fill(pg, {'nbasic': '695', 'ntax': '', 'nnon': ''}); r = await rows(pg, '#nres')
    check(not (num(r['BIG']) is not None and '-' in r['BIG']), 'no negative take-home for ₱695 (%s)' % r['BIG'])
    check(re.search(r'arawan|daily', r['TEXT'], re.I) is not None, 'a ₱695 "monthly" salary gets a note that it looks like a daily wage')
    check('₱695.00 × 313 ÷ 12 = ₱18,127.92' in r['TEXT'], 'the note gives the monthly equivalent with DOLE\'s 313 factor (%r)' % r['TEXT'][:200])
    href = await pg.get_attribute('#nres .warnp a', 'href')
    check(href == '/guides/arawang-sahod-sa-buwanang-sahod/' and (await pg.request.get(BASE + href)).status == 200, 'the daily-wage note links to the daily-to-monthly guide (%s)' % href)

    # 13th month: prorating, overrides, limits
    await tab(pg, '13')
    await fill(pg, {'tbasic': '15000', 'tmonths': '4', 'tunpaid': '', 'ttotal': '', 'tother': ''}); r = await rows(pg, '#tres')
    check(num(r['BIG']) == 5000 and re.search(r'[Pp]rorated', r['TEXT']), 'worked 4 months: prorated ₱5,000 with a note')
    await fill(pg, {'tmonths': '15'}); r = await rows(pg, '#tres')
    check(num(r['BIG']) == 15000, 'more than 12 months counts as 12 (%s)' % r['BIG'])
    await fill(pg, {'tmonths': '12', 'ttotal': '150000'}); r = await rows(pg, '#tres')
    check(num(r['BIG']) == 12500 and not re.search(r'[Pp]rorated', r['TEXT']), 'total basic salary overrides months (raise mid-year)')
    await fill(pg, {'ttotal': '', 'tunpaid': '999999'}); t = await pg.inner_text('#tres')
    check('₱' not in t, 'absences larger than pay give a hint, not a negative 13th month')
    # tax on a bonus above ₱90,000 should use the worker's real tax bracket.
    # ₱21,000 a month (₱252,000 a year) minus ₱1,775/month contributions is below ₱250,000 → the ₱16,000 excess bonus
    # brings taxable income to ₱246,700, which is still under ₱250,000, so the tax on it is ₱0, not 15%.
    await fill(pg, {'tbasic': '21000', 'tmonths': '12', 'tunpaid': '', 'ttotal': '', 'tother': '85000'}); r = await rows(pg, '#tres')
    contrib = ref_net(21000)['contrib']
    annual = 21000 * 12 - contrib * 12
    exp = ref_tax(annual + 16000, ANNUAL) - ref_tax(annual, ANNUAL)
    est = val(r, 'Tantiyang tax')
    check(est is not None and near(est, exp, 1), 'tax on the taxable bonus uses the real bracket after contributions: expected %s, got %s' % (peso(exp), est))
    # a high earner's taxable bonus is taxed at their marginal rate
    await fill(pg, {'tbasic': '150000', 'tother': '0'}); r = await rows(pg, '#tres')
    a2 = 150000 * 12 - ref_net(150000)['contrib'] * 12
    exp = ref_tax(a2 + 60000, ANNUAL) - ref_tax(a2, ANNUAL)
    check(near(val(r, 'Tantiyang tax'), exp, 1), '₱150,000/month: tax on the ₱60,000 taxable part = %s (%s)' % (peso(exp), val(r, 'Tantiyang tax')))

    # MP2 minimum
    await tab(pg, 'mp2'); await fill(pg, {'mmonth': '300', 'monce': '', 'mrate': '7.12'})
    check('₱500' in await pg.inner_text('#mres'), 'saving ₱300 a month warns about the ₱500 minimum')
    await fill(pg, {'mmonth': '500'})
    check(await pg.locator('#mres .warnp').count() == 0, 'no warning at ₱500')
    await fill(pg, {'mrate': '712'})
    t = await pg.inner_text('#mres')
    check('₱' not in t.split('\n')[0] and re.search(r'dibidendo|dividend', t, re.I), 'a dividend of 712%% (typo for 7.12) is flagged, not projected (%r)' % t[:80])
    await fill(pg, {'mrate': '%.2f' % (await pg.evaluate("SAHOD_RATES.mp2.rate") * 100)})
    check(await pg.input_value('#mrate') == '%.2f' % (await pg.evaluate("SAHOD_RATES.mp2.rate") * 100), 'dividend field starts at the latest declared rate')
    await pg.close()

    # 13th month season: Nov 1 to Dec 24, opens the 13th month tab and counts down
    for when, shown, tab_, txt in [(at(2026, 12, 14), True, 'tab-13', '10 araw na lang'), (at(2026, 12, 23), True, 'tab-13', '1 araw na lang'),
                                   (at(2026, 12, 24), True, 'tab-13', 'ngayon na'), (at(2026, 12, 25), False, 'tab-net', None),
                                   (at(2026, 11, 1, 0), True, 'tab-13', '53 araw'), (at(2026, 10, 31, 23), False, 'tab-net', None),
                                   (at(2027, 6, 1), False, 'tab-net', None)]:
        pg = await fresh(ctx, when=when)
        vis = await pg.is_visible('#s13')
        check(vis == shown, '%s: deadline banner %s' % (when.date(), 'shown' if shown else 'hidden'))
        check(await pg.get_attribute('#' + tab_, 'aria-selected') == 'true', '%s opens %s' % (when.date(), tab_))
        if txt: check(txt in await pg.inner_text('#s13'), '%s countdown says "%s" (%s)' % (when.date(), txt, await pg.inner_text('#s13')))
        await pg.close()
    pg = await fresh(ctx, '#mp2')
    check(await pg.get_attribute('#tab-mp2', 'aria-selected') == 'true', 'a #mp2 link wins over the 13th month season')
    await pg.close()
    # English countdown grammar
    pg = await fresh(ctx, when=at(2026, 12, 23), lang='en')
    check('1 day left' in await pg.inner_text('#s13'), 'English says "1 day left", not "1 days left"')
    await pg.close()
    # the deadline year follows the calendar, so January never shows last year's deadline
    for when, want in [(at(2026, 12, 26), 'Disyembre 24, 2026'), (at(2027, 1, 5), 'Disyembre 24, 2027')]:
        pg = await fresh(ctx, '#13th-month', when=when); await fill(pg, {'tbasic': '20000'})
        t = await pg.inner_text('#tres'); check(want in t, 'on %s the 13th month result says %s (%s)' % (when.date(), want, t[:90].replace('\n', ' ')))
        await pg.close()

# =====================================================================
# 4. UI: layout on small phones, dark mode, accessibility, sizes
# =====================================================================
FILLS = {'net': {'nbasic': '₱35,000', 'ntax': '2000', 'nnon': '1000'}, '13': {'tbasic': '120000', 'tother': '60000'},
         'con': {'cpay': '30000'}, 'mp2': {'mmonth': '300', 'monce': '20000'}}

async def t_ui(ctx):
    for scheme in ['light', 'dark']:
        for lang in ['tl', 'en']:
            for width in [320, 768, 1280]:
                pg = await fresh(ctx, lang=lang, scheme=scheme)
                await pg.set_viewport_size({'width': width, 'height': 800})
                for name, f in FILLS.items():
                    await tab(pg, name); await fill(pg, f)
                    for d in await pg.locator('details').all(): await d.evaluate("d=>d.open=true")
                    w = await pg.evaluate("document.documentElement.scrollWidth")
                    check(w <= width, 'no sideways scroll at %spx, %s %s %s (%s)' % (width, scheme, lang, name, w))
                    if width == 320:
                        over = await pg.evaluate("""()=>[...document.querySelectorAll('.tool *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>innerWidth+1&&!e.closest('.tw')}).map(e=>e.tagName+'.'+e.className).slice(0,3)""")
                        check(not over, 'nothing sticks out of the screen at 320px, %s %s %s: %s' % (scheme, lang, name, over))
                        if AXE:
                            if not await pg.evaluate("!!window.axe"):
                                src = open(AXE).read()
                                await pg.route('**/__axe.js', lambda r: r.fulfill(body=src, content_type='application/javascript'))
                                await pg.add_script_tag(url=BASE + '/__axe.js')
                            res = await pg.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa']}).then(r=>r.violations.map(v=>v.id+': '+v.nodes.length))")
                            check(not res, 'axe WCAG A/AA, %s %s %s: %s' % (scheme, lang, name, res))
                        if SHOTS:
                            os.makedirs(SHOTS, exist_ok=True)
                            await pg.screenshot(path=os.path.join(SHOTS, 'sahod-%s-%s-%s.png' % (name, lang, scheme)), full_page=True)
                if width == 320:
                    # one language at a time
                    other = 'en' if lang == 'tl' else 'tl'
                    leak = await pg.evaluate("o=>[...document.querySelectorAll('[data-ab='+o+']')].filter(e=>e.offsetParent!==null).length", other)
                    check(leak == 0, 'only %s text is visible (%s %s, %d %s elements showing)' % (lang, scheme, lang, leak, other))
                    check(await pg.evaluate("[...document.querySelectorAll('h1,[role=heading][aria-level=\"1\"]')].filter(e=>e.offsetParent!==null).length") == 1, 'exactly one main heading visible (%s %s)' % (scheme, lang))
                await pg.close()
    # the pay guides linked from Sahod: phone width, dark mode, accessibility
    pg = await fresh(ctx)
    guides = await pg.evaluate("[...new Set([...document.querySelectorAll('a[href^=\"/guides/\"]')].map(a=>a.getAttribute('href')))].filter(h=>h.split('/').filter(Boolean).length>1)")
    await pg.close()
    check(len(guides) >= 10, 'Sahod links to its guides in both languages (%d)' % len(guides))
    for scheme in ['light', 'dark']:
        gp = await ctx.new_page(); await gp.emulate_media(color_scheme=scheme); await gp.route('**/*', block)
        await gp.set_viewport_size({'width': 320, 'height': 800})
        errs = []; gp.on('pageerror', lambda e: errs.append(str(e)))
        for h in guides:
            await gp.goto(BASE + h)
            w = await gp.evaluate("document.documentElement.scrollWidth")
            check(w <= 320, 'guide %s has no sideways scroll at 320px, %s (%s)' % (h, scheme, w))
            if AXE:
                if not await gp.evaluate("!!window.axe"):
                    src = open(AXE).read()
                    await gp.route('**/__axe.js', lambda r: r.fulfill(body=src, content_type='application/javascript'))
                    await gp.add_script_tag(url=BASE + '/__axe.js')
                res = await gp.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa']}).then(r=>r.violations.map(v=>v.id+': '+v.nodes.length))")
                check(not res, 'axe WCAG A/AA on guide %s, %s: %s' % (h, scheme, res))
        check(not errs, 'no page errors on the guides: %s' % errs[:2])
        await gp.close()
    pg = await fresh(ctx)
    await pg.set_viewport_size({'width': 360, 'height': 800})
    # finger-sized controls and no iPhone zoom-on-focus
    small = await pg.evaluate("""()=>[...document.querySelectorAll('.tool [role=tab],.tool input[type=text],.tool select,.tool label.chk')].filter(e=>e.offsetParent!==null||e.closest('[role=tablist]'))
        .map(e=>{const r=e.getBoundingClientRect();return [e.id||e.className||e.tagName,Math.round(r.height)]}).filter(x=>x[1]&&x[1]<44)""")
    check(not small, 'tabs, fields and checkboxes are at least 44px tall: %s' % small)
    lg = await pg.evaluate("[...document.querySelectorAll('.lgb')].map(e=>Math.round(Math.min(e.getBoundingClientRect().height,e.getBoundingClientRect().width)))")
    check(all(h >= 24 for h in lg), 'language buttons meet the WCAG 2.2 AA 24px target size (%s)' % lg)
    if any(h < 44 for h in lg): warn('language buttons are %spx tall; 44px is easier to tap' % lg)
    fonts = await pg.evaluate("[...document.querySelectorAll('input[type=text],select')].map(e=>[e.id,parseFloat(getComputedStyle(e).fontSize)]).filter(x=>x[1]<16)")
    check(not fonts, 'fields use 16px+ text so phones do not zoom in: %s' % fonts)
    unlabeled = await pg.evaluate("[...document.querySelectorAll('input,select')].filter(e=>!e.closest('label')&&!e.getAttribute('aria-label')&&!(e.id&&document.querySelector('label[for='+e.id+']'))).map(e=>e.id)")
    check(not unlabeled, 'every field has a label: %s' % unlabeled)
    await tab(pg, 'net'); await fill(pg, {'nbasic': '20000'})
    big, body = await pg.evaluate("[parseFloat(getComputedStyle(document.querySelector('#nres .big1')).fontSize),parseFloat(getComputedStyle(document.querySelector('#nres .row')).fontSize)]")
    check(big >= body * 1.5, 'the take-home amount stands out (%.0fpx vs %.0fpx)' % (big, body))
    # result in view: on a phone, the answer is close to the fields
    gap = await pg.evaluate("document.querySelector('#nres .big1').getBoundingClientRect().top-document.querySelector('#nbasic').getBoundingClientRect().bottom")
    check(gap < 800, 'take-home amount is within one phone screen of the salary field (%dpx)' % gap)
    check(not pg.errs, 'no page errors %s' % pg.errs)

# =====================================================================
# 5. UX: navigation, keyboard, language, guidance, page quality
# =====================================================================
async def t_ux(ctx):
    when = at(2027, 3, 1)  # outside 13th month season, so the page opens on take-home pay
    for h, t in [('#13th-month', 'tab-13'), ('#kontribusyon', 'tab-con'), ('#contributions', 'tab-con'), ('#mp2', 'tab-mp2'), ('', 'tab-net'), ('#nonsense', 'tab-net')]:
        pg = await fresh(ctx, h, when=when)
        check(await pg.get_attribute('#' + t, 'aria-selected') == 'true', '%s opens %s' % (h or 'no hash', t))
        await pg.close()
    pg = await fresh(ctx, when=when)
    await pg.evaluate("location.hash='#mp2'"); await pg.wait_for_timeout(50)
    check(await pg.get_attribute('#tab-mp2', 'aria-selected') == 'true', 'changing the link (#mp2) switches tab without reloading')
    # empty state: every tab says what to type first
    for name in TABS:
        await tab(pg, name)
        t = await pg.inner_text(RES[name])
        check(len(t) > 15 and '₱' not in t.split('\n')[0][:2], '%s tab starts with a hint about what to enter (%r)' % (name, t[:50]))
        check(await pg.get_attribute(RES[name], 'aria-live') == 'polite', '%s results are announced to screen readers' % name)
    # answers appear while typing, no button needed
    await tab(pg, 'net'); await pg.type('#nbasic', '25000')
    check('₱' in (await rows(pg, '#nres'))['BIG'], 'take-home appears while typing, no button to press')
    # values survive switching tabs and language
    await tab(pg, 'mp2'); await tab(pg, 'net')
    check(await pg.input_value('#nbasic') == '25000', 'typed salary is kept when switching tabs')
    before = (await rows(pg, '#nres'))['BIG']
    await pg.click('.lgb[data-l=en]')
    r = await rows(pg, '#nres')
    check(r['BIG'] == before and 'take-home' in r['TEXT'].lower(), 'English toggle re-labels results and keeps the numbers')
    check(await pg.evaluate("document.querySelector('#nfreq option').textContent") == 'Twice a month (15th and 30th)', 'dropdown choices are translated')
    check(await pg.evaluate("localStorage.getItem('asenso-lang')") == 'en' and await pg.get_attribute('.lgb[data-l=en]', 'aria-pressed') == 'true', 'English choice is saved and shown as pressed')
    await pg.reload()
    check(await pg.evaluate("document.documentElement.lang") == 'en', 'English stays after reload')
    # keyboard: arrows move between tabs (roving tabindex), Tab goes from the tabs into the first field
    await pg.focus('#tab-net'); await pg.keyboard.press('ArrowRight')
    check(await pg.get_attribute('#tab-13', 'aria-selected') == 'true' and await pg.evaluate("document.activeElement.id") == 'tab-13', 'right arrow moves to the next tab')
    await pg.keyboard.press('ArrowLeft'); await pg.keyboard.press('ArrowLeft')
    check(await pg.evaluate("document.activeElement.id") == 'tab-mp2', 'left arrow wraps around to the last tab')
    check(await pg.evaluate("[...document.querySelectorAll('[role=tab]')].filter(t=>t.tabIndex===0).length") == 1, 'only the selected tab is in the Tab order')
    await pg.focus('#tab-net'); await pg.keyboard.press('Enter'); await pg.keyboard.press('Tab')
    check(await pg.evaluate("document.activeElement.id") == 'nbasic', 'Tab from the tabs goes to the salary field (%s)' % await pg.evaluate("document.activeElement.id"))
    # mobile keyboards: number pads
    modes = await pg.evaluate("[...document.querySelectorAll('.tool input[type=text]')].map(e=>[e.id,e.inputMode]).filter(x=>!['decimal','numeric'].includes(x[1]))")
    check(not modes, 'every amount field opens the number keyboard on phones: %s' % modes)
    check(await pg.evaluate("[...document.querySelectorAll('.tool input[type=text]')].every(e=>e.autocomplete==='off')"), 'browsers do not offer to autofill salaries')
    # explains itself and points to help
    await pg.click('.lgb[data-l=tl]')
    page = await pg.inner_text('body')
    check('Tantiya' in page or 'tantiya' in page, 'says results are estimates')
    check(await pg.locator('a[href*="/guides/"]').count() >= 4, 'links to the pay guides')
    check(await pg.locator('.faq details, details.faq, section.faq details').count() >= 3 or page.count('?') >= 5, 'has a FAQ')
    # page quality: title, description, canonical, structured data, size
    title = await pg.title()
    check(10 < len(title) <= 100, 'page has a title (%d): %s' % (len(title), title))
    if len(title) > 65: warn('page title is %d characters; Google shows about 60 (%s)' % (len(title), title))
    desc = await pg.get_attribute('meta[name=description]', 'content')
    check(desc and 70 <= len(desc) <= 170, 'meta description is %s characters' % (len(desc) if desc else 0))
    check(await pg.get_attribute('link[rel=canonical]', 'href') == 'https://asenso.dunong.org/sahod/', 'canonical URL')
    for s in await pg.evaluate("[...document.querySelectorAll('script[type=\"application/ld+json\"]')].map(s=>s.textContent)"):
        try: json.loads(s)
        except ValueError as e: check(False, 'structured data is valid JSON: %s' % e)
    check('sahod' in open(os.path.join(ROOT, 'sitemap.xml')).read(), 'Sahod is in the sitemap')
    size = sum(os.path.getsize(os.path.join(ROOT, 'sahod', f)) for f in os.listdir(os.path.join(ROOT, 'sahod')))
    check(size < 120000, 'Sahod files are small enough for slow data (%d KB)' % (size // 1024))
    t0 = time.time(); p2 = await fresh(ctx, when=when); ms = (time.time() - t0) * 1000
    check(ms < 4000, 'page opens quickly (%d ms including test setup)' % ms)
    check(not pg.errs and not p2.errs, 'no page errors %s' % (pg.errs + p2.errs))

async def t_offline(ctx):
    """Home screen install and offline use: the manifest, and /sahod/sw.js with its own scope and cache.
    The page registers sw.js only on the live https site, so this test registers it itself."""
    man = json.load(open(os.path.join(ROOT, 'sahod/manifest.webmanifest'), encoding='utf-8'))
    check(man.get('start_url') == '/sahod/' and man.get('scope') == '/sahod/' and man.get('display') == 'standalone'
          and man.get('short_name') == 'Sahod', 'manifest: start_url, scope, display and short_name')
    check(any(i.get('sizes') == '192x192' for i in man.get('icons', [])) and any(i.get('sizes') == '512x512' for i in man.get('icons', [])), 'manifest has 192 and 512 icons')
    for ic in man.get('icons', []):
        check(os.path.exists(os.path.join(ROOT, ic['src'].lstrip('/'))), 'manifest icon file exists: ' + ic['src'])
    sw = open(os.path.join(ROOT, 'sahod/sw.js'), encoding='utf-8').read()
    check("startsWith('sahod-')" in sw and "const C='sahod-v" in sw, 'sw.js deletes only its own old caches')
    check("register('/sahod/sw.js'" in open(os.path.join(ROOT, 'sahod/app.js'), encoding='utf-8').read(), 'app.js registers /sahod/sw.js')
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(BASE + '/sahod/')
    check(await pg.get_attribute('link[rel=manifest]', 'href') == '/sahod/manifest.webmanifest', 'page links its manifest')
    scope = await pg.evaluate("navigator.serviceWorker.register('/sahod/sw.js',{scope:'/sahod/'}).then(()=>navigator.serviceWorker.ready).then(r=>r.scope)")
    check(scope == BASE + '/sahod/', 'service worker scope is /sahod/ (%s)' % scope)
    await pg.wait_for_function('navigator.serviceWorker.controller!==null', timeout=10000)
    keys = await pg.evaluate('caches.keys()')
    cache = sw.split("const C='")[1].split("'")[0]  # the current version, read from sw.js
    check(keys == [cache], 'only its own cache: %s' % keys)
    saved = await pg.evaluate("n=>caches.open(n).then(c=>c.keys()).then(k=>k.map(r=>new URL(r.url).pathname))", cache)
    for f in ['/sahod/', '/sahod/app.js', '/sahod/lang.js', '/sahod/rates.js', '/sahod/manifest.webmanifest', '/sahod/sahod-icon-192.png']:
        check(f in saved, 'saved for offline: ' + f)
    await ctx.set_offline(True)
    try:
        r = await pg.goto(BASE + '/sahod/')
        check(r is not None and r.ok and r.from_service_worker, 'page opens offline from the service worker')
        await tab(pg, 'net')
        await pg.select_option('#nfreq', 'month')
        await pg.fill('#nbasic', '20000')
        t = await pg.inner_text('#nres')
        check('18,300' in t, 'take-home pay still works offline: ' + t[:80])
    finally:
        await ctx.set_offline(False)
    check(not errs, 'no page errors offline %s' % errs)
    await pg.close()

GROUPS = [('accuracy', t_accuracy), ('reliability', t_reliability), ('intelligence', t_intelligence), ('ui', t_ui), ('ux', t_ux), ('offline', t_offline)]

async def main():
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe) if exe else await p.chromium.launch()
        for name, fn in GROUPS:
            if ONLY and ONLY not in name:
                continue
            print('-', name); n0 = len(fails); t0 = time.time()
            ctx = await b.new_context(viewport={'width': 390, 'height': 800}, timezone_id='Asia/Manila', locale='en-PH')
            try:
                await fn(ctx)
            except Exception as e:
                check(False, '%s crashed: %s' % (name, e))
            await ctx.close()
            print('  %s (%.0fs)' % ('ok' if len(fails) == n0 else '%d failed' % (len(fails) - n0), time.time() - t0))
        await b.close()
    if warns: print('WARNINGS %d' % len(warns))
    print('FAILED %d' % len(fails) if fails else 'ALL PASSED')
    sys.exit(1 if fails else 0)

asyncio.run(main())
