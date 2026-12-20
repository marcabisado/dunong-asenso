#!/usr/bin/env python3
"""Builds the online-loans track of Dunong Asenso: the Hiram page and 4 guides (TL + EN)."""
import json, re, sys, html
from pathlib import Path

ROOT = Path(sys.argv[1])
SITE = "https://asenso.dunong.org"
DATE = "2026-12-13"
tpl = (ROOT / "guides/paano-maglista-ng-utang/index.html").read_text()
STYLE = re.search(r"<style>.*?</style>", tpl, re.S).group(0)
DFAM = re.search(r"<!-- dunong-family -->.*?<!-- /dunong-family -->", tpl, re.S).group(0).replace(' aria-current="page"', '').replace('<em>Nandito ka</em>', '')
# keep "Nandito ka" marker on Asenso: re-add for our pages
DFAM = re.sub(r'<a class="dfam-c" href="/">(<b>.*?Dunong Asenso</b><span>[^<]*</span>)',
              r'<a class="dfam-c" href="/" aria-current="page">\1<em>Nandito ka</em>', DFAM, count=1)
ANALYTICS = re.search(r"<!-- Cloudflare Web Analytics -->.*?<!-- End Cloudflare Web Analytics -->", tpl, re.S).group(0)
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&family=Lora:ital@0;1&display=swap" media="print" onload="this.media=\'all\'">'
HEAD0 = '''<!DOCTYPE html>
<!-- Made by Dunong (https://dunong.org). Free to use and share. Keep the visible "Made by Dunong" credit and do not sell it. -->
<html lang="{hl}">
<head>
<meta charset="utf-8">
<link rel="icon" href="/favicon.ico?v=dl" sizes="48x48"><link rel="icon" href="/favicon.svg?v=dl" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v=dl"><meta name="theme-color" content="#1b6b3a">
<meta name="viewport" content="width=device-width,initial-scale=1">
'''
EXTRA_CSS = """<style>
.hero .nav a.made{opacity:1}
table.t{width:100%;border-collapse:collapse;margin:12px 0;font-size:16px}
.tw{overflow-x:auto;margin:12px 0}.tw table.t{margin:0;min-width:100%}@media(max-width:420px){table.t{font-size:14px}table.t th,table.t td{padding:6px}}
table.t th,table.t td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
table.t th{background:var(--card)}
ol.refs{font-size:15px}ol.refs li{margin:6px 0;overflow-wrap:anywhere}
.warn{border-left:4px solid #b3261e;background:var(--card);padding:12px 16px;border-radius:0 12px 12px 0;margin:14px 0}
</style>"""
LANGJS = "<script>document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[hreflang]');if(a){try{localStorage.setItem('asenso-lang',a.getAttribute('hreflang')==='en'?'en':'tl')}catch(x){}}})</script>"

def esc(s): return html.escape(s, quote=True)
def strip(s): return re.sub(r"<[^>]+>", "", s)

def refs_html(refs, lang, date=DATE):
    if not refs: return ""
    tl = lang == "tl"
    head = '<h2 id="sanggunian">Mga sanggunian</h2>' if tl else '<h2 id="references">References</h2>'
    note = ('<p class="note">Sinuri noong ' if tl else '<p class="note">Checked on ') + date + ('. Puwedeng magbago ang mga patakaran, kaya laging tingnan ang opisyal na website ng ahensya.</p>' if tl else '. Rules can change, so always check the agency\'s official website.</p>')
    from urllib.parse import urlparse
    items = "".join(f'<li><a href="{esc(u)}" target="_blank" rel="noopener">{esc(t)}</a> <span class="note">· {urlparse(u).netloc.replace("www.","")}</span></li>' for t, u in refs)
    return f'{head}<ol class="refs">{items}</ol>{note}\n'

def cta(lang):
    if lang == "tl":
        return '<div class="cta"><p>Kuwentahin ang tunay na interes ng loan mo, o gumawa ng plano sa pagbayad, gamit ang Hiram. Libre at walang sign-up.</p><a class="btn" href="/hiram/">Buksan ang Hiram ›</a></div>'
    return '<div class="cta"><p>Work out the true interest of your loan, or make a payoff plan, with Hiram. Free, no sign-up.</p><a class="btn" href="/hiram/">Open Hiram ›</a></div>'

def guide(g, lang, other):
    tl = lang == "tl"
    D = g.get("date", DATE)
    url = f"{SITE}/guides/{'' if tl else 'en/'}{g['slug']}/"
    ourl = f"{SITE}/guides/{'en/' if tl else ''}{other['slug']}/"
    fil_url, en_url = (url, ourl) if tl else (ourl, url)
    faq = g["faq"]
    ld = [
        {"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["desc"], "url": url,
         "inLanguage": "fil" if tl else "en", "author": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"},
         "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"}, "dateModified": D},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Dunong Asenso", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Gabay" if tl else "Guides", "item": SITE + ("/guides/" if tl else "/guides/en/")},
            {"@type": "ListItem", "position": 3, "name": g["title"], "item": url}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faq]},
    ]
    toc = "".join(f'<a href="#{i}">{t}</a>' for i, t in g["toc"])
    if g.get("refs"): pass
    faqh = "".join(f"<h3>{esc(q)}</h3><p>{a}</p>" for q, a in faq)
    rel = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in g["related"])
    body = g["body"].replace("{{CTA}}", cta(lang))
    if tl:
        nav = f'<div class="nav"><a href="/guides/">‹ Mga gabay</a><span class="lsw"><b>Tagalog</b> · <a href="/guides/en/{other["slug"]}/" hreflang="en" lang="en">English</a> · <a class="made" href="https://dunong.org" target="_blank" rel="noopener">Made by Dunong</a></span></div>'
        labels = ("Laman ng gabay", "Mga madalas itanong", "Iba pang gabay",
                  f"Gabay mula sa Dunong Asenso, libreng tools para sa negosyo, ipon at pera. Hindi ito legal na payo. Updated {D}.",
                  '<a href="/" style="font-weight:600">Dunong Asenso</a> · <a href="/guides/" style="font-weight:600">Mga gabay</a> · <a href="/privacy/" style="font-weight:600">Privacy</a>', "Laman")
    else:
        nav = f'<div class="nav"><a href="/guides/en/">‹ Guides</a><span class="lsw"><a href="/guides/{other["slug"]}/" hreflang="fil" lang="fil">Tagalog</a> · <b>English</b> · <a class="made" href="https://dunong.org" target="_blank" rel="noopener">Made by Dunong</a></span></div>'
        labels = ("In this guide", "Frequently asked questions", "More guides",
                  f"A guide from Dunong Asenso, free tools for business, savings and money. This is not legal advice. Updated {D}.",
                  '<a href="/" style="font-weight:600">Dunong Asenso</a> · <a href="/guides/en/" style="font-weight:600">Guides</a> · <a href="/privacy/" style="font-weight:600">Privacy</a>', "Contents")
    out = HEAD0.format(hl="fil" if tl else "en")
    out += f'<title>{esc(g["title"])} · Dunong Asenso</title>\n<meta name="description" content="{esc(g["desc"])}">\n'
    out += f'<link rel="canonical" href="{url}"><link rel="alternate" hreflang="fil" href="{fil_url}"><link rel="alternate" hreflang="en" href="{en_url}"><link rel="alternate" hreflang="x-default" href="{fil_url}">\n'
    out += f'<meta property="og:type" content="article"><meta property="og:site_name" content="Dunong Asenso">\n<meta property="og:title" content="{esc(g["title"])}"><meta property="og:description" content="{esc(g["desc"])}"><meta property="og:url" content="{url}">\n'
    out += '<meta property="og:image" content="https://asenso.dunong.org/og.png"><meta name="twitter:card" content="summary_large_image">\n'
    out += f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n{FONTS}\n{STYLE}\n{EXTRA_CSS}\n{LANGJS}\n</head>\n<body>\n'
    out += f'<header class="hero">\n {nav}\n <small>{g["small"]}</small>\n <h1>{esc(g["title"])}</h1>\n <p>{g["intro"]}</p>\n</header>\n<main>\n<article class="art">\n'
    out += f'<nav class="toc" aria-label="{labels[5]}"><b>{labels[0]}</b>{toc}<a href="#faq">FAQ</a><a href="#{"sanggunian" if tl else "references"}">{"Sanggunian" if tl else "References"}</a></nav>\n'
    out += body.strip() + "\n"
    out += f'<h2 id="faq">{labels[1]}</h2>{faqh}\n'
    out += refs_html(g.get("refs", []), lang, D)
    out += f'<h2>{labels[2]}</h2><ul>{rel}</ul>\n'
    out += f'<p class="note" style="margin-top:32px">{labels[3]}</p>\n</article>\n</main>\n'
    out += f'<footer class="lfoot" style="padding:22px max(4vw,16px);text-align:center;font-size:15px">{labels[4]}</footer>\n{DFAM}\n{ANALYTICS}\n</body>\n</html>\n'
    d = ROOT / "guides" / ("" if tl else "en") / g["slug"]
    d.mkdir(parents=True, exist_ok=True)
    # Keep a page's existing <title> and meta description: they are tuned by hand for search results.
    f = d / "index.html"
    if f.exists():
        old = f.read_text()
        for pat in (r'<title>.*?</title>', r'<meta name="description" content="[^"]*">'):
            mo, mn = re.search(pat, old), re.search(pat, out)
            if mo and mn: out = out[:mn.start()] + mo.group(0) + out[mn.end():]
    f.write_text(out)

sys.path.insert(0, str(Path(__file__).parent))
from content import GUIDES  # list of (tl, en)
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'crosslinks.py')).read()); add_links(GUIDES)
for tlg, eng in GUIDES:
    guide(tlg, "tl", eng)
    guide(eng, "en", tlg)
print("guides:", len(GUIDES) * 2)

# ---------- Hiram page ----------
from hiram_page import build
(ROOT / "hiram").mkdir(exist_ok=True)
(ROOT / "hiram/index.html").write_text(build(HEAD0.format(hl="fil"), STYLE, DFAM, ANALYTICS))
print("hiram ok")

# ---------- Sahod page ----------
from sahod_page import build as build_sahod
(ROOT / "sahod").mkdir(exist_ok=True)
(ROOT / "sahod/index.html").write_text(build_sahod(HEAD0.format(hl="fil"), STYLE, DFAM, ANALYTICS))
print("sahod ok")

# Dunong bar (lamp + strand name) at the top of every page with the Dunong strip
sys.path.insert(0, str(Path(__file__).parent.parent))
import dunong_bar
dunong_bar.apply_all(str(ROOT), "asenso")
import set_og
set_og.apply_all(str(ROOT))
