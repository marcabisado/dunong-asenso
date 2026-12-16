"""Browser tests for Tinda. Run with tests/run.sh (it starts the local site and sync server).

Each test opens a fresh browser profile, so tests do not share records.
A test fails on any page error and on any native browser dialog (the app must use its own).
"""
import asyncio, json, os, sys, time, traceback, urllib.request
from playwright.async_api import async_playwright

URL = 'http://127.0.0.1:8000/tinda/'
API = 'http://127.0.0.1:8787'
CHROME = os.environ.get('CHROME') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None)
X = '<img src=x onerror="window.__x=(window.__x||0)+1">'


class Phone:
    def __init__(self, page, name):
        self.p, self.name, self.errors = page, name, []
        page.set_default_timeout(8000)
        page.on('pageerror', lambda e: self.errors.append('pageerror: ' + str(e)[:200]))
        page.on('dialog', lambda d: (self.errors.append('native dialog: ' + d.message[:60]), asyncio.ensure_future(d.dismiss())))

    async def ev(self, js, arg=None):
        return await self.p.evaluate(js, arg)

    async def wait(self, ms=200):
        await self.p.wait_for_timeout(ms)

    async def setup(self, name='Tindahan ni Aling Nena', lang='en', kind=None):
        await self.p.goto(URL)
        await self.p.click(f'[data-setlang={lang}]')
        await self.p.fill('#setupName', name)
        if kind:
            await self.p.click(f'[data-type={kind}]')
        await self.p.click('#setupForm button[type=submit]')
        await self.wait(300)

    async def yes(self):
        await self.p.click('#dlgY'); await self.wait(150)

    async def no(self):
        await self.p.click('#dlgN'); await self.wait(150)

    async def answer(self, text):
        await self.p.fill('#dlgI', text); await self.p.click('#dlgY'); await self.wait(150)

    async def pinpad(self, digits):
        for d in digits:
            await self.p.click(f'#dlg [data-pk="{d}"]')
        await self.p.click('#dlg [data-pk="✓"]'); await self.wait(350)

    async def lockpin(self, who, digits):
        await self.p.click(f'#lock [data-who]:has-text("{who}")')
        for d in digits:
            await self.p.click(f'#lock [data-k="{d}"]'); await self.wait(40)
        await self.wait(700)

    async def add_item(self, name, price, cost='', stock=''):
        await self.ev("closeSheet();itemForm()")
        await self.p.fill('#itN', name); await self.p.fill('#itP', str(price))
        if cost != '': await self.p.fill('#itK', str(cost))
        if stock != '': await self.p.fill('#itS', str(stock))
        else: await self.p.uncheck('#itT')
        await self.p.click('#itSave'); await self.wait(250)

    async def pid(self, name):
        return await self.ev("n=>st.products.find(p=>p.name===n).id", name)

    async def sell(self, names, pay=None):
        await self.ev("closeSheet();go('sell')")
        for n in names:
            await self.p.click(f'.tile:has-text("{n}")')
        await self.p.click('#cartBtn'); await self.wait(150)
        if await self.p.query_selector('#soS'):
            await self.p.fill('#soS', '500'); await self.p.click('#soGo'); await self.wait(200)
        if pay:
            if not await self.p.query_selector(f'[data-pay={pay}]'):
                await self.p.click('[data-act=payMore]')
            await self.p.click(f'[data-pay={pay}]')


def api(path, body=None, tok=None):
    r = urllib.request.Request(API + path, data=json.dumps(body).encode() if body is not None else None,
                               headers={'content-type': 'application/json', **({'authorization': 'Bearer ' + tok} if tok else {})})
    try:
        with urllib.request.urlopen(r) as f:
            return f.status, json.load(f)
    except urllib.error.HTTPError as e:
        return e.code, json.load(e)


def eq(a, b, what=''):
    assert a == b, f'{what}: expected {b!r}, got {a!r}'


# ---------------------------------------------------------------- tests

async def test_selling_and_stock(new):
    a = await new()
    await a.setup()
    await a.add_item('Kape', 10, 8, 50)
    await a.add_item('Asukal', 1, 0.1, 1000)
    await a.ev("(async()=>{const p=st.products.find(x=>x.name==='Asukal');p.ing=true;p.base='gram';await saveKV('products')})()")
    await a.add_item('Barako', 25)
    await a.ev("(async()=>{const b=st.products.find(x=>x.name==='Barako');b.recipe=[{pid:st.products.find(x=>x.name==='Asukal').id,qty:10}];await saveKV('products');renderAll()})()")
    await a.sell(['Kape', 'Kape', 'Barako'])
    # two taps in the same instant must save one sale
    await a.ev("document.querySelector('#oDone').click();const b=document.querySelector('#oDone');if(b)b.click()")
    await a.wait(500)
    eq(await a.ev("st.sales.length"), 1, 'double tap saved one sale')
    eq(await a.ev("st.sales[0].no"), '000001', 'receipt number')
    assert 'Receipt no. 000001' in await a.ev("receiptText(st.sales[0])")
    assert 'not an official receipt' in await a.ev("receiptText(st.sales[0])")
    eq(await a.ev("st.products.filter(p=>p.track).map(p=>p.stock)"), [48, 990], 'stock after sale')
    # void through the in-app dialog
    await a.ev("closeSheet();receiptSheet(st.sales[0])"); await a.p.click('#rVoid'); await a.yes(); await a.wait(300)
    eq(await a.ev("st.products.filter(p=>p.track).map(p=>p.stock)"), [50, 1000], 'stock after void')
    await a.ev("recomputeStock()")
    eq(await a.ev("st.products.filter(p=>p.track).map(p=>p.stock)"), [50, 1000], 'stock from history')
    kid = await a.pid('Kape')
    # adjustment, count, purchase order
    await a.ev("closeSheet();adjustForm()"); await a.p.select_option('#ajP', value=kid)
    await a.p.click('[data-r=expired]'); await a.p.fill('#ajQ', '3'); await a.p.click('#ajS'); await a.wait(250)
    await a.ev("countSheet()"); await a.p.fill(f'[data-ct="{kid}"]', '45'); await a.p.click('#ctS'); await a.wait(300)
    eq(await a.ev("P(%s).stock" % json.dumps(kid)), 45, 'stock after count')
    await a.ev("closeSheet();supForm()"); await a.p.fill('#sfN', 'Puregold'); await a.p.click('#sfS'); await a.wait(200)
    sid = await a.ev("st.suppliers[0].id")
    await a.ev("s=>{closeSheet();orderForm({sup:s})}", sid); await a.p.click('#ofA')
    await a.p.select_option('[data-ol="0"] [data-of=pid]', value=kid)
    await a.p.fill('[data-ol="0"] [data-of=qty]', '24'); await a.p.fill('[data-ol="0"] [data-of=cost]', '7.5')
    await a.p.click('#ofSave'); await a.wait(250); await a.p.click('#ovR'); await a.wait(350)
    eq(await a.ev("[P(%s).stock,P(%s).cost]" % (json.dumps(kid), json.dumps(kid))), [69, 750], 'stock and cost after receiving')
    await a.ev("labelsSheet()"); await a.p.fill(f'[data-lb="{kid}"]', '3'); await a.p.click('#lbGo'); await a.wait(250)
    eq(await a.ev("document.querySelectorAll('#printArea .lbl svg').length"), 3, 'labels')
    await a.ev("closeSheet();repPeriod='custom';go('report')"); await a.wait(150)
    assert await a.p.query_selector('#rpF'), 'custom date range inputs'


async def test_extras(new):
    """Import, add-ons, open tickets, split payment, points, refunds, backup password."""
    a = await new()
    await a.setup('Test Carinderia', kind='carinderia')
    here = os.path.dirname(os.path.abspath(__file__))
    await a.ev("importSheet()"); await a.p.set_input_files('#imF', os.path.join(here, 'loyverse_items.csv')); await a.wait(400)
    eq(await a.ev("[...document.querySelectorAll('#ipS option')].map(o=>o.value)"), ['Main', 'Branch 2'], 'stores in file')
    await a.p.click('#ipGo'); await a.wait(500)
    prods = await a.ev("st.products.map(p=>[p.name,p.price,p.track,p.stock,p.base])")
    assert ['Lucky Me Pancit Canton, Original', 1500, True, 40, 'pc'] in prods, prods
    assert ['T-shirt – M / Red', 16000, True, 4, 'pc'] in prods and ['Bigas', 5800, True, 25.5, 'kg'] in prods, prods
    eq(await a.ev("st.products.find(p=>p.name==='Kapeng Barako').recipe.map(r=>r.qty)"), [10], 'composite became recipe')
    eq(await a.ev("st.products.filter(p=>p.vg).map(p=>[p.vgn,p.vn])"), [['T-shirt', 'S / Red'], ['T-shirt', 'M / Red']], 'Loyverse variants came in as variants')
    eq(await a.ev("new Set(st.products.filter(p=>p.vg).map(p=>p.vg)).size"), 1, 'one variant group')
    await a.p.click('.sh-in [data-act=close]'); await a.wait(150)
    assert await a.ev("document.querySelector('#sheet').hidden"), 'import done closes instead of going back to the preview'
    await a.ev("importSheet()"); await a.p.set_input_files('#imF', os.path.join(here, 'loyverse_customers.csv')); await a.wait(300)
    await a.p.click('#icGo'); await a.wait(300)
    eq(await a.ev("st.customers.map(c=>[c.name,c.pts0])"), [['Aling Maria', 3550], ['Mang Tonyo', 0]], 'customers')
    await a.ev("(async()=>{st.settings.loyalty={on:true,pct:5};await saveKV('settings')})()")
    # add-ons
    await a.ev("modForm()"); await a.p.fill('#mfN', 'Extra')
    await a.p.fill('[data-or="0"] [data-f=name]', 'Extra shot'); await a.p.fill('[data-or="0"] [data-f=price]', '10')
    await a.p.click('#mfS'); await a.wait(200)
    await a.ev("(async()=>{st.products.find(p=>p.name==='Kapeng Barako').mods=[st.mods[0].id];await saveKV('products');closeSheet();go('sell')})()")
    await a.p.click('[data-cat=""]')
    await a.p.click('.tile:has-text("Kapeng Barako")'); await a.p.click('[data-mo]:has-text("Extra shot")'); await a.p.click('#mpAdd')
    await a.p.click('.tile:has-text("Lucky Me")'); await a.p.click('.tile:has-text("Lucky Me")')
    eq(await a.ev("cart.map(c=>[c.label,c.price,c.qty])"), [['Extra shot', 3500, 1], ['', 1500, 2]], 'cart with add-on')
    # tickets: save, second ticket, split, merge
    await a.p.click('#cartBtn'); await a.p.click('[data-act=ticketSave]'); await a.p.click('[data-tn="Table 1"]'); await a.wait(300)
    await a.p.click('.tile:has-text("Bigas")'); await a.p.click('#cartBtn'); await a.p.click('[data-act=ticketSave]')
    await a.p.fill('#tkN', 'Kuya Jun'); await a.p.click('#tkS'); await a.wait(300)
    await a.ev("ticketsSheet()"); await a.p.click('[data-tk]:has-text("Table 1")'); await a.wait(200)
    await a.p.click('#cartBtn'); await a.p.click('[data-act=ticketSplit]'); await a.p.fill('[data-sp="1"]', '1'); await a.p.click('#spGo'); await a.wait(300)
    eq(await a.ev("st.tickets.map(t=>t.name).sort()"), ['Kuya Jun', 'Table 1', 'Table 1 (2)'], 'split made a ticket')
    kj = await a.ev("st.tickets.find(t=>t.name==='Kuya Jun').id")
    await a.ev("closeSheet();ticketsSheet()"); await a.p.click(f'[data-tkm="{kj}"]'); await a.p.click('[data-mg]:has-text("Table 1 (2)")'); await a.wait(300)
    eq(await a.ev("st.tickets.map(t=>t.name).sort()"), ['Table 1', 'Table 1 (2)'], 'merge removed a ticket')
    # pay Table 1 with points and a split payment
    t1 = await a.ev("st.tickets.find(t=>t.name==='Table 1').id")
    await a.p.click(f'[data-tk="{t1}"]'); await a.wait(200); await a.p.click('#cartBtn')
    mid = await a.ev("st.customers[0].id"); await a.p.select_option('#oCust', value=mid); await a.wait(200)
    await a.p.fill('#oPts', '20'); await a.p.dispatch_event('#oPts', 'change'); await a.wait(200)
    await a.p.click('[data-act=payMore]'); await a.p.click('[data-pay=split]')
    await a.p.fill('#oA1', '10'); await a.p.dispatch_event('#oA1', 'change'); await a.wait(200)
    await a.p.click('#oDone'); await a.wait(400)
    eq(await a.ev("(s=>[s.sub,s.total,s.pu,s.pe,s.pays,s.tk])(st.sales[0])"),
       [5000, 3000, 2000, 150, [{'m': 'cash', 'a': 1000}, {'m': 'gcash', 'a': 2000}], 'Table 1'], 'sale')
    eq(await a.ev("points(st.customers[0].id)"), 1700, 'points after sale')
    # refund one Lucky Me to cash
    await a.ev("closeSheet();receiptSheet(st.sales[0])"); await a.p.click('#rRef')
    li = await a.ev("st.sales[0].items.findIndex(i=>i.name.startsWith('Lucky'))")
    await a.p.fill(f'[data-rf="{li}"]', '1'); await a.wait(100)
    eq(await a.p.input_value('#rfA'), '9', 'refund amount follows the discount')
    await a.p.click('#rfS'); await a.wait(400)
    eq(await a.ev("st.refunds.map(r=>[r.amt,r.method,r.pb])"), [[900, 'cash', 45]], 'refund')
    eq(await a.ev("st.products.find(p=>p.name.startsWith('Lucky')).stock"), 40, 'refund returned stock')
    assert not await a.p.query_selector('#rVoid'), 'a refunded sale cannot be voided'
    await a.p.click('.sh-in [data-act=close]'); await a.wait(200)
    await a.ev("closeSheet();kahaSheet()")
    assert 'Cash refunds' in await a.p.inner_text('#sheetIn')
    # backup with a password round-trips, and a wrong password fails
    assert await a.ev("(async()=>{const j=await encryptBackup(JSON.stringify({a:1}),'lihim',1);const d=JSON.parse(j);if(j.includes('\"a\"'))return false;return (await decryptBackup(d,'lihim')).a===1})()")
    assert await a.ev("(async()=>{const d=JSON.parse(await encryptBackup('{}','lihim',1));try{await decryptBackup(d,'mali');return false}catch(e){return true}})()")


async def test_staff_and_sync(new):
    a = await new()
    await a.setup('Aling Nena Store')
    await a.add_item('Kape', 10, 8, 50)
    await a.ev("staffSheet()"); await a.p.fill('#owN', 'Nena'); await a.p.click('#owGo')
    await a.pinpad('1111'); await a.pinpad('1111')
    rc = (await a.p.inner_text('.sh-in .big')).strip(); assert len(rc) == 8, rc
    await a.p.click('#rcOk'); await a.wait(200)
    assert (await a.ev("st.staff[0].pin")).startswith('p2$'), 'PIN stored as PBKDF2'
    await a.p.click('#sfAdd'); await a.p.fill('#sfN', 'Jun')
    eq(await a.p.get_attribute('#sfP', 'type'), 'password', 'PIN field is masked')
    await a.p.fill('#sfP', '2222'); await a.p.click('#sfS'); await a.wait(700)
    # put the store online
    await a.ev("syncSheet()"); await a.p.fill('#syP', '246810'); await a.p.fill('#syP2', '246810'); await a.p.click('#syGo'); await a.wait(3000)
    code = await a.ev("st.settings.sync&&st.settings.sync.code"); assert code, 'store code'
    eq(await a.ev("[Object.keys(Sync.q).length,Sync.err]"), [0, ''], 'everything pushed')
    # reopening the app must ask for the PIN again
    await a.p.reload(); await a.wait(600)
    assert not await a.ev("document.querySelector('#lock').hidden"), 'lock after reopening'
    await a.lockpin('Jun', '9999')
    assert not await a.ev("document.querySelector('#lock').hidden"), 'wrong PIN stays locked'
    await a.lockpin('Jun', '2222') if await a.p.query_selector('#lock [data-who]') else None
    if not await a.ev("document.querySelector('#lock').hidden"):
        for d in '2222':
            await a.p.click(f'#lock [data-k="{d}"]'); await a.wait(40)
        await a.wait(700)
    await a.yes()  # time in?
    eq(await a.ev("me()&&me().name"), 'Jun', 'logged in')
    eq(await a.ev("[...document.querySelectorAll('#tabs button')].filter(b=>!b.hidden).map(b=>b.dataset.tab)"), ['sell', 'credit', 'items', 'more'], 'cashier tabs')
    await a.sell(['Kape', 'Kape', 'Kape'])
    assert not await a.p.query_selector('#oDisc'), 'cashier cannot discount'
    await a.p.click('[data-recv]'); await a.p.click('#oDone'); await a.wait(400)
    eq(await a.ev("[st.sales[0].byName,!!st.sales[0].sh]"), ['Jun', True], 'sale has cashier and shift')
    await a.ev("closeSheet();shiftSheet()")
    assert 'Expected' not in await a.p.inner_text('#sheetIn'), 'cashier counts blind'
    await a.p.fill('#scC', '520'); await a.p.click('#scGo'); await a.wait(300)
    eq(await a.ev("st.shifts.map(s=>[s.start,s.expected,s.counted])"), [[50000, 53000, 52000]], 'shift')
    # auto-lock after no activity
    await a.ev("lastAct=Date.now()-6*60000;idleCheck()")
    assert not await a.ev("document.querySelector('#lock').hidden"), 'auto-lock'
    await a.ev("Sync.run()"); await a.wait(1500)

    # phone B joins with the Store ID and PIN
    b = await new()
    await b.p.goto(URL); await b.p.click('[data-setlang=en]'); await b.p.click('[data-ab=en] [data-join]')
    await b.p.fill('#jnC', code); await b.p.fill('#jnP', '000000'); await b.p.click('#jnGo'); await b.wait(700)
    await b.yes()  # "could not join" message
    await b.p.fill('#jnP', '246810'); await b.p.click('#jnGo'); await b.wait(3000)
    assert not await b.ev("document.querySelector('#lock').hidden"), 'B starts locked'
    # before the owner logs in on B, B is not an owner phone: staff changes are refused by the server
    await b.ev("(async()=>{st.staff.find(s=>s.name==='Jun').role='owner';await saveKV('staff');await Sync.run()})()"); await b.wait(2500)
    await a.ev("Sync.run()"); await a.wait(1500)
    eq(await a.ev("st.staff.find(s=>s.name==='Jun').role"), 'cashier', 'server refused a staff change from a non-owner phone')
    eq(await b.ev("st.staff.find(s=>s.name==='Jun').role"), 'cashier', 'B was put back in line')
    await b.lockpin('Nena', '1111'); await b.wait(2500)
    eq(await b.ev("st.products.map(p=>[p.name,p.stock])"), [['Kape', 47]], 'B sees stock')
    await b.sell(['Kape', 'Kape']); await b.p.click('[data-recv]'); await b.p.click('#oDone'); await b.wait(400)
    assert (await b.ev("st.sales[st.sales.length-1].no")).endswith('-000001'), 'receipt numbers carry a phone prefix when synced'
    await b.ev("(async()=>{closeSheet();st.products[0].price=1200;await saveKV('products');st.staff.find(s=>s.name==='Jun').canVoid=true;await saveKV('staff');await Sync.run()})()"); await b.wait(2500)
    await a.ev("Sync.run()"); await a.wait(1500)
    eq(await a.ev("st.products.map(p=>[p.name,p.stock,p.price])"), [['Kape', 45, 1200]], 'A after sync')
    eq(await a.ev("st.staff.find(s=>s.name==='Jun').canVoid"), True, 'owner phone may change staff')
    eq(await a.ev("st.sales.length"), 2, 'A has both sales')

    # a phone with a wrong clock cannot override a later edit
    tok = await a.ev("st.settings.sync.token")
    far = int(time.time() * 1000) + 10 * 864e5
    api('/push', {'now': far, 'recs': [{'k': 'suppliers', 'id': 'clock', 'u': far, 'd': {'id': 'clock', 'name': 'wrong clock'}}]}, tok)
    time.sleep(0.05)
    now = int(time.time() * 1000)
    api('/push', {'now': now, 'recs': [{'k': 'suppliers', 'id': 'clock', 'u': now, 'd': {'id': 'clock', 'name': 'right'}}]}, tok)
    _, j = api('/pull?since=0', tok=tok)
    eq([r['d']['name'] for r in j['recs'] if r['id'] == 'clock'], ['right'], 'later edit wins despite a wrong clock')
    eq(api('/pull?since=0')[0], 401, 'no token, no data')


async def test_old_pin_upgrades(new):
    a = await new()
    await a.setup()
    await a.ev("(async()=>{st.staff.push({id:'o',t:1,name:'Nena',role:'owner',salt:'s',pin:await hashOld('1234','s'),active:true});await saveKV('staff')})()")
    await a.p.reload(); await a.wait(500)
    await a.p.click('#lock [data-who]')
    for d in '1234':
        await a.p.click(f'#lock [data-k="{d}"]'); await a.wait(40)
    await a.wait(900)
    eq(await a.ev("me()&&me().name"), 'Nena', 'old-style PIN still logs in')
    assert (await a.ev("st.staff[0].pin")).startswith('p2$'), 'and is upgraded'


async def test_hostile_text(new):
    """Text from imports, backups or another phone must never run as code."""
    a = await new()
    await a.p.goto(URL); await a.p.click('[data-setlang=tl]'); await a.p.fill('#setupName', X); await a.p.click('#setupForm button[type=submit]'); await a.wait(300)
    await a.ev("""async X=>{window.__X=X;
      st.suppliers.push({id:'s1',t:1,name:X,phone:X,note:X});
      st.mods.push({id:'m1',t:1,name:X,opts:[{id:'o1',name:X,price:500}]});
      st.products.push({id:'p1',t:1,name:X,emoji:X,cat:X,price:1000,cost:500,base:X,units:[{id:'u1',label:X,price:900,qty:2}],track:true,stock:0,low:5,barcode:X,mods:['m1'],sup:'s1',recipe:[],sold:0,vg:X,vgn:X,vn:X});
      st.products.push({id:'p2',t:2,name:X,emoji:X,cat:X,price:1200,cost:0,base:X,units:[],track:false,stock:0,low:0,barcode:'',mods:[],recipe:[],sold:0,vg:X,vgn:X,vn:X+'2'});
      st.settings.cats=[X,'Inumin'];
      await moveStock(P('p1'),20,'start',{note:X,reason:'other'});
      st.customers.push({id:'c1',t:1,name:X,phone:X,note:X,limit:0,pts0:500});
      st.settings.address=X;st.settings.phone=X;st.settings.footer=X;st.settings.loyalty={on:true,pct:5};
      for(const k of LISTS)await saveKV(k);await saveKV('settings');renderAll()}""", X)
    steps = ["go('sell')", "document.querySelector('#sellGrid [data-vg]').click()", "varPickSheet(window.__X)", "closeSheet();tapItem(P('p1'))", "closeSheet();addToCart(P('p1'),unitsOf(P('p1'))[1],1,[{id:'o1',name:window.__X,price:500}])",
             "order.cid='c1';order.note=window.__X;order.pay='utang';checkoutSheet()", "document.querySelector('#oDone').click()",
             "closeSheet();go('credit')", "custSheet('c1')", "closeSheet();go('items')", "itemForm(P('p1'))", "varSheet('p1')", "catSheet()", "closeSheet();itemsCat=window.__X;renderItems();itemForm(P('p1'))", "restockForm(P('p1'))", "adjustForm(P('p1'))",
             "countSheet()", "invHistSheet()", "valuationSheet()", "suppliersSheet()", "supView(SUP('s1'))", "ordersSheet()",
             "orderForm({sup:'s1',lines:[{pid:'p1',qty:2,cost:500}]})", "labelsSheet()", "modsSheet()", "modForm(st.mods[0])", "historySheet()",
             "receiptSheet(st.sales[0])", "refundSheet(st.sales[0])", "closeSheet();go('report')", "insightsSheet()", "closeSheet();go('more')", "settingsSheet()",
             "expensesSheet()", "kahaSheet()", "importSheet()", "ticketsSheet()", "syncSheet()", "staffSheet()",
             "closeSheet();go('sell');addToCart(P('p1'),unitsOf(P('p1'))[0]);saveTicket(window.__X).then(()=>{renderAll();ticketsSheet()})",
             "void tell(window.__X,window.__X)", "document.querySelector('#dlgY').click()", "void ask(window.__X)", "document.querySelector('#dlgN').click()",
             "(async()=>{st.staff.push({id:'o',t:1,name:window.__X,role:'owner',salt:'s',pin:await hashPin('1234','s'),pl:4,active:true});await saveKV('staff');setMe('o');renderAll();userSheet();staffSheet();timecardsSheet();lockNow()})()"]
    for s in steps:
        await a.ev(s); await a.wait(120)
    await a.wait(400)
    eq(await a.ev("window.__x||0"), 0, 'hostile text ran as code')
    # second line of defence: even raw injected markup must not run (content security policy)
    await a.ev("X=>{const d=document.createElement('div');d.innerHTML=X;document.body.appendChild(d)}", X); await a.wait(400)
    eq(await a.ev("window.__x||0"), 0, 'the content security policy did not block an inline handler')


async def test_navigation_and_layout(new):
    a = await new(width=320, height=640)
    await a.setup(lang='tl')
    await a.ev("""async()=>{const names=['Kape 3-in-1 Original Twin Pack','Lucky Me Pancit Canton Kalamansi','Bigas Sinandomeng','Sardinas 555 Tomato'];
      for(let i=0;i<4;i++){st.products.push({id:'p'+i,t:1,name:names[i],emoji:'🛒',cat:'Pagkain',price:1000+i*250,cost:800,base:'pc',units:i?[]:[{id:'u',label:'1 pack',price:9000,qty:10}],track:true,stock:0,low:5,sold:0,recipe:[]});await moveStock(P('p'+i),30,'start')}
      st.customers.push({id:'c1',t:1,name:'Aling Maria Dela Cruz',phone:'09171234567',limit:50000,note:''});await saveKV('products');await saveKV('customers');renderAll()}""")
    # back button: panel -> previous panel -> closed -> Sell tab -> stays in the app
    await a.ev("go('items')"); await a.p.click('[data-edit] >> nth=0'); await a.wait(150)
    await a.p.click('#itR'); await a.wait(150)
    assert await a.p.query_selector('#rsQ'), 'restock panel open'
    await a.p.go_back(); await a.wait(400)
    assert await a.p.query_selector('#itN'), 'back returns to the item panel'
    await a.p.go_back(); await a.wait(400)
    assert await a.ev("document.querySelector('#sheet').hidden"), 'back closes the panel'
    await a.p.go_back(); await a.wait(400)
    eq(await a.ev("tab"), 'sell', 'back returns to Sell')
    assert 'tinda' in a.p.url, 'still in the app'
    # a dialog is closed by back, without closing the panel under it
    await a.ev("go('items')"); await a.p.click('[data-edit] >> nth=0'); await a.wait(150); await a.p.click('#itDel'); await a.wait(200)
    assert not await a.ev("document.querySelector('#dlg').hidden"), 'delete asks first'
    await a.p.go_back(); await a.wait(400)
    assert await a.ev("document.querySelector('#dlg').hidden") and await a.p.query_selector('#itN'), 'back cancels the dialog only'
    eq(await a.ev("st.products.length"), 4, 'nothing was deleted')
    await a.p.keyboard.press('Escape'); await a.wait(200)
    assert await a.ev("document.querySelector('#sheet').hidden"), 'Escape closes'
    # layout at 320px: nothing wider than the screen, in the main screens and panels
    views = ["go('sell')", "tapItem(P('p0'))", "closeSheet();addToCart(P('p1'),unitsOf(P('p1'))[0]);checkoutSheet()", "payMore=true;checkoutSheet()",
             "document.querySelector('#oDone').click()", "closeSheet();go('items')", "toolsOpen=true;renderItems()", "itemForm(P('p1'))", "closeSheet();go('report')",
             "go('credit')", "custSheet('c1')", "closeSheet();go('more')", "staffSheet()", "importSheet()", "countSheet()", "labelsSheet()", "settingsSheet()", "insightsSheet()", "void ask('Sigurado ka ba na gusto mong burahin ang item na ito?')"]
    bad = []
    for v in views:
        await a.ev(v); await a.wait(150)
        r = await a.ev("""(()=>{const out=[];document.querySelectorAll('#view *,#sheetIn *,#dlg *,header *,nav *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width>0&&(r.right>innerWidth+1||r.left<-1)&&!e.closest('.chips'))out.push(e.tagName+'.'+e.className)});
          let clipped=[];document.querySelectorAll('#view button,#sheetIn button,#dlg button').forEach(b=>{if(b.scrollWidth>b.clientWidth+2&&b.clientWidth>0)clipped.push(b.textContent.trim().slice(0,30))});
          return{wide:document.documentElement.scrollWidth>innerWidth,out:out.slice(0,3),clipped:clipped.slice(0,3)}})()""")
        if r['wide'] or r['out'] or r['clipped']:
            bad.append((v[:40], r))
    await a.ev("document.querySelector('#dlgN').click();closeSheet()")
    assert not bad, f'layout problems: {bad}'
    # accessibility rules (WCAG A and AA) on the main screens and the checkout panel
    await a.p.add_script_tag(url='http://127.0.0.1:8000/axe.js')
    viol = {}
    for v in ['sell', 'items', 'report', 'credit', 'more']:
        await a.ev(f"go('{v}')")
        r = await a.ev("axe.run(document,{runOnly:['wcag2a','wcag2aa']}).then(r=>r.violations.map(v=>[v.id,v.nodes.length,v.nodes[0].html.slice(0,90)]))")
        if r: viol[v] = r
    await a.ev("go('sell');checkoutSheet()")
    r = await a.ev("axe.run(document.querySelector('#sheet'),{runOnly:['wcag2a','wcag2aa']}).then(r=>r.violations.map(v=>[v.id,v.nodes.length,v.nodes[0].html.slice(0,90)]))")
    if r: viol['checkout'] = r
    assert not viol, f'accessibility: {viol}'
    eq(await a.ev("[document.querySelector('#sheet').getAttribute('role'),document.querySelector('#sheet').getAttribute('aria-modal')]"), ['dialog', 'true'], 'panel is announced as a dialog')


async def test_big_store_speed(new):
    a = await new()
    await a.setup()
    await a.ev("""async()=>{for(let i=0;i<1500;i++)st.products.push({id:'p'+i,t:1,name:'Item '+i,emoji:'🛒',cat:'C'+(i%12),price:1000,cost:800,base:'pc',units:[],track:true,stock:50,low:5,sold:i%40,recipe:[]});
      const t=Date.now();for(let i=0;i<30000;i++)st.sales.push({id:'s'+i,t:t-i*60000,items:[{pid:'p'+(i%1500),name:'Item',label:'',qty:2,price:1000,cost:800,base:1,mv:[['p'+(i%1500),2]]}],sub:2000,disc:0,fee:0,total:2000,pay:'cash',recv:2000,change:0,dev:DEV});st.sales.sort((a,b)=>a.t-b.t)}""")
    t = await a.ev("""()=>{const T=f=>{const a=performance.now();f();return Math.round(performance.now()-a)};
      return{sell:T(()=>go('sell')),tap:T(()=>addToCart(P('p39'),unitsOf(P('p39'))[0])),report:T(()=>{repPeriod='all';go('report')}),tiles:document.querySelectorAll('#sellGrid .tile').length}}""")
    print('   timings (ms):', t)
    assert await a.ev("(go('sell'),document.querySelectorAll('#sellGrid [data-item]').length)") <= 120, 'the sell grid is capped'
    assert t['tap'] < 30 and t['sell'] < 400 and t['report'] < 1500, t


PUH = URL.replace('/tinda/', '/puhunan/')


async def backup_file(a, click_js="void doBackup()", password=""):
    """Makes a backup in Tinda and returns (file name, parsed file)."""
    async with a.p.expect_download() as d:
        await a.ev(click_js); await a.wait(200)
        await a.answer(password)
        if password:
            await a.answer(password)
    dl = await d.value
    return dl.suggested_filename, json.load(open(await dl.path()))


async def restore_file(a, data, tmpname):
    path = os.path.join('/tmp', tmpname)
    json.dump(data, open(path, 'w'))
    return path


async def test_backup_safety(new):
    """Backup reminder pop-up, status line, move-to-a-new-phone steps, and one backup file shared with Puhunan."""
    D = 864e5
    a = await new(pop=True)
    # Puhunan is used on the same phone: its records go into Tinda's backup
    await a.p.goto(PUH); await a.wait(300); await a.p.click('#sample'); await a.wait(300)
    await a.p.click('[data-act=back]'); await a.wait(500)
    await a.p.click('#safeBtns [data-sv="2"]'); await a.wait(150)  # Puhunan's own first notice: later
    await a.setup(lang='tl')
    await a.wait(1000)
    assert await a.ev("document.querySelector('#sheet').hidden"), 'no pop-up before there are records'
    assert not await a.p.query_selector('.bkst'), 'no status line before there are records'
    await a.add_item('Kape', 12, stock=50)
    await a.p.reload(); await a.wait(1200)
    assert await a.p.query_selector('#bpB'), 'first notice pops up once there are records'
    t = await a.ev("document.querySelector('#sheetIn').innerText")
    assert 'Mahalaga' in t and 'nasa phone na ito lang' in t and 'Puhunan at Tinda' in t, t[:300]
    await a.p.click('#bpL'); await a.wait(200)
    pr = await a.ev("bkPrefs()")
    assert pr.get('seen') and pr.get('snz', 0) > 0 and not pr.get('stop'), pr
    assert 'Wala pang backup' in await a.ev("document.querySelector('.bkst').innerText"), 'status line on Sell'
    await a.ev("go('credit')")
    assert 'utang' in await a.ev("document.querySelector('.bkst').innerText"), 'status line on the credit list mentions utang'
    await a.ev("go('sell')")
    # due again after 3 days with sales; not over an unfinished sale
    for _ in range(3):
        await a.sell(['Kape']); await a.p.click('[data-recv]'); await a.p.click('#oDone'); await a.wait(300)
    await a.ev("D=>{bkSetPrefs({seen:Date.now()-4*D,snz:0})}", D)
    await a.ev("closeSheet();addToCart(P(st.products[0].id),unitsOf(st.products[0])[0]);bkCheck()"); await a.wait(200)
    assert await a.ev("document.querySelector('#sheet').hidden"), 'no pop-up over an unfinished sale'
    await a.ev("unloadCart();renderAll();bkCheck()"); await a.wait(200)
    assert await a.p.query_selector('#bpB'), 'reminder pops up when due'
    await a.p.check('#bpStop'); await a.p.click('#bpL'); await a.wait(200)
    await a.ev("bkSetPrefs({snz:0});bkCheck()"); await a.wait(200)
    assert await a.ev("document.querySelector('#sheet').hidden"), 'ticked: no more pop-ups'
    assert await a.p.query_selector('.bkst'), 'ticked: status line still shown'
    await a.p.click('.bkst [data-act=bkWhy]'); await a.wait(200)
    assert await a.ev("document.querySelector('#bpStop').checked"), 'Why? opens the notice, box still ticked'
    await a.p.click('#bpM'); await a.wait(200)
    t = await a.ev("document.querySelector('#sheetIn').innerText")
    assert 'lumipat' in t.lower() and 'I-restore' in t, t[:200]
    await a.p.go_back(); await a.wait(400)
    assert await a.p.query_selector('#bpB'), 'back returns from the move steps to the notice'
    await a.ev("closeSheet()")
    # one backup file with Tinda and Puhunan
    name, f = await backup_file(a)
    assert name.startswith('asenso-backup-') and f['app'] == 'dunong-asenso' and f['from'] == 'tinda', name
    assert len(f['tinda']['products']) == 1 and len(f['tinda']['sales']) == 3 and len(f['puhunan']['prods']) == 1, 'both apps in the file'
    assert 'sync' not in f['tinda']['settings'], 'no sync secrets in the file'
    assert await a.ev("JSON.parse(localStorage.getItem('asenso-bk')).parts.sort().join()") == 'puhunan,tinda'
    assert 'ngayon' in await a.ev("renderAll(),document.querySelector('.bkst').innerText"), 'status line after backup'
    # Puhunan counts it as its own backup
    await a.p.goto(PUH); await a.wait(800)
    m = await a.ev("PUHUNAN.state().meta")
    assert m['changes'] == '0' and m['bkAt'], m
    # Puhunan's backup holds Tinda too, with an optional password
    await a.p.click('#tab-o')
    async with a.p.expect_download() as d:
        await a.p.click('#bk'); await a.wait(400)
        assert 'Tinda' in await a.p.inner_text('#safeBody'), 'asks about a password because Tinda records are included'
        await a.p.fill('#pw1', 'lihim'); await a.p.fill('#pw2', 'lihim'); await a.p.click('#safeBtns [data-sv="0"]')
    locked = json.load(open(await (await d.value).path()))
    assert locked.get('enc') == 1 and locked['app'] == 'dunong-asenso' and 'Kape' not in json.dumps(locked), 'locked file'
    assert await a.ev("(async()=>{const d=await AsensoSafe.unlock(arguments[0],'lihim');return d.tinda.products.length+','+d.puhunan.prods.length})()".replace('arguments[0]', json.dumps(locked))) == '1,1'
    # reading Tinda from Puhunan never creates Tinda's database on a phone without Tinda
    b = await new()
    await b.p.goto(PUH); await b.wait(300)
    assert await b.ev("AsensoSafe.readTinda().then(t=>t===null)"), 'no Tinda records'
    assert await b.ev("indexedDB.databases?indexedDB.databases().then(l=>!l.some(x=>x.name==='dunong-tinda')):true"), 'Tinda database not created'
    # new phone: restore the locked file in Tinda brings back Tinda and, when asked, Puhunan
    path = await restore_file(b, locked, 'asenso-locked.json')
    await b.p.goto(URL); await b.wait(300)
    await b.p.click('[data-setlang=en]')
    await b.ev("doRestore()"); await b.p.set_input_files('#fileIn', path); await b.wait(300)
    await b.answer('lihim'); await b.wait(200)
    await b.yes(); await b.wait(800)
    assert 'Puhunan' in await b.ev("document.querySelector('#dlgT').textContent"), 'asks to restore Puhunan too'
    await b.yes(); await b.wait(300)
    assert await b.ev("st.products.length") == 1 and await b.ev("st.sales.length") == 3
    await b.p.goto(PUH); await b.wait(500)
    assert await b.ev("PUHUNAN.state().prods.length") == 1, 'Puhunan restored from Tinda'
    # an older Tinda-only file still restores; a Puhunan-only file is offered to Puhunan
    c = await new()
    old = dict(f['tinda']); path = await restore_file(c, old, 'tinda-old.json')
    await c.p.goto(URL); await c.wait(300)
    await c.ev("doRestore()"); await c.p.set_input_files('#fileIn', path); await c.wait(300)
    await c.yes(); await c.wait(800)
    assert await c.ev("st.sales.length") == 3, 'older Tinda backup restores'
    path = await restore_file(c, f['puhunan'], 'puhunan-old.json')
    await c.ev("doRestore()"); await c.p.set_input_files('#fileIn', path); await c.wait(300)
    assert 'Puhunan' in await c.ev("document.querySelector('#dlgT').textContent"), 'Puhunan-only file offered to Puhunan'
    await c.yes(); await c.wait(200)
    assert await c.ev("JSON.parse(localStorage.getItem('puhunan-v1')).prods.length") == 1 and await c.ev("st.sales.length") == 3
    # cashiers cannot back up, so they get no pop-up or status line
    await a.p.goto(URL); await a.wait(500)
    assert await a.ev("can('staff')")
    # layout at 320px and accessibility of the notice and the move steps
    s = await new(width=320, height=640, pop=True)
    await s.setup(lang='tl'); await s.add_item('Sardinas', 25)
    for js in ["bkPopSheet('first')", "moveSheet()"]:
        await s.ev(js); await s.wait(200)
        r = await s.ev("({wide:document.documentElement.scrollWidth>innerWidth,clip:[...document.querySelectorAll('#sheetIn button')].filter(b=>b.scrollWidth>b.clientWidth+2).length})")
        assert not r['wide'] and not r['clip'], (js, r)
    await s.p.add_script_tag(url='http://127.0.0.1:8000/axe.js')
    for js in ["bkPopSheet('first')", "moveSheet()", "closeSheet();go('credit')"]:
        await s.ev(js); await s.wait(200)
        r = await s.ev("axe.run(document,{runOnly:['wcag2a','wcag2aa']}).then(r=>r.violations.map(v=>[v.id,v.nodes.length,v.nodes[0].html.slice(0,90)]))")
        assert not r, (js, r)


async def test_puhunan_link(new):
    """Live link: a Tinda item linked to a Puhunan product follows its cost and price on the same phone and browser."""
    a = await new()
    await a.p.goto(PUH)
    await a.ev("localStorage.setItem('puhunan-v1',JSON.stringify({meta:{seen:'1',nopop:'1'}}))")
    await a.p.reload(); await a.wait(300)
    await a.p.click('#sample'); await a.wait(300)
    feed = await a.ev("JSON.parse(localStorage.getItem('asenso-link'))")
    assert len(feed['items']) == 1 and feed['items'][0]['price'] == 9900 and feed['items'][0]['cost'] == 6156, feed
    name = feed['items'][0]['name']
    await a.setup()
    await a.add_item(name + ' (4 pcs)', 95, 60)  # as made by the old CSV import
    await a.add_item('Kape', 12, 8)
    # the same-name item is picked; saving links it and copies Puhunan's cost and price
    await a.ev("closeSheet();go('more')"); await a.p.click('[data-act=pzlink]'); await a.wait(150)
    assert await a.p.input_value('[data-pz="0"]') == await a.pid(name + ' (4 pcs)'), 'same-name item picked'
    await a.p.click('#pzGo'); await a.wait(300)
    p = await a.ev("st.products.find(x=>x.pz)")
    assert p and p['price'] == 9900 and p['cost'] == 6156, p
    assert await a.ev("P(st.products.find(x=>x.name==='Kape').id).pz") is None, 'other items stay unlinked'
    # live: Puhunan open in another tab changes the price, and Tinda follows without a reload
    pu = await a.p.context.new_page()
    await pu.goto(PUH); await pu.wait_for_timeout(300)
    await pu.evaluate("PUHUNAN.state().prods[0].price='120';PUHUNAN.linkFeed()")
    await a.wait(500)
    assert await a.ev("st.products.find(x=>x.pz).price") == 12000, 'price followed Puhunan live'
    await pu.close()
    # the item form shows the link; a followed value cannot be typed over, and price following can be turned off
    await a.ev("closeSheet();go('items')")
    assert '🔗' in await a.p.inner_text('#view')
    await a.p.click('[data-edit="%s"]' % p['id']); await a.wait(150)
    assert await a.ev("document.getElementById('itP').readOnly&&document.getElementById('itK').readOnly")
    await a.p.uncheck('#itZP'); await a.p.fill('#itP', '125'); await a.p.click('#itSave'); await a.wait(250)
    # Puhunan changes again while Tinda is closed: on opening, the cost follows and the own price stays
    await a.p.goto(PUH); await a.wait(300)
    await a.ev("PUHUNAN.state().ings[0].price=String(+PUHUNAN.state().ings[0].price*3);PUHUNAN.state().prods[0].price='130';PUHUNAN.linkFeed()")
    cost = await a.ev("JSON.parse(localStorage.getItem('asenso-link')).items[0].cost")
    await a.p.goto(URL); await a.wait(500)
    q = await a.ev("st.products.find(x=>x.pz)")
    assert q['price'] == 12500 and q['cost'] == cost and q['pz']['p'] is False, q
    # an older Puhunan list (as on a synced phone with an older copy) never puts back old values
    await a.ev("(()=>{const f=JSON.parse(localStorage.getItem('asenso-link'));f.at=1;f.items[0].cost=1;localStorage.setItem('asenso-link',JSON.stringify(f))})()")
    await a.ev("pzApply()"); await a.wait(100)
    assert await a.ev("st.products.find(x=>x.pz).cost") == cost, 'older list ignored'
    # a Puhunan product can be added as a new item, and a link can be removed
    await a.ev("go('more')"); await a.p.click('[data-act=pzlink]'); await a.wait(150)
    await a.p.select_option('[data-pz="0"]', '+'); await a.p.click('#pzGo'); await a.wait(300)
    assert await a.ev("st.products.filter(x=>x.pz).length") == 1, 'one item per Puhunan product'
    n = await a.ev("st.products.find(x=>x.pz)")
    assert n['id'] != p['id'] and n['base'] == 'pack' and n['cat'] == 'Puhunan' and n['price'] == 13000, n
    # layout at 320px
    await a.p.set_viewport_size({'width': 320, 'height': 700})
    await a.ev("go('more')"); await a.p.click('[data-act=pzlink]'); await a.wait(150)
    assert await a.ev("document.documentElement.scrollWidth") <= 320


async def test_variants_and_categories(new):
    """Variants of one item (own price and stock, one tile in Sell) and the owner's own categories with a filter."""
    a = await new()
    await a.setup()
    await a.add_item('Halo-Halo', 65, 30, 20)
    hid = await a.pid('Halo-Halo')
    # the item becomes the first variant; two more are added in the variants table
    await a.ev("id=>{closeSheet();go('items');itemForm(P(id))}", hid)
    await a.p.click('#itVA'); await a.wait(250)
    await a.p.fill('[data-vr="0"] [data-vf=vn]', 'Buko Pandan')
    await a.p.click('#vsA'); await a.p.fill('[data-vr="1"] [data-vf=vn]', 'Ube'); await a.p.fill('[data-vr="1"] [data-vf=price]', '70'); await a.p.fill('[data-vr="1"] [data-vf=stock]', '10')
    await a.p.click('#vsA'); await a.p.fill('[data-vr="2"] [data-vf=vn]', 'Choco'); await a.p.fill('[data-vr="2"] [data-vf=price]', '68')
    # a variant needs a name, and two variants cannot share one
    await a.p.click('#vsA'); await a.p.fill('[data-vr="3"] [data-vf=price]', '60'); await a.p.click('#vsS'); await a.wait(200)
    eq(await a.ev("st.products.length"), 1, 'nameless variant not saved')
    await a.p.fill('[data-vr="3"] [data-vf=vn]', 'ube'); await a.p.click('#vsS'); await a.wait(200)
    eq(await a.ev("st.products.length"), 1, 'same-name variant not saved')
    await a.p.click('[data-vx="3"]')
    await a.p.click('#vsS'); await a.wait(300)
    eq(await a.ev("st.products.map(p=>[p.name,p.vgn,p.vn,p.price,p.track,p.stock])"),
       [['Halo-Halo – Buko Pandan', 'Halo-Halo', 'Buko Pandan', 6500, True, 20], ['Halo-Halo – Ube', 'Halo-Halo', 'Ube', 7000, True, 10], ['Halo-Halo – Choco', 'Halo-Halo', 'Choco', 6800, True, 0]], 'variants')
    eq(await a.ev("new Set(st.products.map(p=>p.vg)).size"), 1, 'one group')
    eq(await a.ev("id=>P(id).vn", hid), 'Buko Pandan', 'the item kept its record (and its history)')
    # Sell: one tile; tapping it asks which one, and only that variant's stock goes down
    await a.ev("closeSheet();go('sell')")
    eq(await a.ev("document.querySelectorAll('#sellGrid [data-vg]').length"), 1, 'one tile for the variants')
    eq(await a.ev("document.querySelectorAll('#sellGrid [data-item]').length"), 0, 'no separate tiles')
    await a.p.click('#sellGrid [data-vg]'); await a.wait(150)
    await a.p.click('[data-vpick]:has-text("Ube")'); await a.wait(150)
    eq(await a.ev("cart.map(c=>[c.name,c.price,c.g])"), [['Halo-Halo – Ube', 7000, 'Halo-Halo']], 'cart')
    eq(await a.ev("document.querySelector('#sellGrid [data-vg] .qn').textContent"), '1', 'count on the tile')
    await a.p.click('#cartBtn'); await a.wait(150)
    if await a.p.query_selector('#soS'):
        await a.p.fill('#soS', '500'); await a.p.click('#soGo'); await a.wait(200)
    await a.p.click('#oDone'); await a.wait(400)
    eq(await a.ev("st.products.map(p=>p.stock)"), [20, 9, 0], 'only Ube stock went down')
    eq(await a.ev("st.sales[0].items[0].g"), 'Halo-Halo', 'the sale keeps the item name')
    await a.ev("closeSheet();sellQ='ube';renderSell()")
    eq(await a.ev("[...document.querySelectorAll('#sellGrid [data-item] .nm')].map(t=>t.textContent)"), ['Halo-Halo – Ube'], 'search finds the variant')
    await a.ev("sellQ='';renderSell()")
    # Report: best sellers by variant or by item
    await a.ev("closeSheet();repPeriod='today';go('report')")
    assert 'Halo-Halo – Ube ×1' in await a.p.inner_text('#view')
    await a.p.click('[data-rby=i]'); await a.wait(100)
    assert 'Halo-Halo ×1' in await a.p.inner_text('#view')
    # the item name is shared: renaming it in one variant renames them all
    await a.ev("id=>{go('items');itemForm(P(id))}", await a.pid('Halo-Halo – Ube'))
    eq(await a.ev("[...document.querySelectorAll('[data-vsib]')].map(b=>b.textContent)"), ['Buko Pandan', 'Ube', 'Choco'], 'variant chips')
    await a.p.fill('#itN', 'Halo-halo Special'); await a.p.click('#itSave'); await a.wait(250)
    eq(await a.ev("st.products.map(p=>p.name)"), ['Halo-halo Special – Buko Pandan', 'Halo-halo Special – Ube', 'Halo-halo Special – Choco'], 'item name shared')
    # Items: one row for the item and its variants under it
    await a.ev("closeSheet();go('items')")
    eq(await a.ev("[document.querySelectorAll('#view [data-vgrp]').length,document.querySelectorAll('#view .li.sub').length]"), [1, 3], 'item with its variants')
    # an item you already have can be brought in as a variant, with its sales and stock
    await a.add_item('Halo-halo Special Mango', 75)
    mid = await a.pid('Halo-halo Special Mango')
    await a.ev("closeSheet();go('items')"); await a.p.click('#view [data-vgrp]'); await a.wait(150)
    await a.p.select_option('#vsX', mid); await a.wait(100)
    eq(await a.p.input_value('[data-vr="3"] [data-vf=vn]'), 'Mango', 'variant name guessed')
    await a.p.click('#vsS'); await a.wait(300)
    eq(await a.ev("id=>[P(id).name,P(id).vg===st.products[0].vg]", mid), ['Halo-halo Special – Mango', True], 'brought in')
    # a variant can become a separate item again
    await a.ev("id=>{closeSheet();itemForm(P(id))}", mid); await a.p.click('#itVX'); await a.yes(); await a.wait(200)
    eq(await a.ev("id=>[P(id).name,!!P(id).vg]", mid), ['Halo-halo Special – Mango', False], 'separate again')

    # categories: a new one from the item form
    await a.ev("closeSheet();itemForm()"); await a.p.fill('#itN', 'Leche Flan'); await a.p.fill('#itP', '50'); await a.p.uncheck('#itT')
    await a.p.select_option('#itC', '__new'); await a.answer('Panghimagas')
    eq(await a.p.input_value('#itC'), 'Panghimagas', 'new category picked')
    await a.p.click('#itSave'); await a.wait(250)
    lid = await a.pid('Leche Flan')
    eq(await a.ev("id=>P(id).cat", lid), 'Panghimagas', 'item category')
    # filter Items by category
    await a.ev("closeSheet();go('items')")
    await a.p.click('[data-icat="Panghimagas"]'); await a.wait(100)
    eq(await a.ev("[...document.querySelectorAll('#view [data-edit]')].map(b=>b.dataset.edit)"), [lid], 'filtered by category')
    await a.p.click('[data-icat="__none"]'); await a.wait(100)
    eq(await a.ev("document.querySelectorAll('#view [data-edit]').length"), await a.ev("st.products.filter(p=>!p.cat).length"), 'items with no category')
    assert await a.ev("st.products.filter(p=>!p.cat).length") >= 4
    # Sell chips follow the owner's categories
    await a.ev("go('sell')")
    assert 'Panghimagas' in await a.ev("[...document.querySelectorAll('#sellChips [data-cat]')].map(b=>b.dataset.cat)")
    # Edit categories: rename, join into another, delete, move up, add
    await a.ev("go('items')"); await a.p.click('[data-act=cats]'); await a.wait(150)
    await a.p.click('[data-cr="%d"]' % await a.ev("catList().indexOf('Panghimagas')")); await a.answer('Dessert'); await a.wait(200)
    eq(await a.ev("id=>[P(id).cat,catList().includes('Panghimagas')]", lid), ['Dessert', False], 'renamed')
    await a.p.click('[data-cr="%d"]' % await a.ev("catList().indexOf('Dessert')")); await a.answer('snacks'); await a.yes(); await a.wait(200)
    eq(await a.ev("id=>[P(id).cat,catList().includes('Dessert')]", lid), ['Snacks', False], 'joined')
    await a.p.click('[data-cd="%d"]' % await a.ev("catList().indexOf('Snacks')")); await a.yes(); await a.wait(200)
    eq(await a.ev("id=>[P(id).cat,catList().includes('Snacks'),!!P(id)]", lid), ['', False, True], 'deleted, item kept')
    first = await a.ev("catList().slice(0,2)")
    await a.p.click('[data-cu="1"]'); await a.wait(150)
    eq(await a.ev("catList().slice(0,2)"), [first[1], first[0]], 'moved up')
    await a.p.click('#caAdd'); await a.answer('Frozen'); await a.wait(150)
    assert await a.ev("catList().includes('Frozen')"), 'added'
    # CSV with a Variant column groups the rows of one name
    csv = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_variants.csv')
    with open(csv, 'w', encoding='utf-8') as f:
        f.write('Name,Variant,Category,Price,Cost,Stock\nMilk Tea,Wintermelon,Inumin,49,20,\nMilk Tea,Okinawa,Inumin,55,22,\nTubig,,Inumin,15,8,\n')
    try:
        await a.ev("closeSheet();importSheet()"); await a.p.set_input_files('#imF', csv); await a.wait(400)
        await a.p.click('#ipGo'); await a.wait(400)
    finally:
        os.remove(csv)
    eq(await a.ev("st.products.filter(p=>p.vgn==='Milk Tea').map(p=>[p.name,p.vn,p.price])"), [['Milk Tea – Wintermelon', 'Wintermelon', 4900], ['Milk Tea – Okinawa', 'Okinawa', 5500]], 'CSV variants')
    assert await a.ev("!st.products.find(p=>p.name==='Tubig').vg")
    # layout at 320px
    await a.p.set_viewport_size({'width': 320, 'height': 700})
    await a.ev("closeSheet();go('items')"); await a.p.click('#view [data-vgrp]'); await a.wait(150)
    assert await a.ev("document.documentElement.scrollWidth") <= 320
    await a.ev("closeSheet();catSheet()"); await a.wait(100)
    assert await a.ev("document.documentElement.scrollWidth") <= 320


async def test_change_picture_after_save(new):
    """The picture (emoji) of an item can be changed after the item is saved, for one item and for an item with variants."""
    a = await new()
    await a.setup()

    async def pick(e, where='#itE'):
        sel = '%s button:text-is("%s")' % (where, e)
        diag = await a.ev("""s=>{const b=document.querySelector(s.split(' ')[0]);if(!b)return 'no grid';const x=[...b.querySelectorAll('button')].find(z=>z.textContent===s.split('"')[1]);if(!x)return 'no button';x.scrollIntoView({block:'center'});const r=x.getBoundingClientRect();const t=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return JSON.stringify({r:[r.x,r.y,r.width,r.height],top:t?(t.tagName+'#'+t.id+'.'+t.className+':'+(t.textContent||'').slice(0,30)):null,same:t===x})}""", sel)
        try:
            await a.p.click(sel, timeout=4000); await a.wait(100)
        except Exception as ex:
            raise AssertionError('cannot tap %s: %s | %s' % (e, diag, str(ex).replace(chr(10), ' ')[:400]))
        eq(await a.ev("w=>document.querySelector(w+' [aria-pressed=true]').textContent", where), e, 'picked ' + e)

    async def items_row(pid):
        await a.ev("closeSheet();go('items')"); await a.wait(100)
        await a.p.click('#view [data-edit="%s"]' % pid); await a.wait(200)

    # one item, opened from its row in Items, changed twice, and kept after the app is opened again
    await a.add_item('Kape', 10, 8, 50)
    kid = await a.pid('Kape')
    await items_row(kid); await pick('☕'); await a.p.click('#itSave'); await a.wait(250)
    eq(await a.ev("id=>P(id).emoji", kid), '☕', 'first change')
    await items_row(kid)
    eq(await a.ev("document.querySelector('#itE [aria-pressed=true]').textContent"), '☕', 'form shows the saved picture')
    await pick('🍵'); await a.p.click('#itSave'); await a.wait(250)
    eq(await a.ev("id=>P(id).emoji", kid), '🍵', 'second change')
    await a.ev("closeSheet();go('sell')")
    eq(await a.ev("id=>document.querySelector('#sellGrid [data-item=\"'+id+'\"] .em').textContent", kid), '🍵', 'Sell tile')
    await a.p.reload(); await a.wait(600)
    eq(await a.ev("id=>P(id).emoji", kid), '🍵', 'kept after opening again')

    # an item with variants: the picture is shared, and can be changed from a variant or from the Variants panel
    await a.add_item('Halo-Halo', 65, 30, 20)
    hid = await a.pid('Halo-Halo')
    await items_row(hid); await pick('🍧' if await a.ev("EMOJIS.includes('🍧')") else '🍦')
    await a.p.click('#itVA'); await a.wait(250)
    await a.p.fill('[data-vr="0"] [data-vf=vn]', 'Ube')
    await a.p.click('#vsA'); await a.p.fill('[data-vr="1"] [data-vf=vn]', 'Choco'); await a.p.fill('[data-vr="1"] [data-vf=price]', '68')
    await a.p.click('#vsS'); await a.wait(300)
    first = await a.ev("id=>P(id).emoji", hid)
    eq(await a.ev("st.products.filter(p=>p.vg).map(p=>p.emoji)"), [first, first], 'variants share the picture')
    # from a variant's own form
    await a.ev("closeSheet();go('items')"); await a.wait(100)
    cid = await a.pid('Halo-Halo – Choco')
    await a.p.click('#view [data-edit="%s"]' % cid); await a.wait(200)
    await pick('🍰'); await a.p.click('#itSave'); await a.wait(250)
    eq(await a.ev("st.products.filter(p=>p.vg).map(p=>p.emoji)"), ['🍰', '🍰'], 'changed from a variant')
    await a.ev("closeSheet();go('items')"); await a.wait(100)
    eq(await a.ev("document.querySelector('#view [data-vgrp] .em').textContent"), '🍰', 'Items row of the item')
    await a.ev("go('sell')")
    eq(await a.ev("document.querySelector('#sellGrid [data-vg] .em').textContent"), '🍰', 'Sell tile of the item')
    # from the Variants panel (the item's own row in Items)
    await a.ev("go('items')"); await a.wait(100)
    await a.p.click('#view [data-vgrp]'); await a.wait(200)
    await pick('🍮', '#vsE'); await a.p.click('#vsS'); await a.wait(300)
    eq(await a.ev("st.products.filter(p=>p.vg).map(p=>p.emoji)"), ['🍮', '🍮'], 'changed from the Variants panel')
    await a.p.reload(); await a.wait(600)
    eq(await a.ev("st.products.filter(p=>p.vg).map(p=>p.emoji)"), ['🍮', '🍮'], 'variants kept after opening again')


async def test_items_sorted_az(new):
    """Items show A to Z by name in Items, in Sell (unless the owner picks best sellers first) and in the item pickers."""
    a = await new()
    await a.setup()
    for n in ['Zesto', 'banana cue', 'Item 10', 'Coke', 'Item 2']:
        await a.add_item(n, 20)
    await a.ev("""()=>{const t=Date.now();[['Ube',1],['Buko Pandan',2]].forEach(([v,k])=>st.products.push({id:'hh'+k,t:t+k,name:'Halo-Halo – '+v,vg:'g1',vgn:'Halo-Halo',vn:v,emoji:'🍧',cat:'Panghimagas',price:6500,cost:3000,base:'pc',units:[],track:false,stock:0,low:0,sold:0,recipe:[]}));
      const P2=n=>st.products.find(p=>p.name===n);P2('Zesto').cat='Inumin';P2('Coke').cat='Inumin';P2('banana cue').cat='Snacks';P2('Zesto').sold=9;P2('Item 10').sold=5}""")
    names = "sel=>[...document.querySelectorAll(sel)].map(b=>P(b.dataset.edit||b.dataset.item).name)"
    tiles = "[...document.querySelectorAll('#sellGrid [data-item] .nm, #sellGrid [data-vg] .nm')].map(t=>t.textContent)"
    # Items: A to Z across all categories, variants together in the order they were added
    await a.ev("closeSheet();itemsCat='';go('items')")
    eq(await a.ev(names, '#view [data-edit]'), ['banana cue', 'Coke', 'Halo-Halo – Ube', 'Halo-Halo – Buko Pandan', 'Item 2', 'Item 10', 'Zesto'], 'Items A to Z')
    await a.p.click('[data-icat="Inumin"]'); await a.wait(100)
    eq(await a.ev(names, '#view [data-edit]'), ['Coke', 'Zesto'], 'Items A to Z in a category')
    # Sell: A to Z by default, even when some items sold more
    await a.ev("go('sell')")
    eq(await a.ev(tiles), ['banana cue', 'Coke', 'Halo-Halo', 'Item 2', 'Item 10', 'Zesto'], 'Sell A to Z')
    await a.ev("sellCat='Inumin';renderSell()")
    eq(await a.ev(tiles), ['Coke', 'Zesto'], 'Sell A to Z in a category')
    await a.ev("sellCat='';renderSell()")
    # the owner can switch Sell to best sellers first, and back
    await a.p.click('#sellSort'); await a.wait(100)
    eq(await a.ev(tiles), ['Zesto', 'Item 10', 'banana cue', 'Coke', 'Halo-Halo', 'Item 2'], 'best sellers first')
    assert 'best sellers' in await a.p.inner_text('#sellSort')
    await a.p.click('#sellSort'); await a.wait(100)
    eq(await a.ev(tiles), ['banana cue', 'Coke', 'Halo-Halo', 'Item 2', 'Item 10', 'Zesto'], 'back to A to Z')
    # pickers that list items
    await a.ev("closeSheet();labelsSheet()"); await a.wait(150)
    eq(await a.ev("[...document.querySelectorAll('#lbL [data-lb]')].map(i=>P(i.dataset.lb).name)"),
       ['banana cue', 'Coke', 'Halo-Halo – Buko Pandan', 'Halo-Halo – Ube', 'Item 2', 'Item 10', 'Zesto'], 'labels picker A to Z')
    # the choice stays after the app is opened again
    await a.ev("closeSheet();go('sell')"); await a.p.click('#sellSort'); await a.wait(100)
    await a.p.reload(); await a.wait(600)
    await a.ev("closeSheet();go('sell')")
    assert 'best sellers' in await a.p.inner_text('#sellSort'), 'choice kept'


async def test_sheet_drag_keeps_entry(new):
    """Dragging to select text in a panel and letting go outside it keeps the panel open; a tap outside asks first when something was typed."""
    for w, h in [(1280, 800), (400, 820)]:
        a = await new(w, h)
        await a.setup()
        await a.ev("closeSheet();itemForm()"); await a.wait(150)
        await a.p.fill('#itN', 'Halo-Halo Special'); await a.p.fill('#itP', '85')
        box = await a.p.locator('#itN').bounding_box()
        inner = await a.p.locator('#sheetIn').bounding_box()
        # press inside the name, drag up past the panel's top edge onto the dark area, let go
        await a.p.mouse.move(box['x'] + box['width'] - 6, box['y'] + box['height'] / 2)
        await a.p.mouse.down()
        await a.p.mouse.move(box['x'] + 10, box['y'] + box['height'] / 2, steps=5)
        await a.p.mouse.move(8, max(2, inner['y'] - 10), steps=5)
        await a.p.mouse.up(); await a.wait(150)
        assert await a.ev("!$('#sheet').hidden"), f'panel stays open after a drag ({w}px)'
        eq(await a.p.input_value('#itN'), 'Halo-Halo Special', 'entry kept after a drag')
        assert await a.ev("$('#dlg').hidden"), 'no question after a drag'
        # a plain tap outside, after typing, asks first; Keep editing keeps it all
        await a.p.mouse.click(8, max(2, inner['y'] - 10)); await a.wait(150)
        assert not await a.ev("$('#dlg').hidden"), 'asks before closing a typed entry'
        await a.no()
        assert await a.ev("!$('#sheet').hidden"), 'Keep editing keeps the panel'
        eq(await a.p.input_value('#itP'), '85', 'price kept')
        # Escape asks too
        await a.p.keyboard.press('Escape'); await a.wait(150)
        assert not await a.ev("$('#dlg').hidden"), 'Escape asks before closing a typed entry'
        await a.no()
        assert await a.ev("!$('#sheet').hidden"), 'still open after Escape and Keep editing'
        # Close really closes, and nothing was saved
        await a.p.mouse.click(8, max(2, inner['y'] - 10)); await a.wait(150)
        await a.yes()
        assert await a.ev("$('#sheet').hidden"), 'Close closes the panel'
        eq(await a.ev("st.products.length"), 0, 'nothing saved')
        # a panel with nothing typed closes on a tap outside without a question
        await a.ev("itemForm()"); await a.wait(150)
        await a.p.mouse.click(8, max(2, inner['y'] - 10)); await a.wait(150)
        assert await a.ev("$('#sheet').hidden && $('#dlg').hidden"), 'untouched panel closes at once'


TESTS = [test_selling_and_stock, test_extras, test_staff_and_sync, test_old_pin_upgrades, test_hostile_text, test_navigation_and_layout, test_big_store_speed, test_backup_safety, test_puhunan_link, test_variants_and_categories, test_change_picture_after_save, test_items_sorted_az, test_sheet_drag_keeps_entry]


async def main():
    only = sys.argv[1:]
    failed = 0
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        for t in TESTS:
            if only and not any(o in t.__name__ for o in only):
                continue
            phones = []

            async def new(width=400, height=820, pop=False):
                ctx = await browser.new_context(viewport={'width': width, 'height': height}, has_touch=True, accept_downloads=True)
                if not pop:  # the backup pop-up is tested in test_backup_safety; elsewhere it starts seen and turned off
                    await ctx.add_init_script("try{if(!localStorage.getItem('tinda-bkpop'))localStorage.setItem('tinda-bkpop',JSON.stringify({seen:1,stop:true}))}catch(e){}")
                ph = Phone(await ctx.new_page(), 'ABCDEF'[len(phones)]); phones.append(ph); return ph
            try:
                await t(new)
                errs = [f'{ph.name}: {e}' for ph in phones for e in ph.errors]
                assert not errs, errs
                print('PASS', t.__name__)
            except Exception as e:
                failed += 1
                at = [f.lineno for f in traceback.extract_tb(e.__traceback__) if f.filename == __file__]
                print('FAIL', t.__name__, '-', str(e).split('\n')[0][:600], '(line %s)' % at[-1] if at else '')
                if os.environ.get('TRACE'): traceback.print_exc()
            for ph in phones:
                await ph.p.context.close()
        await browser.close()
    sys.exit(1 if failed else 0)

asyncio.run(main())
