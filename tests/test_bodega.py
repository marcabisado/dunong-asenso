"""Browser tests for Bodega (/bodega/), the inventory app for companies and churches. Run: tests/run_bodega.sh [group]
Groups: stock, flows, count, places, buy, money, backup, reliability, ui, ux (or part of a name).
Needs python3 with playwright, and Chrome or Playwright's Chromium. Optional: AXE=path/to/axe.min.js, SHOTS=folder.

Expected stock is worked out here in plain Python (a dict of item, location -> quantity), independently of bodega/app.js."""
import asyncio, json, os, random, re, sys, time
from datetime import datetime, timedelta, timezone
from playwright.async_api import async_playwright

BASE = os.environ.get('BASE', 'http://127.0.0.1:8005')
AXE = os.environ.get('AXE', '')
SHOTS = os.environ.get('SHOTS', '')
ONLY = sys.argv[1] if len(sys.argv) > 1 else ''
TABS = ['buod', 'items', 'galaw', 'bilang', 'bili', 'pera', 'lugar', 'iba']
MANILA = timezone(timedelta(hours=8))
def day(n=0): return (datetime.now(MANILA) + timedelta(days=n)).strftime('%Y-%m-%d')
BAD = re.compile(r'NaN|undefined|Infinity|\[object|\bnull\b')
HOSTILE = ['<img src=x onerror=window.__x=1>', '"><script>window.__x=1</script>', "';window.__x=1;//", '=HYPERLINK("http://x","y")', '{{7*7}} ${7*7} 😀 ñ']
fails, warns = [], []

def check(cond, msg):
    if not cond:
        fails.append(msg); print('  FAIL', msg)
def warn(msg):
    warns.append(msg); print('  WARN', msg)

async def page(ctx, lang='tl', start=True, path='/bodega/'):
    pg = await ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    pg.on('console', lambda m: pg.errs.append(m.text) if m.type == 'error' else None)
    await pg.route(re.compile(r'^https?://(?!127\.0\.0\.1)'), lambda r: r.fulfill(status=200, content_type='application/javascript', body=''))
    await pg.add_init_script("try{if(!localStorage.getItem('asenso-lang'))localStorage.setItem('asenso-lang','%s')}catch(e){}" % lang)
    await pg.goto(BASE + path); await pg.wait_for_selector('html[data-ready]')
    if start:
        await pg.click('[data-act=start]'); await pg.wait_for_selector('#iform')
    return pg
async def toast(pg): return await pg.inner_text('#toast')
async def go(pg, h):
    await pg.evaluate("h => { location.hash = h }", h); await pg.wait_for_timeout(60)
async def add_item(pg, name, unit='pc', cat='', cost='', opening=None, mins=None):
    await go(pg, 'items/new'); await pg.wait_for_selector('#iform')
    await pg.fill('#i-name', name); await pg.fill('#i-unit', unit); await pg.fill('#i-cat', cat); await pg.fill('#i-cost', str(cost))
    for i, v in enumerate(opening or []): await pg.locator('[data-open]').nth(i).fill(str(v))
    for i, v in enumerate(mins or []): await pg.locator('[data-min]').nth(i).fill(str(v))
    await pg.click('#iform button.primary'); await pg.wait_for_timeout(60)
async def add_loc(pg, name):
    await go(pg, 'lugar'); await pg.fill('#ln-name', name); await pg.click('#lnew button.primary'); await pg.wait_for_timeout(40)
async def move(pg, t, item=None, qty=1, loc=None, to=None, who=None, due=None, dirn=None, rsn=None, note=None, twice=False):
    await go(pg, 'galaw'); await pg.click('[data-type=%s]' % t)
    if item is not None: await pg.fill('#g-item', item)
    if loc is not None: await pg.select_option('#g-loc', label=loc)
    if to is not None: await pg.select_option('#g-to', label=to)
    if dirn is not None: await pg.select_option('#g-dir', str(dirn))
    if rsn is not None: await pg.select_option('#g-rsn', rsn)
    await pg.fill('#g-qty', str(qty))
    if who is not None: await pg.fill('#g-who', who)
    if due is not None: await pg.fill('#g-due', due)
    if note is not None: await pg.fill('#g-note', note)
    await pg.click('#g-save'); await pg.wait_for_timeout(40)
    if twice: await pg.click('#g-save'); await pg.wait_for_timeout(40)
async def qty(pg, item, loc):
    return await pg.evaluate("([i,l]) => { const S = BODEGA.state, it = S.items.find(x => x.name === i), lo = S.locs.find(x => x.name === l); return BODEGA.qty(it.id, lo.id) }", [item, loc])
async def state(pg): return await pg.evaluate("JSON.parse(BODEGA.bkJson())")
def same(a, b):
    k = lambda m: m['id']
    return sorted(a['moves'], key=k) == sorted(b['moves'], key=k) and sorted(a['ents'], key=k) == sorted(b['ents'], key=k) and all(a[x] == b[x] for x in ['items', 'locs', 'sups', 'pos', 'bills'])
async def body_ok(pg, where):
    t = await pg.inner_text('body'); m = BAD.search(t); check(not m, '%s: page shows "%s"' % (where, m.group(0) if m else ''))

# ---------- stock: the numbers ----------
async def t_stock(ctx):
    pg = await page(ctx)
    await add_loc(pg, 'Site A'); await add_loc(pg, 'Annex')
    locs = ['Main bodega', 'Site A', 'Annex']; items = ['Semento', 'Pako', 'Upuan']
    for n in items: await add_item(pg, n, 'pc')
    exp = {(i, l): 0.0 for i in items for l in locs}
    rnd = random.Random(7)
    for step in range(60):
        i = rnd.choice(items); l = rnd.choice(locs); q = rnd.choice([1, 2, 5, 0.5, 0.125, 12, 3.333])
        t = rnd.choice(['in', 'in', 'out', 'xfer', 'adj', 'lend'])
        if t == 'in': await move(pg, 'in', i, q, l); exp[(i, l)] += q
        elif t == 'out': neg = exp[(i, l)] - q < -1e-9; await move(pg, 'out', i, q, l, who='Project X', twice=neg); exp[(i, l)] -= q
        elif t == 'lend': neg = exp[(i, l)] - q < -1e-9; await move(pg, 'lend', i, q, l, who='Juan', twice=neg); exp[(i, l)] -= q
        elif t == 'adj': d = rnd.choice([1, -1]); neg = d < 0 and exp[(i, l)] - q < -1e-9; await move(pg, 'adj', i, q, l, dirn=d, rsn='sira', twice=neg); exp[(i, l)] += d * q
        else:
            to = rnd.choice([x for x in locs if x != l]); neg = exp[(i, l)] - q < -1e-9
            await move(pg, 'xfer', i, q, l, to=to, twice=neg); exp[(i, l)] -= q; exp[(i, to)] += q
    for (i, l), v in exp.items():
        got = await qty(pg, i, l); check(abs(got - round(v, 3)) < 1e-9, 'stock of %s at %s is %s, expected %s' % (i, l, got, round(v, 3)))
    # stock is the sum of the movement history, nothing else
    st = await state(pg); sums = {}
    for m in st['moves']: sums[(m['item'], m['loc'])] = round(sums.get((m['item'], m['loc']), 0) + m['q'], 3)
    for it in st['items']:
        for lo in st['locs']:
            got = await pg.evaluate("([i,l]) => BODEGA.qty(i,l)", [it['id'], lo['id']]); check(abs(got - sums.get((it['id'], lo['id']), 0)) < 1e-9, 'stock equals the sum of movements for %s at %s' % (it['name'], lo['name']))
    ids = [m['id'] for m in st['moves']]; check(len(ids) == len(set(ids)), 'every movement has its own id')
    # a transfer never changes the total
    before = await pg.evaluate("BODEGA.total(BODEGA.state.items[0].id)"); await move(pg, 'in', 'Semento', 50, 'Main bodega'); await move(pg, 'xfer', 'Semento', 20, 'Main bodega', to='Site A')
    after = await pg.evaluate("BODEGA.total(BODEGA.state.items[0].id)"); check(abs(after - before - 50) < 1e-9, 'a transfer keeps the total (%s -> %s)' % (before, after))
    # pure helpers
    r = await pg.evaluate("[BODEGA.level(0,0), BODEGA.level(0,5), BODEGA.level(5,5), BODEGA.level(6,5), BODEGA.level(-1,0), BODEGA.parseQty('1,250.5'), BODEGA.parseQty(''), BODEGA.parseQty('abc'), BODEGA.parseQty('-3'), BODEGA.parseQty('1e99'), BODEGA.q3(0.1+0.2)]")
    check(r == ['', 'out', 'low', '', 'out', 1250.5, None, None, None, None, 0.3], 'level and number helpers: %s' % r)
    await body_ok(pg, 'stock'); check(not pg.errs, 'no page errors %s' % pg.errs[:3]); await pg.close()

# ---------- flows: what a person does ----------
async def t_flows(ctx):
    pg = await page(ctx)
    await add_loc(pg, 'Site A')
    await add_item(pg, 'Semento 40kg', 'sako', 'Materyales', 265, opening=[60, 0], mins=[20, 10])
    check(await qty(pg, 'Semento 40kg', 'Main bodega') == 60, 'opening stock is recorded as a stock-in')
    check('#items/' in pg.url, 'saving an item opens its page')
    # alerts: Site A has 0 with min 10 -> out; Main 60 > 20 -> fine
    await go(pg, 'buod'); al = await pg.inner_text('#alist'); check('Site A' in al and 'Ubos' in al and 'Main bodega' not in al, 'out-of-stock alert at Site A only: %s' % al[:120])
    await move(pg, 'xfer', 'Semento 40kg', 30, 'Main bodega', to='Site A')
    check(await qty(pg, 'Semento 40kg', 'Main bodega') == 30 and await qty(pg, 'Semento 40kg', 'Site A') == 30, 'transfer moved 30')
    await move(pg, 'out', 'Semento 40kg', 12, 'Main bodega', who='Project: Bakod')
    await go(pg, 'buod'); al = await pg.inner_text('#alist'); check('Main bodega' in al and 'Kulang na' in al, 'low alert at Main after issue (18 <= 20): %s' % al[:120])
    # not enough stock: warns first, goes on at the second tap
    await move(pg, 'out', 'Semento 40kg', 25, 'Main bodega', who='Project: Bakod')
    check(await qty(pg, 'Semento 40kg', 'Main bodega') == 18, 'issue above stock is held at the first tap')
    check('negatibo' in await pg.inner_text('#g-hint'), 'a warning explains negative stock')
    await pg.click('#g-save'); check(await qty(pg, 'Semento 40kg', 'Main bodega') == -7, 'second tap lets the work go on (stock -7)')
    await go(pg, 'buod'); check('-7' in await pg.inner_text('#alist'), 'negative stock shows under alerts')
    # typing a new quantity cancels the armed warning
    await move(pg, 'out', 'Semento 40kg', 500, 'Site A', who='X'); await pg.fill('#g-qty', '1'); await pg.click('#g-save')
    check(await qty(pg, 'Semento 40kg', 'Site A') == 29, 'changing the quantity after the warning saves the new quantity only')
    # wrong input
    await move(pg, 'in', 'Semento 40kg', 'abc', 'Main bodega'); check(await qty(pg, 'Semento 40kg', 'Main bodega') == -7, 'letters are not a quantity')
    await move(pg, 'in', 'Semento 40kg', 0, 'Main bodega'); check(await qty(pg, 'Semento 40kg', 'Main bodega') == -7, 'zero is not a movement')
    await move(pg, 'in', 'Wala nito', 5, 'Main bodega'); check('listahan' in await toast(pg), 'an unknown item is refused')
    # lend and return
    await add_item(pg, 'Monobloc', 'pc', 'Gamit', '', opening=[100, 0])
    await move(pg, 'lend', 'Monobloc', 40, 'Main bodega'); check(await qty(pg, 'Monobloc', 'Main bodega') == 100, 'lending needs the borrower name')
    await move(pg, 'lend', 'Monobloc', 40, 'Main bodega', who='Brgy. San Roque', due='2099-01-05')
    check(await qty(pg, 'Monobloc', 'Main bodega') == 60, 'lent items leave the stock')
    loans = await pg.evaluate("BODEGA.openLoans()"); check(len(loans) == 1 and loans[0]['left'] == 40 and loans[0]['due'] == '2099-01-05', 'open loan of 40')
    await go(pg, 'buod'); check('Brgy. San Roque' in await pg.inner_text('#loans'), 'the loan shows on the summary')
    await pg.click('#loans a'); await pg.wait_for_selector('#g-loan'); check(await pg.input_value('#g-qty') == '40', 'return form starts with what is still out')
    await pg.fill('#g-qty', '41'); await pg.click('#g-save'); check(await qty(pg, 'Monobloc', 'Main bodega') == 60, 'cannot return more than what is out')
    await pg.fill('#g-qty', '25'); await pg.select_option('#g-loc', label='Site A'); await pg.click('#g-save')
    check(await qty(pg, 'Monobloc', 'Site A') == 25, 'returned items can come back to another location')
    loans = await pg.evaluate("BODEGA.openLoans()"); check(loans[0]['left'] == 15, 'partial return leaves 15 out')
    await move(pg, 'ret', qty=15); check(await pg.evaluate("BODEGA.openLoans().length") == 0, 'full return closes the loan')
    check(await pg.locator('#g-loan').count() == 0, 'no return form when nothing is lent')
    # reverse: a new entry, never an edit
    n0 = len((await state(pg))['moves'])
    await move(pg, 'in', 'Monobloc', 7, 'Main bodega'); await go(pg, 'galaw')
    b = pg.locator('#hist [data-act=rev]').first; await b.click(); check(await qty(pg, 'Monobloc', 'Main bodega') == 82, 'reverse asks twice')
    await pg.locator('#hist [data-act=rev]').first.click(); check(await qty(pg, 'Monobloc', 'Main bodega') == 75, 'reverse undoes the stock-in')
    st = await state(pg); check(len(st['moves']) == n0 + 2, 'reverse adds an entry and keeps the original');
    rv = [m for m in st['moves'] if m['t'] == 'rev']; check(len(rv) == 1 and rv[0]['q'] == -7 and rv[0].get('rev'), 'the reversing entry points at the original')
    h = await pg.inner_text('#hist'); check('binaligtad na' in h, 'the original is marked as reversed')
    # reversing a transfer undoes both sides; a reversed row cannot be reversed again
    await move(pg, 'xfer', 'Monobloc', 10, 'Main bodega', to='Site A'); await go(pg, 'galaw')
    await pg.locator('#hist [data-act=rev]').first.click(); await pg.locator('#hist [data-act=rev]').first.click()
    check(await qty(pg, 'Monobloc', 'Main bodega') == 75 and await qty(pg, 'Monobloc', 'Site A') == 25, 'reversing a transfer restores both locations')
    ok = await pg.evaluate("(() => { const S = BODEGA.state; const dead = new Set(S.moves.filter(m => m.rev).map(m => m.rev)); return [...document.querySelectorAll('#hist [data-act=rev]')].every(b => !dead.has(b.dataset.id) && !S.moves.find(m => m.id === b.dataset.id).rev) })()")
    check(ok, 'no reverse button on reversed or reversing rows')
    # reversing a return puts the items back on loan
    await move(pg, 'lend', 'Monobloc', 5, 'Main bodega', who='Kuya Jun'); await move(pg, 'ret', qty=5); await go(pg, 'galaw')
    await pg.locator('#hist [data-act=rev]').first.click(); await pg.locator('#hist [data-act=rev]').first.click()
    loans = await pg.evaluate("BODEGA.openLoans()"); check(len(loans) == 1 and loans[0]['left'] == 5 and await qty(pg, 'Monobloc', 'Main bodega') == 70, 'a reversed return is on loan again')
    # adjust with a reason
    await move(pg, 'adj', 'Monobloc', 2, 'Main bodega', dirn=-1, rsn='sira'); check(await qty(pg, 'Monobloc', 'Main bodega') == 68, 'adjustment takes 2 away')
    st = await state(pg); check(st['moves'][-1].get('rsn') == 'sira', 'the reason is kept')
    # item page: stock per location, edit, duplicate name, archive
    it = [x for x in st['items'] if x['name'] == 'Monobloc'][0]
    await go(pg, 'items/' + it['id']); t = await pg.inner_text('#v-items'); check('Main bodega' in t and 'Site A' in t and 'Stock card' in t, 'item page shows each location and the stock card')
    await pg.click('[data-act=edit]'); await pg.fill('#i-name', 'Semento 40kg'); await pg.click('#iform button.primary'); check('ganyan' in await toast(pg), 'two items cannot share a name')
    await pg.fill('#i-name', 'Monobloc na upuan'); await pg.locator('[data-min]').first.fill('70'); await pg.click('#iform button.primary')
    await go(pg, 'buod'); check('Monobloc na upuan' in await pg.inner_text('#alist'), 'a new min level raises an alert right away')
    await go(pg, 'items/' + it['id']); await pg.click('[data-act=arch]'); check('May stock' in await toast(pg), 'an item with stock cannot be archived')
    # filters
    await go(pg, 'items'); await pg.fill('#f-q', 'mono'); check(await pg.locator('#ilist a.item').count() == 1, 'search finds one item')
    await pg.fill('#f-q', ''); await pg.check('#f-low'); t = await pg.inner_text('#ilist'); check('Semento' in t and 'Monobloc' in t, 'low-only filter lists both low items')
    await pg.select_option('#f-loc', label='Site A'); t = await pg.inner_text('#ilist'); check('Semento' not in t, 'at Site A cement (29 > 10) is not low: %s' % t[:80])
    await body_ok(pg, 'flows'); check(not pg.errs, 'no page errors %s' % pg.errs[:3]); await pg.close()

# ---------- count ----------
async def t_count(ctx):
    pg = await page(ctx)
    await add_loc(pg, 'Site A')
    for n, o in [('Pako', 12), ('Tabla', 40), ('Pintura', 6)]: await add_item(pg, n, 'pc', 'Materyales' if n != 'Pintura' else 'Pintura', '', opening=[o, 3])
    await go(pg, 'bilang'); await pg.select_option('#c-loc', label='Main bodega'); await pg.click('#cstart button.primary'); await pg.wait_for_selector('#cform')
    rows = pg.locator('[data-cnt]'); check(await rows.count() == 3, 'count lists every item')
    await rows.nth(0).fill('10'); await rows.nth(2).fill('40')      # sorted: Pako, Pintura, Tabla -> Pako 10 (was 12), Tabla 40 (same), Pintura blank
    check('2 sa 3' in await pg.inner_text('#c-n'), 'counter shows 2 of 3')
    await pg.reload(); await pg.wait_for_selector('html[data-ready]'); await go(pg, 'bilang'); await pg.wait_for_selector('#cform')
    check(await pg.locator('[data-cnt]').nth(0).input_value() == '10', 'a count in progress survives closing the app')
    await pg.locator('[data-cnt]').nth(1).fill('x'); await pg.click('#cform button.primary'); check(await qty(pg, 'Pako', 'Main bodega') == 12, 'a bad number stops the whole count')
    await pg.locator('[data-cnt]').nth(1).fill(''); await pg.click('#cform button.primary')
    check(await qty(pg, 'Pako', 'Main bodega') == 10 and await qty(pg, 'Tabla', 'Main bodega') == 40 and await qty(pg, 'Pintura', 'Main bodega') == 6, 'count sets Pako to 10 and leaves blanks alone')
    check(await qty(pg, 'Pako', 'Site A') == 3, 'a count touches only its own location')
    st = await state(pg); cs = [m for m in st['moves'] if m['t'] == 'count']; check(len(cs) == 2 and sorted(m['q'] for m in cs) == [-2, 0] and all('cnt' in m for m in cs), 'count entries keep the counted number, even with no difference')
    check('1 ang may pagkakaiba' in await toast(pg), 'the result says how many differed')
    # by category, and discard
    await go(pg, 'bilang'); await pg.select_option('#c-loc', label='Site A'); await pg.select_option('#c-cat', 'Pintura'); await pg.click('#cstart button.primary')
    check(await pg.locator('[data-cnt]').count() == 1, 'a category count lists only that category')
    await pg.locator('[data-cnt]').first.fill('99'); await pg.click('[data-act=cdrop]'); await pg.click('[data-act=cdrop]')
    check(await qty(pg, 'Pintura', 'Site A') == 3 and await pg.locator('#cstart').count() == 1, 'a discarded count changes nothing')
    await body_ok(pg, 'count'); check(not pg.errs, 'no page errors %s' % pg.errs[:3]); await pg.close()

# ---------- locations ----------
async def t_places(ctx):
    pg = await page(ctx)
    await go(pg, 'lugar'); await pg.click('[data-act=larch]'); check('kahit isang lugar' in await toast(pg), 'the last location cannot be archived')
    await add_loc(pg, 'Site A'); await add_loc(pg, 'site a'); check('ganyan' in await toast(pg), 'two locations cannot share a name')
    await add_item(pg, 'Kable', 'metro', '', '', opening=[10, 4])
    await go(pg, 'galaw'); await pg.click('[data-type=xfer]'); check(await pg.locator('#g-to option').count() == 1, 'transfer offers the other location only')
    await go(pg, 'lugar'); await pg.locator('[data-act=larch]').nth(1).click(); check('May stock' in await toast(pg), 'a location with stock cannot be archived')
    await move(pg, 'xfer', 'Kable', 4, 'Site A', to='Main bodega'); await go(pg, 'lugar'); await pg.locator('[data-act=larch]').nth(1).click()
    st = await state(pg); check(st['locs'][1]['arch'] is True, 'an empty location can be archived')
    await go(pg, 'galaw'); await pg.click('[data-type=xfer]'); check('dalawang lugar' in await pg.inner_text('#gform'), 'with one location left, transfer explains what is needed')
    check(await pg.locator('#g-loc option').count() == 0 or 'Site A' not in await pg.inner_text('#gform'), 'archived location is not offered')
    await go(pg, 'lugar'); await pg.locator('[data-act=larch]').nth(1).click(); await pg.locator('[data-act=ledit]').nth(1).click(); await pg.fill('#l-name', 'Site B'); await pg.click('#lform button.primary')
    st = await state(pg); check(st['locs'][1]['name'] == 'Site B' and st['locs'][1]['arch'] is False, 'restore and rename')
    for n in ['Zeta', 'Alpha', 'Opisina', 'Annex 2']: await add_loc(pg, n)
    for n in ['Zzz', 'Aaa', 'Mmm']: await add_item(pg, n)
    a = await state(pg); await pg.reload(); await pg.wait_for_selector('html[data-ready]'); b = await state(pg)
    check([l['name'] for l in a['locs']] == [l['name'] for l in b['locs']] and b['locs'][0]['name'] == 'Main bodega', 'locations keep the order they were made in after a reload: %s' % [l['name'] for l in b['locs']])
    check([i['name'] for i in a['items']] == [i['name'] for i in b['items']], 'items keep their order after a reload')
    await body_ok(pg, 'places'); check(not pg.errs, 'no page errors %s' % pg.errs[:3]); await pg.close()

# ---------- buy: suppliers and purchase orders ----------
async def add_sup(pg, name, terms=''):
    await go(pg, 'bili/sup/new'); await pg.fill('#s-name', name); await pg.fill('#s-terms', str(terms)); await pg.click('#sform button.primary'); await pg.wait_for_timeout(60)
async def t_buy(ctx):
    await ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
    pg = await page(ctx)
    await add_loc(pg, 'Site A'); await add_item(pg, 'Semento', 'sako'); await add_item(pg, 'Pako', 'kg')
    await go(pg, 'bili/po/new'); check('supplier' in (await pg.inner_text('#v-bili')).lower() and await pg.locator('#poform').count() == 0, 'a PO needs a supplier first')
    await add_sup(pg, 'RJ Hardware', 'abc'); check('terms' in (await toast(pg)).lower(), 'terms must be a number of days')
    await pg.fill('#s-terms', '15'); await pg.click('#sform button.primary'); await pg.wait_for_timeout(60)
    await add_sup(pg, 'rj hardware'); check('ganyan' in await toast(pg), 'two suppliers cannot share a name')
    sid = (await state(pg))['sups'][0]['id']
    # new PO with two lines
    await go(pg, 'bili/po/new'); await pg.wait_for_selector('#poform')
    await pg.fill('[data-pl="0"][data-f=name]', 'Wala nito'); await pg.fill('[data-pl="0"][data-f=qty]', '40'); await pg.click('[data-st=ordered]'); check('Linya 1' in await toast(pg), 'an unknown item on a line is refused')
    await pg.fill('[data-pl="0"][data-f=name]', 'Semento'); await pg.fill('[data-pl="0"][data-f=price]', '262')
    await pg.click('[data-act=poline]'); check(await pg.input_value('[data-pl="0"][data-f=qty]') == '40', 'adding a line keeps what was typed')
    await pg.fill('[data-pl="1"][data-f=name]', 'Pako'); await pg.fill('[data-pl="1"][data-f=qty]', '6'); await pg.fill('[data-pl="1"][data-f=price]', '95')
    await pg.click('[data-act=poline]'); await pg.fill('[data-pl="2"][data-f=name]', 'pako'); await pg.fill('[data-pl="2"][data-f=qty]', '4')
    check('₱11,050.00' in await pg.inner_text('#po-total'), 'running total: %s' % await pg.inner_text('#po-total'))
    await pg.click('[data-st=ordered]'); await pg.wait_for_timeout(80)
    st = await state(pg); po = st['pos'][0]; pid = po['id']
    check(po['no'] == 'PO-0001' and po['st'] == 'ordered' and len(po['lines']) == 2 and po['lines'][1]['qty'] == 10 and po['lines'][1]['price'] == 95, 'PO saved; the same item on two lines is merged: %s' % po['lines'])
    check(await pg.evaluate("BODEGA.poTotal(BODEGA.state.pos[0])") == 11430 and await qty(pg, 'Semento', 'Main bodega') == 0, 'a PO by itself does not change stock')
    # copy to send
    await pg.click('[data-act=pocopy]'); clip = await pg.evaluate("navigator.clipboard.readText()"); check('PO-0001' in clip and 'RJ Hardware' in clip and '40 sako' in clip and '₱11,430.00' in clip, 'copied order text: %s' % clip[:120])
    # receive part of it
    await pg.click('a[href="#bili/po/%s/rcv"]' % pid); await pg.wait_for_selector('#rform')
    r = pg.locator('[data-rcv]'); check(await r.nth(0).input_value() == '40' and await r.nth(1).input_value() == '10', 'receive form starts with what is still due')
    check(await pg.input_value('#rc-due') == day(15), 'payable due date follows the supplier terms (15 days): %s' % await pg.input_value('#rc-due'))
    await r.nth(0).fill('25'); await r.nth(1).fill(''); await pg.fill('#rc-ref', 'DR 77'); check('₱6,550.00' in await pg.inner_text('#rc-amt'), 'value received updates as you type')
    await pg.select_option('#rc-loc', label='Site A'); await pg.click('#rform button.primary'); await pg.wait_for_timeout(80)
    st = await state(pg); b = st['bills'][0]; m = st['moves'][-1]
    check(await qty(pg, 'Semento', 'Site A') == 25 and await qty(pg, 'Semento', 'Main bodega') == 0, 'received stock goes to the chosen location')
    check(m['po'] == pid and m['price'] == 262 and m['note'] == 'DR 77' and m['who'] == 'RJ Hardware', 'the stock-in remembers its PO, price and DR')
    check(await pg.evaluate("BODEGA.poState(BODEGA.state.pos[0])") == 'part', 'PO is partly received')
    check(b['kind'] == 'pay' and b['amt'] == 6550 and b['due'] == day(15) and b['po'] == pid and b['sup'] == sid and b['ref'] == 'DR 77', 'a payable is made for what came in: %s' % b)
    check(st['items'][0]['cost'] == 262, 'item cost follows the PO price')
    t = await pg.inner_text('#v-bili'); check('Baguhin' not in t and 'Kanselahin' not in t and 'Isara kahit kulang' in t, 'after a receipt: no edit or cancel, but can close as is')
    # receive the rest, without a payable
    await go(pg, 'bili/po/%s/rcv' % pid); r = pg.locator('[data-rcv]'); check(await r.nth(0).input_value() == '15' and await r.nth(1).input_value() == '10', 'second receipt offers the remainder')
    await r.nth(1).fill('x'); await pg.click('#rform button.primary'); check(await qty(pg, 'Semento', 'Main bodega') == 0, 'a bad number stops the receipt')
    await r.nth(1).fill('10'); await pg.uncheck('#rc-bill'); await pg.click('#rform button.primary'); await pg.wait_for_timeout(80)
    check(await pg.evaluate("BODEGA.poState(BODEGA.state.pos[0])") == 'done' and len((await state(pg))['bills']) == 1, 'fully received; no payable when unticked')
    check(await pg.locator('a[href$="/rcv"]').count() == 0, 'nothing more to receive on a complete PO')
    # reversing a receipt reopens the PO
    await go(pg, 'galaw'); await pg.locator('#hist [data-act=rev]').first.click(); await pg.locator('#hist [data-act=rev]').first.click()
    check(await pg.evaluate("BODEGA.poState(BODEGA.state.pos[0])") == 'part' and 'Pera' in await toast(pg), 'reversing a receipt reopens the PO and points to the payable')
    await go(pg, 'bili/po/' + pid); await pg.click('[data-act=poclose]'); await pg.click('[data-act=poclose]'); check(await pg.evaluate("BODEGA.poState(BODEGA.state.pos[0])") == 'closed', 'close as is')
    # price history on the item, supplier page total
    await go(pg, 'items/' + st['items'][0]['id']); check('RJ Hardware' in await pg.inner_text('#prices') and '₱262.00' in await pg.inner_text('#prices'), 'item page lists purchase prices')
    await go(pg, 'bili/sup/' + sid); check('₱6,550.00' in await pg.inner_text('#v-bili'), 'supplier page shows what is still owed')
    # draft, edit, order, cancel
    await pg.click('a[href="#bili/po/new/%s"]' % sid); await pg.wait_for_selector('#poform'); await pg.fill('[data-pl="0"][data-f=name]', 'Pako'); await pg.fill('[data-pl="0"][data-f=qty]', '3'); await pg.click('[data-st=draft]'); await pg.wait_for_timeout(80)
    st = await state(pg); p2 = st['pos'][1]; check(p2['no'] == 'PO-0002' and p2['st'] == 'draft' and p2['lines'][0]['price'] == 0, 'a draft PO with no price')
    await pg.click('a[href="#bili/po/%s/edit"]' % p2['id']); await pg.wait_for_selector('#poform'); check(await pg.input_value('[data-pl="0"][data-f=qty]') == '3', 'edit opens with the saved lines')
    await pg.fill('[data-pl="0"][data-f=qty]', '5'); await pg.click('[data-st=draft]'); await pg.wait_for_timeout(80)
    st = await state(pg); check(len(st['pos']) == 2 and st['pos'][1]['lines'][0]['qty'] == 5 and st['pos'][1]['no'] == 'PO-0002', 'editing keeps the same PO')
    await pg.click('[data-act=poorder]'); check(await pg.evaluate("BODEGA.poState(BODEGA.state.pos[1])") == 'ordered', 'mark as ordered')
    await pg.click('[data-act=pocancel]'); check(await pg.evaluate("BODEGA.poState(BODEGA.state.pos[1])") == 'ordered', 'cancel asks twice'); await pg.click('[data-act=pocancel]'); check(await pg.evaluate("BODEGA.poState(BODEGA.state.pos[1])") == 'cancel', 'cancelled')
    await go(pg, 'bili'); check(await pg.locator('#polist').count() == 0 and '(2)' in await pg.inner_text('#v-bili'), 'closed and cancelled POs leave the open list')
    # archived supplier is not offered for new POs
    await go(pg, 'bili/sup/' + sid); await pg.click('[data-act=sarch]'); await add_sup(pg, 'Iba Supply'); await go(pg, 'bili/po/new'); check('RJ Hardware' not in await pg.inner_text('#po-sup'), 'archived supplier is not offered')
    a = await state(pg); await pg.reload(); await pg.wait_for_selector('html[data-ready]'); b2 = await state(pg); check(same(a, b2), 'suppliers, POs and payables survive a reload')
    check(await pg.evaluate("BODEGA.poState(BODEGA.state.pos[0])") == 'closed' and await pg.evaluate("BODEGA.bal(BODEGA.state.bills[0])") == 6550, 'PO status and balance are the same after a reload')
    for h in ['bili', 'bili/sups', 'bili/po/' + pid, 'bili/po/nope', 'bili/sup/nope', 'bili/po/%s/rcv' % pid]:
        await go(pg, h); await body_ok(pg, 'buy ' + h[:12])
    check(not pg.errs, 'no page errors %s' % pg.errs[:3]); await pg.close()

# ---------- money: payables, receivables, loans that never come back ----------
async def add_bill(pg, kind, who, amt, due='', date=None, ref=''):
    await go(pg, 'pera/%s/new' % kind); await pg.fill('#b-who', who); await pg.fill('#b-amt', str(amt)); await pg.fill('#b-due', due); await pg.fill('#b-ref', ref)
    if date: await pg.fill('#b-date', date)
    await pg.click('#bform button.primary'); await pg.wait_for_timeout(60)
async def pay(pg, amt, note=''):
    await pg.fill('#e-amt', str(amt)); await pg.fill('#e-note', note); await pg.click('#eform button.primary'); await pg.wait_for_timeout(50)
async def t_money(ctx):
    pg = await page(ctx)
    B = "BODEGA.bal(BODEGA.state.bills[%d])"
    await add_bill(pg, 'pay', 'Meralco', 0); check(len((await state(pg))['bills']) == 0, 'zero is not an amount')
    await add_bill(pg, 'pay', 'Meralco', 100, due=day(-3), date=day(0)); check('due date' in (await toast(pg)).lower() and len((await state(pg))['bills']) == 0, 'a due date before the date is refused')
    await add_bill(pg, 'pay', 'Meralco', '3,500.50', due=day(1), ref='SOA Dec'); check(await pg.evaluate(B % 0) == 3500.5 and '#pera/b/' in pg.url, 'payable saved and opened')
    check(await pg.input_value('#e-amt') == '3500.5', 'payment form starts with the balance')
    await pay(pg, 4000); check(await pg.evaluate(B % 0) == 3500.5 and 'Higit' in await toast(pg), 'cannot pay more than the balance')
    await pay(pg, 'abc'); await pay(pg, -5); check(await pg.evaluate(B % 0) == 3500.5, 'bad amounts are refused')
    await pay(pg, 1000, 'GCash 123'); check(await pg.evaluate(B % 0) == 2500.5 and '₱2,500.50' in await pg.inner_text('#bbal'), 'partial payment leaves 2,500.50')
    check(await pg.locator('[data-act=bvoid]').count() == 0, 'a bill with a payment cannot be voided')
    await pg.click('[data-act=erev]'); check(await pg.evaluate(B % 0) == 2500.5, 'reversing a payment asks twice'); await pg.click('[data-act=erev]')
    st = await state(pg); check(await pg.evaluate(B % 0) == 3500.5 and len(st['ents']) == 2 and st['ents'][1]['amt'] == -1000 and st['ents'][1]['rev'] == st['ents'][0]['id'], 'a reversed payment is a new entry; the first stays')
    check(await pg.locator('[data-act=erev]').count() == 0, 'reversed entries cannot be reversed again')
    await pay(pg, 3500.5); check(await pg.evaluate(B % 0) == 0 and await pg.locator('#eform').count() == 0, 'paid in full closes the bill')
    await go(pg, 'pera'); check(await pg.locator('#blist').count() == 0 and '₱0.00' in await pg.inner_text('#ptotal') and '(1)' in await pg.inner_text('#v-pera'), 'a settled bill leaves the open list')
    # centavos do not drift
    await add_bill(pg, 'pay', 'Tubig', 0.3); await pay(pg, 0.1); await pay(pg, 0.2); check(await pg.evaluate(B % 1) == 0, '0.10 + 0.20 settles 0.30 exactly')
    # void
    await add_bill(pg, 'pay', 'Mali', 999); await pg.click('[data-act=bvoid]'); check((await state(pg))['bills'][2]['void'] is False, 'void asks twice'); await pg.click('[data-act=bvoid]')
    check((await state(pg))['bills'][2]['void'] is True and await pg.locator('#eform').count() == 0, 'a voided bill takes no payments')
    # due levels on the summary
    await add_bill(pg, 'pay', 'Upa', 12000, due=day(3)); await add_bill(pg, 'pay', 'Internet', 1500, due=day(40)); await add_bill(pg, 'rec', 'G. Reyes', 85000, due=day(-1), date=day(-10), ref='Billing 2')
    await go(pg, 'buod'); d = await pg.inner_text('#dues'); check('Upa' in d and 'Malapit na' in d and 'G. Reyes' in d and 'Lampas na' in d and 'Internet' not in d and 'Mali' not in d, 'summary lists what is overdue or due within 7 days: %s' % d.replace('\n', ' ')[:160])
    t = await pg.inner_text('#v-buod'); check('₱13,500.00' in t and '₱85,000.00' in t, 'summary totals: to pay 13,500, to collect 85,000')
    r = await pg.evaluate("[BODEGA.dueLevel('2026-01-01','2026-01-02','2026-01-09'), BODEGA.dueLevel('2026-01-02','2026-01-02','2026-01-09'), BODEGA.dueLevel('2026-01-09','2026-01-02','2026-01-09'), BODEGA.dueLevel('2026-01-10','2026-01-02','2026-01-09'), BODEGA.dueLevel('','2026-01-02','2026-01-09'), BODEGA.parseAmt('1,234.567'), BODEGA.parseAmt('x')]")
    check(r == ['over', 'soon', 'soon', '', '', 1234.57, None], 'due-date and peso helpers: %s' % r)
    # receivable: collect part, move the due date
    await pg.click('#dues a:has-text("G. Reyes")'); await pg.wait_for_selector('#eform'); await pay(pg, 50000, 'tseke 001'); check(await pg.evaluate(B % 5) == 35000, 'collection leaves 35,000 to collect')
    await pg.fill('#bd-due', day(20)); await pg.dispatch_event('#bd-due', 'change'); await go(pg, 'buod'); check('G. Reyes' not in await pg.inner_text('#dues'), 'moving the due date clears the overdue alert')
    await go(pg, 'pera/rec'); check('G. Reyes' in await pg.inner_text('#blist') and '₱35,000.00' in await pg.inner_text('#ptotal'), 'receivables list and total')
    # lent items that are never coming back
    await add_item(pg, 'Upuan', 'pc', '', '', opening=[10]); await move(pg, 'lend', 'Upuan', 6, 'Main bodega', who='Brgy. San Roque')
    await go(pg, 'galaw/ret'); await pg.select_option('#g-how', 'loss'); await pg.fill('#g-qty', '2'); await pg.fill('#g-note', 'nasira'); await pg.click('#g-save'); await pg.wait_for_timeout(50)
    ln = await pg.evaluate("BODEGA.openLoans()"); check(ln[0]['left'] == 4 and await qty(pg, 'Upuan', 'Main bodega') == 4, 'a loss closes part of the loan and puts nothing back in stock')
    await go(pg, 'galaw'); rows = pg.locator('#hist .item'); n = await rows.count()
    for i in range(n):
        if 'Pahiram' in await rows.nth(i).inner_text(): await rows.nth(i).locator('[data-act=rev]').click(); await rows.nth(i).locator('[data-act=rev]').click(); break
    check(await qty(pg, 'Upuan', 'Main bodega') == 4 and 'naisauli' in await toast(pg), 'a loan with a loss on it cannot be reversed first')
    await pg.locator('#hist [data-act=rev]').first.click(); await pg.locator('#hist [data-act=rev]').first.click(); ln = await pg.evaluate("BODEGA.openLoans()"); check(ln[0]['left'] == 6, 'reversing the loss puts it back on the lent list')
    await move(pg, 'ret', qty=6); check(await pg.evaluate("BODEGA.openLoans().length") == 0 and await qty(pg, 'Upuan', 'Main bodega') == 10, 'then a full return closes it')
    # CSV, reload
    await go(pg, 'iba')
    async with pg.expect_download() as dl: await pg.click('[data-act=csvbills]')
    csv = open(await (await dl.value).path(), encoding='utf-8-sig').read(); check('Receivable,G. Reyes' in csv and ',85000,50000,35000,Open,' in csv and 'Void' in csv and 'Settled' in csv, 'payables and receivables CSV: %s' % csv[-200:].replace('\r\n', ' | '))
    a = await state(pg); await pg.reload(); await pg.wait_for_selector('html[data-ready]'); b = await state(pg); check(same(a, b) and await pg.evaluate(B % 5) == 35000, 'bills and payments survive a reload')
    for h in ['pera', 'pera/rec', 'pera/b/nope', 'pera/pay/new', 'pera/rec/new', 'pera/b/' + a['bills'][0]['id'], 'pera/b/' + a['bills'][2]['id']]:
        await go(pg, h); await body_ok(pg, 'money ' + h[:12])
    check(not pg.errs, 'no page errors %s' % pg.errs[:3]); await pg.close()

# ---------- backup ----------
async def t_backup(ctx):
    pg = await page(ctx)
    await add_loc(pg, 'Site A'); await add_item(pg, 'Semento', 'sako', 'Materyales', 265, opening=[60, 5], mins=[20, 0]); await move(pg, 'lend', 'Semento', 3, 'Main bodega', who='Juan')
    check('Wala pang backup' in await pg.inner_text('#bkline'), 'a red line says there is no backup yet')
    await go(pg, 'iba'); check('isang phone' in await pg.inner_text('#backup'), 'the backup card says records are on this phone only')
    async with pg.expect_download() as d: await pg.click('[data-act=bkfile]')
    dl = await d.value; path = await dl.path(); data = json.load(open(path, encoding='utf-8'))
    check(dl.suggested_filename.startswith('bodega-backup-') and data['app'] == 'dunong-bodega' and len(data['items']) == 1 and len(data['moves']) == 3, 'backup file holds the records')
    await go(pg, 'buod'); check('ngayong araw' in await pg.inner_text('#bkline'), 'the line turns to "backed up today"')
    before = await state(pg)
    # a second phone: restore there
    c2 = await pg.context.browser.new_context(viewport={'width': 390, 'height': 800}, service_workers='block'); p2 = await page(c2, start=False)
    await go(p2, 'iba'); await p2.set_input_files('#bkpick', path); await p2.wait_for_selector('#bkask'); check('1 items' in await p2.inner_text('#bkask'), 'restore asks first and says what is inside')
    await p2.click('#bkyes'); await p2.wait_for_timeout(200); check(await qty(p2, 'Semento', 'Main bodega') == 57 and await p2.evaluate("BODEGA.openLoans().length") == 1, 'restored stock and loans match')
    await p2.reload(); await p2.wait_for_selector('html[data-ready]'); after = await state(p2)
    check(same(after, before), 'restore survives a reload with identical records')
    # files that are not backups, and hostile backups
    for name, body in [('x.json', 'not json'), ('y.json', '{"app":"dunong-tinda"}'), ('z.json', '{"app":"dunong-bodega","locs":[],"items":[],"moves":[]}')]:
        await p2.set_input_files('#bkpick', files=[{'name': name, 'mimeType': 'application/json', 'buffer': body.encode()}]); await p2.wait_for_timeout(120)
        check('Hindi ito backup' in await toast(p2) and await p2.locator('#bkask').count() == 0, 'refuses %s' % name)
    v1 = dict(before); [v1.pop(k) for k in ['sups', 'pos', 'bills', 'ents']]
    await p2.set_input_files('#bkpick', files=[{'name': 'v1.json', 'mimeType': 'application/json', 'buffer': json.dumps(v1).encode()}]); await p2.wait_for_selector('#bkask'); await p2.click('#bkyes'); await p2.wait_for_timeout(200)
    st = await state(p2); check(len(st['moves']) == 3 and st['sups'] == [] and st['bills'] == [], 'a backup from the first test version still restores')
    evil = {'app': 'dunong-bodega', 'meta': {'co': HOSTILE[0], 'me': HOSTILE[1]}, 'locs': [{'id': 'aaaaaaaa', 'name': HOSTILE[0]}, {'id': '../etc', 'name': 'bad id'}, 'junk'],
            'items': [{'id': 'bbbbbbbb', 'name': HOSTILE[1], 'unit': HOSTILE[0], 'cat': HOSTILE[2], 'cost': 'NaN', 'min': {'aaaaaaaa': '1e400', '__proto__': 5}}, {'id': 'cccccccc'}],
            'moves': [{'id': 'dddddddd', 't': 'in', 'at': 1, 'item': 'bbbbbbbb', 'loc': 'aaaaaaaa', 'q': 5, 'who': HOSTILE[0], 'note': HOSTILE[1]}, {'id': 'eeeeeeee', 't': 'evil', 'at': 1, 'item': 'bbbbbbbb', 'loc': 'aaaaaaaa', 'q': 5},
                      {'id': 'ffffffff', 't': 'in', 'at': 1, 'item': 'bbbbbbbb', 'loc': 'aaaaaaaa', 'q': 'Infinity'}, {'id': 'gggggggg', 't': 'in', 'at': 1, 'item': 'nope', 'loc': 'aaaaaaaa', 'q': 1}, {'id': 'dddddddd', 't': 'in', 'at': 1, 'item': 'bbbbbbbb', 'loc': 'aaaaaaaa', 'q': 100}],
            'sups': [{'id': 'ssssssss', 'name': HOSTILE[0], 'terms': 'NaN', 'phone': HOSTILE[1]}, {'id': 'x'}, None],
            'pos': [{'id': 'pppppppp', 'no': HOSTILE[0], 'sup': 'ssssssss', 'loc': 'aaaaaaaa', 'date': 'soon', 'st': 'weird', 'lines': [{'item': 'bbbbbbbb', 'qty': 3, 'price': 'NaN'}, {'item': 'bbbbbbbb', 'qty': 9}, {'item': 'nope', 'qty': 1}]}, {'id': 'qqqqqqqq', 'sup': 'nope', 'loc': 'aaaaaaaa', 'lines': [{'item': 'bbbbbbbb', 'qty': 1}]}, {'id': 'rrrrrrrr', 'sup': 'ssssssss', 'loc': 'aaaaaaaa', 'lines': 'x'}],
            'bills': [{'id': 'b1b1b1b1', 'kind': 'pay', 'who': HOSTILE[1], 'amt': 500, 'due': 'never', 'sup': 'nope', 'po': 'pppppppp'}, {'id': 'b2b2b2b2', 'kind': 'pay', 'who': 'x', 'amt': -5}, {'id': 'b3b3b3b3', 'kind': 'steal', 'who': 'x', 'amt': 5}, {'id': 'b4b4b4b4', 'kind': 'rec', 'who': '', 'amt': 5}],
            'ents': [{'id': 'e1e1e1e1', 'bill': 'b1b1b1b1', 'amt': 200, 'at': 5, 'note': HOSTILE[0]}, {'id': 'e2e2e2e2', 'bill': 'nope', 'amt': 1, 'at': 5}, {'id': 'e3e3e3e3', 'bill': 'b1b1b1b1', 'amt': 'Infinity', 'at': 5}, {'id': 'e1e1e1e1', 'bill': 'b1b1b1b1', 'amt': 100, 'at': 5}]}
    await p2.set_input_files('#bkpick', files=[{'name': 'evil.json', 'mimeType': 'application/json', 'buffer': json.dumps(evil).encode()}]); await p2.wait_for_selector('#bkask'); await p2.click('#bkyes'); await p2.wait_for_timeout(200)
    st = await state(p2); check(len(st['locs']) == 1 and len(st['items']) == 1 and len(st['moves']) == 1 and st['items'][0]['cost'] == 0 and st['items'][0]['min'] == {}, 'a hostile backup is cleaned field by field: %s' % json.dumps(st)[:200])
    check(len(st['sups']) == 1 and st['sups'][0]['terms'] == 0 and len(st['pos']) == 1 and st['pos'][0]['st'] == 'draft' and st['pos'][0]['lines'] == [{'item': 'bbbbbbbb', 'qty': 9, 'price': 0}] and len(st['bills']) == 1 and 'sup' not in st['bills'][0] and st['bills'][0].get('po') == 'pppppppp' and st['bills'][0]['due'] == '' and len(st['ents']) == 1 and await p2.evaluate('BODEGA.bal(BODEGA.state.bills[0])') == 300, 'hostile suppliers, POs, bills and payments are cleaned too: %s' % json.dumps([st['sups'], st['pos'], st['bills'], st['ents']])[:300])
    for h in ['bili/sup/ssssssss', 'pera/b/b1b1b1b1', 'bili/sups', 'pera']:
        await go(p2, h); await body_ok(p2, 'hostile backup ' + h)
    for t in TABS:
        await go(p2, t); await body_ok(p2, 'hostile backup ' + t)
    await go(p2, 'items/bbbbbbbb'); await go(p2, 'galaw')
    check(await p2.evaluate("window.__x") is None and await p2.locator('img[src=x]').count() == 0, 'text from a backup never runs as code')
    check(not p2.errs, 'no page errors after hostile backup %s' % p2.errs[:3]); await c2.close()
    # CSV
    await add_item(pg, '=SUM(A1)', 'pc', '', '', opening=[1, 0]); await go(pg, 'iba')
    async with pg.expect_download() as d: await pg.click('[data-act=csvstock]')
    csv = open(await (await d.value).path(), encoding='utf-8-sig').read(); check("'=SUM(A1)" in csv and 'Semento,Materyales,sako,,Main bodega,57,20,265' in csv, 'stock CSV has the rows and defuses formulas: %s' % csv[:160])
    async with pg.expect_download() as d: await pg.click('[data-act=csvmoves]')
    csv = open(await (await d.value).path(), encoding='utf-8-sig').read(); check(csv.count('\n') == 4 and 'Juan' in csv, 'movement CSV lists every movement')
    # delete everything asks twice and returns to the sample
    await pg.click('[data-act=wipe]'); check(len((await state(pg))['items']) == 2, 'delete everything asks twice'); await pg.click('[data-act=wipe]'); await pg.wait_for_selector('[data-act=start]')
    check((await state(pg))['meta']['sample'] is True, 'after deleting, the sample is back'); check(not pg.errs, 'no page errors %s' % pg.errs[:3]); await pg.close()

# ---------- reliability ----------
async def t_reliability(ctx):
    pg = await page(ctx)
    await add_loc(pg, 'Site A'); await add_item(pg, 'Semento', 'sako', '', '', opening=[60, 5]); await move(pg, 'out', 'Semento', 4.5, 'Main bodega', who='Bakod')
    a = await state(pg); await pg.reload(); await pg.wait_for_selector('html[data-ready]'); b = await state(pg)
    check(same(a, b) and b['meta']['sample'] is False, 'records survive a reload')
    check(await qty(pg, 'Semento', 'Main bodega') == 55.5, 'stock after reload')
    # hostile text everywhere a person can type
    for i, h in enumerate(HOSTILE):
        await add_item(pg, h, h[:16], h[:40], '', opening=[2, 0]); await add_loc(pg, h + str(i))
        await move(pg, 'lend', h, 1, 'Main bodega', who=h, note=h)
    for i, h in enumerate(HOSTILE[:3]):
        await go(pg, 'bili/sup/new'); await pg.fill('#s-name', h + str(i)); await pg.fill('#s-contact', h); await pg.fill('#s-phone', h[:40]); await pg.fill('#s-note', h); await pg.click('#sform button.primary'); await pg.wait_for_timeout(40)
        await go(pg, 'pera/rec/new'); await pg.fill('#b-who', h); await pg.fill('#b-amt', '10'); await pg.fill('#b-ref', h[:40]); await pg.fill('#b-note', h); await pg.click('#bform button.primary'); await pg.wait_for_timeout(40); await pg.fill('#e-amt', '1'); await pg.fill('#e-note', h); await pg.click('#eform button.primary')
    await go(pg, 'bili/po/new'); await pg.fill('[data-pl="0"][data-f=name]', HOSTILE[0]); await pg.fill('[data-pl="0"][data-f=qty]', '2'); await pg.fill('#po-note', HOSTILE[1]); await pg.click('[data-st=ordered]'); await pg.wait_for_timeout(60)
    check(len((await state(pg))['pos']) == 1, 'a PO for a hostile-named item saves as plain text')
    for h in ['bili', 'bili/sups', 'pera/rec', 'bili/po/' + (await state(pg))['pos'][0]['id'], 'bili/sup/' + (await state(pg))['sups'][0]['id'], 'pera/b/' + (await state(pg))['bills'][0]['id']]:
        await go(pg, h); await body_ok(pg, 'hostile ' + h[:10])
    await go(pg, 'iba'); await pg.fill('#m-co', HOSTILE[0]); await pg.fill('#m-me', HOSTILE[1]); await pg.keyboard.press('Tab')
    for t in TABS:
        await go(pg, t); await body_ok(pg, 'hostile ' + t)
    st = await state(pg)
    for it in st['items']: await go(pg, 'items/' + it['id'])
    await go(pg, 'galaw/ret'); await go(pg, 'bilang'); await pg.click('#cstart button.primary')
    check(await pg.evaluate("window.__x") is None and await pg.locator('img[src=x]').count() == 0 and await pg.locator('main script').count() == 0, 'typed text never runs as code')
    check(len([x for x in st['items'] if x['name'] == HOSTILE[0]]) == 1, 'hostile names are kept as plain text')
    # fuzzed quantities never produce a bad stock
    await go(pg, 'galaw'); await pg.click('[data-type=in]')
    for v in ['-5', '1e5000', '0x10', ' ', '1/2', '５', '9999999999999', '1.23456789', 'NaN', '1,000']:
        await pg.fill('#g-item', 'Semento'); await pg.fill('#g-qty', v); await pg.click('#g-save')
    q = await qty(pg, 'Semento', 'Main bodega'); check(q in (55.5 + 16 + 1.235 + 1000, 55.5 + 1.235 + 1000), 'only real, sane quantities are accepted (stock %s)' % q)
    bad = await pg.evaluate("BODEGA.state.moves.filter(m => !isFinite(m.q) || Math.abs(m.q) > 1e9).length"); check(bad == 0, 'no movement holds a bad number')
    # odd addresses
    for h in ['items/nope', 'galaw/zzz/x', 'galaw/ret/nope', 'wala', 'items/%E0%A4%A', 'galaw/in/' + 'a' * 500]:
        try: await go(pg, h)
        except Exception: pass
        await body_ok(pg, 'address #' + h[:20])
    check(not [e for e in pg.errs if 'URI' not in e], 'no page errors %s' % pg.errs[:3]); await pg.close()
    # storage blocked: the app still opens and says it cannot save
    c2 = await ctx.browser.new_context(viewport={'width': 390, 'height': 800}, service_workers='block'); p2 = await c2.new_page(); errs = []
    p2.on('pageerror', lambda e: errs.append(str(e)))
    await p2.add_init_script("Object.defineProperty(window,'indexedDB',{get(){throw new Error('blocked')}});try{Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}})}catch(e){}")
    await p2.goto(BASE + '/bodega/'); await p2.wait_for_selector('html[data-ready]'); check('Hindi makapag-save' in await p2.inner_text('#banner'), 'with storage blocked, a banner says nothing can be saved'); check(not errs, 'no errors with storage blocked %s' % errs[:2]); await c2.close()
    # unreadable records are left untouched
    c3 = await ctx.browser.new_context(viewport={'width': 390, 'height': 800}, service_workers='block'); p3 = await page(c3); await add_item(p3, 'Mahalaga', 'pc', '', '', opening=[9])
    await p3.evaluate("new Promise(r => { const q = indexedDB.open('dunong-bodega'); q.onsuccess = () => { const d = q.result, t = d.transaction('recs','readwrite'), s = t.objectStore('recs'); s.getAll().onsuccess = e => { for (const x of e.target.result) if (x.k === 'loc') s.delete(x.id) }; t.oncomplete = () => { d.close(); r() } } })")
    await p3.reload(); await p3.wait_for_selector('html[data-ready]'); check('Hindi mabasa' in await p3.inner_text('#banner'), 'unreadable records: a banner says so')
    n = await p3.evaluate("new Promise(r => { const q = indexedDB.open('dunong-bodega'); q.onsuccess = () => { q.result.transaction('moves').objectStore('moves').count().onsuccess = e => r(e.target.result) } })"); check(n == 1, 'unreadable records are not overwritten by the sample'); await c3.close()
    # a phone that used the first test version (database version 1, no money store) upgrades with its records intact
    c5 = await ctx.browser.new_context(viewport={'width': 390, 'height': 800}, service_workers='block'); p5 = await c5.new_page(); await p5.goto(BASE + '/bodega/manifest.webmanifest')
    await p5.evaluate("new Promise(r => { const q = indexedDB.open('dunong-bodega', 1); q.onupgradeneeded = () => { q.result.createObjectStore('recs', { keyPath: 'id' }); q.result.createObjectStore('moves', { keyPath: 'id' }) }; q.onsuccess = () => { const d = q.result, t = d.transaction(['recs', 'moves'], 'readwrite'); t.objectStore('recs').put({ id: 'meta', co: 'Luma', sample: false }); t.objectStore('recs').put({ id: 'Loldloc001', k: 'loc', name: 'Lumang bodega', u: 1 }); t.objectStore('recs').put({ id: 'Iolditem01', k: 'item', name: 'Lumang item', unit: 'pc', u: 1 }); t.objectStore('moves').put({ id: 'oldmove001', t: 'in', at: 5, item: 'olditem01', loc: 'oldloc001', q: 9 }); t.oncomplete = () => { d.close(); r() } } })")
    errs5 = []; p5.on('pageerror', lambda e: errs5.append(str(e))); await p5.goto(BASE + '/bodega/'); await p5.wait_for_selector('html[data-ready]')
    check(await qty(p5, 'Lumang item', 'Lumang bodega') == 9 and (await state(p5))['meta']['co'] == 'Luma', 'records from the first test version are kept after the update')
    await go(p5, 'pera/pay/new'); await p5.fill('#b-who', 'X'); await p5.fill('#b-amt', '50'); await p5.click('#bform button.primary'); await p5.wait_for_timeout(60); await p5.fill('#e-amt', '20'); await p5.click('#eform button.primary'); await p5.wait_for_timeout(100)
    await p5.reload(); await p5.wait_for_selector('html[data-ready]'); check(await p5.evaluate('BODEGA.state.bills.length && BODEGA.bal(BODEGA.state.bills[0])') == 30 and not errs5, 'the updated phone saves payments (%s)' % errs5[:2]); await c5.close()
    # speed with a big bodega
    c4 = await ctx.browser.new_context(viewport={'width': 390, 'height': 800}, service_workers='block'); p4 = await page(c4, start=False)
    big = {'app': 'dunong-bodega', 'meta': {'co': 'Malaki'}, 'locs': [{'id': 'loc%05d' % i, 'name': 'Lugar %d' % i} for i in range(6)], 'items': [{'id': 'itm%05d' % i, 'name': 'Item %05d' % i, 'cat': 'Cat %d' % (i % 20), 'unit': 'pc', 'min': {'loc00000': 5}} for i in range(3000)],
           'moves': [dict({'id': 'mv%06d' % i, 't': 'in' if i % 3 else 'out', 'at': 1700000000000 + i * 60000, 'item': 'itm%05d' % (i % 3000), 'loc': 'loc%05d' % (i % 6), 'q': 7 if i % 3 else -2}, **({'po': 'po%05d' % (i % 600), 'price': 10} if i % 3 else {})) for i in range(40000)],
           'sups': [{'id': 'sup%05d' % i, 'name': 'Supplier %d' % i, 'c': i + 1} for i in range(80)], 'pos': [{'id': 'po%05d' % i, 'no': 'PO-%04d' % (i + 1), 'sup': 'sup%05d' % (i % 80), 'loc': 'loc00000', 'date': '2026-11-01', 'st': 'ordered', 'c': i + 1, 'lines': [{'item': 'itm%05d' % ((i * 5 + j) % 3000), 'qty': 50, 'price': 10} for j in range(5)]} for i in range(600)],
           'bills': [{'id': 'bil%05d' % i, 'kind': 'pay' if i % 2 else 'rec', 'who': 'Supplier %d' % (i % 80), 'amt': 1000 + i, 'date': '2026-11-01', 'due': day(i % 60 - 20), 'c': i + 1} for i in range(2000)], 'ents': [{'id': 'ent%05d' % i, 'bill': 'bil%05d' % (i % 2000), 'amt': 100, 'at': 1700000000000 + i} for i in range(6000)]}
    await go(p4, 'iba'); await p4.set_input_files('#bkpick', files=[{'name': 'big.json', 'mimeType': 'application/json', 'buffer': json.dumps(big).encode()}]); await p4.wait_for_selector('#bkask'); await p4.click('#bkyes'); await p4.wait_for_function("BODEGA.state.items.length === 3000")
    await p4.wait_for_timeout(1500); t0 = time.time(); await p4.reload(); await p4.wait_for_selector('html[data-ready]'); dt = time.time() - t0; check(dt < 6, 'opens in %.1fs with 3,000 items and 40,000 movements' % dt)
    for h in ['items', 'galaw', 'buod', 'bilang', 'bili', 'pera', 'bili/sups', 'bili/po/po00007']:
        t0 = time.time(); await go(p4, h); await p4.evaluate("document.body.offsetHeight"); dt = time.time() - t0; check(dt < 2, '%s tab draws in %.2fs with a big bodega' % (h, dt))
    t0 = time.time(); await move(p4, 'in', 'Item 00007', 3, 'Lugar 0'); dt = time.time() - t0; check(dt < 3, 'saving a movement takes %.2fs with a big bodega' % dt); await c4.close()

# ---------- ui ----------
async def t_ui(ctx):
    for lang in ['tl', 'en']:
        for w, scheme in [(320, 'light'), (390, 'dark'), (1280, 'light')]:
            c = await ctx.browser.new_context(viewport={'width': w, 'height': 760}, color_scheme=scheme, service_workers='block'); pg = await page(c, lang, start=False)
            views = TABS + ['items/smplitem01', 'items/new', 'galaw/xfer', 'galaw/lend', 'galaw/ret', 'galaw/adj', 'bili/sups', 'bili/sup/smplsupp01', 'bili/sup/new', 'bili/po/new', 'bili/po/smplpord01', 'bili/po/smplpord01/rcv', 'pera/rec', 'pera/pay/new', 'pera/rec/new', 'pera/b/smplbill01', 'pera/b/smplbill03']
            for h in views:
                await go(pg, h)
                if h == 'bilang': await pg.click('#cstart button.primary'); await pg.wait_for_selector('#cform')
                over = await pg.evaluate("document.documentElement.scrollWidth - window.innerWidth"); check(over <= 1, '%s %dpx %s: page is %dpx too wide' % (lang, w, h, over))
                await body_ok(pg, '%s %s' % (lang, h))
                if lang == 'en' and w == 390:
                    left = await pg.evaluate("(() => { const tl = /\\b(ang|mga|sa|ng|na|hindi|wala|lugar|galaw|bilang|ilan|pangalan|petsa|halaga|kabuuan)\\b/i; return document.querySelector('main').innerText.split(/\\n/).filter(s => tl.test(s)).slice(0, 3) })()")
                    check(not left, 'English %s has Tagalog left: %s' % (h, left))
                small = await pg.evaluate("[...document.querySelectorAll('main button, main a.btn, main select, main input:not([type=checkbox]):not([type=file])')].filter(e => e.offsetParent && e.getBoundingClientRect().height < 36).map(e => (e.textContent || e.id).trim().slice(0, 20))"); check(not small, '%s %s: small tap targets %s' % (lang, h, small[:4]))
                if AXE and w != 1280:
                    await pg.route('**/__axe.js', lambda r: r.fulfill(body=open(AXE).read(), content_type='application/javascript')); await pg.add_script_tag(url=BASE + '/__axe.js'); r = await pg.evaluate("axe.run(document, {runOnly: ['wcag2a', 'wcag2aa']}).then(r => r.violations.map(v => v.id + ': ' + v.nodes[0].html.slice(0, 90)))"); check(not r, '%s %s %s accessibility: %s' % (lang, scheme, h, r[:3]))
                if SHOTS and w == 390: await pg.screenshot(path='%s/bodega-%s-%s-%s.png' % (SHOTS, lang, scheme, h.replace('/', '_')), full_page=True)
                if h == 'bilang': await pg.click('[data-act=cdrop]'); await pg.click('[data-act=cdrop]')
            check(not pg.errs, '%s %d: no page errors %s' % (lang, w, pg.errs[:3])); await c.close()
    if not AXE: warn('accessibility checks skipped: set AXE=path/to/axe.min.js')

# ---------- ux ----------
async def t_ux(ctx):
    pg = await page(ctx, start=False)
    check(await pg.locator('.banner').count() == 1 and 'Halimbawa' in await pg.inner_text('.banner'), 'first visit shows a labelled sample')
    check(await pg.evaluate("document.documentElement.lang") == 'fil', 'page language is Filipino')
    eco = await pg.inner_text('#eco'); check('Tinda' in eco and await pg.locator('#eco a[href="/tinda/"]').count() == 1, 'the first screen says who Bodega is for and points sellers to Tinda')
    await pg.click('[data-setlang=en]'); check(await pg.evaluate("document.documentElement.lang") == 'en' and 'Summary' in await pg.inner_text('.tabs') and 'Cement' in await pg.inner_text('#v-buod'), 'English switch changes tabs and the sample')
    left = await pg.evaluate("(() => { const tl = /\\b(ang|mga|sa|ng|hindi|wala|lugar|galaw|bilang)\\b/i; return [...document.querySelectorAll('main, nav, header, footer')].map(e => e.innerText).join(' ').split(/\\n/).filter(s => tl.test(s)).slice(0, 3) })()")
    check(not left, 'English page has no Tagalog left: %s' % left)
    await pg.reload(); await pg.wait_for_selector('html[data-ready]'); check('Summary' in await pg.inner_text('.tabs'), 'language choice is remembered'); await pg.click('[data-setlang=tl]')
    # tabs and the back button
    for t in TABS:
        await pg.click('.tabs a[href="#%s"]' % t); await pg.wait_for_timeout(60); check(await pg.locator('#v-%s.on' % t).count() == 1 and await pg.get_attribute('.tabs a[aria-current]', 'href') == '#' + t, 'tab %s opens' % t)
    await go(pg, 'items'); await pg.click('#ilist a.item'); await pg.wait_for_selector('#itotal'); await pg.go_back(); await pg.wait_for_selector('#ilist'); check(True, 'back from an item returns to the list')
    await go(pg, 'buod'); await pg.click('a[href="#galaw/out"]'); await pg.wait_for_timeout(60); check(await pg.get_attribute('[data-type=out]', 'aria-pressed') == 'true', 'quick button opens the issue form')
    await pg.go_back(); await pg.wait_for_timeout(60); check(await pg.locator('#v-buod.on').count() == 1, 'back returns to the summary')
    # alert row opens stock-in for that item and location
    await pg.click('#alist a'); await pg.wait_for_selector('#g-item'); check(await pg.input_value('#g-item') != '' and await pg.get_attribute('[data-type=in]', 'aria-pressed') == 'true', 'an alert opens stock-in with the item filled in')
    check('May ' in await pg.inner_text('#g-hint'), 'the form shows the stock on hand')
    # sample stays a sample until used; clearing it starts clean with one location
    check((await state(pg))['meta']['sample'] is True, 'looking around keeps the sample'); await pg.click('[data-act=start]'); await pg.wait_for_selector('#iform')
    st = await state(pg); check(st['items'] == [] and st['moves'] == [] and len(st['locs']) == 1, 'start clears the sample and keeps one location')
    check(await pg.evaluate("document.activeElement.id") == 'i-name', 'focus lands in the item name')
    # keyboard only: add an item with Enter
    await pg.keyboard.type('Bolpen'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(80); check(len((await state(pg))['items']) == 1, 'Enter saves the item form')
    # page quality
    title = await pg.title(); check(10 < len(title) <= 65, 'page title fits (%d): %s' % (len(title), title))
    desc = await pg.get_attribute('meta[name=description]', 'content'); check(desc and 70 <= len(desc) <= 220, 'page has a description (%d)' % len(desc or ''))
    check(await pg.get_attribute('meta[name=robots]', 'content') == 'noindex', 'test version is kept out of search (remove at the Beta release)')
    sm = await (await ctx.request.get(BASE + '/sitemap.xml')).text(); check('/bodega/' not in sm, 'test version is not in the sitemap yet')
    check(not pg.errs, 'no page errors %s' % pg.errs[:3]); await pg.close()
    r = await ctx.request.get(BASE + '/bodega/sw.js'); sw = await r.text()
    for f in re.findall(r"'(/[^']+)'", sw):
        rr = await ctx.request.get(BASE + f); check(rr.status == 200, 'offline file %s exists' % f)
    mf = json.loads(await (await ctx.request.get(BASE + '/bodega/manifest.webmanifest')).text())
    for ic in mf['icons']: check((await ctx.request.get(BASE + ic['src'])).status == 200, 'icon %s exists' % ic['src'])
    # works offline once opened (service worker on)
    c2 = await ctx.browser.new_context(viewport={'width': 390, 'height': 800}); p2 = await c2.new_page(); await p2.goto(BASE + '/bodega/'); await p2.wait_for_selector('html[data-ready]')
    await p2.evaluate("navigator.serviceWorker.ready"); await p2.wait_for_timeout(600); await c2.set_offline(True)
    try:
        await p2.reload(); await p2.wait_for_selector('html[data-ready]', timeout=8000); check(await p2.locator('#v-buod.on').count() == 1, 'opens with no internet')
    except Exception as e: check(False, 'opens with no internet: %s' % str(e)[:120])
    await c2.close()

GROUPS = [('stock', t_stock), ('flows', t_flows), ('count', t_count), ('places', t_places), ('buy', t_buy), ('money', t_money), ('backup', t_backup), ('reliability', t_reliability), ('ui', t_ui), ('ux', t_ux)]

async def main():
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe) if exe else await p.chromium.launch()
        for name, fn in GROUPS:
            if ONLY and ONLY not in name: continue
            print('-', name); n0 = len(fails); t0 = time.time()
            ctx = await b.new_context(viewport={'width': 390, 'height': 800}, timezone_id='Asia/Manila', locale='en-PH', service_workers='block', accept_downloads=True)
            try: await fn(ctx)
            except Exception as e: check(False, '%s crashed: %s' % (name, str(e)[:500]))
            await ctx.close()
            print('  %s (%.0fs)' % ('ok' if len(fails) == n0 else '%d failed' % (len(fails) - n0), time.time() - t0))
        await b.close()
    if warns: print('WARNINGS %d' % len(warns))
    print('FAILED %d' % len(fails) if fails else 'ALL PASSED')
    sys.exit(1 if fails else 0)

asyncio.run(main())
