#!/usr/bin/env python3
"""Builds the costing and pricing guides linked from Puhunan (7 guides, Tagalog + English).
Text lives in costing_content.py.   Run: python3 tools/guides/costing_gen.py ."""
import json, os, html, sys
from urllib.parse import urlparse
ROOT=sys.argv[1] if len(sys.argv)>1 else '.'
_tpl=open(os.path.join(ROOT,'guides/tunay-na-interes-ng-online-loan/index.html')).read()
STYLE=_tpl[_tpl.index('<link rel="preconnect"'):_tpl.index('<script>document.addEventListener')]
STYLE=STYLE[:STYLE.index('<style>',STYLE.index('</style>'))] if STYLE.count('<style>')>1 else STYLE
FOOT_TL=_tpl[_tpl.index('<footer class="lfoot"'):]
FOOT_EN=FOOT_TL.replace('<a href="/guides/" style="font-weight:600">Mga gabay</a>','<a href="/guides/en/" style="font-weight:600">Guides</a>')
DATE='2026-12-14'
EXTRA_CSS='''<style>
.hero .nav a.made{opacity:1}
table.t{width:100%;border-collapse:collapse;margin:12px 0;font-size:16px}
table.t th,table.t td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
table.t th{background:var(--card)}
.tw{overflow-x:auto}
.warn{border-left:4px solid #b3261e;background:var(--card);padding:12px 16px;border-radius:0 12px 12px 0;margin:14px 0}
.tipb{border-left:4px solid #2f8f55;background:var(--card);padding:12px 16px;border-radius:0 12px 12px 0;margin:14px 0}
ol.refs{font-size:15px}ol.refs li{margin:6px 0;overflow-wrap:anywhere}
</style>
'''
LANGJS='<script>document.addEventListener(\'click\',function(e){var a=e.target.closest&&e.target.closest(\'a[hreflang]\');if(a){try{localStorage.setItem(\'asenso-lang\',a.getAttribute(\'hreflang\')===\'en\'?\'en\':\'tl\')}catch(x){}}})</script>\n'

R={ # references
 'dti_guimaras':('Daily Guardian (2025). "DTI Guimaras, PEDO hold MSME pricing training" — costing fundamentals, costing sheets at cost-plus pricing.','https://www.dailyguardian.com.ph/blog/dti-guimaras-pedo-hold-msme-pricing-training'),
 'dti_rizal':('DTI Rizal (2022). CHAMPS Season 3: Pricing and Costing Webinar for the Food Industry — food costing tools, recipe costing sheet, tips sa pagbawas ng food cost.','https://www.dti.gov.ph/archives/regional-archives/region-4a-news-regional-archives/dti-rizal-holds-champs-season-3/'),
 'dti_cavinti':('DTI Laguna, Negosyo Center Cavinti (2021). "Understanding Business Costing for MSMEs" — variable, fixed at mixed cost; break-even point.','https://dti.gov.ph/archives/regional-archives/region-4a-news-regional-archives/negosyo-center-cavinti-conducts-costing-webinar'),
 'dti_pakil':('DTI Laguna, Negosyo Center Pakil (2019). Seminar on Costing and Pricing — break-even point, price mixing at price adjusting strategies.','https://dti.gov.ph/archives/regional-archives/region-4a-news-regional-archives/negosyo-center-pakil-conducts-smera-on-costing-and-pricing'),
 'dti_quezon':('DTI Quezon (2021). Product/Process Standardization for Food Products.','https://dti.gov.ph/archives/regional-archives/region-4a-news-regional-archives/dti-quezon-conducts-webinar-on-product-process-standardization'),
 'dti_mimaropa':('DTI MIMAROPA (2021). Food Product and Process Standardization webinar.','https://dti.gov.ph/archives/regional-archives/mimaropa-news-regional-archives/dti-mimaropa-product-and-process-standardization-webinar'),
 'dti_r2':('DTI Region 2 (2021). Costing and Pricing for Food and Non-Food Sector webinar.','https://dti.gov.ph/archives/regional-archives/region-2-news-archives/region-2-msmes-capacitated-on-right-pricing-costing'),
 'msu':('Hood, K. at Morgan, K. (2021). Product Pricing and Breakeven Concept (P3671). Mississippi State University Extension.','https://extension.msstate.edu/sites/default/files/publications/P3671_web.pdf'),
 'alberta':('Alberta Agriculture and Forestry (2016). Pricing Processed Food Products (Agdex 845-3).','https://www1.agric.gov.ab.ca/$department/deptdocs.nsf/all/agdex1137'),
 'osu':('Brooks, J. (2016). Are You Making Profit on Your Products? (FAPC-154). Oklahoma State University Extension.','https://extension.okstate.edu/fact-sheets/are-you-making-a-profit-on-your-products'),
 'ifas':('University of Florida IFAS Extension. Knowing Your Costs: Product Costing for Farm and Food Businesses (FE1103).','https://ask.ifas.ufl.edu/publication/FE1103'),
 'ka':('King Arthur Baking. Ingredient Weight Chart.','https://www.kingarthurbaking.com/learn/ingredient-weight-chart'),
 'atk':('America\'s Test Kitchen. How to Measure Flour.','https://www.americastestkitchen.com/how-tos/5490-how-to-measure-flour'),
 'meralco':('GMA News (Disyembre 2026). Meralco hikes power rate by P0.0393 per kWh in December 2026 — ₱15.5903 kada kWh.','https://www.gmanetwork.com/news/money/companies/1012332/meralco-hikes-power-rate-by-p0-393-per-kwh-in-december-2026/story/'),
 'lpg_star':('The Philippine Star (Oktubre 2026). Staggered LPG price hike set — mga ₱1,300 ang 11-kg na tangke ng Regasco.','https://www.philstar.com/headlines/2026/10/04/2560793/staggered-lpg-price-hike-set'),
 'doe_lpg':('Department of Energy. LPG/Auto-LPG Prices — buwanang price monitoring.','https://doe.gov.ph/lpg-auto-lpg-prices-metro-manila'),
 'wage':('SunStar (Setyembre 2026). P60 minimum wage hike takes effect in Metro Manila — ₱755 kada araw (Wage Order NCR-28).','https://www.sunstar.com.ph/manila/p60-minimum-wage-hike-takes-effect-in-metro-manila'),
 'klikit':('Klikit (2026). Food Delivery Commission Fees in the Philippines — tantiya ng isang third-party na kumpanya, hindi opisyal na rate ng app.','https://klikit.io/en/learn/food-delivery-commission-fees-philippines-guide'),
 'tax8':('Xero Philippines (2026). Income tax: ang 8% income tax option.','https://www.xero.com/ph/glossary/income-tax/'),
 'pwc':('PwC Philippines (2022). Convenience vs tax savings: weighing individual tax rate options.','https://pwc.com/ph/en/tax/tax-publications/taxwise-or-otherwise/2022/convenience-vs-tax-savings-weighing-individual-tax-rate-options.html'),
 'dti_cavite':('DTI Cavite, e-SIGAW (2026). "Get your Pricing Right: A Costing Guide for MSMEs" — webinar sa tamang pagkuwenta ng gastos at presyo.','https://esigaw.dti.gov.ph/e-sigaw-services/e-train-to-learn/get-your-pricing-right-a-costing-guide-for-msmes/'),
 'wage_dole':('DOLE (Setyembre 2026). Tolentino: P60 NCR wage hike in full effect today — ₱755 kada araw (Wage Order NCR-28).','https://dole.gov.ph/news/tolentino-p60-ncr-wage-hike-in-full-effect-today/'),
 'bir_rr8':('BIR. Revenue Regulations No. 8-2018 (digest): ang 8% income tax option para sa self-employed na hanggang ₱3 milyon ang benta.','https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf'),
 'bir_rmc69':('BIR. Revenue Memorandum Circular No. 69-2023: bumalik sa 3% ang percentage tax mula Hulyo 1, 2023.','https://bir-cdn.bir.gov.ph/local/pdf/RMC%20No.%2069-2023%20v2.pdf'),
}
EN_REF={ # English wording for references where the TL note is in Tagalog
 'dti_cavite':'DTI Cavite, e-SIGAW (2026). "Get your Pricing Right: A Costing Guide for MSMEs": a webinar on computing costs and setting prices.',
 'wage_dole':'DOLE (September 2026). Tolentino: P60 NCR wage hike in full effect today: ₱755 a day (Wage Order NCR-28).',
 'bir_rr8':'BIR. Revenue Regulations No. 8-2018 (digest): the 8% income tax option for self-employed people with sales up to ₱3 million.',
 'bir_rmc69':'BIR. Revenue Memorandum Circular No. 69-2023: percentage tax back to 3% from July 1, 2023.',
 'dti_guimaras':'Daily Guardian (2025). "DTI Guimaras, PEDO hold MSME pricing training": costing fundamentals, costing sheets and cost-plus pricing.',
 'dti_rizal':'DTI Rizal (2022). CHAMPS Season 3: Pricing and Costing Webinar for the Food Industry: food costing tools, the recipe costing sheet, tips to reduce food costs.',
 'dti_cavinti':'DTI Laguna, Negosyo Center Cavinti (2021). "Understanding Business Costing for MSMEs": variable, fixed and mixed costs; break-even point.',
 'dti_pakil':'DTI Laguna, Negosyo Center Pakil (2019). Seminar on Costing and Pricing: break-even point, price mixing and price adjusting strategies.',
 'msu':'Hood, K. and Morgan, K. (2021). Product Pricing and Breakeven Concept (P3671). Mississippi State University Extension.',
 'meralco':'GMA News (December 2026). Meralco hikes power rate in December 2026: ₱15.5903 per kWh.',
 'lpg_star':'The Philippine Star (October 2026). Staggered LPG price hike set: about ₱1,300 for an 11-kg Regasco tank.',
 'doe_lpg':'Department of Energy. LPG/Auto-LPG Prices: monthly price monitoring.',
 'wage':'SunStar (September 2026). P60 minimum wage hike takes effect in Metro Manila: ₱755 a day (Wage Order NCR-28).',
 'klikit':'Klikit (2026). Food Delivery Commission Fees in the Philippines. An estimate by a third-party company, not official app rates.',
 'tax8':'Xero Philippines (2026). Income tax: the 8% income tax option.',
}

def refs(keys,en):
    head='<h2 id="references">References</h2>' if en else '<h2 id="sanggunian">Mga sanggunian</h2>'
    gov,other='',''
    for k in keys:
        t,u=R[k]
        if en and k in EN_REF: t=EN_REF[k]
        li='<li><a href="'+html.escape(u)+'" target="_blank" rel="noopener">'+html.escape(t)+'</a> <span class="note">· '+urlparse(u).netloc.replace('www.','')+'</span></li>'
        if urlparse(u).netloc.endswith('.gov.ph'): gov+=li
        else: other+=li
    items=gov
    if other:
        lab=('Other references (not from the Philippine government). Used only where no government source covers the point, such as general costing methods, kitchen measurements, and prices set by private companies:' if en else 'Iba pang sanggunian (hindi galing sa gobyerno ng Pilipinas). Ginamit lang kung walang sanggunian ng gobyerno para rito, gaya ng pangkalahatang paraan ng costing, sukat sa kusina, at presyong itinatakda ng pribadong kumpanya:')
        items=gov+'</ol><p class="note">'+lab+'</p><ol class="refs">'+other if gov else other
    note='<p class="note">'+('Checked on ' if en else 'Sinuri noong ')+DATE+('. Prices and rules change, so check the source before relying on a figure.' if en else '. Nagbabago ang presyo at patakaran, kaya tingnan ang pinagmulan bago umasa sa isang numero.')+'</p>'
    return head+'<ol class="refs">'+items+'</ol>'+note

def page(g,en):
    slug=g['en_slug'] if en else g['tl_slug']
    url='https://asenso.dunong.org/guides/'+('en/' if en else '')+slug+'/'
    tlu='https://asenso.dunong.org/guides/'+g['tl_slug']+'/'
    enu='https://asenso.dunong.org/guides/en/'+g['en_slug']+'/'
    d=g['en'] if en else g['tl']
    faq=d['faq']
    ld=[{"@context":"https://schema.org","@type":"Article","headline":d['title'],"description":d['desc'],"url":url,"inLanguage":"en" if en else "fil","author":{"@type":"Organization","name":"Dunong","url":"https://dunong.org"},"publisher":{"@type":"Organization","name":"Dunong","url":"https://dunong.org"},"dateModified":DATE},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Dunong Asenso","item":"https://asenso.dunong.org/"},{"@type":"ListItem","position":2,"name":"Guides" if en else "Gabay","item":"https://asenso.dunong.org/guides/"+("en/" if en else "")},{"@type":"ListItem","position":3,"name":d['title'],"item":url}]},
        {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}]
    E=html.escape
    other='<a href="/guides/'+g['tl_slug']+'/" hreflang="fil" lang="fil">Tagalog</a> · <b>English</b>' if en else '<b>Tagalog</b> · <a href="/guides/en/'+g['en_slug']+'/" hreflang="en" lang="en">English</a>'
    toc='<nav class="toc" aria-label="'+('Contents' if en else 'Laman')+'"><b>'+('In this guide' if en else 'Laman ng gabay')+'</b>'+''.join('<a href="#'+a+'">'+E(t)+'</a>' for a,t in d['toc'])+'<a href="#faq">FAQ</a><a href="#'+('references' if en else 'sanggunian')+'">'+('References' if en else 'Sanggunian')+'</a></nav>'
    cta='<div class="cta"><p>'+d['cta']+'</p><a class="btn" href="/puhunan/">'+('Open Puhunan ›' if en else 'Buksan ang Puhunan ›')+'</a></div>'
    body=d['body'].replace('{CTA}',cta)
    faqh='<h2 id="faq">'+('Frequently asked questions' if en else 'Mga madalas itanong')+'</h2>'+''.join('<h3>'+E(q)+'</h3><p>'+E(a)+'</p>' for q,a in faq)
    more='<h2>'+('More guides' if en else 'Iba pang gabay')+'</h2><ul><li><a href="/puhunan/">'+('Puhunan: free costing and pricing app' if en else 'Puhunan: libreng costing at presyo ng produkto')+'</a></li>'
    for o in GUIDES:
        if o is g: continue
        od=o['en'] if en else o['tl']
        more+='<li><a href="/guides/'+('en/'+o['en_slug'] if en else o['tl_slug'])+'/">'+E(od['title'])+'</a></li>'
    more+='</ul>'
    note='<p class="note" style="margin-top:32px">'+('A guide from Dunong Asenso, free tools for business, savings and money. Figures are estimates; check current prices and rules. Not tax or legal advice. Updated ' if en else 'Gabay mula sa Dunong Asenso, libreng tools para sa negosyo, ipon at pera. Tantiya ang mga numero; i-check ang kasalukuyang presyo at patakaran. Hindi ito payo sa buwis o legal. Updated ')+DATE+'.</p>'
    h='<!DOCTYPE html>\n<!-- Made by Dunong (https://dunong.org). Free to use and share. Keep the visible "Made by Dunong" credit and do not sell it. -->\n<html lang="'+('en' if en else 'fil')+'">\n<head>\n<meta charset="utf-8">\n<link rel="icon" href="/favicon.ico?v=dl" sizes="48x48"><link rel="icon" href="/favicon.svg?v=dl" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v=dl"><meta name="theme-color" content="#1b6b3a">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
    h+='<title>'+E(d['title'])+' · Dunong Asenso</title>\n<meta name="description" content="'+E(d['desc'])+'">\n'
    h+='<link rel="canonical" href="'+url+'"><link rel="alternate" hreflang="fil" href="'+tlu+'"><link rel="alternate" hreflang="en" href="'+enu+'"><link rel="alternate" hreflang="x-default" href="'+tlu+'">\n'
    h+='<meta property="og:type" content="article"><meta property="og:site_name" content="Dunong Asenso">\n<meta property="og:title" content="'+E(d['title'])+'"><meta property="og:description" content="'+E(d['desc'])+'"><meta property="og:url" content="'+url+'">\n<meta property="og:image" content="https://asenso.dunong.org/og.png"><meta name="twitter:card" content="summary_large_image">\n'
    h+='<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False).replace('</','<\\/')+'</script>\n'+STYLE+EXTRA_CSS+LANGJS+'</head>\n<body>\n<header class="hero">\n <div class="nav"><a href="/guides/'+('en/' if en else '')+'">‹ '+('Guides' if en else 'Mga gabay')+'</a><span class="lsw">'+other+' · <a class="made" href="https://dunong.org" target="_blank" rel="noopener">Made by Dunong</a></span></div>\n'
    h+=' <small>'+('Guide · Costing and pricing' if en else 'Gabay · Costing at presyo')+'</small>\n <h1>'+E(d['title'])+'</h1>\n <p>'+d['lede']+'</p>\n</header>\n<main>\n<article class="art">\n'+toc+'\n'+body+'\n'+faqh+'\n'+refs(g['refs'],en)+'\n'+more+'\n'+note+'\n</article>\n</main>\n'+(FOOT_EN if en else FOOT_TL)
    out=os.path.join(ROOT,'guides',('en/' if en else '')+slug,'index.html')
    os.makedirs(os.path.dirname(out),exist_ok=True)
    # Keep a page's existing <title> and meta description: they are tuned by hand for search results.
    if os.path.exists(out):
        import re
        old=open(out).read()
        for pat in (r'<title>.*?</title>', r'<meta name="description" content="[^"]*">'):
            mo,mn=re.search(pat,old),re.search(pat,h)
            if mo and mn: h=h[:mn.start()]+mo.group(0)+h[mn.end():]
    open(out,'w').write(h)
    return out

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'costing_content.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'crosslinks.py')).read()); add_links(GUIDES)
for g in GUIDES:
    for en in (False,True): print(page(g,en))

# Dunong bar (lamp + strand name) at the top of every page, same as tools/guides/gen.py
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import dunong_bar
dunong_bar.apply_all(ROOT, "asenso")
import set_og
set_og.apply_all(ROOT)
