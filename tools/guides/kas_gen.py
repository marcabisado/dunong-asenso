#!/usr/bin/env python3
"""Builds the kasambahay guides linked from Kasama (/kasama/), Tagalog + English (same page layout as gob_gen.py).
Text lives in kas_content.py. Every peso figure in the text is worked out here from sahod/rates.js (the one rates
file of Sahod and Kasama), so a rate or minimum-wage change shows up by running this again:

    python3 tools/guides/kas_gen.py .

`NO_POST=1` skips the Dunong bar and share-image steps. Those steps can also touch other pages: revert unrelated files."""
import json, os, html, re, sys
from urllib.parse import urlparse
ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
HERE = os.path.dirname(os.path.abspath(__file__))
_tpl = open(os.path.join(ROOT, 'guides/tunay-na-interes-ng-online-loan/index.html'), encoding='utf-8').read()
STYLE = _tpl[_tpl.index('<link rel="preconnect"'):_tpl.index('<script>document.addEventListener')]
STYLE = STYLE[:STYLE.index('<style>', STYLE.index('</style>'))] if STYLE.count('<style>') > 1 else STYLE
FOOT_TL = _tpl[_tpl.index('<footer class="lfoot"'):]
FOOT_EN = FOOT_TL.replace('<a href="/guides/" style="font-weight:600">Mga gabay</a>', '<a href="/guides/en/" style="font-weight:600">Guides</a>')
DATE = '2026-12-23'
EXTRA_CSS = '''<style>
.hero .nav a.made{opacity:1}
table.t{width:100%;border-collapse:collapse;margin:12px 0;font-size:16px}
table.t th,table.t td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
table.t th{background:var(--card)}table.t td.n,table.t th.n{text-align:right}table.t td.n{white-space:nowrap}
.tw{overflow-x:auto}
.warn{border-left:4px solid #b3261e;background:var(--card);padding:12px 16px;border-radius:0 12px 12px 0;margin:14px 0}
.tipb{border-left:4px solid #2f8f55;background:var(--card);padding:12px 16px;border-radius:0 12px 12px 0;margin:14px 0}
ol.refs{font-size:15px}ol.refs li{margin:6px 0;overflow-wrap:anywhere}
</style>
'''
LANGJS = '<script>document.addEventListener(\'click\',function(e){var a=e.target.closest&&e.target.closest(\'a[hreflang]\');if(a){try{localStorage.setItem(\'asenso-lang\',a.getAttribute(\'hreflang\')===\'en\'?\'en\':\'tl\')}catch(x){}}})</script>\n'
OFFICIAL = ('.gov.ph',)

# ---------- figures, from sahod/rates.js ----------
_r = open(os.path.join(ROOT, 'sahod/rates.js'), encoding='utf-8').read()
def _num(pat):
    m = re.search(pat, _r); assert m, pat
    return float(m.group(1))
SSS_EE, SSS_ER = _num(r'sss: \{ eeRate: ([\d.]+)'), _num(r'erRate: ([\d.]+), mscMin')
MSC_MAX, MSC_STEP = _num(r'mscMax: (\d+)'), _num(r'mscStep: (\d+)')
EC_LOW, EC_HIGH, EC_FROM = _num(r'ecLow: (\d+)'), _num(r'ecHigh: (\d+)'), _num(r'ecHighFrom: (\d+)')
PH_RATE, PH_FLOOR, PH_CEIL = _num(r'philhealth: \{ rate: ([\d.]+)'), _num(r'floor: (\d+)'), _num(r'ceiling: (\d+)')
PI_CAP, PI_EE, PI_ER, PI_LOW, PI_LOWRATE = _num(r'pagibig: \{ mfs: (\d+)'), _num(r'lowLimit: \d+, eeRate: ([\d.]+)'), _num(r'eeRate: [\d.]+, erRate: ([\d.]+),\s*\n'), _num(r'lowLimit: (\d+)'), _num(r'eeLowRate: ([\d.]+)')
KAS_LINE, KAS_MSC_MIN = _num(r'employerPaysAllBelow: (\d+)'), _num(r'kasambahay: \{[^\n]*mscMin: (\d+)')
MINW = [(m.group(1), m.group(2), re.findall(r"\['(\d{4}-\d\d-\d\d)',(\d+)\]", m.group(3))) for m in re.finditer(r"\['(\w+)', '([^']+)', \[(\[.*?\])\]\]", _r)]
assert len(MINW) == 21, len(MINW)

def contrib(wage, kas=True):
    low = kas and wage < KAS_LINE
    msc = min(MSC_MAX, max(KAS_MSC_MIN if kas else 5000, MSC_STEP * int((wage + MSC_STEP / 2) // MSC_STEP)))
    ec = EC_HIGH if msc >= EC_FROM else EC_LOW
    ph = min(PH_CEIL, max(PH_FLOOR, wage)) * PH_RATE
    fund = min(PI_CAP, wage); hee = fund * (PI_LOWRATE if wage <= PI_LOW else PI_EE); her = fund * PI_ER
    d = dict(msc=msc, ec=ec, sssEE=msc * SSS_EE, sssER=msc * SSS_ER, phEE=ph / 2, phER=ph / 2, hEE=hee, hER=her)
    if low: d.update(sssEE=0, sssER=msc * (SSS_EE + SSS_ER), phEE=0, phER=ph, hEE=0, hER=hee + her)
    d['ee'] = d['sssEE'] + d['phEE'] + d['hEE']; d['er'] = d['sssER'] + ec + d['phER'] + d['hER']
    return d
def P(x):
    x = round(x + 1e-9, 2)
    return '₱{:,.0f}'.format(x) if abs(x - round(x)) < 0.005 else '₱{:,.2f}'.format(x)
MTL = ['Enero', 'Pebrero', 'Marso', 'Abril', 'Mayo', 'Hunyo', 'Hulyo', 'Agosto', 'Setyembre', 'Oktubre', 'Nobyembre', 'Disyembre']
MEN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
def D(iso, en):
    y, m, d = map(int, iso.split('-'))
    return '%s %d, %d' % ((MEN if en else MTL)[m - 1], d, y)
REGION_EN = {'VIIIa': 'Region VIII: cities and 1st class municipalities', 'VIIIb': 'Region VIII: other municipalities', 'IXa': 'Region IX: cities and 1st class municipalities', 'IXb': 'Region IX: other municipalities', 'NIRb': 'Negros Oriental and Siquijor'}
def minw(region):
    """(current, next or None) on DATE, each as (date, pesos)."""
    cur = nxt = None
    for d, v in next(r for r in MINW if r[0] == region)[2]:
        if d <= DATE: cur = (d, int(v))
        elif not nxt: nxt = (d, int(v))
    return cur, nxt
def split_table(wages, en):
    h = ('<th>Monthly wage</th><th class="n">Deducted from the kasambahay</th><th class="n">Employer share</th><th class="n">Total to remit</th><th class="n">Take-home pay</th>' if en else
         '<th>Buwanang sahod</th><th class="n">Kaltas sa kasambahay</th><th class="n">Ambag ng employer</th><th class="n">Kabuuang ihuhulog</th><th class="n">Iuuwing sahod</th>')
    rows = ''
    for w in wages:
        c = contrib(w)
        rows += '<tr><td>%s</td><td class="n">%s</td><td class="n">%s</td><td class="n">%s</td><td class="n">%s</td></tr>' % (P(w), P(c['ee']), P(c['er']), P(c['ee'] + c['er']), P(w - c['ee']))
    return '<div class="tw" tabindex="0"><table class="t"><thead><tr>' + h + '</tr></thead><tbody>' + rows + '</tbody></table></div>'
def detail_table(w, en):
    c = contrib(w); L = (lambda tl, e: e if en else tl)
    rows = [('SSS (MSC %s)' % P(c['msc']), c['sssEE'], c['sssER'] + c['ec']), ('PhilHealth', c['phEE'], c['phER']), ('Pag-IBIG', c['hEE'], c['hER']), (L('Kabuuan', 'Total'), c['ee'], c['er'])]
    out = '<div class="tw" tabindex="0"><table class="t"><thead><tr><th></th><th class="n">%s</th><th class="n">%s</th></tr></thead><tbody>' % (L('Kaltas sa kasambahay', 'Deducted from the kasambahay'), L('Ambag ng employer', 'Employer share'))
    for k, a, b in rows: out += '<tr><td>%s</td><td class="n">%s</td><td class="n">%s</td></tr>' % (k, P(a), P(b))
    return out + '</tbody></table></div>'
def minw_table(en):
    h = ('<th>Region</th><th class="n">Monthly minimum</th><th>In effect since</th><th>Next increase</th>' if en else '<th>Rehiyon</th><th class="n">Minimum kada buwan</th><th>May bisa mula</th><th>Susunod na taas</th>')
    rows = ''
    for rid, name, _ in MINW:
        cur, nxt = minw(rid); nm = REGION_EN.get(rid, name) if en else name
        rows += '<tr><td>%s</td><td class="n">%s</td><td>%s</td><td>%s</td></tr>' % (html.escape(nm), P(cur[1]), D(cur[0], en), (P(nxt[1]) + (' on ' if en else ' sa ') + D(nxt[0], en)) if nxt else '')
    return '<div class="tw" tabindex="0"><table class="t"><thead><tr>' + h + '</tr></thead><tbody>' + rows + '</tbody></table></div>'

exec(open(os.path.join(HERE, 'kas_content.py'), encoding='utf-8').read())

def refs(keys, en):
    head = '<h2 id="references">References</h2>' if en else '<h2 id="sanggunian">Mga sanggunian</h2>'
    gov, other = '', ''
    for k in keys:
        t, u = R[k]
        li = '<li><a href="' + html.escape(u) + '" target="_blank" rel="noopener">' + html.escape(t) + '</a> <span class="note">· ' + urlparse(u).netloc.replace('www.', '') + '</span></li>'
        if urlparse(u).netloc.endswith(OFFICIAL): gov += li
        else: other += li
    items = gov
    if other:
        lab = ('Other references (not from the Philippine government), used for the text of a law or for a rule the agency explains only in news reports:' if en else 'Iba pang sanggunian (hindi galing sa gobyerno ng Pilipinas), ginamit para sa teksto ng batas o sa patakarang sa balita lang ipinaliwanag ng ahensya:')
        items = gov + '</ol><p class="note">' + lab + '</p><ol class="refs">' + other if gov else other
    note = '<p class="note">' + ('Checked on ' if en else 'Sinuri noong ') + DATE + ('. Rates and rules change, so check the source before relying on a figure.' if en else '. Nagbabago ang rate at patakaran, kaya tingnan ang pinagmulan bago umasa sa isang numero.') + '</p>'
    return head + '<ol class="refs">' + items + '</ol>' + note

def page(g, en):
    E = html.escape
    slug = g['en_slug'] if en else g['tl_slug']
    url = 'https://asenso.dunong.org/guides/' + ('en/' if en else '') + slug + '/'
    tlu = 'https://asenso.dunong.org/guides/' + g['tl_slug'] + '/'; enu = 'https://asenso.dunong.org/guides/en/' + g['en_slug'] + '/'
    d = g['en'] if en else g['tl']; faq = d['faq']
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": d['title'], "description": d['desc'], "url": url, "inLanguage": "en" if en else "fil", "author": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"}, "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"}, "dateModified": DATE},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Dunong Asenso", "item": "https://asenso.dunong.org/"}, {"@type": "ListItem", "position": 2, "name": "Guides" if en else "Gabay", "item": "https://asenso.dunong.org/guides/" + ("en/" if en else "")}, {"@type": "ListItem", "position": 3, "name": d['title'], "item": url}]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    other = '<a href="/guides/' + g['tl_slug'] + '/" hreflang="fil" lang="fil">Tagalog</a> · <b>English</b>' if en else '<b>Tagalog</b> · <a href="/guides/en/' + g['en_slug'] + '/" hreflang="en" lang="en">English</a>'
    toc = '<nav class="toc" aria-label="' + ('Contents' if en else 'Laman') + '"><b>' + ('In this guide' if en else 'Laman ng gabay') + '</b>' + ''.join('<a href="#' + a + '">' + E(t) + '</a>' for a, t in d['toc']) + '<a href="#faq">FAQ</a><a href="#' + ('references' if en else 'sanggunian') + '">' + ('References' if en else 'Sanggunian') + '</a></nav>'
    cta = '<div class="cta"><p>' + d['cta'] + '</p><a class="btn" href="/kasama/' + g.get('cta_hash', '') + '">' + ('Open Kasama' if en else 'Buksan ang Kasama') + ' ›</a></div>'
    body = d['body'].replace('{CTA}', cta)
    faqh = '<h2 id="faq">' + ('Frequently asked questions' if en else 'Mga madalas itanong') + '</h2>' + ''.join('<h3>' + E(q) + '</h3><p>' + E(a) + '</p>' for q, a in faq)
    more = '<h2>' + ('More guides for employers' if en else 'Iba pang gabay para sa nagpapasahod') + '</h2><ul>'
    for o in GUIDES:
        if o is g: continue
        more += '<li><a href="/guides/' + ('en/' + o['en_slug'] if en else o['tl_slug']) + '/">' + E((o['en'] if en else o['tl'])['title']) + '</a></li>'
    for u, t in (OLD_EN if en else OLD_TL): more += '<li><a href="' + u + '">' + E(t) + '</a></li>'
    more += '<li><a href="/kasama/">' + ('Kasama: free payroll for a kasambahay or a small business' if en else 'Kasama: libreng payroll para sa kasambahay o maliit na negosyo') + '</a></li><li><a href="/sahod/">' + ('Sahod: for the employee' if en else 'Sahod: para sa empleyado') + '</a></li></ul>'
    note = '<p class="note" style="margin-top:32px">' + ('A guide from Dunong Asenso, free tools for business, savings and money. Figures are estimates; check current rates and rules. This is general information, not legal advice for your situation. Updated ' if en else 'Gabay mula sa Dunong Asenso, libreng tools para sa negosyo, ipon at pera. Tantiya ang mga numero; i-check ang kasalukuyang rate at patakaran. Pangkalahatang impormasyon ito, hindi legal na payo para sa sitwasyon mo. Updated ') + DATE + '.</p>'
    h = '<!DOCTYPE html>\n<!-- Made by Dunong (https://dunong.org). Free to use and share. Keep the visible "Made by Dunong" credit and do not sell it. -->\n<html lang="' + ('en' if en else 'fil') + '">\n<head>\n<meta charset="utf-8">\n<link rel="icon" href="/favicon.ico?v=dl" sizes="48x48"><link rel="icon" href="/favicon.svg?v=dl" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v=dl"><meta name="theme-color" content="#1b6b3a">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
    h += '<title>' + E(d['seo']) + ' · Dunong Asenso</title>\n<meta name="description" content="' + E(d['desc']) + '">\n'
    h += '<link rel="canonical" href="' + url + '"><link rel="alternate" hreflang="fil" href="' + tlu + '"><link rel="alternate" hreflang="en" href="' + enu + '"><link rel="alternate" hreflang="x-default" href="' + tlu + '">\n'
    h += '<meta property="og:type" content="article"><meta property="og:site_name" content="Dunong Asenso">\n<meta property="og:title" content="' + E(d['title']) + '"><meta property="og:description" content="' + E(d['desc']) + '"><meta property="og:url" content="' + url + '">\n<meta property="og:image" content="https://asenso.dunong.org/og-kasama.png"><meta name="twitter:card" content="summary_large_image">\n'
    h += '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('</', '<\\/') + '</script>\n' + STYLE + EXTRA_CSS + LANGJS + '</head>\n<body>\n<header class="hero">\n <div class="nav"><a href="/guides/' + ('en/' if en else '') + '">‹ ' + ('Guides' if en else 'Mga gabay') + '</a><span class="lsw">' + other + ' · <a class="made" href="https://dunong.org" target="_blank" rel="noopener">Made by Dunong</a></span></div>\n'
    h += ' <small>' + ('Guide · For employers' if en else 'Gabay · Para sa nagpapasahod') + '</small>\n <h1>' + E(d['title']) + '</h1>\n <p>' + d['lede'] + '</p>\n</header>\n<main>\n<article class="art">\n' + toc + '\n' + body + '\n' + faqh + '\n' + refs(g['refs'], en) + '\n' + more + '\n' + note + '\n</article>\n</main>\n' + (FOOT_EN if en else FOOT_TL)
    assert '{' not in re.sub(r'<script.*?</script>|<style.*?</style>', '', h, flags=re.S), 'unfilled placeholder in ' + slug
    out = os.path.join(ROOT, 'guides', ('en/' if en else '') + slug, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(h)
    return out

for g in GUIDES:
    for en in (False, True): print(page(g, en))

# cards on the guide lists, and sitemap entries (added once; text is refreshed on each run)
def card(g, en):
    d = g['en'] if en else g['tl']
    return '<a class="card" href="/guides/' + ('en/' + g['en_slug'] if en else g['tl_slug']) + '/"><span class="ic">' + g['ic'] + '</span><h2>' + html.escape(d['title']) + '</h2><p>' + html.escape(d['desc']) + '</p><span class="go">' + ('Read' if en else 'Basahin') + ' ›</span></a>'
for en in (False, True):
    p = os.path.join(ROOT, 'guides', 'en' if en else '', 'index.html'); s = open(p, encoding='utf-8').read()
    for g in GUIDES:
        href = 'href="/guides/' + ('en/' + g['en_slug'] if en else g['tl_slug']) + '/"'
        s = re.sub(r'<a class="card" ' + re.escape(href) + r'>.*?</a>', '', s, flags=re.S)
    i = s.index('</div></main>') if '</div></main>' in s else s.index('</div>\n</main>')
    s = s[:i] + ''.join(card(g, en) for g in GUIDES) + s[i:]
    open(p, 'w', encoding='utf-8').write(s)
p = os.path.join(ROOT, 'sitemap.xml'); s = open(p, encoding='utf-8').read()
for g in GUIDES:
    tlu = 'https://asenso.dunong.org/guides/' + g['tl_slug'] + '/'; enu = 'https://asenso.dunong.org/guides/en/' + g['en_slug'] + '/'
    for u in (tlu, enu):
        s = re.sub(r'<url><loc>' + re.escape(u) + r'</loc>.*?</url>\n?', '', s, flags=re.S)
        s = s.replace('</urlset>', '<url><loc>' + u + '</loc><lastmod>' + DATE + '</lastmod><xhtml:link rel="alternate" hreflang="fil" href="' + tlu + '"/><xhtml:link rel="alternate" hreflang="en" href="' + enu + '"/></url>\n</urlset>')
open(p, 'w', encoding='utf-8').write(s)

if os.environ.get('NO_POST'): sys.exit(0)
sys.path.insert(0, os.path.join(HERE, '..'))
import dunong_bar
dunong_bar.apply_all(ROOT, "asenso")
import set_og
set_og.apply_all(ROOT)
