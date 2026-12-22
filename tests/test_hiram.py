"""Browser tests for Hiram (/hiram/). Run: tests/run_hiram.sh [name]
Needs python3 with playwright, and Chrome or Playwright's Chromium. Optional: AXE=path/to/axe.min.js.

Expected numbers are worked out here in plain Python, independently of hiram/app.js, and
some are pinned to the official examples published by SSS and Pag-IBIG. The browser clock is
fixed to 2026-12-14 10:00 Manila so SSS advance interest is the same on every run."""
import asyncio, json, os, re, sys
from datetime import datetime, date, timezone, timedelta
from playwright.async_api import async_playwright

BASE = os.environ.get('BASE', 'http://127.0.0.1:8002')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AXE = os.environ.get('AXE', '')
ONLY = sys.argv[1] if len(sys.argv) > 1 else ''
MANILA = timezone(timedelta(hours=8))
NOW = datetime(2026, 12, 14, 10, 0, tzinfo=MANILA)
MONTH = 30.4167
fails = []

def check(cond, msg):
    if not cond:
        fails.append(msg); print('  FAIL', msg)

def near(a, b, tol=0.005):
    return a is not None and abs(a - b) <= tol

# ---------- reference math (independent of app.js) ----------
def amort(P, r, n): return P * r / (1 - (1 + r) ** -n) if r > 0 else P / n
def pv(r, flows): return sum(a / (1 + r) ** t for t, a in flows)
def irr(recv, flows):
    lo, hi = 0.0, 1.0
    while pv(hi, flows) > recv: hi *= 2
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if pv(m, flows) > recv else (lo, m)
    return (lo + hi) / 2
def peso(x): return '₱{:,.2f}'.format(x)
def num(s): return float(re.sub(r'[₱,\s]', '', s))

# SSS: days from the loan date to the end of next month (Hiram's estimate of advance interest)
SSS_DAYS = round((datetime(2027, 1, 31, tzinfo=MANILA) - NOW).total_seconds() / 86400)
def sss(P, rate, months=24, fee=0.01):
    adv = P * rate * SSS_DAYS / 365
    recv = P - P * fee - adv
    pay = amort(P, rate / 12, months)
    m = irr(recv, [(SSS_DAYS / MONTH + k + 1, pay) for k in range(months)])
    return dict(recv=recv, pay=pay, adv=adv, m=m, total=pay * months)
def pagibig(P, r, n, grace):
    pay = amort(P + P * r * grace, r, n)
    return dict(pay=pay, m=irr(P, [(k + grace + 1, pay) for k in range(n)]), total=pay * n)

async def fresh(ctx, hash_=''):
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('dialog', lambda d: (errs.append('native dialog: ' + d.message), asyncio.ensure_future(d.dismiss())))
    await pg.route('**/*', lambda r: r.abort() if ('cloudflareinsights' in r.request.url or 'fonts.g' in r.request.url) else r.continue_())
    await pg.clock.set_fixed_time(NOW)
    await pg.goto(BASE + '/hiram/')
    await pg.evaluate("localStorage.clear()")
    await pg.goto(BASE + '/hiram/' + hash_)
    await pg.reload()
    pg.errs = errs
    return pg

async def fill(pg, d):
    for k, v in d.items():
        await pg.fill('#' + k, v)

def line_value(text, label):
    """Value printed after a result label, e.g. 'Perang matatanggap\\n₱39,179.18'."""
    m = re.search(re.escape(label) + r'[^\n]*\n([^\n]+)', text)
    return m.group(1).strip() if m else ''

# ---------- tests ----------
async def t_math(ctx):
    pg = await fresh(ctx)
    r = await pg.evaluate("""()=>{const H=HIRAM;return {
      amort:H.amort(50000,0.01,12), amort0:H.amort(1200,0,12),
      irr1:H.irr(4750,5300,1), irr4:H.irr(9000,2900,4),
      irrT:H.irrT(20000,Array.from({length:24},(_,k)=>[k+3,H.amort(20000+20000*0.014583*2,0.014583,24)])),
      s2:H.sssCalc({avg:20000,cont:80,two:true,cond:false,cal:false}),
      s1:H.sssCalc({avg:13200,cont:50,two:true,cond:false,cal:false}),
      s0:H.sssCalc({avg:13200,cont:20,two:true,cond:false,cal:false}),
      sc:H.sssCalc({avg:30000,cont:40,two:false,cond:false,cal:true}),
      scond:H.sssCalc({avg:20000,cont:80,two:true,cond:true,cal:false}),
      mpl:H.piCalc({tav:60000,bal:5000,want:0,n:24,cal:false}),
      mplw:H.piCalc({tav:25000,bal:0,want:20000,n:24,cal:false}),
      mpl0:H.piCalc({tav:10000,bal:9500,want:0,n:24,cal:false}),
      pic:H.piCalc({tav:40000,bal:0,want:20000,n:36,cal:true})}}""")
    check(near(r['amort'], 4442.44, 0.005), 'amortization ₱50,000 at 1%%/month for 12 months = ₱4,442.44 (%s)' % r['amort'])
    check(near(r['amort0'], 100), 'zero-interest amortization')
    check(near(r['irr1'], 5300 / 4750 - 1, 1e-9), 'one-payment rate = 11.58%')
    check(near(r['irr4'], irr(9000, [(k + 1, 2900) for k in range(4)]), 1e-9), 'four-payment rate')
    check(near(r['irrT'], irr(20000, [(k + 3, amort(20000 + 20000 * 0.014583 * 2, 0.014583, 24)) for k in range(24)]), 1e-9), 'rate with a grace period')
    # SSS salary loan: MSC counted up to ₱20,000, two-month loan needs 72 contributions
    e = sss(40000, 0.08)
    s = r['s2']
    check(s['P'] == 40000 and s['mult'] == 2 and s['status'] == '', 'SSS two-month loan ₱40,000 (%s)' % s['P'])
    check(s['days'] == SSS_DAYS, 'SSS advance-interest days %s, expected %s' % (s['days'], SSS_DAYS))
    check(near(s['pay'], e['pay']) and near(s['recv'], e['recv']) and near(s['m'], e['m'], 1e-7), 'SSS two-month figures')
    check(near(s['pay'], 1809.09), 'SSS ₱40,000 at 8% for 24 months = ₱1,809.09 a month')
    check(r['s1']['P'] == 13500 and r['s1']['status'] == 'one', 'avg ₱13,200 rounds up to ₱13,500 MSC; 50 contributions gives a one-month loan')
    check(r['s0']['status'] == 'no', 'fewer than 36 contributions is not eligible')
    check(r['sc']['P'] == 20000 and near(r['sc']['pay'], 895.45), 'SSS Calamity Loan ₱20,000 = ₱895.45 a month (SSS example)')
    check(near(r['scond']['rate'], 0.10), 'condonation raises the rate to 10%')
    # Pag-IBIG MPL: 90% of TAV minus other loans, 2-month grace
    check(near(r['mpl']['max'], 49000) and near(r['mpl']['P'], 49000), 'MPL max = 90% of ₱60,000 − ₱5,000')
    e = pagibig(20000, 0.014583, 24, 2)
    check(near(r['mplw']['pay'], e['pay']) and near(r['mplw']['pay'], 1022.63), 'MPL ₱20,000 / 24 months = ₱1,022.63 (Hiram estimate)')
    check(abs(r['mplw']['pay'] - 1016.52) < 7, 'MPL within ₱7 of the Pag-IBIG example ₱1,016.52')
    check(r['mpl0']['P'] == 0, 'no MPL when other loans use up the 90%')
    check(abs(r['pic']['pay'] - 615.72) < 2, 'Pag-IBIG Calamity ₱20,000 / 3 years within ₱2 of the Pag-IBIG example ₱615.72 (%s)' % r['pic']['pay'])
    check(not pg.errs, 'no page errors %s' % pg.errs)

async def t_cost(ctx):
    pg = await fresh(ctx)
    # mode a: got ₱4,750, pay ₱5,300 once after 30 days, contract ₱5,000
    await pg.select_option('#freq', 'once')
    await fill(pg, {'recv': '₱4,750', 'pay': '5,300', 'amtA': '5000', 'days': '30'})
    t = await pg.inner_text('#res')
    m = 550 / 4750 * MONTH / 30
    check('%.1f%%' % (m * 100) in t, 'mode a true monthly rate %.1f%% shown: %s' % (m * 100, t[:120]))
    check(line_value(t, 'Gastos ng utang') == peso(550), 'mode a cost ₱550')
    check(line_value(t, 'Sa bawat ₱1,000') == peso(550 / 4750 * 1000), 'mode a cost per ₱1,000')
    check('Pasok sa limit ng SEC' in t, 'mode a 11.7%/month is within the SEC limit')
    await fill(pg, {'pay': '5800'})
    t = await pg.inner_text('#res')
    check('lampas sa limit ng SEC' in t and '12%' in t, 'mode a above 12% a month is flagged')
    # mode b: ₱5,000 at 10%/month flat-on-amount, ₱500 fee taken out, 1 monthly payment
    await pg.check('input[name=mode][value=b]')
    await pg.select_option('#freq', 'month'); await fill(pg, {'n': '1', 'amt': '5000', 'rate': '10', 'ded': '500', 'add': '0'})
    t = await pg.inner_text('#res')
    check(line_value(t, 'Perang natanggap mo') == peso(4500) and line_value(t, 'Kabuuang babayaran') == peso(5500), 'mode b cash ₱4,500, pay back ₱5,500')
    check('Ang interes mismo ay lampas sa 6%' in t, 'mode b flags interest above 6% a month')
    # mode c: ₱50,000 at 12%/year for 12 months
    await pg.check('input[name=mode][value=c]')
    await fill(pg, {'camt': '50000', 'crate': '12', 'cn': '12', 'cfee': '0'})
    t = await pg.inner_text('#res')
    check(peso(4442.44) in t, 'mode c monthly payment ₱4,442.44')
    check(line_value(t, 'Kabuuang interes') == peso(amort(50000, 0.01, 12) * 12 - 50000), 'mode c total interest')
    await pg.click('#res details.sched summary')
    rows = await pg.locator('#res table.t tbody tr').count()
    last = await pg.locator('#res table.t tbody tr:last-child td:last-child').inner_text()
    check(rows == 12 and last == '₱0.00', 'mode c schedule has 12 rows ending at ₱0.00')
    # bad input shows a hint, not a crash
    await fill(pg, {'camt': 'abc'})
    check('Ilagay ang halaga' in await pg.inner_text('#res'), 'bad input shows a hint')
    # amounts are read strictly, the same way as Sahod: 20k = 20,000, "12%" works, typos show the hint
    await fill(pg, {'camt': '50k', 'crate': '12%'})
    check(peso(4442.44) in await pg.inner_text('#res'), '"50k" reads as ₱50,000 and "12%" as 12')
    for bad in ['5000abc', '-50000', '1.2.3', '50,000k5']:
        await fill(pg, {'camt': bad})
        check('Ilagay ang halaga' in await pg.inner_text('#res'), 'typo %r shows the hint, not a wrong amount' % bad)
    check(not pg.errs, 'no page errors %s' % pg.errs)

async def t_gov(ctx):
    pg = await fresh(ctx, '#sss')
    await fill(pg, {'smsc': '20000', 'scont': '80'})
    t = await pg.inner_text('#gres')
    e = sss(40000, 0.08)
    check(peso(e['pay']) in t and line_value(t, 'Perang matatanggap') == peso(e['recv']), 'SSS salary loan payment and cash on the page')
    check(line_value(t, 'Advance na interes').endswith(peso(e['adv'])), 'SSS advance interest on the page')
    await fill(pg, {'scont': '50'})
    t = await pg.inner_text('#gres')
    check('One-month loan lang muna' in t and peso(20000) in t, 'SSS falls back to a one-month loan')
    await fill(pg, {'scont': '10'})
    check('Hindi pa kwalipikado' in await pg.inner_text('#gres'), 'SSS not eligible below 36 contributions')
    await pg.check('input[name=gov][value=sssc]')
    await fill(pg, {'scont': '40'})
    t = await pg.inner_text('#gres')
    check(peso(895.45) in t and 'state of calamity' in t, 'SSS Calamity Loan page result')
    await pg.check('input[name=gov][value=pi]')
    await fill(pg, {'ptav': '25000', 'pbal': '0', 'pwant': '20000'})
    await pg.select_option('#pterm', '24')
    t = await pg.inner_text('#gres')
    check(peso(1022.63) in t and 'ika-3' in t, 'MPL page result, first payment in month 3')
    await pg.check('input[name=gov][value=pic]')
    await pg.select_option('#pterm', '24')
    t = await pg.inner_text('#gres')
    check(abs(num(re.search(r'₱[\d,]+\.\d\d', t).group(0)) - 897.23) < 2, 'Pag-IBIG Calamity 2 years within ₱2 of the Pag-IBIG example ₱897.23')
    check('90 araw' in t, 'Pag-IBIG Calamity filing window shown')
    checked = await pg.evaluate("HIRAM_RATES.checked")
    check(await pg.inner_text('#ratesChecked') == checked, 'rates checked date is shown')
    check(not pg.errs, 'no page errors %s' % pg.errs)

COMPARE = {'xneed': '15000', 'xmsc': '13000', 'xcont': '60', 'xtav': '18000', 'xpmo': '30', 'xname': 'App A', 'xrecv': '9000', 'xpay': '2900', 'xn': '4'}

async def t_compare(ctx):
    pg = await fresh(ctx, '#compare')
    check(await pg.get_attribute('#tab-cmp', 'aria-selected') == 'true', '#compare opens the Compare tab')
    check('halagang kailangan' in await pg.inner_text('#xres'), 'compare asks for the amount first')
    await fill(pg, COMPARE)
    await pg.check('#xcal')
    names = [re.sub(r'^\d+\. |\s*Pinakamura$', '', h) for h in await pg.locator('#xres ol.rank h3').all_inner_texts()]
    want = ['Pag-IBIG Calamity Loan', 'SSS Calamity Loan', 'SSS Salary Loan', 'Pag-IBIG Multi-Purpose Loan', 'App A']
    check(names == want, 'compare ranking %s' % names)
    # expected rates, independently
    pic = pagibig(15000, 0.0595 / 12, 24, 3)
    s1 = sss(13000, 0.08)
    sc = sss(13000, 0.07)
    mpl = pagibig(15000, 0.014583, 24, 2)
    app = irr(9000, [(k + 1, 2900) for k in range(4)])
    rates = sorted([pic['m'], sc['m'], s1['m'], mpl['m'], app])
    shown = [float(x) / 100 for x in re.findall(r'^\s*(?:mga|about) ([\d.]+)% (?:kada buwan|a month)', await pg.inner_text('#xres ol.rank'), re.M)]
    check(len(shown) == 5 and all(abs(a - b) <= (0.0005 if b >= 0.1 else 0.00005) + 1e-9 for a, b in zip(shown, rates)), 'compare monthly rates %s vs %s' % (shown, [round(x * 100, 2) for x in rates]))
    t = await pg.inner_text('#xres')
    check('Pinakamura para sa iyo' in t and 'Pag-IBIG Calamity Loan' in t.split('\n')[2], 'cheapest named at the top')
    check('Kulang ng ' + peso(15000 - s1['recv']) in t, 'SSS salary loan shortfall shown')
    check('Kulang ng ' + peso(6000) in t, 'offer shortfall shown')
    check(await pg.locator('#xres .bars .bar').count() == 6, 'a bar for each loan plus the SEC limit')
    check('One-month loan' in t and 'Two-month loan kapag may 72' in t, 'two-month loan note at 60 contributions')
    # SSS chooses the one-month loan when it covers the need
    await fill(pg, {'xneed': '10000', 'xcont': '100'})
    check('One-month loan' in await pg.inner_text('#xres'), 'one-month loan chosen when it covers the need')
    await fill(pg, {'xneed': '20000'})
    check('Two-month loan' in await pg.inner_text('#xres'), 'two-month loan chosen when the need is bigger')
    # not eligible and over the SEC cap
    await pg.uncheck('#xcal')
    await fill(pg, {'xneed': '5000', 'xcont': '20', 'xpmo': '6', 'xrecv': '4500', 'xpay': '5600'})
    await pg.select_option('#xfreq', 'once'); await fill(pg, {'xdays': '14'})
    t = await pg.inner_text('#xres')
    check('Hindi pa puwede' in t and 'SSS Salary Loan: Kailangan ng 36' in t and 'Pag-IBIG Multi-Purpose Loan: Kailangan ng 12' in t, 'not-eligible reasons')
    check('lampas sa limit ng SEC na 12%' in t, 'offer above the SEC cap is flagged')
    check('Ang puwede mong hiraman' in t and 'Pinakamura' not in t, 'single option is not called cheapest')
    check('₱120 sa bawat ₱1,000' in t, 'SEC cap note for small loans')
    # hostile text in the offer name is shown as text
    await fill(pg, {'xname': '<img src=x onerror=alert(1)>'})
    check(await pg.locator('#xres img').count() == 0 and '<img src=x' in await pg.inner_text('#xres'), 'offer name is not run as HTML')
    # English
    await pg.click('.lgb[data-l=en]')
    t = await pg.inner_text('#xres')
    check('Where you can borrow' in t and 'Not available yet' in t, 'compare in English')
    check(not pg.errs, 'no page errors %s' % pg.errs)

async def t_plan(ctx):
    pg = await fresh(ctx, '#plano')
    ins = pg.locator('#debts fieldset').nth(0).locator('input')
    await ins.nth(0).fill('App A'); await ins.nth(1).fill('10000'); await ins.nth(2).fill('1000'); await ins.nth(3).fill('0')
    t = await pg.inner_text('#pres')
    check('10 buwan' in t, 'payoff ₱10,000 at ₱1,000 a month takes 10 months')
    await pg.fill('#extra', '1000')
    t = await pg.inner_text('#pres')
    check('5 buwan' in t and line_value(t, 'Kabuuang ibabayad') == peso(10000), 'extra ₱1,000 finishes in 5 months')
    # interest that outgrows the payment
    await ins.nth(3).fill('15'); await pg.fill('#extra', '0')
    check('Hindi sapat ang hulog' in await pg.inner_text('#pres'), 'payment below the interest is flagged')
    # avalanche vs snowball order
    await ins.nth(3).fill('2')
    ins2 = pg.locator('#debts fieldset').nth(1).locator('input')
    await ins2.nth(0).fill('App B'); await ins2.nth(1).fill('3000'); await ins2.nth(2).fill('500'); await ins2.nth(3).fill('10')
    await pg.fill('#extra', '500')
    order = await pg.locator('#pres ol.order b').all_inner_texts()
    check(order == ['App B', 'App A'], 'most expensive first pays App B first %s' % order)
    # persists in this browser only
    await pg.click('#addrow')
    check(await pg.locator('#debts fieldset').count() == 3, 'add a loan row')
    await pg.wait_for_timeout(200); await pg.reload()
    check(await pg.locator('#debts fieldset').count() == 3 and await pg.input_value('#extra') == '500', 'payoff list is kept after reload')
    saved = await pg.evaluate("localStorage.getItem('hiram-plan')")
    check(saved and 'App B' in saved, 'saved under hiram-plan')
    check(not pg.errs, 'no page errors %s' % pg.errs)

async def t_links(ctx):
    for h, tab, gov in [('#sss', 'tab-gov', 'sss'), ('#pagibig', 'tab-gov', 'pi'), ('#calamity', 'tab-gov', 'sssc'), ('#ihambing', 'tab-cmp', None), ('#compare', 'tab-cmp', None), ('#plano', 'tab-plan', None), ('', 'tab-cost', None)]:
        pg = await fresh(ctx, h)
        check(await pg.get_attribute('#' + tab, 'aria-selected') == 'true', '%s opens %s' % (h or 'no hash', tab))
        if gov:
            check(await pg.is_checked('input[name=gov][value=%s]' % gov), '%s selects %s' % (h, gov))
        await pg.close()
    pg = await fresh(ctx)
    await pg.click('.lgb[data-l=en]')
    check(await pg.evaluate("document.documentElement.lang") == 'en' and await pg.evaluate("localStorage.getItem('asenso-lang')") == 'en', 'English toggle is saved')
    await pg.reload()
    check(await pg.evaluate("document.documentElement.dataset.l") == 'en' and await pg.is_visible('.hero p[data-ab=en]') and not await pg.is_visible('.hero p[data-ab=tl]'), 'English stays after reload')
    await pg.keyboard.press('Tab')
    await pg.focus('#tab-cost'); await pg.keyboard.press('ArrowRight')
    check(await pg.get_attribute('#tab-gov', 'aria-selected') == 'true', 'arrow keys move between tabs')

FILLS = {'tab-cost': {'recv': '4750', 'pay': '5300'}, 'tab-gov': {'smsc': '20000', 'scont': '80'}, 'tab-cmp': COMPARE, 'tab-plan': {}}

async def t_layout(ctx):
    for scheme in ['light', 'dark']:
        for lang in ['tl', 'en']:
            pg = await ctx.new_page()
            await pg.emulate_media(color_scheme=scheme)
            await pg.route('**/*', lambda r: r.abort() if ('cloudflareinsights' in r.request.url or 'fonts.g' in r.request.url) else r.continue_())
            await pg.set_viewport_size({'width': 320, 'height': 700})
            await pg.clock.set_fixed_time(NOW)
            await pg.goto(BASE + '/hiram/')
            await pg.evaluate("l=>localStorage.setItem('asenso-lang',l)", lang)
            await pg.reload()
            for tab, f in FILLS.items():
                await pg.click('#' + tab)
                await fill(pg, f)
                for d in await pg.locator('details.sched').all():
                    await d.evaluate("d=>d.open=true")
                w = await pg.evaluate("document.documentElement.scrollWidth")
                check(w <= 320, 'no sideways scroll at 320px, %s %s %s (%s)' % (scheme, lang, tab, w))
                if AXE:
                    if not await pg.evaluate("!!window.axe"):
                        src = open(AXE).read()
                        await pg.route('**/__axe.js', lambda r: r.fulfill(body=src, content_type='application/javascript'))
                        await pg.add_script_tag(url=BASE + '/__axe.js')
                    res = await pg.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa']}).then(r=>r.violations.map(v=>v.id+': '+v.nodes.length))")
                    check(not res, 'axe WCAG A/AA, %s %s %s: %s' % (scheme, lang, tab, res))
            await pg.close()

async def t_offline(ctx):
    """Home screen install and offline use: the manifest, and /hiram/sw.js with its own scope and cache.
    The page registers sw.js only on the live https site, so this test registers it itself."""
    man = json.load(open(os.path.join(ROOT, 'hiram/manifest.webmanifest'), encoding='utf-8'))
    check(man.get('start_url') == '/hiram/' and man.get('scope') == '/hiram/' and man.get('display') == 'standalone'
          and man.get('short_name') == 'Hiram', 'manifest: start_url, scope, display and short_name')
    check(any(i.get('sizes') == '192x192' for i in man.get('icons', [])) and any(i.get('sizes') == '512x512' for i in man.get('icons', [])), 'manifest has 192 and 512 icons')
    for ic in man.get('icons', []):
        check(os.path.exists(os.path.join(ROOT, ic['src'].lstrip('/'))), 'manifest icon file exists: ' + ic['src'])
    sw = open(os.path.join(ROOT, 'hiram/sw.js'), encoding='utf-8').read()
    check("startsWith('hiram-')" in sw and "const C='hiram-v" in sw, 'sw.js deletes only its own old caches')
    check("register('/hiram/sw.js'" in open(os.path.join(ROOT, 'hiram/app.js'), encoding='utf-8').read(), 'app.js registers /hiram/sw.js')
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(BASE + '/hiram/')
    check(await pg.get_attribute('link[rel=manifest]', 'href') == '/hiram/manifest.webmanifest', 'page links its manifest')
    scope = await pg.evaluate("navigator.serviceWorker.register('/hiram/sw.js',{scope:'/hiram/'}).then(()=>navigator.serviceWorker.ready).then(r=>r.scope)")
    check(scope == BASE + '/hiram/', 'service worker scope is /hiram/ (%s)' % scope)
    await pg.wait_for_function('navigator.serviceWorker.controller!==null', timeout=10000)
    keys = await pg.evaluate('caches.keys()')
    cache = sw.split("const C='")[1].split("'")[0]  # the current version, read from sw.js
    check(keys == [cache], 'only its own cache: %s' % keys)
    saved = await pg.evaluate("n=>caches.open(n).then(c=>c.keys()).then(k=>k.map(r=>new URL(r.url).pathname))", cache)
    for f in ['/hiram/', '/hiram/app.js', '/hiram/lang.js', '/hiram/rates.js', '/hiram/manifest.webmanifest', '/hiram/hiram-icon-192.png']:
        check(f in saved, 'saved for offline: ' + f)
    await ctx.set_offline(True)
    try:
        r = await pg.goto(BASE + '/hiram/')
        check(r is not None and r.ok and r.from_service_worker, 'page opens offline from the service worker')
        check(await pg.evaluate("typeof window.HIRAM==='object'&&typeof window.HIRAM.amort==='function'"), 'calculator code loads offline')
        await pg.select_option('#freq', 'once')
        await fill(pg, {'recv': '₱4,750', 'pay': '5,300', 'amtA': '5000', 'days': '30'})
        check('550' in await pg.inner_text('#res'), 'loan cost still works offline')
    finally:
        await ctx.set_offline(False)
    check(not errs, 'no page errors offline %s' % errs)
    await pg.close()

async def main():
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe) if exe else await p.chromium.launch()
        for name, fn in [('math', t_math), ('cost', t_cost), ('gov', t_gov), ('compare', t_compare), ('plan', t_plan), ('links', t_links), ('layout', t_layout), ('offline', t_offline)]:
            if ONLY and ONLY not in name:
                continue
            print('-', name)
            ctx = await b.new_context(viewport={'width': 390, 'height': 800}, timezone_id='Asia/Manila', locale='en-PH')
            try:
                await fn(ctx)
            except Exception as e:
                check(False, '%s crashed: %s' % (name, e))
            await ctx.close()
        await b.close()
    print('FAILED %d' % len(fails) if fails else 'ALL PASSED')
    sys.exit(1 if fails else 0)

asyncio.run(main())
