import json
from hiram_page import CSS

FAQ = [
    ("Paano kuwentahin ang 13th month pay?", "Kabuuang basic salary na kinita mo ngayong taon, hatiin sa 12. Halimbawa, ₱120,000 na basic salary sa isang taon = ₱10,000 na 13th month pay. Dapat itong matanggap hanggang Disyembre 24.",
     "How do I compute 13th month pay?", "Your total basic salary earned this year, divided by 12. For example, ₱120,000 in basic salary for the year = ₱10,000 in 13th month pay. It must be paid by December 24."),
    ("May tax ba ang 13th month pay?", "Walang tax hanggang ₱90,000, kasama ang iba pang bonus gaya ng Christmas bonus. Ang sobra lang sa ₱90,000 ang may tax.",
     "Is 13th month pay taxed?", "It is tax-free up to ₱90,000, counted together with other bonuses such as a Christmas bonus. Only the amount above ₱90,000 is taxed."),
    ("Magkano ang kaltas sa SSS, PhilHealth at Pag-IBIG sa 2026?", "SSS: 5% ng Monthly Salary Credit (₱5,000 hanggang ₱35,000). PhilHealth: 2.5% ng basic salary (₱10,000 hanggang ₱100,000). Pag-IBIG: 2% ng sahod, hanggang ₱200 kada buwan.",
     "How much are SSS, PhilHealth and Pag-IBIG deductions in 2026?", "SSS: 5% of the Monthly Salary Credit (₱5,000 to ₱35,000). PhilHealth: 2.5% of basic salary (₱10,000 to ₱100,000). Pag-IBIG: 2% of pay, up to ₱200 a month."),
    ("Kailan ako magsisimulang magbayad ng income tax?", "Kapag lumampas sa ₱20,833 kada buwan (₱250,000 kada taon) ang taxable na sahod mo, pagkatapos ibawas ang SSS, PhilHealth at Pag-IBIG. Exempt sa income tax ang minimum wage earner.",
     "When do I start paying income tax?", "When your taxable pay goes above ₱20,833 a month (₱250,000 a year), after SSS, PhilHealth and Pag-IBIG are deducted. Minimum wage earners are exempt from income tax."),
    ("Magkano ang kikitain ko sa MP2?", "Depende sa dibidendo na idinedeklara ng Pag-IBIG taon-taon. Sa 7.12% na dibidendo para sa 2025, ang ₱1,000 kada buwan sa loob ng 5 taon ay magiging mga ₱71,842 kapag compounded.",
     "How much will I earn with MP2?", "It depends on the dividend Pag-IBIG declares each year. At the 7.12% dividend for 2025, ₱1,000 a month for 5 years grows to about ₱71,842, compounded."),
    ("Naka-save ba o ipinapadala ang mga inilagay ko?", "Hindi. Sa phone mo lang ginagawa ang kuwenta at walang naitatago.",
     "Is what I enter saved or sent anywhere?", "No. Everything is worked out on your phone and nothing is kept."),
]

GUIDES_TL = [("🎁", "/guides/paano-kuwentahin-ang-13th-month-pay/", "Paano kuwentahin ang 13th month pay"),
             ("🧾", "/guides/kaltas-sa-sahod/", "Kaltas sa sahod: bakit mas maliit ang natatanggap mo"),
             ("🏛️", "/guides/sss-philhealth-pag-ibig-contribution/", "SSS, PhilHealth at Pag-IBIG contribution 2026"),
             ("🐷", "/guides/pag-ibig-mp2/", "Pag-IBIG MP2: magkano ang kikitain ng ipon mo"),
             ("📅", "/guides/arawang-sahod-sa-buwanang-sahod/", "Arawang sahod sa buwanang sahod: paano kuwentahin")]
GUIDES_EN = [("🎁", "/guides/en/how-to-compute-13th-month-pay/", "How to compute 13th month pay"),
             ("🧾", "/guides/en/salary-deductions-and-take-home-pay/", "Salary deductions: why your take-home pay is smaller"),
             ("🏛️", "/guides/en/sss-philhealth-pag-ibig-contributions-2026/", "SSS, PhilHealth and Pag-IBIG contributions 2026"),
             ("🐷", "/guides/en/pag-ibig-mp2-savings-guide/", "Pag-IBIG MP2: how much your savings can earn"),
             ("📅", "/guides/en/daily-rate-to-monthly-salary/", "Daily rate to monthly salary: how to convert it")]


def build(head0, style, dfam, analytics):
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a, _, _ in FAQ]}
    app_ld = {"@context": "https://schema.org", "@type": "WebApplication", "name": "Sahod", "url": "https://asenso.dunong.org/sahod/",
              "applicationCategory": "FinanceApplication", "operatingSystem": "Any (web browser)",
              "description": "Free Philippine salary calculator: take-home pay after SSS, PhilHealth, Pag-IBIG and withholding tax, 13th month pay with the ₱90,000 tax exemption, 2026 contribution table, and Pag-IBIG MP2 dividends.",
              "inLanguage": ["fil", "en"], "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
              "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"}}
    faq_html = "".join(f'<h3 data-ab="tl">{q}</h3><p data-ab="tl">{a}</p><h3 data-ab="en">{qe}</h3><p data-ab="en">{ae}</p>' for q, a, qe, ae in FAQ)
    cards = lambda gs, lg: f'<div class="cards" data-ab="{lg}">' + "".join(f'<a class="card" href="{h}"><span class="ic">{i}</span><h3>{t}</h3></a>' for i, h, t in gs) + '</div>'
    csp = ("default-src 'self'; script-src 'self' https://static.cloudflareinsights.com https://dunong.org 'sha256-QREiDDNiSvbdeLWVO7gSEO6p8SoD6UWQ3Ez2QTpUys0='; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
           "font-src https://fonts.gstatic.com; img-src 'self' data: https://dunong.org; connect-src 'self' https://cloudflareinsights.com https://*.cloudflareinsights.com; "
           "worker-src 'self'; manifest-src 'self'; "
           "object-src 'none'; base-uri 'none'; form-action 'none'")
    title = "Sahod · 13th month pay calculator, take-home pay, SSS, PhilHealth, Pag-IBIG at MP2"
    desc = "Libreng salary calculator 2026: take-home pay pagkatapos ng SSS, PhilHealth, Pag-IBIG at tax, 13th month pay na may ₱90,000 tax exemption, contribution table, at kita sa Pag-IBIG MP2."
    extra = """<style>
.lbl2{font-size:14px;color:var(--soft);margin:0 0 6px}
table.t tr.tot td{font-weight:700}
.warnp{color:light-dark(#9a1c14,#ffb4a9);font-weight:600;font-size:15px;margin:10px 0 0}
details.more{margin-top:12px}details.more summary{cursor:pointer;font-weight:600;color:var(--acd);min-height:44px;display:flex;align-items:center}details.more ul{margin:4px 0 0;font-size:15px}
.hero .s13{margin-top:16px;padding:12px 14px;border-radius:12px;background:rgba(0,0,0,.22);font-size:16px;max-width:40em}.hero .s13 a{color:#fff;font-weight:600}</style>"""
    return f"""{head0.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + chr(10) + f'<meta http-equiv="Content-Security-Policy" content="{csp}">')}<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://asenso.dunong.org/sahod/">
<link rel="manifest" href="/sahod/manifest.webmanifest">
<meta property="og:type" content="website"><meta property="og:site_name" content="Dunong Asenso"><meta property="og:title" content="Sahod · Magkano ang matatanggap mo?"><meta property="og:description" content="{desc}"><meta property="og:url" content="https://asenso.dunong.org/sahod/"><meta property="og:image" content="https://asenso.dunong.org/og.png"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps([app_ld, faq_ld], ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&family=Lora:ital@0;1&display=swap">
{style}
{CSS}
{extra}
<script src="/sahod/lang.js"></script>
</head>
<body>
<header class="hero">
 <div class="nav"><a href="/">‹ Dunong Asenso</a><span class="lsw"><button class="lgb" type="button" data-l="tl">Tagalog</button> <button class="lgb" type="button" data-l="en">English</button> · <a class="made" href="https://dunong.org" target="_blank" rel="noopener">Made by Dunong</a></span></div>
 <small>💵 Sahod</small>
 <h1 data-ab="tl">Magkano ba talaga ang matatanggap mo?</h1>
 <h1 data-ab="en">How much will you actually take home?</h1>
 <p data-ab="tl">Libreng salary calculator para sa 2026: take-home pay pagkatapos ng kaltas, 13th month pay, SSS, PhilHealth at Pag-IBIG contribution, at kita ng ipon sa Pag-IBIG MP2. Walang sign-up, walang ipinapadala.</p>
 <p data-ab="en">A free salary calculator for 2026: take-home pay after deductions, 13th month pay, SSS, PhilHealth and Pag-IBIG contributions, and what your Pag-IBIG MP2 savings can earn. No sign-up, nothing is sent.</p>
 <p class="s13" id="s13" hidden><span data-ab="tl">🎁 Dapat matanggap ang 13th month pay hanggang <b>Disyembre 24</b><span class="s13d"></span>. Kuwentahin ang sa iyo sa ibaba, o basahin ang <a href="/guides/paano-kuwentahin-ang-13th-month-pay/">gabay sa 13th month pay</a>.</span><span data-ab="en">🎁 13th month pay must be paid by <b>December 24</b><span class="s13d"></span>. Work out yours below, or read the <a href="/guides/en/how-to-compute-13th-month-pay/">13th month pay guide</a>.</span></p>
</header>
<main>
<section class="tool" aria-label="Sahod">
 <div class="tabs" role="tablist">
  <button type="button" role="tab" id="tab-net" aria-controls="netp" aria-selected="true"><span data-ab="tl">Take-home pay</span><span data-ab="en">Take-home pay</span></button>
  <button type="button" role="tab" id="tab-13" aria-controls="thp" aria-selected="false" tabindex="-1">13th month pay</button>
  <button type="button" role="tab" id="tab-con" aria-controls="conp" aria-selected="false" tabindex="-1"><span data-ab="tl">Kontribusyon</span><span data-ab="en">Contributions</span></button>
  <button type="button" role="tab" id="tab-mp2" aria-controls="mp2p" aria-selected="false" tabindex="-1">Pag-IBIG MP2</button>
 </div>

 <div id="netp" role="tabpanel" aria-labelledby="tab-net">
  <div class="grid">
   <label class="f"><span><span data-ab="tl">Buwanang basic salary</span><span data-ab="en">Monthly basic salary</span></span><input type="text" id="nbasic" inputmode="decimal" autocomplete="off" placeholder="₱ 20,000"></label>
   <label class="f"><span><span data-ab="tl">Iba pang taxable na kita kada buwan</span><span data-ab="en">Other taxable pay per month</span></span><input type="text" id="ntax" inputmode="decimal" autocomplete="off" placeholder="₱ 0"><small data-ab="tl">Overtime, holiday pay, taxable allowance</small><small data-ab="en">Overtime, holiday pay, taxable allowances</small></label>
   <label class="f"><span><span data-ab="tl">Non-taxable na allowance kada buwan</span><span data-ab="en">Non-taxable allowances per month</span></span><input type="text" id="nnon" inputmode="decimal" autocomplete="off" placeholder="₱ 0"><small data-ab="tl">Hal. rice o de minimis na allowance</small><small data-ab="en">E.g. rice or de minimis allowances</small></label>
   <label class="f"><span><span data-ab="tl">Paano ang sahod</span><span data-ab="en">How you are paid</span></span><select id="nfreq"><option value="semi" data-tl="Kinsenas (a-15 at a-30)" data-en="Twice a month (15th and 30th)">Kinsenas (a-15 at a-30)</option><option value="month" data-tl="Isang beses kada buwan" data-en="Once a month">Isang beses kada buwan</option></select></label>
   <label class="f chk"><input type="checkbox" id="nmwe"><span><span data-ab="tl">Minimum wage earner ako</span><span data-ab="en">I am a minimum wage earner</span></span></label>
  </div>
  <div id="nres" aria-live="polite"></div>
 </div>

 <div id="thp" role="tabpanel" aria-labelledby="tab-13" hidden>
  <div class="grid">
   <label class="f"><span><span data-ab="tl">Buwanang basic salary</span><span data-ab="en">Monthly basic salary</span></span><input type="text" id="tbasic" inputmode="decimal" autocomplete="off" placeholder="₱ 20,000"></label>
   <label class="f"><span><span data-ab="tl">Ilang buwan nagtrabaho ngayong taon</span><span data-ab="en">Months worked this year</span></span><input type="text" id="tmonths" inputmode="numeric" autocomplete="off" value="12"></label>
   <label class="f"><span><span data-ab="tl">Kabuuang kaltas sa absent o late na walang bayad</span><span data-ab="en">Total unpaid absences or lates</span></span><input type="text" id="tunpaid" inputmode="decimal" autocomplete="off" placeholder="₱ 0"></label>
   <label class="f"><span><span data-ab="tl">O kabuuang basic salary na kinita ngayong taon</span><span data-ab="en">Or total basic salary earned this year</span></span><input type="text" id="ttotal" inputmode="decimal" autocomplete="off" placeholder="₱"><small data-ab="tl">Opsyonal. Gamitin kung nagbago ang sahod mo.</small><small data-ab="en">Optional. Use it if your salary changed.</small></label>
   <label class="f"><span><span data-ab="tl">Iba pang bonus ngayong taon</span><span data-ab="en">Other bonuses this year</span></span><input type="text" id="tother" inputmode="decimal" autocomplete="off" placeholder="₱ 0"><small data-ab="tl">Hal. Christmas o mid-year bonus (para sa tax)</small><small data-ab="en">E.g. Christmas or mid-year bonus (for tax)</small></label>
  </div>
  <div id="tres" aria-live="polite"></div>
 </div>

 <div id="conp" role="tabpanel" aria-labelledby="tab-con" hidden>
  <div class="grid">
   <label class="f"><span><span data-ab="tl">Buwanang sahod</span><span data-ab="en">Monthly salary</span></span><input type="text" id="cpay" inputmode="decimal" autocomplete="off" placeholder="₱ 20,000"></label>
  </div>
  <div id="cres" aria-live="polite"></div>
 </div>

 <div id="mp2p" role="tabpanel" aria-labelledby="tab-mp2" hidden>
  <div class="grid">
   <label class="f"><span><span data-ab="tl">Hulog kada buwan</span><span data-ab="en">Savings per month</span></span><input type="text" id="mmonth" inputmode="decimal" autocomplete="off" placeholder="₱ 1,000"><small data-ab="tl">Pinakamababa: ₱500 bawat bayad</small><small data-ab="en">Minimum: ₱500 per payment</small></label>
   <label class="f"><span><span data-ab="tl">Isang bagsakang hulog sa simula</span><span data-ab="en">One-time amount at the start</span></span><input type="text" id="monce" inputmode="decimal" autocomplete="off" placeholder="₱ 0"></label>
   <label class="f"><span><span data-ab="tl">Dibidendo kada taon (%)</span><span data-ab="en">Dividend per year (%)</span></span><input type="text" id="mrate" inputmode="decimal" autocomplete="off"><small data-ab="tl">Huling dineklara: para sa 2025</small><small data-ab="en">Latest declared: for 2025</small></label>
   <label class="f"><span><span data-ab="tl">Dibidendo</span><span data-ab="en">Dividends</span></span><select id="mpay"><option value="comp" data-tl="Compounded (idagdag sa ipon)" data-en="Compounded (added to savings)">Compounded (idagdag sa ipon)</option><option value="annual" data-tl="Taunang payout" data-en="Paid out every year">Taunang payout</option></select></label>
  </div>
  <div id="mres" aria-live="polite"></div>
 </div>
 <p class="hint"><span data-ab="tl">Mga rate para sa 2026. Huling sinuri:</span><span data-ab="en">Rates for 2026. Last checked:</span> <span class="ratesChecked"></span></p>
 <p class="hint" id="tokasama"><span data-ab="tl">👥 <b>Para ito sa empleyado.</b> Ikaw ba ang nagpapasahod? Para sa may kasambahay o maliit na negosyo, gamitin ang <a href="/kasama/">Kasama</a>: payslip, hulog ng employer at due dates, gamit ang parehong rates.</span><span data-ab="en">👥 <b>This is for employees.</b> Do you pay wages? For a household with a kasambahay or a small business, use <a href="/kasama/">Kasama</a>: payslips, the employer share and due dates, using the same rates.</span></p>
</section>

<section class="art">
 <div data-ab="tl"><h2>Mga gabay tungkol sa sahod</h2></div>
 <div data-ab="en"><h2>Guides on pay</h2></div>
</section>
{cards(GUIDES_TL, "tl")}
{cards(GUIDES_EN, "en")}
<section class="art">
 <h2 data-ab="tl">Mga madalas itanong</h2><h2 data-ab="en">Frequently asked questions</h2>
 {faq_html}
 <p class="note" style="margin-top:28px" data-ab="tl">Tantiya lang ang resulta at hindi tax o legal na payo. Para sa pinakabagong patakaran, tingnan ang dole.gov.ph, bir.gov.ph, sss.gov.ph, philhealth.gov.ph at pagibigfund.gov.ph. Updated 2026-12-14.</p>
 <p class="note" style="margin-top:28px" data-ab="en">Results are estimates, not tax or legal advice. For the latest rules, see dole.gov.ph, bir.gov.ph, sss.gov.ph, philhealth.gov.ph and pagibigfund.gov.ph. Updated 2026-12-14.</p>
</section>
</main>
<footer class="lfoot" style="padding:22px max(4vw,16px);text-align:center;font-size:15px"><a href="/" style="font-weight:600">Dunong Asenso</a> · <a href="/tinda/" style="font-weight:600">Tinda</a> · <a href="/hiram/" style="font-weight:600">Hiram</a> · <a href="/guides/" style="font-weight:600" data-ab="tl">Mga gabay</a><a href="/guides/en/" style="font-weight:600" data-ab="en">Guides</a> · <a href="/privacy/" style="font-weight:600">Privacy</a></footer>
{dfam}
<script src="/sahod/rates.js"></script>
<script src="/sahod/app.js"></script>
{analytics}
</body>
</html>
"""
