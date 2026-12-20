#!/usr/bin/env python3
"""Builds the government loan guides, letter templates, business plan template and requirements checklist,
Tagalog + English (same page layout as pera_gen.py). References live in gob_refs.py; text in gob_*.py;
letters and the business plan in gob_tpl_data.py (also used for the Word downloads, see gob_docx.js).
Run: python3 tools/guides/gob_gen.py .   then: node tools/guides/gob_docx.js ."""
import json, os, html, sys
from urllib.parse import urlparse
ROOT=sys.argv[1] if len(sys.argv)>1 else '.'
_tpl=open(os.path.join(ROOT,'guides/tunay-na-interes-ng-online-loan/index.html')).read()
STYLE=_tpl[_tpl.index('<link rel="preconnect"'):_tpl.index('<script>document.addEventListener')]
STYLE=STYLE[:STYLE.index('<style>',STYLE.index('</style>'))] if STYLE.count('<style>')>1 else STYLE
FOOT_TL=_tpl[_tpl.index('<footer class="lfoot"'):]
FOOT_EN=FOOT_TL.replace('<a href="/guides/" style="font-weight:600">Mga gabay</a>','<a href="/guides/en/" style="font-weight:600">Guides</a>')
DATE='2026-12-21'
EXTRA_CSS='''<style>
.hero .nav a.made{opacity:1}
table.t{width:100%;border-collapse:collapse;margin:12px 0;font-size:16px}
table.t th,table.t td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
table.t th{background:var(--card)}
.tw{overflow-x:auto}
.warn{border-left:4px solid #b3261e;background:var(--card);padding:12px 16px;border-radius:0 12px 12px 0;margin:14px 0}
.tipb{border-left:4px solid #2f8f55;background:var(--card);padding:12px 16px;border-radius:0 12px 12px 0;margin:14px 0}
ol.refs{font-size:15px}ol.refs li{margin:6px 0;overflow-wrap:anywhere}
.tpl{border:1px dashed var(--line);border-radius:12px;padding:18px 20px;margin:14px 0;background:var(--card);font-size:16px;line-height:1.55;overflow-wrap:anywhere}
.tpl p{margin:0 0 10px}.tpl ul{margin:0 0 10px;padding-left:22px}.tpl h4{margin:14px 0 6px;font-size:16px}
.tpl .sig{margin:26px 0 2px;border-bottom:1px solid currentColor;width:min(260px,70%)}
.dl{display:inline-block;margin:4px 0 18px;font-weight:600}
table.bp td:first-child{width:38%;font-weight:600}table.bp td.ln{height:34px}
ul.chk{list-style:none;padding-left:4px}ul.chk li{margin:8px 0;padding-left:30px;position:relative}
ul.chk li::before{content:"";position:absolute;left:0;top:3px;width:18px;height:18px;border:2px solid currentColor;border-radius:4px}
@media print{.hero .nav,.toc,.cta,.dl,.dunong-bar,.dfam,footer,#faq,#faq~*{display:none!important}.tpl{border:none;background:none;padding:0;page-break-inside:avoid}h2{page-break-after:avoid}}
</style>
'''
LANGJS='<script>document.addEventListener(\'click\',function(e){var a=e.target.closest&&e.target.closest(\'a[hreflang]\');if(a){try{localStorage.setItem(\'asenso-lang\',a.getAttribute(\'hreflang\')===\'en\'?\'en\':\'tl\')}catch(x){}}})</script>\n'

HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'gob_refs.py')).read())
exec(open(os.path.join(HERE,'gob_tpl_data.py')).read())
OFFICIAL=('.gov.ph','pagibigfundservices.com','landbank.com')

def refs(keys,en):
    head='<h2 id="references">References</h2>' if en else '<h2 id="sanggunian">Mga sanggunian</h2>'
    gov,other='',''
    for k in keys:
        t,u=R[k]
        if en and k in EN_REF: t=EN_REF[k]
        li='<li><a href="'+html.escape(u)+'" target="_blank" rel="noopener">'+html.escape(t)+'</a> <span class="note">· '+urlparse(u).netloc.replace('www.','')+'</span></li>'
        if urlparse(u).netloc.endswith(OFFICIAL): gov+=li
        else: other+=li
    items=gov
    if other:
        lab=('Other references (not from the Philippine government). Used only where no government source covers the point, such as rates set by private banks and companies, news reports, and general money advice:' if en else 'Iba pang sanggunian (hindi galing sa gobyerno ng Pilipinas). Ginamit lang kung walang sanggunian ng gobyerno para rito, gaya ng rate na itinatakda ng pribadong bangko at kumpanya, balita, at pangkalahatang payo sa pera:')
        items=gov+'</ol><p class="note">'+lab+'</p><ol class="refs">'+other if gov else other
    note='<p class="note">'+('Checked on ' if en else 'Sinuri noong ')+DATE+('. Rates and rules change, so check the source before relying on a figure.' if en else '. Nagbabago ang rate at patakaran, kaya tingnan ang pinagmulan bago umasa sa isang numero.')+'</p>'
    return head+'<ol class="refs">'+items+'</ol>'+note

def letter_html(key,en):
    L=LETTERS[key]['en' if en else 'tl']
    out='<div class="tpl" lang="'+('en' if en else 'fil')+'">'; inlist=False
    for p in L['p']:
        if p.startswith('- '):
            if not inlist: out+='<ul>'; inlist=True
            out+='<li>'+html.escape(p[2:])+'</li>'; continue
        if inlist: out+='</ul>'; inlist=False
        if p=='[sig]': out+='<div class="sig"></div>'
        elif p.startswith('## '): out+='<h4>'+html.escape(p[3:])+'</h4>'
        else: out+='<p>'+html.escape(p)+'</p>'
    if inlist: out+='</ul>'
    out+='</div><a class="dl" href="/guides/files/'+L['file']+'.docx" download>'+('Download in Word (.docx)' if en else 'I-download sa Word (.docx)')+' ›</a>'
    return out

def bp_html(kind,en):
    i=1 if en else 0
    out=''
    for sec in BP:
        out+='<h3>'+html.escape(sec[i])+'</h3><div class="tw" tabindex="0"><table class="t bp"><tbody>'
        for f in sec[2]:
            val='' if kind=='form' else html.escape(f[3 if en else 2])
            out+='<tr><td>'+html.escape(f[i])+'</td><td'+(' class="ln"' if kind=='form' else '')+'>'+val+'</td></tr>'
        out+='</tbody></table></div>'
    if kind=='form':
        out+='<a class="dl" href="/guides/files/'+('Simple-Business-Plan-Template' if en else 'Simpleng-Business-Plan-Template')+'.docx" download>'+('Download in Word (.docx)' if en else 'I-download sa Word (.docx)')+' ›</a>'
    return out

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
    ch=g['cta_href']
    if isinstance(ch,tuple): ch=ch[1] if en else ch[0]
    cta='<div class="cta"><p>'+d['cta']+'</p><a class="btn" href="'+ch+'">'+g['cta_btn'][1 if en else 0]+' ›</a></div>'
    body=d['body'].replace('{CTA}',cta)
    import re as _re
    body=_re.sub(r'\{LETTER:(\w+)\}',lambda m:letter_html(m.group(1),en),body)
    body=body.replace('{BP:form}',bp_html('form',en)).replace('{BP:example}',bp_html('example',en))
    faqh='<h2 id="faq">'+('Frequently asked questions' if en else 'Mga madalas itanong')+'</h2>'+''.join('<h3>'+E(q)+'</h3><p>'+E(a)+'</p>' for q,a in faq)
    more='<h2>'+('More loan guides' if en else 'Iba pang gabay sa pautang')+'</h2><ul>'
    for o in sorted(GUIDES,key=lambda o:o['grp']!=g['grp']):
        if o is g: continue
        od=o['en'] if en else o['tl']
        more+='<li><a href="/guides/'+('en/'+o['en_slug'] if en else o['tl_slug'])+'/">'+E(od['title'])+'</a></li>'
    for u,t in (OLD_EN if en else OLD_TL): more+='<li><a href="'+u+'">'+E(t)+'</a></li>'
    more+='<li><a href="/hiram/">'+('Hiram: free loan calculator' if en else 'Hiram: libreng loan calculator')+'</a></li></ul>'
    note='<p class="note" style="margin-top:32px">'+('A guide from Dunong Asenso, free tools for business, savings and money. Figures are estimates; check current rates and rules. This is general information, not financial, tax or legal advice for your situation. Updated ' if en else 'Gabay mula sa Dunong Asenso, libreng tools para sa negosyo, ipon at pera. Tantiya ang mga numero; i-check ang kasalukuyang rate at patakaran. Pangkalahatang impormasyon ito, hindi payo sa pinansiyal, buwis o legal para sa sitwasyon mo. Updated ')+DATE+'.</p>'
    h='<!DOCTYPE html>\n<!-- Made by Dunong (https://dunong.org). Free to use and share. Keep the visible "Made by Dunong" credit and do not sell it. -->\n<html lang="'+('en' if en else 'fil')+'">\n<head>\n<meta charset="utf-8">\n<link rel="icon" href="/favicon.ico?v=dl" sizes="48x48"><link rel="icon" href="/favicon.svg?v=dl" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v=dl"><meta name="theme-color" content="#1b6b3a">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
    st,sd=SEO.get(('en/' if en else '')+slug) or SEO.get(slug) or (d['title'],d['desc'])
    h+='<title>'+E(st)+' · Dunong Asenso</title>\n<meta name="description" content="'+E(sd)+'">\n'
    h+='<link rel="canonical" href="'+url+'"><link rel="alternate" hreflang="fil" href="'+tlu+'"><link rel="alternate" hreflang="en" href="'+enu+'"><link rel="alternate" hreflang="x-default" href="'+tlu+'">\n'
    h+='<meta property="og:type" content="article"><meta property="og:site_name" content="Dunong Asenso">\n<meta property="og:title" content="'+E(d['title'])+'"><meta property="og:description" content="'+E(d['desc'])+'"><meta property="og:url" content="'+url+'">\n<meta property="og:image" content="https://asenso.dunong.org/og.png"><meta name="twitter:card" content="summary_large_image">\n'
    h+='<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False).replace('</','<\\/')+'</script>\n'+STYLE+EXTRA_CSS+LANGJS+'</head>\n<body>\n<header class="hero">\n <div class="nav"><a href="/guides/'+('en/' if en else '')+'">‹ '+('Guides' if en else 'Mga gabay')+'</a><span class="lsw">'+other+' · <a class="made" href="https://dunong.org" target="_blank" rel="noopener">Made by Dunong</a></span></div>\n'
    h+=' <small>'+('Guide · ' if en else 'Gabay · ')+GRP[g['grp']][1 if en else 0]+'</small>\n <h1>'+E(d['title'])+'</h1>\n <p>'+d['lede']+'</p>\n</header>\n<main>\n<article class="art">\n'+toc+'\n'+body+'\n'+faqh+'\n'+refs(g['refs'],en)+'\n'+more+'\n'+note+'\n</article>\n</main>\n'+(FOOT_EN if en else FOOT_TL)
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

OLD_TL=[('/guides/sss-salary-loan/','SSS Salary Loan: magkano, hulog at paano mag-apply'),('/guides/pag-ibig-multi-purpose-loan/','Pag-IBIG Multi-Purpose Loan'),('/guides/calamity-loan-sss-at-pag-ibig/','Calamity Loan ng SSS at Pag-IBIG'),('/guides/saan-pinakamura-mangutang/','Saan pinakamura mangutang?')]
OLD_EN=[('/guides/en/sss-salary-loan-guide/','SSS Salary Loan: how much, payments and how to apply'),('/guides/en/pag-ibig-multi-purpose-loan-guide/','Pag-IBIG Multi-Purpose Loan'),('/guides/en/sss-and-pag-ibig-calamity-loan-guide/','SSS and Pag-IBIG Calamity Loans'),('/guides/en/cheapest-way-to-borrow-money-philippines/','Where is it cheapest to borrow?')]
GUIDES=[]
for f in ('gob_utang.py','gob_sss.py','gob_gsis.py','gob_pagibig.py','gob_negosyo.py','gob_saka.py','gob_lgu.py','gob_tpl.py','gob_check.py'):
    if os.path.exists(os.path.join(HERE,f)): exec(open(os.path.join(HERE,f)).read())
for g in GUIDES:
    for en in (False,True): print(page(g,en))
json.dump({'LETTERS':LETTERS,'BP':BP},open('/tmp/gob_tpl.json','w'),ensure_ascii=False)

if os.environ.get('NO_POST'): sys.exit(0)
# Dunong bar (lamp + strand name) at the top of every page, same as tools/guides/gen.py
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import dunong_bar
dunong_bar.apply_all(ROOT, "asenso")
import set_og
set_og.apply_all(ROOT)
