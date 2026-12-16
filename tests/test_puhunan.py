"""Browser tests for Puhunan (/puhunan/). Run: tests/run_puhunan.sh
Needs python3 with playwright, and Chrome or Playwright's Chromium."""
import asyncio, json, os, sys, tempfile
from playwright.async_api import async_playwright

BASE = os.environ.get('BASE', 'http://127.0.0.1:8001')
AXE = os.environ.get('AXE', '')
ONLY = sys.argv[1] if len(sys.argv) > 1 else ''
fails = []

def check(cond, msg):
    if not cond:
        fails.append(msg); print('  FAIL', msg)

async def fresh(ctx, pop=False):
    """A new page with empty records. Unless pop is True, the backup pop-up is marked as seen and turned off,
    so tests about other things are not interrupted by it (t_safe tests the pop-up itself)."""
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('dialog', lambda d: (errs.append('native dialog: ' + d.message), asyncio.ensure_future(d.dismiss())))
    await pg.route('**/*', lambda r: r.abort() if ('cloudflareinsights' in r.request.url or 'fonts.g' in r.request.url) else r.continue_())
    await pg.goto(BASE + '/puhunan/')
    await pg.evaluate("localStorage.clear()")
    if not pop:
        await pg.evaluate("""localStorage.setItem('puhunan-v1',JSON.stringify({meta:{seen:'1',nopop:'1'}}))""")
    await pg.reload()
    pg.errs = errs
    return pg

async def t_units(ctx):
    pg = await fresh(ctx)
    r = await pg.evaluate("""()=>{const P=PUHUNAN;return {
      a:[P.amt('1 1/2'),P.amt('3/4'),P.amt('1½'),P.amt('¾'),P.amt('2,5'),P.amt('x')],
      flour:P.lineCost({qty:'1',unit:'kg',price:'60',gc:'120'},2.25,'tasa'),
      tsp:P.convert({qty:'100',unit:'g',gc:'288'},1,'kutsarita'),
      egg:P.lineCost({qty:'1',unit:'tray',price:'240',gp:'50'},100,'g'),
      evapg:P.convert({qty:'370',unit:'ml',gc:'226'},113,'g'),
      can:P.lineCost({qty:'390',unit:'g',price:'62'},0.5,'pk'),
      noDensity:P.convert({qty:'1',unit:'kg'},1,'tasa'),
      r1:[P.roundUp(98.5,1),P.roundUp(98.5,5),P.roundUp(10.001,0),P.roundUp(100,5)]}}""")
    check(r['a'][:5] == [1.5, 0.75, 1.5, 0.75, 2.5], 'amount parsing %s' % r['a'])
    check(r['a'][5] != r['a'][5] or r['a'][5] is None, 'bad amount is NaN')
    check(abs(r['flour']['c'] - 16.2) < 1e-9, 'flour 2 1/4 cups = ₱16.20')
    check(abs(r['tsp']['q'] - 6) < 1e-9, '1 tsp baking soda = 6 g')
    check(abs(r['egg']['c'] - 16) < 1e-9, '100 g of egg = 2 eggs = ₱16')
    check(abs(r['evapg']['q'] - 120) < 1e-6, '113 g evaporated milk = 120 ml')
    check(abs(r['can']['c'] - 31) < 1e-9, '½ can = half the price')
    check(r['noDensity'].get('err') == 'gc', 'cup without density asks for cup weight')
    check(r['r1'] == [99, 100, 10.01, 100], 'rounding %s' % r['r1'])

async def t_sample(ctx):
    pg = await fresh(ctx)
    await pg.click('#sample')
    await pg.wait_for_timeout(200)
    r = await pg.evaluate("()=>{const r=PUHUNAN.compute(PUHUNAN.state().prods[0]);return [r.total,r.cpu,r.cpc,r.sugg,r.profit,r.loads,r.mins,r.appNeed,r.be]}")
    total, cpu, cpc, sugg, profit, loads, mins, app, be = r
    check(abs(total - 707.98448) < 0.001, 'sample batch total %s' % total)
    check(abs(cpu - 61.5639) < 0.001 and abs(cpc - 15.391) < 0.001, 'sample per pack/piece')
    check(sugg == 99, 'sample suggested price ₱99')
    check(loads == 4 and mins == 50, 'oven loads and minutes')
    check(app == 132, 'delivery app price for same profit ₱132, got %s' % app)
    check(abs(be - 466.6667 / 42.5081) < 0.01, 'break-even packs %s' % be)
    txt = await pg.inner_text('#res')
    check('₱61.56' in txt and '₱99.00' in txt, 'result shows cost and price')
    check('Hindi puno' not in txt, 'full oven gives no oven tip')
    # change ingredient price in the library: product updates and history is kept
    await pg.click('#tab-i')
    await pg.click('text=Butter')
    await pg.fill('#dPrice', '160')
    await pg.click('#dlgForm button[type=submit]')
    r2 = await pg.evaluate("()=>{const s=PUHUNAN.state();const b=s.ings.find(i=>i.name==='Butter');return [PUHUNAN.compute(s.prods[0]).cpu,b.hist.length,b.hist[0].p]}")
    check(r2[0] > cpu and r2[1] == 1 and r2[2] == '145', 'price change updates cost and keeps history %s' % r2)
    check(not pg.errs, 'no page errors %s' % pg.errs)

async def t_flow(ctx):
    pg = await fresh(ctx)
    # ingredient from preset
    await pg.click('#tab-i'); await pg.click('#newi')
    await pg.select_option('#dPre', label='Harina (all-purpose flour)')
    check(await pg.input_value('#dQty') == '1' and await pg.input_value('#dGc') == '120', 'preset fills pack and cup weight')
    await pg.fill('#dPrice', '60'); await pg.click('#dlgForm button[type=submit]')
    # product
    await pg.click('#tab-p'); await pg.click('#newp')
    await pg.fill('[data-f=name]', 'Pandesal')
    await pg.fill('[data-f=made]', '30'); await pg.fill('[data-f=rej]', '0')
    await pg.select_option('[data-f=emode]', 'none')
    await pg.click('[data-add=items]')
    await pg.select_option('[data-row=items] [data-k=iid]', label='Harina (all-purpose flour) (1 kilo)')
    await pg.fill('[data-row=items] [data-k=amt]', '500')
    await pg.wait_for_timeout(100)
    check((await pg.inner_text('[data-lc="0"]')).strip() == '₱30.00', 'line cost 500 g flour = ₱30')
    await pg.fill('[data-f=waste]', '0'); await pg.fill('[data-f=pct]', '100')
    r = await pg.evaluate("()=>{const r=PUHUNAN.compute(PUHUNAN.state().prods[0]);return [r.cpc,r.sugg]}")
    check(abs(r[0] - 1) < 1e-9 and r[1] == 2, 'pandesal cost ₱1, price ₱2 %s' % r)
    # new ingredient straight from the product row
    await pg.click('[data-add=items]')
    await pg.select_option('[data-row=items][data-i="1"] [data-k=iid]', '__new')
    await pg.fill('#dName', 'Asukal'); await pg.fill('#dQty', '1'); await pg.select_option('#dUnit', 'kg'); await pg.fill('#dPrice', '80')
    await pg.click('#dlgForm button[type=submit]')
    sel = await pg.evaluate("()=>PUHUNAN.state().prods[0].items[1].iid")
    check(bool(sel), 'new ingredient is picked in the row')
    # persists after reload
    await pg.wait_for_timeout(400); await pg.reload()
    check('Pandesal' in await pg.inner_text('#plist'), 'product persists after reload')
    # back button closes the editor
    await pg.click('[data-open]'); await pg.go_back(); await pg.wait_for_timeout(100)
    check(await pg.is_hidden('#ed'), 'back button closes the editor')
    # language
    await pg.click('.lgb[data-l=en]')
    check('Products' in await pg.inner_text('#tab-p'), 'English labels')
    await pg.click('.lgb[data-l=tl]')
    check(not pg.errs, 'no page errors %s' % pg.errs)

async def t_hostile(ctx):
    pg = await fresh(ctx)
    bad = '<img src=x onerror="window.__x=1">"\'&'
    await pg.evaluate("""b=>{localStorage.setItem('puhunan-v1',JSON.stringify({v:1,set:{},meta:{seen:'1',nopop:'1'},ings:[{id:'i1',name:b,qty:'1',unit:'kg',price:'10',type:'ing',note:b,hist:[{p:b,d:b}]}],oh:[{id:'o1',name:b,amt:b,per:'m'}],prods:[{id:'p1',name:b,made:'10',rej:'0',perPack:'1',note:b,items:[{iid:'i1',amt:'1',unit:'pk'}],pack:[],other:[{name:b,amt:'1'}]}]}))}""", bad)
    await pg.reload()
    await pg.click('[data-open]'); await pg.wait_for_timeout(100)
    for t in ['#tab-i', '#tab-o']:
        await pg.click(t)
    await pg.click('#tab-i'); await pg.click('[data-ied]')
    await pg.wait_for_timeout(100)
    x = await pg.evaluate("window.__x")
    check(x is None, 'hostile text did not run')
    check(not pg.errs, 'no page errors %s' % pg.errs)

async def t_backup(ctx):
    pg = await fresh(ctx)
    await pg.click('#sample'); await pg.wait_for_timeout(300)
    await pg.click('#tab-o')
    async with pg.expect_download() as d:
        await pg.click('#bk')
    path = await (await d.value).path()
    data = json.load(open(path))
    check(data.get('app') == 'dunong-asenso' and data.get('tinda') is None, 'one backup file for both apps (no Tinda here)')
    data = data['puhunan']
    check(len(data['prods']) == 1 and len(data['ings']) == 11, 'backup has products and ingredients')
    async with pg.expect_download() as d2:
        await pg.click('#xtinda')
    csv = open(await (await d2.value).path(), encoding='utf-8-sig').read().splitlines()
    check(csv[0] == '"Name","Category","Price","Cost","Stock","Low stock","Barcode","Unit"', 'Tinda CSV header %s' % csv[0])
    check('"99"' in csv[1] and '"61.56"' in csv[1] and '"pack"' in csv[1], 'Tinda CSV row %s' % csv[1])
    feed = await pg.evaluate("JSON.parse(localStorage.getItem('asenso-link'))")
    check(feed and len(feed['items']) == 1 and feed['items'][0]['price'] == 9900 and feed['items'][0]['cost'] == 6156 and feed['items'][0]['per'] == 4, 'live link list for Tinda %s' % feed)
    at = feed['at']; await pg.evaluate("PUHUNAN.linkFeed()")
    check(await pg.evaluate("JSON.parse(localStorage.getItem('asenso-link')).at") == at, 'live link list keeps its time when nothing changed')
    await pg.click('#wipe'); await pg.click('#cfOk')
    check(await pg.evaluate("PUHUNAN.state().prods.length") == 0, 'delete all')
    await pg.set_input_files('#rsf', path); await pg.click('#cfOk'); await pg.wait_for_timeout(200)
    check(await pg.evaluate("PUHUNAN.state().prods.length") == 1, 'restore backup')
    tmp = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False); tmp.write('{"hello":1}'); tmp.close()
    await pg.set_input_files('#rsf', tmp.name); await pg.wait_for_timeout(200)
    check(await pg.evaluate("PUHUNAN.state().prods.length") == 1, 'bad backup is refused')
    # an older Puhunan-only backup file still restores
    old = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False); json.dump(data, old); old.close()
    await pg.click('#wipe'); await pg.click('#cfOk')
    await pg.set_input_files('#rsf', old.name); await pg.click('#cfOk'); await pg.wait_for_timeout(200)
    check(await pg.evaluate("PUHUNAN.state().prods.length") == 1, 'older Puhunan backup restores')
    # a Tinda-only backup is not taken as Puhunan's, and says where to restore it
    tin = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False); json.dump({'app': 'dunong-tinda', 'v': 3, 'at': 1, 'products': [], 'sales': []}, tin); tin.close()
    await pg.set_input_files('#rsf', tin.name); await pg.wait_for_timeout(300)
    check(await pg.evaluate("document.getElementById('safe').open") and 'Tinda' in await pg.inner_text('#safeBody'), 'Tinda-only backup points to Tinda')
    await pg.click('#safeX')
    check(await pg.evaluate("PUHUNAN.state().prods.length") == 1, 'Tinda-only backup leaves Puhunan alone')
    check(not pg.errs, 'no page errors %s' % pg.errs)

async def t_layout(ctx):
    pg = await fresh(ctx)
    await pg.set_viewport_size({'width': 320, 'height': 700})
    await pg.click('#sample'); await pg.wait_for_timeout(300)
    for tab in ['#tab-p', '#tab-i', '#tab-o']:
        if tab != '#tab-p':
            await pg.click(tab)
        w = await pg.evaluate("document.documentElement.scrollWidth")
        check(w <= 320, 'no sideways scroll at 320px on %s (%s)' % (tab, w))
    if AXE:
        await pg.set_viewport_size({'width': 390, 'height': 800})
        await pg.click('#tab-p'); await pg.click('[data-open]')
        axe_src = open(AXE).read()
        await pg.route('**/__axe.js', lambda r: r.fulfill(body=axe_src, content_type='application/javascript'))
        await pg.add_script_tag(url=BASE + '/__axe.js')
        res = await pg.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa']}).then(r=>r.violations.map(v=>v.id+': '+v.nodes.length))")
        check(not res, 'axe WCAG A/AA: %s' % res)

async def t_breakeven(ctx):
    pg = await fresh(ctx)
    await pg.click('#sample'); await pg.wait_for_timeout(300)
    # link from the product result opens the tab
    await pg.click('[data-act=gobe]')
    check(await pg.is_visible('#pb'), 'break-even link opens the tab')
    b = await pg.evaluate("()=>{const b=PUHUNAN.bizBE();return [b.F,b.tcm,b.sales,b.k,b.profit,b.rows[0].u]}")
    F, tcm, sales, k, profit, u = b
    check(abs(F - 466.6667) < 0.001 and u == 92, 'business plan defaults to batches x packs %s' % b)
    check(abs(k - 0.119328) < 1e-5 and abs(profit - 3444.12) < 0.01, 'business break-even factor and profit')
    txt = await pg.inner_text('#bebiz')
    check('₱1,087' in txt and '₱42' in txt, 'break-even sales a month shown')
    check(await pg.inner_text('[data-bb]') == '11' and await pg.inner_text('[data-bd]') == '0.5', 'product break-even units and per day')
    check('88.1%' in txt, 'safety margin shown')
    # change the plan: fewer sales than break-even
    await pg.fill('[data-beu]', '5')
    txt = await pg.inner_text('#besum')
    check('Kulang ang plano' in txt, 'plan below break-even is flagged')
    await pg.fill('#be-target', '10000')
    check(await pg.is_visible('[data-bt]'), 'target column appears')
    # quick calculator
    for k2, v in [('fixed', '2500'), ('price', '99'), ('vc', '56.49'), ('days', '26'), ('target', '10000'), ('exp', '150'), ('cap', '6000')]:
        await pg.fill('#q-' + k2, v)
    q = await pg.inner_text('#qres')
    check('59 piraso' in q and '₱5,841' in q and '2.3' in q, 'quick break-even 59, ₱5,841, 2.3 a day: %s' % q[:80])
    check('295' in q and '₱3,877' in q and '1.6 buwan' in q, 'quick target, profit and payback')
    await pg.fill('#q-vc', '120')
    check('Lugi ang bawat benta' in await pg.inner_text('#qres'), 'loss per sale is flagged')
    # fill from product
    await pg.select_option('#q-from', index=1)
    check(await pg.input_value('#q-price') == '99' and await pg.input_value('#q-vc') == '56.49', 'fill from product')
    # saved
    await pg.wait_for_timeout(400); await pg.reload(); await pg.click('#tab-b')
    check(await pg.input_value('[data-beu]') == '5' and await pg.input_value('#q-cap') == '6000', 'break-even inputs persist')
    await pg.set_viewport_size({'width': 320, 'height': 700})
    w = await pg.evaluate("document.documentElement.scrollWidth")
    check(w <= 320, 'no sideways scroll at 320px on break-even (%s)' % w)
    if AXE:
        axe_src = open(AXE).read()
        await pg.route('**/__axe.js', lambda r: r.fulfill(body=axe_src, content_type='application/javascript'))
        await pg.add_script_tag(url=BASE + '/__axe.js')
        res = await pg.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa']}).then(r=>r.violations.map(v=>v.id+': '+v.nodes.length))")
        check(not res, 'axe on break-even: %s' % res)
    check(not pg.errs, 'no page errors %s' % pg.errs)

async def t_subrecipe(ctx):
    pg = await fresh(ctx)
    await pg.click('#sample'); await pg.wait_for_timeout(300)
    base = await pg.evaluate("PUHUNAN.compute(PUHUNAN.state().prods[0]).ing")
    await pg.click('[data-act=back]')
    # powdered sugar from the library, then a frosting sub-recipe
    await pg.click('#tab-i'); await pg.click('#newi')
    await pg.fill('#dName', 'Powdered sugar'); await pg.fill('#dQty', '500'); await pg.select_option('#dUnit', 'g'); await pg.fill('#dPrice', '60')
    await pg.click('#dlgForm button[type=submit]')
    await pg.click('#tab-p'); await pg.click('#newp')
    await pg.select_option('[data-f=kind]', 'sub')
    await pg.fill('[data-f=name]', 'Frosting'); await pg.fill('[data-f=yq]', '450')
    await pg.select_option('[data-f=emode]', 'none')
    for i, (lab, a, u) in enumerate([('Butter (225 g)', '1', 'pk'), ('Powdered sugar (500 g)', '250', 'g')]):
        await pg.click('[data-add=items]')
        await pg.select_option('[data-row=items][data-i="%d"] [data-k=iid]' % i, label=lab)
        await pg.fill('[data-row=items][data-i="%d"] [data-k=amt]' % i, a)
        await pg.select_option('[data-row=items][data-i="%d"] [data-k=unit]' % i, u)
    r = await pg.evaluate("()=>{const s=PUHUNAN.state();const f=s.prods.find(p=>p.kind==='sub');const r=PUHUNAN.compute(f);return [r.total,r.perBase,f.id]}")
    check(abs(r[0] - 180.25) < 1e-6 and abs(r[1] - 180.25 / 450) < 1e-9, 'sub-recipe batch cost %s' % r)
    check('₱40.06 / 100 g' in await pg.inner_text('#res') or '₱40.06' in await pg.inner_text('#res'), 'sub-recipe cost per 100 g shown')
    sid = r[2]
    await pg.click('[data-act=back]')
    check('Sub-recipe' in await pg.inner_text('#plist'), 'sub-recipe listed separately')
    # use 90 g of it in the cookies
    await pg.click('text=Chocolate chip cookies (halimbawa)')
    await pg.click('[data-add=items]')
    last = await pg.evaluate("PUHUNAN.state().prods[0].items.length-1")
    await pg.select_option('[data-row=items][data-i="%d"] [data-k=iid]' % last, 's:' + sid)
    await pg.fill('[data-row=items][data-i="%d"] [data-k=amt]' % last, '90')
    after = await pg.evaluate("PUHUNAN.compute(PUHUNAN.state().prods[0]).ing")
    check(abs(after - base - 36.05) < 1e-6, 'sub-recipe line adds ₱36.05 (%s)' % (after - base))
    check('Powdered sugar' in await pg.inner_text('#shop'), 'shopping list expands the sub-recipe')
    # the sub cannot be deleted while used
    await pg.click('[data-act=back]'); await pg.click('text=Frosting'); await pg.click('[data-act=del]')
    check(await pg.is_visible('#ed'), 'used sub-recipe is not deleted')
    # a loop between two sub-recipes is caught, not an endless loop
    res = await pg.evaluate("""()=>{const s=PUHUNAN.state();const a=s.prods.find(p=>p.kind==='sub');
      const b=JSON.parse(JSON.stringify(a));b.id='pLOOP';b.items=[{iid:'s:'+a.id,amt:'10',unit:'g'}];s.prods.push(b);
      a.items.push({iid:'s:pLOOP',amt:'10',unit:'g'});const r=PUHUNAN.compute(a);a.items.pop();s.prods.pop();return r.errs.map(e=>e.err)}""")
    check('cycle' in res or 'suberr' in res, 'sub-recipe loop is reported %s' % res)
    check(not pg.errs, 'no page errors %s' % pg.errs)

async def t_overhead(ctx):
    pg = await fresh(ctx)
    await pg.click('#sample'); await pg.wait_for_timeout(300)
    r = await pg.evaluate("""()=>{const s=PUHUNAN.state();const a=s.prods[0];const b=JSON.parse(JSON.stringify(a));b.id='p2';b.name='Copy';b.mpl='20';s.prods.push(b);
      const out={};for(const m of ['batch','time','labor']){s.set.ohMode=m;out[m]=[PUHUNAN.compute(a).oh,PUHUNAN.compute(b).oh]}s.set.ohMode='batch';return out}""")
    check(abs(r['batch'][0] - 29.1667) < 1e-3 and abs(r['batch'][1] - 29.1667) < 1e-3, 'overhead equal per batch %s' % r['batch'])
    check(abs(r['time'][0] - 20.8333) < 1e-3 and abs(r['time'][1] - 37.5) < 1e-3, 'overhead by oven minutes %s' % r['time'])
    check(abs(r['labor'][0] - 29.1667) < 1e-3, 'overhead by labor hours %s' % r['labor'])
    await pg.click('[data-act=back]'); await pg.click('#tab-o')
    await pg.select_option('#s-ohMode', 'time')
    check(await pg.evaluate("PUHUNAN.state().set.ohMode") == 'time', 'overhead split setting saved')
    check('Chocolate chip' in await pg.inner_text('#ohsum'), 'per-product share table shown')
    check(not pg.errs, 'no page errors %s' % pg.errs)

async def t_checks(ctx):
    pg = await fresh(ctx)
    await pg.click('#sample'); await pg.wait_for_timeout(300)
    txt = await pg.inner_text('#res')
    check('Tasa o kutsara ang sukat ng' in txt and 'Harina' in txt, 'cup estimate prompt shown')
    # weighed cup removes flour from the prompt
    await pg.evaluate("()=>{const s=PUHUNAN.state();s.ings.find(i=>i.name.startsWith('Harina')).gcm='1'}")
    await pg.fill('[data-f=waste]', '3')
    txt = await pg.inner_text('#res')
    check('Tasa o kutsara ang sukat ng Harina' not in txt, 'weighed cup is not flagged')
    # a pack-size typo (1 g instead of 1 kg) is flagged
    await pg.evaluate("()=>{const s=PUHUNAN.state();const f=s.ings.find(i=>i.name.startsWith('Harina'));f.unit='g'}")
    await pg.fill('[data-f=waste]', '3')
    check('Mukhang mahal ang Harina' in await pg.inner_text('#res'), 'expensive-per-kilo typo flagged')
    # the ingredient form warns too
    await pg.click('[data-act=back]'); await pg.click('#tab-i'); await pg.click('#newi')
    await pg.fill('#dName', 'X'); await pg.fill('#dQty', '1'); await pg.select_option('#dUnit', 'g'); await pg.fill('#dPrice', '60')
    check('Mukhang mahal' in await pg.inner_text('#dWarn'), 'ingredient form price warning')
    await pg.click('#dlgX')
    check(not pg.errs, 'no page errors %s' % pg.errs)

async def t_backupnag(ctx):
    pg = await fresh(ctx)
    await pg.click('#sample'); await pg.wait_for_timeout(300)
    for v in ['A', 'AB', 'ABC']:
        await pg.fill('[data-f=name]', v); await pg.wait_for_timeout(350)
    check(await pg.is_visible('#bkbar'), 'backup reminder appears after changes')
    await pg.click('[data-bk=later]')
    check(await pg.is_hidden('#bkbar'), 'later hides the reminder for today')
    await pg.evaluate("()=>{PUHUNAN.state().meta.snooze=''}")
    await pg.fill('[data-f=name]', 'ABCD'); await pg.wait_for_timeout(350)
    async with pg.expect_download():
        await pg.click('[data-bk=now]')
    await pg.wait_for_timeout(200)
    m = await pg.evaluate("PUHUNAN.state().meta")
    check(m['lastBk'] != '' and m['changes'] == '0' and await pg.is_hidden('#bkbar'), 'backup clears the reminder %s' % m)
    await pg.click('[data-act=back]'); await pg.click('#tab-o')
    check('Huling backup' in await pg.inner_text('#bkinfo'), 'last backup date shown')
    check(not pg.errs, 'no page errors %s' % pg.errs)

async def t_safe(ctx):
    pg = await fresh(ctx, pop=True)
    D = 864e5
    await pg.wait_for_timeout(800)
    check(not await pg.evaluate("document.getElementById('safe').open"), 'no pop-up while there are no records')
    check(await pg.is_hidden('#bkst'), 'no status line while there are no records')
    await pg.click('#sample'); await pg.wait_for_timeout(300)
    await pg.click('[data-act=back]'); await pg.wait_for_timeout(500)
    check(await pg.evaluate("document.getElementById('safe').open"), 'first notice pops up after the first product')
    check('Mahalaga' in await pg.inner_text('#safeT') and 'nasa phone na ito lang' in await pg.inner_text('#safeBody'), 'first notice explains the risk')
    check(await pg.evaluate("document.documentElement.scrollWidth") <= 390, 'pop-up fits the screen')
    await pg.click('#safeBtns [data-sv="2"]'); await pg.wait_for_timeout(200)
    m = await pg.evaluate("PUHUNAN.state().meta")
    check(m['seen'] != '' and int(m['snz']) > 0 and m['nopop'] == '', 'later: seen and snoozed for a day %s' % m)
    check(await pg.is_visible('#bkst') and 'Wala pang backup' in await pg.inner_text('#bkst'), 'status line says there is no backup')
    check('bad' in await pg.get_attribute('#bkst', 'class'), 'no backup is shown in red')
    # a week later, with changes: the reminder comes back
    await pg.evaluate("D=>{const m=PUHUNAN.state().meta;m.seen=String(Date.now()-8*D);m.snz='0';m.changes='5';PUHUNAN.checkPop()}", D); await pg.wait_for_timeout(300)
    check(await pg.evaluate("document.getElementById('safe').open") and 'Wala ka pang backup' in await pg.inner_text('#safeT'), 'reminder pops up again when due')
    # snoozed: not again the same day
    await pg.click('#safeBtns [data-sv="2"]'); await pg.wait_for_timeout(200)
    await pg.evaluate("PUHUNAN.checkPop()"); await pg.wait_for_timeout(300)
    check(not await pg.evaluate("document.getElementById('safe').open"), 'later: no pop-up again the same day')
    # "do not remind me" stops the pop-up but not the status line
    await pg.evaluate("()=>{PUHUNAN.state().meta.snz='0';PUHUNAN.checkPop()}"); await pg.wait_for_timeout(300)
    await pg.check('#nopop'); await pg.click('#safeBtns [data-sv="2"]'); await pg.wait_for_timeout(200)
    await pg.evaluate("()=>{PUHUNAN.state().meta.snz='0';PUHUNAN.checkPop()}"); await pg.wait_for_timeout(300)
    check(not await pg.evaluate("document.getElementById('safe').open"), 'ticked: no more pop-ups')
    check(await pg.evaluate("PUHUNAN.state().meta.nopop") == '1' and await pg.is_visible('#bkbar') and await pg.is_hidden('#bkst'), 'ticked: the overdue note is still shown in the page')
    # "Why?" opens it on request, with the box still ticked
    await pg.click('#bkbar [data-bk=why]'); await pg.wait_for_timeout(300)
    check(await pg.evaluate("document.getElementById('safe').open") and await pg.is_checked('#nopop'), 'Why? opens the notice')
    await pg.click('#safeBtns [data-sv="1"]'); await pg.wait_for_timeout(300)
    check('lumipat' in (await pg.inner_text('#safeT')).lower() and await pg.get_attribute('#safeBody a', 'href') == '/guides/paano-mag-backup-at-lumipat-sa-bagong-phone/', 'move steps link to the guide')
    async with pg.expect_download() as d:
        await pg.click('#safeBtns [data-sv="0"]')
    dl = await d.value
    data = json.load(open(await dl.path()))
    check(dl.suggested_filename.startswith('asenso-backup-') and data['from'] == 'puhunan' and len(data['puhunan']['prods']) == 1, 'backup from the move steps')
    await pg.wait_for_timeout(200)
    st = await pg.inner_text('#bkst')
    check('ngayon' in st and 'ok' in await pg.get_attribute('#bkst', 'class'), 'status line after backup: %s' % st)
    check(await pg.evaluate("JSON.parse(localStorage.getItem('asenso-bk')).parts.join()") == 'puhunan', 'backup note for the other app')
    # a backup made in Tinda that holds Puhunan counts as Puhunan's backup
    await pg.evaluate("D=>{const m=PUHUNAN.state().meta;m.bkAt=String(Date.now()-9*D);m.lastBk='2026-01-01';m.changes='9';localStorage.setItem('asenso-bk',JSON.stringify({t:Date.now(),parts:['tinda','puhunan']}))}", D)
    await pg.reload(); await pg.wait_for_timeout(900)
    m = await pg.evaluate("PUHUNAN.state().meta")
    check(m['changes'] == '0' and abs(int(m['bkAt']) - __import__('time').time() * 1000) < 60000, 'backup from Tinda counted %s' % m)
    # the pop-up and the move steps fit at 320px and pass WCAG A/AA
    await pg.set_viewport_size({'width': 320, 'height': 700})
    await pg.click('#bkst [data-bk=why]'); await pg.wait_for_timeout(300)
    check(await pg.evaluate("document.documentElement.scrollWidth") <= 320, 'pop-up at 320px')
    if AXE:
        axe_src = open(AXE).read()
        await pg.route('**/__axe.js', lambda r: r.fulfill(body=axe_src, content_type='application/javascript'))
        await pg.add_script_tag(url=BASE + '/__axe.js')
        for name, js in [('pop-up', ''), ('move', "document.querySelector('#safeBtns [data-sv=\"1\"]').click()")]:
            if js:
                await pg.evaluate(js); await pg.wait_for_timeout(300)
            res = await pg.evaluate("axe.run(document.getElementById('safe'),{runOnly:['wcag2a','wcag2aa']}).then(r=>r.violations.map(v=>v.id+': '+v.nodes.length))")
            check(not res, 'axe on %s: %s' % (name, res))
    check(not pg.errs, 'no page errors %s' % pg.errs)

async def main():
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe) if exe else await p.chromium.launch()
        for name, fn in [('units', t_units), ('sample', t_sample), ('flow', t_flow), ('hostile', t_hostile), ('backup', t_backup), ('layout', t_layout), ('breakeven', t_breakeven), ('subrecipe', t_subrecipe), ('overhead', t_overhead), ('checks', t_checks), ('backupnag', t_backupnag), ('safe', t_safe)]:
            if ONLY and ONLY not in name:
                continue
            print('-', name)
            ctx = await b.new_context(viewport={'width': 390, 'height': 800}, accept_downloads=True)
            try:
                await fn(ctx)
            except Exception as e:
                check(False, '%s crashed: %s' % (name, e))
            await ctx.close()
        await b.close()
    print('FAILED %d' % len(fails) if fails else 'ALL PASSED')
    sys.exit(1 if fails else 0)

asyncio.run(main())
