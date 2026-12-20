# Paglaya sa utang (getting out of debt) guides, built by pera_gen.py. TL = Tagalog/Taglish, EN = English.
# Links to other guides are written {G:tagalog-slug} and turned into the Tagalog or English URL at the end of this file.
# Worked figures are recomputed by utang_check.py.
import re as _re
def T(head,rows):
    h='<div class="tw" tabindex="0"><table class="t"><thead><tr>'+''.join('<th>'+c+'</th>' for c in head)+'</tr></thead><tbody>'
    for r in rows: h+='<tr>'+''.join('<td>'+c+'</td>' for c in r)+'</tr>'
    return h+'</tbody></table></div>'

U=[
# ---------------------------------------------------------------- pillar
{'grp':'utang','date':'2026-12-21','tl_slug':'paano-maging-debt-free','en_slug':'how-to-become-debt-free-philippines',
 'cta_href':'/hiram/#plano','cta_btn':('Gumawa ng plano sa Hiram','Make a plan in Hiram'),
 'refs':['bsp_dp','consti','sec_mc18','bsp_1165','pi_mplform'],
 'tl':{'title':'Paano maging debt-free: 7 hakbang para makalaya sa utang',
  'desc':'Step-by-step na plano para makalaya sa utang: ilista ang lahat ng utang, itigil ang bagong utang, maliit na emergency fund, snowball o avalanche, dagdag na pambayad, at pakikipag-usap sa pinagkakautangan.',
  'lede':'Hindi ka nag-iisa. Maraming pamilyang Pilipino ang may utang sa credit card, online lending app, kamag-anak, tindahan at 5-6 nang sabay-sabay. Ang paglaya ay hindi nangyayari sa isang buwan, pero may malinaw na daan. Ito ang 7 hakbang.',
  'toc':[('senyales','Senyales na delikado na'),('hakbang','Ang 7 hakbang'),('halimbawa','Halimbawa: sina Rudy at Cora'),('gabay','Gabay sa bawat uri ng utang'),('loob','Pag-asa at disiplina')],
  'cta':'Ilagay ang lahat ng utang mo sa Plano sa pagbayad ng Hiram. Makikita mo kung kailan ka debt-free sa "pinakamahal muna" o "pinakamaliit muna". Libre, walang sign-up, at sa phone mo lang naka-save.',
  'body':'''<h2 id="senyales">Senyales na delikado na ang utang mo</h2>
<ul>
<li><b>Nangungutang ka para pambayad sa ibang utang.</b> Sa isang pag-aaral ng BSP, mga 10% ng may utang ang gumamit ng loan para bayaran ang ibang loan. Ito ang pinakamabilis na daan papasok sa bitag.</li>
<li><b>Minimum lang ang nababayaran mo sa credit card</b> buwan-buwan, at hindi bumababa ang balance.</li>
<li><b>Hindi mo alam ang kabuuan</b> ng lahat ng utang mo.</li>
<li><b>Kinukulang ang sahod</b> bago pa dumating ang susunod na sahod, kahit walang bagong gastos.</li>
<li><b>Nagtatago ka</b> sa tawag, text o sa mismong tao na pinagkakautangan mo.</li>
</ul>
<p>Kung may isa o higit pa rito, oras na para sa plano. Hindi ito kahihiyan. Ang mahalaga ay ang susunod mong gagawin.</p>
<h2 id="hakbang">Ang 7 hakbang para makalaya sa utang</h2>
<h3>1. Ilista ang lahat ng utang</h3>
<p>Isulat ang bawat isa: kanino, magkano pa ang natitira, magkano ang hulog, kailan ang due date, at magkano ang interes kada buwan. Isama ang lahat: credit card, online loan, SSS at Pag-IBIG loan, hulugang gamit, utang sa tindahan, sa kamag-anak, sa kaibigan at sa 5-6. Kung hindi mo alam ang tunay na interes ng isang loan, kuwentahin ito sa <a href="/hiram/">Hiram</a>.</p>
<h3>2. Huwag nang magdagdag ng bagong utang</h3>
<p>Hindi ka makakaahon sa hukay kung naghuhukay ka pa rin. Itago ang credit card (huwag dalhin sa labas), burahin ang lending apps sa phone, at huwag tumanggap ng "pre-approved" na alok. Ang tanging eksepsiyon ay kung papalitan mo ang mahal na utang ng mas murang utang, at basahin muna ang {G:debt-consolidation-pagsamahin-ang-utang|gabay sa debt consolidation}.</p>
<h3>3. Mag-ipon ng maliit na emergency fund</h3>
<p>Bago bilisan ang bayad, magtabi muna ng mga ₱5,000. Kapag may biglang gastos (gamot, sirang motor), may kukunin ka at hindi ka na uutang ulit. Pagkatapos ng utang, saka buuin ang buong {G:magkano-ang-emergency-fund|emergency fund na 3 hanggang 6 na buwang gastos}.</p>
<h3>4. Unahin ang pangangailangan at ang utang na may kapalit na mabigat</h3>
<p>Una ang pagkain, upa, kuryente, tubig, gamot at pamasahe papasok sa trabaho. Sumunod ang utang na may collateral (hulog sa motor o bahay, sangla) at ang may tseke, dahil puwedeng kunin ang ari-arian o kasuhan ka. Pagkatapos, ang iba pang utang. Kung mayroon kang ikapu o pagbibigay, isama ito sa budget nang malinaw. Tingnan ang {G:budget-ng-sahod-kada-kinsenas|budget kada kinsenas} o ang {G:budget-kung-arawan-o-hindi-regular-ang-kita|budget kung arawan ang kita}.</p>
<h3>5. Pumili ng paraan: snowball o avalanche</h3>
<p>Bayaran ang minimum sa lahat ng utang. Ang lahat ng sobra ay ibuhos sa iisang utang:</p>
<ul>
<li><b>Avalanche:</b> unahin ang may pinakamataas na interes. Pinakamura sa kabuuan.</li>
<li><b>Snowball:</b> unahin ang pinakamaliit na balance. Mabilis ang unang panalo, kaya mas madaling ituloy.</li>
</ul>
<p>Kapag bayad na ang isa, idagdag ang hulog nito sa susunod. Paliwanag at kuwenta sa {G:debt-snowball-vs-debt-avalanche|snowball vs avalanche}.</p>
{CTA}
<h3>6. Dagdagan ang pambayad</h3>
<ul>
<li><b>13th month pay at bonus:</b> ilagay ang malaking bahagi sa utang na pinakamahal. Alamin kung magkano ang sa iyo sa {G:paano-kuwentahin-ang-13th-month-pay|gabay sa 13th month pay}.</li>
<li><b>Ibenta ang hindi na ginagamit:</b> lumang cellphone, gamit ng bata na pinaglakihan na, sobrang appliance.</li>
<li><b>Sideline na walang puhunang inuutang:</b> extra shift, pagluluto para ibenta, pag-aayos, pagtuturo.</li>
<li><b>Bawasan ang tagas:</b> delivery, load na hindi promo, sigarilyo, sugal at e-sabong. Basahin ang {G:paano-mag-ipon-kahit-maliit-ang-kita|8 paraan ng pag-iipon} para sa ideya.</li>
</ul>
<h3>7. Kausapin ang pinagkakautangan bago ka ma-late</h3>
<p>Mas madaling humingi ng mas mahabang termino, mas maliit na hulog o tawad sa penalty <b>bago</b> ka lumiban sa bayad. Magbigay ng totoong halaga na kaya mo, at isulat ang anumang kasunduan. Kung hindi mo na talaga kaya, basahin ang {G:hindi-makabayad-ng-utang|ano ang gagawin kung hindi makabayad}. Tandaan: ayon sa Konstitusyon, walang makukulong dahil lang sa utang, at bawal ang pananakot at pamamahiya sa paniningil.</p>
<h2 id="halimbawa">Halimbawa: sina Rudy at Cora</h2>
<p>May apat na utang ang mag-asawa, kabuuang ₱85,000:</p>
'''+T(['Utang','Balance','Interes kada buwan','Minimum na hulog'],[
 ['Kay Tita Nena (walang interes)','₱6,000','0%','₱500'],
 ['Loan sa coop','₱20,000','1.5%','₱1,000'],
 ['Pag-IBIG Multi-Purpose Loan','₱24,000','1.4583%','₱1,200'],
 ['Credit card','₱35,000','3%','₱1,200']])+'''
<p>Kung minimum lang ang ibabayad nila (₱3,900 kada buwan), aabutin ng <b>71 buwan</b> (halos 6 na taon) bago mabayaran ang credit card, at mga <b>₱57,963</b> ang kabuuang interes. Nang bawasan nila ang delivery at load at magbenta ng kakanin tuwing Sabado, nakadagdag sila ng ₱1,600, kaya ₱5,500 kada buwan ang pambayad. Sa avalanche, debt-free sila sa <b>19 na buwan</b> at mga <b>₱17,264</b> lang ang interes. Mahigit ₱40,000 ang natipid nila at mahigit 4 na taon ang napaikli.</p>
<p class="note">Halimbawang kuwenta: interes kada buwan sa natitirang balance, walang bagong utang, at pareho ang hulog bawat buwan.</p>
<h2 id="gabay">Gabay sa bawat uri ng utang</h2>
<ul>
<li>Credit card: {G:paano-bayaran-ang-utang-sa-credit-card|paano bayaran ang utang sa credit card}</li>
<li>Online lending apps: {G:paano-makaalis-sa-utang-sa-online-loan|paano makaalis sa utang sa online loan} at {G:hinaharass-ng-online-lending-app|kung hinaharass ka}</li>
<li>5-6: {G:5-6-tunay-na-interes|magkano talaga ang interes ng 5-6}</li>
<li>Kamag-anak at kaibigan: {G:utang-sa-kamag-anak-at-kaibigan|utang sa kamag-anak at kaibigan}</li>
<li>Maraming utang na gustong pagsamahin: {G:debt-consolidation-pagsamahin-ang-utang|debt consolidation}</li>
<li>Kung kailangang mangutang ulit: {G:saan-pinakamura-mangutang|saan pinakamura mangutang}</li>
<li>Pagkatapos ng utang: {G:credit-report-at-credit-score-cic|ayusin ang credit record} at {G:paano-hindi-na-bumalik-sa-utang|huwag nang bumalik sa utang}</li>
</ul>
<h2 id="loob">Pag-asa at disiplina</h2>
<p>Isulat ang petsa kung kailan ka magiging debt-free ayon sa plano, at idikit sa ref o gawing wallpaper ng phone. Ipagdiwang ang bawat utang na natapos, kahit simpleng hapunan sa bahay. Kung may asawa ka, gawin ninyo itong magkasama: iisang listahan, iisang plano, walang lihim na utang. At kung mabigat na sa loob, kausapin ang taong pinagkakatiwalaan mo. Ang utang ay problema sa pera, hindi sukatan ng pagkatao mo.</p>
''',
  'faq':[('Ano ang unang hakbang para maging debt-free?','Ilista ang lahat ng utang: kanino, magkano pa, magkano ang hulog, kailan due, at magkano ang interes. Hindi mo mababayaran ang hindi mo alam.'),
   ('Alin ang uunahin, ipon o bayad sa utang?','Mag-ipon muna ng maliit na emergency fund, mga ₱5,000, para hindi na mangutang ulit sa susunod na biglang gastos. Pagkatapos, ibuhos ang sobra sa utang.'),
   ('Alin ang unang babayaran kung marami ang utang?','Bayaran ang minimum sa lahat. Ang sobra, ilagay sa utang na may pinakamataas na interes (avalanche) o sa pinakamaliit na balance (snowball).'),
   ('Makukulong ba ako kung hindi ako makabayad ng utang?','Ayon sa Konstitusyon, walang makukulong dahil lang sa utang. Iba ang usapan kung may tumalbog na tseke o may panloloko. Puwede ka pa ring kasuhan para pagbayarin.'),
   ('Gaano katagal bago maging debt-free?','Depende sa laki ng utang at sa dagdag na kaya mong ibayad. Sa halimbawa sa gabay na ito, ang ₱1,600 na dagdag kada buwan ay nagpaikli ng bayaran mula halos 6 na taon papuntang 19 na buwan.')]},
 'en':{'title':'How to become debt-free: 7 steps out of debt',
  'desc':'A step-by-step plan to get out of debt in the Philippines: list every debt, stop new borrowing, a small emergency fund, snowball or avalanche, more money for payments, and talking to lenders.',
  'lede':'You are not alone. Many Filipino families owe a credit card, online lending apps, relatives, the corner store and a 5-6 lender all at once. Getting free does not happen in a month, but there is a clear path. Here are the 7 steps.',
  'toc':[('senyales','Warning signs'),('hakbang','The 7 steps'),('halimbawa','Example: Rudy and Cora'),('gabay','Guides for each kind of debt'),('loob','Hope and discipline')],
  'cta':'Enter all your debts in Hiram\'s payoff plan. You will see when you become debt-free paying "most expensive first" or "smallest first". Free, no sign-up, and saved only on your phone.',
  'body':'''<h2 id="senyales">Warning signs that your debt is dangerous</h2>
<ul>
<li><b>You borrow to pay other debts.</b> In a BSP study, about 10% of borrowers used one loan to pay another. It is the fastest way into the trap.</li>
<li><b>You only pay the minimum on your credit card</b> every month, and the balance does not go down.</li>
<li><b>You do not know the total</b> of everything you owe.</li>
<li><b>Your pay runs out</b> before the next payday, even without new expenses.</li>
<li><b>You hide</b> from calls, texts or the person you owe.</li>
</ul>
<p>If one or more of these is true, it is time for a plan. It is nothing to be ashamed of. What matters is what you do next.</p>
<h2 id="hakbang">The 7 steps out of debt</h2>
<h3>1. List every debt</h3>
<p>Write down each one: who you owe, how much is left, the payment, the due date, and the monthly interest. Include everything: credit cards, online loans, SSS and Pag-IBIG loans, installment purchases, store credit, relatives, friends and 5-6. If you do not know a loan\'s true interest, compute it in <a href="/hiram/">Hiram</a>.</p>
<h3>2. Stop adding new debt</h3>
<p>You cannot climb out of a hole while you keep digging. Put the credit card away (do not carry it), delete lending apps from your phone, and turn down "pre-approved" offers. The only exception is replacing expensive debt with cheaper debt; read the {G:debt-consolidation-pagsamahin-ang-utang|debt consolidation guide} first.</p>
<h3>3. Save a small emergency fund</h3>
<p>Before speeding up payments, set aside about ₱5,000. When something comes up (medicine, a broken motorcycle), you have money to use and do not borrow again. After the debt, build the full {G:magkano-ang-emergency-fund|emergency fund of 3 to 6 months of expenses}.</p>
<h3>4. Put needs and high-consequence debts first</h3>
<p>Food, rent, electricity, water, medicine and fare to work come first. Next are debts with collateral (motorcycle or home payments, pawned items) and debts backed by checks, because you can lose the property or face a case. Then everything else. If you tithe or give, put it in the budget clearly. See the {G:budget-ng-sahod-kada-kinsenas|semi-monthly budget} or the {G:budget-kung-arawan-o-hindi-regular-ang-kita|budget for daily income}.</p>
<h3>5. Pick a method: snowball or avalanche</h3>
<p>Pay the minimum on every debt. Put everything extra on one debt:</p>
<ul>
<li><b>Avalanche:</b> highest interest first. Cheapest overall.</li>
<li><b>Snowball:</b> smallest balance first. The first win comes fast, so it is easier to keep going.</li>
</ul>
<p>When one is paid, add its payment to the next. Explanation and numbers in {G:debt-snowball-vs-debt-avalanche|snowball vs avalanche}.</p>
{CTA}
<h3>6. Find more money for payments</h3>
<ul>
<li><b>13th month pay and bonuses:</b> put a big part on the most expensive debt. Check how much yours is in the {G:paano-kuwentahin-ang-13th-month-pay|13th month pay guide}.</li>
<li><b>Sell what you no longer use:</b> an old phone, outgrown children\'s things, an extra appliance.</li>
<li><b>Side income that needs no borrowed capital:</b> extra shifts, cooking to sell, repairs, tutoring.</li>
<li><b>Plug leaks:</b> delivery, non-promo load, cigarettes, gambling and e-sabong. Read the {G:paano-mag-ipon-kahit-maliit-ang-kita|8 ways to save} for ideas.</li>
</ul>
<h3>7. Talk to lenders before you fall behind</h3>
<p>It is easier to ask for a longer term, a smaller payment or a waived penalty <b>before</b> you miss a payment. Offer a real amount you can afford, and put any agreement in writing. If you truly cannot pay, read {G:hindi-makabayad-ng-utang|what to do if you cannot pay}. Remember: under the Constitution, no one goes to jail just for a debt, and threats and shaming are not allowed in collection.</p>
<h2 id="halimbawa">Example: Rudy and Cora</h2>
<p>The couple has four debts, ₱85,000 in all:</p>
'''+T(['Debt','Balance','Monthly interest','Minimum payment'],[
 ['Tita Nena (no interest)','₱6,000','0%','₱500'],
 ['Cooperative loan','₱20,000','1.5%','₱1,000'],
 ['Pag-IBIG Multi-Purpose Loan','₱24,000','1.4583%','₱1,200'],
 ['Credit card','₱35,000','3%','₱1,200']])+'''
<p>Paying only the minimums (₱3,900 a month), the credit card takes <b>71 months</b> (almost 6 years) and total interest is about <b>₱57,963</b>. By cutting delivery and load and selling kakanin on Saturdays, they found an extra ₱1,600, so they pay ₱5,500 a month. With the avalanche, they are debt-free in <b>19 months</b> and pay only about <b>₱17,264</b> in interest. They save over ₱40,000 and more than 4 years.</p>
<p class="note">Example computation: monthly interest on the remaining balance, no new debt, same payment every month.</p>
<h2 id="gabay">Guides for each kind of debt</h2>
<ul>
<li>Credit cards: {G:paano-bayaran-ang-utang-sa-credit-card|how to pay off credit card debt}</li>
<li>Online lending apps: {G:paano-makaalis-sa-utang-sa-online-loan|getting out of online loan debt} and {G:hinaharass-ng-online-lending-app|if you are being harassed}</li>
<li>5-6: {G:5-6-tunay-na-interes|the true interest of 5-6}</li>
<li>Relatives and friends: {G:utang-sa-kamag-anak-at-kaibigan|borrowing from family and friends}</li>
<li>Many debts you want to combine: {G:debt-consolidation-pagsamahin-ang-utang|debt consolidation}</li>
<li>If you must borrow again: {G:saan-pinakamura-mangutang|the cheapest way to borrow}</li>
<li>After the debt: {G:credit-report-at-credit-score-cic|fix your credit record} and {G:paano-hindi-na-bumalik-sa-utang|stay out of debt}</li>
</ul>
<h2 id="loob">Hope and discipline</h2>
<p>Write the date you will be debt-free under your plan, and stick it on the fridge or make it your phone wallpaper. Celebrate every debt you finish, even with a simple dinner at home. If you are married, do it together: one list, one plan, no secret debts. And if it weighs on you, talk to someone you trust. Debt is a money problem, not a measure of who you are.</p>
''',
  'faq':[('What is the first step to becoming debt-free?','List every debt: who you owe, how much is left, the payment, the due date and the interest. You cannot pay off what you do not know.'),
   ('Which comes first, savings or paying debt?','Save a small emergency fund first, about ₱5,000, so the next surprise expense does not push you into new debt. Then put everything extra on your debts.'),
   ('Which debt should I pay first if I have many?','Pay the minimum on all of them. Put the extra on the debt with the highest interest (avalanche) or the smallest balance (snowball).'),
   ('Can I go to jail if I cannot pay my debt?','Under the Constitution, no one is imprisoned just for a debt. It is different if a check bounced or there was fraud. You can still be sued to make you pay.'),
   ('How long does it take to become debt-free?','It depends on how much you owe and how much extra you can pay. In this guide\'s example, an extra ₱1,600 a month cut the payoff from almost 6 years to 19 months.')]}},
# ---------------------------------------------------------------- snowball vs avalanche
{'grp':'utang','date':'2026-12-21','tl_slug':'debt-snowball-vs-debt-avalanche','en_slug':'debt-snowball-vs-avalanche-philippines',
 'cta_href':'/hiram/#plano','cta_btn':('Buksan ang Plano sa pagbayad','Open the payoff plan'),
 'refs':['bsp_1165','pi_mplform','sss_sl'],
 'tl':{'title':'Debt snowball vs debt avalanche: alin ang unang babayaran (may kuwenta)',
  'desc':'Snowball (pinakamaliit muna) o avalanche (pinakamahal muna)? Paano gawin ang bawat isa, buong kuwenta para sa pamilyang may 4 na utang, at kailan mas bagay ang bawat paraan.',
  'lede':'Kapag marami ang utang, ang tanong ay laging "alin ang uunahin?" Dalawa ang kilalang sagot: snowball at avalanche. Pareho silang gumagana. Ang pagkakaiba ay kung ano ang mas mahalaga sa iyo: mas maliit na interes o mas mabilis na unang panalo.',
  'toc':[('paano','Paano ito gumagana'),('kuwenta','Ang kuwenta'),('alin','Alin ang pipiliin'),('tips','Mga tip para hindi bumigay')],
  'cta':'Ilagay ang mga utang mo sa Plano sa pagbayad ng Hiram at piliin ang "pinakamahal muna" o "pinakamaliit muna". Makikita mo agad kung ilang buwan at magkano ang interes.',
  'body':'''<h2 id="paano">Paano ito gumagana</h2>
<p>Pareho ang simula ng dalawang paraan:</p>
<ol>
<li>Ilista ang lahat ng utang, kasama ang balance, interes kada buwan at minimum na hulog.</li>
<li>Alamin ang kabuuang kaya mong ibayad kada buwan. Dapat higit ito sa kabuuan ng mga minimum.</li>
<li>Bayaran ang minimum sa <b>lahat</b> ng utang, para walang ma-late.</li>
<li>Ang <b>sobra</b> ay ibuhos sa iisang target na utang.</li>
<li>Kapag bayad na ang target, idagdag ang buong hulog nito sa susunod na target. Lumalaki ang pambayad, parang bolang niyebe na gumugulong.</li>
</ol>
<p>Ang pagkakaiba ay kung alin ang target:</p>
'''+T(['','Snowball','Avalanche'],[
 ['Unang target','Pinakamaliit na balance','Pinakamataas na interes kada buwan'],
 ['Lakas','Mabilis ang unang panalo; mas kaunting utang na iniisip','Pinakamaliit ang kabuuang interes; kadalasang mas maagang matapos'],
 ['Hina','Mas malaki ang interes kung maliit pero mura ang inuuna','Puwedeng matagal bago ang unang panalo kung malaki ang pinakamahal na utang']])+'''
<h2 id="kuwenta">Ang kuwenta: sina Rudy at Cora</h2>
<p>Apat na utang, ₱85,000 lahat. ₱3,900 ang kabuuang minimum, at ₱5,500 ang kaya nilang ibayad kada buwan, kaya ₱1,600 ang sobra.</p>
'''+T(['Utang','Balance','Interes kada buwan','Minimum'],[
 ['Kay Tita Nena','₱6,000','0%','₱500'],
 ['Loan sa coop','₱20,000','1.5%','₱1,000'],
 ['Pag-IBIG MPL','₱24,000','1.4583%','₱1,200'],
 ['Credit card','₱35,000','3%','₱1,200']])+'''
<p><b>Snowball</b> (Tita Nena → coop → Pag-IBIG → credit card): bayad si Tita Nena sa <b>ika-3 buwan</b>, ang coop sa ika-9, ang Pag-IBIG sa ika-13, at ang credit card sa ika-20.</p>
<p><b>Avalanche</b> (credit card → coop → Pag-IBIG → Tita Nena): bayad ang credit card sa <b>ika-16 na buwan</b>, si Tita Nena sa ika-12 (sa minimum lang), ang coop sa ika-18, at ang Pag-IBIG sa ika-19.</p>
'''+T(['Paraan','Debt-free sa','Kabuuang interes','Unang utang na natapos'],[
 ['Minimum lang (₱3,900)','71 buwan','₱57,963','Ika-12 buwan'],
 ['Snowball (₱5,500)','20 buwan','₱21,973','Ika-3 buwan'],
 ['Avalanche (₱5,500)','19 na buwan','₱17,264','Ika-12 buwan']])+'''
<p>Sa halimbawang ito, mas mura ang avalanche nang mga ₱4,700 at mas maaga nang isang buwan. Pero ang tunay na panalo ay ang <b>₱1,600 na dagdag</b>: kahit alin ang piliin, mahigit 4 na taon ang napaikli at mahigit ₱35,000 ang natipid kumpara sa minimum lang.</p>
<p class="note">Halimbawang kuwenta: interes kada buwan sa natitirang balance, walang bagong utang, pareho ang ₱5,500 bawat buwan. Sa totoong buhay, ang hulog sa Pag-IBIG ay karaniwang kinakaltas sa sahod; tanungin ang Pag-IBIG bago magbayad nang mas maaga.</p>
{CTA}
<h2 id="alin">Alin ang pipiliin</h2>
<ul>
<li><b>Piliin ang avalanche</b> kung disiplinado ka at malaki ang agwat ng interes, halimbawa may credit card (3% kada buwan), online loan o 5-6 kasama ng murang utang gaya ng SSS o Pag-IBIG.</li>
<li><b>Piliin ang snowball</b> kung marami kang maliliit na utang na nakakapagod isipin, o kung sumuko ka na dati. Ang mabilis na panalo ay nagbibigay ng lakas na ituloy.</li>
<li><b>Halo (hybrid):</b> tapusin muna ang isa o dalawang napakaliit na utang para gumaan ang loob, saka lumipat sa avalanche.</li>
<li><b>Eksepsiyon sa dalawa:</b> unahin ang utang na may mabigat na kapalit kahit hindi ito ang target, gaya ng may collateral, may tseke, o utang na sumisira sa relasyon sa pamilya. Basahin ang {G:utang-sa-kamag-anak-at-kaibigan|gabay sa utang sa kamag-anak}.</li>
</ul>
<p>Para sa online lending apps na may maikling termino at flat na bayad, tingnan ang {G:paano-makaalis-sa-utang-sa-online-loan|plano para sa online loan}, dahil iba ang galaw ng interes at multa roon.</p>
<h2 id="tips">Mga tip para hindi bumigay</h2>
<ul>
<li>Gumawa ng chart sa papel at kulayan ang bawat ₱1,000 na nabayaran.</li>
<li>Huwag bawasan ang hulog kapag may natapos na utang. Ilipat ito sa susunod.</li>
<li>Kung may dumating na dagdag na pera (13th month, bonus, regalo), ilagay sa target na utang.</li>
<li>Kapag may biglang gastos, gamitin ang maliit na {G:magkano-ang-emergency-fund|emergency fund}, hindi ang credit card.</li>
<li>Balikan ang plano kada buwan. Mas mabuti ang maliit na pagbabago kaysa tuluyang pagtigil.</li>
</ul>
''',
  'faq':[('Ano ang debt snowball?','Paraan ng pagbayad ng utang kung saan minimum ang binabayaran sa lahat, at ang sobra ay inilalagay sa pinakamaliit na balance muna. Kapag tapos na ito, ang hulog nito ay idinadagdag sa susunod.'),
   ('Ano ang debt avalanche?','Pareho sa snowball, pero ang sobra ay inilalagay sa utang na may pinakamataas na interes muna. Ito ang pinakamura sa kabuuang interes.'),
   ('Alin ang mas mabuti, snowball o avalanche?','Mas mura ang avalanche, pero mas madaling ituloy ang snowball dahil mabilis ang unang panalo. Ang pinakamahalaga ay ang dagdag na ibinabayad mo bawat buwan at ang hindi pagdagdag ng bagong utang.'),
   ('Paano kung walang sobra pagkatapos ng minimum?','Hanapin muna ang dagdag: bawasan ang tagas, ibenta ang hindi ginagamit, o maghanap ng sideline. Kung kulang pa rin para sa minimum, kausapin ang pinagkakautangan para sa mas mahabang termino.')]},
 'en':{'title':'Debt snowball vs debt avalanche: which debt to pay first (with numbers)',
  'desc':'Snowball (smallest first) or avalanche (most expensive first)? How each works, a full computation for a family with 4 debts in the Philippines, and when each method fits.',
  'lede':'When you have many debts, the question is always "which one first?" There are two well-known answers: the snowball and the avalanche. Both work. The difference is what matters more to you: less interest or a faster first win.',
  'toc':[('paano','How it works'),('kuwenta','The numbers'),('alin','Which one to pick'),('tips','Tips to keep going')],
  'cta':'Enter your debts in Hiram\'s payoff plan and choose "most expensive first" or "smallest first". You will see right away how many months it takes and how much interest you pay.',
  'body':'''<h2 id="paano">How it works</h2>
<p>Both methods start the same way:</p>
<ol>
<li>List every debt with its balance, monthly interest and minimum payment.</li>
<li>Work out the total you can pay each month. It must be more than the sum of the minimums.</li>
<li>Pay the minimum on <b>every</b> debt, so nothing goes late.</li>
<li>Put the <b>extra</b> on one target debt.</li>
<li>When the target is paid, add its whole payment to the next target. The payment grows, like a rolling snowball.</li>
</ol>
<p>The difference is which debt is the target:</p>
'''+T(['','Snowball','Avalanche'],[
 ['First target','Smallest balance','Highest monthly interest'],
 ['Strength','Fast first win; fewer debts to think about','Least total interest; often finishes sooner'],
 ['Weakness','More interest if a small but cheap debt goes first','The first win can take long if the most expensive debt is big']])+'''
<h2 id="kuwenta">The numbers: Rudy and Cora</h2>
<p>Four debts, ₱85,000 in all. The minimums add up to ₱3,900, and they can pay ₱5,500 a month, so the extra is ₱1,600.</p>
'''+T(['Debt','Balance','Monthly interest','Minimum'],[
 ['Tita Nena','₱6,000','0%','₱500'],
 ['Cooperative loan','₱20,000','1.5%','₱1,000'],
 ['Pag-IBIG MPL','₱24,000','1.4583%','₱1,200'],
 ['Credit card','₱35,000','3%','₱1,200']])+'''
<p><b>Snowball</b> (Tita Nena → coop → Pag-IBIG → credit card): Tita Nena is paid in <b>month 3</b>, the coop in month 9, Pag-IBIG in month 13 and the credit card in month 20.</p>
<p><b>Avalanche</b> (credit card → coop → Pag-IBIG → Tita Nena): the credit card is paid in <b>month 16</b>, Tita Nena in month 12 (minimums only), the coop in month 18 and Pag-IBIG in month 19.</p>
'''+T(['Method','Debt-free in','Total interest','First debt finished'],[
 ['Minimums only (₱3,900)','71 months','₱57,963','Month 12'],
 ['Snowball (₱5,500)','20 months','₱21,973','Month 3'],
 ['Avalanche (₱5,500)','19 months','₱17,264','Month 12']])+'''
<p>In this example the avalanche is about ₱4,700 cheaper and one month faster. But the real win is the <b>extra ₱1,600</b>: whichever method they pick, they cut more than 4 years and save over ₱35,000 compared with minimums only.</p>
<p class="note">Example computation: monthly interest on the remaining balance, no new debt, the same ₱5,500 every month. In real life Pag-IBIG payments are usually deducted from salary; ask Pag-IBIG before paying ahead.</p>
{CTA}
<h2 id="alin">Which one to pick</h2>
<ul>
<li><b>Pick the avalanche</b> if you are disciplined and the interest rates are far apart, for example a credit card (3% a month), an online loan or 5-6 alongside cheap debt like SSS or Pag-IBIG.</li>
<li><b>Pick the snowball</b> if you have many small debts that wear you out, or you gave up before. Quick wins give you the strength to continue.</li>
<li><b>Hybrid:</b> finish one or two tiny debts first for relief, then switch to the avalanche.</li>
<li><b>The exception to both:</b> put high-consequence debts first even if they are not the target, such as debts with collateral, debts backed by checks, or a debt that is hurting a family relationship. Read the {G:utang-sa-kamag-anak-at-kaibigan|guide on owing family}.</li>
</ul>
<p>For online lending apps with short terms and flat fees, see the {G:paano-makaalis-sa-utang-sa-online-loan|online loan plan}, because interest and penalties behave differently there.</p>
<h2 id="tips">Tips to keep going</h2>
<ul>
<li>Draw a chart on paper and color in every ₱1,000 you pay.</li>
<li>Do not lower your total payment when a debt is finished. Move it to the next one.</li>
<li>When extra money comes (13th month, bonus, gifts), put it on the target debt.</li>
<li>When something unexpected comes up, use your small {G:magkano-ang-emergency-fund|emergency fund}, not the credit card.</li>
<li>Review the plan every month. A small change beats giving up.</li>
</ul>
''',
  'faq':[('What is the debt snowball?','A way to pay debts where you pay the minimum on all of them and put the extra on the smallest balance first. When it is paid, its payment is added to the next one.'),
   ('What is the debt avalanche?','The same as the snowball, but the extra goes to the debt with the highest interest first. It costs the least total interest.'),
   ('Which is better, snowball or avalanche?','The avalanche is cheaper, but the snowball is easier to stick with because the first win comes fast. What matters most is the extra you pay each month and not adding new debt.'),
   ('What if nothing is left after the minimums?','Find the extra first: plug leaks, sell what you do not use, or find side income. If you still cannot cover the minimums, ask lenders for a longer term.')]}},
# ---------------------------------------------------------------- credit card
{'grp':'utang','date':'2026-12-21','tl_slug':'paano-bayaran-ang-utang-sa-credit-card','en_slug':'how-to-pay-off-credit-card-debt-philippines',
 'cta_href':'/hiram/','cta_btn':('Buksan ang Hiram','Open Hiram'),
 'refs':['bsp_1165','bsp_1242','bdo_mad','sb_mad','cc_fees','idrp_gma','idrp_mm','consol_mm','consti','ra11765'],
 'tl':{'title':'Paano bayaran ang utang sa credit card: ang bitag ng minimum at paano makaalis',
  'desc':'Bakit hindi bumababa ang utang sa credit card kapag minimum lang ang bayad, ang 3% na cap ng BSP, installment at balance conversion, IDRP, at step-by-step na plano para matapos ang utang.',
  'lede':'Ang credit card ay hindi masama kung buo ang bayad tuwing due date. Ang problema ay ang minimum amount due. Mukhang maliit at kaya, pero halos interes lang ang binabayaran nito. Narito kung bakit, at paano makakaalis.',
  'toc':[('interes','Paano gumagana ang interes'),('minimum','Ang bitag ng minimum'),('plano','Plano para matapos'),('opsyon','Installment, balance transfer at IDRP'),('iwasan','Iwasan')],
  'cta':'Kuwentahin sa Hiram ang tunay na gastos ng installment o loan na pambayad sa card, at ilagay ang card sa Plano sa pagbayad para makita kung kailan ito matatapos.',
  'body':'''<h2 id="interes">Paano gumagana ang interes ng credit card</h2>
<ul>
<li><b>Kung buo ang bayad bago ang due date,</b> karaniwang walang interes ang mga binili mo.</li>
<li><b>Kung kulang ang bayad,</b> may interes ang natitirang balance. Ayon sa BSP, hanggang <b>3% kada buwan</b> (36% kada taon) ang puwedeng singilin sa utang sa credit card. Pinanatili ito ng BSP Circular 1242 noong Nobyembre 2026.</li>
<li><b>Late payment fee:</b> sa maraming bangko, isang takdang halaga o ang hindi nabayarang minimum, alinman ang mas mababa.</li>
<li><b>Cash advance:</b> may processing fee na hanggang ₱300 bawat withdrawal, at karaniwang may interes na mula sa araw ng pag-withdraw.</li>
</ul>
<h2 id="minimum">Ang bitag ng minimum</h2>
<p>Sa ilang bangko, ang minimum amount due ay 3% ng balance o ₱850, alinman ang mas malaki (may ibang bangko na ₱500). Tingnan ang halimbawa: utang na <b>₱50,000</b> sa 3% kada buwan, at wala nang bagong gastos sa card.</p>
<ul>
<li>Interes sa unang buwan: ₱1,500. Minimum na bayad: <b>₱1,545</b>. Ang bumawas sa utang: <b>₱45 lang</b>.</li>
</ul>
'''+T(['Bayad kada buwan','Matatapos sa','Kabuuang interes'],[
 ['Minimum lang (3% o ₱850)','784 na buwan (mga 65 taon)','₱823,907'],
 ['Takdang ₱2,500','31 buwan','₱27,497'],
 ['Takdang ₱5,000','13 buwan','₱10,338']])+'''
<p>Hindi typo ang 65 taon. Kapag minimum lang, halos kapareho ng interes ang bayad, kaya halos hindi gumagalaw ang utang. Ang sikreto ay <b>takdang halaga</b> na hindi bumababa kahit lumiliit ang minimum.</p>
<p class="note">Halimbawang kuwenta: 3% kada buwan sa buong balance, walang bagong gastos, fees at multa. Iba-iba ang formula ng minimum sa bawat bangko; tingnan ang statement mo.</p>
<h2 id="plano">Plano para matapos ang utang sa card</h2>
<ol>
<li><b>Itigil ang paggamit ng card.</b> Alisin sa wallet at sa naka-save na card sa shopping apps. Huwag munang i-cancel kung may installment pa; tanungin muna ang bangko.</li>
<li><b>Alamin ang totoong balance</b> sa pinakabagong statement, kasama ang installment na hindi pa naka-bill.</li>
<li><b>Magtakda ng halagang hindi bababa</b> buwan-buwan, mas malaki sa minimum. Gawin itong auto-debit kung kaya.</li>
<li><b>Magbayad bago ang due date</b> para iwas late fee. Kung may sobrang pera bago ang statement date, ibayad agad para mas maliit ang interes.</li>
<li><b>Kung marami kang card,</b> gamitin ang {G:debt-snowball-vs-debt-avalanche|snowball o avalanche}. Sa avalanche, unahin ang may pinakamataas na rate (karaniwang cash advance).</li>
<li><b>Ilagay ang 13th month at bonus</b> sa card na pinakamahal.</li>
</ol>
{CTA}
<h2 id="opsyon">Installment, balance transfer at IDRP</h2>
'''+T(['Opsyon','Paano','Bantayan'],[
 ['Balance o installment conversion','Ginagawang hulugan ang balance, may add-on rate na hanggang 1.5% kada buwan (BSP Circular 1242).','Ang 1.5% add-on sa 12 buwan ay mga 2.64% kada buwan kapag kinuwenta nang tama, mas mura pa rin sa 3%. May processing fee at pre-termination fee.'],
 ['Balance transfer','Ililipat ang utang sa ibang card na may promo rate.','Huwag gamitin ang lumang card pagkatapos. Alamin ang rate kapag natapos ang promo.'],
 ['Personal o salary loan, SSS, Pag-IBIG','Uutang sa mas mura para bayaran ang card.','Gawin lang kung mas mura ang tunay na interes at hindi ka na gagamit ng card. Basahin ang {G:debt-consolidation-pagsamahin-ang-utang|debt consolidation}.'],
 ['Interbank Debt Relief Program (IDRP)','Programa ng BSP at Credit Card Association of the Philippines para pagsamahin at i-restructure ang utang sa card ng iba\'t ibang bangko.','Para sa may utang sa card ng hindi bababa sa dalawang kasaling bangko. Karaniwang isasara ang cards. Magtanong sa bangko mo.'],
 ['Restructuring sa iisang bangko','Hihingi ng mas mahabang hulugan o tawad sa penalty.','Isulat ang kasunduan. Magtanong bago ka pa ma-late.']])+'''
<h2 id="iwasan">Iwasan</h2>
<ul>
<li><b>Cash advance para bayaran ang card.</b> Dagdag na fee at interes ito sa parehong utang.</li>
<li><b>Online loan para bayaran ang card.</b> Mas mahal ang karamihan sa online loan. Kuwentahin muna sa <a href="/hiram/">Hiram</a>.</li>
<li><b>"Debt fixer" na humihingi ng bayad bago tumulong.</b> Makipag-usap nang direkta sa bangko.</li>
<li><b>Pagtatago.</b> Walang makukulong dahil lang sa utang, pero lalaki ang penalty, puwede kang kasuhan para pagbayarin, at masisira ang credit record mo. Basahin ang {G:hindi-makabayad-ng-utang|ano ang gagawin kung hindi makabayad}.</li>
</ul>
<p>Kapag tapos na, puwedeng gamitin ulit ang card basta buo ang bayad buwan-buwan. Kung hindi mo pa kaya iyon, mas mabuting itabi muna. Basahin ang {G:paano-hindi-na-bumalik-sa-utang|paano hindi na bumalik sa utang}.</p>
''',
  'faq':[('Bakit hindi bumababa ang utang ko sa credit card?','Kung minimum lang ang bayad, halos interes lang ang nababayaran. Sa ₱50,000 na utang sa 3% kada buwan, ₱1,545 ang unang minimum pero ₱45 lang ang bumawas sa utang.'),
   ('Magkano ang maximum na interes ng credit card sa Pilipinas?','Hanggang 3% kada buwan o 36% kada taon sa hindi nabayarang balance, ayon sa BSP. Ang installment add-on ay hanggang 1.5% kada buwan at ang cash advance fee ay hanggang ₱300.'),
   ('Mas mabuti bang i-convert sa installment ang utang sa card?','Kadalasang mas mura ito sa 3% na interes, pero kuwentahin ang tunay na rate kasama ang fees. Ang 1.5% add-on sa 12 buwan ay mga 2.64% kada buwan.'),
   ('Ano ang IDRP?','Ang Interbank Debt Relief Program ng BSP at mga bangko sa Credit Card Association of the Philippines. Pinagsasama at nire-restructure nito ang utang sa credit card ng iba\'t ibang bangko sa iisang hulugan.'),
   ('Makukulong ba ako sa utang sa credit card?','Hindi, dahil walang makukulong dahil lang sa utang ayon sa Konstitusyon. Pero puwede kang kasuhan para pagbayarin, at masisira ang credit record mo.')]},
 'en':{'title':'How to pay off credit card debt: the minimum payment trap and how to get out',
  'desc':'Why credit card debt does not go down when you pay only the minimum, the BSP 3% cap, installment and balance conversion, the IDRP, and a step-by-step plan to finish the debt in the Philippines.',
  'lede':'A credit card is not bad if you pay in full every due date. The problem is the minimum amount due. It looks small and affordable, but it pays almost nothing but interest. Here is why, and how to get out.',
  'toc':[('interes','How the interest works'),('minimum','The minimum payment trap'),('plano','A plan to finish'),('opsyon','Installment, balance transfer and IDRP'),('iwasan','Avoid')],
  'cta':'Compute in Hiram the true cost of an installment plan or a loan to pay off the card, and add the card to the payoff plan to see when it will be done.',
  'body':'''<h2 id="interes">How credit card interest works</h2>
<ul>
<li><b>If you pay in full before the due date,</b> your purchases usually carry no interest.</li>
<li><b>If you pay less,</b> the remaining balance carries interest. Under BSP rules, credit card debt can be charged up to <b>3% a month</b> (36% a year). BSP Circular 1242 kept this cap in November 2026.</li>
<li><b>Late payment fee:</b> at many banks, a fixed amount or the unpaid minimum, whichever is lower.</li>
<li><b>Cash advance:</b> a processing fee of up to ₱300 per withdrawal, and usually interest from the day you withdraw.</li>
</ul>
<h2 id="minimum">The minimum payment trap</h2>
<p>At some banks the minimum amount due is 3% of the balance or ₱850, whichever is higher (some banks use ₱500). Take an example: a <b>₱50,000</b> balance at 3% a month, with no new spending on the card.</p>
<ul>
<li>Interest in the first month: ₱1,500. Minimum payment: <b>₱1,545</b>. Amount that reduces the debt: <b>only ₱45</b>.</li>
</ul>
'''+T(['Monthly payment','Paid off in','Total interest'],[
 ['Minimum only (3% or ₱850)','784 months (about 65 years)','₱823,907'],
 ['Fixed ₱2,500','31 months','₱27,497'],
 ['Fixed ₱5,000','13 months','₱10,338']])+'''
<p>The 65 years is not a typo. Paying only the minimum, the payment is close to the interest, so the debt barely moves. The secret is a <b>fixed amount</b> that does not go down even as the minimum shrinks.</p>
<p class="note">Example computation: 3% a month on the whole balance, no new spending, fees or penalties. Every bank computes the minimum differently; check your statement.</p>
<h2 id="plano">A plan to finish your card debt</h2>
<ol>
<li><b>Stop using the card.</b> Take it out of your wallet and remove it from shopping apps. Do not cancel it yet if installments are running; ask the bank first.</li>
<li><b>Know the real balance</b> from your latest statement, including installments not yet billed.</li>
<li><b>Set an amount that never goes down</b> each month, higher than the minimum. Make it an auto-debit if you can.</li>
<li><b>Pay before the due date</b> to avoid late fees. If you have extra money before the statement date, pay it right away to lower the interest.</li>
<li><b>If you have several cards,</b> use the {G:debt-snowball-vs-debt-avalanche|snowball or avalanche}. With the avalanche, the highest rate goes first (often cash advances).</li>
<li><b>Put your 13th month pay and bonuses</b> on the most expensive card.</li>
</ol>
{CTA}
<h2 id="opsyon">Installment, balance transfer and IDRP</h2>
'''+T(['Option','How','Watch out'],[
 ['Balance or installment conversion','Turns the balance into fixed installments, with an add-on rate of up to 1.5% a month (BSP Circular 1242).','A 1.5% add-on over 12 months works out to about 2.64% a month when computed properly, still cheaper than 3%. Processing and pre-termination fees apply.'],
 ['Balance transfer','Moves the debt to another card with a promo rate.','Do not use the old card afterwards. Know the rate after the promo ends.'],
 ['Personal or salary loan, SSS, Pag-IBIG','Borrow cheaper money to pay the card.','Only if the true interest is lower and you stop using the card. Read {G:debt-consolidation-pagsamahin-ang-utang|debt consolidation}.'],
 ['Interbank Debt Relief Program (IDRP)','A program of the BSP and the Credit Card Association of the Philippines that combines and restructures card debt across banks.','For people with card debt at two or more participating banks. Cards are usually closed. Ask your bank.'],
 ['Restructuring with one bank','Ask for a longer payment plan or a waived penalty.','Get the agreement in writing. Ask before you fall behind.']])+'''
<h2 id="iwasan">Avoid</h2>
<ul>
<li><b>Cash advances to pay the card.</b> That adds fees and interest to the same debt.</li>
<li><b>Online loans to pay the card.</b> Most online loans cost more. Compute first in <a href="/hiram/">Hiram</a>.</li>
<li><b>"Debt fixers" who ask for payment before helping.</b> Deal with the bank directly.</li>
<li><b>Hiding.</b> No one goes to jail just for a debt, but penalties grow, you can be sued to make you pay, and your credit record suffers. Read {G:hindi-makabayad-ng-utang|what to do if you cannot pay}.</li>
</ul>
<p>Once it is done, you can use the card again as long as you pay in full every month. If you are not ready for that, keep it put away. Read {G:paano-hindi-na-bumalik-sa-utang|how to stay out of debt}.</p>
''',
  'faq':[('Why does my credit card debt not go down?','If you pay only the minimum, you pay almost nothing but interest. On a ₱50,000 balance at 3% a month, the first minimum is ₱1,545 but only ₱45 reduces the debt.'),
   ('What is the maximum credit card interest in the Philippines?','Up to 3% a month or 36% a year on the unpaid balance, under BSP rules. Installment add-on rates are capped at 1.5% a month and cash advance fees at ₱300.'),
   ('Is it better to convert card debt to an installment plan?','It is usually cheaper than 3% interest, but compute the true rate including fees. A 1.5% add-on over 12 months is about 2.64% a month.'),
   ('What is the IDRP?','The Interbank Debt Relief Program of the BSP and the banks in the Credit Card Association of the Philippines. It combines and restructures credit card debt from different banks into one payment plan.'),
   ('Can I go to jail for credit card debt?','No, because the Constitution says no one is imprisoned just for a debt. But you can be sued to make you pay, and your credit record suffers.')]}},
# ---------------------------------------------------------------- consolidation
{'grp':'utang','date':'2026-12-21','tl_slug':'debt-consolidation-pagsamahin-ang-utang','en_slug':'debt-consolidation-philippines',
 'cta_href':'/hiram/#compare','cta_btn':('Ihambing sa Hiram','Compare in Hiram'),
 'refs':['sss_sl','pi_mplform','bsp_1239','bsp_1165','bsp_1242','consol_mm','idrp_mm'],
 'tl':{'title':'Debt consolidation: kailan nakakatulong ang pagsasama-sama ng utang, at kailan hindi',
  'desc':'Paano pagsamahin ang maraming utang sa iisang mas murang loan: kuwenta mula credit card papuntang coop loan, mga opsyon (SSS, Pag-IBIG, coop, bangko, IDRP), at mga bitag na dapat iwasan.',
  'lede':'Ang debt consolidation ay pag-utang ng isang mas murang loan para bayaran nang sabay ang mas mahal na mga utang. Isa na lang ang hulog, at mas maliit ang interes. Puwede itong malaking tulong, pero puwede ring maging bitag.',
  'toc':[('kailan','Kailan ito nakakatulong'),('kuwenta','Halimbawang kuwenta'),('saan','Saan puwedeng mag-consolidate'),('bitag','Mga bitag')],
  'cta':'Sa Ihambing tab ng Hiram, ilagay ang halagang kailangan mo. Iraranggo nito ang SSS, Pag-IBIG at iba pang loan na puwede sa iyo ayon sa tunay na interes.',
  'body':'''<h2 id="kailan">Kailan nakakatulong ang debt consolidation</h2>
<p>Nakakatulong ito kung <b>lahat</b> ng ito ay totoo:</p>
<ol>
<li><b>Mas mababa ang tunay na interes</b> ng bagong loan, kasama ang lahat ng fees, kaysa sa mga utang na babayaran nito. Kuwentahin sa <a href="/hiram/">Hiram</a>.</li>
<li><b>Hindi ka na uutang ulit</b> sa card o app na nabayaran mo. Ito ang pinakamahirap na bahagi.</li>
<li><b>Kaya mo ang buwanang hulog</b> nang hindi nangungutang para sa pagkain o upa.</li>
<li><b>Hindi masyadong mahaba ang termino.</b> Ang mas mababang rate sa mas mahabang panahon ay puwedeng mas malaki pa rin ang kabuuang interes.</li>
</ol>
<p>Hindi ito nakakatulong kung ang dahilan ng utang ay kulang na kita o gastos na hindi pa nababago. Sa ganoong kaso, ayusin muna ang budget. Tingnan ang {G:paano-maging-debt-free|7 hakbang para maging debt-free}.</p>
<h2 id="kuwenta">Halimbawang kuwenta</h2>
<p>May ₱40,000 na utang si Joy sa credit card sa 3% kada buwan. ₱2,000 ang kaya niyang ibayad kada buwan.</p>
'''+T(['','Manatili sa credit card','Loan sa coop, 1.5% kada buwan (diminishing), 24 buwan'],[
 ['Hulog kada buwan','₱2,000','₱1,997'],
 ['Matatapos sa','31 buwan','24 buwan'],
 ['Kabuuang interes','₱21,998','₱7,927']])+'''
<p>Halos pareho ang hulog, pero mas maaga nang 7 buwan at mga <b>₱14,000</b> ang matitipid. Iyan ang tamang consolidation: mas mura <b>at</b> mas maikli o halos pareho ang termino.</p>
<p class="note">Halimbawang kuwenta: walang processing fee at walang bagong gastos sa card. Idagdag ang fees ng aktuwal na loan bago magpasya.</p>
{CTA}
<h2 id="saan">Saan puwedeng mag-consolidate</h2>
'''+T(['Opsyon','Karaniwang rate','Para kanino','Bantayan'],[
 ['SSS Salary Loan','8% kada taon, 24 buwan, 1% service fee','Miyembrong may sapat na hulog sa SSS','Limitado ang halaga ayon sa MSC mo. Basahin ang {G:sss-salary-loan|gabay sa SSS Salary Loan}.'],
 ['Pag-IBIG Multi-Purpose Loan','1.4583% kada buwan, hanggang 3 taon','Miyembrong may 12 buwang hulog at ipon sa Pag-IBIG','Hanggang 90% lang ng ipon mo. Basahin ang {G:pag-ibig-multi-purpose-loan|gabay sa Pag-IBIG MPL}.'],
 ['Coop','Iba-iba; madalas mas mura sa card','Miyembro ng kooperatiba','Alamin ang share capital at fees.'],
 ['Personal o salary loan sa bangko','Iba-iba ayon sa bangko','May regular na trabaho at maayos na record','Pinayagan ng BSP ang salary loan hanggang 7 taon. Mas maliit ang hulog pero mas malaki ang kabuuang interes kung mahaba.'],
 ['Balance conversion o transfer sa card','Hanggang 1.5% add-on kada buwan sa installment','May utang sa iisang card','Mga 2.64% kada buwan ang tunay na rate sa 12 buwan.'],
 ['IDRP','Restructuring ng utang sa card','May utang sa card ng dalawa o higit pang bangko','Karaniwang isasara ang cards. Basahin ang {G:paano-bayaran-ang-utang-sa-credit-card|gabay sa credit card}.']])+'''
<p>Ihambing ang lahat sa {G:saan-pinakamura-mangutang|saan pinakamura mangutang}.</p>
<h2 id="bitag">Mga bitag ng debt consolidation</h2>
<ul>
<li><b>Lumang card, bagong utang.</b> Kapag nabayaran ang card at ginamit ulit, doble na ang utang mo. Itabi ang card hanggang matapos ang bagong loan.</li>
<li><b>Online lending app o 5-6 bilang "pang-consolidate."</b> Halos laging mas mahal ito. Basahin ang {G:tunay-na-interes-ng-online-loan|tunay na interes ng online loan}.</li>
<li><b>Sobrang habang termino.</b> Masarap ang maliit na hulog, pero kuwentahin ang kabuuang babayaran.</li>
<li><b>Paglalagay ng bahay, lupa o sasakyan bilang collateral</b> para bayaran ang utang na walang collateral. Kung hindi ka makabayad, puwedeng mawala ang ari-arian.</li>
<li><b>"Debt consolidation" na humihingi ng bayad muna, ATM card o PIN mo.</b> Senyales ito ng scam. Tingnan ang {G:paano-malaman-kung-investment-scam|babala ng scam}.</li>
<li><b>Pagiging co-maker ng iba</b> para makakuha ka ng loan, o ang pagpapa-co-maker sa kamag-anak nang hindi nila naiintindihan ang panganib.</li>
</ul>
''',
  'faq':[('Ano ang debt consolidation?','Pag-utang ng isang mas murang loan para bayaran nang sabay ang mas mahal na mga utang, para isa na lang ang hulog at mas maliit ang interes.'),
   ('Magandang ideya ba ang SSS o Pag-IBIG loan para bayaran ang credit card?','Kadalasang oo, dahil mas mababa ang interes nila kaysa sa 3% kada buwan ng card, basta hindi mo na gagamitin ang card at kaya mo ang hulog.'),
   ('Nakakatipid ba lagi ang debt consolidation?','Hindi. Kung mas mahaba ang termino o may malaking fees, puwedeng mas malaki pa rin ang kabuuang interes. Kuwentahin muna ang kabuuang babayaran.'),
   ('Puwede bang gumamit ng online loan para bayaran ang ibang utang?','Hindi ito inirerekomenda. Karamihan sa online loan ay mas mahal pa kaysa sa credit card, at madalas itong humahantong sa paulit-ulit na reloan.')]},
 'en':{'title':'Debt consolidation: when combining your debts helps, and when it does not',
  'desc':'How to combine many debts into one cheaper loan in the Philippines: a computation from credit card to a coop loan, the options (SSS, Pag-IBIG, coops, banks, IDRP), and the traps to avoid.',
  'lede':'Debt consolidation means taking one cheaper loan to pay off several more expensive debts at once. You have one payment and less interest. It can be a big help, but it can also become a trap.',
  'toc':[('kailan','When it helps'),('kuwenta','Example computation'),('saan','Where to consolidate'),('bitag','The traps')],
  'cta':'In Hiram\'s Compare tab, enter the amount you need. It ranks SSS, Pag-IBIG and other loans you qualify for by true interest.',
  'body':'''<h2 id="kailan">When debt consolidation helps</h2>
<p>It helps if <b>all</b> of these are true:</p>
<ol>
<li><b>The new loan\'s true interest is lower</b>, including every fee, than the debts it pays off. Compute it in <a href="/hiram/">Hiram</a>.</li>
<li><b>You will not borrow again</b> on the card or app you paid off. This is the hardest part.</li>
<li><b>You can afford the monthly payment</b> without borrowing for food or rent.</li>
<li><b>The term is not too long.</b> A lower rate over a longer time can still mean more total interest.</li>
</ol>
<p>It does not help if the debt comes from too little income or spending that has not changed. In that case, fix the budget first. See the {G:paano-maging-debt-free|7 steps to become debt-free}.</p>
<h2 id="kuwenta">Example computation</h2>
<p>Joy owes ₱40,000 on her credit card at 3% a month. She can pay ₱2,000 a month.</p>
'''+T(['','Stay on the credit card','Coop loan, 1.5% a month (diminishing), 24 months'],[
 ['Monthly payment','₱2,000','₱1,997'],
 ['Paid off in','31 months','24 months'],
 ['Total interest','₱21,998','₱7,927']])+'''
<p>The payment is almost the same, but she finishes 7 months sooner and saves about <b>₱14,000</b>. That is good consolidation: cheaper <b>and</b> a shorter or similar term.</p>
<p class="note">Example computation: no processing fee and no new spending on the card. Add the actual loan\'s fees before you decide.</p>
{CTA}
<h2 id="saan">Where you can consolidate</h2>
'''+T(['Option','Typical rate','For whom','Watch out'],[
 ['SSS Salary Loan','8% a year, 24 months, 1% service fee','Members with enough SSS contributions','The amount is limited by your MSC. Read the {G:sss-salary-loan|SSS Salary Loan guide}.'],
 ['Pag-IBIG Multi-Purpose Loan','1.4583% a month, up to 3 years','Members with 12 monthly contributions and savings','Only up to 90% of your savings. Read the {G:pag-ibig-multi-purpose-loan|Pag-IBIG MPL guide}.'],
 ['Cooperative','Varies; often cheaper than cards','Coop members','Check share capital and fees.'],
 ['Bank personal or salary loan','Varies by bank','Regular employees with a good record','The BSP now allows salary loans up to 7 years. Smaller payments, but more total interest if long.'],
 ['Card balance conversion or transfer','Up to 1.5% add-on a month on installments','Debt on a single card','About 2.64% a month true rate over 12 months.'],
 ['IDRP','Restructuring of card debt','Card debt at two or more banks','Cards are usually closed. Read the {G:paano-bayaran-ang-utang-sa-credit-card|credit card guide}.']])+'''
<p>Compare them all in {G:saan-pinakamura-mangutang|the cheapest way to borrow}.</p>
<h2 id="bitag">The traps of debt consolidation</h2>
<ul>
<li><b>Old card, new debt.</b> If you pay off the card and use it again, your debt doubles. Put the card away until the new loan is done.</li>
<li><b>An online lending app or 5-6 "to consolidate."</b> It is almost always more expensive. Read the {G:tunay-na-interes-ng-online-loan|true cost of online loans}.</li>
<li><b>Very long terms.</b> A small payment feels good, but compute the total you will pay.</li>
<li><b>Putting up your house, land or vehicle as collateral</b> to pay unsecured debt. If you cannot pay, you can lose the property.</li>
<li><b>"Debt consolidation" that asks for a fee first, your ATM card or your PIN.</b> That is a sign of a scam. See the {G:paano-malaman-kung-investment-scam|scam warning signs}.</li>
<li><b>Co-making for someone else</b> to get a loan, or asking relatives to co-make without explaining the risk.</li>
</ul>
''',
  'faq':[('What is debt consolidation?','Taking one cheaper loan to pay off several more expensive debts at once, so you have one payment and less interest.'),
   ('Is an SSS or Pag-IBIG loan a good way to pay off a credit card?','Often yes, because their interest is lower than a card\'s 3% a month, as long as you stop using the card and can afford the payment.'),
   ('Does debt consolidation always save money?','No. If the term is longer or the fees are large, total interest can still be higher. Compute the total you will pay first.'),
   ('Can I use an online loan to pay other debts?','It is not recommended. Most online loans cost even more than credit cards, and they often lead to repeated reloans.')]}},
]
U+=[
# ---------------------------------------------------------------- can't pay
{'grp':'utang','date':'2026-12-21','tl_slug':'hindi-makabayad-ng-utang','en_slug':'cant-pay-your-debts-philippines',
 'cta_href':'/hiram/#plano','cta_btn':('Gumawa ng plano sa Hiram','Make a plan in Hiram'),
 'refs':['consti','bp22','sec_mc18','ra11765','npc_2001','sec_imsg','bsp_contact','sc_small','small_1m','pao','pao_mb','cic_about'],
 'tl':{'title':'Hindi makabayad ng utang? Ang karapatan mo at ang dapat gawin',
  'desc':'Ano ang mangyayari kapag hindi makabayad ng utang sa Pilipinas: walang makukulong dahil lang sa utang, ano ang puwede at bawal sa paniningil, paano makipag-ayos, at saan magrereklamo.',
  'lede':'Nangyayari ito sa mabubuting tao: nawalan ng trabaho, nagkasakit, nalugi ang tindahan. Kapag hindi mo na kayang bayaran ang utang, ang pinakamasamang gawin ay magtago. Narito ang mga karapatan mo, ang puwedeng gawin ng pinagkakautangan, at ang mga hakbang para makaayos.',
  'toc':[('kulong','Makukulong ba ako?'),('puwede','Ano ang puwedeng gawin ng pinagkakautangan'),('bawal','Ano ang bawal sa paniningil'),('gawin','Ano ang gagawin mo'),('reklamo','Saan magrereklamo')],
  'cta':'Ilagay sa Hiram ang lahat ng utang at ang totoong kaya mong ibayad, para may malinaw kang alok sa bawat pinagkakautangan.',
  'body':'''<h2 id="kulong">Makukulong ba ako dahil sa utang?</h2>
<p><b>Hindi, dahil lang sa utang.</b> Sinasabi ng Konstitusyon (Article III, Section 20) na walang makukulong dahil sa utang. Kaya ang text na "makukulong ka bukas" dahil sa hindi nabayarang loan ay pananakot.</p>
<p>May mga eksepsiyon na dapat mong malaman:</p>
<ul>
<li><b>Tumalbog na tseke.</b> Ang pag-isyu ng tseke na walang sapat na pondo ay may parusa sa ilalim ng Batas Pambansa Blg. 22. Kung may naibigay kang tseke, unahin ito at makipag-usap agad.</li>
<li><b>Panloloko.</b> Kung nanloko sa simula pa lang (halimbawa, pekeng pagkakakilanlan o pekeng dokumento para makautang), ibang usapan na ito.</li>
</ul>
<h2 id="puwede">Ano ang puwedeng gawin ng pinagkakautangan</h2>
<ul>
<li><b>Maningil</b> sa tawag, text, email o sulat, sa makatwirang oras at paraan.</li>
<li><b>Magpadala ng demand letter.</b> Basahin ito; nakasulat doon ang halaga at deadline.</li>
<li><b>Ipasa sa collection agency.</b> Dapat sumunod din sila sa parehong patakaran.</li>
<li><b>Magsampa ng kaso para pagbayarin ka.</b> Para sa halagang hanggang ₱1,000,000, karaniwang small claims ito, mabilis at walang abogado sa hearing. Kapag nanalo sila, puwedeng ipag-utos ng korte ang pagbayad.</li>
<li><b>Kunin ang collateral</b> sa legal na proseso, kung may collateral ang utang (sasakyan, bahay, sangla).</li>
<li><b>I-report ang record mo sa Credit Information Corporation (CIC).</b> Makikita ito ng ibang bangko at lender kapag nag-apply ka ulit. Basahin ang {G:credit-report-at-credit-score-cic|gabay sa CIC credit report}.</li>
</ul>
<h2 id="bawal">Ano ang bawal sa paniningil</h2>
<p>Para sa lending at financing companies (kasama ang online lending apps), ipinagbabawal ng SEC Memorandum Circular 18 (2019) ang hindi patas na paniningil, gaya ng:</p>
<ul>
<li>Pananakot o paggamit ng karahasan sa iyo, sa pangalan mo o sa ari-arian mo.</li>
<li>Pagmumura, pang-iinsulto at bastos na salita.</li>
<li>Paglalantad ng pangalan at impormasyon mo para ipahiya ka (debt shaming).</li>
<li>Pagkontak sa mga tao sa contact list mo na hindi mo co-maker o guarantor.</li>
<li>Pagsisinungaling, gaya ng pagpapanggap na abogado, pulis o taga-korte, o pagsasabing makukulong ka.</li>
<li>Pagtawag nang napakaaga o gabing-gabi.</li>
</ul>
<p>Para sa mga bangko at credit card, saklaw ka rin ng Financial Products and Services Consumer Protection Act (RA 11765), na nagbabawal sa hindi patas na paniningil. Kung hinaharass ka ng online lending app, basahin ang {G:hinaharass-ng-online-lending-app|gabay sa harassment ng OLA}.</p>
<h2 id="gawin">Ano ang gagawin mo</h2>
<ol>
<li><b>Huwag magtago.</b> Sagutin ang tawag o sumulat. Ang pananahimik ay nagpapalaki ng penalty at nagtutulak sa kaso.</li>
<li><b>Alamin ang eksaktong utang.</b> Humingi ng statement of account: principal, interes, penalty at fees. Ikumpara sa sarili mong listahan.</li>
<li><b>Unahin ang pangangailangan ng pamilya</b>, saka ang utang na may collateral o tseke.</li>
<li><b>Gumawa ng makatotohanang alok.</b> Halimbawa: "Kaya ko ang ₱1,500 kada kinsenas simula Enero 15." Puwede ring humingi ng tawad sa penalty, mas mahabang termino, o diskwento kung kaya mong magbayad nang buo nang minsanan.</li>
<li><b>Isulat ang lahat ng kasunduan.</b> Humingi ng email o sulat mula sa pinagkakautangan bago magbayad ayon sa bagong kasunduan.</li>
<li><b>Magbayad lang sa opisyal na channel</b> ng kumpanya, hindi sa personal na GCash ng collector. Itago ang lahat ng resibo.</li>
<li><b>Kapag tapos na, humingi ng Certificate of Full Payment</b> o anumang sulat na nagsasabing bayad na ang utang.</li>
<li><b>Kung kinasuhan ka,</b> huwag balewalain ang summons. Sumagot at dumalo sa takdang araw. Kung hindi mo kayang kumuha ng abogado, puwedeng lumapit sa Public Attorney's Office (PAO) para sa libreng tulong kung kwalipikado ka.</li>
</ol>
{CTA}
<div class="warn"><b>Mag-ingat sa "debt settlement" na alok sa text o social media</b> na humihingi ng bayad muna o ng ATM card at PIN mo. Makipag-ayos nang direkta sa pinagkakautangan.</div>
<h2 id="reklamo">Saan magrereklamo</h2>
'''+T(['Sino ang naniningil','Saan magrereklamo'],[
 ['Lending o financing company, online lending app','SEC, sa SEC iMessage portal'],
 ['Bangko, credit card, digital bank','Bangko muna; kung walang aksiyon, sa BSP Consumer Assistance (consumeraffairs@bsp.gov.ph, (02) 8708-7087, webchat sa bsp.gov.ph)'],
 ['Paggamit ng contacts at personal na impormasyon mo','National Privacy Commission (NPC)'],
 ['Pananakot, banta sa buhay, pekeng kaso','PNP o NBI; CICC hotline 1326']])+'''
<p>I-screenshot ang lahat ng mensahe, i-record ang petsa at oras ng tawag, at itago ang pangalan at numero ng naniningil.</p>
''',
  'faq':[('Makukulong ba ako kung hindi ako makabayad ng utang?','Hindi, dahil lang sa utang. Sinasabi ng Konstitusyon na walang makukulong dahil sa utang. Ang eksepsiyon ay kung may tumalbog na tseke (BP 22) o may panloloko.'),
   ('Puwede ba akong kasuhan dahil sa utang?','Oo. Puwede kang kasuhan para pagbayarin. Para sa halagang hanggang ₱1,000,000, karaniwang small claims ito, kung saan walang abogado sa hearing.'),
   ('Puwede bang i-text ng lending app ang mga contact ko?','Hindi. Ayon sa SEC, bawal kontakin ang mga tao sa contact list mo na hindi mo co-maker o guarantor, at bawal ang debt shaming.'),
   ('Paano makipag-ayos sa pinagkakautangan?','Humingi ng statement, gumawa ng makatotohanang alok (halaga at petsa), at isulat ang kasunduan bago magbayad. Magbayad lang sa opisyal na channel at itago ang resibo.'),
   ('Saan ako magrereklamo kung hinaharass ako?','Sa SEC kung lending o financing company o online lending app, sa BSP kung bangko o credit card, sa NPC kung ginamit ang contacts mo, at sa PNP o CICC 1326 kung may banta.')]},
 'en':{'title':'Can\'t pay your debts? Your rights and what to do',
  'desc':'What happens when you cannot pay a debt in the Philippines: no jail just for debt, what collectors can and cannot do, how to negotiate, and where to file a complaint.',
  'lede':'It happens to good people: a lost job, an illness, a store that failed. When you can no longer pay a debt, the worst thing to do is hide. Here are your rights, what lenders can do, and the steps to work it out.',
  'toc':[('kulong','Can I go to jail?'),('puwede','What lenders can do'),('bawal','What collectors may not do'),('gawin','What you should do'),('reklamo','Where to complain')],
  'cta':'Enter all your debts and what you can really pay in Hiram, so you have a clear offer for each lender.',
  'body':'''<h2 id="kulong">Can I go to jail for a debt?</h2>
<p><b>Not just for a debt.</b> The Constitution (Article III, Section 20) says no person shall be imprisoned for debt. So a text saying "you will be jailed tomorrow" over an unpaid loan is a threat.</p>
<p>There are exceptions you should know:</p>
<ul>
<li><b>Bounced checks.</b> Issuing a check without enough funds is penalized under Batas Pambansa Blg. 22. If you gave a check, deal with it first and talk to the lender right away.</li>
<li><b>Fraud.</b> If there was deceit from the start (for example a fake identity or fake documents to get the loan), that is a different matter.</li>
</ul>
<h2 id="puwede">What lenders can do</h2>
<ul>
<li><b>Collect</b> by call, text, email or letter, at reasonable times and in reasonable ways.</li>
<li><b>Send a demand letter.</b> Read it; it states the amount and the deadline.</li>
<li><b>Hand the account to a collection agency.</b> The agency must follow the same rules.</li>
<li><b>Sue to make you pay.</b> For amounts up to ₱1,000,000 this is usually a small claims case: fast, and no lawyers at the hearing. If they win, the court can order you to pay.</li>
<li><b>Take the collateral</b> through the legal process, if the debt has collateral (a vehicle, a house, a pawned item).</li>
<li><b>Report your record to the Credit Information Corporation (CIC).</b> Other banks and lenders will see it when you apply again. Read the {G:credit-report-at-credit-score-cic|CIC credit report guide}.</li>
</ul>
<h2 id="bawal">What collectors may not do</h2>
<p>For lending and financing companies (online lending apps included), SEC Memorandum Circular 18 (2019) prohibits unfair collection, such as:</p>
<ul>
<li>Threats or violence against you, your reputation or your property.</li>
<li>Profanity, insults and abusive language.</li>
<li>Publishing your name and information to shame you (debt shaming).</li>
<li>Contacting people in your contact list who are not your co-makers or guarantors.</li>
<li>Lies, such as pretending to be a lawyer, police officer or court officer, or saying you will be jailed.</li>
<li>Calling very early in the morning or late at night.</li>
</ul>
<p>For banks and credit cards, you are also covered by the Financial Products and Services Consumer Protection Act (RA 11765), which bans unfair collection. If an online lending app is harassing you, read the {G:hinaharass-ng-online-lending-app|guide on OLA harassment}.</p>
<h2 id="gawin">What you should do</h2>
<ol>
<li><b>Do not hide.</b> Answer the call or write. Silence makes penalties grow and pushes the lender to sue.</li>
<li><b>Know the exact debt.</b> Ask for a statement of account: principal, interest, penalties and fees. Compare it with your own list.</li>
<li><b>Put your family\'s needs first</b>, then debts with collateral or checks.</li>
<li><b>Make a realistic offer.</b> For example: "I can pay ₱1,500 every payday starting January 15." You can also ask for waived penalties, a longer term, or a discount if you can pay in one lump sum.</li>
<li><b>Get every agreement in writing.</b> Ask for an email or letter from the lender before paying under the new terms.</li>
<li><b>Pay only through the company\'s official channels</b>, never to a collector\'s personal GCash. Keep every receipt.</li>
<li><b>When it is done, ask for a Certificate of Full Payment</b> or a letter saying the debt is paid.</li>
<li><b>If you are sued,</b> do not ignore the summons. Respond and attend on the set date. If you cannot afford a lawyer, the Public Attorney\'s Office (PAO) gives free help if you qualify.</li>
</ol>
{CTA}
<div class="warn"><b>Be careful with "debt settlement" offers by text or on social media</b> that ask for a fee first or your ATM card and PIN. Negotiate directly with the lender.</div>
<h2 id="reklamo">Where to complain</h2>
'''+T(['Who is collecting','Where to complain'],[
 ['Lending or financing company, online lending app','The SEC, through the SEC iMessage portal'],
 ['Bank, credit card, digital bank','The bank first; if nothing happens, BSP Consumer Assistance (consumeraffairs@bsp.gov.ph, (02) 8708-7087, webchat at bsp.gov.ph)'],
 ['Misuse of your contacts and personal data','National Privacy Commission (NPC)'],
 ['Threats to your life, fake cases','PNP or NBI; CICC hotline 1326']])+'''
<p>Screenshot every message, note the date and time of calls, and keep the collector\'s name and number.</p>
''',
  'faq':[('Can I go to jail if I cannot pay a debt?','Not just for a debt. The Constitution says no one is imprisoned for debt. The exceptions are bounced checks (BP 22) and fraud.'),
   ('Can I be sued over a debt?','Yes. You can be sued to make you pay. For amounts up to ₱1,000,000 it is usually a small claims case, where lawyers do not appear at the hearing.'),
   ('Can a lending app text my contacts?','No. Under SEC rules, contacting people in your contact list who are not co-makers or guarantors is prohibited, and so is debt shaming.'),
   ('How do I negotiate with a lender?','Ask for a statement, make a realistic offer (amount and date), and get the agreement in writing before paying. Pay only through official channels and keep receipts.'),
   ('Where do I complain about harassment?','The SEC for lending or financing companies and online lending apps, the BSP for banks and credit cards, the NPC if your contacts were used, and the PNP or CICC 1326 for threats.')]}},
# ---------------------------------------------------------------- family and friends
{'grp':'utang','date':'2026-12-21','tl_slug':'utang-sa-kamag-anak-at-kaibigan','en_slug':'borrowing-and-lending-with-family-and-friends',
 'cta_href':'/hiram/#plano','cta_btn':('Isama sa plano sa Hiram','Add it to your Hiram plan'),
 'refs':['civil_code','ra7160','sc_small','small_1m','consti'],
 'tl':{'title':'Utang sa kamag-anak at kaibigan: paano mangutang, magpautang at tumanggi nang hindi nasisira ang samahan',
  'desc':'Gabay sa utang sa pamilya at kaibigan: kung ikaw ang may utang, kung ikaw ang nagpapautang, paano tumanggi nang magalang, simpleng kasulatan ng utang, barangay at small claims.',
  'lede':'Sa atin, ang utang sa kamag-anak ay may kasamang hiya at utang na loob. Walang interes kadalasan, pero mabigat ang kapalit kapag hindi naayos: tampo, away, at pamilyang hindi na nagkikibuan. Narito kung paano ito gagawin nang maayos, sa magkabilang panig.',
  'toc':[('mayutang','Kung ikaw ang may utang'),('nagpapautang','Kung ikaw ang nagpapautang'),('tanggi','Paano tumanggi nang magalang'),('kasulatan','Simpleng kasulatan ng utang'),('hindi','Kung hindi nagbabayad')],
  'cta':'Isama ang utang sa kamag-anak sa Plano sa pagbayad ng Hiram, kahit walang interes, para kasama ito sa kuwenta at may petsa kang maipapangako.',
  'body':'''<h2 id="mayutang">Kung ikaw ang may utang</h2>
<ul>
<li><b>Ituring itong totoong utang.</b> Walang interes ay hindi nangangahulugang walang deadline. Isama ito sa {G:paano-maging-debt-free|plano mo sa utang}.</li>
<li><b>Magsabi bago ang usapang petsa</b> kung hindi ka makakabayad. Mas masakit sa nagpautang ang manahimik ka kaysa ang ma-late ka.</li>
<li><b>Magbayad nang paunti-unti pero regular.</b> Ang ₱500 tuwing kinsenas ay nagpapakita ng malasakit, kahit malaki pa ang natitira.</li>
<li><b>Huwag magpakita ng bagong luho</b> (bagong cellphone, gala) habang hindi pa bayad. Nakikita ito ng pamilya, at dito madalas nagsisimula ang tampo.</li>
<li><b>Huwag ituring na "regalo" ang utang</b> nang hindi pinag-uusapan. Kung gusto mong humingi ng tawad o patawad sa natitira, sabihin ito nang diretso.</li>
<li><b>Sa snowball o avalanche,</b> puwedeng unahin ang utang sa pamilya kahit 0% ang interes, kung ang relasyon ang nasisira. Basahin ang {G:debt-snowball-vs-debt-avalanche|snowball vs avalanche}.</li>
</ul>
<h2 id="nagpapautang">Kung ikaw ang nagpapautang</h2>
<ul>
<li><b>Magpautang lang ng halagang kaya mong hindi na bumalik.</b> Kung masasaktan ang budget mo kapag hindi naibalik, hindi mo pa ito kayang ipautang.</li>
<li><b>Isipin kung tulong o utang ang mas bagay.</b> Minsan mas mabuti ang magbigay ng maliit na halaga nang buong-loob kaysa magpautang ng malaki na magiging sanhi ng away.</li>
<li><b>Huwag kunin sa emergency fund o sa ipon para sa bayarin.</b> Hindi emergency mo ang emergency ng iba. Basahin ang {G:magkano-ang-emergency-fund|gabay sa emergency fund}.</li>
<li><b>Huwag mangutang para lang may maipautang,</b> at huwag pumayag maging co-maker kung hindi mo kayang bayaran ang buong utang kapag hindi siya nagbayad.</li>
<li><b>Isulat ang usapan</b>, kahit simple: halaga, petsa ng pagbayad, at hulog. Kung may interes, dapat nakasulat ito; ayon sa Civil Code, walang interes na masisingil kung hindi ito napagkasunduan nang nakasulat.</li>
<li><b>Ipadala sa bank o e-wallet transfer</b> sa halip na cash, para may record.</li>
</ul>
<h2 id="tanggi">Paano tumanggi nang magalang</h2>
<p>Hindi masamang tumanggi. Mas mabuting tumanggi ngayon kaysa magtampuhan sa susunod na taon. Halimbawang sasabihin:</p>
<ul>
<li>"Pasensya na, may binabayaran din kasi ako ngayon at nakalaan na ang sahod ko. Hindi ko kayang magpautang ngayon."</li>
<li>"Hindi ako nagpapautang, pero puwede kitang tulungan sa ibang paraan: samahan kitang mag-apply sa SSS o Pag-IBIG loan."</li>
<li>"Hindi ko kaya ang ₱10,000, pero heto ang ₱1,000. Hindi mo na kailangang ibalik."</li>
</ul>
<p>Kung ang tanong ay tungkol sa paluwagan o "investment" na may malaking tubo, basahin muna ang {G:paluwagan-nang-ligtas|paluwagan nang ligtas} at ang {G:paano-malaman-kung-investment-scam|babala ng investment scam}.</p>
<h2 id="kasulatan">Simpleng kasulatan ng utang</h2>
<p>Hindi kailangan ng abogado para sa simpleng kasulatan. Sapat na ang malinaw at pirmado ng dalawa, mas mabuti kung may saksi:</p>
<div class="tipb"><p>Ako si <b>[pangalan ng may utang]</b>, nakatira sa <b>[address]</b>, ay humiram kay <b>[pangalan ng nagpautang]</b> ng <b>₱[halaga]</b> noong <b>[petsa]</b>. Babayaran ko ito ng <b>₱[hulog]</b> tuwing <b>[petsa, halimbawa ika-15 at ika-30 ng buwan]</b> simula <b>[petsa]</b> hanggang mabayaran nang buo. <b>[Walang interes / May interes na __% kada buwan.]</b></p><p>Pirma ng may utang · Pirma ng nagpautang · Pirma ng saksi · Petsa</p></div>
<p>Gumawa ng dalawang kopya. Itala ang bawat bayad at magbigay o humingi ng resibo, kahit sulat-kamay o screenshot ng transfer.</p>
{CTA}
<h2 id="hindi">Kung hindi nagbabayad ang may utang</h2>
<ol>
<li><b>Paalalahanan nang magalang</b>, sa pribadong usapan, hindi sa group chat o Facebook. Ang pamamahiya ay hindi nakakatulong at puwede pang magdulot ng problema sa iyo.</li>
<li><b>Mag-alok ng bagong hulugan</b> na mas maliit kung talagang hirap siya.</li>
<li><b>Magpadala ng sulat ng paniningil</b> (demand letter) na may halaga at deadline.</li>
<li><b>Barangay muna.</b> Kung pareho kayong nakatira sa iisang lungsod o bayan, karaniwang kailangang dumaan muna sa barangay conciliation (Katarungang Pambarangay) bago magsampa ng kaso.</li>
<li><b>Small claims.</b> Kung walang naayos sa barangay, puwedeng magsampa ng small claims para sa halagang hanggang ₱1,000,000, nang walang abogado sa hearing. May libreng forms sa Tagalog sa website ng Korte Suprema.</li>
</ol>
<p>Tandaan: walang makukulong dahil lang sa utang. Ang layunin ng proseso ay makabayad, hindi makapaghiganti.</p>
''',
  'faq':[('Kailangan bang may kasulatan ang utang sa kamag-anak?','Hindi ito required, pero lubos na nakakatulong. Ang simpleng kasulatan na may halaga, petsa at hulog, pirmado ng dalawa at may saksi, ay iwas-gulo at magagamit kung kailangang dumaan sa barangay o small claims.'),
   ('Puwede bang singilin ng interes ang utang sa kaibigan?','Ayon sa Civil Code, walang interes na masisingil kung hindi ito napagkasunduan nang nakasulat. Kung may interes, isulat ito.'),
   ('Paano tumanggi kapag may nangungutang na kamag-anak?','Sabihin nang diretso at magalang na hindi mo kaya ngayon dahil nakalaan na ang pera mo. Puwede ring mag-alok ng ibang tulong, o magbigay ng maliit na halaga na hindi na kailangang ibalik.'),
   ('Ano ang gagawin kung hindi nagbabayad ang kamag-anak?','Paalalahanan nang pribado, mag-alok ng bagong hulugan, magpadala ng sulat ng paniningil, dumaan sa barangay, at kung kailangan, magsampa ng small claims para sa halagang hanggang ₱1,000,000.')]},
 'en':{'title':'Owing family and friends: how to borrow, lend and say no without ruining the relationship',
  'desc':'A guide to debts with family and friends in the Philippines: if you owe, if you lend, how to say no kindly, a simple written loan agreement, the barangay, and small claims.',
  'lede':'For Filipinos, owing a relative comes with hiya and utang na loob. There is usually no interest, but the cost is heavy when it goes wrong: hurt feelings, fights, and family members who stop speaking. Here is how to handle it well, on both sides.',
  'toc':[('mayutang','If you owe'),('nagpapautang','If you lend'),('tanggi','How to say no kindly'),('kasulatan','A simple written agreement'),('hindi','If they do not pay')],
  'cta':'Add the family debt to Hiram\'s payoff plan, even with no interest, so it is part of your numbers and you have a date you can promise.',
  'body':'''<h2 id="mayutang">If you owe</h2>
<ul>
<li><b>Treat it as a real debt.</b> No interest does not mean no deadline. Put it in your {G:paano-maging-debt-free|debt plan}.</li>
<li><b>Speak up before the agreed date</b> if you cannot pay. Silence hurts the lender more than lateness.</li>
<li><b>Pay small but regular amounts.</b> ₱500 every payday shows you care, even if a lot is left.</li>
<li><b>Do not show off new luxuries</b> (a new phone, trips) while you still owe. The family sees it, and that is often where resentment starts.</li>
<li><b>Do not quietly treat the loan as a "gift".</b> If you want to ask for a discount or for the rest to be forgiven, say so directly.</li>
<li><b>With the snowball or avalanche,</b> you can pay family first even at 0% interest if the relationship is suffering. Read {G:debt-snowball-vs-debt-avalanche|snowball vs avalanche}.</li>
</ul>
<h2 id="nagpapautang">If you lend</h2>
<ul>
<li><b>Lend only what you can afford never to see again.</b> If your budget would hurt when it does not come back, you cannot afford to lend it yet.</li>
<li><b>Think about whether a gift or a loan fits better.</b> Sometimes a small gift given freely is better than a big loan that becomes a fight.</li>
<li><b>Do not take it from your emergency fund or bill money.</b> Someone else\'s emergency is not yours. Read the {G:magkano-ang-emergency-fund|emergency fund guide}.</li>
<li><b>Do not borrow in order to lend,</b> and do not agree to co-make unless you could pay the whole loan if they do not.</li>
<li><b>Write the agreement down</b>, even simply: amount, payment dates and installments. If there is interest, it must be in writing; under the Civil Code, no interest is due unless it was agreed in writing.</li>
<li><b>Send it by bank or e-wallet transfer</b> instead of cash, so there is a record.</li>
</ul>
<h2 id="tanggi">How to say no kindly</h2>
<p>Saying no is not wrong. Better to say no now than to fall out next year. Things you can say:</p>
<ul>
<li>"I\'m sorry, I\'m paying off something too and my pay is already allotted. I can\'t lend right now."</li>
<li>"I don\'t lend money, but I can help another way: I\'ll go with you to apply for an SSS or Pag-IBIG loan."</li>
<li>"I can\'t do ₱10,000, but here is ₱1,000. You don\'t need to pay it back."</li>
</ul>
<p>If the request is about a paluwagan or an "investment" with big returns, first read {G:paluwagan-nang-ligtas|running a safe paluwagan} and the {G:paano-malaman-kung-investment-scam|investment scam warning signs}.</p>
<h2 id="kasulatan">A simple written loan agreement</h2>
<p>You do not need a lawyer for a simple agreement. A clear note signed by both, ideally with a witness, is enough:</p>
<div class="tipb"><p>I, <b>[borrower\'s name]</b>, of <b>[address]</b>, borrowed <b>₱[amount]</b> from <b>[lender\'s name]</b> on <b>[date]</b>. I will pay <b>₱[installment]</b> every <b>[date, for example the 15th and 30th of the month]</b> starting <b>[date]</b> until fully paid. <b>[No interest / Interest of __% a month.]</b></p><p>Borrower\'s signature · Lender\'s signature · Witness\'s signature · Date</p></div>
<p>Make two copies. Record every payment and give or ask for a receipt, even handwritten or a screenshot of the transfer.</p>
{CTA}
<h2 id="hindi">If the borrower does not pay</h2>
<ol>
<li><b>Remind them kindly</b>, in private, not in a group chat or on Facebook. Shaming does not help and can cause problems for you.</li>
<li><b>Offer a new, smaller payment plan</b> if they are truly struggling.</li>
<li><b>Send a written demand</b> with the amount and a deadline.</li>
<li><b>Barangay first.</b> If you both live in the same city or municipality, you usually must go through barangay conciliation (Katarungang Pambarangay) before filing a case.</li>
<li><b>Small claims.</b> If nothing is settled at the barangay, you can file a small claims case for up to ₱1,000,000, with no lawyers at the hearing. Free forms in Tagalog are on the Supreme Court\'s website.</li>
</ol>
<p>Remember: no one goes to jail just for a debt. The point of the process is to get paid, not to get even.</p>
''',
  'faq':[('Does a loan to a relative need to be in writing?','It is not required, but it helps a lot. A simple note with the amount, dates and installments, signed by both with a witness, prevents disputes and can be used at the barangay or in small claims.'),
   ('Can I charge interest on a loan to a friend?','Under the Civil Code, no interest is due unless it was agreed in writing. If there is interest, write it down.'),
   ('How do I say no to a relative asking for a loan?','Say directly and kindly that you cannot right now because your money is already allotted. You can also offer other help, or give a small amount that does not need to be repaid.'),
   ('What if a relative does not pay me back?','Remind them privately, offer a new payment plan, send a written demand, go through the barangay, and if needed file a small claims case for up to ₱1,000,000.')]}},
# ---------------------------------------------------------------- CIC
{'grp':'utang','date':'2026-12-21','tl_slug':'credit-report-at-credit-score-cic','en_slug':'cic-credit-report-and-credit-score',
 'cta_href':'/hiram/#plano','cta_btn':('Gumawa ng plano sa Hiram','Make a plan in Hiram'),
 'refs':['cic_about','cic_faq','cic_online','cic_d2c'],
 'tl':{'title':'CIC credit report at credit score: paano kunin, ayusin at pagandahin',
  'desc':'Ano ang CIC credit report at credit score, paano ito kunin online (₱235 sa CIBI), paano i-dispute ang mali nang libre, at paano pagandahin ang record pagkatapos ng utang.',
  'lede':'Bago ka pautangin ng bangko, credit card, Pag-IBIG housing o kahit ng ilang lending app, tinitingnan nila ang credit record mo. Ang Credit Information Corporation (CIC) ang ahensya ng gobyerno na nag-iipon nito. Narito kung paano makita ang sa iyo at paano ito pagandahin.',
  'toc':[('ano','Ano ang CIC credit report'),('kunin','Paano kunin'),('mali','Kung may mali'),('ayusin','Paano pagandahin ang record')],
  'cta':'Ang pinakamabilis na paraan para gumanda ang credit record ay matapos ang utang nang walang late. Gumawa ng plano sa Hiram.',
  'body':'''<h2 id="ano">Ano ang CIC credit report at credit score</h2>
<ul>
<li><b>Credit report:</b> buod ng mga loan at obligasyon mo na isinumite ng mga bangko, lending company at iba pang kasaling institusyon sa CIC, ayon sa Republic Act 9510. Kasama ang mga loan, credit card, at iba pang obligasyon na puwedeng kolektahin ng CIC, pati kung paano ka nagbabayad.</li>
<li><b>Credit score:</b> numerong kinukuwenta ng mga accredited credit bureau mula sa credit report mo. Kung walang loan transaction sa credit report mo sa nakaraang dalawang taon, walang credit score na mabubuo.</li>
<li><b>Sino ang makakakita:</b> ikaw, at ang institusyong pinapayagan mo kapag nag-a-apply ka ng loan. Hindi ito bukas sa publiko.</li>
</ul>
<h2 id="kunin">Paano kunin ang CIC credit report mo</h2>
<ol>
<li><b>Sa CIBI App</b> (accredited credit bureau ng CIC): mag-register, i-upload ang ID, at dumaan sa video call para sa verification. Hindi kailangang pumunta sa opisina. Ipapadala ang report sa email mo.</li>
<li><b>Bayad:</b> ₱235 (VAT inclusive) para sa credit report na may credit score, ayon sa FAQ ng CIC.</li>
<li><b>Direct to Consumer (D2C) Program:</b> may ilang bangko at lending company na nagbibigay ng CIC credit report sa sarili nilang borrowers. Tingnan ang listahan sa website ng CIC.</li>
</ol>
<div class="warn"><b>Mag-ingat sa nagbebenta ng "credit report" o "credit repair"</b> sa social media. Walang makakapagbura ng totoong record kapalit ng bayad. Sa opisyal na paraan lang kumuha.</div>
<h2 id="mali">Kung may mali sa credit report mo</h2>
<p>Halimbawa: may loan na hindi mo kinuha (posibleng identity theft), bayad na pero nakalistang hindi pa, o maling halaga. Mag-file ng dispute online sa Online Dispute Resolution ng CIC sa creditinfo.gov.ph. <b>Libre ang pag-file ng dispute.</b> Ihanda ang patunay: Certificate of Full Payment, resibo, o statement.</p>
<p>Kung may loan sa pangalan mo na hindi mo kinuha, i-report din agad sa lender at basahin ang {G:na-scam-sa-gcash-o-bangko|gabay kapag na-scam}.</p>
{CTA}
<h2 id="ayusin">Paano pagandahin ang credit record</h2>
<ul>
<li><b>Magbayad sa oras, buwan-buwan.</b> Ito ang pinakamahalaga. Mag-set ng paalala o auto-debit.</li>
<li><b>Ayusin ang past due na utang.</b> Makipag-ayos at magbayad, at humingi ng Certificate of Full Payment. Basahin ang {G:hindi-makabayad-ng-utang|paano makipag-ayos}.</li>
<li><b>Panatilihing mababa ang gamit sa credit card</b> kumpara sa credit limit, at buo ang bayad kung kaya.</li>
<li><b>Huwag mag-apply sa maraming loan nang sabay.</b> Maraming application sa maikling panahon ay puwedeng tingnan ng lender na senyales ng problema sa pera.</li>
<li><b>Huwag magpahiram ng pangalan</b> para sa loan ng iba, at mag-ingat sa pagiging co-maker.</li>
<li><b>Bigyan ng panahon.</b> Ang magandang record ay nabubuo sa tuloy-tuloy na tamang bayad, hindi sa isang buwan.</li>
</ul>
<p>Kung wala ka pang anumang loan, hindi ito masama. Hindi kailangang mangutang para lang "magka-credit score." Ang mahalaga ay handa kang magbayad sa oras kapag kailangan mo nang mangutang, gaya ng housing loan.</p>
''',
  'faq':[('Ano ang CIC?','Ang Credit Information Corporation, ang ahensya ng gobyerno na nag-iipon ng credit information mula sa mga bangko, lending company at iba pang institusyon, ayon sa Republic Act 9510.'),
   ('Paano kunin ang CIC credit report ko?','Sa CIBI App: mag-register, i-upload ang ID at dumaan sa video call para sa verification. ₱235 ang credit report na may credit score, at ipapadala ito sa email mo.'),
   ('Paano kung may mali sa credit report ko?','Mag-file ng dispute online sa Online Dispute Resolution ng CIC. Libre ito. Ihanda ang patunay gaya ng resibo o Certificate of Full Payment.'),
   ('Bakit wala akong credit score?','Kung walang loan transaction sa credit report mo sa nakaraang dalawang taon, walang credit score na mabubuo. Puwede mo pa ring kunin ang credit report mo.'),
   ('Paano pagandahin ang credit score?','Magbayad sa oras buwan-buwan, ayusin ang past due na utang, panatilihing mababa ang gamit sa credit card, at huwag mag-apply sa maraming loan nang sabay.')]},
 'en':{'title':'CIC credit report and credit score: how to get, fix and improve yours',
  'desc':'What the CIC credit report and credit score are, how to get yours online (₱235 through CIBI), how to dispute errors for free, and how to rebuild your record after debt in the Philippines.',
  'lede':'Before a bank, credit card issuer, Pag-IBIG housing or even some lending apps lend to you, they check your credit record. The Credit Information Corporation (CIC) is the government agency that collects it. Here is how to see yours and how to improve it.',
  'toc':[('ano','What the CIC credit report is'),('kunin','How to get it'),('mali','If something is wrong'),('ayusin','How to improve your record')],
  'cta':'The fastest way to improve your credit record is to finish your debts with no late payments. Make a plan in Hiram.',
  'body':'''<h2 id="ano">What the CIC credit report and credit score are</h2>
<ul>
<li><b>Credit report:</b> a summary of your loans and obligations submitted to the CIC by banks, lending companies and other participating institutions, under Republic Act 9510. It includes loans, credit cards and other obligations the CIC may collect, along with how you pay.</li>
<li><b>Credit score:</b> a number computed by accredited credit bureaus from your credit report. If your report has no loan transactions in the last two years, no credit score can be generated.</li>
<li><b>Who can see it:</b> you, and the institution you authorize when you apply for a loan. It is not public.</li>
</ul>
<h2 id="kunin">How to get your CIC credit report</h2>
<ol>
<li><b>Through the CIBI App</b> (a CIC-accredited credit bureau): register, upload your ID, and do a video call for verification. No office visit is needed. The report is sent to your email.</li>
<li><b>Cost:</b> ₱235 (VAT inclusive) for a credit report with credit score, according to the CIC\'s FAQ.</li>
<li><b>Direct to Consumer (D2C) Program:</b> some banks and lending companies give CIC credit reports to their own borrowers. See the list on the CIC website.</li>
</ol>
<div class="warn"><b>Beware of people selling "credit reports" or "credit repair"</b> on social media. No one can erase a true record for a fee. Use official channels only.</div>
<h2 id="mali">If something on your credit report is wrong</h2>
<p>For example: a loan you never took (possible identity theft), a paid debt listed as unpaid, or a wrong amount. File a dispute online through the CIC\'s Online Dispute Resolution at creditinfo.gov.ph. <b>Filing a dispute is free.</b> Prepare proof: a Certificate of Full Payment, receipts or statements.</p>
<p>If there is a loan in your name that you did not take, report it to the lender right away and read the {G:na-scam-sa-gcash-o-bangko|guide for scam victims}.</p>
{CTA}
<h2 id="ayusin">How to improve your credit record</h2>
<ul>
<li><b>Pay on time, every month.</b> This matters most. Set reminders or auto-debit.</li>
<li><b>Settle past-due debts.</b> Negotiate and pay, and ask for a Certificate of Full Payment. Read {G:hindi-makabayad-ng-utang|how to negotiate}.</li>
<li><b>Keep credit card use low</b> compared with your limit, and pay in full if you can.</li>
<li><b>Do not apply for many loans at once.</b> Many applications in a short time can look to lenders like a sign of money trouble.</li>
<li><b>Do not lend your name</b> for someone else\'s loan, and be careful about co-making.</li>
<li><b>Give it time.</b> A good record is built by steady on-time payments, not in a month.</li>
</ul>
<p>If you have never had a loan, that is not a bad thing. You do not need to borrow just to "build a credit score." What matters is being ready to pay on time when you do need to borrow, such as for a housing loan.</p>
''',
  'faq':[('What is the CIC?','The Credit Information Corporation, the government agency that collects credit information from banks, lending companies and other institutions under Republic Act 9510.'),
   ('How do I get my CIC credit report?','Through the CIBI App: register, upload your ID and do a video call for verification. A credit report with credit score costs ₱235 and is sent to your email.'),
   ('What if my credit report has an error?','File a dispute online through the CIC\'s Online Dispute Resolution. It is free. Prepare proof such as receipts or a Certificate of Full Payment.'),
   ('Why do I have no credit score?','If your credit report has no loan transactions in the last two years, no credit score can be generated. You can still get your credit report.'),
   ('How do I improve my credit score?','Pay on time every month, settle past-due debts, keep credit card use low, and do not apply for many loans at once.')]}},
# ---------------------------------------------------------------- stay out of debt
{'grp':'utang','date':'2026-12-21','tl_slug':'paano-hindi-na-bumalik-sa-utang','en_slug':'how-to-stay-out-of-debt',
 'cta_href':'/sahod/','cta_btn':('Buksan ang Sahod','Open Sahod'),
 'refs':['bsp_1242','pdic'],
 'tl':{'title':'Paano hindi na bumalik sa utang: 9 na gawi pagkatapos maging debt-free',
  'desc':'Pagkatapos mabayaran ang utang: ituloy ang hulog bilang ipon, sinking fund para sa Pasko at enrollment, emergency fund, mag-ingat sa buy now pay later at installment, at mga patakaran sa sarili.',
  'lede':'Ang pagbayad ng huling utang ay malaking tagumpay. Pero maraming bumabalik sa utang sa loob ng isang taon, dahil hindi nagbago ang gawi o dumating ang Pasko, enrollment o emergency nang walang nakatabi. Narito kung paano manatiling malaya.',
  'toc':[('ituloy','Ituloy ang hulog, sa sarili mo na'),('sinking','Sinking fund para sa alam mong darating'),('bnpl','Buy now pay later at installment'),('patakaran','Mga patakaran sa sarili'),('pamilya','Pamilya at pagtulong')],
  'cta':'Alamin ang eksaktong take-home pay mo sa Sahod, at hatiin ito sa budget, emergency fund at sinking funds.',
  'body':'''<h2 id="ituloy">1. Ituloy ang hulog, pero sa sarili mo na</h2>
<p>Sanay ka nang mabuhay nang wala ang perang ibinabayad mo sa utang. Huwag itong ibalik sa gastos. Kung ₱3,000 kada buwan ang hulog mo dati, ilipat ito sa ipon sa parehong petsa. Sa loob ng isang taon, <b>₱36,000</b> na ang ipon mo, bago pa ang interes.</p>
<h2 id="emergency">2. Buuin ang buong emergency fund</h2>
<p>Ang karamihan sa bagong utang ay galing sa biglang gastos: ospital, sirang motor, nawalan ng trabaho. Buuin ang 3 hanggang 6 na buwang gastos sa bangko o digital bank na insured ng PDIC. Basahin ang {G:magkano-ang-emergency-fund|gabay sa emergency fund} at ang {G:saan-ilalagay-ang-ipon|saan ilalagay ang ipon}.</p>
<h2 id="sinking">3. Sinking fund para sa alam mong darating</h2>
<p>Hindi emergency ang Pasko, enrollment, kaarawan, fiesta, rehistro ng sasakyan at taunang insurance. Alam mong darating ang mga ito. Hatiin ang halaga sa bilang ng buwan bago ito dumating, at itabi buwan-buwan.</p>
'''+T(['Gastos','Halaga','Ilang buwan pa','Itabi kada buwan'],[
 ['Pasko (regalo, Noche Buena)','₱12,000','12','₱1,000'],
 ['Enrollment at gamit sa eskuwela','₱9,000','6','₱1,500'],
 ['Rehistro ng motor','₱2,400','12','₱200']])+'''
<p>Puwedeng hiwalay na "pocket" o "goal" sa digital bank ang bawat isa, o sobre sa bahay.</p>
{CTA}
<h2 id="bnpl">4. Mag-ingat sa buy now pay later at installment</h2>
<ul>
<li><b>Utang pa rin ito.</b> Ang "pay later" sa shopping app o e-wallet ay loan. Kapag hindi nabayaran, may multa at puwedeng ma-report sa credit record mo.</li>
<li><b>Nagpapatong-patong.</b> Tatlong maliit na hulugan na ₱500 ay ₱1,500 kada buwan. Ilista ang lahat ng installment kasama ng ibang bayarin.</li>
<li><b>"0% interest" ay may kapalit minsan:</b> processing fee, mas mataas na presyo kaysa sa cash, o multa kapag na-late. Kuwentahin ang kabuuan sa <a href="/hiram/">Hiram</a>.</li>
<li><b>Ang credit card installment</b> ay may add-on rate na puwedeng umabot sa 1.5% kada buwan.</li>
<li><b>Patakaran:</b> mag-installment lang para sa kailangan, hindi sa luho, at kung kaya mo na sanang bayaran nang buo pero mas gusto mong hatiin.</li>
</ul>
<h2 id="patakaran">5 hanggang 8. Mga patakaran sa sarili</h2>
<ul>
<li><b>Ang 30-araw na patakaran.</b> Para sa anumang gusto (hindi kailangan) na higit sa ₱2,000, maghintay ng 30 araw. Kung gusto mo pa rin at may ipon ka, bilhin.</li>
<li><b>Walang utang para sa luho at handaan.</b> Ang selebrasyon ay dapat galing sa ipon, hindi sa loan.</li>
<li><b>Huwag palakihin ang gastos kapag tumaas ang sahod.</b> Ilagay muna ang kalahati ng dagdag sa ipon o MP2. Basahin ang {G:pag-ibig-mp2|gabay sa MP2}.</li>
<li><b>Budget bawat sahod.</b> Isulat bago gumastos. Gamitin ang {G:budget-ng-sahod-kada-kinsenas|budget kada kinsenas} o ang {G:50-30-20-at-iba-pang-paraan-ng-budget|50-30-20}.</li>
</ul>
<h2 id="pamilya">9. Pamilya at pagtulong</h2>
<p>Mahirap tumanggi sa pamilya, at madalas dito nagsisimula ang bagong utang. Magtakda ng halagang "pantulong" sa budget bawat buwan, at doon lang kumuha. Kapag ubos na, ubos na. Huwag mangutang para may maipautang, at mag-isip nang mabuti bago maging co-maker. Basahin ang {G:utang-sa-kamag-anak-at-kaibigan|utang sa kamag-anak at kaibigan}.</p>
<p>Kung kailangan mo talagang mangutang sa hinaharap, piliin ang pinakamura at may malinaw na plano ng pagbayad bago pa pumirma. Basahin ang {G:saan-pinakamura-mangutang|saan pinakamura mangutang}.</p>
''',
  'faq':[('Ano ang gagawin pagkatapos mabayaran ang lahat ng utang?','Ituloy ang dating hulog pero ilagay na sa ipon, buuin ang emergency fund na 3 hanggang 6 na buwang gastos, at gumawa ng sinking fund para sa Pasko, enrollment at iba pang alam mong darating.'),
   ('Ano ang sinking fund?','Ipon para sa gastos na alam mong darating, gaya ng Pasko, enrollment o rehistro ng sasakyan. Hinahati ang halaga sa bilang ng buwan bago ito dumating at itinatabi buwan-buwan.'),
   ('Utang ba ang buy now pay later?','Oo. Loan ito kahit maliit ang hulog. Kapag hindi nabayaran sa oras, may multa at puwedeng maapektuhan ang credit record mo.'),
   ('Paano iwasang mangutang ulit tuwing Pasko?','Mag-ipon buwan-buwan para sa Pasko. Halimbawa, ₱1,000 kada buwan sa loob ng 12 buwan ay ₱12,000 para sa regalo at Noche Buena.')]},
 'en':{'title':'How to stay out of debt: 9 habits after becoming debt-free',
  'desc':'After paying off your debts: keep the payment going as savings, sinking funds for Christmas and enrollment, an emergency fund, care with buy now pay later and installments, and personal money rules.',
  'lede':'Paying off your last debt is a huge win. But many people fall back into debt within a year, because their habits did not change or Christmas, enrollment or an emergency came with nothing set aside. Here is how to stay free.',
  'toc':[('ituloy','Keep paying, to yourself'),('sinking','Sinking funds for what you know is coming'),('bnpl','Buy now pay later and installments'),('patakaran','Personal rules'),('pamilya','Family and helping others')],
  'cta':'Check your exact take-home pay in Sahod, then split it into your budget, emergency fund and sinking funds.',
  'body':'''<h2 id="ituloy">1. Keep paying, but to yourself</h2>
<p>You are already used to living without the money that went to debt. Do not let it slip back into spending. If you were paying ₱3,000 a month, move it to savings on the same date. In a year you have <b>₱36,000</b> saved, before interest.</p>
<h2 id="emergency">2. Build the full emergency fund</h2>
<p>Most new debt comes from surprise expenses: a hospital bill, a broken motorcycle, a lost job. Build 3 to 6 months of expenses in a PDIC-insured bank or digital bank. Read the {G:magkano-ang-emergency-fund|emergency fund guide} and {G:saan-ilalagay-ang-ipon|where to put your savings}.</p>
<h2 id="sinking">3. Sinking funds for what you know is coming</h2>
<p>Christmas, enrollment, birthdays, fiestas, vehicle registration and yearly insurance are not emergencies. You know they are coming. Divide the amount by the months left and set it aside monthly.</p>
'''+T(['Expense','Amount','Months to go','Set aside monthly'],[
 ['Christmas (gifts, Noche Buena)','₱12,000','12','₱1,000'],
 ['Enrollment and school supplies','₱9,000','6','₱1,500'],
 ['Motorcycle registration','₱2,400','12','₱200']])+'''
<p>Each can be a separate "pocket" or "goal" in a digital bank, or an envelope at home.</p>
{CTA}
<h2 id="bnpl">4. Be careful with buy now pay later and installments</h2>
<ul>
<li><b>It is still debt.</b> "Pay later" in a shopping app or e-wallet is a loan. If unpaid, there are penalties and it can be reported on your credit record.</li>
<li><b>It stacks up.</b> Three small ₱500 installments are ₱1,500 a month. List every installment with your other bills.</li>
<li><b>"0% interest" sometimes has a catch:</b> a processing fee, a higher price than cash, or penalties when late. Compute the total in <a href="/hiram/">Hiram</a>.</li>
<li><b>Credit card installments</b> can carry an add-on rate of up to 1.5% a month.</li>
<li><b>Rule:</b> use installments only for needs, not wants, and only if you could have paid in full but prefer to split it.</li>
</ul>
<h2 id="patakaran">5 to 8. Personal rules</h2>
<ul>
<li><b>The 30-day rule.</b> For any want (not a need) over ₱2,000, wait 30 days. If you still want it and have the savings, buy it.</li>
<li><b>No debt for luxuries and parties.</b> Celebrations come from savings, not loans.</li>
<li><b>Do not grow your spending when your pay goes up.</b> Put at least half of a raise into savings or MP2 first. Read the {G:pag-ibig-mp2|MP2 guide}.</li>
<li><b>Budget every payday.</b> Write it before spending. Use the {G:budget-ng-sahod-kada-kinsenas|semi-monthly budget} or {G:50-30-20-at-iba-pang-paraan-ng-budget|50-30-20}.</li>
</ul>
<h2 id="pamilya">9. Family and helping others</h2>
<p>It is hard to say no to family, and that is often where new debt starts. Set a monthly "help" amount in your budget and give only from it. When it is used up, it is used up. Do not borrow in order to lend, and think hard before co-making. Read {G:utang-sa-kamag-anak-at-kaibigan|owing family and friends}.</p>
<p>If you truly need to borrow in the future, choose the cheapest option and have a clear payment plan before signing. Read {G:saan-pinakamura-mangutang|the cheapest way to borrow}.</p>
''',
  'faq':[('What should I do after paying off all my debts?','Keep making the old payment but put it into savings, build an emergency fund of 3 to 6 months of expenses, and set up sinking funds for Christmas, enrollment and other expenses you know are coming.'),
   ('What is a sinking fund?','Savings for an expense you know is coming, such as Christmas, enrollment or vehicle registration. You divide the amount by the months left and set it aside monthly.'),
   ('Is buy now pay later a debt?','Yes. It is a loan even if the payments are small. If you pay late, there are penalties and your credit record can be affected.'),
   ('How do I avoid borrowing every Christmas?','Save monthly for Christmas. For example, ₱1,000 a month for 12 months gives ₱12,000 for gifts and Noche Buena.')]}},
]

# Turn {G:tagalog-slug|text} into links (Tagalog or English URL).
_EN={'magkano-ang-emergency-fund':'how-much-emergency-fund-philippines','paano-makaalis-sa-utang-sa-online-loan':'how-to-get-out-of-online-loan-debt',
 'hinaharass-ng-online-lending-app':'online-lending-app-harassment-your-rights','saan-pinakamura-mangutang':'cheapest-way-to-borrow-money-philippines',
 'tunay-na-interes-ng-online-loan':'true-cost-of-online-loans','5-6-tunay-na-interes':'5-6-lending-true-interest','sss-salary-loan':'sss-salary-loan-guide',
 'pag-ibig-multi-purpose-loan':'pag-ibig-multi-purpose-loan-guide','budget-ng-sahod-kada-kinsenas':'semi-monthly-budget-tithe-and-savings',
 '50-30-20-at-iba-pang-paraan-ng-budget':'50-30-20-budget-rule-philippines','budget-kung-arawan-o-hindi-regular-ang-kita':'budgeting-with-daily-or-irregular-income',
 'paano-mag-ipon-kahit-maliit-ang-kita':'how-to-save-money-on-a-small-income','paano-malaman-kung-investment-scam':'how-to-spot-an-investment-scam-philippines',
 'paluwagan-nang-ligtas':'how-to-run-a-safe-paluwagan','saan-ilalagay-ang-ipon':'where-to-put-your-savings-philippines','na-scam-sa-gcash-o-bangko':'scammed-gcash-or-bank-what-to-do',
 'paano-kuwentahin-ang-13th-month-pay':'how-to-compute-13th-month-pay','pag-ibig-mp2':'pag-ibig-mp2-savings-guide'}
for _g in U: _EN[_g['tl_slug']]=_g['en_slug']
def _links(body,en):
    def f(m):
        slug,text=m.group(1),m.group(2)
        if slug not in _EN: raise KeyError('pera_utang.py: unknown guide link '+slug)
        return '<a href="/guides/'+('en/'+_EN[slug] if en else slug)+'/">'+text+'</a>'
    return _re.sub(r'\{G:([a-z0-9-]+)\|([^}]*)\}',f,body)
for _g in U:
    for _l in ('tl','en'): _g[_l]['body']=_links(_g[_l]['body'],_l=='en')
GUIDES+=U
