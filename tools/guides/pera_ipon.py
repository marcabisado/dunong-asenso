# Budget at ipon guides (pera_gen.py). TL = Tagalog/Taglish, EN = English.
def T(head,rows):
    h='<div class="tw" tabindex="0"><table class="t"><thead><tr>'+''.join('<th>'+c+'</th>' for c in head)+'</tr></thead><tbody>'
    for r in rows: h+='<tr>'+''.join('<td>'+c+'</td>' for c in r)+'</tr>'
    return h+'</tbody></table></div>'

GUIDES+=[
# ---------------------------------------------------------------- emergency fund
{'grp':'ipon','tl_slug':'magkano-ang-emergency-fund','en_slug':'how-much-emergency-fund-philippines',
 'cta_href':'/sahod/','cta_btn':('Buksan ang Sahod','Open Sahod'),
 'refs':['bsp_ef','pdic','dof_cmepa','mp2_tc','wage_dole','db_rates','mb_fined'],
 'tl':{'title':'Magkano dapat ang emergency fund mo, at saan ito itatago',
  'desc':'Gabay sa emergency fund para sa Pilipino: 3 hanggang 6 na buwang gastos, paano kuwentahin, mga halimbawa para sa minimum wage, arawan ang kita at may pamilya, at saan ito dapat itago.',
  'lede':'Ang emergency fund ay perang nakatabi para sa biglaang pangangailangan: ospital, pagkawala ng trabaho, bagyo o sirang bubong. Ito ang unang ipon na dapat buuin, bago mag-invest at bago mag-MP2.',
  'toc':[('magkano','Magkano'),('halimbawa','Mga halimbawa'),('saan','Saan itatago'),('hindi','Ano ang hindi emergency'),('simula','Paano magsimula')],
  'cta':'Alamin muna ang totoong matatanggap mo bawat sahod gamit ang Sahod, para alam mo kung magkano ang kaya mong itabi.',
  'body':'''<h2 id="magkano">Magkano ang dapat na emergency fund</h2>
<p>Ayon sa payo ng BSP, mag-ipon ng <b>3 hanggang 6 na buwan ng gastos</b>. Gastos ang batayan, hindi sahod: ang kailangan mo para mabuhay kung biglang mawala ang kita.</p>
<ol>
<li><b>Ilista ang kailangan bawat buwan:</b> upa o hulog sa bahay, pagkain, kuryente, tubig, pamasahe, gamot, tuition, load, at bayad sa utang.</li>
<li><b>Huwag isama ang luho</b> gaya ng kain sa labas at bagong gamit. Sa emergency, ito ang unang ititigil.</li>
<li><b>I-multiply sa 3 hanggang 6.</b></li>
</ol>
<p><b>Kailan 3 buwan, kailan 6?</b> Puwede na ang 3 buwan kung regular ang sahod at dalawa ang may trabaho sa bahay. Mas mainam ang 6 na buwan kung arawan o hindi regular ang kita, iisa lang ang kumikita, may anak o matanda na umaasa sa iyo, o madalas bahain o bagyuhin ang lugar ninyo.</p>
<h2 id="halimbawa">Mga halimbawa</h2>
'''+T(['Sitwasyon','Gastos kada buwan','Target','Halaga'],[
 ['Si Ana, single, minimum wage sa NCR (₱755 kada araw)','₱12,000','3 buwan','₱36,000'],
 ['Si Mang Ben, tricycle driver, arawan ang kita, may 2 anak','₱15,000','6 na buwan','₱90,000'],
 ['Mag-asawang parehong may trabaho, may 1 anak','₱25,000','3 buwan','₱75,000'],
 ['Pamilyang umaasa sa padala ng OFW','₱20,000','6 na buwan','₱120,000']])+'''
<p>Halimbawang halaga lang ang mga ito. Palitan ng sarili mong gastos. Mukhang malaki? Normal iyan. Walang nakakabuo nito sa isang buwan. Ang mahalaga ay may sinisimulan ka.</p>
{CTA}
<h2 id="saan">Saan dapat itago ang emergency fund</h2>
<p>Tatlong bagay ang hinahanap: <b>ligtas</b>, <b>madaling makuha</b> sa loob ng isang araw, at <b>hiwalay</b> sa perang panggastos para hindi magalaw.</p>
'''+T(['Lalagyan','Bagay ba?','Bakit'],[
 ['Cash sa bahay (₱1,000 hanggang ₱3,000 lang)','Oo, kaunti','Para sa brownout, bagyo o sirang ATM. Huwag ang buong pondo: puwedeng manakaw o masunog.'],
 ['Savings sa digital bank o bangko','Oo, ito ang pangunahin','Insured ng PDIC hanggang ₱1 milyon kada depositor kada bangko, kasama ang digital banks. Makukuha agad. Sa digital banks, nasa 3% hanggang 4% kada taon ang karaniwang rate bago ang 20% na tax.'],
 ['Time deposit','Bahagi lang','Puwede para sa ika-4 hanggang ika-6 na buwan ng pondo, kung may multa o mawawalan ka ng interes kapag kinuha nang maaga.'],
 ['Pag-IBIG MP2','Hindi','5 taon ang termino. Kapag kinuha nang maaga sa dahilang wala sa listahan ng Pag-IBIG, kalahati ng dibidendo ang mawawala, at hindi agad makukuha ang pera.'],
 ['Stocks, UITF, crypto','Hindi','Puwedeng bumaba ang halaga mismo sa araw na kailangan mo ito.'],
 ['Paluwagan, pautang sa kakilala','Hindi','Hindi mo hawak kung kailan babalik ang pera.']])+'''
<div class="tipb"><b>Tip:</b> Magbukas ng hiwalay na account o "stash" na para lang sa emergency fund, at huwag itong i-link sa card na ginagamit mo araw-araw.</div>
<h2 id="hindi">Ano ang hindi emergency</h2>
<p>Emergency: ospital at gamot, pagkawala ng trabaho, bagyo o sunog, biglang sira ng bahay o ng gamit sa hanapbuhay, at pamasahe pauwi sa probinsya kapag may namatay. <b>Hindi</b> emergency: sale, bagong cellphone, handaan, bakasyon, at utang ng kakilala. Para sa mga iyon, mag-ipon nang hiwalay.</p>
<h2 id="simula">Paano magsimula kung maliit ang kita</h2>
<ol>
<li><b>Unang target: ₱5,000.</b> Sapat na ito sa maraming maliit na emergency gaya ng check-up at gamot. Sa ₱500 kada kinsenas, mabubuo ito sa 5 buwan.</li>
<li><b>Ibukod agad pagkasahod</b>, hindi kung ano ang matira.</li>
<li><b>Ilagay ang bahagi ng 13th month pay at bonus.</b> Halimbawa, kung kalahati ng 13th month ang ilalagay, malaking bahagi na ng isang buwang gastos ang mabubuo agad.</li>
<li><b>Kapag nagamit, punuin ulit</b> bago magsimula ng ibang ipon.</li>
<li><b>Kapag buo na,</b> ilipat ang dagdag na ipon sa pangmatagalan gaya ng MP2. Basahin ang <a href="/guides/saan-ilalagay-ang-ipon/">gabay kung saan ilalagay ang ipon</a>.</li>
</ol>
<p>Kung may utang na mataas ang interes (credit card, online loan, 5-6), mag-ipon muna ng maliit na ₱5,000, saka unahin ang pagbayad sa utang. Tingnan ang <a href="/hiram/">Hiram</a> para makita kung alin ang pinakamahal.</p>
''',
  'faq':[('Magkano dapat ang emergency fund?','Tatlo hanggang anim na buwan ng gastos, ayon sa payo ng BSP. Anim na buwan kung arawan o hindi regular ang kita, o iisa lang ang kumikita sa pamilya.'),
   ('Puwede bang ilagay ang emergency fund sa MP2?','Hindi ito bagay. Limang taon ang termino ng MP2, at kalahati ng dibidendo ang mawawala kapag kinuha nang maaga sa dahilang wala sa listahan ng Pag-IBIG.'),
   ('Ligtas ba ang emergency fund sa digital bank?','Ang mga digital bank na may lisensya ng BSP ay miyembro ng PDIC, kaya insured ang deposito hanggang ₱1 milyon kada depositor kada bangko.'),
   ('Ano ang uunahin, emergency fund o bayad sa utang?','Mag-ipon muna ng maliit na pondo, mga ₱5,000, para hindi na mangutang ulit sa susunod na emergency. Pagkatapos, unahin ang utang na pinakamataas ang interes.')]},
 'en':{'title':'How much should your emergency fund be, and where to keep it',
  'desc':'An emergency fund guide for Filipinos: 3 to 6 months of expenses, how to compute it, examples for minimum wage, daily income and families, and where to keep it.',
  'lede':'An emergency fund is money set aside for sudden needs: a hospital stay, a lost job, a typhoon or a broken roof. It is the first savings to build, before investing and before MP2.',
  'toc':[('magkano','How much'),('halimbawa','Examples'),('saan','Where to keep it'),('hindi','What is not an emergency'),('simula','How to start')],
  'cta':'First check what you really take home each payday with Sahod, so you know how much you can set aside.',
  'body':'''<h2 id="magkano">How much your emergency fund should be</h2>
<p>The BSP advises saving <b>3 to 6 months of expenses</b>. The basis is expenses, not salary: what you need to live if your income suddenly stops.</p>
<ol>
<li><b>List your monthly needs:</b> rent or housing payment, food, electricity, water, fares, medicine, tuition, load, and loan payments.</li>
<li><b>Leave out extras</b> such as eating out and new things. In an emergency, those stop first.</li>
<li><b>Multiply by 3 to 6.</b></li>
</ol>
<p><b>When 3 months, when 6?</b> Three months can be enough if your salary is regular and two people in the household work. Six months is better if your income is daily or irregular, you are the only earner, children or elderly parents depend on you, or your area often floods or gets hit by typhoons.</p>
<h2 id="halimbawa">Examples</h2>
'''+T(['Situation','Monthly expenses','Target','Amount'],[
 ['Ana, single, minimum wage in NCR (₱755 a day)','₱12,000','3 months','₱36,000'],
 ['Mang Ben, tricycle driver, daily income, 2 children','₱15,000','6 months','₱90,000'],
 ['Working couple, both employed, 1 child','₱25,000','3 months','₱75,000'],
 ['Family living on an OFW\'s remittance','₱20,000','6 months','₱120,000']])+'''
<p>These are example amounts only. Use your own expenses. Looks big? That is normal. Nobody builds it in a month. What matters is that you start.</p>
{CTA}
<h2 id="saan">Where to keep your emergency fund</h2>
<p>You want three things: <b>safe</b>, <b>easy to get</b> within a day, and <b>separate</b> from spending money so you do not touch it.</p>
'''+T(['Where','Good fit?','Why'],[
 ['Cash at home (₱1,000 to ₱3,000 only)','Yes, a little','For brownouts, typhoons or a broken ATM. Not the whole fund: it can be stolen or burned.'],
 ['Savings at a digital bank or bank','Yes, the main place','PDIC-insured up to ₱1 million per depositor per bank, digital banks included. Available right away. Digital banks typically pay about 3% to 4% a year before the 20% tax.'],
 ['Time deposit','Part of it only','Can hold months 4 to 6 of the fund, if early withdrawal costs a penalty or lost interest.'],
 ['Pag-IBIG MP2','No','The term is 5 years. Withdraw early for a reason not on Pag-IBIG\'s list and you lose half the dividends, and the money is not released right away.'],
 ['Stocks, UITFs, crypto','No','The value can drop on the very day you need it.'],
 ['Paluwagan, loans to friends','No','You do not control when the money comes back.']])+'''
<div class="tipb"><b>Tip:</b> Open a separate account or "stash" just for your emergency fund, and do not link it to the card you use every day.</div>
<h2 id="hindi">What is not an emergency</h2>
<p>Emergencies: hospital bills and medicine, losing your job, a typhoon or fire, sudden damage to your home or to tools you earn with, and the fare home to the province when someone dies. <b>Not</b> emergencies: sales, a new phone, parties, vacations, and a friend asking for a loan. Save for those separately.</p>
<h2 id="simula">How to start on a small income</h2>
<ol>
<li><b>First target: ₱5,000.</b> That covers many small emergencies such as a check-up and medicine. At ₱500 each payday (twice a month), you reach it in 5 months.</li>
<li><b>Set it aside right after payday</b>, not from whatever is left.</li>
<li><b>Put in part of your 13th month pay and bonuses.</b> For example, putting in half of your 13th month can cover a big part of one month\'s expenses at once.</li>
<li><b>When you use it, refill it</b> before starting other savings.</li>
<li><b>Once it is complete,</b> move extra savings to long-term options such as MP2. Read the <a href="/guides/en/where-to-put-your-savings-philippines/">guide on where to put your savings</a>.</li>
</ol>
<p>If you have high-interest debt (credit card, online loan, 5-6), save a small ₱5,000 first, then pay down the debt. Use <a href="/hiram/">Hiram</a> to see which debt costs the most.</p>
''',
  'faq':[('How much should my emergency fund be?','Three to six months of expenses, as the BSP advises. Six months if your income is daily or irregular, or you are the only earner in the family.'),
   ('Can I keep my emergency fund in MP2?','It is not a good fit. MP2 has a 5-year term, and you lose half the dividends if you withdraw early for a reason not on Pag-IBIG\'s list.'),
   ('Is my emergency fund safe in a digital bank?','BSP-licensed digital banks are PDIC members, so deposits are insured up to ₱1 million per depositor per bank.'),
   ('Which comes first, an emergency fund or paying debt?','Save a small fund first, about ₱5,000, so the next emergency does not push you into new debt. Then pay the debt with the highest interest first.')]}},
# ---------------------------------------------------------------- small income
{'grp':'ipon','tl_slug':'paano-mag-ipon-kahit-maliit-ang-kita','en_slug':'how-to-save-money-on-a-small-income',
 'cta_href':'/sahod/','cta_btn':('Buksan ang Sahod','Open Sahod'),
 'refs':['wage_dole','pdic','mp2_faq','db_rates','crown','sec_10'],
 'tl':{'title':'Paano mag-ipon kahit maliit ang kita: 8 paraan na kaya ng ordinaryong Pilipino',
  'desc':'Praktikal na paraan ng pag-iipon para sa minimum wage, arawan ang kita at kasambahay: ibukod agad, ₱20 kada araw, 52-week ipon challenge, iwas tagas, at saan ilalagay ang naipon.',
  'lede':'Hindi kailangan ng malaking sahod para magsimulang mag-ipon. Ang kailangan ay sistema: maliit, regular, at nakabukod bago pa magastos. Narito ang mga paraang gumagana kahit sa maliit na kita.',
  'toc':[('paraan','8 paraan'),('challenge','Ipon challenge'),('halimbawa','Mga halimbawa'),('saan','Saan ilalagay'),('iwasan','Iwasan')],
  'cta':'Alamin ang totoong take-home pay mo at ang hati kada kinsenas sa Sahod. Libre at walang sign-up.',
  'body':'''<h2 id="paraan">8 paraan para makaipon</h2>
<ol>
<li><b>Ibukod muna bago gumastos.</b> Pagkasahod, ilipat agad ang ipon sa ibang lalagyan. Ang "iipunin ko ang matitira" ay kadalasang wala.</li>
<li><b>Magsimula sa maliit na halaga.</b> Ang ₱20 kada araw ay ₱600 kada buwan at ₱7,300 sa isang taon. Mas mahalaga ang tuloy-tuloy kaysa malaki.</li>
<li><b>Iba ang lalagyan ng ipon.</b> Alkansya na hindi madaling buksan, o hiwalay na account sa digital bank. Ang nakikita mo araw-araw ay nagagastos.</li>
<li><b>Gawing awtomatiko.</b> Kung may digital bank ka, mag-set ng regular na lipat o "goal" tuwing sahod.</li>
<li><b>Hanapin ang tagas.</b> Isulat ang lahat ng gastos sa loob ng 2 linggo. Karaniwang tagas: delivery fee, softdrinks at kape sa labas, load na mas mahal kaysa promo, at sigarilyo.</li>
<li><b>Bumili nang maramihan kung kaya.</b> Mas mahal kada gramo ang tingi at sachet. Kung may kasabay na kapitbahay, maghati sa isang malaking pakete.</li>
<li><b>Iwasan ang mahal na utang.</b> Ang 5-6 at online loans ay kumakain ng perang sana ay naipon. Tingnan ang tunay na interes sa <a href="/hiram/">Hiram</a>.</li>
<li><b>Ipunin ang "dagdag" na pera.</b> 13th month, bonus, sukli sa barya, at regalo: ilagay agad ang kalahati sa ipon.</li>
</ol>
<h2 id="challenge">52-week ipon challenge</h2>
<p>Sa unang linggo, ₱10 ang itatabi. Sa ikalawa, ₱20. Dagdagan ng ₱10 bawat linggo hanggang ₱520 sa ika-52 linggo. Ang kabuuan pagkatapos ng isang taon: <b>₱13,780</b>.</p>
<p>Kung mahirap ang huling mga buwan (mas malaki ang hulog kapag Disyembre), baliktarin: magsimula sa ₱520 at bumaba. O pumili ng linggong kaya mo, basta mamarkahan ang bawat nagawa.</p>
{CTA}
<h2 id="halimbawa">Mga halimbawa</h2>
'''+T(['Sitwasyon','Paraan','Ipon sa isang taon'],[
 ['Si Liza, kasambahay, ₱7,000 kada buwan','₱300 bawat kinsenas, sa alkansya, saka sa digital bank kapag umabot ng ₱1,000','₱7,200'],
 ['Si Jun, construction worker, ₱755 kada araw (NCR)','₱50 bawat araw ng trabaho, 26 na araw kada buwan','₱15,600'],
 ['Si Aling Nena, may sari-sari store','₱100 mula sa benta araw-araw, hiwalay sa puhunan','₱36,500'],
 ['Estudyante na may baon','₱10 bawat araw ng pasok (mga 200 araw)','₱2,000']])+'''
<p>Halimbawa lang ang mga halaga. Ang punto: kahit maliit, nagiging malaki kapag regular.</p>
<h2 id="saan">Saan ilalagay ang naipon</h2>
<ul>
<li><b>Una: emergency fund</b> sa digital bank o bangko, insured ng PDIC hanggang ₱1 milyon. Basahin ang <a href="/guides/magkano-ang-emergency-fund/">gabay sa emergency fund</a>.</li>
<li><b>Kapag may ₱500 ka na buwan-buwan na hindi gagalawin nang 5 taon:</b> Pag-IBIG MP2. ₱500 ang pinakamababang hulog.</li>
<li><b>Para sa may takdang petsa</b> (tuition sa Hunyo, pamasko): savings o time deposit, hindi MP2.</li>
</ul>
<h2 id="iwasan">Iwasan ang mga ito</h2>
<ul>
<li><b>"Investment" na garantisadong doble ang pera.</b> Halos tiyak na scam ito. Basahin ang <a href="/guides/paano-malaman-kung-investment-scam/">gabay sa investment scam</a>.</li>
<li><b>Online paluwagan ng hindi kilala.</b> May mga "online paluwagan" na binalaan ng SEC.</li>
<li><b>Pagpapautang ng ipon sa kakilala</b> kung hindi mo kayang mawala ang pera.</li>
</ul>
''',
  'faq':[('Magkano ang dapat kong ipunin kung maliit ang sahod?','Magsimula sa kaya mo nang tuloy-tuloy, kahit ₱20 kada araw o ₱300 bawat kinsenas. Kapag nasanay ka na, dagdagan nang paunti-unti.'),
   ('Magkano ang maiipon sa 52-week ipon challenge?','₱13,780 sa isang taon kung magsisimula sa ₱10 at dadagdagan ng ₱10 bawat linggo hanggang ₱520.'),
   ('Mas mabuti ba ang alkansya o bangko?','Puwede ang alkansya sa simula. Kapag lumaki na, mas ligtas ang digital bank o bangko dahil insured ng PDIC at may kaunting interes.'),
   ('Puwede ba akong mag-MP2 kahit maliit ang kita?','Oo, ₱500 ang pinakamababang hulog. Pero unahin muna ang emergency fund, dahil 5 taon ang termino ng MP2.')]},
 'en':{'title':'How to save money on a small income: 8 ways that work for ordinary Filipinos',
  'desc':'Practical ways to save on minimum wage, daily pay or a helper\'s salary: pay yourself first, ₱20 a day, the 52-week ipon challenge, stopping leaks, and where to keep your savings.',
  'lede':'You do not need a big salary to start saving. You need a system: small, regular, and set aside before it gets spent. These methods work even on a small income.',
  'toc':[('paraan','8 ways'),('challenge','Ipon challenge'),('halimbawa','Examples'),('saan','Where to keep it'),('iwasan','Avoid')],
  'cta':'See your real take-home pay and the split per payday in Sahod. Free, no sign-up.',
  'body':'''<h2 id="paraan">8 ways to save</h2>
<ol>
<li><b>Set it aside before spending.</b> Right after payday, move your savings somewhere else. "I will save what is left" usually means nothing is left.</li>
<li><b>Start small.</b> ₱20 a day is ₱600 a month and ₱7,300 a year. Steady matters more than big.</li>
<li><b>Keep savings in a different place.</b> A piggy bank that is hard to open, or a separate digital bank account. Money you see every day gets spent.</li>
<li><b>Make it automatic.</b> If you have a digital bank, set a regular transfer or "goal" every payday.</li>
<li><b>Find the leaks.</b> Write down every expense for 2 weeks. Common leaks: delivery fees, drinks and coffee bought outside, load that costs more than a promo, and cigarettes.</li>
<li><b>Buy in bulk when you can.</b> Tingi and sachets cost more per gram. Split a big pack with a neighbor.</li>
<li><b>Avoid expensive debt.</b> 5-6 and online loans eat money you could have saved. See the true interest in <a href="/hiram/">Hiram</a>.</li>
<li><b>Save "extra" money.</b> 13th month, bonuses, loose change and gifts: put half into savings right away.</li>
</ol>
<h2 id="challenge">The 52-week ipon challenge</h2>
<p>In week 1, set aside ₱10. In week 2, ₱20. Add ₱10 each week up to ₱520 in week 52. The total after a year: <b>₱13,780</b>.</p>
<p>If the last months are hard (the biggest amounts land in December), reverse it: start at ₱520 and go down. Or pick the weeks you can manage, as long as you tick off each one.</p>
{CTA}
<h2 id="halimbawa">Examples</h2>
'''+T(['Situation','Method','Saved in a year'],[
 ['Liza, household helper, ₱7,000 a month','₱300 each payday, in a piggy bank, moved to a digital bank once it reaches ₱1,000','₱7,200'],
 ['Jun, construction worker, ₱755 a day (NCR)','₱50 per working day, 26 days a month','₱15,600'],
 ['Aling Nena, sari-sari store owner','₱100 from sales every day, kept apart from capital','₱36,500'],
 ['Student with an allowance','₱10 per school day (about 200 days)','₱2,000']])+'''
<p>These amounts are examples. The point: small amounts grow when they are regular.</p>
<h2 id="saan">Where to keep your savings</h2>
<ul>
<li><b>First: an emergency fund</b> in a digital bank or bank, PDIC-insured up to ₱1 million. Read the <a href="/guides/en/how-much-emergency-fund-philippines/">emergency fund guide</a>.</li>
<li><b>Once you have ₱500 a month you will not touch for 5 years:</b> Pag-IBIG MP2. The minimum is ₱500.</li>
<li><b>For goals with a date</b> (tuition in June, Christmas): savings or a time deposit, not MP2.</li>
</ul>
<h2 id="iwasan">Avoid these</h2>
<ul>
<li><b>"Investments" that guarantee to double your money.</b> Almost certainly a scam. Read the <a href="/guides/en/how-to-spot-an-investment-scam-philippines/">investment scam guide</a>.</li>
<li><b>Online paluwagan run by strangers.</b> The SEC has warned against some "online paluwagan" schemes.</li>
<li><b>Lending your savings to friends</b> if you cannot afford to lose the money.</li>
</ul>
''',
  'faq':[('How much should I save on a small salary?','Start with what you can keep doing, even ₱20 a day or ₱300 each payday. Once it becomes a habit, raise it little by little.'),
   ('How much does the 52-week ipon challenge save?','₱13,780 in a year if you start at ₱10 and add ₱10 each week up to ₱520.'),
   ('Is a piggy bank or a bank better?','A piggy bank is fine to start. Once it grows, a digital bank or bank is safer because it is PDIC-insured and pays a little interest.'),
   ('Can I join MP2 on a small income?','Yes, the minimum is ₱500. But build your emergency fund first, because MP2 has a 5-year term.')]}},
# ---------------------------------------------------------------- irregular income
{'grp':'ipon','tl_slug':'budget-kung-arawan-o-hindi-regular-ang-kita','en_slug':'budgeting-with-daily-or-irregular-income',
 'cta_href':'/guides/ihiwalay-ang-pera-ng-negosyo/','cta_btn':('Basahin ang gabay','Read the guide'),
 'refs':['bsp_ef','pdic','mp2_faq','crown','wage_dole'],
 'tl':{'title':'Paano mag-budget kung arawan o hindi regular ang kita',
  'desc':'Budget para sa tricycle driver, vendor, online seller, freelancer at may tindahan: budget mula sa pinakamababang buwan, araw-araw na hulog sa bayarin, buffer fund, at hiwalay na pera ng negosyo.',
  'lede':'Kapag pabago-bago ang kita, hindi gumagana ang karaniwang budget na batay sa isang sahod. Ang sikreto: mag-budget batay sa pinakamahinang buwan, at gamitin ang magagandang araw para punuin ang buffer.',
  'toc':[('problema','Bakit iba'),('hakbang','5 hakbang'),('halimbawa','Halimbawa'),('freelancer','Para sa freelancer'),('hulog','SSS, PhilHealth, Pag-IBIG')],
  'cta':'Kung may negosyo ka, basahin din kung paano ihiwalay ang pera ng negosyo sa pera ng bahay.',
  'body':'''<h2 id="problema">Bakit iba ang budget kapag arawan ang kita</h2>
<p>Sa may buwanang sahod, alam ang darating. Sa tricycle driver, vendor, online seller, construction worker na "no work, no pay," o freelancer, may araw na malakas at may araw na wala. Ang panganib: gumagastos tayo na parang laging malakas ang araw.</p>
<h2 id="hakbang">5 hakbang</h2>
<ol>
<li><b>Alamin ang pinakamababang buwan.</b> Tingnan ang kita sa nakaraang 3 hanggang 6 na buwan. Ang pinakamababa ang gagawing batayan ng budget.</li>
<li><b>Hatiin ang buwanang bayarin sa araw-araw.</b> Kung ₱3,000 ang upa, ₱100 kada araw ang itatabi. Kung ₱1,500 ang kuryente at tubig, ₱50 kada araw. Ilagay ito sa hiwalay na sobre o account bawat gabi.</li>
<li><b>Gumamit ng tatlong lalagyan:</b> (1) pang-araw-araw na gastos, (2) bayarin, (3) ipon at buffer. Sa bawat kita, punuin muna ang bayarin.</li>
<li><b>Bumuo ng buffer na isang buwang gastos.</b> Sa malalakas na araw, ilagay dito ang sobra. Sa mahihinang araw, dito kukuha. Kapag puno na, ilipat ang sobra sa emergency fund at ipon.</li>
<li><b>Ihiwalay ang pera ng negosyo.</b> Kung may tindahan ka o paninda, ang puhunan ay hindi pang-ulam. Bigyan ang sarili ng regular na "sahod" mula sa negosyo.</li>
</ol>
{CTA}
<h2 id="halimbawa">Halimbawa: si Mang Ben, tricycle driver</h2>
<p>Pagkatapos ng gas at boundary, ₱500 hanggang ₱1,000 ang naiuuwi niya kada araw. Sa nakaraang 6 na buwan, ₱13,000 ang pinakamababang buwan.</p>
'''+T(['Gastos','Kada buwan','Kada araw (÷ 30)'],[
 ['Upa','₱3,000','₱100'],['Kuryente at tubig','₱1,500','₱50'],['Pagkain','₱6,000','₱200'],
 ['Baon at gastos sa eskwela','₱1,500','₱50'],['SSS, PhilHealth at Pag-IBIG (voluntary)','₱1,000','₱34'],['Iba pa','₱0 hanggang ₱1,000','depende'],
 ['<b>Kabuuan na kailangan</b>','<b>₱13,000</b>','<b>₱434</b>']])+'''
<p>Ang kailangan niya ay mga ₱434 kada araw. Sa araw na ₱900 ang naiuwi, ₱434 ang para sa budget at ₱466 ang sa buffer. Sa araw na ₱300 lang, kukunin ang kulang sa buffer. Kapag may isang buwang gastos na ang buffer, ang sobra ay ipon na.</p>
<div class="warn"><b>Ingat sa "magandang buwan."</b> Ang Disyembre ay kadalasang malakas, pero sinusundan ng mahinang Enero. Huwag gastusin ang lahat ng sobra sa Disyembre.</div>
<h2 id="freelancer">Para sa freelancer at online seller na malakihan pero paminsan-minsan ang bayad</h2>
<ul>
<li>Ilagay ang lahat ng bayad sa isang "holding" account.</li>
<li>Mula roon, bigyan ang sarili ng parehong halaga bawat kinsenas, gaya ng empleyado.</li>
<li>Itabi ang bahagi para sa buwis kung rehistrado ka sa BIR, at para sa SSS, PhilHealth at Pag-IBIG.</li>
<li>Panatilihin ang 3 hanggang 6 na buwang gastos bilang emergency fund, mas mahaba kung kakaunti ang kliyente.</li>
</ul>
<h2 id="hulog">Huwag kalimutan ang SSS, PhilHealth at Pag-IBIG</h2>
<p>Walang employer na naghuhulog para sa iyo, kaya ikaw ang magbabayad bilang self-employed o voluntary member. Ito ang proteksyon mo sa ospital (PhilHealth), sa pagtanda at aksidente (SSS), at sa pabahay at ipon (Pag-IBIG). Isama ito sa budget na parang bayarin. Basahin ang <a href="/guides/sss-philhealth-pag-ibig-contribution/">gabay sa contribution</a> at ang <a href="/guides/philhealth-benefits-2026/">gabay sa PhilHealth benefits</a>.</p>
''',
  'faq':[('Paano mag-budget kung hindi pare-pareho ang kita?','Gamitin ang pinakamababang buwan sa nakaraang 3 hanggang 6 na buwan bilang batayan, hatiin ang bayarin sa araw-araw, at ilagay ang sobra sa malalakas na araw sa buffer fund.'),
   ('Gaano kalaki ang buffer fund?','Isang buwang gastos. Hiwalay pa ito sa emergency fund na 3 hanggang 6 na buwan.'),
   ('Kailangan ko bang maghulog sa SSS kung self-employed ako?','Oo, puwede kang maghulog bilang self-employed o voluntary member. Ito ang proteksyon mo sa pagkakasakit, aksidente at pagtanda.'),
   ('Paano kung may negosyo ako?','Ihiwalay ang puhunan at benta sa pera ng bahay, at bigyan ang sarili ng regular na sahod mula sa negosyo.')]},
 'en':{'title':'How to budget with a daily or irregular income',
  'desc':'Budgeting for tricycle drivers, vendors, online sellers, freelancers and store owners: budget from your lowest month, daily set-asides for bills, a buffer fund, and separate business money.',
  'lede':'When income changes from day to day, the usual salary-based budget does not work. The secret: budget on your weakest month, and use good days to fill a buffer.',
  'toc':[('problema','Why it is different'),('hakbang','5 steps'),('halimbawa','Example'),('freelancer','For freelancers'),('hulog','SSS, PhilHealth, Pag-IBIG')],
  'cta':'If you run a business, also read how to keep business money apart from household money.',
  'body':'''<h2 id="problema">Why budgeting is different on daily income</h2>
<p>With a monthly salary, you know what is coming. For a tricycle driver, vendor, online seller, "no work, no pay" construction worker or freelancer, some days are strong and some bring nothing. The danger: spending as if every day were a strong day.</p>
<h2 id="hakbang">5 steps</h2>
<ol>
<li><b>Find your lowest month.</b> Look at your income over the last 3 to 6 months. The lowest one is your budget base.</li>
<li><b>Turn monthly bills into daily amounts.</b> If rent is ₱3,000, set aside ₱100 a day. If electricity and water are ₱1,500, ₱50 a day. Put it in a separate envelope or account every night.</li>
<li><b>Use three containers:</b> (1) daily spending, (2) bills, (3) savings and buffer. From every income, fill bills first.</li>
<li><b>Build a buffer of one month\'s expenses.</b> On strong days, the extra goes here. On weak days, take from it. Once it is full, move extra to your emergency fund and savings.</li>
<li><b>Keep business money separate.</b> If you run a store or sell goods, your capital is not for groceries. Pay yourself a regular "salary" from the business.</li>
</ol>
{CTA}
<h2 id="halimbawa">Example: Mang Ben, tricycle driver</h2>
<p>After gas and boundary, he brings home ₱500 to ₱1,000 a day. In the last 6 months, his lowest month was ₱13,000.</p>
'''+T(['Expense','Per month','Per day (÷ 30)'],[
 ['Rent','₱3,000','₱100'],['Electricity and water','₱1,500','₱50'],['Food','₱6,000','₱200'],
 ['School allowance and costs','₱1,500','₱50'],['SSS, PhilHealth and Pag-IBIG (voluntary)','₱1,000','₱34'],['Other','₱0 to ₱1,000','varies'],
 ['<b>Total needed</b>','<b>₱13,000</b>','<b>₱434</b>']])+'''
<p>He needs about ₱434 a day. On a ₱900 day, ₱434 goes to the budget and ₱466 to the buffer. On a ₱300 day, the shortfall comes from the buffer. Once the buffer holds a month of expenses, the extra becomes savings.</p>
<div class="warn"><b>Watch out for "good months."</b> December is often strong, but a weak January follows. Do not spend all of December\'s extra.</div>
<h2 id="freelancer">For freelancers and online sellers paid in big but irregular amounts</h2>
<ul>
<li>Put every payment into one "holding" account.</li>
<li>From there, pay yourself the same amount each payday, like an employee.</li>
<li>Set aside a share for taxes if you are BIR-registered, and for SSS, PhilHealth and Pag-IBIG.</li>
<li>Keep 3 to 6 months of expenses as an emergency fund, longer if you have few clients.</li>
</ul>
<h2 id="hulog">Do not forget SSS, PhilHealth and Pag-IBIG</h2>
<p>No employer pays in for you, so you pay as a self-employed or voluntary member. This is your protection in the hospital (PhilHealth), in old age and accidents (SSS), and for housing and savings (Pag-IBIG). Budget for it like a bill. Read the <a href="/guides/en/sss-philhealth-pag-ibig-contributions-2026/">contributions guide</a> and the <a href="/guides/en/philhealth-benefits-2026-guide/">PhilHealth benefits guide</a>.</p>
''',
  'faq':[('How do I budget when my income changes?','Use your lowest month in the last 3 to 6 months as the base, turn bills into daily set-asides, and put the extra from strong days into a buffer fund.'),
   ('How big should the buffer be?','One month of expenses. It is separate from your 3- to 6-month emergency fund.'),
   ('Do I need to pay SSS if I am self-employed?','Yes, you can pay as a self-employed or voluntary member. It protects you in sickness, accidents and old age.'),
   ('What if I run a business?','Keep capital and sales apart from household money, and pay yourself a regular salary from the business.')]}},
# ---------------------------------------------------------------- budget rules
{'grp':'ipon','tl_slug':'50-30-20-at-iba-pang-paraan-ng-budget','en_slug':'50-30-20-budget-rule-philippines',
 'cta_href':'/sahod/','cta_btn':('Buksan ang Sahod','Open Sahod'),
 'refs':['crown','bsp_ef','mb_fined','infl_b30','wage_dole'],
 'tl':{'title':'50-30-20 at iba pang paraan ng budget: alin ang bagay sa iyo',
  'desc':'Paliwanag sa 50-30-20 budget rule at kung bakit mahirap ito sa maliit na sahod sa Pilipinas, kasama ang 80-10-10 (ikapu at ipon), 70-20-10, sobre method at zero-based budget, may halimbawa sa ₱18,300 na take-home.',
  'lede':'Ang 50-30-20 ang pinakasikat na budget rule, pero ginawa ito para sa mas mataas na kita. Kung halos lahat ng sahod mo ay napupunta sa pangangailangan, may ibang paraan na mas bagay.',
  'toc':[('5030','Ang 50-30-20'),('ihambing','Paghahambing'),('sobre','Sobre method'),('zero','Zero-based'),('pili','Alin ang pipiliin')],
  'cta':'Ilagay ang buwanang sahod mo sa Sahod para makita ang totoong take-home, bago hatiin sa budget.',
  'body':'''<h2 id="5030">Ang 50-30-20 rule</h2>
<p>Hatiin ang take-home pay sa tatlo: <b>50% pangangailangan</b> (upa, pagkain, kuryente, pamasahe, utang), <b>30% gusto</b> (kain sa labas, libangan, bagong gamit) at <b>20% ipon</b>.</p>
<p>Ang problema: sa maraming Pilipinong minimum wage o malapit dito, 70% hanggang 90% ng sahod ay napupunta na sa pangangailangan pa lang. Lalo na ngayong mataas ang presyo: 9.1% ang inflation para sa pinakamahirap na 30% ng pamilya noong Nobyembre 2026. Kaya huwag mahiya kung hindi kasya ang 50-30-20. Pumili ng paraang totoo sa sitwasyon mo.</p>
<h2 id="ihambing">Paghahambing gamit ang ₱18,300 na take-home</h2>
<p>₱18,300 ang take-home ng may ₱20,000 na basic salary pagkatapos ng SSS, PhilHealth at Pag-IBIG (ayon sa Sahod).</p>
'''+T(['Paraan','Pangangailangan at gastos','Gusto','Ipon','Ikapu o pagbibigay'],[
 ['50-30-20','₱9,150 (50%)','₱5,490 (30%)','₱3,660 (20%)','kasama sa "gusto" o "pangangailangan"'],
 ['70-20-10','₱12,810 (70%)','kasama sa 70%','₱3,660 (20%)','₱1,830 (10%) para sa pagbibigay o utang'],
 ['80-10-10','₱14,640 (80%)','kasama sa 80%','₱1,830 (10%)','₱1,830 (10%)']])+'''
<p>Ang <b>80-10-10</b> ay karaniwan sa maraming Kristiyano: unahin ang ikapu at ipon, saka mabuhay sa natitirang 80%. Ang <b>70-20-10</b> ay mainam kung may utang na gustong bayaran nang mabilis o malaking layunin sa pag-iipon.</p>
{CTA}
<h2 id="sobre">Sobre method</h2>
<p>Pagkasahod, hatiin ang cash sa mga sobre na may label: Upa, Pagkain, Pamasahe, Kuryente, Ipon, Ikapu. Kapag ubos na ang sobre, tapos na ang gastos doon hanggang susunod na sahod. Gumagana ito lalo na sa may cash na sahod o arawan. Sa digital bank, ang "stash" o "pockets" ang katumbas ng sobre.</p>
<h2 id="zero">Zero-based budget</h2>
<p>Bigyan ng trabaho ang bawat piso hanggang zero ang matira sa papel: halimbawa, ₱18,300 na take-home = ₱5,500 bahay + ₱5,000 pagkain + ₱2,000 pamasahe + ₱1,830 ikapu + ₱1,830 ipon + ₱1,000 utang + ₱1,140 iba pa. Mas matagal gawin, pero ito ang pinakamalinaw kung saan napupunta ang pera.</p>
<h2 id="pili">Alin ang pipiliin</h2>
'''+T(['Sitwasyon mo','Subukan'],[
 ['Regular ang sahod at may natitira pa pagkatapos ng pangangailangan','50-30-20'],
 ['Halos lahat ng sahod ay pangangailangan','80-10-10, at taasan ang ipon kapag tumaas ang sahod'],
 ['May mahal na utang (credit card, online loan)','70-20-10, ang 20% sa pagbayad ng utang muna'],
 ['Cash o arawan ang kita, madaling maubos','Sobre method'],
 ['Gustong malaman kung saan napupunta ang bawat piso','Zero-based budget']])+'''
<div class="tipb"><b>Tip:</b> Anumang paraan ang piliin, dalawang bagay ang laging nauuna pagkasahod: ang ipon at ang pinakamahalagang bayarin. Basahin din ang <a href="/guides/budget-ng-sahod-kada-kinsenas/">budget ng sahod kada kinsenas</a> at ang <a href="/guides/budget-kung-arawan-o-hindi-regular-ang-kita/">budget kung arawan ang kita</a>.</div>
''',
  'faq':[('Ano ang 50-30-20 budget rule?','50% ng take-home sa pangangailangan, 30% sa gusto, at 20% sa ipon.'),
   ('Bakit hindi kasya ang 50-30-20 sa sahod ko?','Ginawa ito para sa mas mataas na kita. Sa maraming Pilipino, higit 70% ng sahod ay pangangailangan na. Subukan ang 80-10-10 o 70-20-10.'),
   ('Ano ang 80-10-10?','10% sa ikapu o pagbibigay, 10% sa ipon, at 80% sa lahat ng gastos.'),
   ('Sa take-home o gross ba ibabatay ang budget?','Sa take-home, ang perang talagang natatanggap mo pagkatapos ng kaltas.')]},
 'en':{'title':'50-30-20 and other budget methods: which one fits you',
  'desc':'The 50-30-20 budget rule explained and why it is hard on a small Philippine salary, plus 80-10-10 (tithe and savings), 70-20-10, the envelope method and zero-based budgeting, with an example on ₱18,300 take-home pay.',
  'lede':'50-30-20 is the best-known budget rule, but it was made for higher incomes. If almost all your pay goes to needs, another method fits better.',
  'toc':[('5030','The 50-30-20 rule'),('ihambing','Comparison'),('sobre','Envelope method'),('zero','Zero-based'),('pili','Which to choose')],
  'cta':'Enter your monthly salary in Sahod to see your real take-home pay before you split it into a budget.',
  'body':'''<h2 id="5030">The 50-30-20 rule</h2>
<p>Split your take-home pay three ways: <b>50% needs</b> (rent, food, electricity, fares, debt), <b>30% wants</b> (eating out, entertainment, new things) and <b>20% savings</b>.</p>
<p>The problem: for many Filipinos on or near minimum wage, needs alone take 70% to 90% of pay. Even more so with high prices now: inflation for the poorest 30% of households was 9.1% in November 2026. So do not feel bad if 50-30-20 does not fit. Choose a method that is honest about your situation.</p>
<h2 id="ihambing">Comparison using ₱18,300 take-home pay</h2>
<p>₱18,300 is the take-home on a ₱20,000 basic salary after SSS, PhilHealth and Pag-IBIG (per Sahod).</p>
'''+T(['Method','Needs and spending','Wants','Savings','Tithe or giving'],[
 ['50-30-20','₱9,150 (50%)','₱5,490 (30%)','₱3,660 (20%)','inside "wants" or "needs"'],
 ['70-20-10','₱12,810 (70%)','inside the 70%','₱3,660 (20%)','₱1,830 (10%) for giving or debt'],
 ['80-10-10','₱14,640 (80%)','inside the 80%','₱1,830 (10%)','₱1,830 (10%)']])+'''
<p><b>80-10-10</b> is common among many Christians: tithe and savings first, then live on the remaining 80%. <b>70-20-10</b> works well if you want to pay off debt fast or have a big savings goal.</p>
{CTA}
<h2 id="sobre">The envelope method</h2>
<p>On payday, split your cash into labeled envelopes: Rent, Food, Fares, Electricity, Savings, Tithe. When an envelope is empty, spending on that stops until the next payday. It works especially well with cash or daily pay. In a digital bank, "stashes" or "pockets" are your envelopes.</p>
<h2 id="zero">Zero-based budget</h2>
<p>Give every peso a job until zero is left on paper: for example, ₱18,300 take-home = ₱5,500 housing + ₱5,000 food + ₱2,000 fares + ₱1,830 tithe + ₱1,830 savings + ₱1,000 debt + ₱1,140 other. It takes longer, but it shows most clearly where your money goes.</p>
<h2 id="pili">Which to choose</h2>
'''+T(['Your situation','Try'],[
 ['Regular salary with money left after needs','50-30-20'],
 ['Almost all of your pay goes to needs','80-10-10, and raise savings when your pay rises'],
 ['Expensive debt (credit card, online loan)','70-20-10, with the 20% going to debt first'],
 ['Cash or daily income that runs out fast','Envelope method'],
 ['You want to know where every peso goes','Zero-based budget']])+'''
<div class="tipb"><b>Tip:</b> Whatever method you choose, two things always come first on payday: savings and your most important bills. Also read <a href="/guides/en/semi-monthly-budget-tithe-and-savings/">budgeting every payday</a> and <a href="/guides/en/budgeting-with-daily-or-irregular-income/">budgeting with daily income</a>.</div>
''',
  'faq':[('What is the 50-30-20 budget rule?','50% of take-home pay for needs, 30% for wants, and 20% for savings.'),
   ('Why does 50-30-20 not fit my salary?','It was made for higher incomes. For many Filipinos, needs take more than 70% of pay. Try 80-10-10 or 70-20-10.'),
   ('What is 80-10-10?','10% for tithe or giving, 10% for savings, and 80% for all expenses.'),
   ('Should I budget on gross or take-home pay?','Take-home: the money you actually receive after deductions.')]}},
]
