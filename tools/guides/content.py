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
<p>Sa survey ng Bangko Sentral noong 2021, 1 sa bawat 10 adult na may utang ang gumamit nito para bayaran ang ibang utang. Bawat reloan ay may bagong fee at interes, kaya lalong lumalaki ang utang. Hangga't kaya, huwag nang kumuha ng bagong loan, at huwag tanggapin ang alok na "pre-approved" na mas malaking halaga.</p>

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
<p>In a 2021 Bangko Sentral survey, 1 in 10 adults with a loan used it to pay other debts. Every reloan brings new fees and interest, so the debt keeps growing. As much as you can, stop taking new loans, and turn down "pre-approved" offers for bigger amounts.</p>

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
  sec_mc18=R("SEC MC No. 18, s. 2019: Prohibition on Unfair Debt Collection Practices", "https://sec.gov.ph/reportorial-requirements/corporations-with-secondary-licenses/financing-companies/www.sec.gov.ph/mc-2019/mc-no-18-s-2019-prohibition-on-unfair-debt-collection-practices-of-financing-companiesfc-and-lending-companieslc"),
  npc=R("National Privacy Commission", "https://privacy.gov.ph/"),
  sss_sl=R("SSS: Salary Loan (Circular No. 2025-004)", "https://www.sss.gov.ph/salary-loan/"),
  pna_sss=R("Philippine News Agency (2025): SSS enhances loan programs for members, pensioners", "https://www.pna.gov.ph/articles/1249230"),
  sss_msc=R("SSS: Understanding the SSS Contribution Table (MSC para sa benepisyo / for benefits)", "https://www.sss.gov.ph/?p=2292"),
)
REF.update(
  sec_mc14=R("SEC Memorandum Circular No. 14, s. 2025: Recalibrated ceilings on interest rates and other fees charged by financing and lending companies", "https://www.sec.gov.ph/mc-2025/sec-mc-no-14-series-of-2025/"),
  sec_mc14_pdf=R("SEC MC No. 14, s. 2025 (PDF)", "https://www.sec.gov.ph/wp-content/uploads/2026/01/2026MC-No-14-S-of-2025-Recalibrated-Ceilings-on-Interest-Rates-and-Other-Fees-Charged-by-FLCs.pdf"),
  sec_pr=R("SEC press releases (Dis. 11, 2025: SEC recalibrates interest rate cap for financing, lending firms)", "https://www.sec.gov.ph/media-briefings/press-release/"),
  sec_mc3_off=R("SEC MC No. 3, s. 2022: implementing BSP Circular 1133 (dating limit)", "https://www.sec.gov.ph/wp-content/uploads/2022/03/2022MC_03.pdf"),
  bsp_1133=R("BSP Circular No. 1133, s. 2021: Ceilings on interest rates and fees of lending and financing companies", "https://www.bsp.gov.ph/Regulations/Issuances/2021/1133.pdf"),
  sec_advs=R("SEC: Advisories (babala laban sa mga app at nagpapanggap / warnings on apps and impostors)", "https://www.sec.gov.ph/investors-education-and-information/advisories/"),
  sec_adv_olp=R("SEC (Ago. 2026): Public advisory on unauthorized online lending platforms, mobile applications and websites", "https://www.sec.gov.ph/advisories-2026/public-advisory-on-unauthorized-online-lending-platforms-olps-mobile-applications-and-websites/"),
  sec_adv_imp=R("SEC (2026): Advisory on the unauthorized use of the name and credentials of Makati Loan, Inc. by the app Peso Cash", "https://www.sec.gov.ph/advisories-2026/public-advisory-on-the-reported-unauthorized-use-of-the-name-registration-details-and-regulatory-credentials-of-makati-loan-inc-in-connection-with-an-online-lending-platform-peso-cash/"),
  joint_adv=R("DICT, NPC at SEC (Mar. 2026): Joint advisory on online lending platforms (hotline 1326)", "https://privacy.gov.ph/wp-content/uploads/2026/03/DICT-NPC-SEC-Public-Advisory-on-Online-Lending-Platforms.pdf"),
  npc_2001=R("National Privacy Commission: Circular 20-01, online lenders barred from harvesting contact lists", "https://privacy.gov.ph/online-lenders-barred-from-harvesting-borrowers-phone-and-social-media-contact-list-says-privacy-commission/"),
  ra11765_og=R("RA 11765, Financial Products and Services Consumer Protection Act (Official Gazette)", "https://www.officialgazette.gov.ph/2022/05/06/republic-act-no-11765/"),
  consti_og=R("1987 Constitution, Article III, Section 20 (Official Gazette)", "https://www.officialgazette.gov.ph/constitutions/1987-constitution/"),
  bsp_dp=R("BSP Discussion Paper DP2025-09: What matters for consumer credit choice? (10% ng may utang ang gumamit nito pambayad sa ibang utang / 10% used loans to pay other loans)", "https://www.bsp.gov.ph/Sites/researchsite/Publications/BSP-Discussion-Papers/DP202509.pdf"),
  bsp_fis=R("BSP: 2021 Financial Inclusion Survey topline report", "https://www.bsp.gov.ph/Inclusive%20Finance/Financial%20Inclusion%20Reports%20and%20Publications/2021/2021FISToplineReport.pdf"),
  pna_mpl=R("Philippine News Agency (Mayo 2025): Pag-IBIG members may now avail of higher loans", "https://www.pna.gov.ph/articles/1249469"),
  pia_mpl=R("Philippine Information Agency (2025): Enhanced Pag-IBIG Multi-Purpose Loan simula Mayo 16 (12 buwan, 90%, 1 taong termino)", "https://pia.gov.ph/enhanced-pag-ibig-multi-purpose-loan-ipatuman-sugod-mayo-16/"),
  pi_mplform=R("Pag-IBIG Fund: Multi-Purpose Loan Application Form HQP-SLF-065 (1.4583%, 2 buwang grace period, multa)", "https://www.pagibigfund.gov.ph/documents/SLF065_MultiPurposeLoanApplicationForm.pdf"),
  pi_calform=R("Pag-IBIG Fund: Calamity Loan Application Form HQP-SLF-066 (90 araw, 3 buwang grace period)", "https://www.pagibigfund.gov.ph/documents/SLF066_CalamityLoanApplicationForm.pdf"),
  vpi_stl=R("Virtual Pag-IBIG: Apply for Short-Term Loan", "https://www.pagibigfundservices.com/virtualpagibig/STLApplication.aspx"),
  pi_regsav=R("Pag-IBIG Fund: Regular Savings (hindi bababa sa 70% ng kita bilang dibidendo / at least 70% of net income as dividends)", "https://www.pagibigfund.gov.ph/Membership_RegularSavings.html"),
  pia_2021=R("Philippine Information Agency (2021): Pag-IBIG Fund makes cash loans more affordable (halimbawa ng hulog / sample payments)", "https://mirror.pia.gov.ph/press-releases/2021/10/27/pag-ibig-fund-makes-cash-loans-more-affordable-with-longer-payment-period"),
  pia_cal=R("Philippine Information Agency (2025): Pag-IBIG La Union prepares calamity loans (5.95%, 3 taon, 3 buwang grace period, 90 araw)", "https://pia.gov.ph/news/pag-ibig-la-union-prepares-calamity-loans-ahead-of-weather-emergencies/"),
  pna_morat=R("Philippine News Agency (Nob. 2025): Pag-IBIG offers payment moratorium after recent calamities", "https://www.pna.gov.ph/articles/1263534"),
  pd851_og=R("PD No. 851, s. 1975: 13th-Month Pay Law (Official Gazette)", "https://www.officialgazette.gov.ph/1975/12/16/presidential-decree-no-851-s-1975/"),
  mo28_og=R("Memorandum Order No. 28, s. 1986: 13th month pay para sa lahat ng rank-and-file (Official Gazette)", "https://www.officialgazette.gov.ph/1986/08/13/memorandum-order-no-28-s-1986/"),
  dole_la21=R("DOLE Labor Advisory No. 21, s. 2026: Guidelines on the Payment of Thirteenth-Month Pay", "https://dole.gov.ph/news/labor-advisory-no-21-26-guidelines-on-the-payment-of-thirteenth-month-pay/"),
  dole_la21_pdf=R("DOLE Labor Advisory No. 21, s. 2026 (PDF)", "https://dole.gov.ph/php_assets/uploads/2026/11/LA-21-26-Guidelines-on-the-Payment-of-Thirteenth-Month-Pay-2.pdf"),
  pia_13=R("Philippine Information Agency (Dis. 2026): DOLE reminds private employers to release 13th month pay by Dec. 24 (compliance report hanggang Ene. 15, 2027)", "https://pia.gov.ph/news/luzon/cv/dole-reminds-private-employers-to-release-13th-month-pay-by-dec-24/"),
  bwc_hb=R("DOLE Bureau of Working Conditions: Handbook on Workers' Statutory Monetary Benefits, 2024 (ano ang hindi kasama sa basic salary / what basic salary excludes)", "https://bwc.dole.gov.ph/wp-content/uploads/2024/10/Workers-Statutory-Monetary-Benefits-Handbook-2024-Edition.pdf"),
  dole_car=R("DOLE-CAR: Give 13th-month pay before December 24 (puwedeng hatiin sa dalawang bayad / may be paid in two halves)", "https://car.dole.gov.ph/news/dole-to-private-establishments-give-13th-month-pay-before-december-24/"),
  ra10963_og=R("RA 10963, TRAIN Law (Official Gazette)", "https://www.officialgazette.gov.ph/2017/12/27/republic-act-no-10963/"),
  bir_wtc=R("BIR: Withholding Tax Calculator (₱90,000 na ceiling ng 13th month at iba pang benepisyo / ceiling on 13th month and other benefits)", "https://web-services.bir.gov.ph/tax_calculator/wt_calculator.html"),
  bir_annexe=R("BIR RR 11-2018, Annex E: Revised Withholding Tax Table, effective January 1, 2023", "https://bir-cdn.bir.gov.ph/local/pdf/Annex%20E%20RR%2011-2018.pdf"),
  bir_rr8=R("BIR RR 8-2018 digest: graduated income tax rates mula 2023 (₱250,000 walang tax / tax-free)", "https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%208-2018_copy.pdf"),
  sss_2025=R("SSS (Ene. 2025): SSS clarifies 1% contribution rate hike (15%, MSC ₱5,000 hanggang ₱35,000)", "https://www.sss.gov.ph/news-and-updates/sss-clarifies-1-contribution-rate-hike-bares-plans-for-2025/"),
  sss_pay=R("SSS: Pay Contributions (15% ng MSC, 10% employer at 5% empleyado)", "https://www.sss.gov.ph/pay-contribution/"),
  sss_ec=R("SSS (2026): SSS, DICT partnership for freelancers (₱10 na EC sa pinakamababang hulog / ₱10 EC on the lowest contribution)", "https://www.sss.gov.ph/news-and-updates/sss-dict-sign-partnership-to-expand-social-security-coverage-for-freelancers-2/"),
  pna_ec=R("Philippine News Agency (2025): Enhancing social security (₱30 na EC sa MSC na ₱15,500 / ₱30 EC at an MSC of ₱15,500)", "https://www.pna.gov.ph/opinion/pieces/1008-enhancing-social-security"),
  pna_mp2=R("Philippine News Agency (Peb. 2026): Pag-IBIG logs record P64.34-B dividends; raises savings dividend rates (MP2 7.12%)", "https://www.pna.gov.ph/articles/1270003"),
  pna_mp2_24=R("Philippine News Agency (Peb. 2025): Pag-IBIG Fund dividends hit record P55.65-B in 2024 (MP2 7.10%)", "https://www.pna.gov.ph/articles/1245076"),
  pia_mp2=R("Philippine Information Agency (2025): Pag-IBIG shares savings benefits (MP2: ₱500, 5 taon, walang tax / ₱500, 5 years, tax-free)", "https://pia.gov.ph/news/pag-ibig-shares-savings-benefits-features-to-state-employees/"),
  pna_elp=R("Philippine News Agency (Ago. 2026): SSS emergency loan program still available (hanggang Abr. 30, 2027)", "https://www.pna.gov.ph/articles/1281865"),
  bsp_1165=R("BSP Circular No. 1165, s. 2023: Ceiling on interest or finance charges for credit card receivables (36% kada taon / a year)", "https://www.bsp.gov.ph/Regulations/Issuances/2023/1165.pdf"),
  ra9474_og=R("RA 9474, Lending Company Regulation Act of 2007 (Official Gazette)", "https://www.officialgazette.gov.ph/2007/05/22/republic-act-no-9474/"),
  dti_56=R("DTI: P3 loans (ang 5-6 ay naniningil ng 20% / 5-6 charges 20%)", "https://www.dti.gov.ph/archives/news-archives/p3-loans-breaches-110k-micro-entreps-assisted-p5-1b-loans-released/"),
)
def refs(*k): return [REF[x] for x in k]
G1_TL["refs"] = G1_EN["refs"] = refs("sec_olp", "sec_advs", "sec_adv_olp", "sec_adv_imp", "sec_imsg", "sec_adv_tl", "joint_adv", "sec_mc14")
G2_TL["refs"] = G2_EN["refs"] = refs("sec_mc14", "sec_mc14_pdf", "sec_pr", "sec_mc3_off", "bsp_1133", "sec_imsg", "sss_sl", "pna_mpl")
G3_TL["refs"] = G3_EN["refs"] = refs("sec_mc18", "ra11765_og", "joint_adv", "npc_2001", "consti_og", "sec_imsg", "sec_adv_tl", "npc")
G4_TL["refs"] = G4_EN["refs"] = refs("bsp_dp", "bsp_fis", "sec_mc14", "sss_sl", "pna_mpl", "sec_imsg")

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
  refs=refs("sss_sl", "pna_sss", "sss_msc"))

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
  refs=refs("sss_sl", "pna_sss", "sss_msc"))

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
<li>Ayon sa Pag-IBIG, hindi bababa sa 70% ng taunang kita nito ang ibinabalik sa ipon ng mga miyembro bilang dibidendo.</li>
</ul>

<h2 id="halimbawa">Halimbawa</h2>
<div class="ex"><span class="lb">Halimbawa ng Pag-IBIG: ₱20,000</span><p>2 taon: ₱1,016.52 kada buwan. 3 taon: ₱734.57 kada buwan.</p></div>
<p>Ang Hiram ay nagbibigay ng mga ₱1,022.63 kada buwan para sa ₱20,000 sa loob ng 2 taon, malapit sa halimbawa ng Pag-IBIG. Ang Pag-IBIG ang may eksaktong halaga sa loan mo.</p>

<h2 id="apply">Paano mag-apply</h2>
<ol>
<li>I-download at sagutan ang <b>Multi-Purpose Loan Application Form (HQP-SLF-065)</b> mula sa pagibigfund.gov.ph. Kung employed, may bahagi rin ito para sa employer mo.</li>
<li>Ihanda ang valid ID at ang card kung saan ipapasok ang pera, gaya ng Pag-IBIG Loyalty Card Plus.</li>
<li>Pumunta sa <b>Virtual Pag-IBIG</b>, piliin ang Apply for Short-Term Loan, at i-upload ang form. Puwede ring mag-file sa branch ng Pag-IBIG.</li>
<li>Itago ang reference number para masubaybayan ang application.</li>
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
  refs=refs("pi_mplform", "pna_mpl", "pia_mpl", "pia_2021", "pi_regsav", "vpi_stl"))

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
<li>Pag-IBIG says at least 70% of its yearly net income goes back to members' savings as dividends.</li>
</ul>

<h2 id="example">Example</h2>
<div class="ex"><span class="lb">Pag-IBIG's example: ₱20,000</span><p>2 years: ₱1,016.52 a month. 3 years: ₱734.57 a month.</p></div>
<p>Hiram gives about ₱1,022.63 a month for ₱20,000 over 2 years, close to Pag-IBIG's example. Pag-IBIG has the exact figures for your loan.</p>

<h2 id="apply">How to apply</h2>
<ol>
<li>Download and fill in the <b>Multi-Purpose Loan Application Form (HQP-SLF-065)</b> from pagibigfund.gov.ph. If you are employed, it also has a part for your employer.</li>
<li>Prepare a valid ID and the card where the money will go, such as the Pag-IBIG Loyalty Card Plus.</li>
<li>Go to <b>Virtual Pag-IBIG</b>, choose Apply for Short-Term Loan, and upload the form. You can also file at a Pag-IBIG branch.</li>
<li>Keep the reference number so you can follow up on your application.</li>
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
  refs=refs("pi_mplform", "pna_mpl", "pia_mpl", "pia_2021", "pi_regsav", "vpi_stl"))

GUIDES += [(G5_TL, G5_EN), (G6_TL, G6_EN)]

# ---------------- Calamity loan guide ----------------
S7, E7 = "calamity-loan-sss-at-pag-ibig", "sss-and-pag-ibig-calamity-loan-guide"
T.update({S7: "Calamity Loan ng SSS at Pag-IBIG: sino ang puwede, magkano at paano mag-apply",
          E7: "SSS and Pag-IBIG Calamity Loans: who qualifies, how much and how to apply"})
REF.update(
  sss_cal=R("SSS: Calamity Loan Program (Circular No. 2025-006)", "https://www.sss.gov.ph/calamity-loan/"),
  pna_pi_cal=R("Philippine News Agency (2025): Pag-IBIG offers 'Crising' victims calamity loan, insurance claims", "https://www.pna.gov.ph/articles/1254947"),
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
  refs=refs("sss_cal", "pna_pi_cal", "pi_calform", "pia_cal", "pia_2021", "pna_morat", "vpi_stl"))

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
  refs=refs("sss_cal", "pna_pi_cal", "pi_calform", "pia_cal", "pia_2021", "pna_morat", "vpi_stl"))
G7_TL["body"] = G7_TL["body"].replace("{{CALCTA}}", CAL_CTA_TL)
G7_EN["body"] = G7_EN["body"].replace("{{CALCTA}}", CAL_CTA_EN)
for g in (G5_TL, G6_TL): g["related"] = g["related"] + [(f"/guides/{S7}/", T[S7])]
for g in (G5_EN, G6_EN): g["related"] = g["related"] + [(f"/guides/en/{E7}/", T[E7])]
GUIDES += [(G7_TL, G7_EN)]

# ---------------- Pay guides (Sahod) ----------------
S8, E8 = "paano-kuwentahin-ang-13th-month-pay", "how-to-compute-13th-month-pay"
S9, E9 = "kaltas-sa-sahod", "salary-deductions-and-take-home-pay"
S10, E10 = "sss-philhealth-pag-ibig-contribution", "sss-philhealth-pag-ibig-contributions-2026"
S11, E11 = "pag-ibig-mp2", "pag-ibig-mp2-savings-guide"
T.update({S8: "Paano kuwentahin ang 13th month pay (2026): formula, prorated at tax",
          E8: "How to compute 13th month pay (2026): formula, prorated pay and tax",
          S9: "Kaltas sa sahod: bakit mas maliit ang natatanggap mo kaysa sa sahod mo",
          E9: "Salary deductions: why your take-home pay is smaller than your salary",
          S10: "SSS, PhilHealth at Pag-IBIG contribution 2026: magkano ang kaltas mo",
          E10: "SSS, PhilHealth and Pag-IBIG contributions 2026: how much is deducted",
          S11: "Pag-IBIG MP2: magkano ang kikitain ng ipon mo at paano magsimula",
          E11: "Pag-IBIG MP2: how much your savings can earn and how to start"})
REF.update(
  sss_table=R("SSS: Understanding the SSS Contribution Table", "https://www.sss.gov.ph/?p=2292"),
  pia_ph=R("Philippine Information Agency (May 2026): PhilHealth sets 5% premium contribution rate for 2026", "https://pia.gov.ph/news/philhealth-sets-5-premium-contribution-rate-for-2026/"),
  dbm_pi=R("DBM Circular Letter No. 2024-2: Pag-IBIG maximum fund salary raised to ₱10,000 (Pag-IBIG Circular No. 460)", "https://www.dbm.gov.ph/wp-content/uploads/Issuances/2024/Circular-Letter/CIRCULAR-LETTER-NO-2024-2-DATED-FEBRUARY-01-2024.pdf"),
  pi_mp2faq=R("Pag-IBIG Fund: MP2 FAQ", "https://www.pagibigfund.gov.ph/FAQ_MP2.html"),
)
SAH_TL = lambda h: f'<div class="cta"><p>Kuwentahin ang sa iyo gamit ang Sahod. Libre at walang sign-up.</p><a class="btn" href="/sahod/{h}">Buksan ang Sahod ›</a></div>'
SAH_EN = lambda h: f'<div class="cta"><p>Work out yours with Sahod. Free, no sign-up.</p><a class="btn" href="/sahod/{h}">Open Sahod ›</a></div>'
SAHOD_TL = ("/sahod/", "Sahod: libreng calculator ng take-home pay, 13th month pay, contribution at MP2")
SAHOD_EN = ("/sahod/", "Sahod: free calculator for take-home pay, 13th month pay, contributions and MP2")

def _tbl(head, rows):
    return '<div class="tw" tabindex="0" role="region" aria-label="Table"><table class="t"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + '</tr></thead><tbody>' + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + '</tbody></table></div>'

TAX_ROWS_TL = [["₱20,833 pababa", "Walang tax"], ["₱20,833 hanggang ₱33,332", "15% ng sobra sa ₱20,833"], ["₱33,333 hanggang ₱66,666", "₱1,875 + 20% ng sobra sa ₱33,333"], ["₱66,667 hanggang ₱166,666", "₱8,541.80 + 25% ng sobra sa ₱66,667"], ["₱166,667 hanggang ₱666,666", "₱33,541.80 + 30% ng sobra sa ₱166,667"], ["₱666,667 pataas", "₱183,541.80 + 35% ng sobra sa ₱666,667"]]
TAX_ROWS_EN = [["₱20,833 and below", "No tax"], ["₱20,833 to ₱33,332", "15% of the excess over ₱20,833"], ["₱33,333 to ₱66,666", "₱1,875 + 20% of the excess over ₱33,333"], ["₱66,667 to ₱166,666", "₱8,541.80 + 25% of the excess over ₱66,667"], ["₱166,667 to ₱666,666", "₱33,541.80 + 30% of the excess over ₱166,667"], ["₱666,667 and above", "₱183,541.80 + 35% of the excess over ₱666,667"]]

G8_TL = dict(slug=S8, title=T[S8], small="Gabay · Sahod",
  desc="Paano kuwentahin ang 13th month pay sa 2026: sino ang may karapatan, ang formula na basic salary ÷ 12, prorated para sa bago o nag-resign, ₱90,000 na tax exemption, at deadline sa Disyembre 24.",
  intro="Hindi regalo ang 13th month pay. Karapatan ito ng bawat rank-and-file na empleyado sa pribadong kumpanya. Narito kung paano ito kuwentahin at ano ang gagawin kung hindi ka nabigyan.",
  toc=[("sino", "Sino ang may karapatan"), ("formula", "Formula"), ("halimbawa", "Halimbawa"), ("kasama", "Ano ang kasama"), ("tax", "Tax"), ("deadline", "Deadline at reklamo")],
  body=f"""
<h2 id="sino">Sino ang may karapatan</h2>
<ul>
<li>Lahat ng <b>rank-and-file na empleyado sa pribadong sektor</b>, anuman ang posisyon, designation o employment status (regular, probationary, contractual).</li>
<li>Kailangang nagtrabaho ng <b>hindi bababa sa isang buwan</b> sa loob ng taon.</li>
<li>May karapatan din sa <b>prorated</b> na 13th month pay ang nag-resign o tinanggal sa trabaho bago ang Disyembre.</li>
<li>Kasama ang mga binabayaran ng fixed wage at commission: isinasama ang commission sa kuwenta.</li>
</ul>

<h2 id="formula">Ang formula</h2>
<div class="ex"><span class="lb">13th month pay</span><p>Kabuuang basic salary na kinita sa taon ÷ 12</p></div>
<p>Ito ang pinakamababang dapat ibigay. Puwedeng mas malaki kung iyon ang patakaran o kasunduan sa kumpanya.</p>
{{{{CTA}}}}
<h2 id="halimbawa">Mga halimbawa</h2>
<div class="ex"><span class="lb">Buong taon</span><p>₱10,000 kada buwan × 12 = ₱120,000 na basic salary. ₱120,000 ÷ 12 = <b>₱10,000</b>.</p></div>
<div class="ex"><span class="lb">Prorated: nagsimula noong Hulyo</span><p>₱20,000 kada buwan × 6 na buwan = ₱120,000. ₱120,000 ÷ 12 = <b>₱10,000</b>.</p></div>
<div class="ex"><span class="lb">May absent na walang bayad</span><p>₱18,000 × 12 = ₱216,000, bawas ₱3,000 na absent na walang bayad = ₱213,000. ₱213,000 ÷ 12 = <b>₱17,750</b>.</p></div>

<h2 id="kasama">Ano ang kasama at hindi kasama</h2>
<ul>
<li><b>Kasama:</b> basic salary na talagang kinita mo sa taon, at commission kung bahagi ito ng sahod mo.</li>
<li><b>Hindi kasama:</b> overtime pay, holiday premium, night shift differential, COLA, at iba pang bonus.</li>
<li>Ibinabawas sa basic salary ang absent at late na walang bayad, kaya bumababa rin ang 13th month pay.</li>
</ul>

<h2 id="tax">May tax ba?</h2>
<p><b>Walang tax hanggang ₱90,000.</b> Pero kasama sa ₱90,000 na ito ang iba pang bonus at benepisyo gaya ng Christmas bonus at productivity incentive. Ang sobra lang sa ₱90,000 ang idinadagdag sa taxable na sahod mo.</p>
<div class="ex"><span class="lb">Halimbawa</span><p>₱40,000 na 13th month pay + ₱60,000 na Christmas bonus = ₱100,000. Walang tax ang ₱90,000; ₱10,000 ang may tax.</p></div>

<h2 id="deadline">Deadline at kung saan magrereklamo</h2>
<ul>
<li>Dapat matanggap ang 13th month pay <b>hanggang Disyembre 24, 2026</b>. Puwede itong ibigay nang mas maaga, o hatiin sa dalawang bayad.</li>
<li>Ayon sa DOLE Labor Advisory No. 21, Series of 2026, walang tinatanggap na hiling na ma-exempt o maipagpaliban ang pagbayad.</li>
<li>Kailangang mag-report ang employer sa DOLE online compliance portal hanggang Enero 15, 2027.</li>
<li>Kung hindi ka nabayaran, puwede kang magreklamo sa pinakamalapit na regional office ng DOLE.</li>
</ul>
""",
  faq=[("Paano kuwentahin ang 13th month pay?", "Kabuuang basic salary na kinita mo sa taon, hatiin sa 12."),
       ("May 13th month pay ba kung nag-resign ako?", "Oo. May karapatan ka sa prorated na 13th month pay batay sa basic salary na kinita mo bago ka umalis."),
       ("May tax ba ang 13th month pay?", "Walang tax hanggang ₱90,000, kasama ang iba pang bonus. Ang sobra lang ang may tax."),
       ("Kailan ang deadline ng 13th month pay sa 2026?", "Hanggang Disyembre 24, 2026. Walang exemption o pagpapaliban.")],
  related=[SAHOD_TL, (f"/guides/{S9}/", T[S9]), (f"/guides/{S10}/", T[S10]), (f"/guides/{S11}/", T[S11])],
  refs=refs("pd851_og", "mo28_og", "dole_la21", "dole_la21_pdf", "pia_13", "bwc_hb", "dole_car", "ra10963_og", "bir_wtc"))

G8_EN = dict(slug=E8, title=T[E8], small="Guide · Pay",
  desc="How to compute 13th month pay in 2026: who is entitled, the basic salary ÷ 12 formula, prorated pay for new or resigned employees, the ₱90,000 tax exemption, and the December 24 deadline.",
  intro="13th month pay is not a gift. It is the right of every rank-and-file employee in the private sector. Here is how to compute it and what to do if you were not paid.",
  toc=[("who", "Who is entitled"), ("formula", "Formula"), ("examples", "Examples"), ("included", "What counts"), ("tax", "Tax"), ("deadline", "Deadline and complaints")],
  body=f"""
<h2 id="who">Who is entitled</h2>
<ul>
<li>All <b>rank-and-file employees in the private sector</b>, whatever their position, designation or employment status (regular, probationary, contractual).</li>
<li>You must have worked <b>at least one month</b> during the year.</li>
<li>Employees who resigned or were let go before December also get a <b>prorated</b> 13th month pay.</li>
<li>Employees paid a fixed wage plus commission: the commission counts.</li>
</ul>

<h2 id="formula">The formula</h2>
<div class="ex"><span class="lb">13th month pay</span><p>Total basic salary earned during the year ÷ 12</p></div>
<p>This is the minimum. It can be more if that is your company's policy or agreement.</p>
{{{{CTA}}}}
<h2 id="examples">Examples</h2>
<div class="ex"><span class="lb">Full year</span><p>₱10,000 a month × 12 = ₱120,000 in basic salary. ₱120,000 ÷ 12 = <b>₱10,000</b>.</p></div>
<div class="ex"><span class="lb">Prorated: started in July</span><p>₱20,000 a month × 6 months = ₱120,000. ₱120,000 ÷ 12 = <b>₱10,000</b>.</p></div>
<div class="ex"><span class="lb">With unpaid absences</span><p>₱18,000 × 12 = ₱216,000, minus ₱3,000 in unpaid absences = ₱213,000. ₱213,000 ÷ 12 = <b>₱17,750</b>.</p></div>

<h2 id="included">What counts and what doesn't</h2>
<ul>
<li><b>Counts:</b> the basic salary you actually earned during the year, and commission if it is part of your pay.</li>
<li><b>Doesn't count:</b> overtime pay, holiday premium, night shift differential, COLA, and other bonuses.</li>
<li>Unpaid absences and lates reduce your basic salary, so they lower your 13th month pay too.</li>
</ul>

<h2 id="tax">Is it taxed?</h2>
<p><b>It is tax-free up to ₱90,000.</b> But the ₱90,000 also covers other bonuses and benefits such as a Christmas bonus or productivity incentive. Only the amount above ₱90,000 is added to your taxable pay.</p>
<div class="ex"><span class="lb">Example</span><p>₱40,000 in 13th month pay + a ₱60,000 Christmas bonus = ₱100,000. ₱90,000 is tax-free; ₱10,000 is taxed.</p></div>

<h2 id="deadline">Deadline and where to complain</h2>
<ul>
<li>13th month pay must be paid <b>by December 24, 2026</b>. It can be paid earlier, or in two parts.</li>
<li>Under DOLE Labor Advisory No. 21, Series of 2026, no request for exemption or deferment is accepted.</li>
<li>Employers must report compliance on the DOLE online compliance portal by January 15, 2027.</li>
<li>If you were not paid, you can file a complaint at the nearest DOLE regional office.</li>
</ul>
""",
  faq=[("How do I compute 13th month pay?", "Your total basic salary earned during the year, divided by 12."),
       ("Do I get 13th month pay if I resigned?", "Yes. You get a prorated 13th month pay based on the basic salary you earned before you left."),
       ("Is 13th month pay taxed?", "It is tax-free up to ₱90,000, counted together with other bonuses. Only the excess is taxed."),
       ("When is the 13th month pay deadline in 2026?", "By December 24, 2026. No exemption or deferment is allowed.")],
  related=[SAHOD_EN, (f"/guides/en/{E9}/", T[E9]), (f"/guides/en/{E10}/", T[E10]), (f"/guides/en/{E11}/", T[E11])],
  refs=refs("pd851_og", "mo28_og", "dole_la21", "dole_la21_pdf", "pia_13", "bwc_hb", "dole_car", "ra10963_og", "bir_wtc"))

G9_TL = dict(slug=S9, title=T[S9], small="Gabay · Sahod",
  desc="Bakit mas maliit ang take-home pay mo: ang kaltas sa SSS, PhilHealth, Pag-IBIG at withholding tax sa 2026, may halimbawa sa ₱20,000 at ₱35,000 na sahod, at paano i-check kung naihulog ang kaltas mo.",
  intro="₱20,000 ang sahod pero mas maliit ang dumarating? Hindi ito nawawala. Napupunta ito sa SSS, PhilHealth, Pag-IBIG at, kung lampas ka na sa limit, sa income tax. Narito kung paano ito kinukuwenta.",
  toc=[("kaltas", "Ang apat na kaltas"), ("halimbawa", "Halimbawa"), ("tax", "Withholding tax"), ("check", "I-check ang hulog")],
  body=f"""
<h2 id="kaltas">Ang apat na karaniwang kaltas</h2>
<ul>
<li><b>SSS:</b> 5% ng Monthly Salary Credit mo (₱5,000 hanggang ₱35,000). Ang bahaging lampas sa ₱20,000 ay napupunta sa MySSS Pension Booster (MPF).</li>
<li><b>PhilHealth:</b> 2.5% ng basic salary mo. Ang kabuuang premium ay 5%, hati kayo ng employer. Ang batayan ay hindi bababa sa ₱10,000 at hindi lalampas sa ₱100,000.</li>
<li><b>Pag-IBIG:</b> 2% ng sahod mo, pero hanggang ₱10,000 lang ang binibilang, kaya hanggang ₱200 lang kada buwan.</li>
<li><b>Withholding tax:</b> kinukuwenta sa taxable na sahod, pagkatapos ibawas ang tatlong nasa itaas.</li>
</ul>
<p>May sariling hulog din ang employer mo sa SSS, PhilHealth at Pag-IBIG, pero hindi ito ibinabawas sa sahod mo.</p>
{{{{CTA}}}}
<h2 id="halimbawa">Halimbawa</h2>
{_tbl(["", "₱20,000 na sahod", "₱35,000 na sahod"], [["SSS", "₱1,000.00", "₱1,750.00"], ["PhilHealth", "₱500.00", "₱875.00"], ["Pag-IBIG", "₱200.00", "₱200.00"], ["Taxable na sahod", "₱18,300.00", "₱32,175.00"], ["Withholding tax", "₱0.00", "₱1,701.30"], ["<b>Take-home pay</b>", "<b>₱18,300.00</b>", "<b>₱30,473.70</b>"]])}
<p class="note">Kada buwan, kung basic salary lang ang kita. Kung kinsenas ang sahod, hatiin sa dalawa.</p>

<h2 id="tax">Paano kinukuwenta ang withholding tax</h2>
<p>Sa ilalim ng TRAIN Law, walang income tax ang unang ₱250,000 ng taxable na kita kada taon, o ₱20,833 kada buwan. Ito ang monthly withholding table ng BIR mula 2023:</p>
{_tbl(["Taxable na sahod kada buwan", "Withholding tax"], TAX_ROWS_TL)}
<ul>
<li><b>Minimum wage earner:</b> exempt sa income tax ang sahod mo.</li>
<li>Ang 13th month pay at iba pang bonus ay walang tax hanggang ₱90,000. Basahin ang <a href="/guides/{S8}/">gabay sa 13th month pay</a>.</li>
</ul>

<h2 id="check">I-check kung naihuhulog ang kaltas mo</h2>
<ul>
<li><b>SSS:</b> mag-log in sa My.SSS o MySSS app at tingnan ang contributions.</li>
<li><b>Pag-IBIG:</b> tingnan ang savings mo sa Virtual Pag-IBIG.</li>
<li><b>PhilHealth:</b> tingnan sa PhilHealth Member Portal.</li>
<li>Kung kinaltasan ka pero hindi naihulog, kausapin muna ang HR, saka magreklamo sa ahensya. Mahalaga ito dahil ang hulog mo ang batayan ng loan at benepisyo mo, gaya ng <a href="/guides/{S5}/">SSS Salary Loan</a>.</li>
</ul>
""",
  faq=[("Magkano ang kaltas sa ₱20,000 na sahod?", "Mga ₱1,700 kada buwan: ₱1,000 sa SSS, ₱500 sa PhilHealth at ₱200 sa Pag-IBIG. Walang withholding tax, kaya mga ₱18,300 ang take-home pay."),
       ("Kailan ako magkakaroon ng withholding tax?", "Kapag lumampas sa ₱20,833 kada buwan ang taxable na sahod mo, pagkatapos ibawas ang SSS, PhilHealth at Pag-IBIG."),
       ("May tax ba ang minimum wage earner?", "Wala. Exempt sa income tax ang minimum wage earner."),
       ("Bakit iba ang kaltas sa payslip ko?", "Puwedeng dahil sa overtime, absent, allowances, o paghati ng employer ng kaltas sa dalawang kinsenas. Tantiya lang ang calculator.")],
  related=[SAHOD_TL, (f"/guides/{S10}/", T[S10]), (f"/guides/{S8}/", T[S8]), (f"/guides/{S11}/", T[S11])],
  refs=refs("sss_table", "sss_2025", "pia_ph", "dbm_pi", "ra10963_og", "bir_annexe", "bir_rr8"))

G9_EN = dict(slug=E9, title=T[E9], small="Guide · Pay",
  desc="Why your take-home pay is smaller: SSS, PhilHealth, Pag-IBIG and withholding tax deductions in 2026, with examples for ₱20,000 and ₱35,000 salaries, and how to check that your contributions are remitted.",
  intro="Your salary is ₱20,000 but less arrives? It doesn't disappear. It goes to SSS, PhilHealth, Pag-IBIG and, once you pass the limit, income tax. Here is how it is computed.",
  toc=[("deductions", "The four deductions"), ("example", "Example"), ("tax", "Withholding tax"), ("check", "Check your contributions")],
  body=f"""
<h2 id="deductions">The four usual deductions</h2>
<ul>
<li><b>SSS:</b> 5% of your Monthly Salary Credit (₱5,000 to ₱35,000). The part above ₱20,000 goes to the MySSS Pension Booster (MPF).</li>
<li><b>PhilHealth:</b> 2.5% of your basic salary. The total premium is 5%, shared with your employer. The base is at least ₱10,000 and at most ₱100,000.</li>
<li><b>Pag-IBIG:</b> 2% of your pay, but only up to ₱10,000 counts, so at most ₱200 a month.</li>
<li><b>Withholding tax:</b> computed on your taxable pay, after the three above are deducted.</li>
</ul>
<p>Your employer also pays its own share to SSS, PhilHealth and Pag-IBIG, but that is not taken from your pay.</p>
{{{{CTA}}}}
<h2 id="example">Example</h2>
{_tbl(["", "₱20,000 salary", "₱35,000 salary"], [["SSS", "₱1,000.00", "₱1,750.00"], ["PhilHealth", "₱500.00", "₱875.00"], ["Pag-IBIG", "₱200.00", "₱200.00"], ["Taxable pay", "₱18,300.00", "₱32,175.00"], ["Withholding tax", "₱0.00", "₱1,701.30"], ["<b>Take-home pay</b>", "<b>₱18,300.00</b>", "<b>₱30,473.70</b>"]])}
<p class="note">Per month, with basic salary only. If you are paid twice a month, divide by two.</p>

<h2 id="tax">How withholding tax is computed</h2>
<p>Under the TRAIN Law, the first ₱250,000 of taxable income a year, or ₱20,833 a month, is not taxed. This is the BIR monthly withholding table since 2023:</p>
{_tbl(["Taxable pay per month", "Withholding tax"], TAX_ROWS_EN)}
<ul>
<li><b>Minimum wage earners:</b> your pay is exempt from income tax.</li>
<li>13th month pay and other bonuses are tax-free up to ₱90,000. Read the <a href="/guides/en/{E8}/">13th month pay guide</a>.</li>
</ul>

<h2 id="check">Check that your deductions are remitted</h2>
<ul>
<li><b>SSS:</b> log in to My.SSS or the MySSS app and look at your contributions.</li>
<li><b>Pag-IBIG:</b> see your savings in Virtual Pag-IBIG.</li>
<li><b>PhilHealth:</b> check the PhilHealth Member Portal.</li>
<li>If money was deducted but not remitted, talk to HR first, then complain to the agency. It matters because your contributions decide your loans and benefits, such as the <a href="/guides/en/{E5}/">SSS Salary Loan</a>.</li>
</ul>
""",
  faq=[("How much is deducted from a ₱20,000 salary?", "About ₱1,700 a month: ₱1,000 for SSS, ₱500 for PhilHealth and ₱200 for Pag-IBIG. No withholding tax, so take-home pay is about ₱18,300."),
       ("When do I start having withholding tax?", "When your taxable pay goes above ₱20,833 a month, after SSS, PhilHealth and Pag-IBIG are deducted."),
       ("Do minimum wage earners pay income tax?", "No. Minimum wage earners are exempt from income tax."),
       ("Why are the deductions on my payslip different?", "It can be because of overtime, absences, allowances, or how your employer splits deductions across two paydays. The calculator is an estimate.")],
  related=[SAHOD_EN, (f"/guides/en/{E10}/", T[E10]), (f"/guides/en/{E8}/", T[E8]), (f"/guides/en/{E11}/", T[E11])],
  refs=refs("sss_table", "sss_2025", "pia_ph", "dbm_pi", "ra10963_og", "bir_annexe", "bir_rr8"))

SSS_ROWS = [["₱5,000", "₱250", "₱500 + ₱10 EC", "₱760"], ["₱10,000", "₱500", "₱1,000 + ₱10 EC", "₱1,510"], ["₱15,000", "₱750", "₱1,500 + ₱30 EC", "₱2,280"], ["₱20,000", "₱1,000", "₱2,000 + ₱30 EC", "₱3,030"], ["₱25,000", "₱1,250", "₱2,500 + ₱30 EC", "₱3,780"], ["₱35,000", "₱1,750", "₱3,500 + ₱30 EC", "₱5,280"]]
PH_ROWS = [["₱10,000 pababa", "₱250", "₱250", "₱500"], ["₱20,000", "₱500", "₱500", "₱1,000"], ["₱40,000", "₱1,000", "₱1,000", "₱2,000"], ["₱100,000 pataas", "₱2,500", "₱2,500", "₱5,000"]]
PH_ROWS_EN = [["₱10,000 and below", "₱250", "₱250", "₱500"], ["₱20,000", "₱500", "₱500", "₱1,000"], ["₱40,000", "₱1,000", "₱1,000", "₱2,000"], ["₱100,000 and above", "₱2,500", "₱2,500", "₱5,000"]]
PI_ROWS = [["₱1,500 pababa", "1%", "2%"], ["Lampas ₱1,500", "2% (hanggang ₱200)", "2% (hanggang ₱200)"]]
PI_ROWS_EN = [["₱1,500 and below", "1%", "2%"], ["Above ₱1,500", "2% (up to ₱200)", "2% (up to ₱200)"]]

G10_TL = dict(slug=S10, title=T[S10], small="Gabay · Sahod",
  desc="SSS, PhilHealth at Pag-IBIG contribution table 2026 para sa empleyado: magkano ang kaltas mo at ang hulog ng employer, ano ang MPF at EC, at paano i-check kung naihulog.",
  intro="Tatlong ahensya ang may kaltas sa sahod ng bawat empleyado. Narito ang 2026 na halaga ng bawat isa, kung magkano ang sagot ng employer, at bakit mahalagang naihuhulog ito.",
  toc=[("sss", "SSS"), ("philhealth", "PhilHealth"), ("pagibig", "Pag-IBIG"), ("bakit", "Bakit mahalaga")],
  body=f"""
<h2 id="sss">SSS</h2>
<p>Ang kabuuang hulog ay <b>15% ng Monthly Salary Credit (MSC)</b>: 5% ang sa iyo at 10% ang sa employer. Ang MSC ay mula ₱5,000 hanggang ₱35,000, at tumataas kada ₱500 ng sahod. Nagbabayad din ang employer ng Employees' Compensation (EC): ₱10 kung mas mababa sa ₱15,000 ang MSC, at ₱30 kung ₱15,000 pataas.</p>
{_tbl(["MSC", "Kaltas mo", "Employer", "Kabuuan"], SSS_ROWS)}
<p>Ang bahagi ng MSC na lampas sa ₱20,000 ay napupunta sa <b>MySSS Pension Booster</b> (Mandatory Provident Fund o MPF), isang dagdag na ipon para sa pagreretiro.</p>
{{{{CTA}}}}
<h2 id="philhealth">PhilHealth</h2>
<p>Sa 2026, nananatiling <b>5% ng buwanang basic salary</b> ang premium, hati kayo ng employer. Ang batayan ay hindi bababa sa ₱10,000 at hindi lalampas sa ₱100,000.</p>
{_tbl(["Basic salary", "Kaltas mo", "Employer", "Kabuuan"], PH_ROWS)}

<h2 id="pagibig">Pag-IBIG</h2>
<p>Ang hulog ay batay sa sahod hanggang <b>₱10,000</b> (maximum fund salary mula Pebrero 2024). Kaya pinakamataas na ang ₱200 na kaltas mo at ₱200 ng employer kada buwan.</p>
{_tbl(["Buwanang sahod", "Kaltas mo", "Employer"], PI_ROWS)}
<p>Puwede kang maghulog nang higit sa ₱200, o mag-ipon sa <a href="/guides/{S11}/">Pag-IBIG MP2</a> para sa mas mataas na dibidendo.</p>

<h2 id="bakit">Bakit mahalagang naihuhulog ito</h2>
<ul>
<li>Ang hulog mo sa SSS ang batayan ng <a href="/guides/{S5}/">SSS Salary Loan</a>, sickness, maternity at pension.</li>
<li>Ang ipon mo sa Pag-IBIG ang batayan ng <a href="/guides/{S6}/">Multi-Purpose Loan</a>, calamity loan at housing loan.</li>
<li>I-check paminsan-minsan sa My.SSS, Virtual Pag-IBIG at PhilHealth Member Portal. Kung kinaltasan ka pero walang hulog, kausapin ang HR at magreklamo sa ahensya.</li>
</ul>
""",
  faq=[("Magkano ang SSS contribution ko sa 2026?", "5% ng Monthly Salary Credit mo, mula ₱250 (MSC na ₱5,000) hanggang ₱1,750 (MSC na ₱35,000) kada buwan."),
       ("Magkano ang PhilHealth contribution sa 2026?", "2.5% ng basic salary mo, mula ₱250 hanggang ₱2,500 kada buwan. Ganoon din kalaki ang hulog ng employer."),
       ("Magkano ang Pag-IBIG contribution?", "2% ng sahod, hanggang ₱200 kada buwan. May ₱200 ding hulog ang employer."),
       ("Ano ang MPF sa SSS?", "Ang MySSS Pension Booster o Mandatory Provident Fund. Dito napupunta ang hulog sa bahagi ng MSC na lampas sa ₱20,000.")],
  related=[SAHOD_TL, (f"/guides/{S9}/", T[S9]), (f"/guides/{S5}/", T[S5]), (f"/guides/{S11}/", T[S11])],
  refs=refs("sss_table", "sss_pay", "sss_2025", "sss_ec", "pna_ec", "pia_ph", "dbm_pi"))

G10_EN = dict(slug=E10, title=T[E10], small="Guide · Pay",
  desc="SSS, PhilHealth and Pag-IBIG contribution table 2026 for employees: how much is deducted and what your employer adds, what MPF and EC are, and how to check that they are remitted.",
  intro="Three agencies take a share of every employee's pay. Here are the 2026 amounts for each, what your employer pays, and why it matters that they are remitted.",
  toc=[("sss", "SSS"), ("philhealth", "PhilHealth"), ("pagibig", "Pag-IBIG"), ("why", "Why it matters")],
  body=f"""
<h2 id="sss">SSS</h2>
<p>The total is <b>15% of your Monthly Salary Credit (MSC)</b>: 5% from you and 10% from your employer. The MSC runs from ₱5,000 to ₱35,000, in steps of ₱500 of pay. Your employer also pays Employees' Compensation (EC): ₱10 for an MSC below ₱15,000, and ₱30 for ₱15,000 and up.</p>
{_tbl(["MSC", "Your share", "Employer", "Total"], SSS_ROWS)}
<p>The part of the MSC above ₱20,000 goes to the <b>MySSS Pension Booster</b> (Mandatory Provident Fund or MPF), extra retirement savings.</p>
{{{{CTA}}}}
<h2 id="philhealth">PhilHealth</h2>
<p>In 2026 the premium stays at <b>5% of monthly basic salary</b>, shared with your employer. The base is at least ₱10,000 and at most ₱100,000.</p>
{_tbl(["Basic salary", "Your share", "Employer", "Total"], PH_ROWS_EN)}

<h2 id="pagibig">Pag-IBIG</h2>
<p>Contributions are based on pay up to <b>₱10,000</b> (the maximum fund salary since February 2024). So the most is ₱200 from you and ₱200 from your employer each month.</p>
{_tbl(["Monthly pay", "Your share", "Employer"], PI_ROWS_EN)}
<p>You can save more than ₱200, or save in <a href="/guides/en/{E11}/">Pag-IBIG MP2</a> for a higher dividend.</p>

<h2 id="why">Why it matters that they are remitted</h2>
<ul>
<li>Your SSS contributions decide your <a href="/guides/en/{E5}/">SSS Salary Loan</a>, sickness, maternity and pension.</li>
<li>Your Pag-IBIG savings decide your <a href="/guides/en/{E6}/">Multi-Purpose Loan</a>, calamity loan and housing loan.</li>
<li>Check now and then in My.SSS, Virtual Pag-IBIG and the PhilHealth Member Portal. If money was deducted but not remitted, talk to HR and complain to the agency.</li>
</ul>
""",
  faq=[("How much is my SSS contribution in 2026?", "5% of your Monthly Salary Credit, from ₱250 (MSC ₱5,000) to ₱1,750 (MSC ₱35,000) a month."),
       ("How much is the PhilHealth contribution in 2026?", "2.5% of your basic salary, from ₱250 to ₱2,500 a month. Your employer pays the same."),
       ("How much is the Pag-IBIG contribution?", "2% of pay, up to ₱200 a month. Your employer adds ₱200 too."),
       ("What is MPF in SSS?", "The MySSS Pension Booster or Mandatory Provident Fund. Contributions on the part of the MSC above ₱20,000 go there.")],
  related=[SAHOD_EN, (f"/guides/en/{E9}/", T[E9]), (f"/guides/en/{E5}/", T[E5]), (f"/guides/en/{E11}/", T[E11])],
  refs=refs("sss_table", "sss_pay", "sss_2025", "sss_ec", "pna_ec", "pia_ph", "dbm_pi"))

G11_TL = dict(slug=S11, title=T[S11], small="Gabay · Ipon",
  desc="Gabay sa Pag-IBIG MP2: 7.12% na dibidendo para sa 2025, walang tax, ₱500 na pinakamababang hulog, 5 taong termino, compounded o taunang payout, halimbawa ng kikitain, at kailan puwedeng mag-withdraw.",
  intro="Ang MP2 ay boluntaryong ipon sa Pag-IBIG na mas mataas ang dibidendo kaysa sa regular na Pag-IBIG savings, at walang tax ang kita. Maganda ito para sa ipon na hindi mo kailangang galawin sa loob ng limang taon.",
  toc=[("ano", "Ano ang MP2"), ("dibidendo", "Dibidendo"), ("halimbawa", "Halimbawa"), ("withdraw", "Pag-withdraw"), ("simula", "Paano magsimula")],
  body=f"""
<h2 id="ano">Ano ang MP2</h2>
<ul>
<li><b>Boluntaryong ipon</b> para sa aktibong miyembro ng Pag-IBIG, hiwalay sa regular na hulog mo.</li>
<li><b>₱500 ang pinakamababang hulog</b> bawat bayad. Puwedeng buwan-buwan, paminsan-minsan, o isang bagsakan.</li>
<li><b>5 taon ang termino</b>, simula sa unang hulog.</li>
<li><b>Walang tax</b> ang dibidendo.</li>
<li>Puwede mong piliin: <b>compounded</b> (idinadagdag ang dibidendo sa ipon) o <b>taunang payout</b>.</li>
</ul>

<h2 id="dibidendo">Magkano ang dibidendo</h2>
<p>Taon-taon itong idinedeklara ng Pag-IBIG batay sa kita ng Fund, kaya hindi ito garantisado. Para sa 2025, <b>7.12%</b> ang dibidendo ng MP2 (mula 7.10% noong 2024), kumpara sa 6.62% ng regular na Pag-IBIG savings. Inanunsyo ito noong Pebrero 27, 2026.</p>
{{{{CTA}}}}
<h2 id="halimbawa">Halimbawa</h2>
<div class="ex"><span class="lb">₱1,000 kada buwan sa loob ng 5 taon, 7.12%, compounded</span><p>Naipon: ₱60,000. Dibidendo: mga ₱11,842. Kabuuan: mga <b>₱71,842</b>.</p></div>
<p>Kung taunang payout ang pipiliin, mas maliit nang kaunti ang kabuuang dibidendo dahil hindi na ito kumikita ulit. Subukan ang sarili mong halaga sa <a href="/sahod/#mp2">Sahod</a>.</p>

<h2 id="withdraw">Kailan puwedeng mag-withdraw</h2>
<ul>
<li>Pagkatapos ng 5 taon, makukuha mo ang buong ipon at dibidendo.</li>
<li>Bago ang 5 taon, puwede lang sa ilang dahilan na nakalista ng Pag-IBIG, gaya ng total disability, pagkatanggal sa trabaho dahil sa kalusugan, at pagreretiro. Tingnan ang kumpletong listahan sa MP2 FAQ ng Pag-IBIG.</li>
<li>Kaya huwag ilagay sa MP2 ang emergency fund mo. Itabi ito sa lugar na madaling makuha.</li>
</ul>

<h2 id="simula">Paano magsimula</h2>
<ol>
<li>Siguraduhing aktibo ang Pag-IBIG membership mo.</li>
<li>Mag-enroll sa MP2 sa Virtual Pag-IBIG o sa branch, at itago ang MP2 account number.</li>
<li>Maghulog gamit ang MP2 account number, sa branch o sa mga tinatanggap na payment channel gaya ng GCash.</li>
<li>Itago ang bawat resibo, at i-check ang balanse sa Virtual Pag-IBIG.</li>
</ol>
""",
  faq=[("Magkano ang dibidendo ng MP2?", "7.12% para sa 2025, inanunsyo noong Pebrero 2026. Taon-taon itong nagbabago at hindi garantisado."),
       ("Magkano ang pinakamababang hulog sa MP2?", "₱500 bawat bayad. Walang kailangang buwanang halaga."),
       ("May tax ba ang kita sa MP2?", "Wala. Walang tax ang dibidendo ng MP2."),
       ("Puwede bang kunin ang MP2 bago ang 5 taon?", "Sa ilang dahilan lang na nakalista ng Pag-IBIG, gaya ng total disability, pagkatanggal sa trabaho dahil sa kalusugan, o pagreretiro.")],
  related=[SAHOD_TL, (f"/guides/{S10}/", T[S10]), (f"/guides/{S6}/", T[S6]), (f"/guides/{S8}/", T[S8])],
  refs=refs("pna_mp2", "pna_mp2_24", "pi_mp2faq", "pia_mp2"))

G11_EN = dict(slug=E11, title=T[E11], small="Guide · Savings",
  desc="A guide to Pag-IBIG MP2: 7.12% dividend for 2025, tax-free, ₱500 minimum, 5-year term, compounded or yearly payout, an example of what you can earn, and when you can withdraw.",
  intro="MP2 is voluntary Pag-IBIG savings with a higher dividend than regular Pag-IBIG savings, and the earnings are tax-free. It suits money you will not need to touch for five years.",
  toc=[("what", "What MP2 is"), ("dividend", "Dividend"), ("example", "Example"), ("withdraw", "Withdrawing"), ("start", "How to start")],
  body=f"""
<h2 id="what">What MP2 is</h2>
<ul>
<li><b>Voluntary savings</b> for active Pag-IBIG members, separate from your regular contributions.</li>
<li><b>₱500 minimum</b> per payment. Pay monthly, now and then, or as one lump sum.</li>
<li><b>5-year term</b>, counted from your first payment.</li>
<li>The dividends are <b>tax-free</b>.</li>
<li>You choose: <b>compounded</b> (dividends added to your savings) or <b>yearly payout</b>.</li>
</ul>

<h2 id="dividend">How much the dividend is</h2>
<p>Pag-IBIG declares it every year based on the Fund's earnings, so it is not guaranteed. For 2025, the MP2 dividend was <b>7.12%</b> (up from 7.10% in 2024), compared with 6.62% for regular Pag-IBIG savings. It was announced on February 27, 2026.</p>
{{{{CTA}}}}
<h2 id="example">Example</h2>
<div class="ex"><span class="lb">₱1,000 a month for 5 years, 7.12%, compounded</span><p>Saved: ₱60,000. Dividends: about ₱11,842. Total: about <b>₱71,842</b>.</p></div>
<p>With a yearly payout, total dividends are a little smaller because paid-out dividends no longer earn. Try your own amount in <a href="/sahod/#mp2">Sahod</a>.</p>

<h2 id="withdraw">When you can withdraw</h2>
<ul>
<li>After 5 years, you get your full savings and dividends.</li>
<li>Before 5 years, only for certain reasons Pag-IBIG lists, such as total disability, termination from work for health reasons, and retirement. See the full list in Pag-IBIG's MP2 FAQ.</li>
<li>So don't put your emergency fund in MP2. Keep it somewhere you can reach easily.</li>
</ul>

<h2 id="start">How to start</h2>
<ol>
<li>Make sure your Pag-IBIG membership is active.</li>
<li>Enroll in MP2 through Virtual Pag-IBIG or at a branch, and keep your MP2 account number.</li>
<li>Pay using the MP2 account number, at a branch or through accepted payment channels such as GCash.</li>
<li>Keep every receipt, and check your balance in Virtual Pag-IBIG.</li>
</ol>
""",
  faq=[("How much is the MP2 dividend?", "7.12% for 2025, announced in February 2026. It changes every year and is not guaranteed."),
       ("What is the MP2 minimum?", "₱500 per payment. There is no required monthly amount."),
       ("Are MP2 earnings taxed?", "No. MP2 dividends are tax-free."),
       ("Can I withdraw MP2 before 5 years?", "Only for certain reasons Pag-IBIG lists, such as total disability, termination from work for health reasons, or retirement.")],
  related=[SAHOD_EN, (f"/guides/en/{E10}/", T[E10]), (f"/guides/en/{E6}/", T[E6]), (f"/guides/en/{E8}/", T[E8])],
  refs=refs("pna_mp2", "pna_mp2_24", "pi_mp2faq", "pia_mp2"))

for g, h in ((G8_TL, "#13th-month"), (G9_TL, ""), (G10_TL, "#kontribusyon"), (G11_TL, "#mp2")): g["body"] = g["body"].replace("{{CTA}}", SAH_TL(h))
for g, h in ((G8_EN, "#13th-month"), (G9_EN, ""), (G10_EN, "#contributions"), (G11_EN, "#mp2")): g["body"] = g["body"].replace("{{CTA}}", SAH_EN(h))
GUIDES += [(G8_TL, G8_EN), (G9_TL, G9_EN), (G10_TL, G10_EN), (G11_TL, G11_EN)]
# ---------------- Cheapest loan guide (pairs with Hiram's Ihambing tab) ----------------
S8, E8 = "saan-pinakamura-mangutang", "cheapest-way-to-borrow-money-philippines"
T.update({S8: "Saan pinakamura mangutang? SSS, Pag-IBIG, coop, credit card o online loan",
          E8: "Where is it cheapest to borrow? SSS, Pag-IBIG, coops, credit cards or online loans"})
REF.update(
  sss_elp=R("SSS: Emergency Loan Program (Circular No. 2026-003)", "https://www.sss.gov.ph/sss-emergency-loan-program/"),
  sss_loanlite=R("SSS: SSS LoanLite (Micro Loan Program), ₱1,000 hanggang ₱20,000, 15 hanggang 90 araw", "https://www.sss.gov.ph/sss-loanlite/"),
  gsis_go=R("Department of Finance (2026): GSIS Ginhawa Go microloan para sa empleyado ng gobyerno", "https://www.dof.gov.ph/gsis-ginhawa-go-to-provide-fast-affordable-credit-forgovernment-employees/"),
  cda=R("Cooperative Development Authority: Basic information on cooperatives", "https://cda.gov.ph/wp-content/uploads/2021/01/Brochure-Basic-information-on-cooperatives-2023.pdf"),
)
CMP_CTA_TL = '<div class="cta"><p>Ilagay ang halagang kailangan mo at ang alam mo sa SSS, Pag-IBIG o isang alok. Ihahanay ng Hiram kung alin ang pinakamura para sa iyo. Libre at walang sign-up.</p><a class="btn" href="/hiram/#compare">Ihambing sa Hiram ›</a></div>'
CMP_CTA_EN = '<div class="cta"><p>Enter the amount you need and what you know about your SSS, Pag-IBIG or an offer. Hiram ranks which is cheapest for you. Free, no sign-up.</p><a class="btn" href="/hiram/#compare">Compare in Hiram ›</a></div>'

G8_TL = dict(slug=S8, date="2026-12-21", title=T[S8], small="Gabay · Utang at loan",
  desc="Paghahambing ng tunay na interes ng SSS Salary at Calamity Loan, Pag-IBIG MPL at Calamity Loan, coop, credit card, online lending app at 5-6, at paano piliin ang pinakamura para sa iyo.",
  intro="Kapag kailangan ng pera, ang unang alok ay hindi laging ang pinakamura. Ang pagkakaiba ng SSS loan at ng 5-6 ay puwedeng libo-libong piso. Ito ang pagkakasunod mula pinakamura hanggang pinakamahal, at paano mo malalaman kung alin ang bagay sa iyo.",
  toc=[("hanay", "Mula pinakamura hanggang pinakamahal"), ("gobyerno", "Loan sa SSS at Pag-IBIG"), ("coop", "Coop, bangko at credit card"), ("app", "Online lending app at 5-6"), ("pili", "Paano pumili")],
  body=f"""
<h2 id="hanay">Mula pinakamura hanggang pinakamahal</h2>
<p>Para patas ang paghahambing, tingnan ang <b>tunay na interes kada buwan</b>: ang interes at lahat ng fee, kumpara sa perang talagang natanggap mo. Ito ang tantiyang tunay na interes ng bawat isa:</p>
<table class="t"><thead><tr><th>Saan</th><th>Tunay na interes kada buwan (tantiya)</th><th>Interes sa bawat ₱10,000 kada buwan</th></tr></thead><tbody>
<tr><td>Pag-IBIG Calamity Loan</td><td>mga 0.5%</td><td>mga ₱50</td></tr>
<tr><td>SSS Calamity o Emergency Loan</td><td>mga 0.6% hanggang 0.7%</td><td>mga ₱60 hanggang ₱70</td></tr>
<tr><td>SSS LoanLite (15 hanggang 90 araw)</td><td>mga 0.67%</td><td>mga ₱67</td></tr>
<tr><td>SSS Salary Loan</td><td>mga 0.75%</td><td>mga ₱75</td></tr>
<tr><td>Pag-IBIG Multi-Purpose Loan</td><td>mga 1.5%</td><td>mga ₱150</td></tr>
<tr><td>Coop</td><td>depende sa coop</td><td>tanungin ang coop</td></tr>
<tr><td>Credit card (utang na hindi nabayaran nang buo)</td><td>hanggang 3%</td><td>hanggang ₱300</td></tr>
<tr><td>Legit na online lending app (₱10,000 pababa, hanggang 4 na buwan)</td><td>hanggang 12%</td><td>hanggang ₱1,200</td></tr>
<tr><td>5-6</td><td>mga 20%</td><td>mga ₱2,000</td></tr></tbody></table>
<p>Kinuwenta ang mga tantiya sa Hiram gamit ang kasalukuyang rate ng bawat loan, kasama ang fee at advance na interes. Ang limit sa credit card at online lending app ay ang pinakamataas na puwedeng singilin; puwedeng mas mababa ang aktwal.</p>
{{{{CMPCTA}}}}
<h2 id="gobyerno">Loan sa SSS at Pag-IBIG: halos laging pinakamura</h2>
<ul>
<li><b><a href="/guides/{S7}/">Calamity Loan</a>:</b> kung idineklarang may state of calamity sa lugar mo, ito ang pinakamura. 7% kada taon sa SSS at 5.95% kada taon sa Pag-IBIG.</li>
<li><b>SSS Emergency Loan Program:</b> kapag may state of national calamity o emergency. 7% kada taon, may 6 na buwang palugit bago ang unang hulog, at puwede na kahit 18 na hulog lang. Tingnan sa SSS kung bukas pa ito.</li>
<li><b><a href="/guides/{S5}/">SSS Salary Loan</a>:</b> 8% kada taon, babayaran sa 24 na buwan. Kailangan ng 36 na posted na hulog. Hanggang ₱20,000 ang one-month loan at ₱40,000 ang two-month loan.</li>
<li><b><a href="/guides/sss-loanlite-emergency-at-pension-loan/#loanlite">SSS LoanLite</a>:</b> ₱1,000 hanggang ₱20,000 sa app ng partner bank (RCBC DiskarTech, UnionDigital), 8% kada taon, bayaran sa 15 hanggang 90 araw. Kailangan ng 12 posted na hulog.</li>
<li><b><a href="/guides/mga-loan-ng-gsis-2026/">GSIS</a> (empleyado ng gobyerno):</b> Ginhawa Go, ₱1,000 hanggang ₱50,000 sa 6% kada taon, sa GSIS Touch.</li>
<li><b><a href="/guides/{S6}/">Pag-IBIG Multi-Purpose Loan</a>:</b> mga 17.5% kada taon. Mas mahal kaysa SSS pero puwedeng mas malaki: hanggang 90% ng ipon mo sa Pag-IBIG. Kailangan ng 12 buwanang hulog.</li>
</ul>
<p>Libre ang pag-apply online sa My.SSS at Virtual Pag-IBIG. Kung kulang ang isa, puwedeng pagsamahin ang SSS at Pag-IBIG. Para sa pang-negosyo, pang-magsasaka at LGU na loan, tingnan ang <a href="/guides/lahat-ng-pautang-ng-gobyerno-2026/">listahan ng lahat ng pautang ng gobyerno</a>.</p>

<h2 id="coop">Coop, bangko at credit card</h2>
<ul>
<li><b>Coop:</b> para lang sa miyembro, at bawat coop ang nagtatakda ng sariling rate. Itanong kung diminishing balance o flat ang interes, at ilang porsyento ang fee. Siguraduhing rehistrado ito sa Cooperative Development Authority (CDA).</li>
<li><b>Bangko o digital bank:</b> kadalasang kailangan ng payslip o credit history. Ilagay ang alok sa Hiram para makita ang tunay na interes.</li>
<li><b>Credit card:</b> hanggang 3% kada buwan ang interes sa hindi nabayarang balanse (36% kada taon), ayon sa limit ng BSP.</li>
</ul>

<h2 id="app">Online lending app at 5-6: pinakamahal</h2>
<ul>
<li><b>Online lending app:</b> para sa loan na ₱10,000 pababa at hanggang 4 na buwan, hanggang 6% kada buwan ang interes at 12% kada buwan kasama ang fees (SEC MC 14, s. 2025). Kahit pasok sa limit, mahal pa rin ito. Basahin ang <a href="/guides/{S2}/">gabay sa tunay na interes</a> at <a href="/guides/{S1}/">paano malaman kung legit ang app</a>.</li>
<li><b>5-6:</b> ₱6 ang babayaran sa bawat ₱5, o mga 20% sa loob ng isang buwan o mas maikli pa. Bawal magpautang bilang negosyo nang walang lisensya mula sa SEC (RA 9474).</li>
</ul>
<div class="warn"><p>Kung may utang ka na sa app na hindi mo mabayaran, huwag umutang sa ibang app para ipambayad dito. Basahin ang <a href="/guides/{S4}/">plano para makaalis sa utang</a>.</p></div>

<h2 id="pili">Paano pumili</h2>
<ol>
<li><b>Alamin kung magkano talaga ang kailangan.</b> Mas maliit na utang, mas maliit na interes.</li>
<li><b>Tingnan muna ang SSS at Pag-IBIG.</b> Nasa My.SSS ang salary credit at bilang ng hulog mo; nasa Virtual Pag-IBIG ang ipon mo.</li>
<li><b>Ihambing sa tunay na interes, hindi sa "mababang hulog".</b> Mas mahabang hulugan, mas malaki ang kabuuang interes kahit mababa ang rate.</li>
<li><b>Kaya mo ba ang hulog?</b> Ilagay ito sa budget bago umutang. Ang late na bayad ay may multa.</li>
<li><b>Kung kailangan ng pera agad,</b> tandaan na ilang araw bago ma-release ang SSS at Pag-IBIG loan. Mag-apply nang maaga.</li>
</ol>
""",
  faq=[("Alin ang pinakamurang loan sa Pilipinas?", "Para sa karaniwang miyembro, ang Calamity Loan ng Pag-IBIG (5.95% kada taon) at SSS (7% kada taon) kapag may state of calamity. Kung wala, ang SSS Salary Loan (8% kada taon) ang kadalasang pinakamura, sunod ang Pag-IBIG Multi-Purpose Loan."),
       ("Mas mura ba ang SSS kaysa Pag-IBIG?", "Oo, sa salary loan: 8% kada taon ang SSS at mga 17.5% kada taon ang Pag-IBIG MPL. Pero mas malaki minsan ang mahihiram sa Pag-IBIG dahil hanggang 90% ng ipon mo ito."),
       ("Magkano ang pinakamataas na interes ng online lending app?", "Para sa unsecured na loan na ₱10,000 pababa at hanggang 4 na buwan: 6% kada buwan na interes at 12% kada buwan kasama ang fees, mula Abril 1, 2026."),
       ("Legal ba ang 5-6?", "Bawal ang magpautang bilang negosyo nang walang lisensya mula sa SEC sa ilalim ng RA 9474. Mga 20% kada buwan ang singil ng 5-6, kaya isa ito sa pinakamahal na utang.")],
  related=[("/hiram/#compare", "Hiram: ihambing kung saan pinakamura mangutang"), (f"/guides/{S5}/", T[S5]), (f"/guides/{S6}/", T[S6]), (f"/guides/{S7}/", T[S7]), (f"/guides/{S2}/", T[S2])],
  refs=refs("sss_sl", "sss_loanlite", "gsis_go", "sss_cal", "sss_elp", "pna_elp", "pna_mpl", "pna_pi_cal", "sec_mc14", "bsp_1165", "cda", "ra9474_og", "dti_56"))

G8_EN = dict(slug=E8, date="2026-12-21", title=T[E8], small="Guide · Loans and debt",
  desc="A comparison of the true interest of the SSS Salary and Calamity Loans, Pag-IBIG MPL and Calamity Loan, coops, credit cards, online lending apps and 5-6, and how to pick the cheapest for you.",
  intro="When you need money, the first offer is not always the cheapest. The gap between an SSS loan and 5-6 can be thousands of pesos. Here they are from cheapest to most expensive, and how to tell which one fits you.",
  toc=[("ranking", "From cheapest to most expensive"), ("government", "SSS and Pag-IBIG loans"), ("coop", "Coops, banks and credit cards"), ("app", "Online lending apps and 5-6"), ("choose", "How to choose")],
  body=f"""
<h2 id="ranking">From cheapest to most expensive</h2>
<p>To compare fairly, look at the <b>true monthly interest rate</b>: interest plus every fee, compared with the cash you actually received. Here is the estimated true rate of each:</p>
<table class="t"><thead><tr><th>Where</th><th>True interest per month (estimate)</th><th>Interest per ₱10,000 per month</th></tr></thead><tbody>
<tr><td>Pag-IBIG Calamity Loan</td><td>about 0.5%</td><td>about ₱50</td></tr>
<tr><td>SSS Calamity or Emergency Loan</td><td>about 0.6% to 0.7%</td><td>about ₱60 to ₱70</td></tr>
<tr><td>SSS LoanLite (15 to 90 days)</td><td>about 0.67%</td><td>about ₱67</td></tr>
<tr><td>SSS Salary Loan</td><td>about 0.75%</td><td>about ₱75</td></tr>
<tr><td>Pag-IBIG Multi-Purpose Loan</td><td>about 1.5%</td><td>about ₱150</td></tr>
<tr><td>Cooperative</td><td>depends on the coop</td><td>ask the coop</td></tr>
<tr><td>Credit card (balance not paid in full)</td><td>up to 3%</td><td>up to ₱300</td></tr>
<tr><td>Legit online lending app (₱10,000 or less, up to 4 months)</td><td>up to 12%</td><td>up to ₱1,200</td></tr>
<tr><td>5-6</td><td>about 20%</td><td>about ₱2,000</td></tr></tbody></table>
<p>The estimates were worked out in Hiram from each loan's current rate, including fees and advance interest. The credit card and online lending app figures are the legal maximums; the actual rate may be lower.</p>
{{{{CMPCTA}}}}
<h2 id="government">SSS and Pag-IBIG loans: almost always the cheapest</h2>
<ul>
<li><b><a href="/guides/en/{E7}/">Calamity Loans</a>:</b> if a state of calamity has been declared in your area, these are the cheapest. 7% a year at SSS and 5.95% a year at Pag-IBIG.</li>
<li><b>SSS Emergency Loan Program:</b> during a declared state of national calamity or emergency. 7% a year, a 6-month break before the first payment, and open with as few as 18 contributions. Check with SSS whether it is still open.</li>
<li><b><a href="/guides/en/{E5}/">SSS Salary Loan</a>:</b> 8% a year, paid over 24 months. Needs 36 posted contributions. A one-month loan is up to ₱20,000 and a two-month loan up to ₱40,000.</li>
<li><b><a href="/guides/en/sss-loanlite-emergency-and-pension-loans/#loanlite">SSS LoanLite</a>:</b> ₱1,000 to ₱20,000 in a partner bank app (RCBC DiskarTech, UnionDigital), 8% a year, repaid in 15 to 90 days. Needs 12 posted contributions.</li>
<li><b><a href="/guides/en/gsis-loans-2026-guide/">GSIS</a> (government employees):</b> Ginhawa Go, ₱1,000 to ₱50,000 at 6% a year, in GSIS Touch.</li>
<li><b><a href="/guides/en/{E6}/">Pag-IBIG Multi-Purpose Loan</a>:</b> about 17.5% a year. Dearer than SSS but it can be bigger: up to 90% of your Pag-IBIG savings. Needs 12 monthly savings.</li>
</ul>
<p>Applying online through My.SSS and Virtual Pag-IBIG is free. If one is not enough, you can combine SSS and Pag-IBIG. For business, farm and LGU loans, see the <a href="/guides/en/government-loans-philippines-2026/">list of every government loan</a>.</p>

<h2 id="coop">Coops, banks and credit cards</h2>
<ul>
<li><b>Cooperative:</b> for members only, and each coop sets its own rate. Ask whether interest is on the diminishing balance or flat, and what the fees are. Make sure it is registered with the Cooperative Development Authority (CDA).</li>
<li><b>Bank or digital bank:</b> usually needs a payslip or credit history. Put the offer into Hiram to see its true rate.</li>
<li><b>Credit card:</b> interest on an unpaid balance is capped at 3% a month (36% a year) by the BSP.</li>
</ul>

<h2 id="app">Online lending apps and 5-6: the most expensive</h2>
<ul>
<li><b>Online lending apps:</b> for loans of ₱10,000 or less up to 4 months, interest is capped at 6% a month and 12% a month with fees (SEC MC 14, s. 2025). Even within the limit, it is expensive. Read the <a href="/guides/en/{E2}/">guide to the true cost</a> and <a href="/guides/en/{E1}/">how to check if an app is legit</a>.</li>
<li><b>5-6:</b> you pay back ₱6 for every ₱5, about 20% over a month or less. Lending as a business without an SEC license is illegal (RA 9474).</li>
</ul>
<div class="warn"><p>If you already owe an app and cannot pay, do not borrow from another app to pay it. Read the <a href="/guides/en/{E4}/">plan to get out of debt</a>.</p></div>

<h2 id="choose">How to choose</h2>
<ol>
<li><b>Work out how much you really need.</b> A smaller loan means less interest.</li>
<li><b>Check SSS and Pag-IBIG first.</b> My.SSS shows your salary credit and contributions; Virtual Pag-IBIG shows your savings.</li>
<li><b>Compare the true rate, not the "low monthly payment".</b> A longer loan adds up to more interest even at a low rate.</li>
<li><b>Can you afford the payment?</b> Fit it into your budget before you borrow. Late payments carry penalties.</li>
<li><b>If you need the money fast,</b> remember SSS and Pag-IBIG loans take some days to release. Apply early.</li>
</ol>
""",
  faq=[("What is the cheapest loan in the Philippines?", "For most members, the Pag-IBIG (5.95% a year) and SSS (7% a year) Calamity Loans when a state of calamity is declared. Otherwise the SSS Salary Loan (8% a year) is usually the cheapest, then the Pag-IBIG Multi-Purpose Loan."),
       ("Is SSS cheaper than Pag-IBIG?", "Yes, for salary loans: SSS charges 8% a year and the Pag-IBIG MPL about 17.5% a year. But Pag-IBIG can lend more, up to 90% of your savings."),
       ("What is the most an online lending app may charge?", "For unsecured loans of ₱10,000 or less up to 4 months: 6% a month interest and 12% a month with fees, from April 1, 2026."),
       ("Is 5-6 legal?", "Lending as a business without an SEC license is illegal under RA 9474. 5-6 charges about 20% a month, making it one of the most expensive kinds of debt.")],
  related=[("/hiram/#compare", "Hiram: compare where it is cheapest to borrow"), (f"/guides/en/{E5}/", T[E5]), (f"/guides/en/{E6}/", T[E6]), (f"/guides/en/{E7}/", T[E7]), (f"/guides/en/{E2}/", T[E2])],
  refs=G8_TL["refs"])
G8_TL["body"] = G8_TL["body"].replace("{{CMPCTA}}", CMP_CTA_TL)
G8_EN["body"] = G8_EN["body"].replace("{{CMPCTA}}", CMP_CTA_EN)
for g in (G2_TL, G4_TL, G5_TL, G6_TL, G7_TL): g["related"] = g["related"] + [(f"/guides/{S8}/", T[S8])]
for g in (G2_EN, G4_EN, G5_EN, G6_EN, G7_EN): g["related"] = g["related"] + [(f"/guides/en/{E8}/", T[E8])]
GUIDES += [(G8_TL, G8_EN)]

# ---------------- SSS benefits guides (official sources only) ----------------
S12, E12 = "sss-maternity-benefit", "sss-maternity-benefit-guide"
S13, E13 = "sss-retirement-pension", "sss-retirement-pension-guide"
T.update({S12: "SSS Maternity Benefit: magkano, sino ang puwede at paano mag-file",
          E12: "SSS Maternity Benefit: how much, who qualifies and how to file",
          S13: "SSS Retirement Pension: kailan, magkano at paano mag-apply",
          E13: "SSS Retirement Pension: when, how much and how to apply"})
REF.update(
  sss_mat=R("SSS: Maternity Benefit", "https://www.sss.gov.ph/maternity-benefit/"),
  ra11210_sc=R("RA 11210, 105-Day Expanded Maternity Leave Law (Supreme Court E-Library)", "https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/86567"),
  pcw_eml=R("Philippine Commission on Women: Availment of the 105-Day Expanded Maternity Leave (FAQs)", "https://pcw.gov.ph/?p=22873"),
  pcw_stmt=R("Philippine Commission on Women: Statement on the signing of the 105-Day Expanded Maternity Leave Law", "https://pcw.gov.ph/?p=1463"),
  sss_ret=R("SSS: Retirement Benefit", "https://www.sss.gov.ph/retirement-benefit/"),
  sss_prp=R("SSS: Pension Reform Program of 2025", "https://www.sss.gov.ph/?p=193071"),
  sss_early=R("SSS (Abr. 2026): Expanded relief programs, early implementation of the 2026 pension increase", "https://www.sss.gov.ph/news-and-updates/sss-responds-to-economic-challenges-with-expanded-relief-programs-%E2%82%B160b-in-support-for-members-and-pensioners/"),
  dof_june=R("Department of Finance (2026): SSS begins early June rollout of 2026 pension hike", "https://www.dof.gov.ph/sss-begins-early-june-rollout-of-2026-pension-hike-citing-need-for-early-relief-for-pensioners/"),
)

G12_TL = dict(slug=S12, title=T[S12], small="Gabay · SSS",
  desc="Gabay sa SSS Maternity Benefit: 105 araw (120 para sa solo parent, 60 sa miscarriage), sino ang kwalipikado, paano kuwentahin ang benepisyo hanggang ₱70,000, at paano mag-file sa My.SSS.",
  intro="May bayad na maternity leave ang bawat babaeng miyembro ng SSS na nakapaghulog nang sapat, empleyado man, self-employed, voluntary o OFW. Narito kung magkano ito at paano makuha.",
  toc=[("ilang-araw", "Ilang araw"), ("kwalipikado", "Sino ang kwalipikado"), ("magkano", "Magkano"), ("employer", "Papel ng employer"), ("file", "Paano mag-file"), ("ama", "7 araw para sa ama")],
  body=f"""
<h2 id="ilang-araw">Ilang araw ang maternity leave</h2>
{_tbl(["Sitwasyon", "Araw na may bayad"], [["Panganganak (normal o caesarean)", "105 araw"], ["Panganganak, at solo parent ka", "120 araw (105 + 15)"], ["Miscarriage o emergency termination of pregnancy, kasama ang stillbirth", "60 araw"]])}
<p>Ayon sa batas, puwede ring humingi ang empleyado ng dagdag na 30 araw na <b>walang bayad</b> pagkatapos ng 105 araw.</p>

<h2 id="kwalipikado">Sino ang kwalipikado</h2>
<ul>
<li>Babaeng miyembro ng SSS na may <b>hindi bababa sa 3 buwanang hulog</b> sa loob ng 12 buwan bago ang <b>semester of contingency</b>. Ang hulog lang na nabayaran bago ang semester na iyon ang binibilang.</li>
<li>Ang semester of contingency ay ang dalawang magkasunod na quarter na nagtatapos sa quarter ng panganganak o miscarriage.</li>
<li><b>Abisuhan ang SSS tungkol sa pagbubuntis.</b> Kung employed, sabihin sa employer at sila ang mag-aabiso sa SSS. Kung self-employed, voluntary, non-working spouse o OFW, ikaw mismo ang mag-aabiso sa SSS.</li>
</ul>

<h2 id="magkano">Magkano ang matatanggap</h2>
<ol>
<li>Huwag isama ang semester of contingency.</li>
<li>Bilangin ang 12 buwan bago ang semester na iyon.</li>
<li>Pagsamahin ang <b>6 na pinakamataas</b> na monthly salary credit (MSC) sa 12 buwang iyon.</li>
<li>Hatiin sa 180. Iyan ang <b>daily allowance</b> mo.</li>
<li>I-multiply sa bilang ng araw (105, 120 o 60).</li>
</ol>
<p>Hanggang ₱20,000 na MSC lang ang binibilang para sa benepisyo.</p>
{_tbl(["6 na pinakamataas na MSC", "Daily allowance", "105 araw", "120 araw", "60 araw"], [["₱10,000 bawat buwan", "₱333.33", "₱35,000", "₱40,000", "₱20,000"], ["₱20,000 bawat buwan (pinakamataas)", "₱666.67", "₱70,000", "₱80,000", "₱40,000"]])}
<p class="note">Halimbawang kuwenta batay sa paraan ng SSS. Nasa My.SSS ang eksaktong halaga para sa iyo.</p>

<h2 id="employer">Papel ng employer</h2>
<ul>
<li>Kung employed ka, <b>ibibigay muna ng employer ang buong benepisyo</b> sa loob ng 30 araw mula sa pag-file ng leave, at ire-reimburse ito ng SSS sa employer.</li>
<li>Babayaran din ng employer ang <b>salary differential</b>: ang diperensya ng benepisyo ng SSS at ng karaniwang sahod mo, para buo ang matanggap mo.</li>
<li>May ilang employer na exempt sa salary differential, gaya ng distressed establishment, retail o service establishment na may 10 o mas kaunting manggagawa, at micro-business na may assets na ₱3 milyon pababa. Kailangan nilang mag-apply ng exemption sa DOLE.</li>
<li>Kung self-employed, voluntary, non-working spouse o OFW ka, ang benepisyo ng SSS lang ang matatanggap mo. Kung wala kang trabaho o natanggal ka, direktang sa iyo magbabayad ang SSS.</li>
</ul>
{{{{CTA}}}}
<h2 id="file">Paano mag-file</h2>
<ul>
<li>Online sa <b>My.SSS</b>. Ang miyembro ang nagpa-file ng Maternity Benefit Application; ang employer ang nagpa-file ng Maternity Benefit Reimbursement Application.</li>
<li>Kailangan ng account na naka-enroll sa SSS para sa pagpasok ng pera (Disbursement Account Enrollment Module o DAEM).</li>
</ul>

<h2 id="ama">7 araw para sa ama</h2>
<p>Puwede mong ibigay ang hanggang <b>7 araw</b> ng maternity leave mo sa ama ng bata, kasal man kayo o hindi, o sa isang kwalipikadong alternate caregiver. Mababawasan ang araw mo ng ilang araw na ibinigay mo. Hindi ito puwede sa miscarriage o emergency termination of pregnancy. Hiwalay ito sa sariling 7 araw na paternity leave ng ama.</p>
""",
  faq=[("Ilang hulog sa SSS ang kailangan para sa maternity benefit?", "Hindi bababa sa 3 buwanang hulog sa loob ng 12 buwan bago ang semester of contingency."),
       ("Magkano ang pinakamalaking SSS maternity benefit?", "Sa pinakamataas na ₱20,000 na MSC, mga ₱70,000 para sa 105 araw, ₱80,000 para sa 120 araw, at ₱40,000 para sa 60 araw."),
       ("May maternity benefit ba ang voluntary o self-employed na miyembro?", "Oo, kung kwalipikado. Ang benepisyo ng SSS ang matatanggap nila, walang salary differential."),
       ("Saan nagpa-file ng maternity benefit?", "Online sa My.SSS. Kailangan ng naka-enroll na disbursement account.")],
  related=[("/sahod/#kontribusyon", "Sahod: SSS, PhilHealth at Pag-IBIG contribution calculator"), (f"/guides/{S10}/", T[S10]), (f"/guides/{S13}/", T[S13]), (f"/guides/{S5}/", T[S5])],
  refs=refs("sss_mat", "ra11210_sc", "pcw_eml", "pcw_stmt"))

G12_EN = dict(slug=E12, title=T[E12], small="Guide · SSS",
  desc="A guide to the SSS Maternity Benefit: 105 days (120 for solo parents, 60 for miscarriage), who qualifies, how the benefit of up to ₱70,000 is computed, and how to file on My.SSS.",
  intro="Every female SSS member with enough contributions gets paid maternity leave, whether employed, self-employed, voluntary or OFW. Here is how much it is and how to get it.",
  toc=[("days", "How many days"), ("eligible", "Who qualifies"), ("amount", "How much"), ("employer", "Your employer's part"), ("file", "How to file"), ("father", "7 days for the father")],
  body=f"""
<h2 id="days">How many days</h2>
{_tbl(["Situation", "Paid days"], [["Childbirth (normal or caesarean)", "105 days"], ["Childbirth, and you are a solo parent", "120 days (105 + 15)"], ["Miscarriage or emergency termination of pregnancy, including stillbirth", "60 days"]])}
<p>Under the law, an employee may also ask for an extra 30 days <b>without pay</b> after the 105 days.</p>

<h2 id="eligible">Who qualifies</h2>
<ul>
<li>A female SSS member with <b>at least 3 monthly contributions</b> in the 12 months before the <b>semester of contingency</b>. Only contributions paid before that semester count.</li>
<li>The semester of contingency is the two consecutive quarters ending in the quarter of the childbirth or miscarriage.</li>
<li><b>Notify SSS of the pregnancy.</b> If employed, tell your employer, who notifies SSS. If self-employed, voluntary, a non-working spouse or an OFW, notify SSS yourself.</li>
</ul>

<h2 id="amount">How much you receive</h2>
<ol>
<li>Leave out the semester of contingency.</li>
<li>Count the 12 months before that semester.</li>
<li>Add up the <b>6 highest</b> monthly salary credits (MSC) in those 12 months.</li>
<li>Divide by 180. That is your <b>daily allowance</b>.</li>
<li>Multiply by the number of days (105, 120 or 60).</li>
</ol>
<p>Only MSC up to ₱20,000 counts for the benefit.</p>
{_tbl(["6 highest MSC", "Daily allowance", "105 days", "120 days", "60 days"], [["₱10,000 each month", "₱333.33", "₱35,000", "₱40,000", "₱20,000"], ["₱20,000 each month (highest)", "₱666.67", "₱70,000", "₱80,000", "₱40,000"]])}
<p class="note">Sample computations using SSS's method. My.SSS shows your exact amount.</p>

<h2 id="employer">Your employer's part</h2>
<ul>
<li>If you are employed, <b>your employer advances the full benefit</b> within 30 days of your leave application, and SSS reimburses the employer.</li>
<li>Your employer also pays a <b>salary differential</b>: the difference between the SSS benefit and your regular pay, so you receive full pay.</li>
<li>Some employers are exempt from the salary differential, such as distressed establishments, retail or service establishments with 10 or fewer workers, and micro-businesses with assets of ₱3 million or less. They must apply for exemption with DOLE.</li>
<li>If you are self-employed, voluntary, a non-working spouse or an OFW, you receive the SSS benefit only. If you are unemployed or were separated, SSS pays you directly.</li>
</ul>
{{{{CTA}}}}
<h2 id="file">How to file</h2>
<ul>
<li>Online on <b>My.SSS</b>. The member files the Maternity Benefit Application; the employer files the Maternity Benefit Reimbursement Application.</li>
<li>You need an account enrolled with SSS to receive the money (Disbursement Account Enrollment Module or DAEM).</li>
</ul>

<h2 id="father">7 days for the father</h2>
<p>You may give up to <b>7 days</b> of your maternity leave to the child's father, married or not, or to a qualified alternate caregiver. Your days go down by the number you give. This is not available for miscarriage or emergency termination of pregnancy. It is separate from the father's own 7-day paternity leave.</p>
""",
  faq=[("How many SSS contributions do I need for the maternity benefit?", "At least 3 monthly contributions in the 12 months before the semester of contingency."),
       ("What is the largest SSS maternity benefit?", "At the highest MSC of ₱20,000, about ₱70,000 for 105 days, ₱80,000 for 120 days, and ₱40,000 for 60 days."),
       ("Do voluntary or self-employed members get a maternity benefit?", "Yes, if they qualify. They receive the SSS benefit, without a salary differential."),
       ("Where do I file for the maternity benefit?", "Online on My.SSS. You need an enrolled disbursement account.")],
  related=[("/sahod/#contributions", "Sahod: SSS, PhilHealth and Pag-IBIG contribution calculator"), (f"/guides/en/{E10}/", T[E10]), (f"/guides/en/{E13}/", T[E13]), (f"/guides/en/{E5}/", T[E5])],
  refs=refs("sss_mat", "ra11210_sc", "pcw_eml", "pcw_stmt"))

G13_TL = dict(slug=S13, title=T[S13], small="Gabay · SSS",
  desc="Gabay sa SSS Retirement Pension: magretiro sa 60 o 65, 120 buwanang hulog para sa buwanang pension, ang formula ng pension, ₱1,000 na dagdag, 13th month pension, pension increase 2025 hanggang 2027, at paano mag-apply.",
  intro="Kapag umabot ka sa edad ng pagreretiro, ang mga hulog mo sa SSS ay magiging buwanang pension habambuhay, o isang bagsakang halaga kung kulang ang hulog. Narito ang mga patakaran at kung paano kinukuwenta ang pension.",
  toc=[("kailan", "Kailan puwede"), ("hulog", "120 hulog"), ("magkano", "Magkano ang pension"), ("dagdag", "Dagdag at increase"), ("anak", "Pension para sa anak"), ("apply", "Paano mag-apply")],
  body=f"""
<h2 id="kailan">Kailan puwedeng magretiro</h2>
<ul>
<li><b>Optional retirement:</b> edad 60, at hindi na nagtatrabaho (o huminto na sa self-employment o trabaho bilang OFW o kasambahay).</li>
<li><b>Technical retirement:</b> edad 65, nagtatrabaho man o hindi.</li>
<li>May mas maagang edad para sa ilang trabaho, gaya ng mga minero at hinete. Tingnan ang SSS para sa detalye.</li>
</ul>

<h2 id="hulog">Ang 120 na hulog</h2>
<ul>
<li>Kailangan ng <b>hindi bababa sa 120 buwanang hulog</b> (10 taon) bago ang semester ng pagreretiro para makatanggap ng <b>buwanang pension</b>.</li>
<li>Kung kulang sa 120, makakatanggap ka ng <b>lump sum</b>: ang kabuuan ng hulog mo, may interes.</li>
<li>O puwede kang ituloy ang paghulog bilang voluntary member hanggang umabot sa 120, saka makatanggap ng buwanang pension.</li>
</ul>
{{{{CTA}}}}
<h2 id="magkano">Magkano ang buwanang pension</h2>
<p>Ang pension ay ang <b>pinakamataas</b> sa tatlong ito:</p>
<ol>
<li>₱300 + 20% ng AMSC + (2% ng AMSC × bilang ng taon ng hulog na lampas sa 10)</li>
<li>40% ng AMSC</li>
<li>Minimum: ₱1,200 kung may 10 taon ng hulog, o ₱2,400 kung may 20 taon</li>
</ol>
<p><b>AMSC</b> ang Average Monthly Salary Credit mo, at ang <b>credited years of service</b> ay ang bilang ng taon ng hulog mo.</p>
<div class="ex"><span class="lb">Halimbawa ng SSS: AMSC na ₱20,000, 25 taon ng hulog</span><p>Formula 1: ₱300 + ₱4,000 + (₱400 × 15) = <b>₱10,300</b>. Formula 2: 40% × ₱20,000 = ₱8,000. Minimum: ₱2,400.</p><p>Ang pension ay ang pinakamataas: ₱10,300, at may dagdag pang ₱1,000 (tingnan sa ibaba).</p></div>
<p>Mas mataas ang pension kapag mas mataas ang hulog mo at mas maraming taon kang naghulog.</p>

<h2 id="dagdag">Mga dagdag at pension increase</h2>
<ul>
<li><b>₱1,000 na dagdag na benepisyo</b> sa buwanang pension, mula Enero 2017.</li>
<li><b>13th month pension</b> tuwing Disyembre.</li>
<li><b>Pension Reform Program:</b> dagdag na <b>10% kada taon</b> sa retirement at disability pension (at 5% sa death o survivor pension) mula 2025 hanggang 2027, nang walang dagdag na hulog. Unang dagdag noong Setyembre 2025. Ang dagdag ng 2026 ay ibinigay nang mas maaga, simula Hunyo 1, 2026, sa mga pensioner hanggang Mayo 31, 2026; sa mga nagretiro mula Hunyo 1 hanggang Agosto 31, 2026, simula Setyembre 1, 2026. Ang huling dagdag ay sa Setyembre 2027 para sa mga pensioner hanggang Agosto 31, 2027.</li>
<li><b>18 buwang advance:</b> puwede mong kunin nang isang bagsakan ang unang 18 buwang pension, may kaunting bawas. Kailangang piliin ito sa unang pag-file ng retirement claim.</li>
</ul>

<h2 id="anak">Pension para sa anak (dependents)</h2>
<ul>
<li>10% ng buwanang pension o ₱250, alinman ang mas mataas, para sa bawat anak.</li>
<li>Hanggang 5 anak, simula sa bunso. Dapat ipinaglihi o legal na inampon bago o sa araw ng pagreretiro.</li>
<li>Para sa anak na wala pang 21 taon, walang asawa at walang trabaho, o may permanenteng kapansanan.</li>
</ul>

<h2 id="apply">Paano mag-apply</h2>
<ul>
<li>Online sa <b>My.SSS</b>. Kailangan ng UMID card na naka-enroll bilang ATM o ng account na naka-enroll sa SSS (DAEM).</li>
<li>Ihanda ang retirement claim application at valid ID. Kung 60 hanggang 64 taon ka, kailangan din ng patunay na hindi ka na nagtatrabaho.</li>
<li>Sa branch ng SSS naman kung may natitirang utang sa SSS, may dependent na may guardian, o may ibang espesyal na sitwasyon.</li>
<li>Ibabawas sa pension ang hindi pa nababayarang short-term loan sa SSS.</li>
</ul>
""",
  faq=[("Ilang taon dapat ang hulog para magkaroon ng SSS pension?", "Hindi bababa sa 120 buwanang hulog, o 10 taon. Kung kulang, lump sum ang matatanggap, o puwedeng ituloy ang hulog bilang voluntary member."),
       ("Sa anong edad puwedeng kunin ang SSS pension?", "Sa 60 kung hindi na nagtatrabaho, o sa 65 nagtatrabaho man o hindi."),
       ("Paano kinukuwenta ang SSS pension?", "Ang pinakamataas sa: ₱300 + 20% ng AMSC + 2% ng AMSC sa bawat taon na lampas sa 10; 40% ng AMSC; o ang minimum na ₱1,200 o ₱2,400. May dagdag pang ₱1,000."),
       ("May pension increase ba?", "Oo. Sa ilalim ng Pension Reform Program, dagdag na 10% kada taon sa retirement at disability pension mula 2025 hanggang 2027.")],
  related=[("/sahod/#kontribusyon", "Sahod: SSS, PhilHealth at Pag-IBIG contribution calculator"), (f"/guides/{S10}/", T[S10]), (f"/guides/{S12}/", T[S12]), (f"/guides/{S11}/", T[S11])],
  refs=refs("sss_ret", "sss_prp", "sss_early", "dof_june"))

G13_EN = dict(slug=E13, title=T[E13], small="Guide · SSS",
  desc="A guide to the SSS Retirement Pension: retire at 60 or 65, 120 monthly contributions for a monthly pension, the pension formula, the ₱1,000 additional benefit, 13th month pension, the 2025 to 2027 pension increases, and how to apply.",
  intro="When you reach retirement age, your SSS contributions become a lifetime monthly pension, or a lump sum if you have not contributed long enough. Here are the rules and how the pension is computed.",
  toc=[("when", "When you can retire"), ("contributions", "120 contributions"), ("amount", "How much"), ("extras", "Extras and increases"), ("children", "Pension for children"), ("apply", "How to apply")],
  body=f"""
<h2 id="when">When you can retire</h2>
<ul>
<li><b>Optional retirement:</b> age 60, and no longer working (or no longer self-employed, an OFW or a household worker).</li>
<li><b>Technical retirement:</b> age 65, working or not.</li>
<li>Some jobs, such as mineworkers and jockeys, can retire earlier. See SSS for details.</li>
</ul>

<h2 id="contributions">The 120 contributions</h2>
<ul>
<li>You need <b>at least 120 monthly contributions</b> (10 years) before the semester of retirement to receive a <b>monthly pension</b>.</li>
<li>With fewer than 120, you receive a <b>lump sum</b>: your total contributions, with interest.</li>
<li>Or you can keep contributing as a voluntary member until you reach 120, then receive a monthly pension.</li>
</ul>
{{{{CTA}}}}
<h2 id="amount">How much the monthly pension is</h2>
<p>The pension is the <b>highest</b> of these three:</p>
<ol>
<li>₱300 + 20% of AMSC + (2% of AMSC × years of contributions beyond 10)</li>
<li>40% of AMSC</li>
<li>Minimum: ₱1,200 with 10 years of contributions, or ₱2,400 with 20 years</li>
</ol>
<p><b>AMSC</b> is your Average Monthly Salary Credit, and <b>credited years of service</b> is the number of years you contributed.</p>
<div class="ex"><span class="lb">SSS's example: AMSC of ₱20,000, 25 years of contributions</span><p>Formula 1: ₱300 + ₱4,000 + (₱400 × 15) = <b>₱10,300</b>. Formula 2: 40% × ₱20,000 = ₱8,000. Minimum: ₱2,400.</p><p>The pension is the highest: ₱10,300, plus a ₱1,000 additional benefit (see below).</p></div>
<p>Your pension is higher when your contributions are higher and you contributed for more years.</p>

<h2 id="extras">Extras and pension increases</h2>
<ul>
<li><b>₱1,000 additional benefit</b> on the monthly pension, since January 2017.</li>
<li><b>13th month pension</b> every December.</li>
<li><b>Pension Reform Program:</b> an additional <b>10% a year</b> on retirement and disability pensions (and 5% on death or survivor pensions) from 2025 to 2027, with no contribution increase. The first increase came in September 2025. The 2026 increase came early, from June 1, 2026, for pensioners as of May 31, 2026; for those who retired from June 1 to August 31, 2026, from September 1, 2026. The last increase is in September 2027 for pensioners as of August 31, 2027.</li>
<li><b>18-month advance:</b> you may take your first 18 monthly pensions as one lump sum, slightly discounted. You must choose this when you first file your retirement claim.</li>
</ul>

<h2 id="children">Pension for children (dependents)</h2>
<ul>
<li>10% of the monthly pension or ₱250, whichever is higher, for each child.</li>
<li>Up to 5 children, youngest first. They must have been conceived or legally adopted on or before the retirement date.</li>
<li>For children under 21 who are unmarried and not working, or who are permanently incapacitated.</li>
</ul>

<h2 id="apply">How to apply</h2>
<ul>
<li>Online on <b>My.SSS</b>. You need a UMID card enrolled as an ATM, or an account enrolled with SSS (DAEM).</li>
<li>Prepare the retirement claim application and a valid ID. If you are 60 to 64, you also need proof that you have stopped working.</li>
<li>File at an SSS branch instead if you have an unpaid SSS loan, a dependent under guardianship, or another special situation.</li>
<li>Unpaid SSS short-term loans are deducted from the pension.</li>
</ul>
""",
  faq=[("How many years of contributions do I need for an SSS pension?", "At least 120 monthly contributions, or 10 years. With fewer, you get a lump sum, or you can keep contributing as a voluntary member."),
       ("At what age can I get my SSS pension?", "At 60 if you have stopped working, or at 65 whether working or not."),
       ("How is the SSS pension computed?", "The highest of: ₱300 + 20% of AMSC + 2% of AMSC for each year beyond 10; 40% of AMSC; or the minimum of ₱1,200 or ₱2,400. Plus a ₱1,000 additional benefit."),
       ("Is there a pension increase?", "Yes. Under the Pension Reform Program, retirement and disability pensions rise by 10% a year from 2025 to 2027.")],
  related=[("/sahod/#contributions", "Sahod: SSS, PhilHealth and Pag-IBIG contribution calculator"), (f"/guides/en/{E10}/", T[E10]), (f"/guides/en/{E12}/", T[E12]), (f"/guides/en/{E11}/", T[E11])],
  refs=refs("sss_ret", "sss_prp", "sss_early", "dof_june"))

SSS_CTA_TL = '<div class="cta"><p>Tingnan kung magkano ang hulog mo sa SSS gamit ang Sahod. Libre at walang sign-up.</p><a class="btn" href="/sahod/#kontribusyon">Buksan ang Sahod ›</a></div>'
SSS_CTA_EN = '<div class="cta"><p>See how much you contribute to SSS with Sahod. Free, no sign-up.</p><a class="btn" href="/sahod/#contributions">Open Sahod ›</a></div>'
for g in (G12_TL, G13_TL): g["body"] = g["body"].replace("{{CTA}}", SSS_CTA_TL)
for g in (G12_EN, G13_EN): g["body"] = g["body"].replace("{{CTA}}", SSS_CTA_EN)
# link from the contributions guide
for g, a, b in ((G10_TL, "sickness, maternity at pension", f'sickness, <a href="/guides/{S12}/">maternity</a> at <a href="/guides/{S13}/">pension</a>'),
                (G10_EN, "sickness, maternity and pension", f'sickness, <a href="/guides/en/{E12}/">maternity</a> and <a href="/guides/en/{E13}/">pension</a>')):
    assert a in g["body"]; g["body"] = g["body"].replace(a, b, 1)
GUIDES += [(G12_TL, G12_EN), (G13_TL, G13_EN)]

# ---------------- Daily wage to monthly salary (Sahod) ----------------
S14, E14 = "arawang-sahod-sa-buwanang-sahod", "daily-rate-to-monthly-salary"
T.update({S14: "Arawang sahod sa buwanang sahod: paano kuwentahin (313, 261 at 365)",
          E14: "Daily rate to monthly salary: how to convert it (313, 261 and 365)"})
REF.update(
  dole_adv1=R("DOLE Bureau of Working Conditions: FAQs on Labor Standards, Estimated Equivalent Monthly Rate (Department Advisory No. 1, s. 2010)", "https://cda.gov.ph/wp-content/uploads/2019/07/coopsday-DOLE-BWC-FAQs-on-Labor-Standards.pdf"),
  nwpc=R("National Wages and Productivity Commission: Daily minimum wage rates (NCR-28, effective September 26, 2026)", "https://nwpc.dole.gov.ph/"),
  nwpc_matrix=R("NWPC: Latest wage orders issued by the Regional Boards, as of November 6, 2026", "https://nwpc.dole.gov.ph/wp-content/uploads/2026/11/Latest-Wage-Orders-Matrix-2026-2027-As-of-06-November-2026.pdf"),
  dole_ncr28=R("DOLE (September 11, 2026): DOLE issues new NCR wage order (₱695 → ₱755)", "https://dole.gov.ph/news/dole-issues-new-ncr-wage-order/"),
  pna_ncr28=R("Philippine News Agency (2026): 1.1M daily wage earners in NCR to get ₱60 increase on Sept. 26", "https://www.pna.gov.ph/articles/1283906"),
  ra9504=R("RA 9504: income tax exemption ng minimum wage earner, kasama ang holiday pay, overtime, night differential at hazard pay (Official Gazette)", "https://mirror.officialgazette.gov.ph/2008/06/17/republic-act-no-9504/"),
  bir_rr11=R("BIR RR 11-2018 digest: walang withholding tax sa statutory minimum wage / no withholding on the statutory minimum wage", "https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%2011-2018.pdf"),
)
CONV_ROWS = [["₱500", "₱10,875.00", "₱13,041.67", "₱15,208.33"], ["₱600", "₱13,050.00", "₱15,650.00", "₱18,250.00"],
             ["₱718", "₱15,616.50", "₱18,727.83", "₱21,839.17"], ["₱755", "₱16,421.25", "₱19,692.92", "₱22,964.58"], ["₱1,000", "₱21,750.00", "₱26,083.33", "₱30,416.67"]]
TH_ROWS_TL = [["Buwanang katumbas", "₱19,692.92", "₱26,083.33"], ["SSS", "₱975.00", "₱1,300.00"], ["PhilHealth", "₱492.32", "₱652.08"], ["Pag-IBIG", "₱200.00", "₱200.00"],
              ["Withholding tax", "₱0.00 (minimum wage)", "₱464.74"], ["<b>Take-home pay kada buwan</b>", "<b>₱18,025.60</b>", "<b>₱23,466.51</b>"]]
TH_ROWS_EN = [["Monthly equivalent", "₱19,692.92", "₱26,083.33"], ["SSS", "₱975.00", "₱1,300.00"], ["PhilHealth", "₱492.32", "₱652.08"], ["Pag-IBIG", "₱200.00", "₱200.00"],
              ["Withholding tax", "₱0.00 (minimum wage)", "₱464.74"], ["<b>Take-home pay per month</b>", "<b>₱18,025.60</b>", "<b>₱23,466.51</b>"]]
_REFS14 = ("dole_adv1", "bwc_hb", "nwpc", "nwpc_matrix", "dole_ncr28", "pna_ncr28", "ra9504", "bir_rr11", "sss_table", "pia_ph", "dbm_pi")

G14_TL = dict(slug=S14, title=T[S14], small="Gabay · Sahod",
  desc="Paano gawing buwanang sahod ang arawang sahod: ang formula ng DOLE (× 313, 261 o 365 ÷ 12), halimbawa sa ₱755 na minimum wage sa NCR, take-home pay, at pabalik mula buwanan papuntang arawan.",
  intro="Kada araw ang sahod mo, pero buwanan ang hinihingi ng loan form, ng calculator, o ng HR? Narito kung paano ito kuwentahin nang tama, gamit ang paraan ng DOLE.",
  toc=[("formula", "Ang formula"), ("factor", "Aling factor ang sa iyo"), ("talaan", "Talaan"), ("minimum", "Minimum wage sa NCR"), ("takehome", "Take-home pay"), ("pabalik", "Buwanan papuntang arawan")],
  body="""
<h2 id="formula">Ang formula</h2>
<div class="ex"><span class="lb">Buwanang katumbas</span><p>Arawang sahod × factor ÷ 12</p></div>
<p>Ang <b>factor</b> ay ang bilang ng bayad na araw mo sa isang taon. Ito ang tinatawag ng DOLE na Estimated Equivalent Monthly Rate (EEMR).</p>

<h2 id="factor">Aling factor ang sa iyo</h2>
<ul>
<li><b>313:</b> 6 na araw kada linggo ang pasok mo, at walang bayad ang rest day. Ito ang karaniwan sa daily-paid. Ang 313 ÷ 12 ay mga 26, kaya madalas sabihing "× 26 na araw".</li>
<li><b>261:</b> 5 araw kada linggo ang pasok mo, at walang bayad ang Sabado at Linggo. Ang 261 ÷ 12 ay 21.75.</li>
<li><b>365:</b> bayad ka sa bawat araw ng buwan, pati rest day at holiday. Ito ang factor para sa monthly-paid na empleyado.</li>
</ul>
<p>Kasama sa 313 at 261 ang bayad sa regular holidays, dahil may holiday pay ang daily-paid kahit hindi pumasok. Puwedeng ibang factor ang gamit ng kumpanya mo, kaya tingnan ang kontrata o itanong sa HR.</p>
{{CTA}}
<h2 id="talaan">Talaan: arawang sahod at buwanang katumbas</h2>
""" + _tbl(["Arawang sahod", "× 261 ÷ 12 (5 araw)", "× 313 ÷ 12 (6 na araw)", "× 365 ÷ 12 (monthly-paid)"], CONV_ROWS) + """
<h2 id="minimum">Minimum wage sa NCR</h2>
<ul>
<li>Mula <b>Setyembre 26, 2026</b> (Wage Order No. NCR-28): <b>₱755 kada araw</b> para sa non-agriculture, at <b>₱718</b> para sa agriculture, retail at service na may 15 empleyado pababa, at manufacturing na may mas kaunti sa 10 empleyado.</li>
<li>Sa 6 na araw kada linggo, ang ₱755 ay mga <b>₱19,692.92 kada buwan</b>.</li>
<li>May kaso pa sa korte ang naunang Wage Order No. NCR-27, na magtataas sana sa ₱780 sa Enero 2027. Hindi pa ito ipinatutupad habang wala pang desisyon.</li>
<li>Iba ang minimum wage sa bawat rehiyon. Tingnan ang pinakabago sa website ng National Wages and Productivity Commission (nwpc.dole.gov.ph).</li>
</ul>

<h2 id="takehome">Magkano ang take-home pay</h2>
""" + _tbl(["", "₱755 kada araw, 6 na araw", "₱1,000 kada araw, 6 na araw"], TH_ROWS_TL) + """
<p class="note">Kung buong buwan ang pasok mo. Exempt sa income tax ang minimum wage earner, pati ang holiday pay, overtime, night differential at hazard pay nila. Kaya walang tax ang ₱755.</p>
<p>Sa <a href="/sahod/">Sahod</a>, ilagay ang <b>buwanang katumbas</b>, hindi ang arawang sahod. Kung ₱755 ang ilalagay mo, sasabihin ng Sahod na mukhang arawang sahod ito.</p>

<h2 id="pabalik">Buwanan papuntang arawan</h2>
<div class="ex"><span class="lb">Arawang katumbas</span><p>Buwanang sahod × 12 ÷ factor</p></div>
<div class="ex"><span class="lb">Halimbawa</span><p>₱18,000 kada buwan, 6 na araw kada linggo: ₱18,000 × 12 ÷ 313 = <b>₱690.10 kada araw</b>. Mas mababa ito sa ₱755 na minimum sa NCR.</p></div>
<ul>
<li>Kada oras: arawang sahod ÷ 8. Halimbawa, ₱755 ÷ 8 = ₱94.38 kada oras.</li>
<li>Ginagamit ang arawang katumbas sa pagkuwenta ng overtime, holiday pay at kaltas sa absent.</li>
<li>Kung mas mababa sa minimum wage ang sahod mo, puwede kang magtanong o magreklamo sa pinakamalapit na DOLE office.</li>
</ul>
""",
  faq=[("Paano gawing buwanan ang arawang sahod?", "Arawang sahod × 313 ÷ 12 kung 6 na araw kada linggo ang pasok mo, × 261 ÷ 12 kung 5 araw, o × 365 ÷ 12 kung bayad pati rest day."),
       ("Magkano kada buwan ang ₱755 na minimum wage sa NCR?", "Mga ₱19,692.92 kung 6 na araw kada linggo (₱755 × 313 ÷ 12). Mga ₱18,025.60 ang take-home pagkatapos ng SSS, PhilHealth at Pag-IBIG."),
       ("Bakit 26 na araw at hindi 30?", "Dahil walang bayad ang rest day ng daily-paid na 6 na araw ang pasok. 313 na bayad na araw sa isang taon ÷ 12 = mga 26 kada buwan."),
       ("May tax ba ang minimum wage earner?", "Wala. Exempt sa income tax ang statutory minimum wage, pati ang holiday pay, overtime, night differential at hazard pay.")],
  related=[SAHOD_TL, (f"/guides/{S9}/", T[S9]), (f"/guides/{S10}/", T[S10]), (f"/guides/{S8}/", T[S8])],
  refs=refs(*_REFS14))

G14_EN = dict(slug=E14, title=T[E14], small="Guide · Pay",
  desc="How to turn a daily rate into a monthly salary: DOLE's formula (× 313, 261 or 365 ÷ 12), the ₱755 NCR minimum wage as an example, take-home pay, and converting monthly back to daily.",
  intro="You are paid by the day, but a loan form, a calculator or HR asks for a monthly salary? Here is how to work it out correctly, the way DOLE does.",
  toc=[("formula", "The formula"), ("factor", "Which factor is yours"), ("table", "Table"), ("minimum", "NCR minimum wage"), ("takehome", "Take-home pay"), ("reverse", "Monthly to daily")],
  body="""
<h2 id="formula">The formula</h2>
<div class="ex"><span class="lb">Monthly equivalent</span><p>Daily rate × factor ÷ 12</p></div>
<p>The <b>factor</b> is the number of paid days in your year. DOLE calls the result the Estimated Equivalent Monthly Rate (EEMR).</p>

<h2 id="factor">Which factor is yours</h2>
<ul>
<li><b>313:</b> you work 6 days a week and your rest day is unpaid. This is the usual one for daily-paid workers. 313 ÷ 12 is about 26, which is why people say "× 26 days".</li>
<li><b>261:</b> you work 5 days a week and Saturdays and Sundays are unpaid. 261 ÷ 12 is 21.75.</li>
<li><b>365:</b> you are paid for every day of the month, including rest days and holidays. This is the factor for monthly-paid employees.</li>
</ul>
<p>313 and 261 include the regular holidays, because daily-paid workers get holiday pay even when they don't work. Your company may use a different factor, so check your contract or ask HR.</p>
{{CTA}}
<h2 id="table">Table: daily rate and monthly equivalent</h2>
""" + _tbl(["Daily rate", "× 261 ÷ 12 (5 days)", "× 313 ÷ 12 (6 days)", "× 365 ÷ 12 (monthly-paid)"], CONV_ROWS) + """
<h2 id="minimum">NCR minimum wage</h2>
<ul>
<li>From <b>September 26, 2026</b> (Wage Order No. NCR-28): <b>₱755 a day</b> for non-agriculture, and <b>₱718</b> for agriculture, retail and service businesses with 15 or fewer workers, and manufacturing businesses with fewer than 10 workers.</li>
<li>On a 6-day week, ₱755 is about <b>₱19,692.92 a month</b>.</li>
<li>The earlier Wage Order No. NCR-27, which would have raised it to ₱780 in January 2027, is still being challenged in court. It is not being implemented while the case is pending.</li>
<li>Each region has its own minimum wage. Check the latest on the National Wages and Productivity Commission website (nwpc.dole.gov.ph).</li>
</ul>

<h2 id="takehome">How much you take home</h2>
""" + _tbl(["", "₱755 a day, 6 days", "₱1,000 a day, 6 days"], TH_ROWS_EN) + """
<p class="note">For a full month of work. Minimum wage earners are exempt from income tax, including their holiday pay, overtime, night differential and hazard pay, so there is no tax on ₱755.</p>
<p>In <a href="/sahod/">Sahod</a>, enter the <b>monthly equivalent</b>, not the daily rate. If you enter ₱755, Sahod will tell you it looks like a daily wage.</p>

<h2 id="reverse">Monthly to daily</h2>
<div class="ex"><span class="lb">Daily equivalent</span><p>Monthly salary × 12 ÷ factor</p></div>
<div class="ex"><span class="lb">Example</span><p>₱18,000 a month, 6 days a week: ₱18,000 × 12 ÷ 313 = <b>₱690.10 a day</b>. That is below the ₱755 NCR minimum.</p></div>
<ul>
<li>Per hour: daily rate ÷ 8. For example, ₱755 ÷ 8 = ₱94.38 an hour.</li>
<li>The daily equivalent is used to compute overtime, holiday pay and deductions for absences.</li>
<li>If you are paid below the minimum wage, you can ask or file a complaint at the nearest DOLE office.</li>
</ul>
""",
  faq=[("How do I convert a daily rate to a monthly salary?", "Daily rate × 313 ÷ 12 if you work 6 days a week, × 261 ÷ 12 for 5 days, or × 365 ÷ 12 if your rest days are paid."),
       ("How much is the ₱755 NCR minimum wage per month?", "About ₱19,692.92 on a 6-day week (₱755 × 313 ÷ 12). Take-home is about ₱18,025.60 after SSS, PhilHealth and Pag-IBIG."),
       ("Why 26 days and not 30?", "Because a daily-paid worker on a 6-day week is not paid for rest days. 313 paid days a year ÷ 12 = about 26 a month."),
       ("Do minimum wage earners pay income tax?", "No. The statutory minimum wage is exempt from income tax, and so are holiday pay, overtime, night differential and hazard pay.")],
  related=[SAHOD_EN, (f"/guides/en/{E9}/", T[E9]), (f"/guides/en/{E10}/", T[E10]), (f"/guides/en/{E8}/", T[E8])],
  refs=refs(*_REFS14))
G14_TL["body"] = G14_TL["body"].replace("{{CTA}}", SAH_TL(""))
G14_EN["body"] = G14_EN["body"].replace("{{CTA}}", SAH_EN(""))
G9_TL["related"].append((f"/guides/{S14}/", T[S14]))
G9_EN["related"].append((f"/guides/en/{E14}/", T[E14]))
GUIDES += [(G14_TL, G14_EN)]
