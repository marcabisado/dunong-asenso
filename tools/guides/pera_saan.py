# "Saan ilalagay ang ipon" guides (pera_gen.py). TL = Tagalog/Taglish, EN = English.
# Scenario figures are computed with the same method as Sahod's MP2 calculator (dividend credited yearly,
# monthly deposits earn for the months they are in). Check them with: python3 tools/guides/pera_check.py
GUIDES+=[
# ---------------------------------------------------------------- hub
{'grp':'saan','tl_slug':'saan-ilalagay-ang-ipon','en_slug':'where-to-put-your-savings-philippines',
 'cta_href':('/sahod/#mp2','/sahod/#mp2'),'cta_btn':('Kuwentahin ang MP2 sa Sahod','Compute MP2 in Sahod'),
 'refs':['pdic','mp2_faq','mp2_tc','pna_mp2_25','dof_cmepa','rtb32','ic_pera','infl_nov','db_rates','bpi_uitf'],
 'tl':{'title':'Saan ilalagay ang ipon: gabay ayon sa kung kailan mo kailangan ang pera',
  'desc':'Saan dapat ilagay ang ipon sa Pilipinas: emergency fund, digital bank, time deposit, Pag-IBIG MP2, Retail Treasury Bonds, PERA, UITF at stocks, ayon sa kung kailan mo kailangan ang pera, may mga halimbawa.',
  'lede':'Walang iisang "pinakamagandang" lalagyan ng ipon. Ang tamang sagot ay depende sa isang tanong: kailan mo kakailanganin ang pera? Ganito pumili.',
  'toc':[('tanong','Ang unang tanong'),('hagdan','Ang hagdan ng ipon'),('talaan','Talaan ayon sa panahon'),('sitwasyon','Mga sitwasyon'),('ngayon','Ngayong mataas ang inflation')],
  'cta':'Gusto mong makita kung magkano ang ipon mo sa MP2 pagkalipas ng 5 taon? Kuwentahin sa Sahod.',
  'body':'''<h2 id="tanong">Ang unang tanong: kailan mo kailangan ang pera?</h2>
<p>Tatlong bagay ang laging nagtatalo sa anumang lalagyan ng ipon: <b>kaligtasan</b>, <b>kung gaano kabilis makuha</b>, at <b>kita</b>. Halos imposibleng makuha ang tatlo nang sabay. Ang mataas ang kita ay kadalasang naka-lock o puwedeng bumaba. Ang madaling makuha ay kadalasang maliit ang kita.</p>
<p>Kaya hatiin ang ipon ayon sa layunin at petsa: pang-emergency (anumang oras), may takdang petsa (1 hanggang 3 taon), at pangmatagalan (5 taon pataas).</p>
<h2 id="hagdan">Ang hagdan ng ipon</h2>
<ol>
<li><b>Maliit na emergency fund (₱5,000 pataas)</b> sa digital bank o bangko.</li>
<li><b>Bayaran ang mahal na utang</b> (credit card, online loan, 5-6). Walang ipon na kumikita nang kasing-laki ng interes nila.</li>
<li><b>Buong emergency fund: 3 hanggang 6 na buwang gastos.</b></li>
<li><b>Ipon na may petsa</b> (tuition, downpayment, pamasko): savings, time deposit, o Retail Treasury Bonds na tugma ang maturity.</li>
<li><b>Pangmatagalan (5 taon pataas):</b> Pag-IBIG MP2, PERA kung nagbabayad ka ng income tax, at kung handa sa pagtaas-baba, UITF o stocks.</li>
</ol>
<h2 id="talaan">Talaan ayon sa kung kailan mo kailangan ang pera</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Kailan kailangan</th><th>Bagay na lalagyan</th><th>Karaniwang kita (Disyembre 2026)</th><th>Ingat</th></tr></thead><tbody>
<tr><td>Anumang oras (emergency)</td><td>Savings sa digital bank o bangko</td><td>Mga 3% hanggang 4% kada taon sa digital banks; 0.0625% sa regular savings ng malalaking bangko. May 20% tax ang interes.</td><td>Insured ng PDIC hanggang ₱1 milyon kada depositor kada bangko</td></tr>
<tr><td>6 na buwan hanggang 2 taon</td><td>Time deposit</td><td>Depende sa bangko at promo; tingnan ang kasalukuyang rate. May 20% tax.</td><td>Puwedeng may multa o mawala ang interes kapag kinuha nang maaga</td></tr>
<tr><td>2 hanggang 5 taon</td><td>Retail Treasury Bonds (RTB)</td><td>RTB 32 (Okt. 2026): 6.875% kada taon bago ang 20% tax, binabayaran kada 3 buwan</td><td>Mabibili lang sa panahon ng alok, o sa secondary market sa presyong nagbabago</td></tr>
<tr><td>5 taon pataas</td><td>Pag-IBIG MP2</td><td>7.12% para sa 2025, walang tax. Taon-taon idinedeklara, hindi garantisado.</td><td>5 taong termino; kalahati ng dibidendo ang mawawala kapag kinuha nang maaga sa dahilang wala sa listahan</td></tr>
<tr><td>Pagreretiro (edad 55)</td><td>PERA</td><td>Depende sa pondong pipiliin; 5% tax credit sa hulog</td><td>May multa kapag kinuha bago mag-55 at bago ang 5 taon ng hulog</td></tr>
<tr><td>5 hanggang 10 taon pataas, handa sa pagbaba</td><td>UITF, mutual fund, stocks</td><td>Walang garantiya; puwedeng tumaas o bumaba</td><td>Hindi insured ng PDIC</td></tr>
</tbody></table></div>
{CTA}
<h2 id="sitwasyon">Mga sitwasyon</h2>
<ul>
<li><b>Si Ana, ₱1,000 kada buwan, wala pang emergency fund.</b> Lahat muna sa digital bank savings hanggang may 3 buwang gastos. Saka simulan ang ₱500 kada buwan sa MP2.</li>
<li><b>Si Rico, kailangan ng ₱30,000 para sa tuition sa Hunyo.</b> Time deposit o savings. Huwag sa MP2 o stocks: masyadong maikli ang panahon.</li>
<li><b>Si Liza at Mark, may ₱50,000 na hindi gagalawin nang 5 taon.</b> MP2 ang karaniwang pinakamataas ang kita sa mga ligtas na opsyon ngayon. Basahin ang <a href="/guides/mp2-vs-digital-bank-vs-time-deposit-vs-rtb/">paghahambing ng MP2, digital bank, time deposit at RTB</a>.</li>
<li><b>Si Lolo Ramon, retirado, gusto ng regular na kita.</b> Ang RTB ay nagbabayad ng interes kada 3 buwan. Mag-iwan pa rin ng emergency fund sa bangko.</li>
<li><b>Si Carlo, 25 taong gulang, may emergency fund at MP2 na.</b> Puwede nang maglagay ng maliit na halaga buwan-buwan sa index fund (UITF) para sa 10 taon pataas, basta handa siyang makitang bumaba ito paminsan-minsan.</li>
</ul>
<h2 id="ngayon">Ngayong mataas ang inflation</h2>
<p>7.4% ang inflation noong Nobyembre 2026. Ibig sabihin, ang perang nasa savings na kumikita ng mga 2.8% pagkatapos ng tax ay nababawasan ang nabibili bawat taon. Hindi ito dahilan para hindi mag-ipon: ang emergency fund ay para sa kaligtasan, hindi sa kita. Pero ang perang hindi mo kakailanganin nang ilang taon ay mas mainam ilipat sa mas mataas ang kita gaya ng MP2. Basahin ang <a href="/guides/ipon-at-inflation/">gabay sa ipon at inflation</a>.</p>
<div class="warn"><b>Iwasan:</b> "investment" na nangangakong garantisadong mataas ang kita buwan-buwan. Walang ligtas na lalagyan na nagbibigay ng 5% kada buwan. Basahin ang <a href="/guides/paano-malaman-kung-investment-scam/">gabay sa investment scam</a>.</div>
''',
  'faq':[('Saan pinakamainam ilagay ang ipon?','Depende sa kung kailan mo ito kailangan. Emergency fund sa digital bank o bangko; ipon na may petsa sa time deposit o RTB; pangmatagalang ipon (5 taon pataas) sa MP2 o PERA.'),
   ('Ano ang uunahin, MP2 o emergency fund?','Emergency fund. Limang taon ang termino ng MP2 at may multa sa dibidendo kapag kinuha nang maaga.'),
   ('Ligtas ba ang ipon sa digital bank?','Ang mga bangkong may lisensya ng BSP, kasama ang digital banks, ay insured ng PDIC hanggang ₱1 milyon kada depositor kada bangko.'),
   ('Magandang ipon ba ang stocks?','Para lang sa perang hindi mo kakailanganin nang 5 hanggang 10 taon at handa kang makitang bumaba ang halaga. Hindi ito insured ng PDIC.')]},
 'en':{'title':'Where to put your savings: a guide by when you need the money',
  'desc':'Where to put your savings in the Philippines: emergency fund, digital banks, time deposits, Pag-IBIG MP2, Retail Treasury Bonds, PERA, UITFs and stocks, chosen by when you will need the money, with examples.',
  'lede':'There is no single "best" place for savings. The right answer depends on one question: when will you need the money? Here is how to choose.',
  'toc':[('tanong','The first question'),('hagdan','The savings ladder'),('talaan','Table by time'),('sitwasyon','Scenarios'),('ngayon','With high inflation')],
  'cta':'Want to see how much your MP2 savings will be after 5 years? Compute it in Sahod.',
  'body':'''<h2 id="tanong">The first question: when do you need the money?</h2>
<p>Every place to keep savings trades off three things: <b>safety</b>, <b>how fast you can get it</b>, and <b>earnings</b>. You almost never get all three. High earnings usually mean locked-in money or prices that can fall. Easy access usually means low earnings.</p>
<p>So split your savings by goal and date: emergency (any time), dated goals (1 to 3 years), and long-term (5 years or more).</p>
<h2 id="hagdan">The savings ladder</h2>
<ol>
<li><b>A small emergency fund (₱5,000 or more)</b> in a digital bank or bank.</li>
<li><b>Pay off expensive debt</b> (credit card, online loan, 5-6). No savings option earns as much as their interest costs.</li>
<li><b>A full emergency fund: 3 to 6 months of expenses.</b></li>
<li><b>Dated savings</b> (tuition, downpayment, Christmas): savings, a time deposit, or Retail Treasury Bonds with a matching maturity.</li>
<li><b>Long-term (5 years or more):</b> Pag-IBIG MP2, PERA if you pay income tax, and if you can handle ups and downs, UITFs or stocks.</li>
</ol>
<h2 id="talaan">Table by when you need the money</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>When you need it</th><th>Good fit</th><th>Typical earnings (December 2026)</th><th>Watch out</th></tr></thead><tbody>
<tr><td>Any time (emergency)</td><td>Savings at a digital bank or bank</td><td>About 3% to 4% a year at digital banks; 0.0625% on regular savings at big banks. Interest is taxed 20%.</td><td>PDIC-insured up to ₱1 million per depositor per bank</td></tr>
<tr><td>6 months to 2 years</td><td>Time deposit</td><td>Depends on the bank and promo; check current rates. Taxed 20%.</td><td>There may be a penalty or lost interest if you withdraw early</td></tr>
<tr><td>2 to 5 years</td><td>Retail Treasury Bonds (RTB)</td><td>RTB 32 (Oct. 2026): 6.875% a year before the 20% tax, paid every 3 months</td><td>Sold only during an offer period, or on the secondary market at changing prices</td></tr>
<tr><td>5 years or more</td><td>Pag-IBIG MP2</td><td>7.12% for 2025, tax-free. Declared every year, not guaranteed.</td><td>5-year term; half the dividends are lost if you withdraw early for a reason not on the list</td></tr>
<tr><td>Retirement (age 55)</td><td>PERA</td><td>Depends on the fund you choose; 5% tax credit on contributions</td><td>Penalty if withdrawn before age 55 and before 5 years of contributions</td></tr>
<tr><td>5 to 10 years or more, ready for drops</td><td>UITFs, mutual funds, stocks</td><td>No guarantee; can go up or down</td><td>Not PDIC-insured</td></tr>
</tbody></table></div>
{CTA}
<h2 id="sitwasyon">Scenarios</h2>
<ul>
<li><b>Ana, ₱1,000 a month, no emergency fund yet.</b> Everything goes to digital bank savings until she has 3 months of expenses. Then she starts ₱500 a month in MP2.</li>
<li><b>Rico needs ₱30,000 for tuition in June.</b> A time deposit or savings. Not MP2 or stocks: the time is too short.</li>
<li><b>Liza and Mark have ₱50,000 they will not touch for 5 years.</b> MP2 is usually the highest earner among the safe options right now. Read the <a href="/guides/en/mp2-vs-digital-bank-vs-time-deposit-vs-rtb/">comparison of MP2, digital banks, time deposits and RTBs</a>.</li>
<li><b>Lolo Ramon, retired, wants regular income.</b> RTBs pay interest every 3 months. He still keeps an emergency fund in the bank.</li>
<li><b>Carlo, 25, already has an emergency fund and MP2.</b> He can put a small amount each month into an index fund (UITF) for 10 years or more, as long as he is ready to see it fall at times.</li>
</ul>
<h2 id="ngayon">With inflation this high</h2>
<p>Inflation was 7.4% in November 2026. That means money in savings earning about 2.8% after tax buys less every year. That is no reason to stop saving: an emergency fund is for safety, not earnings. But money you will not need for years is better moved to higher earners such as MP2. Read the <a href="/guides/en/savings-and-inflation-philippines/">guide on savings and inflation</a>.</p>
<div class="warn"><b>Avoid:</b> "investments" promising guaranteed high monthly returns. No safe option pays 5% a month. Read the <a href="/guides/en/how-to-spot-an-investment-scam-philippines/">investment scam guide</a>.</div>
''',
  'faq':[('Where is the best place to put savings?','It depends on when you need it. Emergency fund in a digital bank or bank; dated savings in a time deposit or RTB; long-term savings (5 years or more) in MP2 or PERA.'),
   ('Which comes first, MP2 or an emergency fund?','The emergency fund. MP2 has a 5-year term and a dividend penalty for early withdrawal.'),
   ('Are savings in a digital bank safe?','BSP-licensed banks, digital banks included, are PDIC-insured up to ₱1 million per depositor per bank.'),
   ('Are stocks a good place for savings?','Only for money you will not need for 5 to 10 years and when you are ready to see the value fall. Stocks are not PDIC-insured.')]}},
# ---------------------------------------------------------------- MP2 vs others
{'grp':'saan','tl_slug':'mp2-vs-digital-bank-vs-time-deposit-vs-rtb','en_slug':'mp2-vs-digital-bank-vs-time-deposit-vs-rtb',
 'cta_href':('/sahod/#mp2','/sahod/#mp2'),'cta_btn':('Kuwentahin ang MP2 sa Sahod','Compute MP2 in Sahod'),
 'refs':['pna_mp2_25','pna_mp2_24','pna_mp2_23','mp2_faq','mp2_tc','dof_cmepa','pdic','rtb32','rtb32_mb','db_rates','tonik_td','infl_nov'],
 'tl':{'title':'MP2 vs digital bank vs time deposit vs RTB: alin ang mas malaki ang kita (may mga sitwasyon)',
  'desc':'Paghahambing ng Pag-IBIG MP2, digital bank savings, time deposit at Retail Treasury Bonds pagkatapos ng 20% tax, may kuwenta para sa ₱1,000 kada buwan, ₱50,000 na isang bagsakan at ipong kailangan sa loob ng isang taon. Kailan mas mainam ang MP2 ngayon.',
  'lede':'Ang MP2 ay kadalasang panalo sa kita, pero hindi sa lahat ng sitwasyon. Narito ang kuwenta, pagkatapos ng tax, para makita kung kailan mas mainam ang MP2 at kailan ang iba.',
  'toc':[('tax','Ang epekto ng 20% tax'),('a','Sitwasyon A: ₱1,000 kada buwan'),('b','Sitwasyon B: ₱50,000'),('c','Sitwasyon C: kailangan sa 1 taon'),('d','Sitwasyon D: 2 hanggang 3 taon'),('kailan','Kailan mas mainam ang MP2')],
  'cta':'Subukan ang sarili mong halaga at dibidendo sa MP2 calculator ng Sahod.',
  'body':'''<h2 id="tax">Una: ang epekto ng 20% tax</h2>
<p>Mula Hulyo 1, 2025, sa ilalim ng CMEPA, 20% na final tax ang kinakaltas sa interes ng lahat ng deposito sa bangko, anuman ang haba, at sa interes ng RTB. Ang dibidendo ng MP2 ay <b>walang tax</b>. Kaya ihambing ang kita <b>pagkatapos ng tax</b>:</p>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Lalagyan</th><th>Rate bago tax</th><th>Pagkatapos ng 20% tax</th></tr></thead><tbody>
<tr><td>Digital bank savings (halimbawa)</td><td>3.5%</td><td>2.8%</td></tr>
<tr><td>Time deposit (halimbawa)</td><td>6%</td><td>4.8%</td></tr>
<tr><td>RTB 32 (Oktubre 2026)</td><td>6.875%</td><td>5.5%</td></tr>
<tr><td>Pag-IBIG MP2 (dibidendo para sa 2025)</td><td>7.12%</td><td>7.12% (walang tax)</td></tr>
</tbody></table></div>
<p>Para tumapat sa 7.12% na walang tax, kailangang <b>8.9%</b> bago tax ang isang deposito (7.12 ÷ 0.8). Bihira ang ganyang rate na walang kondisyon.</p>
<p>Ang mga rate ng digital bank at time deposit sa itaas ay halimbawa lang; iba-iba ito sa bawat bangko at nagbabago. Ang dibidendo ng MP2 ay taon-taong idinedeklara at hindi garantisado: 7.05% (2023), 7.10% (2024), 7.12% (2025).</p>
<h2 id="a">Sitwasyon A: ₱1,000 kada buwan sa loob ng 5 taon</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Lalagyan</th><th>Naipon</th><th>Kabuuan pagkatapos ng 5 taon</th></tr></thead><tbody>
<tr><td>Alkansya</td><td>₱60,000</td><td>₱60,000</td></tr>
<tr><td>Digital bank savings (2.8% pagkatapos ng tax)</td><td>₱60,000</td><td>mga ₱64,418</td></tr>
<tr><td>Time deposit, inuulit bawat taon (4.8% pagkatapos ng tax)</td><td>₱60,000</td><td>mga ₱67,760</td></tr>
<tr><td>MP2 sa 7.12%, compounded</td><td>₱60,000</td><td>mga ₱71,842</td></tr>
</tbody></table></div>
<p><b>Panalo ang MP2</b> kung kaya mong hindi galawin ang pera nang 5 taon: mga ₱7,400 na higit sa savings. Tantiya ito na ipinapalagay na pareho ang rate bawat taon.</p>
<h2 id="b">Sitwasyon B: ₱50,000 na isang bagsakan, 5 taon</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Lalagyan</th><th>Kabuuan pagkatapos ng 5 taon</th></tr></thead><tbody>
<tr><td>Digital bank savings (2.8%)</td><td>mga ₱57,403</td></tr>
<tr><td>Time deposit, inuulit bawat taon (4.8%)</td><td>mga ₱63,209</td></tr>
<tr><td>MP2 kung bumaba ang dibidendo sa 5.5% kada taon</td><td>mga ₱65,348</td></tr>
<tr><td>MP2 sa 7.12%</td><td>mga ₱70,522</td></tr>
</tbody></table></div>
<p>Kahit bumaba ang dibidendo ng MP2 sa 5.5%, mas mataas pa rin ito sa savings at sa time deposit na 6% bago tax sa halimbawang ito.</p>
{CTA}
<h2 id="c">Sitwasyon C: ₱30,000 na kailangan sa loob ng 1 taon</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Lalagyan</th><th>Kita sa 1 taon</th><th>Puna</th></tr></thead><tbody>
<tr><td>Digital bank savings (2.8%)</td><td>₱840</td><td>Makukuha anumang oras</td></tr>
<tr><td>Time deposit 1 taon (4.8%)</td><td>₱1,440</td><td>Tugma ang petsa: <b>ito ang bagay</b></td></tr>
<tr><td>MP2, kinuha pagkalipas ng 1 taon nang walang valid na dahilan</td><td>mga ₱1,068 (kalahati ng dibidendo)</td><td>Hindi agad makukuha ang pera at ang dibidendo ng kasalukuyang taon ay ibibigay lang pagkatapos itong ideklara</td></tr>
</tbody></table></div>
<p>Ayon sa Terms and Conditions ng MP2, kapag kinuha bago ang 5 taon sa dahilang wala sa listahan ng Pag-IBIG (gaya ng total disability, pagkatanggal sa trabaho dahil sa kalusugan, o pagreretiro), 50% lang ng dibidendo ang makukuha mo. Hindi para sa ganitong ipon ang MP2.</p>
<h2 id="d">Sitwasyon D: ₱50,000 na kailangan pagkalipas ng 2 hanggang 3 taon</h2>
<p>Halimbawa, downpayment sa 2029. Ang RTB 32 (6.875%, 2.5 taon, hanggang Abril 12, 2029) ay magbibigay ng mga <b>₱687.50 kada 3 buwan</b> pagkatapos ng tax, o ₱6,875 sa buong 2.5 taon, at ibabalik ang ₱50,000 sa maturity. Tapos na ang alok ng RTB 32 noong Oktubre 7, 2026, kaya para sa susunod na ipon, abangan ang bagong RTB, bumili ng lumang RTB sa secondary market sa presyong nagbabago, o gumamit ng time deposit na tugma ang haba.</p>
<h2 id="kailan">Kailan mas mainam ang MP2 ngayon, at kailan hindi</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Mas mainam ang MP2 kung…</th><th>Mas mainam ang iba kung…</th></tr></thead><tbody>
<tr><td>Hindi mo gagalawin ang pera nang 5 taon</td><td>Kailangan mo ang pera bago ang 5 taon</td></tr>
<tr><td>May emergency fund ka na sa ibang lugar</td><td>Ito ang emergency fund mo</td></tr>
<tr><td>Gusto mo ng mababang panganib na walang tax ang kita</td><td>Gusto mo ng tiyak na rate mula sa simula (RTB o time deposit)</td></tr>
<tr><td>Aktibo ang Pag-IBIG membership mo at kaya mo ang ₱500 kada hulog</td><td>Gusto mo ng regular na kita kada 3 buwan (RTB)</td></tr>
</tbody></table></div>
<p>Puwede ring pagsamahin: emergency fund sa digital bank, ipon na may petsa sa time deposit o RTB, at pangmatagalan sa MP2. Basahin ang <a href="/guides/pag-ibig-mp2/">gabay sa Pag-IBIG MP2</a> para sa paano magsimula.</p>
''',
  'faq':[('Mas malaki ba ang kita sa MP2 kaysa sa digital bank?','Kadalasan, oo, kung kaya mong hindi galawin nang 5 taon. 7.12% at walang tax ang dibidendo para sa 2025, kumpara sa mga 2.8% pagkatapos ng tax sa digital bank savings na 3.5%.'),
   ('Magkano ang rate ng bangko na katumbas ng MP2?','Mga 8.9% bago ang 20% tax, para tumapat sa 7.12% na walang tax.'),
   ('Ano ang mangyayari kung kukunin ko ang MP2 bago ang 5 taon?','Kung ang dahilan ay wala sa listahan ng Pag-IBIG, 50% lang ng dibidendo ang makukuha mo.'),
   ('Mas mabuti ba ang RTB kaysa MP2?','Mas maikli ang RTB at tiyak ang rate, at nagbabayad kada 3 buwan, pero may 20% tax. Sa 6.875% na rate ng RTB 32, 5.5% ang kita pagkatapos ng tax, mas mababa sa 7.12% ng MP2 para sa 2025.')]},
 'en':{'title':'MP2 vs digital bank vs time deposit vs RTB: which earns more (with scenarios)',
  'desc':'A comparison of Pag-IBIG MP2, digital bank savings, time deposits and Retail Treasury Bonds after the 20% tax, with computations for ₱1,000 a month, a ₱50,000 lump sum and savings needed within a year. When MP2 is the better choice right now.',
  'lede':'MP2 usually wins on earnings, but not in every situation. Here are the numbers, after tax, so you can see when MP2 is better and when something else is.',
  'toc':[('tax','The effect of the 20% tax'),('a','Scenario A: ₱1,000 a month'),('b','Scenario B: ₱50,000'),('c','Scenario C: needed in 1 year'),('d','Scenario D: 2 to 3 years'),('kailan','When MP2 is better')],
  'cta':'Try your own amount and dividend rate in Sahod\'s MP2 calculator.',
  'body':'''<h2 id="tax">First: the effect of the 20% tax</h2>
<p>Since July 1, 2025, under CMEPA, a 20% final tax is withheld from the interest on all bank deposits, whatever the term, and from RTB interest. MP2 dividends are <b>tax-free</b>. So compare earnings <b>after tax</b>:</p>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Option</th><th>Rate before tax</th><th>After 20% tax</th></tr></thead><tbody>
<tr><td>Digital bank savings (example)</td><td>3.5%</td><td>2.8%</td></tr>
<tr><td>Time deposit (example)</td><td>6%</td><td>4.8%</td></tr>
<tr><td>RTB 32 (October 2026)</td><td>6.875%</td><td>5.5%</td></tr>
<tr><td>Pag-IBIG MP2 (dividend for 2025)</td><td>7.12%</td><td>7.12% (tax-free)</td></tr>
</tbody></table></div>
<p>To match a tax-free 7.12%, a deposit must pay <b>8.9%</b> before tax (7.12 ÷ 0.8). Rates like that without conditions are rare.</p>
<p>The digital bank and time deposit rates above are examples; they differ by bank and change. MP2 dividends are declared every year and are not guaranteed: 7.05% (2023), 7.10% (2024), 7.12% (2025).</p>
<h2 id="a">Scenario A: ₱1,000 a month for 5 years</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Option</th><th>Saved</th><th>Total after 5 years</th></tr></thead><tbody>
<tr><td>Piggy bank</td><td>₱60,000</td><td>₱60,000</td></tr>
<tr><td>Digital bank savings (2.8% after tax)</td><td>₱60,000</td><td>about ₱64,418</td></tr>
<tr><td>Time deposit, renewed yearly (4.8% after tax)</td><td>₱60,000</td><td>about ₱67,760</td></tr>
<tr><td>MP2 at 7.12%, compounded</td><td>₱60,000</td><td>about ₱71,842</td></tr>
</tbody></table></div>
<p><b>MP2 wins</b> if you can leave the money for 5 years: about ₱7,400 more than savings. This estimate assumes the same rate every year.</p>
<h2 id="b">Scenario B: a ₱50,000 lump sum for 5 years</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Option</th><th>Total after 5 years</th></tr></thead><tbody>
<tr><td>Digital bank savings (2.8%)</td><td>about ₱57,403</td></tr>
<tr><td>Time deposit, renewed yearly (4.8%)</td><td>about ₱63,209</td></tr>
<tr><td>MP2 if the dividend falls to 5.5% a year</td><td>about ₱65,348</td></tr>
<tr><td>MP2 at 7.12%</td><td>about ₱70,522</td></tr>
</tbody></table></div>
<p>Even if the MP2 dividend fell to 5.5%, it would still beat savings and a 6% (before tax) time deposit in this example.</p>
{CTA}
<h2 id="c">Scenario C: ₱30,000 needed within 1 year</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Option</th><th>Earned in 1 year</th><th>Note</th></tr></thead><tbody>
<tr><td>Digital bank savings (2.8%)</td><td>₱840</td><td>Available any time</td></tr>
<tr><td>1-year time deposit (4.8%)</td><td>₱1,440</td><td>The date matches: <b>this is the fit</b></td></tr>
<tr><td>MP2, withdrawn after 1 year without a valid reason</td><td>about ₱1,068 (half the dividend)</td><td>The money is not released right away, and the current year\'s dividend comes only after it is declared</td></tr>
</tbody></table></div>
<p>Under the MP2 Terms and Conditions, if you withdraw before 5 years for a reason not on Pag-IBIG\'s list (such as total disability, leaving work for health reasons, or retirement), you get only 50% of the dividends. MP2 is not meant for savings like this.</p>
<h2 id="d">Scenario D: ₱50,000 needed in 2 to 3 years</h2>
<p>For example, a downpayment in 2029. RTB 32 (6.875%, 2.5 years, maturing April 12, 2029) pays about <b>₱687.50 every 3 months</b> after tax, or ₱6,875 over the 2.5 years, and returns the ₱50,000 at maturity. The RTB 32 offer closed on October 7, 2026, so for new savings, wait for the next RTB, buy an older RTB on the secondary market at a changing price, or use a time deposit with a matching term.</p>
<h2 id="kailan">When MP2 is better right now, and when it is not</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>MP2 is better if…</th><th>Something else is better if…</th></tr></thead><tbody>
<tr><td>You will not touch the money for 5 years</td><td>You need the money before 5 years</td></tr>
<tr><td>You already have an emergency fund elsewhere</td><td>This is your emergency fund</td></tr>
<tr><td>You want low risk with tax-free earnings</td><td>You want a rate fixed from day one (RTB or time deposit)</td></tr>
<tr><td>Your Pag-IBIG membership is active and you can pay ₱500 per payment</td><td>You want regular income every 3 months (RTB)</td></tr>
</tbody></table></div>
<p>You can combine them: emergency fund in a digital bank, dated savings in a time deposit or RTB, and long-term money in MP2. Read the <a href="/guides/en/pag-ibig-mp2-savings-guide/">Pag-IBIG MP2 guide</a> for how to start.</p>
''',
  'faq':[('Does MP2 earn more than a digital bank?','Usually yes, if you can leave it for 5 years. The 2025 dividend was 7.12% and tax-free, versus about 2.8% after tax on 3.5% digital bank savings.'),
   ('What bank rate equals MP2?','About 8.9% before the 20% tax, to match a tax-free 7.12%.'),
   ('What happens if I withdraw MP2 before 5 years?','If the reason is not on Pag-IBIG\'s list, you get only 50% of the dividends.'),
   ('Is an RTB better than MP2?','An RTB is shorter, has a fixed rate and pays every 3 months, but it is taxed 20%. At RTB 32\'s 6.875%, you earn 5.5% after tax, below MP2\'s 7.12% for 2025.')]}},
# ---------------------------------------------------------------- digital banks
{'grp':'saan','tl_slug':'digital-bank-ligtas-ba','en_slug':'are-digital-banks-safe-philippines',
 'cta_href':'/guides/magkano-ang-emergency-fund/','cta_btn':('Basahin ang gabay','Read the guide'),
 'refs':['pdic','pdic_scam','dof_cmepa','db_rates','db_rates2','trad_rate','tonik_td','afasa'],
 'tl':{'title':'Ligtas ba ang pera sa digital bank? PDIC, interes at mga dapat bantayan',
  'desc':'Ligtas ba ang GoTyme, Maya, Tonik, UNO, MariBank at iba pang digital bank: PDIC insurance hanggang ₱1 milyon, interest rate ngayong 2026, 20% tax, promo na may kondisyon, at paano iwas-scam.',
  'lede':'Mas mataas ang interes ng digital banks kaysa sa regular savings ng malalaking bangko. Pero ligtas ba? Ang maikling sagot: oo, kung lisensyado ng BSP at hanggang ₱1 milyon kada bangko. Narito ang detalye.',
  'toc':[('ligtas','Ligtas ba'),('rate','Mga rate ngayon'),('promo','Ingat sa promo'),('tax','Tax sa interes'),('scam','Iwas-scam')],
  'cta':'Ang digital bank ay magandang lugar para sa emergency fund. Alamin kung magkano dapat ito.',
  'body':'''<h2 id="ligtas">Ligtas ba ang pera sa digital bank?</h2>
<ul>
<li><b>Insured ng PDIC.</b> Lahat ng bangkong may lisensya ng BSP, kasama ang digital banks, ay miyembro ng PDIC. Insured ang deposito hanggang <b>₱1 milyon kada depositor kada bangko</b> (mula Marso 15, 2025).</li>
<li><b>Kada bangko, hindi kada account.</b> Kung may tatlong account ka sa iisang bangko, pinagsasama ang mga ito at hanggang ₱1 milyon lang ang insured. Kung higit sa ₱1 milyon ang ipon mo, hatiin sa iba't ibang bangko.</li>
<li><b>Ang insurance ay para sa pagsasara ng bangko, hindi sa scam.</b> Kapag naloko ka at ikaw mismo ang nagpadala ng pera o nagbigay ng OTP, hindi ito babayaran ng PDIC.</li>
<li><b>I-check kung bangko talaga.</b> May mga app na e-wallet o lending app lang, hindi bangko. Hanapin ang "Deposits are insured by PDIC up to ₱1 Million per depositor" sa app o website.</li>
</ul>
<h2 id="rate">Mga rate ngayon (Nobyembre 2026)</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Bangko / account</th><th>Rate kada taon (bago tax)</th><th>Kondisyon</th></tr></thead><tbody>
<tr><td>UNO Digital Bank (UNOready)</td><td>3.50%</td><td>₱5,000 pataas; 3.00% kung mas mababa</td></tr>
<tr><td>Tonik (Solo Stash)</td><td>3.25%</td><td>Sa stash lang; 1.00% sa main account</td></tr>
<tr><td>MariBank (dating SeaBank)</td><td>3.25%</td><td>Wala; 3.75% kung higit ₱1 milyon</td></tr>
<tr><td>GoTyme</td><td>3.00%</td><td>Wala</td></tr>
<tr><td>Maya</td><td>3.00% base; hanggang 15% promo</td><td>Kailangan ng mga transaksyon; may cap at takdang panahon</td></tr>
<tr><td>Regular savings sa malalaking bangko</td><td>mga 0.0625%</td><td>Karaniwang may maintaining balance</td></tr>
</tbody></table></div>
<p>Mabilis magbago ang mga rate na ito. Tingnan ang app bago magdeposito. Sa ₱50,000, ang 3.5% ay mga ₱1,400 kada taon pagkatapos ng tax; ang 0.0625% ay ₱25 lang.</p>
{CTA}
<h2 id="promo">Ingat sa promo rate</h2>
<ul>
<li><b>May cap.</b> Halimbawa, ang mataas na promo ay puwedeng para lang sa unang ₱100,000.</li>
<li><b>May kondisyon.</b> Kailangang gumastos o mag-transact nang ilang beses kada buwan. Kung gagastos ka nang hindi kailangan para lang makuha ang promo, baka mas malaki pa ang nagastos kaysa sa interes.</li>
<li><b>May takdang panahon.</b> Bumabalik sa base rate pagkatapos ng promo.</li>
<li>Para sa emergency fund, mas mahalaga ang <b>simple at walang kondisyon</b> kaysa pinakamataas na rate.</li>
</ul>
<h2 id="tax">Tax sa interes</h2>
<p>20% na final tax ang kinakaltas sa interes, awtomatiko na ng bangko. Kaya ang 3.5% ay 2.8% sa kamay mo. Ang <a href="/guides/mp2-vs-digital-bank-vs-time-deposit-vs-rtb/">paghahambing ng MP2, digital bank, time deposit at RTB</a> ay gumagamit ng kita pagkatapos ng tax.</p>
<h2 id="scam">Iwas-scam sa digital bank</h2>
<ul>
<li>Huwag ibigay kaninuman ang OTP, MPIN o password, kahit nagpapakilalang taga-bangko.</li>
<li>Huwag mag-click ng link sa text o email na nagsasabing "naka-lock ang account mo." Buksan ang app mismo.</li>
<li>I-on ang biometrics at notifications sa bawat transaksyon.</li>
<li>Kapag may kakaibang galaw, tawagan agad ang bangko gamit ang hotline sa app. Basahin ang <a href="/guides/na-scam-sa-gcash-o-bangko/">gabay kung na-scam sa GCash o bangko</a>.</li>
</ul>
''',
  'faq':[('Insured ba ng PDIC ang digital banks?','Oo. Ang mga bangkong may lisensya ng BSP, kasama ang digital banks, ay insured ng PDIC hanggang ₱1 milyon kada depositor kada bangko.'),
   ('Magkano ang interes sa digital bank ngayon?','Karaniwang mga 3% hanggang 3.5% kada taon bago tax sa savings na walang kondisyon, ayon sa mga paghahambing noong Nobyembre 2026. May mas mataas na promo pero may kondisyon at cap.'),
   ('May tax ba ang interes sa digital bank?','Oo, 20% na final tax, kinakaltas na ng bangko.'),
   ('Babayaran ba ng PDIC kung na-scam ako?','Hindi. Ang PDIC insurance ay para sa depositor ng bangkong nagsara, hindi para sa nawalang pera dahil sa scam.')]},
 'en':{'title':'Is your money safe in a digital bank? PDIC, interest and what to watch',
  'desc':'Are GoTyme, Maya, Tonik, UNO, MariBank and other digital banks safe: PDIC insurance up to ₱1 million, interest rates in 2026, the 20% tax, promos with conditions, and avoiding scams.',
  'lede':'Digital banks pay more interest than regular savings at big banks. But are they safe? The short answer: yes, if BSP-licensed and up to ₱1 million per bank. Here are the details.',
  'toc':[('ligtas','Is it safe'),('rate','Current rates'),('promo','Promo traps'),('tax','Tax on interest'),('scam','Avoiding scams')],
  'cta':'A digital bank is a good home for your emergency fund. See how big it should be.',
  'body':'''<h2 id="ligtas">Is money in a digital bank safe?</h2>
<ul>
<li><b>PDIC-insured.</b> Every BSP-licensed bank, digital banks included, is a PDIC member. Deposits are insured up to <b>₱1 million per depositor per bank</b> (since March 15, 2025).</li>
<li><b>Per bank, not per account.</b> Three accounts in one bank are added together and insured up to ₱1 million in total. If your savings are above ₱1 million, spread them across banks.</li>
<li><b>Insurance covers bank closures, not scams.</b> If you were tricked into sending money or giving your OTP, PDIC does not pay.</li>
<li><b>Check that it is really a bank.</b> Some apps are only e-wallets or lending apps, not banks. Look for "Deposits are insured by PDIC up to ₱1 Million per depositor" in the app or website.</li>
</ul>
<h2 id="rate">Current rates (November 2026)</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Bank / account</th><th>Rate a year (before tax)</th><th>Conditions</th></tr></thead><tbody>
<tr><td>UNO Digital Bank (UNOready)</td><td>3.50%</td><td>₱5,000 or more; 3.00% below that</td></tr>
<tr><td>Tonik (Solo Stash)</td><td>3.25%</td><td>In a stash only; 1.00% in the main account</td></tr>
<tr><td>MariBank (formerly SeaBank)</td><td>3.25%</td><td>None; 3.75% above ₱1 million</td></tr>
<tr><td>GoTyme</td><td>3.00%</td><td>None</td></tr>
<tr><td>Maya</td><td>3.00% base; up to 15% promo</td><td>Needs transactions; capped and time-limited</td></tr>
<tr><td>Regular savings at big banks</td><td>about 0.0625%</td><td>Usually with a maintaining balance</td></tr>
</tbody></table></div>
<p>These rates change quickly. Check the app before you deposit. On ₱50,000, 3.5% is about ₱1,400 a year after tax; 0.0625% is only ₱25.</p>
{CTA}
<h2 id="promo">Watch out for promo rates</h2>
<ul>
<li><b>Caps.</b> A high promo may apply only to the first ₱100,000, for example.</li>
<li><b>Conditions.</b> You may need to spend or transact several times a month. If you spend money you did not need to just to get the promo, you may lose more than the interest.</li>
<li><b>Time limits.</b> The rate returns to base after the promo.</li>
<li>For an emergency fund, <b>simple and condition-free</b> matters more than the highest rate.</li>
</ul>
<h2 id="tax">Tax on interest</h2>
<p>A 20% final tax is withheld from interest automatically by the bank. So 3.5% becomes 2.8% in your hands. The <a href="/guides/en/mp2-vs-digital-bank-vs-time-deposit-vs-rtb/">comparison of MP2, digital banks, time deposits and RTBs</a> uses after-tax earnings.</p>
<h2 id="scam">Avoiding digital bank scams</h2>
<ul>
<li>Never give anyone your OTP, MPIN or password, even someone claiming to be from the bank.</li>
<li>Do not click links in texts or emails saying "your account is locked." Open the app itself.</li>
<li>Turn on biometrics and notifications for every transaction.</li>
<li>If you see strange activity, call the bank right away using the hotline in the app. Read the <a href="/guides/en/scammed-gcash-or-bank-what-to-do/">guide on what to do if scammed via GCash or a bank</a>.</li>
</ul>
''',
  'faq':[('Are digital banks PDIC-insured?','Yes. BSP-licensed banks, digital banks included, are PDIC-insured up to ₱1 million per depositor per bank.'),
   ('How much interest do digital banks pay now?','Usually about 3% to 3.5% a year before tax on condition-free savings, per comparisons in November 2026. Higher promos exist but come with conditions and caps.'),
   ('Is digital bank interest taxed?','Yes, a 20% final tax, withheld by the bank.'),
   ('Will PDIC pay if I get scammed?','No. PDIC insurance is for depositors of a closed bank, not for money lost to scams.')]}},
# ---------------------------------------------------------------- RTB
{'grp':'saan','tl_slug':'retail-treasury-bonds-rtb','en_slug':'retail-treasury-bonds-guide-philippines',
 'cta_href':'/guides/mp2-vs-digital-bank-vs-time-deposit-vs-rtb/','cta_btn':('Ihambing sa MP2','Compare with MP2'),
 'refs':['rtb32','rtb32_dbp','rtb32_mb','gbonds','dof_cmepa','fmetro_bonds','mp2_faq'],
 'tl':{'title':'Retail Treasury Bonds (RTB): paano bumili, magkano ang kita, at para kanino',
  'desc':'Gabay sa Retail Treasury Bonds ng gobyerno: ₱5,000 na minimum, interes kada 3 buwan, 20% tax, RTB 32 sa 6.875%, saan bibili (bangko, Bonds.PH, GBonds), pagbenta bago ang maturity, at RTB vs MP2.',
  'lede':'Ang Retail Treasury Bonds ay pautang mo sa gobyerno: ibinibigay mo ang pera, at binabayaran ka ng interes kada 3 buwan hanggang ibalik ang buong halaga sa maturity. Ganito ito gumagana.',
  'toc':[('ano','Ano ang RTB'),('kita','Magkano ang kita'),('bili','Paano bumili'),('benta','Pagbenta bago maturity'),('para','Para kanino')],
  'cta':'Ihambing ang RTB sa MP2, digital bank at time deposit pagkatapos ng tax.',
  'body':'''<h2 id="ano">Ano ang Retail Treasury Bonds</h2>
<ul>
<li><b>Inilalabas ng Bureau of the Treasury</b> para sa ordinaryong Pilipino. Utang ito ng pambansang gobyerno, kaya kabilang ito sa pinakaligtas na investment sa piso.</li>
<li><b>₱5,000 ang minimum</b> sa mga bangkong selling agent, at dagdag na ₱5,000 bawat isa.</li>
<li><b>Interes (coupon) kada 3 buwan</b>, may 20% na final tax.</li>
<li><b>May takdang maturity</b>: ibabalik ang buong halaga sa petsang iyon.</li>
<li><b>Hindi palaging available.</b> Inaalok lang ito paminsan-minsan, sa maikling panahon.</li>
</ul>
<h2 id="kita">Magkano ang kita: halimbawa ng RTB 32</h2>
<p>Ang RTB 32 ay inalok mula Setyembre 29 hanggang Oktubre 7, 2026: 2.5 taon, 6.875% kada taon, maturity sa Abril 12, 2029.</p>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Halaga</th><th>Interes kada 3 buwan (pagkatapos ng 20% tax)</th><th>Kabuuang interes sa 2.5 taon</th></tr></thead><tbody>
<tr><td>₱5,000</td><td>₱68.75</td><td>₱687.50</td></tr>
<tr><td>₱50,000</td><td>₱687.50</td><td>₱6,875</td></tr>
<tr><td>₱100,000</td><td>₱1,375</td><td>₱13,750</td></tr>
</tbody></table></div>
<p>Tiyak ang rate mula simula hanggang maturity. Hindi ito nagbabago kahit bumaba o tumaas ang ibang rate.</p>
{CTA}
<h2 id="bili">Paano bumili</h2>
<ol>
<li><b>Abangan ang anunsyo</b> ng Bureau of the Treasury at ng mga bangko. Walang takdang iskedyul ang RTB.</li>
<li><b>Bumili sa selling agent</b> sa panahon ng alok: mga bangko gaya ng DBP, Metrobank at iba pa, sa branch o online. Kailangan ng account sa bangko at valid ID.</li>
<li><b>O sa app.</b> Sa GBonds sa GCash, puwedeng bumili ng government bonds mula ₱500 para sa verified users, ayon sa DOF.</li>
<li><b>Itago ang confirmation</b> at tiyaking tama ang account kung saan papasok ang interes.</li>
</ol>
<h2 id="benta">Paano kung kailangan ko ang pera bago ang maturity?</h2>
<p>Puwedeng ibenta ang RTB sa secondary market sa pamamagitan ng bangko o broker, pero sa <b>presyong nagbabago</b>. Kung tumaas ang interest rates mula nang bumili ka, puwedeng mas mababa sa binayad mo ang makuha. Kung bumaba, puwedeng mas mataas. Kaya pumili ng RTB na tugma ang maturity sa petsang kailangan mo ang pera. Ganito rin makakabili ng lumang RTB kapag walang bagong alok.</p>
<h2 id="para">Para kanino ang RTB</h2>
<ul>
<li><b>May ipon na kailangan sa 2 hanggang 5 taon</b>, at gustong tiyak ang kita.</li>
<li><b>Retirado o gustong regular na kita</b> kada 3 buwan.</li>
<li><b>Ayaw ng 5 taong lock-in</b> ng MP2.</li>
</ul>
<p><b>RTB vs MP2:</b> Sa 6.875%, 5.5% ang kita ng RTB 32 pagkatapos ng tax. Mas mababa ito sa 7.12% (walang tax) ng MP2 para sa 2025, pero tiyak ang rate ng RTB at mas maikli. Hindi para sa emergency fund ang alinman.</p>
''',
  'faq':[('Magkano ang minimum sa RTB?','₱5,000 sa mga bangkong selling agent. Sa GBonds sa GCash, mula ₱500 ang government bonds para sa verified users.'),
   ('Gaano kadalas ang interes ng RTB?','Kada 3 buwan (quarterly), may 20% na final tax.'),
   ('May bagong RTB ba ngayon?','Ang huling alok, RTB 32, ay natapos noong Oktubre 7, 2026. Walang takdang iskedyul; abangan ang anunsyo ng Bureau of the Treasury.'),
   ('Puwede bang ibenta ang RTB bago ang maturity?','Oo, sa secondary market sa pamamagitan ng bangko o broker, sa presyong puwedeng mas mataas o mas mababa sa binayad mo.')]},
 'en':{'title':'Retail Treasury Bonds (RTB): how to buy, how much you earn, and who they suit',
  'desc':'A guide to the government\'s Retail Treasury Bonds: ₱5,000 minimum, interest every 3 months, 20% tax, RTB 32 at 6.875%, where to buy (banks, Bonds.PH, GBonds), selling before maturity, and RTB vs MP2.',
  'lede':'Retail Treasury Bonds are a loan from you to the government: you hand over the money, and it pays you interest every 3 months until it returns the full amount at maturity. Here is how it works.',
  'toc':[('ano','What an RTB is'),('kita','How much you earn'),('bili','How to buy'),('benta','Selling before maturity'),('para','Who RTBs suit')],
  'cta':'Compare RTBs with MP2, digital banks and time deposits after tax.',
  'body':'''<h2 id="ano">What Retail Treasury Bonds are</h2>
<ul>
<li><b>Issued by the Bureau of the Treasury</b> for ordinary Filipinos. They are debt of the national government, among the safest peso investments.</li>
<li><b>₱5,000 minimum</b> at selling-agent banks, in multiples of ₱5,000.</li>
<li><b>Interest (coupon) every 3 months</b>, with a 20% final tax.</li>
<li><b>A fixed maturity</b>: the full amount comes back on that date.</li>
<li><b>Not always available.</b> They are offered only now and then, for a short period.</li>
</ul>
<h2 id="kita">How much you earn: the RTB 32 example</h2>
<p>RTB 32 was offered from September 29 to October 7, 2026: 2.5 years, 6.875% a year, maturing April 12, 2029.</p>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Amount</th><th>Interest every 3 months (after 20% tax)</th><th>Total interest over 2.5 years</th></tr></thead><tbody>
<tr><td>₱5,000</td><td>₱68.75</td><td>₱687.50</td></tr>
<tr><td>₱50,000</td><td>₱687.50</td><td>₱6,875</td></tr>
<tr><td>₱100,000</td><td>₱1,375</td><td>₱13,750</td></tr>
</tbody></table></div>
<p>The rate is fixed from start to maturity. It does not change when other rates rise or fall.</p>
{CTA}
<h2 id="bili">How to buy</h2>
<ol>
<li><b>Watch for announcements</b> from the Bureau of the Treasury and banks. RTBs have no fixed schedule.</li>
<li><b>Buy from a selling agent</b> during the offer: banks such as DBP, Metrobank and others, at a branch or online. You need a bank account and a valid ID.</li>
<li><b>Or in an app.</b> With GBonds in GCash, verified users can buy government bonds from ₱500, according to the DOF.</li>
<li><b>Keep the confirmation</b> and make sure the account for interest payments is correct.</li>
</ol>
<h2 id="benta">What if I need the money before maturity?</h2>
<p>You can sell an RTB on the secondary market through a bank or broker, but at a <b>changing price</b>. If interest rates have risen since you bought, you may get less than you paid. If they have fallen, you may get more. So choose an RTB whose maturity matches when you need the money. This is also how you can buy older RTBs when there is no new offer.</p>
<h2 id="para">Who RTBs suit</h2>
<ul>
<li><b>Savings needed in 2 to 5 years</b>, when you want certain earnings.</li>
<li><b>Retirees or anyone wanting regular income</b> every 3 months.</li>
<li><b>People who do not want MP2\'s 5-year lock-in.</b></li>
</ul>
<p><b>RTB vs MP2:</b> At 6.875%, RTB 32 earns 5.5% after tax. That is below MP2\'s tax-free 7.12% for 2025, but the RTB rate is fixed and the term is shorter. Neither is for an emergency fund.</p>
''',
  'faq':[('What is the RTB minimum?','₱5,000 at selling-agent banks. With GBonds in GCash, government bonds start at ₱500 for verified users.'),
   ('How often do RTBs pay interest?','Every 3 months (quarterly), with a 20% final tax.'),
   ('Is there a new RTB now?','The latest offer, RTB 32, closed on October 7, 2026. There is no fixed schedule; watch for Bureau of the Treasury announcements.'),
   ('Can I sell an RTB before maturity?','Yes, on the secondary market through a bank or broker, at a price that can be higher or lower than what you paid.')]}},
# ---------------------------------------------------------------- UITF and stocks
{'grp':'saan','tl_slug':'uitf-mutual-fund-at-stocks-para-sa-baguhan','en_slug':'uitf-mutual-funds-and-stocks-for-beginners',
 'cta_href':'/guides/saan-ilalagay-ang-ipon/','cta_btn':('Saan ilalagay ang ipon','Where to put savings'),
 'refs':['sec_check','bpi_uitf','bdo_idx','gfunds','kpmg_cmepa','sec_crypto'],
 'tl':{'title':'UITF, mutual fund at stocks para sa baguhan: bago ka mag-invest',
  'desc':'Paliwanag sa UITF, mutual fund at stocks sa Pilipinas para sa baguhan: uri ng pondo, panganib, bayad, minimum, hindi insured ng PDIC, gaano katagal dapat, at paano iwas-scam.',
  'lede':'Ang UITF, mutual fund at stocks ay puwedeng kumita nang higit sa savings sa loob ng maraming taon, pero puwede ring bumaba ang halaga. Narito ang dapat mong malaman bago maglagay ng kahit piso.',
  'toc':[('bago','Bago mag-invest'),('ano','Ano ang mga ito'),('uri','Uri ng pondo'),('paano','Paano magsimula'),('ingat','Mga dapat iwasan')],
  'cta':'Hindi pa sigurado kung handa ka? Tingnan muna ang hagdan ng ipon.',
  'body':'''<h2 id="bago">Bago mag-invest: 3 tanong</h2>
<ol>
<li><b>May emergency fund ka na ba</b> na 3 hanggang 6 na buwang gastos? Kung wala pa, doon muna.</li>
<li><b>Bayad na ba ang mahal na utang</b> gaya ng credit card at online loan?</li>
<li><b>Hindi mo ba kakailanganin ang pera nang 5 hanggang 10 taon,</b> at kaya mong makitang bumaba ito nang 20% o higit pa nang hindi nagpa-panic?</li>
</ol>
<p>Kung "hindi" ang sagot sa alinman, mas bagay muna ang savings, time deposit, RTB o MP2.</p>
<h2 id="ano">Ano ang UITF, mutual fund at stocks</h2>
<ul>
<li><b>UITF</b> (Unit Investment Trust Fund): pondong pinagsama-sama ng maraming tao at pinapatakbo ng trust department ng bangko. Bumibili ka ng "units" na nagbabago ang presyo araw-araw.</li>
<li><b>Mutual fund:</b> katulad ng UITF pero pinapatakbo ng investment company na rehistrado sa SEC.</li>
<li><b>Stocks:</b> bahagi ng kumpanyang nakalista sa Philippine Stock Exchange, binibili sa SEC-licensed na broker.</li>
</ul>
<div class="warn"><b>Hindi deposito ang mga ito.</b> Hindi insured ng PDIC, at walang garantiya ang kita, kahit sa bangko mo binili.</div>
<h2 id="uri">Uri ng pondo, mula pinakamababa hanggang pinakamataas ang panganib</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Uri</th><th>Laman</th><th>Bagay sa</th></tr></thead><tbody>
<tr><td>Money market</td><td>Maiikling utang ng gobyerno at bangko</td><td>Ipon na kailangan sa loob ng 1 taon, pero hindi ito insured ng PDIC</td></tr>
<tr><td>Bond fund</td><td>Bonds ng gobyerno at kumpanya</td><td>2 hanggang 5 taon; puwedeng bumaba kapag tumaas ang interest rates</td></tr>
<tr><td>Balanced fund</td><td>Halo ng bonds at stocks</td><td>5 taon pataas</td></tr>
<tr><td>Equity o index fund</td><td>Stocks; ang index fund ay sumusunod sa PSEi</td><td>10 taon pataas; ito ang pinakamalaki ang taas-baba</td></tr>
</tbody></table></div>
<p><b>Bayad:</b> may "trust fee" o management fee kada taon, halimbawa 1% sa ilang equity index fund, kahit lugi ang pondo. Tingnan din ang minimum holding period at early redemption fee sa fact sheet.</p>
{CTA}
<h2 id="paano">Paano magsimula nang ligtas</h2>
<ol>
<li><b>Magsimula sa maliit.</b> May mga UITF na ₱1,000 ang minimum, at may mga pondo sa GFunds ng GCash na mas maliit pa.</li>
<li><b>Buwan-buwan, parehong halaga</b> (peso cost averaging). Nakakabili ka ng mas maraming units kapag mura at mas kaunti kapag mahal, at hindi mo kailangang hulaan ang merkado.</li>
<li><b>Basahin ang fact sheet:</b> uri ng pondo, bayad, risk level, at ang nakaraang performance (na hindi garantiya ng hinaharap).</li>
<li><b>Huwag galawin kapag bumaba.</b> Ang pagbebenta habang bagsak ang madalas na dahilan ng tunay na lugi.</li>
</ol>
<p><b>Halimbawa:</b> si Carlo, 25, may emergency fund at ₱500 kada buwan sa MP2. Naglalagay siya ng ₱1,000 kada buwan sa isang index fund para sa pagreretiro. Kapag bumaba ito, tuloy lang ang hulog. Si Lola Fe naman, 68, kailangan ang pera para sa gamot buwan-buwan: hindi bagay sa kanya ang equity fund.</p>
<h2 id="ingat">Mga dapat iwasan</h2>
<ul>
<li><b>"Stock tips" sa Facebook o Telegram group</b> na nangangakong tiyak ang kita. Karaniwang scam o pump-and-dump.</li>
<li><b>Hindi lisensyadong "trader" o "fund manager."</b> I-check sa Check with SEC kung may secondary license.</li>
<li><b>Paghiram para mag-invest.</b> Kapag bumaba ang presyo, may utang ka pa rin.</li>
<li><b>VUL na binili bilang investment lang.</b> Basahin ang <a href="/guides/insurance-para-sa-baguhan/">gabay sa insurance</a>.</li>
</ul>
''',
  'faq':[('Insured ba ng PDIC ang UITF?','Hindi. Ang UITF ay hindi deposito kundi trust agreement, kaya hindi ito insured ng PDIC at walang garantiya ang kita.'),
   ('Magkano ang minimum sa UITF?','Iba-iba bawat bangko at pondo. May mga UITF na ₱1,000 ang minimum, at may mas maliit sa GFunds ng GCash.'),
   ('Gaano katagal dapat mag-invest sa stocks?','Para lang sa perang hindi mo kakailanganin nang 5 hanggang 10 taon o higit pa.'),
   ('Paano malalaman kung lehitimo ang broker o fund?','I-check sa Check with SEC kung rehistrado at may secondary license ang kumpanya, at bumili lang sa bangko o SEC-licensed na broker.')]},
 'en':{'title':'UITFs, mutual funds and stocks for beginners: before you invest',
  'desc':'UITFs, mutual funds and stocks in the Philippines explained for beginners: fund types, risk, fees, minimums, no PDIC insurance, how long to hold, and how to avoid scams.',
  'lede':'UITFs, mutual funds and stocks can earn more than savings over many years, but their value can also fall. Here is what to know before you put in a single peso.',
  'toc':[('bago','Before investing'),('ano','What they are'),('uri','Fund types'),('paano','How to start'),('ingat','What to avoid')],
  'cta':'Not sure you are ready? Look at the savings ladder first.',
  'body':'''<h2 id="bago">Before investing: 3 questions</h2>
<ol>
<li><b>Do you have an emergency fund</b> of 3 to 6 months of expenses? If not, build that first.</li>
<li><b>Have you paid off expensive debt</b> such as credit cards and online loans?</li>
<li><b>Will you not need the money for 5 to 10 years,</b> and can you watch it fall 20% or more without panicking?</li>
</ol>
<p>If the answer to any of these is "no," savings, a time deposit, an RTB or MP2 fits better for now.</p>
<h2 id="ano">What UITFs, mutual funds and stocks are</h2>
<ul>
<li><b>UITF</b> (Unit Investment Trust Fund): money pooled from many people and run by a bank\'s trust department. You buy "units" whose price changes daily.</li>
<li><b>Mutual fund:</b> similar to a UITF but run by an SEC-registered investment company.</li>
<li><b>Stocks:</b> shares of companies listed on the Philippine Stock Exchange, bought through an SEC-licensed broker.</li>
</ul>
<div class="warn"><b>These are not deposits.</b> They are not PDIC-insured, and returns are not guaranteed, even if you bought them at your bank.</div>
<h2 id="uri">Fund types, from lowest to highest risk</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Type</th><th>Holds</th><th>Suits</th></tr></thead><tbody>
<tr><td>Money market</td><td>Short-term government and bank debt</td><td>Money needed within a year, but it is not PDIC-insured</td></tr>
<tr><td>Bond fund</td><td>Government and corporate bonds</td><td>2 to 5 years; can fall when interest rates rise</td></tr>
<tr><td>Balanced fund</td><td>A mix of bonds and stocks</td><td>5 years or more</td></tr>
<tr><td>Equity or index fund</td><td>Stocks; an index fund follows the PSEi</td><td>10 years or more; the biggest ups and downs</td></tr>
</tbody></table></div>
<p><b>Fees:</b> there is a yearly trust or management fee, for example 1% on some equity index funds, even when the fund loses. Also check the minimum holding period and early redemption fee in the fact sheet.</p>
{CTA}
<h2 id="paano">How to start safely</h2>
<ol>
<li><b>Start small.</b> Some UITFs have a ₱1,000 minimum, and some funds in GCash\'s GFunds take even less.</li>
<li><b>Invest the same amount every month</b> (peso cost averaging). You buy more units when prices are low and fewer when high, and you do not have to guess the market.</li>
<li><b>Read the fact sheet:</b> fund type, fees, risk level, and past performance (which does not guarantee the future).</li>
<li><b>Do not sell when it drops.</b> Selling during a slump is a common way paper losses become real losses.</li>
</ol>
<p><b>Example:</b> Carlo, 25, has an emergency fund and ₱500 a month in MP2. He puts ₱1,000 a month into an index fund for retirement. When it falls, he keeps investing. Lola Fe, 68, needs her money for medicine every month: an equity fund does not suit her.</p>
<h2 id="ingat">What to avoid</h2>
<ul>
<li><b>"Stock tips" in Facebook or Telegram groups</b> promising sure profits. Usually a scam or a pump-and-dump.</li>
<li><b>Unlicensed "traders" or "fund managers."</b> Check with SEC whether they hold a secondary license.</li>
<li><b>Borrowing to invest.</b> If prices fall, you still owe the loan.</li>
<li><b>A VUL bought only as an investment.</b> Read the <a href="/guides/en/life-and-health-insurance-basics-philippines/">insurance guide</a>.</li>
</ul>
''',
  'faq':[('Are UITFs PDIC-insured?','No. A UITF is a trust agreement, not a deposit, so it is not PDIC-insured and returns are not guaranteed.'),
   ('What is the minimum for a UITF?','It varies by bank and fund. Some UITFs start at ₱1,000, and some funds in GCash\'s GFunds take less.'),
   ('How long should I invest in stocks?','Only with money you will not need for 5 to 10 years or more.'),
   ('How do I know a broker or fund is legitimate?','Check with SEC whether the company is registered and has a secondary license, and buy only through banks or SEC-licensed brokers.')]}},
# ---------------------------------------------------------------- PERA
{'grp':'saan','tl_slug':'pera-retirement-account','en_slug':'pera-retirement-account-guide',
 'cta_href':'/guides/sss-retirement-pension/','cta_btn':('Basahin ang SSS pension','Read about SSS pension'),
 'refs':['ic_pera','bsp_pera','pera_limit','pera_rmc94','pera_rmc91','pera_online','mp2_faq'],
 'tl':{'title':'PERA: ang retirement account na may 5% tax credit, at kung bagay ba ito sa iyo',
  'desc':'Gabay sa PERA (Personal Equity and Retirement Account): ₱200,000 na maximum kada taon (₱400,000 sa OFW), 5% tax credit, walang tax ang kita, ang 55 at 5 rule, multa sa maagang withdrawal, paano magbukas, at PERA vs MP2.',
  'lede':'Ang PERA ay boluntaryong retirement account na may tulong mula sa gobyerno sa anyo ng tax benefits. Pero hindi ito para sa lahat. Narito kung paano ito gumagana at kanino ito bagay.',
  'toc':[('ano','Ano ang PERA'),('tax','Ang tax benefits'),('55','Ang 55 at 5 rule'),('sino','Para kanino'),('paano','Paano magbukas')],
  'cta':'Ang PERA ay dagdag lang sa SSS pension. Alamin din kung magkano ang aasahan mo sa SSS.',
  'body':'''<h2 id="ano">Ano ang PERA</h2>
<ul>
<li>Boluntaryong ipon para sa pagreretiro sa ilalim ng <b>RA 9505 (PERA Act of 2008)</b>, dagdag sa SSS o GSIS.</li>
<li>Para sa may TIN. Puwedeng maghulog hanggang <b>₱200,000 kada taon</b>, o <b>₱400,000</b> kung overseas Filipino.</li>
<li>Ang pera ay inilalagay sa mga aprubadong produkto gaya ng UITF at mutual fund, sa pamamagitan ng PERA administrator (hal. mga bangko at ATRAM).</li>
<li>Puwedeng bumaba ang halaga kung equity o balanced fund ang pipiliin. Hindi ito deposito.</li>
</ul>
<h2 id="tax">Ang tax benefits</h2>
<ul>
<li><b>5% tax credit</b> sa hulog mo bawat taon. Sa ₱100,000 na hulog, ₱5,000 ang puwedeng ibawas sa income tax na babayaran mo. Pinakamalaki ang ₱10,000 kada taon kung ₱200,000 ang hulog.</li>
<li><b>Walang tax ang kita</b> ng investment sa loob ng PERA.</li>
<li><b>Walang tax ang qualified withdrawal</b> pagdating ng pagreretiro.</li>
</ul>
<p>Ayon sa BIR (RMC 94-2026), hindi na kailangang gamitin nang minsanan ang buong tax credit; puwedeng humingi ng tax credit certificate sa halagang kailangan lang.</p>
{CTA}
<h2 id="55">Ang "55 at 5" rule at ang multa</h2>
<p>Makukuha ang PERA nang walang multa kapag <b>55 taong gulang ka na</b> at <b>may hindi bababa sa 5 taon ng hulog</b>. Kapag kinuha nang maaga sa dahilang hindi pinapayagan, may <b>20% na multa</b>, at may paglilinaw ang BIR sa RMC 91-2026 kung saan ito kinukuwenta. Kaya pera lang na tiyak na para sa pagreretiro ang ilagay dito.</p>
<h2 id="sino">Para kanino ang PERA</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Sitwasyon</th><th>Bagay ba ang PERA?</th></tr></thead><tbody>
<tr><td>Empleyado na nagbabayad ng income tax, may emergency fund na</td><td>Oo. Halimbawa, ₱50,000 na hulog kada taon = ₱2,500 na tax credit, bukod sa kita ng pondo.</td></tr>
<tr><td>Minimum wage earner o kumikita ng ₱250,000 pababa kada taon</td><td>Halos walang silbi ang tax credit dahil wala kang income tax na babayaran. Mas bagay ang MP2.</td></tr>
<tr><td>OFW</td><td>Puwede, hanggang ₱400,000 kada taon. Ang tax credit ay puwedeng gamitin sa ibang internal revenue tax sa Pilipinas.</td></tr>
<tr><td>Self-employed o freelancer na may binabayarang income tax</td><td>Oo, lalo na kung walang employer retirement plan.</td></tr>
<tr><td>Kailangan ang pera bago mag-55</td><td>Hindi. MP2, RTB o time deposit ang mas bagay.</td></tr>
</tbody></table></div>
<p><b>PERA vs MP2:</b> Sa MP2, walang tax ang dibidendo at 5 taon lang ang lock-in, pero walang tax credit. Sa PERA, may 5% tax credit, pero naka-lock hanggang 55. Para sa nagbabayad ng income tax at sigurado nang para sa pagreretiro, puwedeng pagsamahin ang dalawa.</p>
<h2 id="paano">Paano magbukas</h2>
<ol>
<li>Pumili ng PERA administrator (listahan sa BSP at Insurance Commission).</li>
<li>Mula Marso 2026, sa ilalim ng Open Finance for PERA Pilot ng BSP, puwedeng magbukas online sa ATRAM gamit ang GCash, UnionBank, PNB o RCBC.</li>
<li>Pumili ng pondo ayon sa edad at panganib: mas ligtas na pondo kung malapit nang magretiro.</li>
<li>Itago ang mga record ng hulog para sa tax credit.</li>
</ol>
''',
  'faq':[('Magkano ang maximum na hulog sa PERA?','₱200,000 kada taon, o ₱400,000 para sa overseas Filipinos.'),
   ('Ano ang tax credit sa PERA?','5% ng hulog mo sa taon, na puwedeng ibawas sa income tax. Hanggang ₱10,000 kada taon kung ₱200,000 ang hulog.'),
   ('Kailan puwedeng kunin ang PERA?','Kapag 55 taong gulang ka na at may hindi bababa sa 5 taon ng hulog. Kapag mas maaga, may 20% na multa maliban sa ilang dahilan.'),
   ('Bagay ba ang PERA sa minimum wage earner?','Hindi gaanong, dahil exempt sa income tax ang minimum wage earner kaya walang mapaggagamitan ng tax credit. Mas bagay ang MP2.')]},
 'en':{'title':'PERA: the retirement account with a 5% tax credit, and whether it suits you',
  'desc':'A guide to PERA (Personal Equity and Retirement Account): ₱200,000 maximum a year (₱400,000 for OFWs), 5% tax credit, tax-free earnings, the 55 and 5 rule, the early withdrawal penalty, how to open one, and PERA vs MP2.',
  'lede':'PERA is a voluntary retirement account that the government supports with tax benefits. But it is not for everyone. Here is how it works and who it suits.',
  'toc':[('ano','What PERA is'),('tax','The tax benefits'),('55','The 55 and 5 rule'),('sino','Who it suits'),('paano','How to open one')],
  'cta':'PERA only adds to your SSS pension. See how much you can expect from SSS too.',
  'body':'''<h2 id="ano">What PERA is</h2>
<ul>
<li>Voluntary retirement savings under <b>RA 9505 (PERA Act of 2008)</b>, on top of SSS or GSIS.</li>
<li>For anyone with a TIN. You can contribute up to <b>₱200,000 a year</b>, or <b>₱400,000</b> if you are an overseas Filipino.</li>
<li>The money goes into approved products such as UITFs and mutual funds, through a PERA administrator (for example banks and ATRAM).</li>
<li>The value can fall if you choose an equity or balanced fund. It is not a deposit.</li>
</ul>
<h2 id="tax">The tax benefits</h2>
<ul>
<li><b>A 5% tax credit</b> on your contributions each year. Contribute ₱100,000 and you can deduct ₱5,000 from the income tax you owe. The most is ₱10,000 a year on ₱200,000.</li>
<li><b>Earnings inside PERA are tax-free.</b></li>
<li><b>Qualified withdrawals at retirement are tax-free.</b></li>
</ul>
<p>Under BIR RMC 94-2026, you no longer have to use the whole tax credit at once; you can request a tax credit certificate for just the amount you need.</p>
{CTA}
<h2 id="55">The "55 and 5" rule and the penalty</h2>
<p>You can withdraw PERA without penalty once you are <b>55 years old</b> and have <b>at least 5 years of contributions</b>. Withdraw early for a reason that is not allowed and a <b>20% penalty</b> applies; the BIR clarified how it is computed in RMC 91-2026. So put in only money that is surely for retirement.</p>
<h2 id="sino">Who PERA suits</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Situation</th><th>Does PERA fit?</th></tr></thead><tbody>
<tr><td>Employee who pays income tax and has an emergency fund</td><td>Yes. For example, ₱50,000 a year in contributions = a ₱2,500 tax credit, on top of fund earnings.</td></tr>
<tr><td>Minimum wage earner, or earning ₱250,000 or less a year</td><td>The tax credit is almost useless because you owe no income tax. MP2 fits better.</td></tr>
<tr><td>OFW</td><td>Yes, up to ₱400,000 a year. The tax credit can be used against other internal revenue taxes in the Philippines.</td></tr>
<tr><td>Self-employed or freelancer who pays income tax</td><td>Yes, especially without an employer retirement plan.</td></tr>
<tr><td>You need the money before 55</td><td>No. MP2, an RTB or a time deposit fits better.</td></tr>
</tbody></table></div>
<p><b>PERA vs MP2:</b> MP2 dividends are tax-free and the lock-in is only 5 years, but there is no tax credit. PERA gives a 5% tax credit but locks the money until 55. If you pay income tax and the money is surely for retirement, you can use both.</p>
<h2 id="paano">How to open one</h2>
<ol>
<li>Choose a PERA administrator (lists at the BSP and Insurance Commission).</li>
<li>Since March 2026, under the BSP\'s Open Finance for PERA Pilot, you can open an account online with ATRAM through GCash, UnionBank, PNB or RCBC.</li>
<li>Choose funds by age and risk: safer funds as retirement gets closer.</li>
<li>Keep your contribution records for the tax credit.</li>
</ol>
''',
  'faq':[('What is the maximum PERA contribution?','₱200,000 a year, or ₱400,000 for overseas Filipinos.'),
   ('What is the PERA tax credit?','5% of your contributions for the year, deductible from income tax. Up to ₱10,000 a year on ₱200,000.'),
   ('When can I withdraw PERA?','Once you are 55 and have at least 5 years of contributions. Earlier withdrawals carry a 20% penalty except for certain reasons.'),
   ('Does PERA suit a minimum wage earner?','Not really. Minimum wage earners are exempt from income tax, so the tax credit has nothing to offset. MP2 fits better.')]}},
# ---------------------------------------------------------------- inflation
{'grp':'saan','tl_slug':'ipon-at-inflation','en_slug':'savings-and-inflation-philippines',
 'cta_href':'/guides/mp2-vs-digital-bank-vs-time-deposit-vs-rtb/','cta_btn':('Ihambing ang mga lalagyan ng ipon','Compare savings options'),
 'refs':['infl_nov','infl_b30','bsp_fcst','infl_25','pna_mp2_25','dof_cmepa','rtb32','sec_crypto'],
 'tl':{'title':'Bakit lumiliit ang halaga ng ipon mo: inflation at ano ang puwedeng gawin',
  'desc':'Paliwanag sa inflation para sa ordinaryong Pilipino: 7.4% noong Nobyembre 2026, gaano kabilis lumiit ang halaga ng ipon, real return ng savings, time deposit, RTB at MP2, at mga praktikal na hakbang.',
  'lede':'Kung ang ₱1,000 mo ngayon ay mas kaunti na ang nabibili kaysa noong isang taon, inflation iyon. Mabilis ito ngayon. Narito kung paano ito nakakaapekto sa ipon mo, at ano ang magagawa.',
  'toc':[('ano','Ano ang inflation'),('ngayon','Gaano kataas ngayon'),('epekto','Epekto sa ipon'),('real','Real return'),('gawin','Ano ang gagawin')],
  'cta':'Tingnan kung aling lalagyan ng ipon ang may pinakamataas na kita pagkatapos ng tax.',
  'body':'''<h2 id="ano">Ano ang inflation</h2>
<p>Ang inflation ay ang pagtaas ng presyo ng mga bilihin at serbisyo. Kapag 7% ang inflation, ang binibili mo ng ₱1,000 noong isang taon ay mga ₱1,070 na ngayon. Ang pera mo ay hindi nawawala, pero mas kaunti na ang nabibili nito.</p>
<h2 id="ngayon">Gaano kataas ang inflation ngayon</h2>
<ul>
<li><b>7.4%</b> noong Nobyembre 2026, bumaba mula 7.8% noong Oktubre. Isang taon bago nito, 1.5% lang.</li>
<li><b>9.1%</b> para sa pinakamahirap na 30% ng mga pamilya, dahil mas malaking bahagi ng gastos nila ay pagkain at pamasahe.</li>
<li>Average na <b>5.8%</b> mula Enero hanggang Nobyembre 2026.</li>
<li>Ang tantiya ng BSP: 6.1% para sa buong 2026 at 6.0% para sa 2027.</li>
</ul>
<h2 id="epekto">Epekto sa ipon</h2>
<p>Kung ang ₱100,000 ay nakatago lang sa alkansya, ganito ang nabibili nito pagkalipas ng 5 taon (halaga sa presyo ngayon):</p>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Average na inflation kada taon</th><th>Nabibili pagkalipas ng 5 taon</th></tr></thead><tbody>
<tr><td>4%</td><td>mga ₱82,193</td></tr>
<tr><td>5.8%</td><td>mga ₱75,435</td></tr>
<tr><td>7.4%</td><td>mga ₱69,981</td></tr>
</tbody></table></div>
<p><b>Rule of 72:</b> hatiin ang 72 sa inflation rate para malaman kung ilang taon bago dumoble ang presyo. Sa 7.2%, mga 10 taon.</p>
{CTA}
<h2 id="real">Real return: kita pagkatapos ng tax at inflation</h2>
<p>Ang "real return" ay ang kita pagkatapos ibawas ang inflation. Halimbawa, kung 6% ang inflation (malapit sa tantiya ng BSP):</p>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Lalagyan</th><th>Kita pagkatapos ng tax</th><th>Tantiyang real return</th></tr></thead><tbody>
<tr><td>Alkansya</td><td>0%</td><td>mga -6%</td></tr>
<tr><td>Regular savings sa malaking bangko (0.0625%)</td><td>0.05%</td><td>mga -6%</td></tr>
<tr><td>Digital bank savings (3.5%)</td><td>2.8%</td><td>mga -3.2%</td></tr>
<tr><td>Time deposit (6%)</td><td>4.8%</td><td>mga -1.2%</td></tr>
<tr><td>RTB 32 (6.875%)</td><td>5.5%</td><td>mga -0.5%</td></tr>
<tr><td>Pag-IBIG MP2 (7.12% para sa 2025)</td><td>7.12%</td><td>mga +1.1%</td></tr>
</tbody></table></div>
<p>Simpleng pagbabawas ang tantiyang ito. Halimbawa lang ang rate ng digital bank at time deposit, at hindi garantisado ang dibidendo ng MP2 sa mga susunod na taon.</p>
<h2 id="gawin">Ano ang puwedeng gawin</h2>
<ol>
<li><b>Huwag itigil ang emergency fund.</b> Para ito sa kaligtasan, hindi sa kita. Ilagay sa digital bank para kahit papaano ay may 3% hanggang 4%, hindi sa savings na 0.0625%.</li>
<li><b>Ilipat ang pangmatagalang ipon</b> sa mas mataas ang kita: MP2 para sa 5 taon pataas, RTB o time deposit para sa may takdang petsa.</li>
<li><b>Bayaran ang mahal na utang.</b> Ang 5-6 at online loans ay mas mabilis lumaki kaysa sa anumang inflation.</li>
<li><b>Bawasan ang tagas sa gastos</b> at bumili nang maramihan sa mga bagay na hindi nasisira, kung kaya at may lalagyan.</li>
<li><b>Pataasin ang kita:</b> dagdag na skill, maliit na negosyo, o pakiusap sa sahod gamit ang datos ng inflation.</li>
<li><b>Mag-ingat sa "inflation-proof" na alok.</b> Ginagamit ng mga scammer ang takot sa inflation para mangako ng 5% hanggang 10% kada buwan. Basahin ang <a href="/guides/paano-malaman-kung-investment-scam/">gabay sa investment scam</a>.</li>
</ol>
''',
  'faq':[('Magkano ang inflation ngayon sa Pilipinas?','7.4% noong Nobyembre 2026 ayon sa PSA, at 9.1% para sa pinakamahirap na 30% ng mga pamilya.'),
   ('Paano nakakaapekto ang inflation sa ipon?','Lumiliit ang nabibili ng ipon. Sa 5.8% na average na inflation, ang ₱100,000 ay mabibili lang ang halagang mga ₱75,435 sa presyo ngayon pagkalipas ng 5 taon.'),
   ('Ano ang real return?','Ang kita ng ipon pagkatapos ng tax, bawas ang inflation. Kung mas mababa ang kita kaysa inflation, negatibo ang real return.'),
   ('Dapat bang itigil ang pag-iipon sa bangko dahil sa inflation?','Hindi. Kailangan pa rin ang emergency fund na madaling makuha. Ilipat lang sa mas mataas ang kita ang perang hindi kakailanganin nang ilang taon.')]},
 'en':{'title':'Why your savings are shrinking: inflation and what you can do',
  'desc':'Inflation explained for ordinary Filipinos: 7.4% in November 2026, how fast it shrinks savings, the real return of savings, time deposits, RTBs and MP2, and practical steps.',
  'lede':'If your ₱1,000 buys less now than a year ago, that is inflation. It is running fast right now. Here is how it affects your savings, and what you can do.',
  'toc':[('ano','What inflation is'),('ngayon','How high it is now'),('epekto','Effect on savings'),('real','Real return'),('gawin','What to do')],
  'cta':'See which savings option earns the most after tax.',
  'body':'''<h2 id="ano">What inflation is</h2>
<p>Inflation is the rise in the prices of goods and services. At 7% inflation, what cost ₱1,000 a year ago costs about ₱1,070 now. Your money does not disappear, but it buys less.</p>
<h2 id="ngayon">How high inflation is now</h2>
<ul>
<li><b>7.4%</b> in November 2026, down from 7.8% in October. A year earlier it was only 1.5%.</li>
<li><b>9.1%</b> for the poorest 30% of households, because food and transport take a bigger share of what they spend.</li>
<li>An average of <b>5.8%</b> from January to November 2026.</li>
<li>The BSP forecast: 6.1% for all of 2026 and 6.0% for 2027.</li>
</ul>
<h2 id="epekto">Effect on savings</h2>
<p>If ₱100,000 just sits in a piggy bank, this is what it buys after 5 years (valued at today\'s prices):</p>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Average inflation a year</th><th>What it buys after 5 years</th></tr></thead><tbody>
<tr><td>4%</td><td>about ₱82,193</td></tr>
<tr><td>5.8%</td><td>about ₱75,435</td></tr>
<tr><td>7.4%</td><td>about ₱69,981</td></tr>
</tbody></table></div>
<p><b>Rule of 72:</b> divide 72 by the inflation rate to see how many years it takes prices to double. At 7.2%, about 10 years.</p>
{CTA}
<h2 id="real">Real return: earnings after tax and inflation</h2>
<p>"Real return" is what you earn after subtracting inflation. For example, with 6% inflation (close to the BSP forecast):</p>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Option</th><th>Earnings after tax</th><th>Rough real return</th></tr></thead><tbody>
<tr><td>Piggy bank</td><td>0%</td><td>about -6%</td></tr>
<tr><td>Regular savings at a big bank (0.0625%)</td><td>0.05%</td><td>about -6%</td></tr>
<tr><td>Digital bank savings (3.5%)</td><td>2.8%</td><td>about -3.2%</td></tr>
<tr><td>Time deposit (6%)</td><td>4.8%</td><td>about -1.2%</td></tr>
<tr><td>RTB 32 (6.875%)</td><td>5.5%</td><td>about -0.5%</td></tr>
<tr><td>Pag-IBIG MP2 (7.12% for 2025)</td><td>7.12%</td><td>about +1.1%</td></tr>
</tbody></table></div>
<p>This rough estimate uses simple subtraction. The digital bank and time deposit rates are examples, and future MP2 dividends are not guaranteed.</p>
<h2 id="gawin">What you can do</h2>
<ol>
<li><b>Do not stop your emergency fund.</b> It is for safety, not earnings. Keep it in a digital bank so it earns at least 3% to 4%, not in 0.0625% savings.</li>
<li><b>Move long-term savings</b> to higher earners: MP2 for 5 years or more, an RTB or time deposit for dated goals.</li>
<li><b>Pay off expensive debt.</b> 5-6 and online loans grow faster than any inflation.</li>
<li><b>Cut spending leaks</b> and buy non-perishables in bulk, if you can afford it and have space.</li>
<li><b>Raise your income:</b> a new skill, a small business, or asking for a raise using inflation data.</li>
<li><b>Beware "inflation-proof" offers.</b> Scammers use fear of inflation to promise 5% to 10% a month. Read the <a href="/guides/en/how-to-spot-an-investment-scam-philippines/">investment scam guide</a>.</li>
</ol>
''',
  'faq':[('What is inflation in the Philippines now?','7.4% in November 2026 according to the PSA, and 9.1% for the poorest 30% of households.'),
   ('How does inflation affect savings?','Your savings buy less. At 5.8% average inflation, ₱100,000 will buy only about ₱75,435 worth at today\'s prices after 5 years.'),
   ('What is real return?','What your savings earn after tax, minus inflation. If earnings are below inflation, the real return is negative.'),
   ('Should I stop saving in the bank because of inflation?','No. You still need an easy-to-reach emergency fund. Just move money you will not need for years to higher earners.')]}},
]
