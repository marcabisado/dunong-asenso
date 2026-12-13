# Content of the online-loans guides. Each entry is (Tagalog, English).
SEC = '<a href="https://www.sec.gov.ph/" target="_blank" rel="noopener">sec.gov.ph</a>'
IMSG = '<a href="https://imessage.sec.gov.ph/" target="_blank" rel="noopener">SEC iMessage</a>'
NPC = '<a href="https://privacy.gov.ph/" target="_blank" rel="noopener">privacy.gov.ph</a>'

S1, S2, S3, S4 = ("paano-malaman-kung-legit-ang-online-lending-app", "tunay-na-interes-ng-online-loan",
                  "hinaharass-ng-online-lending-app", "paano-makaalis-sa-utang-sa-online-loan")
E1, E2, E3, E4 = ("how-to-check-if-an-online-lending-app-is-legit", "true-cost-of-online-loans",
                  "online-lending-app-harassment-your-rights", "how-to-get-out-of-online-loan-debt")
T = {S1: "Paano malaman kung legit ang online lending app", S2: "Tunay na interes ng online loan: paano kuwentahin at ano ang legal na limit",
     S3: "Hinaharass ng online lending app? Ito ang karapatan mo at saan magrereklamo", S4: "Paano makaalis sa utang sa online lending apps: step-by-step na plano",
     E1: "How to check if an online lending app is legit", E2: "The true cost of online loans: how to compute it and the legal limits",
     E3: "Harassed by an online lending app? Your rights and where to report", E4: "How to get out of online loan debt: a step-by-step plan"}
HIRAM_TL = ("/hiram/", "Hiram: libreng calculator ng tunay na interes at plano sa pagbayad")
HIRAM_EN = ("/hiram/", "Hiram: free true-interest calculator and payoff planner")

def rel_tl(*s): return [HIRAM_TL] + [(f"/guides/{x}/", T[x]) for x in s]
def rel_en(*s): return [HIRAM_EN] + [(f"/guides/en/{x}/", T[x]) for x in s]

CAPS_TL = """<table class="t"><thead><tr><th>Singil</th><th>Pinakamataas na puwede</th></tr></thead><tbody>
<tr><td>Interes (nominal)</td><td>6% kada buwan (mga 0.2% kada araw)</td></tr>
<tr><td>Tunay na interes, kasama ang lahat ng fees (processing, service at iba pa)</td><td>12% kada buwan (mga 0.4% kada araw)</td></tr>
<tr><td>Multa sa late na bayad</td><td>5% kada buwan ng halagang dapat bayaran</td></tr>
<tr><td>Kabuuan ng interes, fees at multa</td><td>Hindi lalampas sa 100% ng hiniram</td></tr></tbody></table>"""
CAPS_EN = """<table class="t"><thead><tr><th>Charge</th><th>Maximum allowed</th></tr></thead><tbody>
<tr><td>Interest (nominal)</td><td>6% a month (about 0.2% a day)</td></tr>
<tr><td>True interest, with all fees (processing, service and others)</td><td>12% a month (about 0.4% a day)</td></tr>
<tr><td>Late payment penalty</td><td>5% a month of the amount due</td></tr>
<tr><td>Total of interest, fees and penalties</td><td>No more than 100% of the amount borrowed</td></tr></tbody></table>"""

G1_TL = dict(slug=S1, title=T[S1], small="Gabay · Online loans",
  desc="Paano i-check kung legit ang online lending app sa SEC: Certificate of Authority, listahan ng recorded online lending platforms, red flags ng scam, at ano ang gagawin kung naloko.",
  intro="Mabilis at madali ang online loan, kaya marami ring pekeng app at \"agent\" na nanloloko. Bago mo ibigay ang ID, selfie o contacts mo, siguraduhin munang legit ang app. Limang minuto lang ito.",
  toc=[("legit", "Ano ang legit"), ("hakbang", "5 hakbang"), ("redflag", "Red flags"), ("bago", "Bago mag-apply"), ("naloko", "Kung naloko")],
  body=f"""
<h2 id="legit">Ano ang ibig sabihin ng "legit" na lending app</h2>
<p>Para makapagpautang online sa Pilipinas, kailangan ng tatlong bagay:</p>
<ol>
<li><b>Rehistradong korporasyon sa SEC.</b> Ang kumpanya sa likod ng app ay nakarehistro sa Securities and Exchange Commission.</li>
<li><b>May Certificate of Authority (CA).</b> May hiwalay na pahintulot ang kumpanya mula sa SEC para maging <i>lending company</i> o <i>financing company</i>.</li>
<li><b>Recorded ang mismong app.</b> Nakalista ang pangalan ng app sa <i>List of Recorded Online Lending Platforms</i> ng SEC, sa ilalim ng kumpanyang iyon.</li>
</ol>
<p>Kulang ang "SEC registered" lang. Maraming kumpanya ang rehistrado pero walang pahintulot magpautang. At kahit legit ang kumpanya, kailangang nakalista rin ang app na ginagamit mo.</p>

<h2 id="hakbang">5 hakbang para i-check ang app</h2>
<ol>
<li><b>Alamin ang totoong pangalan ng kumpanya.</b> Makikita ito sa loan agreement, sa privacy policy, o sa "developer" ng app sa Play Store o App Store. Iba madalas ang pangalan ng app sa pangalan ng kumpanya.</li>
<li><b>Hanapin ang kumpanya sa listahan ng may CA.</b> Pumunta sa {SEC}, sa bahaging <i>Lending Companies and Financing Companies</i>. Hanapin ang pangalan sa listahan ng lending at financing companies na may Certificate of Authority.</li>
<li><b>Hanapin ang app sa List of Recorded Online Lending Platforms.</b> Nasa parehong bahagi ng SEC website. Hanapin ang pangalan ng app at ng kumpanya. Kung nandoon ang kumpanya pero wala ang app, huwag munang magtiwala.</li>
<li><b>Tingnan ang SEC advisories.</b> Naglalabas ang SEC ng babala laban sa mga app na walang pahintulot, at laban sa mga nagpapanggap gamit ang pangalan ng legit na lender. Hanapin ang pangalan ng app sa site.</li>
<li><b>Kung hindi sigurado, magtanong sa SEC.</b> Gamitin ang {IMSG} portal o tumawag sa SEC hotline <b>1-4732</b> (1-4SEC).</li>
</ol>
{{{{CTA}}}}
<h2 id="redflag">Red flags: mag-ingat kapag ganito</h2>
<ul>
<li><b>Pinagbabayad ka bago ibigay ang loan.</b> "Processing fee", "insurance", "unlock fee" o "pang-verify" na babayaran muna bago i-release ang pera. Halos palaging scam ito.</li>
<li><b>"Agent" sa Facebook, Telegram o Viber</b> na nagpapadala ng link o APK file para i-download ang app sa labas ng Play Store o App Store.</li>
<li><b>Pinapabayad ka sa personal na GCash o bank account</b> ng isang tao, hindi sa opisyal na channel na nakasulat sa kontrata.</li>
<li><b>Hinihingi ang access sa contacts, photos at gallery</b> na hindi naman kailangan para sa loan.</li>
<li><b>Hindi malinaw ang kabuuang babayaran</b> bago ka pumayag, o iba ang lumabas na halaga pagkatapos ma-release.</li>
<li><b>"Approved agad, walang requirements, kahit may utang ka sa iba."</b> Pangako ito ng nanloloko, hindi ng maayos na lender.</li>
<li><b>Kahawig na pangalan</b> ng kilalang lender pero iba ang spelling, logo o developer.</li>
</ul>

<h2 id="bago">Bago pindutin ang "Apply"</h2>
<ul>
<li><b>Basahin ang Disclosure Statement.</b> Dapat malinaw sa iyo, bago ka pumayag, kung magkano ang matatanggap mo, magkano ang kabuuang babayaran, at kailan.</li>
<li><b>Kuwentahin ang tunay na interes</b> gamit ang <a href="/hiram/">Hiram</a>. Kasama na rito ang mga fee na ibinabawas.</li>
<li><b>Ihambing sa mas mura.</b> Ang SSS salary loan, Pag-IBIG Multi-Purpose Loan, kooperatiba at bangko ay kadalasang mas mababa ang interes kaysa sa lending app.</li>
<li><b>Tanungin ang sarili:</b> kaya ko bang bayaran ito sa takdang araw nang hindi na uutang ulit?</li>
</ul>

<h2 id="naloko">Kung naloko ka na</h2>
<ul>
<li><b>Huwag nang magbayad ng kahit anong "fee"</b> para "ma-release" ang pera. Hindi na ito babalik.</li>
<li><b>I-screenshot ang lahat:</b> chat, numero, pangalan, link, at resibo ng naipadalang pera.</li>
<li><b>Tawagan agad ang GCash, Maya o bangko</b> kung may naipadala kang pera, para ma-report ang account.</li>
<li><b>Ireport</b> sa SEC sa {IMSG} o 1-4732, at sa PNP Anti-Cybercrime Group, NBI Cybercrime Division, o sa hotline <b>1326</b> para sa scam at cybercrime.</li>
<li><b>Ingatan ang ID mo.</b> Palitan ang password ng e-wallet at email, at bantayan kung may utang o account na binuksan gamit ang pangalan mo.</li>
</ul>
""",
  faq=[("Sapat na ba na nasa Play Store ang app?", "Hindi. May mga illegal na app na nakakapasok sa app store bago matanggal. I-check pa rin ang kumpanya at ang app sa SEC."),
       ("Ano ang Certificate of Authority o CA?", "Ito ang pahintulot ng SEC sa isang korporasyon para maging lending o financing company. Kailangan ito bukod pa sa pagiging rehistrado sa SEC."),
       ("Kung legit ang app, puwede ba silang maningil ng kahit magkano?", "Hindi. Para sa loan na ₱10,000 pababa at hanggang 4 na buwan, may limit ang SEC sa interes, fees at multa mula Abril 1, 2026. Basahin ang gabay sa tunay na interes."),
       ("Puwede ba akong magreklamo kahit hindi rehistrado ang app?", "Oo. Ireport pa rin sa SEC at sa mga ahensya laban sa cybercrime. Huwag magbayad sa personal na account ng kahit sinong \"agent\".")],
  related=rel_tl(S2, S3, S4))

G1_EN = dict(slug=E1, title=T[E1], small="Guide · Online loans",
  desc="How to check an online lending app with the SEC: Certificate of Authority, the list of recorded online lending platforms, scam red flags, and what to do if you were scammed.",
  intro="Online loans are fast and easy, so there are also many fake apps and \"agents\". Before you hand over your ID, selfie or contacts, make sure the app is legit. It takes five minutes.",
  toc=[("legit", "What legit means"), ("steps", "5 steps"), ("redflags", "Red flags"), ("before", "Before applying"), ("scammed", "If you were scammed")],
  body=f"""
<h2 id="legit">What a "legit" lending app means</h2>
<p>To lend money online in the Philippines, a company needs three things:</p>
<ol>
<li><b>An SEC-registered corporation.</b> The company behind the app is registered with the Securities and Exchange Commission.</li>
<li><b>A Certificate of Authority (CA).</b> The company has separate permission from the SEC to operate as a <i>lending company</i> or <i>financing company</i>.</li>
<li><b>The app itself is recorded.</b> The app's name appears in the SEC's <i>List of Recorded Online Lending Platforms</i>, under that company.</li>
</ol>
<p>"SEC registered" alone is not enough. Many companies are registered but have no permission to lend. And even if the company is legit, the app you are using must be on the list too.</p>

<h2 id="steps">5 steps to check an app</h2>
<ol>
<li><b>Find the real company name.</b> It is in the loan agreement, the privacy policy, or the app's "developer" in the Play Store or App Store. The app name is often different from the company name.</li>
<li><b>Look for the company in the list of companies with a CA.</b> Go to {SEC}, under <i>Lending Companies and Financing Companies</i>, and search the lists of lending and financing companies with a Certificate of Authority.</li>
<li><b>Look for the app in the List of Recorded Online Lending Platforms.</b> It is in the same part of the SEC website. Search for both the app name and the company name. If the company is there but the app is not, do not trust it yet.</li>
<li><b>Check SEC advisories.</b> The SEC publishes warnings against apps without permission, and against people who pretend to be legit lenders. Search the site for the app's name.</li>
<li><b>If you are unsure, ask the SEC.</b> Use the {IMSG} portal or call the SEC hotline <b>1-4732</b> (1-4SEC).</li>
</ol>
{{{{CTA}}}}
<h2 id="redflags">Red flags to watch for</h2>
<ul>
<li><b>You are asked to pay before the loan is released.</b> A "processing fee", "insurance", "unlock fee" or "verification fee" paid first. This is almost always a scam.</li>
<li><b>An "agent" on Facebook, Telegram or Viber</b> sends a link or an APK file to install the app outside the Play Store or App Store.</li>
<li><b>You are told to pay into a person's own GCash or bank account</b>, not the official channel in the contract.</li>
<li><b>The app asks for your contacts, photos and gallery</b> when the loan does not need them.</li>
<li><b>The total you must pay back is unclear</b> before you agree, or a different amount shows up after release.</li>
<li><b>"Instant approval, no requirements, even if you owe others."</b> That is a scammer's promise, not a proper lender's.</li>
<li><b>A look-alike name</b> of a known lender, with a different spelling, logo or developer.</li>
</ul>

<h2 id="before">Before you tap "Apply"</h2>
<ul>
<li><b>Read the Disclosure Statement.</b> Before you agree, you should clearly know how much you will receive, how much you will pay back in total, and when.</li>
<li><b>Work out the true interest</b> with <a href="/hiram/">Hiram</a>. It includes fees taken out of the loan.</li>
<li><b>Compare with cheaper options.</b> An SSS salary loan, a Pag-IBIG Multi-Purpose Loan, a cooperative or a bank usually charges less than a lending app.</li>
<li><b>Ask yourself:</b> can I pay this on time without borrowing again?</li>
</ul>

<h2 id="scammed">If you were scammed</h2>
<ul>
<li><b>Do not pay any more "fees"</b> to get the money "released". It will not come back.</li>
<li><b>Take screenshots of everything:</b> chats, numbers, names, links, and receipts of money sent.</li>
<li><b>Call GCash, Maya or your bank right away</b> if you sent money, so they can flag the account.</li>
<li><b>Report it</b> to the SEC through {IMSG} or 1-4732, and to the PNP Anti-Cybercrime Group, the NBI Cybercrime Division, or hotline <b>1326</b> for scams and cybercrime.</li>
<li><b>Protect your ID.</b> Change your e-wallet and email passwords, and watch for loans or accounts opened in your name.</li>
</ul>
""",
  faq=[("Is it enough that the app is in the Play Store?", "No. Illegal apps sometimes get into app stores before they are removed. Still check the company and the app with the SEC."),
       ("What is a Certificate of Authority (CA)?", "It is the SEC's permission for a corporation to operate as a lending or financing company. It is needed on top of being registered with the SEC."),
       ("If an app is legit, can it charge any amount?", "No. For loans of ₱10,000 or less and up to 4 months, the SEC caps interest, fees and penalties from April 1, 2026. Read the guide on the true cost of online loans."),
       ("Can I report an app that is not registered?", "Yes. Report it to the SEC and to the cybercrime agencies. Do not pay into any \"agent's\" personal account.")],
  related=rel_en(E2, E3, E4))

G2_TL = dict(slug=S2, title=T[S2], small="Gabay · Online loans",
  desc="Paano kuwentahin ang tunay na interes ng online loan kasama ang fees, may halimbawa, at ang legal na limit ng SEC mula Abril 2026: 6% interes, 12% kasama fees, 5% multa.",
  intro="\"0.2% lang kada araw!\" Mukhang maliit, pero kapag isinama ang fees na ibinabawas at ang ikli ng termino, puwedeng doble o higit pa ang tunay na gastos. Ganito ito kuwentahin.",
  toc=[("bakit", "Bakit mas mahal"), ("kuwenta", "Paano kuwentahin"), ("limit", "Legal na limit"), ("hambing", "Paano maghambing")],
  body=f"""
<h2 id="bakit">Bakit mas mahal ang utang kaysa sa nakikita</h2>
<ul>
<li><b>Daily rate.</b> Ang 0.5% kada araw ay mga 15% kada buwan. Maliit tingnan dahil hinati sa araw.</li>
<li><b>Fees na ibinabawas bago ibigay.</b> ₱5,000 ang loan sa kontrata, pero ₱4,500 lang ang dumating sa GCash mo. Interes pa rin sa ₱5,000 ang babayaran mo.</li>
<li><b>Flat o add-on na interes sa hulugan.</b> Ang "3% kada buwan" na kinuwenta sa buong halaga kahit paliit na ang balanse mo ay mga 4.9% kada buwan talaga sa loob ng 6 na buwan.</li>
<li><b>Maikling termino.</b> Ang ₱300 na gastos sa loob ng 14 na araw ay mas mahal kaysa ₱300 sa loob ng 3 buwan.</li>
</ul>

<h2 id="kuwenta">Paano kuwentahin ang tunay na interes</h2>
<p>Tatlong numero lang ang kailangan: <b>perang talagang natanggap mo</b>, <b>kabuuang babayaran mo</b>, at <b>ilang araw</b>.</p>
<ol>
<li>Gastos ng utang = kabuuang babayaran − perang natanggap</li>
<li>Hatiin ang gastos sa perang natanggap</li>
<li>Gawing kada buwan: kung 30 araw ang utang, ganoon na rin. Kung 14 na araw, i-multiply sa mga 30 ÷ 14</li>
</ol>
<div class="ex"><span class="lb">Halimbawa 1: pasok sa limit pero halos sagad</span><p>Loan na ₱5,000, 30 araw, 6% interes (₱300). May ₱250 na fee na ibinawas. Natanggap mo: ₱4,750. Babayaran: ₱5,300.</p><p>Gastos: ₱550 ÷ ₱4,750 = <b>11.6% sa isang buwan</b>. 6% ang sinabing interes, pero halos 12% ang tunay.</p></div>
<div class="ex"><span class="lb">Halimbawa 2: lampas sa limit</span><p>Loan na ₱3,000, 14 na araw, 0.2% kada araw (₱84). May ₱600 na "service fee" na ibinawas. Natanggap mo: ₱2,400. Babayaran: ₱3,084.</p><p>Gastos: ₱684 ÷ ₱2,400 = 28.5% sa 14 na araw, o mga <b>62% kada buwan</b>. Mukhang mura ang 0.2% kada araw, pero dahil sa fee, lampas na lampas ito sa limit.</p></div>
<p>Para sa hulugan na may maraming bayad, mas mahirap itong kuwentahin nang mano-mano. Ilagay lang ang mga numero sa <a href="/hiram/">Hiram</a> at ito na ang bahala.</p>
{{{{CTA}}}}
<h2 id="limit">Ano ang legal na limit</h2>
<p>Ayon sa SEC Memorandum Circular No. 14, Series of 2025, mula <b>Abril 1, 2026</b>, ito ang pinakamataas na puwedeng singilin ng lending at financing companies, kasama ang kanilang online lending apps, sa <b>unsecured na loan na ₱10,000 pababa at hanggang 4 na buwan</b> (bago, ni-renew o ni-restructure mula sa petsang iyon):</p>
{CAPS_TL}
<ul>
<li>Ang "tunay na interes" ay kasama ang lahat ng fee pero hindi kasama ang multa sa late na bayad.</li>
<li>Bawal hatiin ang loan sa maliliit na bahagi para lang makaiwas sa limit.</li>
<li>Ang loan na lampas ₱10,000 o lampas 4 na buwan ay hindi sakop ng limit na ito. Lalo itong kailangang ihambing nang mabuti.</li>
<li>Kung lampas sa limit ang singil sa iyo, puwede kang magreklamo sa SEC sa {IMSG} o sa hotline 1-4732.</li>
</ul>
<p class="note">Puwedeng magbago ang patakaran. I-check ang pinakabagong memorandum circular sa {SEC}.</p>

<h2 id="hambing">Paano maghambing ng loan</h2>
<ul>
<li><b>Ihambing ang tunay na interes kada buwan, hindi ang laki ng hulog.</b> Mas maliit ang hulog sa mas mahabang termino, pero kadalasang mas malaki ang kabuuang babayaran.</li>
<li><b>Itanong kung may fee na ibabawas</b> at magkano talaga ang darating sa iyo.</li>
<li><b>Tingnan ang multa sa late</b> at kung kailan ito nagsisimula.</li>
<li><b>Subukan muna ang mas mura:</b> SSS salary loan, Pag-IBIG Multi-Purpose Loan, kooperatiba o bangko. Tingnan ang kasalukuyang rate sa sss.gov.ph at pagibigfund.gov.ph.</li>
</ul>
""",
  faq=[("Magkano ang 0.2% kada araw sa isang buwan?", "Mga 6% kada buwan, bago pa isama ang mga fee. Kapag may fee na ibinawas, mas mataas pa ang tunay na interes."),
       ("Kasama ba ang processing fee sa interes?", "Sa pagkuwenta ng tunay na interes, oo. Kasama ang lahat ng fee gaya ng processing at service fee sa 12% kada buwan na limit. Hindi kasama ang multa sa late."),
       ("Sakop ba ng limit ang loan na ₱15,000?", "Hindi. Ang limit ng SEC MC 14-2025 ay para sa unsecured na loan na ₱10,000 pababa at hanggang 4 na buwan."),
       ("Ano ang gagawin kung lampas sa limit ang singil?", "Itago ang kontrata, screenshot at resibo, at magreklamo sa SEC sa SEC iMessage portal o sa 1-4732.")],
  related=rel_tl(S1, S3, S4))

G2_EN = dict(slug=E2, title=T[E2], small="Guide · Online loans",
  desc="How to compute the true interest of an online loan with fees included, with examples, and the SEC limits from April 2026: 6% interest, 12% with fees, 5% penalty.",
  intro="\"Only 0.2% a day!\" It sounds small, but once you add the fees taken out of the loan and the short term, the real cost can be double or more. Here is how to work it out.",
  toc=[("why", "Why it costs more"), ("compute", "How to compute"), ("limits", "Legal limits"), ("compare", "How to compare")],
  body=f"""
<h2 id="why">Why a loan costs more than it looks</h2>
<ul>
<li><b>Daily rates.</b> 0.5% a day is about 15% a month. It looks small because it is split into days.</li>
<li><b>Fees taken out before release.</b> The contract says ₱5,000, but only ₱4,500 arrives in your GCash. You still pay interest on ₱5,000.</li>
<li><b>Flat or add-on interest on installments.</b> A "3% a month" charged on the full amount, even as your balance goes down, is really about 4.9% a month over 6 months.</li>
<li><b>Short terms.</b> A ₱300 cost over 14 days is more expensive than ₱300 over 3 months.</li>
</ul>

<h2 id="compute">How to compute the true interest</h2>
<p>You need three numbers: <b>the cash you actually received</b>, <b>the total you will pay back</b>, and <b>how many days</b>.</p>
<ol>
<li>Cost of the loan = total you pay back − cash received</li>
<li>Divide the cost by the cash received</li>
<li>Turn it into a monthly rate: for a 30-day loan it is already monthly. For 14 days, multiply by about 30 ÷ 14</li>
</ol>
<div class="ex"><span class="lb">Example 1: within the limit, but just barely</span><p>A ₱5,000 loan for 30 days at 6% interest (₱300). A ₱250 fee is taken out. You receive ₱4,750 and pay back ₱5,300.</p><p>Cost: ₱550 ÷ ₱4,750 = <b>11.6% for one month</b>. The stated interest is 6%, but the true rate is almost 12%.</p></div>
<div class="ex"><span class="lb">Example 2: above the limit</span><p>A ₱3,000 loan for 14 days at 0.2% a day (₱84). A ₱600 "service fee" is taken out. You receive ₱2,400 and pay back ₱3,084.</p><p>Cost: ₱684 ÷ ₱2,400 = 28.5% for 14 days, or about <b>62% a month</b>. 0.2% a day looks cheap, but the fee pushes it far above the limit.</p></div>
<p>For installment loans with many payments it is harder to work out by hand. Just enter the numbers in <a href="/hiram/">Hiram</a> and it does the math.</p>
{{{{CTA}}}}
<h2 id="limits">The legal limits</h2>
<p>Under SEC Memorandum Circular No. 14, Series of 2025, from <b>April 1, 2026</b>, these are the most that lending and financing companies, including their online lending apps, may charge on <b>unsecured loans of ₱10,000 or less with terms up to 4 months</b> (new, renewed or restructured from that date):</p>
{CAPS_EN}
<ul>
<li>The "true interest" includes all fees but not late payment penalties.</li>
<li>Splitting a loan into smaller loans to get around the limit is not allowed.</li>
<li>Loans above ₱10,000 or longer than 4 months are not covered by this limit, so compare them even more carefully.</li>
<li>If you are charged above the limit, you can report it to the SEC through {IMSG} or hotline 1-4732.</li>
</ul>
<p class="note">Rules can change. Check the latest memorandum circular at {SEC}.</p>

<h2 id="compare">How to compare loans</h2>
<ul>
<li><b>Compare the true monthly interest, not the size of the payment.</b> A longer term means smaller payments but usually a bigger total.</li>
<li><b>Ask whether any fee is taken out</b> and how much you will actually receive.</li>
<li><b>Check the late penalty</b> and when it starts.</li>
<li><b>Try cheaper options first:</b> an SSS salary loan, a Pag-IBIG Multi-Purpose Loan, a cooperative or a bank. Check current rates at sss.gov.ph and pagibigfund.gov.ph.</li>
</ul>
""",
  faq=[("How much is 0.2% a day per month?", "About 6% a month, before fees. If a fee is taken out of the loan, the true rate is higher."),
       ("Is the processing fee part of the interest?", "For the true interest rate, yes. All fees such as processing and service fees count toward the 12% a month limit. Late penalties do not."),
       ("Is a ₱15,000 loan covered by the limit?", "No. The SEC MC 14-2025 limit covers unsecured loans of ₱10,000 or less with terms up to 4 months."),
       ("What do I do if I am charged above the limit?", "Keep the contract, screenshots and receipts, and report it to the SEC through the SEC iMessage portal or 1-4732.")],
  related=rel_en(E1, E3, E4))

G3_TL = dict(slug=S3, title=T[S3], small="Gabay · Online loans",
  desc="Ano ang bawal sa paniningil ng online lending app (debt shaming, pag-text sa contacts, pananakot), ano ang gagawin ngayon, at paano magreklamo sa SEC, NPC at PNP.",
  intro="Kahit may utang ka, may karapatan ka pa ring igalang. Bawal ang pananakot, pagmumura at pagpapahiya sa iyo o sa mga kakilala mo. Narito ang dapat mong malaman at gawin.",
  toc=[("bawal", "Ano ang bawal"), ("gawin", "Gawin ngayon"), ("reklamo", "Saan magrereklamo"), ("utang", "Tungkol sa utang")],
  body=f"""
<h2 id="bawal">Ano ang bawal sa paniningil</h2>
<p>Ayon sa patakaran ng SEC laban sa unfair debt collection (SEC Memorandum Circular No. 18, Series of 2019), sa Financial Products and Services Consumer Protection Act, at sa joint advisory ng DICT, NPC at SEC noong Marso 2026, bawal sa lending company, financing company at sa kanilang collection agents ang:</p>
<ul>
<li><b>Pananakot</b> ng karahasan, pagkakakulong, o pagpunta sa bahay o trabaho mo para ipahiya ka.</li>
<li><b>Pagmumura at pang-iinsulto.</b></li>
<li><b>Debt shaming:</b> pagpost o pagpapakalat na may utang ka, sa Facebook, group chat, o kahit saan.</li>
<li><b>Pag-text o pagtawag sa contacts mo</b> na hindi mo guarantor.</li>
<li><b>Pagpapanggap</b> na abogado, pulis, korte o taga-gobyerno, o pagpapadala ng pekeng "warrant", "subpoena" o "kaso".</li>
<li><b>Pagtawag sa di-makatwirang oras,</b> karaniwan bago mag-6 ng umaga o lampas 10 ng gabi.</li>
<li><b>Paggamit ng contacts, photos o ibang data</b> sa phone mo nang lampas sa kailangan para sa loan.</li>
</ul>
<div class="warn"><b>Hindi ka makukulong dahil lang sa utang.</b> Ayon sa Saligang Batas, walang makukulong dahil sa hindi nabayarang utang. Iba ang usapan kung may tumalbog na tseke o panloloko, pero ang simpleng hindi pagbayad ng loan app ay hindi krimen.</div>

<h2 id="gawin">Ano ang gagawin ngayon</h2>
<ol>
<li><b>Huwag mag-panic at huwag patulan.</b> Sumagot lang sa sulat, maikli at magalang.</li>
<li><b>Itala ang lahat.</b> I-screenshot ang bawat text, chat, post at call log, kasama ang petsa, oras, numero at pangalan ng nagpadala.</li>
<li><b>Patayin ang permission ng app</b> sa contacts, photos at storage sa settings ng phone mo. Huwag munang i-uninstall hangga't hindi mo pa nakukuha ang kontrata at mga resibo.</li>
<li><b>Abisuhan ang pamilya at kaibigan</b> bago pa sila ma-text:</li>
</ol>
<div class="ex"><span class="lb">Halimbawang message sa contacts</span><p>Hi! Kung may mag-text o tumawag sa inyo tungkol sa utang ko sa isang lending app, pasensya na po. Huwag na po ninyong pansinin at huwag ibigay ang info ninyo. Ako na po ang bahala. Salamat po!</p></div>
<ol start="5">
<li><b>Magbayad lang sa opisyal na channel</b> na nakasulat sa kontrata o app. Huwag sa personal na GCash ng collector. Itago ang bawat resibo.</li>
<li><b>Humingi ng payment plan sa sulat</b> (email o chat sa app) kung hindi mo kaya ang buong halaga. Sabihin kung magkano at kailan mo kayang magbayad.</li>
</ol>
{{{{CTA}}}}
<h2 id="reklamo">Saan magrereklamo</h2>
<table class="t"><thead><tr><th>Problema</th><th>Saan</th></tr></thead><tbody>
<tr><td>Pananakot, pagpapahiya, pagmumura, pag-text sa contacts, sobrang singil, o app na walang pahintulot</td><td><b>SEC</b> (Financing and Lending Companies Department) sa {IMSG} portal, o hotline <b>1-4732</b></td></tr>
<tr><td>Maling paggamit ng contacts, photos o personal data mo</td><td><b>National Privacy Commission</b> sa {NPC}</td></tr>
<tr><td>Banta sa buhay, edited na litrato, extortion o scam</td><td><b>PNP Anti-Cybercrime Group</b>, <b>NBI Cybercrime Division</b>, o hotline <b>1326</b></td></tr></tbody></table>
<p>Sa reklamo, isama ang:</p>
<ul>
<li>Pangalan ng app at ng kumpanya (nasa kontrata o privacy policy)</li>
<li>Petsa at halaga ng loan, at mga naibayad mo na</li>
<li>Mga screenshot at listahan ng nangyari ayon sa petsa</li>
<li>Ano ang gusto mong mangyari, halimbawa: itigil ang pananakot at itama ang singil</li>
</ul>

<h2 id="utang">Paalala tungkol sa utang mismo</h2>
<p>Hindi nabubura ng harassment ang tunay na utang. Kung legit ang lender, dapat mo pa ring bayaran ang hiniram at ang singil na pasok sa batas. Pero hindi mo kailangang bayaran ang singil na lampas sa legal na limit. Humingi ng <b>statement of account</b> at ihambing ito sa limit. Basahin ang <a href="/guides/{S2}/">gabay sa tunay na interes</a>.</p>
""",
  faq=[("Makukulong ba ako kung hindi ko mabayaran ang online loan?", "Hindi dahil lang sa utang. Ayon sa Saligang Batas, walang makukulong dahil sa hindi nabayarang utang. Iba ang kaso kung may panloloko o tumalbog na tseke."),
       ("Puwede ba nilang i-text ang boss o pamilya ko?", "Hindi dapat, maliban kung sila ang guarantor mo. Bawal sa lending app ang pag-contact sa mga tao sa contacts mo para maningil."),
       ("Kailangan ko pa bang magbayad kung hinaharass ako?", "Oo, ang tunay na utang at ang singil na pasok sa batas ay dapat pa ring bayaran. Ireklamo ang harassment at ang singil na lampas sa limit."),
       ("Paano kung hindi rehistrado ang app?", "Ireport pa rin sa SEC at sa PNP o NBI kung may banta. Huwag magbayad sa personal na account ng collector.")],
  related=rel_tl(S1, S2, S4))

G3_EN = dict(slug=E3, title=T[E3], small="Guide · Online loans",
  desc="What online lending apps may not do when collecting (debt shaming, texting your contacts, threats), what to do now, and how to report to the SEC, NPC and PNP.",
  intro="Even if you owe money, you still have the right to be treated with respect. Threats, insults and shaming you or the people you know are not allowed. Here is what to know and do.",
  toc=[("notallowed", "What is not allowed"), ("now", "What to do now"), ("report", "Where to report"), ("debt", "About the debt")],
  body=f"""
<h2 id="notallowed">What collectors are not allowed to do</h2>
<p>Under the SEC's rules against unfair debt collection (SEC Memorandum Circular No. 18, Series of 2019), the Financial Products and Services Consumer Protection Act, and the March 2026 joint advisory of the DICT, NPC and SEC, lending companies, financing companies and their collection agents may not:</p>
<ul>
<li><b>Threaten you</b> with violence, jail, or showing up at your home or work to shame you.</li>
<li><b>Curse at or insult you.</b></li>
<li><b>Debt-shame you:</b> post or spread that you owe money, on Facebook, group chats or anywhere else.</li>
<li><b>Text or call your contacts</b> who are not your guarantors.</li>
<li><b>Pretend</b> to be a lawyer, police, a court or a government office, or send fake "warrants", "subpoenas" or "cases".</li>
<li><b>Call at unreasonable hours,</b> usually before 6 in the morning or after 10 at night.</li>
<li><b>Use your contacts, photos or other phone data</b> beyond what the loan needs.</li>
</ul>
<div class="warn"><b>You cannot be jailed just for a debt.</b> The Constitution says no one shall be imprisoned for nonpayment of a debt. Bounced checks or fraud are different, but simply not paying a loan app is not a crime.</div>

<h2 id="now">What to do now</h2>
<ol>
<li><b>Stay calm and do not argue.</b> Reply only in writing, short and polite.</li>
<li><b>Record everything.</b> Screenshot every text, chat, post and call log, with the date, time, number and sender's name.</li>
<li><b>Turn off the app's access</b> to contacts, photos and storage in your phone settings. Do not uninstall it until you have saved the contract and receipts.</li>
<li><b>Warn family and friends</b> before they get texted:</li>
</ol>
<div class="ex"><span class="lb">Sample message to your contacts</span><p>Hi! If someone texts or calls you about my debt with a lending app, I'm sorry. Please ignore it and don't give them your details. I'm taking care of it. Thank you!</p></div>
<ol start="5">
<li><b>Pay only through the official channel</b> in the contract or app, never into a collector's own GCash. Keep every receipt.</li>
<li><b>Ask for a payment plan in writing</b> (email or in-app chat) if you cannot pay in full. Say how much and when you can pay.</li>
</ol>
{{{{CTA}}}}
<h2 id="report">Where to report</h2>
<table class="t"><thead><tr><th>Problem</th><th>Where</th></tr></thead><tbody>
<tr><td>Threats, shaming, insults, texting your contacts, overcharging, or an app without permission</td><td><b>SEC</b> (Financing and Lending Companies Department) through the {IMSG} portal, or hotline <b>1-4732</b></td></tr>
<tr><td>Misuse of your contacts, photos or personal data</td><td><b>National Privacy Commission</b> at {NPC}</td></tr>
<tr><td>Threats to your life, edited photos, extortion or scams</td><td><b>PNP Anti-Cybercrime Group</b>, <b>NBI Cybercrime Division</b>, or hotline <b>1326</b></td></tr></tbody></table>
<p>In your report, include:</p>
<ul>
<li>The app name and the company name (in the contract or privacy policy)</li>
<li>The loan date and amount, and what you have paid so far</li>
<li>Screenshots and a list of what happened, by date</li>
<li>What you want done, for example: stop the threats and correct the charges</li>
</ul>

<h2 id="debt">A note about the debt itself</h2>
<p>Harassment does not erase a real debt. If the lender is legit, you still owe what you borrowed plus charges allowed by law. But you do not have to pay charges above the legal limit. Ask for a <b>statement of account</b> and compare it with the limits. Read the <a href="/guides/en/{E2}/">guide to the true cost of online loans</a>.</p>
""",
  faq=[("Can I go to jail if I cannot pay an online loan?", "Not just for the debt. The Constitution says no one shall be imprisoned for nonpayment of a debt. Fraud or bounced checks are different cases."),
       ("Can they text my boss or family?", "They should not, unless that person is your guarantor. Lending apps may not contact people in your contact list to collect."),
       ("Do I still need to pay if I am being harassed?", "Yes, the real debt and lawful charges still need to be paid. Report the harassment and any charges above the limit."),
       ("What if the app is not registered?", "Still report it to the SEC, and to the PNP or NBI if there are threats. Do not pay into a collector's personal account.")],
  related=rel_en(E1, E2, E4))

G4_TL = dict(slug=S4, title=T[S4], small="Gabay · Online loans",
  desc="Step-by-step na plano para makaalis sa utang sa maraming online lending app: ilista ang utang, itigil ang reloan, unahin ang pangangailangan, pumili ng paraan, at makipag-usap sa lender.",
  intro="Maraming Pilipino ang umuutang sa isang app para bayaran ang isa pa. Nakakapagod at nakakatakot ito, pero may paraan palabas. Hakbang-hakbang ito, hindi isang bagsakan.",
  toc=[("ilista", "Ilista lahat"), ("tigil", "Itigil ang reloan"), ("unahin", "Unahin ang pangangailangan"), ("paraan", "Pumili ng paraan"), ("kausap", "Kausapin ang lender"), ("mura", "Mas murang utang"), ("tapos", "Kapag bayad na")],
  body=f"""
<h2 id="ilista">1. Ilista ang lahat ng utang</h2>
<p>Hindi mo malulutas ang hindi mo nakikita. Ilista ang bawat app o pinagkakautangan: <b>natitirang balanse, hulog, due date, at multa o dagdag na interes</b>. Isama pati ang utang sa kamag-anak at sa tindahan.</p>
<p>Puwede mo itong ilagay sa <a href="/hiram/#plano">Plano sa pagbayad ng Hiram</a>. Nasa phone mo lang ito, walang ipinapadala kahit saan.</p>

<h2 id="tigil">2. Itigil ang "utang pambayad sa utang"</h2>
<p>Ayon sa Bangko Sentral, may mga nangungutang na kumukuha ng bagong loan para lang bayaran ang luma, at tinawag itong delikadong debt trap. Bawat reloan ay may bagong fee at interes, kaya lalong lumalaki ang utang. Hangga't kaya, huwag nang kumuha ng bagong loan, at huwag tanggapin ang alok na "pre-approved" na mas malaking halaga.</p>

<h2 id="unahin">3. Unahin ang pangangailangan</h2>
<p>Bago ang utang, siguraduhin muna ang <b>pagkain, upa, kuryente, tubig, at pamasahe papunta sa trabaho</b>. Kung mawala ang trabaho o bahay mo, mas lalong hindi mo mababayaran ang utang. Pagkatapos nito, bayaran ang hulog ng bawat utang para iwas multa.</p>
{{{{CTA}}}}
<h2 id="paraan">4. Pumili ng paraan sa sobrang pera</h2>
<p>Ang anumang matitira pagkatapos ng hulog ay ilagay sa iisang utang hanggang matapos ito. Pagkatapos, ilipat ang hulog nito sa susunod. Dalawa ang karaniwang paraan:</p>
<ul>
<li><b>Pinakamahal muna</b> (avalanche): unahin ang may pinakamataas na interes o multa. Pinakamalaki ang matitipid mo.</li>
<li><b>Pinakamaliit muna</b> (snowball): unahin ang pinakamaliit na balanse. Mas mabilis kang makakakita ng "tapos na", kaya mas madaling ituloy.</li>
</ul>
<p>Pareho itong gumagana kung tuloy-tuloy. Ipinapakita ng Hiram kung kailan ka matatapos sa bawat paraan.</p>

<h2 id="kausap">5. Kausapin ang lender bago ma-late</h2>
<ul>
<li>Magpadala ng mensahe sa opisyal na email o chat ng app. Sabihin ang sitwasyon at kung magkano at kailan mo kayang magbayad.</li>
<li>Humingi ng extension, mas mahabang termino, o pagtanggal ng multa.</li>
<li>Siguraduhing nakasulat ang anumang napagkasunduan.</li>
<li>Para sa loan na ₱10,000 pababa at hanggang 4 na buwan, sakop pa rin ng limit ng SEC ang loan na ni-renew o ni-restructure.</li>
</ul>
<div class="ex"><span class="lb">Halimbawang mensahe sa lender</span><p>Magandang araw po. Ako po si [pangalan], loan no. [numero]. Nahihirapan po akong bayaran nang buo ang due ko sa [petsa]. Kaya ko pong magbayad ng ₱[halaga] tuwing [a-15 at a-30]. Puwede po bang i-adjust ang schedule at alisin ang multa? Salamat po.</p></div>

<h2 id="mura">6. Palitan ng mas murang utang, kung kaya</h2>
<p>Kung kwalipikado ka, ang SSS salary loan, Pag-IBIG Multi-Purpose Loan, o loan sa kooperatiba ay kadalasang mas mababa ang interes kaysa sa lending app. Puwede itong gamitin para bayaran agad ang pinakamahal na utang. Gawin lang ito kung <b>mas mababa talaga ang kabuuang gastos</b> at kung titigil ka na sa pag-utang sa apps. Tingnan ang kasalukuyang patakaran sa sss.gov.ph at pagibigfund.gov.ph.</p>

<h2 id="tapos">7. Kapag bayad na</h2>
<ul>
<li>Humingi ng <b>proof of full payment</b> o certificate na bayad na, at i-screenshot ang zero na balanse.</li>
<li>Pagkatapos, isara ang account at i-uninstall ang app. Puwede mo ring hilingin na burahin ang personal data mo.</li>
<li>Simulan ang maliit na emergency fund, kahit ₱20 kada araw, para hindi na bumalik sa apps sa susunod na gipit.</li>
</ul>
<p>Kung hinaharass ka habang nagbabayad, basahin ang <a href="/guides/{S3}/">gabay sa karapatan mo laban sa harassment</a>.</p>
""",
  faq=[("Alin ang dapat kong unahin bayaran?", "Bayaran muna ang hulog ng lahat para iwas multa. Ang sobrang pera ay ilagay sa pinakamahal na utang, o sa pinakamaliit kung kailangan mo ng mabilis na panalo."),
       ("Puwede ba akong humingi ng extension sa lending app?", "Oo. Humingi sa sulat bago ma-late at sabihin kung magkano at kailan ka makakabayad. Siguraduhing nakasulat ang napagkasunduan."),
       ("Mabuti bang mag-loan sa SSS o Pag-IBIG para bayaran ang apps?", "Puwede, kung mas mababa ang kabuuang gastos at titigil ka na sa pag-utang sa apps. Kung uutang ka ulit sa apps pagkatapos, lalo lang lalaki ang utang."),
       ("Paano kung hindi talaga kaya ng kita ko?", "Unahin ang pagkain, upa at pamasahe. Kausapin ang lahat ng lender para sa mas mahabang termino, at ireklamo sa SEC ang singil na lampas sa limit.")],
  related=rel_tl(S2, S3, S1))

G4_EN = dict(slug=E4, title=T[E4], small="Guide · Online loans",
  desc="A step-by-step plan to get out of debt across several online lending apps: list your debts, stop reloaning, cover needs first, choose a method, and talk to lenders.",
  intro="Many Filipinos borrow from one app to pay another. It is exhausting and scary, but there is a way out. It happens step by step, not all at once.",
  toc=[("list", "List everything"), ("stop", "Stop reloaning"), ("needs", "Needs first"), ("method", "Choose a method"), ("talk", "Talk to lenders"), ("cheaper", "Cheaper debt"), ("done", "When it is paid")],
  body=f"""
<h2 id="list">1. List every debt</h2>
<p>You cannot fix what you cannot see. List every app or lender: <b>balance left, payment, due date, and penalties or added interest</b>. Include debts to relatives and to the neighborhood store.</p>
<p>You can put them in <a href="/hiram/#plan">Hiram's payoff planner</a>. It stays on your phone and is not sent anywhere.</p>

<h2 id="stop">2. Stop borrowing to pay debts</h2>
<p>The Bangko Sentral has found borrowers taking new loans just to pay old ones, and calls it a dangerous debt trap. Every reloan brings new fees and interest, so the debt keeps growing. As much as you can, stop taking new loans, and turn down "pre-approved" offers for bigger amounts.</p>

<h2 id="needs">3. Cover your needs first</h2>
<p>Before debts, make sure of <b>food, rent, electricity, water, and fare to work</b>. If you lose your job or home, you will be even less able to pay. After that, pay the minimum on every debt to avoid penalties.</p>
{{{{CTA}}}}
<h2 id="method">4. Choose where extra money goes</h2>
<p>Put anything left after the payments into one debt until it is done. Then move its payment to the next one. There are two common methods:</p>
<ul>
<li><b>Most expensive first</b> (avalanche): start with the highest interest or penalties. You save the most money.</li>
<li><b>Smallest first</b> (snowball): start with the smallest balance. You see a "done" sooner, which makes it easier to keep going.</li>
</ul>
<p>Both work if you stick with them. Hiram shows when you will finish with each method.</p>

<h2 id="talk">5. Talk to lenders before you are late</h2>
<ul>
<li>Message the app's official email or chat. Explain your situation and how much and when you can pay.</li>
<li>Ask for an extension, a longer term, or waived penalties.</li>
<li>Make sure any agreement is in writing.</li>
<li>For loans of ₱10,000 or less up to 4 months, renewed or restructured loans are still covered by the SEC limits.</li>
</ul>
<div class="ex"><span class="lb">Sample message to a lender</span><p>Good day. I am [name], loan no. [number]. I am having trouble paying my full amount due on [date]. I can pay ₱[amount] every [15th and 30th]. Can you adjust my schedule and waive the penalty? Thank you.</p></div>

<h2 id="cheaper">6. Swap for cheaper debt, if you can</h2>
<p>If you qualify, an SSS salary loan, a Pag-IBIG Multi-Purpose Loan or a cooperative loan usually costs less than a lending app. You can use it to pay off the most expensive debts right away. Only do this if <b>the total cost really goes down</b> and you stop borrowing from apps. Check current rules at sss.gov.ph and pagibigfund.gov.ph.</p>

<h2 id="done">7. When it is paid</h2>
<ul>
<li>Ask for <b>proof of full payment</b> or a certificate, and screenshot the zero balance.</li>
<li>Then close the account and uninstall the app. You can also ask them to delete your personal data.</li>
<li>Start a small emergency fund, even ₱20 a day, so you do not go back to apps the next time money is tight.</li>
</ul>
<p>If you are being harassed while you pay, read the <a href="/guides/en/{E3}/">guide to your rights against harassment</a>.</p>
""",
  faq=[("Which debt should I pay first?", "Pay the minimum on all of them to avoid penalties. Put extra money on the most expensive debt, or on the smallest one if you need a quick win."),
       ("Can I ask a lending app for an extension?", "Yes. Ask in writing before you are late, and say how much and when you can pay. Make sure the agreement is in writing."),
       ("Is it a good idea to borrow from SSS or Pag-IBIG to pay the apps?", "It can be, if the total cost goes down and you stop borrowing from apps. If you borrow from apps again afterward, the debt only grows."),
       ("What if my income really is not enough?", "Cover food, rent and fare first. Ask every lender for a longer term, and report any charges above the limit to the SEC.")],
  related=rel_en(E2, E3, E1))

GUIDES = [(G1_TL, G1_EN), (G2_TL, G2_EN), (G3_TL, G3_EN), (G4_TL, G4_EN)]

# ---------------- SSS and Pag-IBIG guides ----------------
S5, S6 = "sss-salary-loan", "pag-ibig-multi-purpose-loan"
E5, E6 = "sss-salary-loan-guide", "pag-ibig-multi-purpose-loan-guide"
T.update({S5: "SSS Salary Loan: magkano ang mahihiram, magkano ang hulog at paano mag-apply",
          S6: "Pag-IBIG Multi-Purpose Loan: magkano ang mahihiram, hulog at paano mag-apply",
          E5: "SSS Salary Loan: how much you can borrow, the payments and how to apply",
          E6: "Pag-IBIG Multi-Purpose Loan: how much you can borrow, payments and how to apply"})

def R(title, url): return (title, url)
REF = dict(
  sec_olp=R("SEC: List of Recorded Online Lending Platforms", "https://sec.gov.ph/lending-companies-and-financing-companies-2/list-of-recorded-online-lending-platforms/"),
  sec_imsg=R("SEC iMessage portal (reklamo at tanong / complaints and inquiries)", "https://imessage.sec.gov.ph/"),
  sec_adv_tl=R("SEC FINLEND advisory sa Tagalog (2024): reklamo sa OLA sa SEC iMessage", "https://sec.gov.ph/wp-content/uploads/2024/10/2024Advisory_Tagalog-_FINLEND.pdf"),
  inq_quacks=R("Inquirer: SEC warns vs 'Supreme Money' quacks", "https://business.inquirer.net/593803/sec-warns-vs-supreme-money-quacks"),
  mb_imperson=R("Manila Bulletin (Abr. 2026): SEC warns on firms impersonating lenders", "https://mb.com.ph/2026/04/27/sec-warns-on-firms-impersonating-lenders-to-peddle-loans"),
  inq_crackdown=R("Inquirer: SEC, gov't agencies boost crackdown on abusive lending practices", "https://business.inquirer.net/581238/sec-govt-agencies-boost-crackdown-on-abusive-lending-practices"),
  ms_cap=R("Manila Standard (Dis. 2025): SEC cuts loan interest rate cap to 12%", "https://manilastandard.net/business/314679282/sec-cuts-loan-interest-rate-cap-to-12.html"),
  ps_cap=R("Philstar (Dis. 2025): SEC lowers interest rate cap for lending firms", "https://www.philstar.com/business/2025/12/12/2493555/sec-lowers-interest-rate-cap-lending-firms"),
  ndv_mc14=R("NDV Law: Explainer on SEC MC No. 14, s. 2025 (recalibrated interest ceilings)", "https://ndvlaw.com/ceilings-on-interest-rates-for-unsecured-loans-not-exceeding-p10000-an-explainer-on-the-recalibrated-ceilings-on-interest-rates-and-other-fees-charged-by-financing-companies-and-lending-companies-s/"),
  sec_mc3=R("SEC MC No. 3, s. 2022: implementing BSP Circular 1133 (dating limit / earlier caps)", "https://lpr.adb.org/sites/default/files/2024-04/philippines-2022-mc-no-03.pdf"),
  sec_mc18=R("SEC MC No. 18, s. 2019: Prohibition on Unfair Debt Collection Practices", "https://sec.gov.ph/reportorial-requirements/corporations-with-secondary-licenses/financing-companies/www.sec.gov.ph/mc-2019/mc-no-18-s-2019-prohibition-on-unfair-debt-collection-practices-of-financing-companiesfc-and-lending-companieslc"),
  bw_mc18=R("BusinessWorld (2019): SEC cracks down on unfair debt collection practices", "https://www.bworldonline.com/?p=249677"),
  ra11765=R("RA 11765, Financial Products and Services Consumer Protection Act (Lawphil)", "https://lawphil.net/statutes/repacts/ra2022/ra_11765_2022.html"),
  consti=R("1987 Constitution, Article III, Section 20 (Lawphil)", "https://lawphil.net/consti/cons1987.html"),
  npc=R("National Privacy Commission", "https://privacy.gov.ph/"),
  bw_myloan=R("BusinessWorld (Peb. 2026): SEC fines Myloan over unfair collection tactics", "https://www.bworldonline.com/corporate/2026/02/24/732268/sec-fines-myloan-over-unfair-collection-tactics/"),
  mb_bsp=R("Manila Bulletin (Abr. 2026): More Filipinos are borrowing just to eat — BSP", "https://mb.com.ph/2026/04/16/more-filipinos-are-borrowing-just-to-eatbsp"),
  sss_sl=R("SSS: Salary Loan (Circular No. 2025-004)", "https://www.sss.gov.ph/salary-loan/"),
  pna_sss=R("Philippine News Agency (2025): SSS enhances loan programs for members, pensioners", "https://www.pna.gov.ph/articles/1249230"),
  sss_msc=R("SSS: Understanding the SSS Contribution Table (MSC para sa benepisyo / for benefits)", "https://www.sss.gov.ph/?p=2292"),
  mn_sss=R("MoneyNow: SSS salary loan 2026 (halimbawa ng advance interest ng SSS)", "https://moneynow.ph/articles/sss-salary-loan"),
  gma_pi=R("GMA News (Abr. 2025): Pag-IBIG hikes cash loan limit to 90% of savings", "https://www.gmanetwork.com/news/money/personalfinance/944607/pag-ibig-hikes-cash-loan-limit-to-90-of-savings/story/"),
  trib_pi=R("Daily Tribune (Abr. 2025): Pag-IBIG hikes multi-purpose loans, access", "https://tribune.net.ph/2025/04/30/pag-ibig-hikes-multi-purpose-loans-access"),
  ps_pi2021=R("Philstar (2021): Pag-IBIG Fund makes cash loans more affordable (halimbawa ng hulog)", "https://www.philstar.com/business/2021/09/10/2126033/pag-ibig-fund-makes-cash-loans-more-affordable"),
  mn_pi=R("MoneyNow: Pag-IBIG Multi-Purpose Loan 2026 (buod ng loan form HQP-SLF-065)", "https://moneynow.ph/articles/pagibig-multi-purpose-loan"),
  vpi=R("Virtual Pag-IBIG", "https://www.pagibigfundservices.com/virtualpagibig/"),
)
def refs(*k): return [REF[x] for x in k]
G1_TL["refs"] = G1_EN["refs"] = refs("sec_olp", "inq_quacks", "mb_imperson", "inq_crackdown", "sec_imsg", "sec_adv_tl", "ms_cap")
G2_TL["refs"] = G2_EN["refs"] = refs("ms_cap", "ps_cap", "ndv_mc14", "sec_mc3", "sec_imsg", "sss_sl", "gma_pi")
G3_TL["refs"] = G3_EN["refs"] = refs("sec_mc18", "bw_mc18", "ra11765", "inq_crackdown", "consti", "sec_imsg", "sec_adv_tl", "npc", "bw_myloan")
G4_TL["refs"] = G4_EN["refs"] = refs("mb_bsp", "ndv_mc14", "sss_sl", "gma_pi", "sec_imsg")

# link the cheaper options to the new guides
for g, sss, pi in ((G2_TL, f"/guides/{S5}/", f"/guides/{S6}/"), (G4_TL, f"/guides/{S5}/", f"/guides/{S6}/"),
                   (G1_TL, f"/guides/{S5}/", f"/guides/{S6}/"), (G2_EN, f"/guides/en/{E5}/", f"/guides/en/{E6}/"),
                   (G4_EN, f"/guides/en/{E5}/", f"/guides/en/{E6}/"), (G1_EN, f"/guides/en/{E5}/", f"/guides/en/{E6}/")):
    b = g["body"]
    for a, h in (("SSS salary loan", sss), ("Pag-IBIG Multi-Purpose Loan", pi)):
        i = b.find(a)
        if i >= 0: b = b[:i] + f'<a href="{h}">{a}</a>' + b[i + len(a):]
    g["body"] = b
for g in (G1_TL, G2_TL, G4_TL): g["related"] = g["related"] + [(f"/guides/{S5}/", T[S5]), (f"/guides/{S6}/", T[S6])]
for g in (G1_EN, G2_EN, G4_EN): g["related"] = g["related"] + [(f"/guides/en/{E5}/", T[E5]), (f"/guides/en/{E6}/", T[E6])]

CALC_TL = '<div class="cta"><p>Kuwentahin ang mahihiram mo at ang hulog sa SSS o Pag-IBIG gamit ang Hiram. Libre at walang sign-up.</p><a class="btn" href="/hiram/#sss">Buksan ang Hiram ›</a></div>'
CALC_EN = '<div class="cta"><p>Work out how much you can borrow from SSS or Pag-IBIG, and the payments, with Hiram. Free, no sign-up.</p><a class="btn" href="/hiram/#sss">Open Hiram ›</a></div>'

G5_TL = dict(slug=S5, title=T[S5], small="Gabay · SSS at Pag-IBIG",
  desc="Gabay sa SSS Salary Loan 2026: sino ang kwalipikado, magkano ang one-month at two-month loan, 8% na interes, 1% service fee, hulog kada buwan, at paano mag-apply sa My.SSS.",
  intro="Isa ang SSS Salary Loan sa pinakamurang utang na puwede sa karaniwang manggagawa. Narito kung magkano ang mahihiram mo, magkano ang hulog, at paano mag-apply online.",
  toc=[("kwalipikado", "Sino ang puwede"), ("magkano", "Magkano"), ("interes", "Interes at fees"), ("halimbawa", "Halimbawa"), ("apply", "Paano mag-apply"), ("bayad", "Pagbayad")],
  body=f"""
<h2 id="kwalipikado">Sino ang puwedeng umutang</h2>
<ul>
<li><b>One-month loan:</b> may 36 na posted na buwanang hulog, at 6 dito ay sa loob ng 12 buwan bago ang buwan ng pag-apply.</li>
<li><b>Two-month loan:</b> may 72 na posted na hulog, at 6 din dito ay sa loob ng huling 12 buwan.</li>
<li>Employed (kasama ang kasambahay), self-employed, voluntary, non-working spouse, o land-based OFW. Para sa self-employed, voluntary, non-working spouse at OFW, kailangan din ng hindi bababa sa 6 na posted na hulog sa kasalukuyang uri ng membership.</li>
<li>Nasa tamang edad at wala pang 65 taon, walang past-due na salary loan o ibang member loan, at kung employed, updated ang employer sa paghulog.</li>
<li>May aktibong disbursement account na naka-enroll sa SSS (DAEM), gaya ng bank account o e-wallet na tinatanggap ng SSS.</li>
</ul>

<h2 id="magkano">Magkano ang mahihiram</h2>
<p>Batay ito sa <b>average ng huling 12 posted na Monthly Salary Credit (MSC)</b> mo sa Regular SS, ini-round up sa susunod na MSC:</p>
<ul>
<li><b>One-month loan</b> = 1 × average MSC</li>
<li><b>Two-month loan</b> = 2 × average MSC</li>
</ul>
<p>Ang pinakamataas na MSC na binibilang para sa benepisyo ay ₱20,000, kaya hanggang <b>₱20,000</b> ang one-month loan at hanggang <b>₱40,000</b> ang two-month loan. Kung mas maliit ang hiniling mo, iyon ang ibibigay.</p>
{CALC_TL}
<h2 id="interes">Interes at fees</h2>
<ul>
<li><b>Interes:</b> 8% kada taon sa natitirang balanse (diminishing balance). Ginagawa itong 10% kung renewal ito at gumamit ka ng penalty condonation sa nakaraang 5 taon.</li>
<li><b>Service fee:</b> 1% ng loan, ibinabawas sa matatanggap mo.</li>
<li><b>Advance na interes:</b> interes mula sa araw ng loan hanggang katapusan ng buwan bago ang unang hulog, ibinabawas din.</li>
<li>Ibinabawas din ang natitirang balanse ng dating short-term loan mo sa SSS, kung mayroon.</li>
<li>Makikita ang eksaktong halaga sa <b>Disclosure Statement</b> bago ka pumayag.</li>
</ul>

<h2 id="halimbawa">Halimbawa</h2>
<div class="ex"><span class="lb">One-month loan na ₱20,000 sa 8% kada taon</span><p>Hulog: ₱904.55 kada buwan × 24 = ₱21,709.20. Kabuuang interes: ₱1,709.20.</p><p>Ibabawas: ₱200 na service fee at advance na interes. Kung 46 na araw ang advance na interes, ₱201.64 iyon, kaya mga ₱19,598 ang matatanggap mo.</p></div>
<div class="ex"><span class="lb">Two-month loan na ₱40,000</span><p>Hulog: ₱1,809.09 kada buwan × 24.</p></div>
<p>Ihambing: ang tunay na interes nito ay mga 0.7% kada buwan, kasama na ang fees. Malayo ito sa hanggang 12% kada buwan na puwedeng singilin ng lending app sa maliit na loan.</p>

<h2 id="apply">Paano mag-apply</h2>
<ol>
<li>Mag-log in sa <b>My.SSS</b> sa sss.gov.ph o sa <b>MySSS app</b>.</li>
<li>Siguraduhing naka-enroll ang disbursement account mo (DAEM) at updated ang contact info.</li>
<li>Piliin ang Salary Loan, ang one-month o two-month loan, at basahin ang Disclosure Statement.</li>
<li>Kung employed, kailangang i-certify ng employer ang application.</li>
<li>Hintayin ang approval at ang pagpasok ng pera sa disbursement account mo.</li>
</ol>

<h2 id="bayad">Pagbayad</h2>
<ul>
<li><b>24 na pantay na buwanang hulog.</b> Nagsisimula sa ikalawang buwan pagkatapos ma-approve, at dapat bayaran hanggang sa huling araw ng sumunod na buwan.</li>
<li>Kung employed, kadalasang kinakaltas ito sa sahod at ang employer ang naghuhulog sa SSS.</li>
<li><b>Multa:</b> 1% kada buwan sa late na hulog. Itinuturing na default ang loan kapag lampas sa 6 na hulog ang hindi nabayaran, o may balanse pa pagkatapos ng termino.</li>
</ul>
""",
  faq=[("Ilang hulog sa SSS ang kailangan para makautang?", "36 na posted na buwanang hulog para sa one-month loan, at 72 para sa two-month loan. Sa parehong kaso, kailangan ng 6 na hulog sa loob ng huling 12 buwan."),
       ("Magkano ang pinakamalaking SSS Salary Loan?", "Hanggang ₱20,000 ang one-month loan at hanggang ₱40,000 ang two-month loan, dahil ₱20,000 ang pinakamataas na MSC na binibilang."),
       ("Magkano ang interes ng SSS Salary Loan?", "8% kada taon sa diminishing balance, o 10% kung renewal na gumamit ng penalty condonation sa nakaraang 5 taon. May 1% service fee at advance na interes na ibinabawas."),
       ("Ano ang mangyayari kung ma-late ako?", "May multang 1% kada buwan. Kapag lampas sa 6 na hulog ang hindi nabayaran, default na ang loan.")],
  related=[("/hiram/#sss", "Hiram: SSS at Pag-IBIG loan calculator"), (f"/guides/{S6}/", T[S6]), (f"/guides/{S2}/", T[S2]), (f"/guides/{S4}/", T[S4])],
  refs=refs("sss_sl", "pna_sss", "sss_msc", "mn_sss"))

G5_EN = dict(slug=E5, title=T[E5], small="Guide · SSS and Pag-IBIG",
  desc="A guide to the SSS Salary Loan in 2026: who qualifies, how much the one-month and two-month loans are, 8% interest, the 1% service fee, monthly payments, and how to apply on My.SSS.",
  intro="The SSS Salary Loan is one of the cheapest loans an ordinary worker can get. Here is how much you can borrow, what the payments are, and how to apply online.",
  toc=[("eligible", "Who qualifies"), ("amount", "How much"), ("interest", "Interest and fees"), ("example", "Example"), ("apply", "How to apply"), ("payments", "Payments")],
  body=f"""
<h2 id="eligible">Who can borrow</h2>
<ul>
<li><b>One-month loan:</b> 36 posted monthly contributions, 6 of them within the 12 months before the month you apply.</li>
<li><b>Two-month loan:</b> 72 posted contributions, also with 6 within the last 12 months.</li>
<li>Employed (including kasambahay), self-employed, voluntary, non-working spouse or land-based OFW members. Self-employed, voluntary, non-working spouse and OFW members also need at least 6 posted contributions under their current membership type.</li>
<li>Of legal age and under 65, no past-due salary loan or other member loan, and if employed, an employer that is up to date on remittances.</li>
<li>An active disbursement account enrolled with SSS (DAEM), such as a bank account or an e-wallet SSS accepts.</li>
</ul>

<h2 id="amount">How much you can borrow</h2>
<p>It is based on the <b>average of your last 12 posted Monthly Salary Credits (MSC)</b> under Regular SS, rounded up to the next MSC:</p>
<ul>
<li><b>One-month loan</b> = 1 × average MSC</li>
<li><b>Two-month loan</b> = 2 × average MSC</li>
</ul>
<p>The highest MSC counted for benefits is ₱20,000, so a one-month loan is up to <b>₱20,000</b> and a two-month loan up to <b>₱40,000</b>. If you ask for less, you get what you asked for.</p>
{CALC_EN}
<h2 id="interest">Interest and fees</h2>
<ul>
<li><b>Interest:</b> 8% a year on the remaining balance (diminishing balance). It is 10% for a renewal if you used penalty condonation in the past 5 years.</li>
<li><b>Service fee:</b> 1% of the loan, taken out of what you receive.</li>
<li><b>Advance interest:</b> interest from the loan date to the end of the month before your first payment, also taken out.</li>
<li>Any balance on an earlier SSS short-term loan is deducted too.</li>
<li>The exact amounts are in the <b>Disclosure Statement</b> before you agree.</li>
</ul>

<h2 id="example">Example</h2>
<div class="ex"><span class="lb">A ₱20,000 one-month loan at 8% a year</span><p>Payment: ₱904.55 a month × 24 = ₱21,709.20. Total interest: ₱1,709.20.</p><p>Deducted: the ₱200 service fee and advance interest. With 46 days of advance interest, that is ₱201.64, so you receive about ₱19,598.</p></div>
<div class="ex"><span class="lb">A ₱40,000 two-month loan</span><p>Payment: ₱1,809.09 a month × 24.</p></div>
<p>Compare: the true rate, with fees, is about 0.7% a month. That is far below the up to 12% a month a lending app may charge on a small loan.</p>

<h2 id="apply">How to apply</h2>
<ol>
<li>Log in to <b>My.SSS</b> at sss.gov.ph or the <b>MySSS app</b>.</li>
<li>Make sure your disbursement account (DAEM) is enrolled and your contact details are up to date.</li>
<li>Choose Salary Loan, the one-month or two-month loan, and read the Disclosure Statement.</li>
<li>If you are employed, your employer must certify the application.</li>
<li>Wait for approval and for the money to reach your disbursement account.</li>
</ol>

<h2 id="payments">Payments</h2>
<ul>
<li><b>24 equal monthly payments.</b> They start the second month after approval, and each is due by the last day of the following month.</li>
<li>If you are employed, it is usually deducted from your pay and your employer remits it to SSS.</li>
<li><b>Penalty:</b> 1% a month on late payments. The loan is in default if more than 6 payments are unpaid, or a balance remains after the term.</li>
</ul>
""",
  faq=[("How many SSS contributions do I need to borrow?", "36 posted monthly contributions for a one-month loan, and 72 for a two-month loan. Either way, 6 must be within the last 12 months."),
       ("What is the largest SSS Salary Loan?", "Up to ₱20,000 for a one-month loan and up to ₱40,000 for a two-month loan, because ₱20,000 is the highest MSC counted."),
       ("What is the SSS Salary Loan interest rate?", "8% a year on a diminishing balance, or 10% for a renewal that used penalty condonation in the past 5 years. A 1% service fee and advance interest are deducted."),
       ("What happens if I pay late?", "There is a 1% a month penalty. If more than 6 payments are unpaid, the loan is in default.")],
  related=[("/hiram/#sss", "Hiram: SSS and Pag-IBIG loan calculator"), (f"/guides/en/{E6}/", T[E6]), (f"/guides/en/{E2}/", T[E2]), (f"/guides/en/{E4}/", T[E4])],
  refs=refs("sss_sl", "pna_sss", "sss_msc", "mn_sss"))

G6_TL = dict(slug=S6, title=T[S6], small="Gabay · SSS at Pag-IBIG",
  desc="Gabay sa Pag-IBIG Multi-Purpose Loan (MPL) 2026: hanggang 90% ng ipon mo, 12 buwang hulog para maging kwalipikado, 1.4583% kada buwan, 1 hanggang 3 taon na bayaran, at paano mag-apply sa Virtual Pag-IBIG.",
  intro="Ang Pag-IBIG Multi-Purpose Loan ay cash loan na nakabatay sa sarili mong ipon sa Pag-IBIG. Narito kung magkano ang mahihiram, magkano ang hulog, at paano ito ihambing sa SSS at sa lending apps.",
  toc=[("kwalipikado", "Sino ang puwede"), ("magkano", "Magkano"), ("interes", "Interes at bayaran"), ("halimbawa", "Halimbawa"), ("apply", "Paano mag-apply"), ("hambing", "SSS o Pag-IBIG")],
  body=f"""
<h2 id="kwalipikado">Sino ang puwedeng umutang</h2>
<ul>
<li>Aktibong miyembro na may <b>hindi bababa sa 12 buwanang ipon</b> (hulog). Mula Mayo 16, 2025, 12 na lang ito mula sa dating 24.</li>
<li>Walang Multi-Purpose Loan, Calamity Loan o HELPs na naka-default.</li>
<li>May sapat na patunay ng kita.</li>
</ul>

<h2 id="magkano">Magkano ang mahihiram</h2>
<p>Hanggang <b>90% ng Total Accumulated Value (TAV)</b> mo, ang kabuuan ng ipon mo sa Pag-IBIG. Ibinabawas dito ang natitirang balanse ng iba mong short-term loan sa Pag-IBIG. Ang huling halaga ay ang pinakamaliit sa: hiniling mo, 90% ng TAV, at kayang bayaran ng sahod mo.</p>
<div class="ex"><span class="lb">Halimbawa</span><p>TAV na ₱60,000 × 90% = ₱54,000 ang pinakamalaking puwedeng hiramin, kung wala kang ibang short-term loan sa Pag-IBIG.</p></div>
{CALC_TL.replace('#sss', '#pagibig')}
<h2 id="interes">Interes at bayaran</h2>
<ul>
<li><b>Interes:</b> 1.4583% kada buwan sa natitirang balanse (diminishing balance), o mga 17.5% kada taon.</li>
<li><b>Termino:</b> 1, 2 o 3 taon (12, 24 o 36 na buwan).</li>
<li><b>Grace period:</b> ayon sa loan form, dalawang buwan bago ang unang hulog, kaya sa ikatlong buwan ka magsisimulang magbayad. Tumatakbo pa rin ang interes sa grace period.</li>
<li><b>Multa:</b> ayon sa loan form, 1/20 ng 1% ng hindi nabayarang halaga kada araw ng pagkaantala.</li>
<li>Ayon sa Pag-IBIG, karamihan ng kinikitang interes sa MPL ay ibinabalik sa mga miyembro bilang dibidendo.</li>
</ul>

<h2 id="halimbawa">Halimbawa</h2>
<div class="ex"><span class="lb">Halimbawa ng Pag-IBIG: ₱20,000</span><p>2 taon: ₱1,016.52 kada buwan. 3 taon: ₱734.57 kada buwan.</p></div>
<p>Ang Hiram ay nagbibigay ng mga ₱1,022.63 kada buwan para sa ₱20,000 sa loob ng 2 taon, malapit sa halimbawa ng Pag-IBIG. Ang Pag-IBIG ang may eksaktong halaga sa loan mo.</p>

<h2 id="apply">Paano mag-apply</h2>
<ol>
<li>Ihanda ang <b>Multi-Purpose Loan Application Form (HQP-SLF-065)</b> na pirmado mo, ng employer mo kung employed, at ng dalawang saksi.</li>
<li>Ihanda ang cash card kung saan ipapasok ang pera (Pag-IBIG Loyalty Card Plus o Landbank cash card), valid ID, at selfie na hawak ang ID.</li>
<li>Pumunta sa <b>Virtual Pag-IBIG</b>, piliin ang short-term loan, Multi-Purpose Loan, at ang termino. Ilagay ang OTP at i-upload ang mga dokumento.</li>
<li>Itago ang reference number. Kung employed, kailangang i-certify ito ng employer. Puwede ring mag-file sa branch ng Pag-IBIG.</li>
</ol>

<h2 id="hambing">SSS Salary Loan o Pag-IBIG MPL?</h2>
<ul>
<li><b>Mas mura ang SSS:</b> mga 8% kada taon, kumpara sa mga 17.5% kada taon ng Pag-IBIG MPL. Basahin ang <a href="/guides/{S5}/">gabay sa SSS Salary Loan</a>.</li>
<li><b>Mas malaki minsan ang Pag-IBIG:</b> kung malaki na ang ipon mo, puwedeng lumampas sa ₱40,000 ang MPL.</li>
<li><b>Pareho silang mas mura</b> kaysa sa online lending app, na puwedeng umabot sa 12% kada buwan sa maliit na loan.</li>
</ul>
""",
  faq=[("Magkano ang puwede kong hiramin sa Pag-IBIG MPL?", "Hanggang 90% ng Total Accumulated Value mo, bawas ang balanse ng iba mong short-term loan sa Pag-IBIG. Puwede pa itong ibaba depende sa kakayahan mong magbayad."),
       ("Ilang hulog sa Pag-IBIG ang kailangan?", "Hindi bababa sa 12 buwanang ipon, mula Mayo 16, 2025."),
       ("Magkano ang interes ng Pag-IBIG MPL?", "1.4583% kada buwan sa diminishing balance, o mga 17.5% kada taon."),
       ("Kailan ang unang hulog?", "Ayon sa loan form, may dalawang buwang grace period, kaya sa ikatlong buwan ang unang hulog.")],
  related=[("/hiram/#pagibig", "Hiram: SSS at Pag-IBIG loan calculator"), (f"/guides/{S5}/", T[S5]), (f"/guides/{S2}/", T[S2]), (f"/guides/{S4}/", T[S4])],
  refs=refs("gma_pi", "trib_pi", "ps_pi2021", "mn_pi", "vpi"))

G6_EN = dict(slug=E6, title=T[E6], small="Guide · SSS and Pag-IBIG",
  desc="A guide to the Pag-IBIG Multi-Purpose Loan (MPL) in 2026: up to 90% of your savings, 12 monthly savings to qualify, 1.4583% a month, 1 to 3 years to pay, and how to apply on Virtual Pag-IBIG.",
  intro="The Pag-IBIG Multi-Purpose Loan is a cash loan based on your own Pag-IBIG savings. Here is how much you can borrow, what the payments are, and how it compares with SSS and lending apps.",
  toc=[("eligible", "Who qualifies"), ("amount", "How much"), ("interest", "Interest and terms"), ("example", "Example"), ("apply", "How to apply"), ("compare", "SSS or Pag-IBIG")],
  body=f"""
<h2 id="eligible">Who can borrow</h2>
<ul>
<li>An active member with <b>at least 12 monthly savings</b> (contributions). Since May 16, 2025, it is 12 instead of the earlier 24.</li>
<li>No Multi-Purpose Loan, Calamity Loan or HELPs in default.</li>
<li>Enough proof of income.</li>
</ul>

<h2 id="amount">How much you can borrow</h2>
<p>Up to <b>90% of your Total Accumulated Value (TAV)</b>, the total of your Pag-IBIG savings. The balance of any other Pag-IBIG short-term loan is deducted. The final amount is the lowest of: what you ask for, 90% of TAV, and what your pay can cover.</p>
<div class="ex"><span class="lb">Example</span><p>A TAV of ₱60,000 × 90% = ₱54,000 is the most you can borrow, if you have no other Pag-IBIG short-term loan.</p></div>
{CALC_EN.replace('#sss', '#pagibig')}
<h2 id="interest">Interest and terms</h2>
<ul>
<li><b>Interest:</b> 1.4583% a month on the remaining balance (diminishing balance), or about 17.5% a year.</li>
<li><b>Term:</b> 1, 2 or 3 years (12, 24 or 36 months).</li>
<li><b>Grace period:</b> per the loan form, two months before the first payment, so you start paying in the third month. Interest still runs during the grace period.</li>
<li><b>Penalty:</b> per the loan form, 1/20 of 1% of the unpaid amount for each day of delay.</li>
<li>Pag-IBIG says most of the interest earned from MPL goes back to members as dividends.</li>
</ul>

<h2 id="example">Example</h2>
<div class="ex"><span class="lb">Pag-IBIG's example: ₱20,000</span><p>2 years: ₱1,016.52 a month. 3 years: ₱734.57 a month.</p></div>
<p>Hiram gives about ₱1,022.63 a month for ₱20,000 over 2 years, close to Pag-IBIG's example. Pag-IBIG has the exact figures for your loan.</p>

<h2 id="apply">How to apply</h2>
<ol>
<li>Prepare the <b>Multi-Purpose Loan Application Form (HQP-SLF-065)</b>, signed by you, your employer if employed, and two witnesses.</li>
<li>Prepare the cash card for the money (Pag-IBIG Loyalty Card Plus or a Landbank cash card), a valid ID, and a selfie holding the ID.</li>
<li>Go to <b>Virtual Pag-IBIG</b>, choose short-term loan, Multi-Purpose Loan, and your term. Enter the OTP and upload the documents.</li>
<li>Keep the reference number. If employed, your employer must certify it. You can also file at a Pag-IBIG branch.</li>
</ol>

<h2 id="compare">SSS Salary Loan or Pag-IBIG MPL?</h2>
<ul>
<li><b>SSS is cheaper:</b> about 8% a year, compared with about 17.5% a year for the Pag-IBIG MPL. Read the <a href="/guides/en/{E5}/">SSS Salary Loan guide</a>.</li>
<li><b>Pag-IBIG can be bigger:</b> if your savings are large, the MPL can go above ₱40,000.</li>
<li><b>Both are cheaper</b> than an online lending app, which may charge up to 12% a month on a small loan.</li>
</ul>
""",
  faq=[("How much can I borrow with the Pag-IBIG MPL?", "Up to 90% of your Total Accumulated Value, minus the balance of other Pag-IBIG short-term loans. It may be lowered based on your ability to pay."),
       ("How many Pag-IBIG contributions do I need?", "At least 12 monthly savings, since May 16, 2025."),
       ("What is the Pag-IBIG MPL interest rate?", "1.4583% a month on a diminishing balance, or about 17.5% a year."),
       ("When is the first payment?", "Per the loan form, there is a two-month grace period, so the first payment is in the third month.")],
  related=[("/hiram/#pagibig", "Hiram: SSS and Pag-IBIG loan calculator"), (f"/guides/en/{E5}/", T[E5]), (f"/guides/en/{E2}/", T[E2]), (f"/guides/en/{E4}/", T[E4])],
  refs=refs("gma_pi", "trib_pi", "ps_pi2021", "mn_pi", "vpi"))

GUIDES += [(G5_TL, G5_EN), (G6_TL, G6_EN)]

# ---------------- Calamity loan guide ----------------
S7, E7 = "calamity-loan-sss-at-pag-ibig", "sss-and-pag-ibig-calamity-loan-guide"
T.update({S7: "Calamity Loan ng SSS at Pag-IBIG: sino ang puwede, magkano at paano mag-apply",
          E7: "SSS and Pag-IBIG Calamity Loans: who qualifies, how much and how to apply"})
REF.update(
  sss_cal=R("SSS: Calamity Loan Program (Circular No. 2025-006)", "https://www.sss.gov.ph/calamity-loan/"),
  malaya_pi_cal=R("Malaya (2025): Pag-IBIG Fund mobilizes calamity loan for members hit by typhoon Crising", "https://malaya.com.ph/business/business-news/pag-ibig-fund-mobilizes-calamity-loan-for-members-hit-by-typhoon-crising/"),
  pna_pi_cal=R("Philippine News Agency (2025): Pag-IBIG offers 'Crising' victims calamity loan, insurance claims", "https://www.pna.gov.ph/articles/1254947"),
  sunstar_pi_cal=R("SunStar (2025): Pag-IBIG offers aid to Typhoon Crising-hit members", "https://www.sunstar.com.ph/cebu/pag-ibig-offers-aid-to-typhoon-crising-hit-members"),
  bm_pi_2026=R("BusinessMirror (Hun. 2026): Pag-IBIG Fund offers payment moratorium after Mindanao earthquake", "https://businessmirror.com.ph/2026/06/11/pag-ibig-fund-offers-payment-moratorium-housing-loan-insurance-following-mindanao-earthquake/"),
  mn_pi_loans=R("MoneyNow: Pag-IBIG cash loans in 2026 (halimbawa ng hulog ng Calamity Loan)", "https://moneynow.ph/articles/pag-ibig-loan"),
)
CAL_CTA_TL = '<div class="cta"><p>Kuwentahin ang Calamity Loan mo sa SSS o Pag-IBIG gamit ang Hiram. Libre at walang sign-up.</p><a class="btn" href="/hiram/#calamity">Buksan ang Hiram ›</a></div>'
CAL_CTA_EN = '<div class="cta"><p>Work out your SSS or Pag-IBIG Calamity Loan with Hiram. Free, no sign-up.</p><a class="btn" href="/hiram/#calamity">Open Hiram ›</a></div>'

G7_TL = dict(slug=S7, title=T[S7], small="Gabay · SSS at Pag-IBIG",
  desc="Gabay sa Calamity Loan ng SSS (7% kada taon) at Pag-IBIG (5.95% kada taon) para sa lugar na may state of calamity: sino ang kwalipikado, magkano, hulog, at paano mag-apply online.",
  intro="Kapag tinamaan ng bagyo, lindol o baha ang lugar mo at nagdeklara ng state of calamity, may murang loan ang SSS at Pag-IBIG. Mas mura ito kaysa sa karaniwang salary loan, at malayong mas mura kaysa sa lending app.",
  toc=[("kailan", "Kailan puwede"), ("sss", "SSS Calamity Loan"), ("pagibig", "Pag-IBIG Calamity Loan"), ("hambing", "Paghahambing"), ("tips", "Mga paalala")],
  body=f"""
<h2 id="kailan">Kailan puwedeng mag-apply</h2>
<p>Bukas lang ang Calamity Loan kapag ang lugar mo ay <b>idineklarang nasa state of calamity</b>, gaya pagkatapos ng malakas na bagyo, lindol o baha. Kapag may deklarasyon, inaanunsyo ng SSS at Pag-IBIG kung aling lugar ang sakop at hanggang kailan puwedeng mag-apply. Bantayan ang kanilang opisyal na website at Facebook page.</p>

<h2 id="sss">SSS Calamity Loan</h2>
<ul>
<li><b>Sino ang puwede:</b> may 36 na posted na buwanang hulog, at 6 dito ay sa loob ng 12 buwan bago mag-apply. Ang nakarehistrong address mo, o ang employer mo, ay dapat nasa lugar na may state of calamity noong nangyari ito. Wala pang 65 taon, at walang past-due na calamity, salary o ibang short-term loan.</li>
<li><b>Magkano:</b> ang average ng huling 12 posted na monthly salary credit mo, ini-round up sa susunod na MSC. Dahil ₱20,000 ang pinakamataas na MSC na binibilang, hanggang ₱20,000 ito.</li>
<li><b>Interes:</b> 7% kada taon sa diminishing balance. Ginagawa itong 10% kung renewal na gumamit ng penalty condonation sa nakaraang 5 taon.</li>
<li><b>Ibinabawas:</b> 1% na service fee, advance na interes hanggang bago ang unang hulog, at balanse ng dating calamity loan kung mayroon.</li>
<li><b>Bayaran:</b> 24 na buwanang hulog, simula sa ikalawang buwan pagkatapos ma-approve. 1% kada buwan ang multa sa late.</li>
<li><b>Paano mag-apply:</b> online sa My.SSS o sa MySSS app. Kailangan ng aktibong disbursement account na naka-enroll sa SSS (DAEM).</li>
</ul>
<div class="ex"><span class="lb">Halimbawa: SSS Calamity Loan na ₱20,000</span><p>Hulog: mga ₱895.45 kada buwan × 24. Ibabawas ang ₱200 na service fee at advance na interes. Sa halimbawa ng SSS, ₱176.44 ang interes para sa 46 na araw.</p></div>
{{{{CALCTA}}}}
<h2 id="pagibig">Pag-IBIG Calamity Loan</h2>
<ul>
<li><b>Sino ang puwede:</b> miyembrong nakatira sa lugar na idineklarang nasa state of calamity. Tanungin sa Pag-IBIG ang kailangang bilang ng hulog.</li>
<li><b>Kailan:</b> sa loob ng <b>90 araw</b> mula sa deklarasyon ng state of calamity.</li>
<li><b>Magkano:</b> hanggang 90% ng kabuuang ipon mo sa Pag-IBIG (kasama ang hulog mo, hulog ng employer, at dibidendo), bawas ang balanse ng ibang short-term loan sa Pag-IBIG.</li>
<li><b>Interes:</b> 5.95% kada taon, isa sa pinakamababa para sa cash loan.</li>
<li><b>Bayaran:</b> hanggang 3 taon, may 3 buwang grace period bago ang unang hulog. Tumatakbo pa rin ang interes sa grace period.</li>
<li><b>Kailangan:</b> Calamity Loan Application Form, valid ID, patunay ng kita o income na sertipikado ng employer, at Pag-IBIG Loyalty Card Plus. Puwedeng mag-apply online sa Virtual Pag-IBIG.</li>
</ul>
<div class="ex"><span class="lb">Halimbawa ng Pag-IBIG: Calamity Loan na ₱20,000</span><p>2 taon: ₱897.23 kada buwan. 3 taon: ₱615.72 kada buwan.</p></div>

<h2 id="hambing">Paghahambing</h2>
<table class="t"><thead><tr><th></th><th>SSS Calamity Loan</th><th>Pag-IBIG Calamity Loan</th></tr></thead><tbody>
<tr><td>Interes</td><td>7% kada taon</td><td>5.95% kada taon</td></tr>
<tr><td>Magkano</td><td>Hanggang 1 buwang salary credit (max ₱20,000)</td><td>Hanggang 90% ng ipon sa Pag-IBIG</td></tr>
<tr><td>Bayaran</td><td>24 na buwan</td><td>Hanggang 3 taon, 3 buwang grace period</td></tr>
<tr><td>Fees</td><td>1% service fee at advance na interes</td><td>Interes sa grace period</td></tr></tbody></table>
<p>Puwede kang mag-apply sa dalawa kung kwalipikado ka. Mas mura ang dalawang ito kaysa sa <a href="/guides/{S5}/">SSS Salary Loan</a> at <a href="/guides/{S6}/">Pag-IBIG MPL</a>.</p>

<h2 id="tips">Mga paalala</h2>
<ul>
<li><b>Mag-ingat sa scam.</b> Libre ang pag-apply sa SSS at Pag-IBIG. Huwag magbayad sa "fixer" o "agent" na nangangakong mapapabilis ang loan, at huwag ibigay ang password o OTP mo.</li>
<li><b>Huwag nang umutang sa lending app</b> kung kwalipikado ka sa Calamity Loan. Basahin ang <a href="/guides/{S2}/">gabay sa tunay na interes</a>.</li>
<li><b>Tingnan ang ibang tulong.</b> Kapag may kalamidad, nag-aalok din minsan ang Pag-IBIG ng payment moratorium para sa housing loan.</li>
</ul>
""",
  faq=[("Magkano ang interes ng SSS Calamity Loan?", "7% kada taon sa diminishing balance, o 10% kung renewal na gumamit ng penalty condonation sa nakaraang 5 taon. May 1% service fee at advance na interes."),
       ("Magkano ang interes ng Pag-IBIG Calamity Loan?", "5.95% kada taon, babayaran hanggang 3 taon, may 3 buwang grace period."),
       ("Hanggang kailan puwedeng mag-apply sa Pag-IBIG Calamity Loan?", "Sa loob ng 90 araw mula sa deklarasyon ng state of calamity sa lugar mo."),
       ("Puwede ba akong mag-apply sa SSS at Pag-IBIG nang sabay?", "Oo, kung kwalipikado ka sa dalawa. Magkahiwalay na ahensya at magkahiwalay na loan ang mga ito.")],
  related=[("/hiram/#calamity", "Hiram: SSS at Pag-IBIG loan calculator"), (f"/guides/{S5}/", T[S5]), (f"/guides/{S6}/", T[S6]), (f"/guides/{S1}/", T[S1])],
  refs=refs("sss_cal", "malaya_pi_cal", "pna_pi_cal", "sunstar_pi_cal", "bm_pi_2026", "ps_pi2021", "mn_pi_loans"))

G7_EN = dict(slug=E7, title=T[E7], small="Guide · SSS and Pag-IBIG",
  desc="A guide to the SSS Calamity Loan (7% a year) and Pag-IBIG Calamity Loan (5.95% a year) for areas under a state of calamity: who qualifies, how much, payments, and how to apply online.",
  intro="When a typhoon, earthquake or flood hits your area and a state of calamity is declared, SSS and Pag-IBIG offer low-cost loans. They are cheaper than their regular salary loans, and far cheaper than a lending app.",
  toc=[("when", "When you can apply"), ("sss", "SSS Calamity Loan"), ("pagibig", "Pag-IBIG Calamity Loan"), ("compare", "Comparison"), ("tips", "Reminders")],
  body=f"""
<h2 id="when">When you can apply</h2>
<p>A Calamity Loan opens only when your area is <b>declared under a state of calamity</b>, such as after a strong typhoon, earthquake or flood. After a declaration, SSS and Pag-IBIG announce which areas are covered and until when you can apply. Watch their official websites and Facebook pages.</p>

<h2 id="sss">SSS Calamity Loan</h2>
<ul>
<li><b>Who qualifies:</b> 36 posted monthly contributions, 6 of them within the 12 months before you apply. Your registered address, or your employer, must be in the area under a state of calamity at the time. Under 65, with no past-due calamity, salary or other short-term loan.</li>
<li><b>How much:</b> the average of your last 12 posted monthly salary credits, rounded up to the next MSC. Since ₱20,000 is the highest MSC counted, it is up to ₱20,000.</li>
<li><b>Interest:</b> 7% a year on a diminishing balance. It is 10% for a renewal that used penalty condonation in the past 5 years.</li>
<li><b>Deducted:</b> a 1% service fee, advance interest up to your first payment, and any earlier calamity loan balance.</li>
<li><b>Payments:</b> 24 monthly payments, starting the second month after approval. The late penalty is 1% a month.</li>
<li><b>How to apply:</b> online on My.SSS or the MySSS app. You need an active disbursement account enrolled with SSS (DAEM).</li>
</ul>
<div class="ex"><span class="lb">Example: a ₱20,000 SSS Calamity Loan</span><p>Payment: about ₱895.45 a month × 24. The ₱200 service fee and advance interest are deducted. In SSS's example, 46 days of interest comes to ₱176.44.</p></div>
{{{{CALCTA}}}}
<h2 id="pagibig">Pag-IBIG Calamity Loan</h2>
<ul>
<li><b>Who qualifies:</b> members living in an area declared under a state of calamity. Ask Pag-IBIG how many contributions you need.</li>
<li><b>When:</b> within <b>90 days</b> of the state of calamity declaration.</li>
<li><b>How much:</b> up to 90% of your total Pag-IBIG savings (your contributions, your employer's share and dividends), minus any other Pag-IBIG short-term loan balance.</li>
<li><b>Interest:</b> 5.95% a year, one of the lowest for a cash loan.</li>
<li><b>Payments:</b> up to 3 years, with a 3-month grace period before the first payment. Interest still runs during the grace period.</li>
<li><b>Requirements:</b> a Calamity Loan Application Form, a valid ID, proof of income or employer-certified income, and a Pag-IBIG Loyalty Card Plus. You can apply online through Virtual Pag-IBIG.</li>
</ul>
<div class="ex"><span class="lb">Pag-IBIG's example: a ₱20,000 Calamity Loan</span><p>2 years: ₱897.23 a month. 3 years: ₱615.72 a month.</p></div>

<h2 id="compare">Comparison</h2>
<table class="t"><thead><tr><th></th><th>SSS Calamity Loan</th><th>Pag-IBIG Calamity Loan</th></tr></thead><tbody>
<tr><td>Interest</td><td>7% a year</td><td>5.95% a year</td></tr>
<tr><td>How much</td><td>Up to one month's salary credit (max ₱20,000)</td><td>Up to 90% of Pag-IBIG savings</td></tr>
<tr><td>Payments</td><td>24 months</td><td>Up to 3 years, 3-month grace period</td></tr>
<tr><td>Charges</td><td>1% service fee and advance interest</td><td>Interest during the grace period</td></tr></tbody></table>
<p>You can apply for both if you qualify. Both are cheaper than the <a href="/guides/en/{E5}/">SSS Salary Loan</a> and the <a href="/guides/en/{E6}/">Pag-IBIG MPL</a>.</p>

<h2 id="tips">Reminders</h2>
<ul>
<li><b>Watch out for scams.</b> Applying to SSS and Pag-IBIG is free. Do not pay a "fixer" or "agent" who promises a faster loan, and never share your password or OTP.</li>
<li><b>Skip the lending app</b> if you qualify for a Calamity Loan. Read the <a href="/guides/en/{E2}/">guide to the true cost of online loans</a>.</li>
<li><b>Look for other help.</b> After disasters, Pag-IBIG has also offered a payment moratorium for housing loans.</li>
</ul>
""",
  faq=[("What is the SSS Calamity Loan interest rate?", "7% a year on a diminishing balance, or 10% for a renewal that used penalty condonation in the past 5 years. There is a 1% service fee and advance interest."),
       ("What is the Pag-IBIG Calamity Loan interest rate?", "5.95% a year, payable over up to 3 years, with a 3-month grace period."),
       ("Until when can I apply for a Pag-IBIG Calamity Loan?", "Within 90 days of the state of calamity declaration in your area."),
       ("Can I apply to SSS and Pag-IBIG at the same time?", "Yes, if you qualify for both. They are separate agencies and separate loans.")],
  related=[("/hiram/#calamity", "Hiram: SSS and Pag-IBIG loan calculator"), (f"/guides/en/{E5}/", T[E5]), (f"/guides/en/{E6}/", T[E6]), (f"/guides/en/{E1}/", T[E1])],
  refs=refs("sss_cal", "malaya_pi_cal", "pna_pi_cal", "sunstar_pi_cal", "bm_pi_2026", "ps_pi2021", "mn_pi_loans"))
G7_TL["body"] = G7_TL["body"].replace("{{CALCTA}}", CAL_CTA_TL)
G7_EN["body"] = G7_EN["body"].replace("{{CALCTA}}", CAL_CTA_EN)
for g in (G5_TL, G6_TL): g["related"] = g["related"] + [(f"/guides/{S7}/", T[S7])]
for g in (G5_EN, G6_EN): g["related"] = g["related"] + [(f"/guides/en/{E7}/", T[E7])]
GUIDES += [(G7_TL, G7_EN)]
