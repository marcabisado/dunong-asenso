import json

FAQ = [
    ("Ano ang ibig sabihin ng tunay na interes?", "Ito ang kabuuang gastos ng utang, interes at lahat ng fee, kumpara sa perang talagang natanggap mo, ginawang kada buwan. Dito mo maihahambing nang patas ang iba't ibang alok.",
     "What is the true interest rate?", "It is the total cost of the loan, interest plus every fee, compared with the cash you actually received, turned into a monthly rate. It lets you compare offers fairly."),
    ("Bakit mas mataas ang lumabas kaysa sa sinabi ng app?", "Kadalasan dahil may fee na ibinawas bago ibigay ang pera, dahil maikli ang termino, o dahil ang interes ay kinuwenta sa buong halaga kahit paliit na ang balanse.",
     "Why is the result higher than what the app said?", "Usually because a fee was taken out before you got the money, because the term is short, or because interest is charged on the full amount even as your balance goes down."),
    ("Ano ang legal na limit sa interes ng online loan?", "Mula Abril 1, 2026, para sa unsecured na loan na ₱10,000 pababa at hanggang 4 na buwan mula sa lending o financing company: 6% kada buwan na interes, 12% kada buwan kasama ang fees, 5% kada buwan na multa sa late, at hindi lalampas sa 100% ng hiniram ang kabuuang singil (SEC MC 14, s. 2025).",
     "What is the legal limit on online loan interest?", "From April 1, 2026, for unsecured loans of ₱10,000 or less up to 4 months from a lending or financing company: 6% a month interest, 12% a month with fees, 5% a month late penalty, and total charges no more than 100% of the amount borrowed (SEC MC 14, s. 2025)."),
    ("Gumagana ba ito para sa SSS at Pag-IBIG loan?", "Oo, pati ang Calamity Loan ng SSS at Pag-IBIG. Sa tab na SSS at Pag-IBIG, ilagay ang salary credit mo sa SSS o ang ipon mo sa Pag-IBIG. Kinukuwenta nito ang puwedeng hiramin, ang fees, ang hulog kada buwan at ang tunay na interes. Para sa bangko at coop, gamitin ang Hulugan sa bangko, coop o iba pa.",
     "Does it work for SSS and Pag-IBIG loans?", "Yes, including the SSS and Pag-IBIG Calamity Loans. In the SSS and Pag-IBIG tab, enter your SSS salary credit or your Pag-IBIG savings. It works out how much you can borrow, the fees, the monthly payment and the true interest. For banks and coops, use Bank, coop or other installment loan."),
    ("Saan pinakamura mangutang?", "Kadalasan sa SSS at Pag-IBIG: ang Calamity Loan kapag may state of calamity, sunod ang SSS Salary Loan at ang Pag-IBIG Multi-Purpose Loan. Mas mahal ang credit card, at pinakamahal ang online lending app at 5-6. Sa tab na Ihambing, makikita mo kung alin ang pinakamura para sa iyo.",
     "Where is it cheapest to borrow?", "Usually SSS and Pag-IBIG: the Calamity Loans when a state of calamity is declared, then the SSS Salary Loan and the Pag-IBIG Multi-Purpose Loan. Credit cards cost more, and online lending apps and 5-6 cost the most. The Compare tab shows which is cheapest for you."),
    ("Naka-save ba o ipinapadala ang mga inilagay ko?", "Walang ipinapadala. Ang listahan sa Plano sa pagbayad ay naka-save lang sa browser ng phone mo para hindi mawala pagbalik mo.",
     "Is what I enter saved or sent anywhere?", "Nothing is sent. The list in the payoff planner is saved only in your phone's browser so it is there when you come back."),
]

CSS = """<style>
.hero .nav a.made{opacity:1}
.lsw .lgb{border:1px solid rgba(240,248,234,.55);background:transparent;border-radius:999px;padding:4px 12px;min-height:40px;font:600 14px Outfit,system-ui,sans-serif;color:#f0f8ea;cursor:pointer}
.lsw .lgb[aria-pressed=true]{background:#f0f8ea;color:#0f3d21}
html[data-l=en] [data-ab=tl],html[data-l=tl] [data-ab=en],html:not([data-l]) [data-ab=en]{display:none}
.tool{max-width:760px;margin:0 auto 40px;background:var(--card);border:1px solid var(--line);border-radius:20px;padding:clamp(16px,3vw,28px)}
.tabs{display:flex;gap:6px;margin:0 0 18px;flex-wrap:wrap}
.tabs button{flex:1 1 150px;min-height:48px;border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:999px;font:600 16px Outfit,system-ui,sans-serif;cursor:pointer;padding:0 14px}
.tabs button[aria-selected=true]{background:#1b6b3a;border-color:#1b6b3a;color:#fff}
[hidden]{display:none!important}
fieldset{border:0;margin:0;padding:0}
.seg{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}
.seg label{display:flex;align-items:center;gap:8px;border:1px solid var(--line);border-radius:12px;padding:10px 12px;background:var(--bg);cursor:pointer;flex:1 1 220px;font-weight:600;font-size:15px}
.seg input{accent-color:#1b6b3a;width:18px;height:18px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,210px),1fr));gap:12px 14px;margin:0 0 12px}
.f{display:flex;flex-direction:column;gap:4px;font-size:15px;font-weight:600}
.f small{font-weight:400;color:var(--soft);font-size:13px}
input[type=text],select{width:100%;min-height:46px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--ink);font:17px Outfit,system-ui,sans-serif;padding:8px 12px}
input:focus-visible,select:focus-visible,button:focus-visible,a:focus-visible{outline:3px solid #2f8f55;outline-offset:2px}
.duo{display:flex;gap:8px}.duo input{flex:0 0 38%}.duo select{flex:1 1 auto}
.rcard{margin-top:16px;border-radius:16px;border:1px solid var(--line);background:var(--bg);padding:18px}
.rcard.badc{border-color:#b3261e}
.lbl{margin:0;color:var(--soft);font-size:14px;font-weight:600}
.big1{margin:2px 0 2px;font-size:clamp(26px,5vw,34px);font-weight:700;line-height:1.15;color:var(--acd)}
.sub1{margin:0 0 12px;color:var(--soft);font-size:15px}
.lines .row{display:flex;justify-content:space-between;gap:12px;padding:7px 0;border-top:1px solid var(--line);font-size:16px}
.lines .row span{flex:1 1 55%}.lines .row b{flex:0 1 auto;text-align:right}.lines .row.big{font-size:17px}.lines .row.big b{color:var(--acd)}
.bars{margin:14px 0 6px;display:grid;gap:8px}
.bar{display:grid;grid-template-columns:minmax(0,9.5em) 1fr auto;gap:10px;align-items:center;font-size:14px}
.track{height:12px;border-radius:999px;background:var(--line);overflow:hidden}
.track i{display:block;height:100%;border-radius:999px}
.track i.you{background:#2f8f55}.track i.bad{background:#b3261e}.track i.cap{background:#8a7a2a}
.verdict{margin-top:12px;border-radius:12px;padding:12px 14px;border-left:5px solid}
.verdict p,.verdict ul{margin:6px 0 0}.verdict.ok{border-color:#2f8f55;background:light-dark(#eaf6ee,#13281a)}
.verdict.bad{border-color:#b3261e;background:light-dark(#fbeceb,#2d1513)}.verdict.info{border-color:#8a7a2a;background:light-dark(#f7f3e3,#26230f)}
.verdict a{display:inline-block;margin-top:6px;font-weight:600}
.hint{color:var(--soft);font-size:14px;margin:10px 0 0}
.debt{border:1px solid var(--line);border-radius:14px;padding:12px 14px 14px;margin:0 0 12px;background:var(--bg);display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,160px),1fr));gap:10px}
.debt legend{font-weight:700;padding:0 6px;font-size:15px}
.debt label{display:flex;flex-direction:column;gap:4px;font-size:14px;font-weight:600}
.rm,.add{min-height:44px;border-radius:999px;border:1px solid var(--line);background:transparent;color:var(--acd);font:600 15px Outfit,system-ui,sans-serif;cursor:pointer;padding:0 16px;align-self:end}
.add{margin:0 0 16px}
.chk{flex-direction:row!important;align-items:center;gap:10px!important;align-self:end;min-height:46px}.chk input{width:20px;height:20px;accent-color:#1b6b3a;flex:0 0 auto}
details.sched{margin-top:12px;max-width:100%}details.sched:not([open]) .tw{display:none}details.sched summary{cursor:pointer;font-weight:600;color:var(--acd);min-height:44px;display:flex;align-items:center}
.tw{overflow-x:auto}table.t{width:100%;border-collapse:collapse;margin:8px 0;font-size:14px}table.t th,table.t td{border:1px solid var(--line);padding:6px 8px;text-align:right;white-space:nowrap}table.t th{background:var(--card)}table.t td:first-child,table.t th:first-child{text-align:left}
.box{border:1px solid var(--line);border-radius:14px;padding:10px 14px 2px;margin:0 0 12px}.box legend{font-weight:700;padding:0 6px;font-size:15px}
.opt{border-top:1px solid var(--line);padding:12px 0}.opt:first-of-type{border-top:0}.opt h3{margin:0 0 2px;font-size:18px;display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center}
.tag{font-size:13px;font-weight:700;border-radius:999px;padding:2px 10px;background:#1b6b3a;color:#fff}.opt .rate{margin:0;font-size:17px;font-weight:700;color:var(--acd)}
.opt .lines{margin-top:6px}.opt .warn{margin:6px 0 0;font-size:15px;color:light-dark(#8c1d18,#ffb4ab)}
ol.rank{list-style:none;margin:8px 0 0;padding:0}
ol.order{margin:6px 0 10px}
@media(max-width:420px){.bar{grid-template-columns:1fr auto}.bar .track{grid-column:1/-1;grid-row:2}}
</style>"""


def build(head0, style, dfam, analytics):
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a, _, _ in FAQ]}
    app_ld = {"@context": "https://schema.org", "@type": "WebApplication", "name": "Hiram", "url": "https://asenso.dunong.org/hiram/",
              "applicationCategory": "FinanceApplication", "operatingSystem": "Any (web browser)",
              "description": "Free loan calculator for Filipinos: the true monthly interest of online loans with fees and the SEC limits, SSS Salary Loan and Pag-IBIG Multi-Purpose Loan payments, bank installment loans, a comparison of which loan is cheapest for you, and a payoff plan for several loans.",
              "inLanguage": ["fil", "en"], "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
              "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"}}
    faq_html = "".join(f'<h3 data-ab="tl">{q}</h3><p data-ab="tl">{a}</p><h3 data-ab="en">{qe}</h3><p data-ab="en">{ae}</p>' for q, a, qe, ae in FAQ)
    csp = ("default-src 'self'; script-src 'self' https://static.cloudflareinsights.com https://dunong.org 'sha256-QREiDDNiSvbdeLWVO7gSEO6p8SoD6UWQ3Ez2QTpUys0='; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
           "font-src https://fonts.gstatic.com; img-src 'self' data: https://dunong.org; connect-src 'self' https://cloudflareinsights.com https://*.cloudflareinsights.com; "
           "worker-src 'self'; manifest-src 'self'; "
           "object-src 'none'; base-uri 'none'; form-action 'none'")
    title = "Hiram · Loan calculator: online loan, SSS at Pag-IBIG Salary at Calamity Loan"
    desc = "Libreng loan calculator: tunay na interes ng online loan kasama ang fees, hulog sa SSS Salary at Calamity Loan, Pag-IBIG Multi-Purpose at Calamity Loan, hulugan sa bangko, at plano para matapos ang utang."
    return f"""{head0.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + chr(10) + f'<meta http-equiv="Content-Security-Policy" content="{csp}">')}<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://asenso.dunong.org/hiram/">
<link rel="manifest" href="/hiram/manifest.webmanifest">
<meta property="og:type" content="website"><meta property="og:site_name" content="Dunong Asenso"><meta property="og:title" content="Hiram · Magkano ba talaga ang utang mo?"><meta property="og:description" content="{desc}"><meta property="og:url" content="https://asenso.dunong.org/hiram/"><meta property="og:image" content="https://asenso.dunong.org/og.png"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps([app_ld, faq_ld], ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&family=Lora:ital@0;1&display=swap">
{style}
{CSS}
<script src="/hiram/lang.js"></script>
</head>
<body>
<header class="hero">
 <div class="nav"><a href="/">‹ Dunong Asenso</a><span class="lsw"><button class="lgb" type="button" data-l="tl">Tagalog</button> <button class="lgb" type="button" data-l="en">English</button> · <a class="made" href="https://dunong.org" target="_blank" rel="noopener">Made by Dunong</a></span></div>
 <small>🧮 Hiram</small>
 <h1 data-ab="tl">Magkano ba talaga ang utang mo?</h1>
 <h1 data-ab="en">How much does your loan really cost?</h1>
 <p data-ab="tl">Libreng loan calculator para sa online loan, SSS Salary Loan, Pag-IBIG Multi-Purpose Loan, at hulugan sa bangko o coop. Alamin ang tunay na interes, ihambing kung saan pinakamura mangutang, at gumawa ng plano para matapos ang utang. Walang sign-up, walang ipinapadala.</p>
 <p data-ab="en">A free loan calculator for online loans, the SSS Salary Loan, the Pag-IBIG Multi-Purpose Loan, and bank or coop installment loans. See the true interest, compare where it is cheapest to borrow, and make a plan to finish your debts. No sign-up, nothing is sent.</p>
</header>
<main>
<section class="tool" aria-label="Hiram">
 <div class="tabs" role="tablist">
  <button type="button" role="tab" id="tab-cost" aria-controls="calc" aria-selected="true"><span data-ab="tl">Tunay na gastos</span><span data-ab="en">True cost</span></button>
  <button type="button" role="tab" id="tab-gov" aria-controls="govp" aria-selected="false" tabindex="-1"><span data-ab="tl">SSS at Pag-IBIG</span><span data-ab="en">SSS and Pag-IBIG</span></button>
  <button type="button" role="tab" id="tab-cmp" aria-controls="cmp" aria-selected="false" tabindex="-1"><span data-ab="tl">Ihambing</span><span data-ab="en">Compare</span></button>
  <button type="button" role="tab" id="tab-plan" aria-controls="planner" aria-selected="false" tabindex="-1"><span data-ab="tl">Plano sa pagbayad</span><span data-ab="en">Payoff plan</span></button>
 </div>

 <div id="calc" role="tabpanel" aria-labelledby="tab-cost">
  <fieldset class="seg"><legend class="lbl" style="width:100%;margin-bottom:6px"><span data-ab="tl">Ano ang alam mo tungkol sa loan?</span><span data-ab="en">What do you know about the loan?</span></legend>
   <label><input type="radio" name="mode" value="a" checked><span><span data-ab="tl">Natanggap ko at hulog</span><span data-ab="en">What I got and the payments</span></span></label>
   <label><input type="radio" name="mode" value="b"><span><span data-ab="tl">Interes at fees (lending app)</span><span data-ab="en">Interest and fees (lending app)</span></span></label>
   <label><input type="radio" name="mode" value="c"><span><span data-ab="tl">Hulugan sa bangko, coop o iba pa</span><span data-ab="en">Bank, coop or other installment loan</span></span></label>
  </fieldset>

  <div id="who" class="grid">
   <label class="f"><span><span data-ab="tl">Saan ka nangutang?</span><span data-ab="en">Who did you borrow from?</span></span><select id="src">
    <option value="lc" data-tl="Lending o financing company, o loan app" data-en="Lending or financing company, or a loan app">Lending o financing company, o loan app</option>
    <option value="person" data-tl="Indibidwal (5-6, kapitbahay, kakilala)" data-en="A person (5-6, a neighbor, a friend)">Indibidwal (5-6, kapitbahay, kakilala)</option>
    <option value="card" data-tl="Credit card" data-en="Credit card">Credit card</option>
    <option value="bank" data-tl="Bangko" data-en="Bank">Bangko</option>
    <option value="pawn" data-tl="Pawnshop (sanla)" data-en="Pawnshop">Pawnshop (sanla)</option>
    <option value="coop" data-tl="Kooperatiba" data-en="Cooperative">Kooperatiba</option></select></label>
   <label class="f"><span><span data-ab="tl">Kailan ka nangutang o nag-renew?</span><span data-ab="en">When did you borrow or renew?</span></span><input type="date" id="ldate"></label>
   <label class="f"><span><span data-ab="tl">Multa kapag late, kada buwan (%)</span><span data-ab="en">Late penalty per month (%)</span></span><input type="text" id="pen" inputmode="decimal" autocomplete="off" placeholder="5"><small data-ab="tl">Opsyonal, kung nakasulat sa kontrata.</small><small data-ab="en">Optional, if written in the contract.</small></label>
  </div>
 <div id="fa" class="grid">
   <label class="f"><span><span data-ab="tl">Perang talagang natanggap mo</span><span data-ab="en">Cash you actually received</span></span><input type="text" id="recv" inputmode="decimal" autocomplete="off" placeholder="₱ 4,750"></label>
   <label class="f"><span><span data-ab="tl">Halaga ng bawat bayad</span><span data-ab="en">Amount of each payment</span></span><input type="text" id="pay" inputmode="decimal" autocomplete="off" placeholder="₱ 5,300"></label>
   <label class="f"><span><span data-ab="tl">Halaga ng loan sa kontrata</span><span data-ab="en">Loan amount in the contract</span></span><input type="text" id="amtA" inputmode="decimal" autocomplete="off" placeholder="₱ 5,000"><small data-ab="tl">Opsyonal</small><small data-ab="en">Optional</small></label>
  </div>
  <div id="fb" class="grid" hidden>
   <label class="f"><span><span data-ab="tl">Halaga ng loan</span><span data-ab="en">Loan amount</span></span><input type="text" id="amt" inputmode="decimal" autocomplete="off" placeholder="₱ 5,000"></label>
   <div class="f"><label for="rate"><span data-ab="tl">Interes</span><span data-ab="en">Interest</span></label><div class="duo"><input type="text" id="rate" inputmode="decimal" autocomplete="off" placeholder="6"><select id="unit" aria-label="Unit"><option value="month" data-tl="% kada buwan" data-en="% a month">% kada buwan</option><option value="day" data-tl="% kada araw" data-en="% a day">% kada araw</option><option value="flat" data-tl="% sa buong loan" data-en="% of whole loan">% sa buong loan</option></select></div></div>
   <label class="f"><span><span data-ab="tl">Fees na ibinawas bago ibigay</span><span data-ab="en">Fees taken out before release</span></span><input type="text" id="ded" inputmode="decimal" autocomplete="off" placeholder="₱ 250"></label>
   <label class="f"><span><span data-ab="tl">Ibang singil na idinagdag sa bayad</span><span data-ab="en">Other charges added to the payments</span></span><input type="text" id="add" inputmode="decimal" autocomplete="off" placeholder="₱ 0"></label>
  </div>
  <div id="fc" class="grid" hidden>
   <label class="f"><span><span data-ab="tl">Halaga ng loan</span><span data-ab="en">Loan amount</span></span><input type="text" id="camt" inputmode="decimal" autocomplete="off" placeholder="₱ 50,000"></label>
   <div class="f"><label for="crate"><span data-ab="tl">Interes</span><span data-ab="en">Interest</span></label><div class="duo"><input type="text" id="crate" inputmode="decimal" autocomplete="off" placeholder="12"><select id="cunit" aria-label="Unit"><option value="year" data-tl="% kada taon" data-en="% a year">% kada taon</option><option value="month" data-tl="% kada buwan" data-en="% a month">% kada buwan</option></select></div><small data-ab="tl">Diminishing balance: sa natitirang balanse kinukuwenta</small><small data-ab="en">Diminishing balance: charged on what is left</small></div>
   <label class="f"><span><span data-ab="tl">Ilang buwan</span><span data-ab="en">Number of months</span></span><input type="text" id="cn" inputmode="numeric" autocomplete="off" value="12"></label>
   <label class="f"><span><span data-ab="tl">Fees na ibinawas bago ibigay</span><span data-ab="en">Fees taken out before release</span></span><input type="text" id="cfee" inputmode="decimal" autocomplete="off" placeholder="₱ 0"></label>
  </div>
  <div class="grid" id="sched">
   <label class="f"><span><span data-ab="tl">Paano ang bayaran</span><span data-ab="en">How you pay</span></span><select id="freq">
    <option value="once" data-tl="Isang bagsakan" data-en="One payment">Isang bagsakan</option><option value="day" data-tl="Araw-araw" data-en="Daily">Araw-araw</option><option value="week" data-tl="Lingguhan" data-en="Weekly">Lingguhan</option><option value="biweek" data-tl="Kada 2 linggo" data-en="Every 2 weeks">Kada 2 linggo</option><option value="semi" data-tl="Kinsenas (a-15 at a-30)" data-en="Twice a month (15th and 30th)">Kinsenas (a-15 at a-30)</option><option value="month" selected data-tl="Buwanan" data-en="Monthly">Buwanan</option></select></label>
   <label class="f" id="w-n"><span><span data-ab="tl">Ilang bayad</span><span data-ab="en">Number of payments</span></span><input type="text" id="n" inputmode="numeric" autocomplete="off" value="1"></label>
   <label class="f" id="w-days" hidden><span><span data-ab="tl">Ilang araw bago bayaran</span><span data-ab="en">Days until payment</span></span><input type="text" id="days" inputmode="numeric" autocomplete="off" value="30"></label>
  </div>
  <div id="res" aria-live="polite"></div>
 </div>

 <div id="govp" role="tabpanel" aria-labelledby="tab-gov" hidden>
  <fieldset class="seg"><legend class="lbl" style="width:100%;margin-bottom:6px"><span data-ab="tl">Aling loan?</span><span data-ab="en">Which loan?</span></legend>
   <label><input type="radio" name="gov" value="sss" checked><span>SSS Salary Loan</span></label>
   <label><input type="radio" name="gov" value="pi"><span>Pag-IBIG Multi-Purpose Loan</span></label>
   <label><input type="radio" name="gov" value="sssc"><span>SSS Calamity Loan</span></label>
   <label><input type="radio" name="gov" value="pic"><span>Pag-IBIG Calamity Loan</span></label>
  </fieldset>
  <div id="gs" class="grid">
   <label class="f"><span><span data-ab="tl">Average monthly salary credit</span><span data-ab="en">Average monthly salary credit</span></span><input type="text" id="smsc" inputmode="decimal" autocomplete="off" placeholder="₱ 20,000"><small data-ab="tl">Nasa My.SSS. Kung hindi alam, buwanang sahod.</small><small data-ab="en">In My.SSS. If unsure, your monthly salary.</small></label>
   <label class="f"><span><span data-ab="tl">Ilang posted na hulog sa SSS</span><span data-ab="en">Posted SSS contributions</span></span><input type="text" id="scont" inputmode="numeric" autocomplete="off" placeholder="72"></label>
   <label class="f" id="w-stype"><span><span data-ab="tl">Uri ng loan</span><span data-ab="en">Loan type</span></span><select id="stype"><option value="1" data-tl="One-month loan" data-en="One-month loan">One-month loan</option><option value="2" data-tl="Two-month loan" data-en="Two-month loan" selected>Two-month loan</option></select></label>
   <label class="f chk"><input type="checkbox" id="scond"><span><span data-ab="tl">Gumamit ako ng penalty condonation sa nakaraang 5 taon</span><span data-ab="en">I used penalty condonation in the past 5 years</span></span></label>
  </div>
  <div id="gp" class="grid" hidden>
   <label class="f"><span><span data-ab="tl">Total Accumulated Value (TAV)</span><span data-ab="en">Total Accumulated Value (TAV)</span></span><input type="text" id="ptav" inputmode="decimal" autocomplete="off" placeholder="₱ 60,000"><small data-ab="tl">Ipon mo sa Pag-IBIG, nasa Virtual Pag-IBIG</small><small data-ab="en">Your Pag-IBIG savings, in Virtual Pag-IBIG</small></label>
   <label class="f"><span><span data-ab="tl">Balanse ng ibang Pag-IBIG short-term loan</span><span data-ab="en">Balance of other Pag-IBIG short-term loans</span></span><input type="text" id="pbal" inputmode="decimal" autocomplete="off" placeholder="₱ 0"></label>
   <label class="f"><span><span data-ab="tl">Halagang gusto mong hiramin</span><span data-ab="en">Amount you want to borrow</span></span><input type="text" id="pwant" inputmode="decimal" autocomplete="off" placeholder="₱"><small data-ab="tl">Opsyonal. Kung blangko, ang pinakamalaki.</small><small data-ab="en">Optional. If blank, the most you can.</small></label>
   <label class="f"><span><span data-ab="tl">Ilang taon babayaran</span><span data-ab="en">Years to pay</span></span><select id="pterm"><option value="12" data-tl="1 taon (12 buwan)" data-en="1 year (12 months)">1 taon (12 buwan)</option><option value="24" selected data-tl="2 taon (24 buwan)" data-en="2 years (24 months)">2 taon (24 buwan)</option><option value="36" data-tl="3 taon (36 buwan)" data-en="3 years (36 months)">3 taon (36 buwan)</option></select></label>
  </div>
  <div id="gres" aria-live="polite"></div>
  <p class="hint"><span data-ab="tl">Huling sinuri ang mga rate:</span><span data-ab="en">Rates last checked:</span> <span id="ratesChecked"></span></p>
 </div>

 <div id="cmp" role="tabpanel" aria-labelledby="tab-cmp" hidden>
  <p class="note" style="margin-top:0"><span data-ab="tl">Saan pinakamura mangutang? Ilagay ang alam mo. Ang hindi mo alam, iwanang blangko.</span><span data-ab="en">Where is it cheapest to borrow? Fill in what you know. Leave the rest blank.</span></p>
  <div class="grid">
   <label class="f"><span><span data-ab="tl">Halagang kailangan mo</span><span data-ab="en">Amount you need</span></span><input type="text" id="xneed" inputmode="decimal" autocomplete="off" placeholder="₱ 10,000"></label>
   <label class="f chk"><input type="checkbox" id="xcal"><span><span data-ab="tl">Nasa lugar akong may state of calamity</span><span data-ab="en">I live in an area under a state of calamity</span></span></label>
  </div>
  <fieldset class="box"><legend>SSS</legend><div class="grid">
   <label class="f"><span><span data-ab="tl">Average monthly salary credit</span><span data-ab="en">Average monthly salary credit</span></span><input type="text" id="xmsc" inputmode="decimal" autocomplete="off" placeholder="₱ 15,000"><small data-ab="tl">Kung hindi alam, buwanang sahod</small><small data-ab="en">If unsure, your monthly salary</small></label>
   <label class="f"><span><span data-ab="tl">Ilang posted na hulog</span><span data-ab="en">Posted contributions</span></span><input type="text" id="xcont" inputmode="numeric" autocomplete="off" placeholder="72"></label>
   <label class="f chk"><input type="checkbox" id="xcond"><span><span data-ab="tl">Gumamit ng penalty condonation sa nakaraang 5 taon</span><span data-ab="en">Used penalty condonation in the past 5 years</span></span></label>
  </div></fieldset>
  <fieldset class="box"><legend>Pag-IBIG</legend><div class="grid">
   <label class="f"><span><span data-ab="tl">Total Accumulated Value (TAV)</span><span data-ab="en">Total Accumulated Value (TAV)</span></span><input type="text" id="xtav" inputmode="decimal" autocomplete="off" placeholder="₱ 30,000"><small data-ab="tl">Ipon mo, nasa Virtual Pag-IBIG</small><small data-ab="en">Your savings, in Virtual Pag-IBIG</small></label>
   <label class="f"><span><span data-ab="tl">Ilang buwan ka nang naghuhulog</span><span data-ab="en">Months of savings paid</span></span><input type="text" id="xpmo" inputmode="numeric" autocomplete="off" placeholder="24"></label>
   <label class="f"><span><span data-ab="tl">Balanse ng ibang short-term loan</span><span data-ab="en">Other short-term loan balance</span></span><input type="text" id="xpbal" inputmode="decimal" autocomplete="off" placeholder="₱ 0"></label>
   <label class="f"><span><span data-ab="tl">Ilang taon babayaran</span><span data-ab="en">Years to pay</span></span><select id="xpterm"><option value="12" data-tl="1 taon (12 buwan)" data-en="1 year (12 months)">1 taon (12 buwan)</option><option value="24" selected data-tl="2 taon (24 buwan)" data-en="2 years (24 months)">2 taon (24 buwan)</option><option value="36" data-tl="3 taon (36 buwan)" data-en="3 years (36 months)">3 taon (36 buwan)</option></select></label>
  </div></fieldset>
  <fieldset class="box"><legend><span data-ab="tl">Alok ng lending app, coop o bangko (opsyonal)</span><span data-ab="en">Offer from a lending app, coop or bank (optional)</span></legend><div class="grid">
   <label class="f"><span><span data-ab="tl">Pangalan</span><span data-ab="en">Name</span></span><input type="text" id="xname" autocomplete="off" maxlength="40" data-ph-tl="Hal. App A o Coop" data-ph-en="e.g. App A or Coop" placeholder="Hal. App A o Coop"></label>
   <label class="f"><span><span data-ab="tl">Perang matatanggap mo</span><span data-ab="en">Cash you would receive</span></span><input type="text" id="xrecv" inputmode="decimal" autocomplete="off" placeholder="₱ 9,000"></label>
   <label class="f"><span><span data-ab="tl">Halaga ng bawat bayad</span><span data-ab="en">Amount of each payment</span></span><input type="text" id="xpay" inputmode="decimal" autocomplete="off" placeholder="₱ 3,000"></label>
   <label class="f"><span><span data-ab="tl">Paano ang bayaran</span><span data-ab="en">How you pay</span></span><select id="xfreq">
    <option value="once" data-tl="Isang bagsakan" data-en="One payment">Isang bagsakan</option><option value="day" data-tl="Araw-araw" data-en="Daily">Araw-araw</option><option value="week" data-tl="Lingguhan" data-en="Weekly">Lingguhan</option><option value="biweek" data-tl="Kada 2 linggo" data-en="Every 2 weeks">Kada 2 linggo</option><option value="semi" data-tl="Kinsenas (a-15 at a-30)" data-en="Twice a month (15th and 30th)">Kinsenas (a-15 at a-30)</option><option value="month" selected data-tl="Buwanan" data-en="Monthly">Buwanan</option></select></label>
   <label class="f" id="w-xn"><span><span data-ab="tl">Ilang bayad</span><span data-ab="en">Number of payments</span></span><input type="text" id="xn" inputmode="numeric" autocomplete="off" value="4"></label>
   <label class="f" id="w-xdays" hidden><span><span data-ab="tl">Ilang araw bago bayaran</span><span data-ab="en">Days until payment</span></span><input type="text" id="xdays" inputmode="numeric" autocomplete="off" value="30"></label>
  </div></fieldset>
  <div id="xres" aria-live="polite"></div>
 </div>

 <div id="planner" role="tabpanel" aria-labelledby="tab-plan" hidden>
  <p class="note" style="margin-top:0"><span data-ab="tl">Ilista ang bawat utang. Nasa phone mo lang ito.</span><span data-ab="en">List each loan. It stays on your phone.</span></p>
  <div id="debts"></div>
  <button type="button" class="add" id="addrow"><span data-ab="tl">+ Magdagdag ng utang</span><span data-ab="en">+ Add a loan</span></button>
  <div class="grid">
   <label class="f"><span><span data-ab="tl">Dagdag na kaya mong ibayad kada buwan</span><span data-ab="en">Extra you can pay each month</span></span><input type="text" id="extra" inputmode="decimal" autocomplete="off" placeholder="₱ 0"></label>
   <label class="f"><span><span data-ab="tl">Alin ang uunahin</span><span data-ab="en">Which to pay first</span></span><select id="strat"><option value="cost" data-tl="Pinakamahal muna" data-en="Most expensive first">Pinakamahal muna</option><option value="small" data-tl="Pinakamaliit muna" data-en="Smallest first">Pinakamaliit muna</option></select></label>
  </div>
  <div id="pres" aria-live="polite"></div>
 </div>
</section>

<section class="art">
 <div data-ab="tl">
  <h2>Paano gamitin</h2>
  <ul>
   <li><b>Tunay na gastos:</b> ilagay ang perang talagang dumating sa iyo at ang babayaran mo. Kung ang alam mo lang ay ang interes at fees, piliin ang <b>Interes at fees</b>.</li>
   <li><b>Hulugan sa bangko, coop o iba pa:</b> para sa loan na ang interes ay sa natitirang balanse kinukuwenta (diminishing balance).</li>
   <li><b>SSS at Pag-IBIG:</b> ilagay ang salary credit mo sa SSS o ang ipon mo sa Pag-IBIG para makita kung magkano ang puwedeng hiramin at ang hulog.</li>
   <li><b>Ihambing:</b> ilagay ang halagang kailangan mo at ang alam mo sa SSS, Pag-IBIG o isang alok. Ihahanay nito ang mga loan mula pinakamura, ayon sa tunay na interes.</li>
   <li><b>Plano sa pagbayad:</b> ilista ang bawat utang at ang hulog nito. Ipapakita kung kailan ka matatapos at alin ang uunahin.</li>
   <li>Ang limit na sinusuri ay para sa loan na ₱10,000 pababa at hanggang 4 na buwan mula sa lending o financing company, mula Abril 1, 2026.</li>
  </ul>
  <h2>Mga gabay tungkol sa utang at loan</h2>
 </div>
 <div data-ab="en">
  <h2>How to use it</h2>
  <ul>
   <li><b>True cost:</b> enter the cash that actually reached you and what you will pay back. If you only know the interest and fees, choose <b>Interest and fees</b>.</li>
   <li><b>Bank, coop or other installment loan:</b> for loans that charge interest on the remaining balance (diminishing balance).</li>
   <li><b>SSS and Pag-IBIG:</b> enter your SSS salary credit or your Pag-IBIG savings to see how much you can borrow and the payment.</li>
   <li><b>Compare:</b> enter the amount you need and what you know about your SSS, Pag-IBIG or an offer. It ranks the loans from cheapest by true interest.</li>
   <li><b>Payoff plan:</b> list each loan and its payment. It shows when you will be done and which to pay first.</li>
   <li>The limit it checks covers loans of ₱10,000 or less, up to 4 months, from a lending or financing company, from April 1, 2026.</li>
  </ul>
  <h2>Guides on loans and debt</h2>
 </div>
</section>
<div class="cards" data-ab="tl"><a class="card" href="/guides/paano-malaman-kung-legit-ang-online-lending-app/"><span class="ic">🔎</span><h3>Paano malaman kung legit ang online lending app</h3></a><a class="card" href="/guides/tunay-na-interes-ng-online-loan/"><span class="ic">🧮</span><h3>Tunay na interes ng online loan at ang legal na limit</h3></a><a class="card" href="/guides/hinaharass-ng-online-lending-app/"><span class="ic">🛑</span><h3>Hinaharass ng online lending app? Ito ang karapatan mo</h3></a><a class="card" href="/guides/paano-makaalis-sa-utang-sa-online-loan/"><span class="ic">🪜</span><h3>Paano makaalis sa utang sa online lending apps</h3></a><a class="card" href="/guides/sss-salary-loan/"><span class="ic">🏛️</span><h3>SSS Salary Loan: magkano, magkano ang hulog at paano mag-apply</h3></a><a class="card" href="/guides/pag-ibig-multi-purpose-loan/"><span class="ic">🏠</span><h3>Pag-IBIG Multi-Purpose Loan: magkano, hulog at paano mag-apply</h3></a><a class="card" href="/guides/calamity-loan-sss-at-pag-ibig/"><span class="ic">🌀</span><h3>Calamity Loan ng SSS at Pag-IBIG: sino ang puwede at paano mag-apply</h3></a><a class="card" href="/guides/saan-pinakamura-mangutang/"><span class="ic">⚖️</span><h3>Saan pinakamura mangutang? SSS, Pag-IBIG, coop o online loan</h3></a></div>
<div class="cards" data-ab="en"><a class="card" href="/guides/en/how-to-check-if-an-online-lending-app-is-legit/"><span class="ic">🔎</span><h3>How to check if an online lending app is legit</h3></a><a class="card" href="/guides/en/true-cost-of-online-loans/"><span class="ic">🧮</span><h3>The true cost of online loans and the legal limits</h3></a><a class="card" href="/guides/en/online-lending-app-harassment-your-rights/"><span class="ic">🛑</span><h3>Harassed by an online lending app? Your rights</h3></a><a class="card" href="/guides/en/how-to-get-out-of-online-loan-debt/"><span class="ic">🪜</span><h3>How to get out of online loan debt</h3></a><a class="card" href="/guides/en/sss-salary-loan-guide/"><span class="ic">🏛️</span><h3>SSS Salary Loan: how much, the payments and how to apply</h3></a><a class="card" href="/guides/en/pag-ibig-multi-purpose-loan-guide/"><span class="ic">🏠</span><h3>Pag-IBIG Multi-Purpose Loan: how much, payments and how to apply</h3></a><a class="card" href="/guides/en/sss-and-pag-ibig-calamity-loan-guide/"><span class="ic">🌀</span><h3>SSS and Pag-IBIG Calamity Loans: who qualifies and how to apply</h3></a><a class="card" href="/guides/en/cheapest-way-to-borrow-money-philippines/"><span class="ic">⚖️</span><h3>Where is it cheapest to borrow? SSS, Pag-IBIG, coops or online loans</h3></a></div>
<section class="art">
 <h2 data-ab="tl">Mga madalas itanong</h2><h2 data-ab="en">Frequently asked questions</h2>
 {faq_html}
 <p class="note" style="margin-top:28px" data-ab="tl">Tantiya lang ang resulta at hindi legal na payo. Para sa pinakabagong patakaran, tingnan ang sec.gov.ph, sss.gov.ph at pagibigfund.gov.ph. Updated 2026-12-14.</p>
 <p class="note" style="margin-top:28px" data-ab="en">Results are estimates, not legal advice. For the latest rules, see sec.gov.ph, sss.gov.ph and pagibigfund.gov.ph. Updated 2026-12-14.</p>
</section>
</main>
<footer class="lfoot" style="padding:22px max(4vw,16px);text-align:center;font-size:15px"><a href="/" style="font-weight:600">Dunong Asenso</a> · <a href="/tinda/" style="font-weight:600">Tinda</a> · <a href="/guides/" style="font-weight:600" data-ab="tl">Mga gabay</a><a href="/guides/en/" style="font-weight:600" data-ab="en">Guides</a> · <a href="/privacy/" style="font-weight:600">Privacy</a></footer>
{dfam}
<script src="/hiram/rates.js"></script>
<script src="/hiram/app.js"></script>
{analytics}
</body>
</html>
"""
