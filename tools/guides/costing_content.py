# Content of the Puhunan guides. TL = Tagalog/Taglish, EN = English.
COOKIE_TL='''<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Gastos (isang batch)</th><th>Halaga</th></tr></thead><tbody>
<tr><td>Sangkap (harina, butter, asukal, itlog, chocolate chips at iba pa), kasama ang 3% na palugit sa sayang</td><td>₱375.67</td></tr>
<tr><td>Packaging: pouch at sticker para sa 11.5 pack</td><td>₱31.05</td></tr>
<tr><td>Gas: 50 minuto (10 preheat + 4 salang × 10 minuto) sa ₱1,300 na tangke na tumatagal ng 20 oras</td><td>₱54.17</td></tr>
<tr><td>Paggawa: 2 oras × ₱94.38</td><td>₱188.76</td></tr>
<tr><td>Bahagi ng buwanang gastos (internet ₱300 + oven ₱6,000 ÷ 36 buwan = ₱466.67, hinati sa 8 batch)</td><td>₱58.33</td></tr>
<tr><th>Kabuuang gastos ng batch</th><th>₱707.98</th></tr></tbody></table></div>'''
COOKIE_EN='''<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Cost (one batch)</th><th>Amount</th></tr></thead><tbody>
<tr><td>Ingredients (flour, butter, sugar, eggs, chocolate chips and the rest), with a 3% waste allowance</td><td>₱375.67</td></tr>
<tr><td>Packaging: pouch and sticker for 11.5 packs</td><td>₱31.05</td></tr>
<tr><td>Gas: 50 minutes (10 preheat + 4 loads × 10 minutes) with a ₱1,300 tank that lasts 20 hours</td><td>₱54.17</td></tr>
<tr><td>Labor: 2 hours × ₱94.38</td><td>₱188.76</td></tr>
<tr><td>Share of monthly costs (internet ₱300 + oven ₱6,000 ÷ 36 months = ₱466.67, shared by 8 batches)</td><td>₱58.33</td></tr>
<tr><th>Total batch cost</th><th>₱707.98</th></tr></tbody></table></div>'''

GUIDES=[
# ---------------------------------------------------------------- 1
{'tl_slug':'paano-mag-costing-ng-produktong-pagkain','en_slug':'how-to-cost-a-food-product',
 'refs':['dti_cavite','dti_rizal','dti_cavinti','dti_r2','dti_quezon','ifas','alberta','osu','wage_dole'],
 'tl':{'title':'Paano mag-costing ng produktong pagkain: gabay batay sa DTI',
  'desc':'Step-by-step na costing para sa cookies, kakanin at iba pang lutong paninda: sangkap, packaging, labor at overhead, gastos kada piraso, at patong. Batay sa itinuturo ng DTI at Negosyo Center.',
  'lede':'Maraming nagtitinda ng pagkain ang nagpepresyo batay sa hula o sa presyo ng iba, at nalalaman lang na lugi kapag ubos na ang puhunan. Ganito ang tamang costing, gaya ng itinuturo sa mga seminar ng DTI.',
  'toc':[('dti','Ang itinuturo ng DTI'),('bahagi','3 bahagi ng gastos'),('hakbang','9 na hakbang'),('halimbawa','Halimbawa'),('mali','Karaniwang mali')],
  'cta':'Gawin ang costing na ito sa ilang minuto gamit ang Puhunan. Libre, may tasa at kutsara, at walang sign-up.',
  'body':'''<h2 id="dti">Ang itinuturo ng DTI at Negosyo Center</h2>
<p>Regular na nagsasagawa ang DTI at mga Negosyo Center ng seminar sa costing at pricing para sa maliliit na negosyo. Sa mga ulat ng DTI, paulit-ulit ang mga paksang ito:</p>
<ul>
<li><b>Costing sheet</b> at <b>recipe costing sheet</b>: nakasulat ang bawat gastos ng isang batch o produkto.</li>
<li><b>Cost-plus pricing</b>: alamin muna ang buong gastos, saka idagdag ang patong.</li>
<li><b>Uri ng gastos</b>: variable (sumasabay sa dami ng gawa), fixed (pareho kahit walang gawa) at mixed.</li>
<li><b>Break-even point</b>: ilan ang kailangang maibenta para mabawi ang gastos.</li>
<li><b>Product at process standardization</b>: parehong recipe, timbang at proseso tuwing gagawa, para pareho ang lasa at ang gastos.</li>
</ul>
<p>Libre ang marami sa mga seminar na ito. Magtanong sa pinakamalapit na Negosyo Center sa munisipyo o city hall.</p>

<h2 id="bahagi">Ang 3 bahagi ng gastos</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Bahagi</th><th>Kasama dito</th></tr></thead><tbody>
<tr><td><b>Direktang materyales</b></td><td>Lahat ng sangkap, at ang packaging: plastic, kahon, sticker, ribbon, wax paper</td></tr>
<tr><td><b>Direktang paggawa (labor)</b></td><td>Oras ng gumagawa, kasama ka, mula paghahanda hanggang pag-pack at paglinis</td></tr>
<tr><td><b>Overhead</b></td><td>Gas o kuryente sa pagluluto, renta o bahagi nito, internet at load, permit, at ang pagkasira ng oven, mixer at kawali</td></tr></tbody></table></div>

<h2 id="hakbang">9 na hakbang sa costing</h2>
<ol>
<li><b>Isulat ang standard na recipe</b> ng isang batch, sa gramo kung kaya. Ito ang batayan ng lahat.</li>
<li><b>Alamin ang presyo kada gramo, ml o piraso</b> ng bawat sangkap: presyo ng pack ÷ laman. Hal. ₱145 ÷ 225 g na butter = ₱0.644 kada gramo.</li>
<li><b>Kuwentahin ang gastos ng sangkap sa batch</b>: dami na ginamit × presyo kada gramo. Magdagdag ng 2–5% na palugit para sa naiiwan sa bowl at natapon.</li>
<li><b>Bilangin ang nagawa at ang sira.</b> Kung 48 ang nagawa at 2 ang nasunog o natikman, 46 lang ang hahatian ng gastos.</li>
<li><b>Idagdag ang packaging</b> kada piraso o kada pack.</li>
<li><b>Idagdag ang labor</b>: oras × bayad kada oras. Kahit ikaw ang gumagawa, isama ito.</li>
<li><b>Idagdag ang overhead</b>: gas o kuryente ng batch, at ang buwanang gastos na hinati sa bilang ng batch kada buwan. Kung mas matagal sa oven o mas mahirap gawin ang isang produkto, mas tamang hatiin ayon sa minuto sa oven o sa oras ng paggawa.</li>
<li><b>Hatiin ang kabuuang gastos</b> sa bilang ng maibebentang piraso o pack.</li>
<li><b>Idagdag ang patong</b> at i-round up sa presyong madaling bayaran.</li>
</ol>
{CTA}
<h2 id="halimbawa">Halimbawa: chocolate chip cookies</h2>
<p>Isang batch na 48 cookies, 2 ang sira, ibinebenta nang 4 kada pack. Halimbawang presyo lang ang ginamit.</p>
'''+COOKIE_TL+'''
<ul>
<li>Maibebenta: 46 piraso = 11.5 pack</li>
<li>Gastos kada piraso: ₱707.98 ÷ 46 = <b>₱15.39</b>. Gastos kada pack: <b>₱61.56</b></li>
<li>Sa 60% na patong: ₱61.56 × 1.6 = ₱98.50, i-round up sa <b>₱99 kada pack</b>. Tubo: ₱37.44 kada pack (37.8% ng presyo)</li>
</ul>
<p>Pansinin: kung sangkap lang ang binilang (₱375.67 ÷ 11.5 = ₱32.67 kada pack), aakalain mong napakalaki ng tubo sa ₱99. Ang labor, gas at overhead ay halos kalahati ng tunay na gastos.</p>

<h2 id="mali">Karaniwang mali sa costing</h2>
<ul>
<li><b>Hindi isinasama ang sariling oras.</b> Ang "tubo" ay sahod mo lang pala, at hindi mo kayang kumuha ng katulong paglaki ng order.</li>
<li><b>Nakakalimutan ang gas, kuryente at packaging.</b> Maliit isa-isa, pero malaki kapag pinagsama.</li>
<li><b>Lumang presyo ng sangkap.</b> I-update ang costing tuwing magbabago ang presyo sa palengke.</li>
<li><b>Hinahati sa lahat ng nagawa, kasama ang sira.</b> Hatiin lang sa maibebenta.</li>
<li><b>Hula ang sukat.</b> Iba-iba ang laman ng "isang tasa" depende sa paglagay. Timbangin kung kaya.</li>
<li><b>Ginagaya ang presyo ng iba nang hindi alam ang sariling gastos.</b> Iba ang gastos, recipe at laki ng bawat nagtitinda.</li>
</ul>
''',
  'faq':[('Ano ang costing sheet?','Isang listahan ng lahat ng gastos sa paggawa ng isang batch: sangkap, packaging, labor at overhead. Dito makikita ang gastos kada piraso bago itakda ang presyo.'),
   ('Kailangan bang isama ang sariling oras kung ako lang ang gumagawa?','Oo. Itinuturing itong direktang paggawa. Kung hindi isasama, hindi mo malalaman kung may tunay na tubo ang negosyo bukod sa sahod mo.'),
   ('Gaano kadalas dapat ulitin ang costing?','Tuwing magbabago ang presyo ng pangunahing sangkap, gas o packaging, at kahit isang beses kada buwan.'),
   ('Saan puwedeng mag-aral ng costing nang libre?','Sa mga seminar ng DTI at Negosyo Center sa inyong lugar. Magtanong sa Negosyo Center sa munisipyo o city hall.')]},
 'en':{'title':'How to cost a food product: a guide based on DTI training',
  'desc':'Step-by-step costing for cookies, kakanin and other food products: ingredients, packaging, labor and overhead, cost per piece, and markup. Based on what DTI and Negosyo Centers teach.',
  'lede':'Many food sellers set prices by guesswork or by copying others, and only find out they are losing money when the capital runs out. This is proper costing, as taught in DTI seminars.',
  'toc':[('dti','What DTI teaches'),('bahagi','3 parts of cost'),('hakbang','9 steps'),('halimbawa','Example'),('mali','Common mistakes')],
  'cta':'Do this costing in minutes with Puhunan. Free, works with cups and spoons, no sign-up.',
  'body':'''<h2 id="dti">What DTI and Negosyo Centers teach</h2>
<p>DTI and Negosyo Centers regularly hold costing and pricing seminars for small businesses. DTI reports on these seminars keep returning to the same topics:</p>
<ul>
<li><b>The costing sheet</b> and <b>recipe costing sheet</b>: every cost of a batch or product written down.</li>
<li><b>Cost-plus pricing</b>: know the full cost first, then add the markup.</li>
<li><b>Types of cost</b>: variable (rises with output), fixed (the same even with no output) and mixed.</li>
<li><b>Break-even point</b>: how many you must sell to cover your costs.</li>
<li><b>Product and process standardization</b>: the same recipe, weights and process every time, so taste and cost stay the same.</li>
</ul>
<p>Many of these seminars are free. Ask at the Negosyo Center in your municipal or city hall.</p>

<h2 id="bahagi">The 3 parts of cost</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Part</th><th>Includes</th></tr></thead><tbody>
<tr><td><b>Direct materials</b></td><td>All ingredients, and packaging: plastic, boxes, stickers, ribbon, wax paper</td></tr>
<tr><td><b>Direct labor</b></td><td>Time of whoever makes it, including you, from prep to packing and clean-up</td></tr>
<tr><td><b>Overhead</b></td><td>Gas or electricity for cooking, rent or a share of it, internet and load, permits, and wear on the oven, mixer and pans</td></tr></tbody></table></div>

<h2 id="hakbang">9 steps to cost a product</h2>
<ol>
<li><b>Write down a standard recipe</b> for one batch, in grams if you can. Everything rests on this.</li>
<li><b>Find the price per gram, ml or piece</b> of each ingredient: pack price ÷ contents. E.g. ₱145 ÷ 225 g of butter = ₱0.644 per gram.</li>
<li><b>Work out the ingredient cost of the batch</b>: amount used × price per gram. Add 2–5% for what stays in the bowl or spills.</li>
<li><b>Count what you made and the rejects.</b> If you made 48 and 2 burned or were tasted, only 46 share the cost.</li>
<li><b>Add packaging</b> per piece or per pack.</li>
<li><b>Add labor</b>: hours × pay per hour. Count it even if you make it yourself.</li>
<li><b>Add overhead</b>: the batch's gas or electricity, and monthly costs divided by the batches you make each month. If one product takes longer in the oven or more work, sharing by oven minutes or labor hours is fairer.</li>
<li><b>Divide the total cost</b> by the pieces or packs you can sell.</li>
<li><b>Add your markup</b> and round up to an easy price.</li>
</ol>
{CTA}
<h2 id="halimbawa">Example: chocolate chip cookies</h2>
<p>A batch of 48 cookies, 2 rejects, sold 4 to a pack. The prices are examples only.</p>
'''+COOKIE_EN+'''
<ul>
<li>Sellable: 46 pieces = 11.5 packs</li>
<li>Cost per piece: ₱707.98 ÷ 46 = <b>₱15.39</b>. Cost per pack: <b>₱61.56</b></li>
<li>At a 60% markup: ₱61.56 × 1.6 = ₱98.50, rounded up to <b>₱99 a pack</b>. Profit: ₱37.44 a pack (37.8% of the price)</li>
</ul>
<p>Notice: counting only ingredients (₱375.67 ÷ 11.5 = ₱32.67 a pack), ₱99 looks like a huge profit. Labor, gas and overhead are almost half of the real cost.</p>

<h2 id="mali">Common costing mistakes</h2>
<ul>
<li><b>Leaving out your own time.</b> Your "profit" is then only your wage, and you cannot afford a helper when orders grow.</li>
<li><b>Forgetting gas, electricity and packaging.</b> Small one by one, large together.</li>
<li><b>Old ingredient prices.</b> Update your costing whenever market prices change.</li>
<li><b>Dividing by everything made, rejects included.</b> Divide only by what you can sell.</li>
<li><b>Guessing measures.</b> "One cup" holds different amounts depending on how you fill it. Weigh if you can.</li>
<li><b>Copying others' prices without knowing your own cost.</b> Every seller's costs, recipe and size differ.</li>
</ul>
''',
  'faq':[('What is a costing sheet?','A list of every cost in making one batch: ingredients, packaging, labor and overhead. It shows the cost per piece before you set a price.'),
   ('Do I count my own time if I work alone?','Yes. It is direct labor. Without it you cannot tell whether the business makes a real profit beyond your wage.'),
   ('How often should I redo my costing?','Whenever the price of a main ingredient, gas or packaging changes, and at least once a month.'),
   ('Where can I learn costing for free?','At DTI and Negosyo Center seminars in your area. Ask at the Negosyo Center in your municipal or city hall.')]}},
# ---------------------------------------------------------------- 2
{'tl_slug':'markup-vs-margin-presyo-ng-produkto','en_slug':'markup-vs-margin-pricing-food-products',
 'refs':['msu','alberta','dti_pakil','dti_cavite','klikit','bir_rr8','bir_rmc69'],
 'tl':{'title':'Markup vs margin: paano magpresyo ng produktong pagkain',
  'desc':'Ang pagkakaiba ng markup (patong) at margin (tubo), may table ng conversion, at paano magpresyo para sa direktang benta, reseller at delivery app tulad ng GrabFood at foodpanda.',
  'lede':'"50% ang patong ko, kaya 50% ang tubo ko." Hindi. Ang 50% na markup ay 33% na margin lang. Kapag nagkamali dito, mas maliit ang kita kaysa inaakala, lalo na kapag may reseller o delivery app.',
  'toc':[('kahulugan','Markup at margin'),('table','Conversion table'),('pumili','Paano pumili ng presyo'),('channel','Reseller at delivery app'),('bawas','Fee at buwis'),('taas','Kailan magtaas')],
  'cta':'Ilagay ang gastos at gustong patong o tubo sa Puhunan. Ipapakita ang presyo para sa customer, reseller at delivery app.',
  'body':'''<h2 id="kahulugan">Ano ang markup at margin</h2>
<ul>
<li><b>Markup (patong)</b>: porsiyento ng <i>gastos</i> na idinadagdag. Presyo = gastos × (1 + markup).</li>
<li><b>Margin (tubo)</b>: porsiyento ng <i>presyo</i> na tubo. Presyo = gastos ÷ (1 − margin).</li>
</ul>
<div class="ex"><span class="lb">Halimbawa</span><p>Gastos kada pack: ₱60. Markup na 50%: ₱60 × 1.5 = ₱90. Tubo: ₱30, na 33% ng ₱90.</p><p>Margin na 50%: ₱60 ÷ 0.5 = ₱120. Tubo: ₱60, na 100% na markup.</p></div>

<h2 id="table">Conversion table</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Markup (sa gastos)</th><th>Katumbas na margin (sa presyo)</th><th>Presyo kung ₱60 ang gastos</th></tr></thead><tbody>
<tr><td>25%</td><td>20%</td><td>₱75</td></tr><tr><td>42.9%</td><td>30%</td><td>₱85.71</td></tr><tr><td>50%</td><td>33.3%</td><td>₱90</td></tr><tr><td>66.7%</td><td>40%</td><td>₱100</td></tr><tr><td>100%</td><td>50%</td><td>₱120</td></tr><tr><td>150%</td><td>60%</td><td>₱150</td></tr></tbody></table></div>
<p>Margin = markup ÷ (1 + markup). Markup = margin ÷ (1 − margin).</p>

<h2 id="pumili">Paano pumili ng presyo</h2>
<ol>
<li><b>Buong gastos ang sahig.</b> Kasama ang labor at overhead. Hindi ka dapat magbenta nang mas mababa rito nang matagal.</li>
<li><b>Tingnan ang presyo sa merkado.</b> Ihambing sa katulad na produkto sa lugar mo at online, sa parehong laki at kalidad.</li>
<li><b>Isipin ang halaga sa customer.</b> Ang mas malaki, mas masarap, homemade o magandang pang-regalo ay puwedeng mas mataas.</li>
<li><b>I-round up</b> sa ₱5 o ₱10 para madaling magbayad at magsukli.</li>
</ol>
<p>Sa mga seminar ng Negosyo Center, itinuturo din ang <b>price mixing</b> (may produktong mababa ang tubo pero pang-akit, at may mataas ang tubo) at <b>price adjusting</b> (pagbabago ng presyo kapag nagbago ang gastos o demand). Sa food wholesale sa ibang bansa, karaniwan ang mga 40% na gross margin.</p>
{CTA}
<h2 id="channel">Reseller at delivery app</h2>
<h3>Reseller</h3>
<p>Karaniwang binibigyan ng diskwento ang reseller mula sa retail na presyo. Kung ₱99 ang retail at 20% ang diskwento, ₱79.20 ang bayad ng reseller. Kung ₱61.56 ang gastos mo, ₱17.64 ang tubo mo kada pack sa halip na ₱37.44. Ayos lang ito dahil marami silang kinukuha at wala kang oras sa pagbebenta, pero magtakda ng minimum na order at tiyaking may tubo pa rin.</p>
<h3>Delivery app (GrabFood, foodpanda at iba pa)</h3>
<p>Kumukuha ng komisyon ang app sa bawat order. Ayon sa tantiya ng isang third-party na kumpanya, mga 18% hanggang 33% ito sa Pilipinas depende sa app at plano. Tingnan ang mismong kontrata mo sa app.</p>
<div class="ex"><span class="lb">Presyo sa app para pareho ang tubo</span><p>(Gastos + gustong tubo) ÷ (1 − komisyon) = (₱61.56 + ₱37.44) ÷ 0.75 = <b>₱132</b> sa 25% na komisyon.</p><p>Kung ₱99 din sa app, ₱99 × 0.75 − ₱61.56 = ₱12.69 lang ang tubo.</p></div>

<h2 id="bawas">Fee at buwis na bawas sa benta</h2>
<p>Kung may bawas sa bawat benta, gaya ng card fee o buwis na batay sa benta, idagdag ito sa presyo: presyo = (gastos + tubo) ÷ (1 − bawas).</p>
<ul>
<li>Ang rehistradong self-employed na hindi VAT at hanggang ₱3 milyon ang benta kada taon ay puwedeng pumili ng <b>8% income tax</b> sa benta na lampas ₱250,000, kapalit ng graduated income tax at percentage tax.</li>
<li>Kung hindi pinili ang 8%, karaniwang may <b>3% percentage tax</b> sa benta (o 12% VAT kung VAT-registered), bukod sa income tax.</li>
</ul>
<p class="note">Kumonsulta sa BIR o sa accountant para sa sitwasyon mo. Hindi ito payo sa buwis.</p>

<h2 id="taas">Kailan magtaas ng presyo</h2>
<ul>
<li>Kapag lumiit ang tubo sa ibaba ng target mo dahil tumaas ang sangkap, gas o packaging.</li>
<li>Kapag lagi kang ubos at may pila ng order.</li>
<li>Magpaalam nang maaga sa suki, at ipaliwanag nang maikli. Puwede ring panatilihin ang presyo pero baguhin ang laki o laman ng pack, basta malinaw sa label.</li>
</ul>
''',
  'faq':[('Ilang porsiyento ang dapat na patong sa homemade na pagkain?','Walang iisang tamang porsiyento. Siguraduhing buong gastos (kasama labor at overhead) ang batayan, saka tingnan ang presyo sa merkado. Maraming nagtitinda ang nasa 40% hanggang 100% na markup sa buong gastos, depende sa produkto at bentahan.'),
   ('Ang 50% na markup ba ay 50% na tubo?','Hindi. Ang 50% na markup ay 33% na margin, ibig sabihin 33 sentimo ng bawat piso ng benta ang tubo.'),
   ('Bakit mas mahal ang presyo ko sa GrabFood o foodpanda?','Dahil may komisyon ang app sa bawat order. Para pareho ang tubo, hatiin ang (gastos + tubo) sa (1 − komisyon).'),
   ('Paano ko isasama ang buwis sa presyo?','Kung porsiyento ng benta ang buwis o fee, hatiin ang (gastos + tubo) sa (1 − porsiyento). Kumonsulta sa BIR o accountant kung aling buwis ang para sa iyo.')]},
 'en':{'title':'Markup vs margin: how to price a food product',
  'desc':'The difference between markup and margin, a conversion table, and how to price for direct sales, resellers and delivery apps like GrabFood and foodpanda.',
  'lede':'"My markup is 50%, so my profit is 50%." No. A 50% markup is only a 33% margin. Get this wrong and you earn less than you think, especially with resellers or delivery apps.',
  'toc':[('kahulugan','Markup and margin'),('table','Conversion table'),('pumili','Choosing a price'),('channel','Resellers and apps'),('bawas','Fees and taxes'),('taas','When to raise prices')],
  'cta':'Enter your cost and target markup or margin in Puhunan. It shows the price for customers, resellers and delivery apps.',
  'body':'''<h2 id="kahulugan">What markup and margin mean</h2>
<ul>
<li><b>Markup</b>: a percentage of <i>cost</i> added on top. Price = cost × (1 + markup).</li>
<li><b>Margin</b>: the percentage of the <i>price</i> that is profit. Price = cost ÷ (1 − margin).</li>
</ul>
<div class="ex"><span class="lb">Example</span><p>Cost per pack: ₱60. A 50% markup: ₱60 × 1.5 = ₱90. Profit: ₱30, which is 33% of ₱90.</p><p>A 50% margin: ₱60 ÷ 0.5 = ₱120. Profit: ₱60, which is a 100% markup.</p></div>

<h2 id="table">Conversion table</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Markup (on cost)</th><th>Same as margin (on price)</th><th>Price if cost is ₱60</th></tr></thead><tbody>
<tr><td>25%</td><td>20%</td><td>₱75</td></tr><tr><td>42.9%</td><td>30%</td><td>₱85.71</td></tr><tr><td>50%</td><td>33.3%</td><td>₱90</td></tr><tr><td>66.7%</td><td>40%</td><td>₱100</td></tr><tr><td>100%</td><td>50%</td><td>₱120</td></tr><tr><td>150%</td><td>60%</td><td>₱150</td></tr></tbody></table></div>
<p>Margin = markup ÷ (1 + markup). Markup = margin ÷ (1 − margin).</p>

<h2 id="pumili">How to choose a price</h2>
<ol>
<li><b>Full cost is the floor.</b> Labor and overhead included. Do not sell below it for long.</li>
<li><b>Check the market.</b> Compare similar products nearby and online, at the same size and quality.</li>
<li><b>Think about value to the customer.</b> Bigger, tastier, homemade or gift-ready can sell higher.</li>
<li><b>Round up</b> to ₱5 or ₱10 so paying and giving change is easy.</li>
</ol>
<p>Negosyo Center seminars also teach <b>price mixing</b> (some low-profit items to draw buyers, some high-profit ones) and <b>price adjusting</b> (changing prices when costs or demand change). In food wholesale abroad, a gross margin of about 40% is common.</p>
{CTA}
<h2 id="channel">Resellers and delivery apps</h2>
<h3>Resellers</h3>
<p>Resellers usually get a discount off the retail price. If retail is ₱99 and the discount is 20%, the reseller pays ₱79.20. With a cost of ₱61.56, you earn ₱17.64 a pack instead of ₱37.44. That can be fine since they buy more and you spend no time selling, but set a minimum order and make sure there is still a profit.</p>
<h3>Delivery apps (GrabFood, foodpanda and others)</h3>
<p>The app takes a commission on each order. A third-party company estimates about 18% to 33% in the Philippines depending on the app and plan. Check your own contract with the app.</p>
<div class="ex"><span class="lb">App price for the same profit</span><p>(Cost + target profit) ÷ (1 − commission) = (₱61.56 + ₱37.44) ÷ 0.75 = <b>₱132</b> at 25% commission.</p><p>At ₱99 on the app too, profit is only ₱99 × 0.75 − ₱61.56 = ₱12.69.</p></div>

<h2 id="bawas">Fees and taxes taken from sales</h2>
<p>If something is taken from every sale, like a card fee or a tax on sales, build it into the price: price = (cost + profit) ÷ (1 − deduction).</p>
<ul>
<li>A registered non-VAT self-employed person with sales up to ₱3 million a year can choose the <b>8% income tax</b> on sales above ₱250,000, in place of the graduated income tax and percentage tax.</li>
<li>Without the 8% option, there is usually a <b>3% percentage tax</b> on sales (or 12% VAT if VAT-registered), on top of income tax.</li>
</ul>
<p class="note">Ask the BIR or an accountant about your situation. This is not tax advice.</p>

<h2 id="taas">When to raise prices</h2>
<ul>
<li>When your margin falls below your target because ingredients, gas or packaging went up.</li>
<li>When you always sell out and orders queue up.</li>
<li>Tell regular customers early and explain briefly. You can also keep the price and change the size or count in the pack, as long as the label is clear.</li>
</ul>
''',
  'faq':[('What markup should I use for homemade food?','There is no single right percentage. Make sure full cost (labor and overhead included) is the base, then look at market prices. Many sellers land around 40% to 100% markup on full cost, depending on the product and channel.'),
   ('Is a 50% markup a 50% profit?','No. A 50% markup is a 33% margin: 33 centavos of every peso of sales is profit.'),
   ('Why should my price be higher on GrabFood or foodpanda?','Because the app takes a commission on each order. For the same profit, divide (cost + profit) by (1 − commission).'),
   ('How do I include taxes in my price?','If the tax or fee is a percentage of sales, divide (cost + profit) by (1 − that percentage). Ask the BIR or an accountant which tax applies to you.')]}},
# ---------------------------------------------------------------- 3
{'tl_slug':'sukat-at-conversion-sa-pagbe-bake','en_slug':'baking-measurements-cups-to-grams',
 'refs':['ka','atk','dti_quezon','dti_mimaropa'],
 'tl':{'title':'Tasa, kutsara at gramo: sukat at conversion sa pagbe-bake',
  'desc':'Ilang gramo ang isang tasa ng harina, asukal, butter at iba pa? Table ng conversion mula tasa, kutsara at kutsarita papuntang gramo, at bakit mas tama ang timbang sa costing.',
  'lede':'Kilo ang bili mo ng harina pero tasa ang gamit sa recipe. Para malaman ang gastos, kailangan mong malaman kung ilang gramo ang isang tasa ng bawat sangkap. Iba-iba ito.',
  'toc':[('bakit','Bakit timbangin'),('table','Gramo kada tasa'),('pack','Laki ng pack at itlog'),('sukatin','Sukatin ang sarili mong tasa')],
  'cta':'Sa Puhunan, puwedeng tasa, kutsara, kutsarita, gramo, ml, piraso o "½ lata" ang ilagay. Ito na ang magko-convert.',
  'body':'''<h2 id="bakit">Bakit mas tama ang timbang</h2>
<p>Ang isang tasa ay sukat ng <i>dami</i>, hindi ng <i>bigat</i>. Ang isang tasang asukal ay mas mabigat kaysa isang tasang harina. Kahit ang harina mismo ay iba-iba: depende kung sinalok o kinutsara ang paglagay. Ayon sa King Arthur Baking, 120 g ang isang tasang all-purpose flour, pero sa America's Test Kitchen, 142 g. Halos 18% ang agwat, kaya ganoon din kalaki ang puwedeng mali sa gastos at sa lasa.</p>
<p>Kaya inirerekomenda ng mga panaderya ang digital na timbangan. Bahagi rin ito ng <b>product at process standardization</b> na itinuturo ng DTI: parehong timbang tuwing gagawa para pareho ang kalidad at gastos.</p>

<h2 id="table">Ilang gramo ang isang tasa</h2>
<p>Batay sa King Arthur Baking ingredient weight chart. Ang 1 kutsara ay 1/16 ng tasa, at ang 1 kutsarita ay 1/3 ng kutsara. Tantiya ito; mas tama ang sariling timbang.</p>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Sangkap</th><th>1 tasa</th><th>1 kutsara</th><th>1 kutsarita</th></tr></thead><tbody>
<tr><td>Harina (all-purpose, bread, cake)</td><td>120 g</td><td>7.5 g</td><td>2.5 g</td></tr>
<tr><td>Asukal na puti</td><td>198 g</td><td>12.4 g</td><td>4.1 g</td></tr>
<tr><td>Asukal na pula (siksik)</td><td>213 g</td><td>13.3 g</td><td>4.4 g</td></tr>
<tr><td>Powdered sugar</td><td>113 g</td><td>7.1 g</td><td>2.4 g</td></tr>
<tr><td>Butter</td><td>227 g</td><td>14.2 g</td><td>4.7 g</td></tr>
<tr><td>Mantika (vegetable oil)</td><td>198 g</td><td>12.4 g</td><td>4.1 g</td></tr>
<tr><td>Fresh milk</td><td>227 g</td><td>14.2 g</td><td>4.7 g</td></tr>
<tr><td>Condensada</td><td>312 g</td><td>19.5 g</td><td>6.5 g</td></tr>
<tr><td>Evaporada</td><td>226 g</td><td>14.1 g</td><td>4.7 g</td></tr>
<tr><td>Chocolate chips</td><td>170 g</td><td>10.6 g</td><td>3.5 g</td></tr>
<tr><td>Rolled oats</td><td>89 g</td><td>5.6 g</td><td>1.9 g</td></tr>
<tr><td>Cornstarch</td><td>112 g</td><td>7 g</td><td>2.3 g</td></tr>
<tr><td>Baking powder</td><td>192 g</td><td>12 g</td><td>4 g</td></tr>
<tr><td>Baking soda</td><td>288 g</td><td>18 g</td><td>6 g</td></tr>
<tr><td>Asin</td><td>288 g</td><td>18 g</td><td>6 g</td></tr>
<tr><td>Pulot (honey)</td><td>336 g</td><td>21 g</td><td>7 g</td></tr>
<tr><td>Desiccated coconut</td><td>85 g</td><td>5.3 g</td><td>1.8 g</td></tr>
<tr><td>Malagkit flour (glutinous rice flour)</td><td>120 g</td><td>7.5 g</td><td>2.5 g</td></tr>
<tr><td>Rice flour</td><td>142 g</td><td>8.9 g</td><td>3 g</td></tr></tbody></table></div>
{CTA}
<h2 id="pack">Laki ng pack, lata at itlog</h2>
<ul>
<li><b>Basahin ang label.</b> Nakasulat ang laman sa gramo o ml. Iyon ang ilagay sa costing, hindi ang "isang lata."</li>
<li><b>Gramo vs ml.</b> Ang ml ay sukat ng dami. Kung ml ang nakasulat (hal. evaporada) pero gramo ang gamit sa recipe, kailangan ang timbang ng 1 tasa para ma-convert.</li>
<li><b>Itlog.</b> Ang 1 tray ay 30 piraso at ang 1 dosena ay 12. Ang isang large na itlog ay mga 50 g kung walang balat, kaya kung "100 g na itlog" ang recipe, mga 2 itlog iyon.</li>
<li><b>"½ lata"</b> ng condensada ay kalahati ng nakasulat sa label, hal. 195 g kung 390 g ang lata.</li>
</ul>

<h2 id="sukatin">Paano sukatin ang sarili mong tasa</h2>
<ol>
<li>Ilagay ang tasa sa timbangan at i-zero (tare).</li>
<li>Punuin ang tasa gaya ng karaniwan mong ginagawa, at pantayin.</li>
<li>Isulat ang gramo. Ulitin nang tatlong beses at kunin ang average.</li>
<li>Ilagay ang numerong ito sa "Timbang ng 1 tasa" ng sangkap sa Puhunan at lagyan ng check ang "Tinimbang ko mismo ang 1 tasa". Hindi ka na babalaan ng Puhunan na tantiya ang sukat nito.</li>
</ol>
<p>Mas mabuti pa: isulat na ang recipe mo sa gramo. Mas mabilis gumawa, mas pareho ang lasa, at mas tama ang gastos.</p>
''',
  'faq':[('Ilang gramo ang 1 tasa ng harina?','Mga 120 g ayon sa King Arthur Baking, pero puwedeng umabot sa mga 142 g depende sa paraan ng paglagay. Timbangin ang sarili mong tasa para sa pinakatamang sukat.'),
   ('Ilang gramo ang 1 tasa ng asukal?','Mga 198 g ang asukal na puti at mga 213 g ang siksik na asukal na pula.'),
   ('Ilang kutsara ang isang tasa?','16 na kutsara. Ang isang kutsara ay 3 kutsarita.'),
   ('Gaano kabigat ang isang itlog?','Mga 50 g ang isang large na itlog kung walang balat.')]},
 'en':{'title':'Cups, spoons and grams: baking measurements and conversions',
  'desc':'How many grams are in a cup of flour, sugar, butter and more? A conversion table from cups, tablespoons and teaspoons to grams, and why weight is more accurate for costing.',
  'lede':'You buy flour by the kilo but your recipe uses cups. To know the cost, you need to know how many grams a cup of each ingredient weighs. It differs for each one.',
  'toc':[('bakit','Why weigh'),('table','Grams per cup'),('pack','Pack sizes and eggs'),('sukatin','Measure your own cup')],
  'cta':'In Puhunan you can enter cups, tablespoons, teaspoons, grams, ml, pieces or "½ can". It converts for you.',
  'body':'''<h2 id="bakit">Why weight is more accurate</h2>
<p>A cup measures <i>volume</i>, not <i>weight</i>. A cup of sugar weighs more than a cup of flour. Even flour varies with how you fill the cup. King Arthur Baking puts a cup of all-purpose flour at 120 g; America's Test Kitchen says 142 g. That is a gap of almost 18%, and your cost and taste can be off by as much.</p>
<p>That is why bakers recommend a digital scale. It is also part of the <b>product and process standardization</b> DTI teaches: the same weights every time, so quality and cost stay the same.</p>

<h2 id="table">How many grams in a cup</h2>
<p>Based on the King Arthur Baking ingredient weight chart. 1 tablespoon is 1/16 cup, and 1 teaspoon is 1/3 tablespoon. These are estimates; your own weighing is more accurate.</p>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Ingredient</th><th>1 cup</th><th>1 tbsp</th><th>1 tsp</th></tr></thead><tbody>
<tr><td>Flour (all-purpose, bread, cake)</td><td>120 g</td><td>7.5 g</td><td>2.5 g</td></tr>
<tr><td>White sugar</td><td>198 g</td><td>12.4 g</td><td>4.1 g</td></tr>
<tr><td>Brown sugar (packed)</td><td>213 g</td><td>13.3 g</td><td>4.4 g</td></tr>
<tr><td>Powdered sugar</td><td>113 g</td><td>7.1 g</td><td>2.4 g</td></tr>
<tr><td>Butter</td><td>227 g</td><td>14.2 g</td><td>4.7 g</td></tr>
<tr><td>Vegetable oil</td><td>198 g</td><td>12.4 g</td><td>4.1 g</td></tr>
<tr><td>Fresh milk</td><td>227 g</td><td>14.2 g</td><td>4.7 g</td></tr>
<tr><td>Condensed milk</td><td>312 g</td><td>19.5 g</td><td>6.5 g</td></tr>
<tr><td>Evaporated milk</td><td>226 g</td><td>14.1 g</td><td>4.7 g</td></tr>
<tr><td>Chocolate chips</td><td>170 g</td><td>10.6 g</td><td>3.5 g</td></tr>
<tr><td>Rolled oats</td><td>89 g</td><td>5.6 g</td><td>1.9 g</td></tr>
<tr><td>Cornstarch</td><td>112 g</td><td>7 g</td><td>2.3 g</td></tr>
<tr><td>Baking powder</td><td>192 g</td><td>12 g</td><td>4 g</td></tr>
<tr><td>Baking soda</td><td>288 g</td><td>18 g</td><td>6 g</td></tr>
<tr><td>Salt</td><td>288 g</td><td>18 g</td><td>6 g</td></tr>
<tr><td>Honey</td><td>336 g</td><td>21 g</td><td>7 g</td></tr>
<tr><td>Desiccated coconut</td><td>85 g</td><td>5.3 g</td><td>1.8 g</td></tr>
<tr><td>Glutinous rice flour</td><td>120 g</td><td>7.5 g</td><td>2.5 g</td></tr>
<tr><td>Rice flour</td><td>142 g</td><td>8.9 g</td><td>3 g</td></tr></tbody></table></div>
{CTA}
<h2 id="pack">Pack sizes, cans and eggs</h2>
<ul>
<li><b>Read the label.</b> Contents are printed in grams or ml. Use that in your costing, not "one can."</li>
<li><b>Grams vs ml.</b> Ml measures volume. If the label says ml (e.g. evaporated milk) but your recipe uses grams, you need the weight of 1 cup to convert.</li>
<li><b>Eggs.</b> 1 tray is 30 pieces and 1 dozen is 12. A large egg is about 50 g without the shell, so "100 g of egg" is about 2 eggs.</li>
<li><b>"½ can"</b> of condensed milk is half of what the label says, e.g. 195 g for a 390 g can.</li>
</ul>

<h2 id="sukatin">How to measure your own cup</h2>
<ol>
<li>Put the cup on the scale and zero it (tare).</li>
<li>Fill the cup the way you normally do, and level it.</li>
<li>Write down the grams. Repeat three times and take the average.</li>
<li>Enter that number as "Weight of 1 cup" for the ingredient in Puhunan and tick "I weighed 1 cup myself". Puhunan then stops warning that its measure is an estimate.</li>
</ol>
<p>Better still: write your recipe in grams. It is faster to make, tastes the same every time, and costs right.</p>
''',
  'faq':[('How many grams is 1 cup of flour?','About 120 g according to King Arthur Baking, but it can reach about 142 g depending on how you fill the cup. Weigh your own cup for the most accurate figure.'),
   ('How many grams is 1 cup of sugar?','About 198 g for white sugar and about 213 g for packed brown sugar.'),
   ('How many tablespoons are in a cup?','16 tablespoons. One tablespoon is 3 teaspoons.'),
   ('How much does an egg weigh?','A large egg weighs about 50 g without the shell.')]}},
# ---------------------------------------------------------------- 4
{'tl_slug':'gastos-sa-lpg-at-kuryente-sa-pagluluto','en_slug':'lpg-and-electricity-cost-per-batch',
 'refs':['lpg_star','doe_lpg','meralco','msu'],
 'tl':{'title':'Magkano ang gas at kuryente sa bawat batch?',
  'desc':'Paano kuwentahin ang gastos sa LPG at kuryente ng bawat batch ng cookies, tinapay o ulam, may halimbawa gamit ang presyo ng LPG at Meralco rate ngayong Disyembre 2026, at mga paraan para makatipid.',
  'lede':'Madalas makalimutan ang gas at kuryente sa costing dahil hindi ito binibili kada batch. Pero ang isang tangke ng LPG ay mga ₱1,300 na, kaya malaki ang bahagi nito sa bawat piraso.',
  'toc':[('lpg','Gastos sa LPG'),('kuryente','Gastos sa kuryente'),('tipid','Paano makatipid')],
  'cta':'Ilagay sa Puhunan ang presyo ng tangke o ang rate ng kuryente at ang minuto sa oven. Isasama ito sa gastos kada piraso.',
  'body':'''<h2 id="lpg">Gastos sa LPG</h2>
<p>Iba-iba ang presyo ng LPG ayon sa brand, lugar at buwan. Noong Oktubre 2026, inanunsiyo ng Regasco na aabot sa mga ₱1,300 ang kanilang 11-kg na tangke. Tingnan ang buwanang price monitoring ng DOE para sa lugar mo, o gamitin lang ang presyong binayaran mo.</p>
<h3>Ang pinakatamang paraan: bilangin ang oras ng tangke</h3>
<ol>
<li>Isulat ang petsa kapag nagkabit ng bagong tangke.</li>
<li>Tuwing magluluto o magbe-bake para sa negosyo, isulat ang minuto (kasama ang preheat).</li>
<li>Kapag naubos, pagsamahin ang oras. Ito ang "ilang oras tumatagal ang tangke."</li>
</ol>
<p>Kung pang-bahay din ang tangke, hatiin ayon sa tantiya, o gumamit ng hiwalay na tangke para sa negosyo.</p>
<div class="ex"><span class="lb">Halimbawa</span><p>₱1,300 na tangke, tumagal ng 20 oras ng pagbe-bake. ₱1,300 ÷ 20 = ₱65 kada oras, o ₱1.08 kada minuto.</p><p>Isang batch: 10 minutong preheat + 4 na salang × 10 minuto = 50 minuto × ₱1.08 = <b>₱54.17</b>. Kung 46 na piraso ang naibenta, ₱1.18 kada piraso.</p></div>

<h2 id="kuryente">Gastos sa kuryente</h2>
<p>kWh = watts × oras ÷ 1,000. Gastos = kWh × rate kada kWh. Ang watts ay nasa label sa likod o ilalim ng oven. Ang rate ay nasa bill mo; ang Meralco ay ₱15.5903 kada kWh para sa karaniwang bahay ngayong Disyembre 2026.</p>
<div class="ex"><span class="lb">Halimbawa</span><p>1,500 W na oven, 50 minuto: 1,500 × (50 ÷ 60) ÷ 1,000 = 1.25 kWh × ₱15.59 = <b>₱19.49</b>.</p></div>
<p>Sa totoo, hindi tuloy-tuloy umiinit ang oven; namamatay-sindi ito para manatili sa temperatura. Kaya ang kuwentang ito sa 100% ay ligtas na pinakamataas. Para sa mas totoong numero, basahin ang metro bago at pagkatapos ng isang batch habang patay ang ibang malalaking appliance.</p>
{CTA}
<h2 id="tipid">Paano makatipid sa gas at kuryente</h2>
<ul>
<li><b>Punuin ang bawat salang.</b> Halos pareho ang gas ng kalahating tray at ng punong tray. Gawing kasya sa oven ang laki ng batch.</li>
<li><b>Magsunod-sunod ng batch.</b> Isang preheat lang para sa ilang batch, sa halip na mag-preheat tuwing gagawa.</li>
<li><b>Huwag buksan nang madalas ang oven.</b> Bawat bukas, lumalabas ang init at humahaba ang luto.</li>
<li><b>Gumamit ng oven thermometer.</b> Kung mas mababa ang tunay na init, humahaba ang luto at dumarami ang hilaw o sunog.</li>
<li><b>Alagaan ang kalan.</b> Dapat asul ang apoy. Ang dilaw o pulang apoy ay senyales ng maruming burner at sayang na gas.</li>
<li><b>Itugma ang laki ng oven sa dami ng gawa.</b> Mas magastos ang malaking oven para sa maliit na batch.</li>
</ul>
''',
  'faq':[('Paano malalaman kung ilang oras tumatagal ang tangke ng LPG?','Isulat ang minuto ng bawat pagluluto o pagbe-bake mula nang ikabit ang tangke hanggang maubos. Pagsamahin para makuha ang kabuuang oras.'),
   ('Paano kuwentahin ang kuryente ng electric oven?','I-multiply ang watts sa oras ng gamit, hatiin sa 1,000 para maging kWh, saka i-multiply sa rate kada kWh sa bill mo.'),
   ('Kasama ba ang preheat sa gastos?','Oo. Gumagamit din ng gas o kuryente ang preheat, kaya isama ito sa minuto ng bawat batch.'),
   ('Magkano ang kuryente ng Meralco ngayon?','Ngayong Disyembre 2026, ₱15.5903 kada kWh para sa karaniwang bahay. Nagbabago ito buwan-buwan, kaya tingnan ang bill mo.')]},
 'en':{'title':'How much gas and electricity does each batch cost?',
  'desc':'How to work out the LPG and electricity cost of each batch of cookies, bread or dishes, with examples using December 2026 LPG prices and the Meralco rate, plus ways to save.',
  'lede':'Gas and electricity are easy to forget in costing because you do not buy them per batch. But an LPG tank now costs about ₱1,300, so it is a real part of every piece.',
  'toc':[('lpg','LPG cost'),('kuryente','Electricity cost'),('tipid','How to save')],
  'cta':'Enter the tank price or electricity rate and the oven minutes in Puhunan. It adds them to the cost per piece.',
  'body':'''<h2 id="lpg">LPG cost</h2>
<p>LPG prices vary by brand, place and month. In October 2026, Regasco announced its 11-kg tank would reach about ₱1,300. Check the DOE's monthly price monitoring for your area, or just use the price you paid.</p>
<h3>The most accurate way: count the tank's hours</h3>
<ol>
<li>Write down the date when you connect a new tank.</li>
<li>Each time you cook or bake for the business, note the minutes (preheat included).</li>
<li>When it runs out, add up the time. That is "how many hours the tank lasts."</li>
</ol>
<p>If the tank is also used for the household, split it by estimate, or use a separate tank for the business.</p>
<div class="ex"><span class="lb">Example</span><p>A ₱1,300 tank that lasted 20 hours of baking. ₱1,300 ÷ 20 = ₱65 an hour, or ₱1.08 a minute.</p><p>One batch: 10 minutes preheat + 4 loads × 10 minutes = 50 minutes × ₱1.08 = <b>₱54.17</b>. With 46 pieces sold, that is ₱1.18 a piece.</p></div>

<h2 id="kuryente">Electricity cost</h2>
<p>kWh = watts × hours ÷ 1,000. Cost = kWh × rate per kWh. The watts are on the label at the back or bottom of the oven. The rate is on your bill; Meralco charges a typical household ₱15.5903 per kWh in December 2026.</p>
<div class="ex"><span class="lb">Example</span><p>A 1,500 W oven for 50 minutes: 1,500 × (50 ÷ 60) ÷ 1,000 = 1.25 kWh × ₱15.59 = <b>₱19.49</b>.</p></div>
<p>In practice an oven does not heat non-stop; it cycles on and off to hold the temperature. So this 100% figure is a safe maximum. For a truer number, read your meter before and after a batch with other large appliances off.</p>
{CTA}
<h2 id="tipid">How to save on gas and electricity</h2>
<ul>
<li><b>Fill every load.</b> A half tray uses almost as much gas as a full one. Size your batch to fit the oven.</li>
<li><b>Bake batches back to back.</b> One preheat for several batches instead of preheating each time.</li>
<li><b>Do not open the oven often.</b> Every opening lets heat out and lengthens the bake.</li>
<li><b>Use an oven thermometer.</b> If the real heat is lower, bakes take longer and you get more raw or burned pieces.</li>
<li><b>Look after your stove.</b> The flame should be blue. A yellow or red flame means a dirty burner and wasted gas.</li>
<li><b>Match the oven size to your output.</b> A big oven costs more for a small batch.</li>
</ul>
''',
  'faq':[('How do I find out how long my LPG tank lasts?','Note the minutes of every cooking or baking session from when you connect the tank until it runs out. Add them up for the total hours.'),
   ('How do I work out the electricity of an electric oven?','Multiply the watts by the hours used, divide by 1,000 to get kWh, then multiply by the rate per kWh on your bill.'),
   ('Is preheating part of the cost?','Yes. Preheating uses gas or electricity too, so include it in each batch\'s minutes.'),
   ('What is the Meralco rate now?','In December 2026, ₱15.5903 per kWh for a typical household. It changes monthly, so check your bill.')]}},
# ---------------------------------------------------------------- 5
{'tl_slug':'paano-tipirin-ang-production-ng-maliit-na-food-business','en_slug':'how-to-lower-production-costs-small-food-business',
 'refs':['dti_quezon','dti_mimaropa','dti_rizal','osu','dti_pakil'],
 'tl':{'title':'Paano tipirin ang production ng maliit na food business',
  'desc':'Praktikal na paraan para bumaba ang gastos kada piraso nang hindi bumababa ang kalidad: standard na recipe, matalinong pamimili, mas kaunting sira, tamang laki ng batch, packaging at tamang halo ng produkto.',
  'lede':'Dalawa lang ang paraan para lumaki ang tubo: magtaas ng presyo o magpababa ng gastos. Ito ang mga paraan para bumaba ang gastos kada piraso nang hindi napapansin ng customer ang pagbabago, maliban sa mas pare-parehong kalidad.',
  'toc':[('standard','Standard na recipe'),('bili','Matalinong pamimili'),('sira','Bawasan ang sira'),('batch','Tamang laki ng batch'),('pack','Packaging'),('halo','Tamang halo ng produkto'),('huwag','Ang hindi dapat tipirin')],
  'cta':'Sa Puhunan, may "Gabay para sa produktong ito" sa bawat produkto: ang pinakamalaking gastos, ang epekto ng pagtaas ng presyo, at kung puno ang oven mo.',
  'body':'''<h2 id="standard">1. Gumamit ng standard na recipe</h2>
<p>Itinuturo ng DTI ang <b>product at process standardization</b> para pare-pareho ang kalidad. Pareho rin ang tipid:</p>
<ul>
<li>Isulat ang recipe sa gramo at timbangin ang bawat sangkap.</li>
<li>Gumamit ng parehong scoop o timbang sa bawat piraso. Kung 2 gramo lang ang sobra sa bawat cookie, 96 gramo na iyon sa 48 piraso, halos 4 na cookie na.</li>
<li>Isulat ang temperatura, oras at proseso para pareho ang resulta kahit iba ang gumagawa.</li>
</ul>

<h2 id="bili">2. Matalinong pamimili</h2>
<ul>
<li><b>Ihambing ang presyo kada gramo</b>, hindi kada pack. Minsan mas mahal kada gramo ang "sale" na maliit na pack.</li>
<li><b>Bumili nang maramihan</b> ang madalas gamitin at hindi agad nasisira, gaya ng harina at asukal, kung may maayos kang lalagyan. Huwag mag-imbak ng higit sa magagamit bago mag-expire.</li>
<li><b>Itala ang presyo tuwing mamimili.</b> Makikita mo agad kung aling sangkap ang tumataas.</li>
<li><b>First in, first out.</b> Gamitin muna ang lumang stock para walang ma-expire.</li>
<li><b>Sumali sa grupo ng mga nagbe-bake</b> para sabay-sabay bumili nang wholesale.</li>
</ul>

<h2 id="sira">3. Bawasan ang sira at tira</h2>
<ul>
<li>Ang bawat sira ay pasanin ng natitirang piraso. 5 sira sa 50 ay mga 11% na dagdag na gastos sa bawat maibebenta.</li>
<li>Gumamit ng oven thermometer. Maraming oven ang mas mainit o mas malamig kaysa sa nakasulat sa dial.</li>
<li>Palamigin nang maayos bago i-pack para hindi lumambot o magpawis.</li>
<li>Ibenta ang sira na puwede pang kainin bilang "broken cookies" o pang-tikim sa bagong customer, sa mas mababang presyo.</li>
<li>Itala ang tikim at libreng bigay. Kasama ito sa gastos.</li>
</ul>
{CTA}
<h2 id="batch">4. Tamang laki ng batch</h2>
<ul>
<li><b>Itugma ang batch sa kasya sa oven.</b> Kung 12 ang kasya kada tray at 40 ang batch mo, 4 na salang pa rin (kasya ang 48). Gawing 48 ang batch para pareho ang gas pero 8 ang dagdag na piraso.</li>
<li><b>Gumawa nang sunod-sunod.</b> Isang araw ng production, isang preheat, isang beses maglinis.</li>
<li><b>Maghanda nang maramihan.</b> Puwedeng gumawa ng dough nang marami at i-freeze, saka i-bake kapag may order.</li>
</ul>

<h2 id="pack">5. Packaging</h2>
<ul>
<li>Bumili nang maramihan ang pouch, kahon at sticker. Malaki ang agwat ng presyo kada piraso.</li>
<li>Gumamit ng isang label sa halip na marami. Sa isang pag-aaral ng Oklahoma State University, ang pagbawas ng kulay sa label ay nagpababa ng gastos nito mula 5 sa 4 na sentimo bawat isa.</li>
<li>Mag-alok ng mas malaking pack (6 o 12). Mas mura ang packaging kada piraso at mas malaki ang benta kada order.</li>
</ul>

<h2 id="halo">6. Tamang halo ng produkto</h2>
<ul>
<li>Kuwentahin ang tubo kada batch at kada oras ng oven ng bawat produkto. Unahin ang pinakamalaki ang tubo at pinakamabenta.</li>
<li>Gamitin ang parehong base na dough para sa ilang variant para mas kaunti ang sangkap na iniimbak.</li>
<li>Itinuturo sa Negosyo Center ang <b>price mixing</b>: puwedeng maliit ang tubo sa isang pang-akit na produkto basta malaki sa iba.</li>
</ul>

<h2 id="huwag">7. Ang hindi dapat tipirin</h2>
<div class="warn"><p>Huwag palitan ang sangkap na napapansin ng customer (hal. butter sa murang margarine, tunay na chocolate sa compound) nang hindi muna sinusubukan at sinasabi. Mas mahal ang mawalan ng suki kaysa sa matitipid. Huwag ding tipirin ang kalinisan at food safety.</p></div>
''',
  'faq':[('Paano bababa ang gastos kada piraso nang hindi binabago ang lasa?','Timbangin ang sangkap at gumamit ng parehong scoop, bawasan ang sira, punuin ang bawat salang sa oven, at bumili ng sangkap at packaging nang maramihan kung hindi masisira.'),
   ('Sulit ba ang pagbili nang maramihan?','Kung mas mura kada gramo, may maayos na lalagyan, at magagamit mo bago mag-expire. Kung hindi, sayang ang pera na nakatengga.'),
   ('Paano ko malalaman kung aling sangkap ang pinakamalaki ang gastos?','Gawin ang costing ng isang batch at tingnan ang bahagi ng bawat sangkap. Sa Puhunan, ipinapakita ang pinakamalaking gastos sa bawat produkto.'),
   ('Dapat bang palitan ng mas murang sangkap?','Subukan muna sa maliit na batch at patikman. Kung napapansin ng customer, mas malaki ang mawawala kaysa sa matitipid.')]},
 'en':{'title':'How to lower production costs in a small food business',
  'desc':'Practical ways to lower the cost per piece without lowering quality: a standard recipe, smart buying, fewer rejects, the right batch size, packaging and the right product mix.',
  'lede':'There are only two ways to grow profit: raise prices or lower costs. These are ways to lower the cost per piece without customers noticing any change, except more consistent quality.',
  'toc':[('standard','Standard recipe'),('bili','Smart buying'),('sira','Fewer rejects'),('batch','Right batch size'),('pack','Packaging'),('halo','Product mix'),('huwag','What not to cut')],
  'cta':'In Puhunan, every product has a "Guide for this product": the biggest cost, the effect of price rises, and whether your oven is full.',
  'body':'''<h2 id="standard">1. Use a standard recipe</h2>
<p>DTI teaches <b>product and process standardization</b> for consistent quality. It saves money too:</p>
<ul>
<li>Write the recipe in grams and weigh every ingredient.</li>
<li>Use the same scoop or weight for every piece. Just 2 grams extra per cookie is 96 grams over 48 pieces, almost 4 cookies.</li>
<li>Write down temperature, time and process so results match whoever makes it.</li>
</ul>

<h2 id="bili">2. Smart buying</h2>
<ul>
<li><b>Compare price per gram</b>, not per pack. A small pack "on sale" is sometimes dearer per gram.</li>
<li><b>Buy in bulk</b> what you use often and that keeps, like flour and sugar, if you have proper storage. Do not stock more than you can use before it expires.</li>
<li><b>Record prices each time you shop.</b> You will see right away which ingredient is rising.</li>
<li><b>First in, first out.</b> Use old stock first so nothing expires.</li>
<li><b>Join a group of bakers</b> to buy wholesale together.</li>
</ul>

<h2 id="sira">3. Fewer rejects and leftovers</h2>
<ul>
<li>The good pieces carry the cost of every reject. 5 rejects in 50 adds about 11% to the cost of each piece you sell.</li>
<li>Use an oven thermometer. Many ovens run hotter or cooler than the dial says.</li>
<li>Cool properly before packing so items do not soften or sweat.</li>
<li>Sell edible rejects as "broken cookies" or as samples for new customers, at a lower price.</li>
<li>Record tastes and freebies. They are part of the cost.</li>
</ul>
{CTA}
<h2 id="batch">4. The right batch size</h2>
<ul>
<li><b>Match the batch to what fits the oven.</b> If 12 fit per tray and your batch is 40, it is still 4 loads (room for 48). Make the batch 48: the same gas for 8 more pieces.</li>
<li><b>Produce in runs.</b> One production day, one preheat, one clean-up.</li>
<li><b>Prep in bulk.</b> You can make dough in quantity and freeze it, then bake when orders come.</li>
</ul>

<h2 id="pack">5. Packaging</h2>
<ul>
<li>Buy pouches, boxes and stickers in bulk. The price per piece drops a lot.</li>
<li>Use one label instead of several. In an Oklahoma State University example, using fewer label colors cut the label cost from 5 to 4 cents each.</li>
<li>Offer a bigger pack (6 or 12). Packaging costs less per piece and each order is larger.</li>
</ul>

<h2 id="halo">6. The right product mix</h2>
<ul>
<li>Work out profit per batch and per oven hour for each product. Focus on the most profitable and best-selling.</li>
<li>Use the same base dough for several variants so you store fewer ingredients.</li>
<li>Negosyo Centers teach <b>price mixing</b>: one item can have a small margin to draw buyers as long as others make up for it.</li>
</ul>

<h2 id="huwag">7. What not to cut</h2>
<div class="warn"><p>Do not swap an ingredient customers notice (e.g. butter for cheap margarine, real chocolate for compound) without testing and telling them first. Losing regular customers costs more than you save. Never cut corners on cleanliness and food safety.</p></div>
''',
  'faq':[('How can I lower the cost per piece without changing the taste?','Weigh ingredients and use the same scoop, reduce rejects, fill every oven load, and buy ingredients and packaging in bulk if they keep.'),
   ('Is buying in bulk worth it?','If it is cheaper per gram, you have proper storage, and you will use it before it expires. Otherwise it is money sitting idle.'),
   ('How do I find my most expensive ingredient?','Cost one batch and look at each ingredient\'s share. Puhunan shows the biggest cost for each product.'),
   ('Should I switch to cheaper ingredients?','Test with a small batch and have people taste it first. If customers notice, you lose more than you save.')]}},
# ---------------------------------------------------------------- 6
{'tl_slug':'break-even-ng-food-business','en_slug':'break-even-for-small-food-business',
 'refs':['dti_cavinti','dti_pakil','msu','alberta'],
 'tl':{'title':'Break-even: ilang piraso ang kailangang maibenta?',
  'desc':'Paano kuwentahin ang break-even ng maliit na food business: fixed at variable cost, contribution margin, ilang pack ang kailangang maibenta kada buwan, at ilan para sa target na tubo. May halimbawa.',
  'lede':'Kahit tama ang presyo mo, malulugi ka pa rin kung kulang ang benta para mabayaran ang renta, internet at gamit. Ang break-even ang nagsasabi kung ilan ang kailangan.',
  'toc':[('gastos','Fixed at variable'),('formula','Formula'),('halimbawa','Halimbawa'),('target','Para sa target na tubo'),('gagawin','Kung mataas ang break-even')],
  'cta':'Sa tab na Break-even ng Puhunan, makikita kung ilan ang kailangang maibenta kada buwan at kada araw, ilan para sa target na tubo, at kailan mababawi ang puhunan sa simula.',
  'body':'''<h2 id="gastos">Fixed at variable na gastos</h2>
<p>Itinuturo sa mga seminar ng Negosyo Center ang pagkakaiba:</p>
<ul>
<li><b>Variable cost</b>: sumasabay sa dami ng gawa. Sangkap, packaging, gas ng bawat batch, at bayad kada oras ng paggawa.</li>
<li><b>Fixed cost</b>: pareho kahit kaunti o marami ang gawa. Renta, internet, permit, at ang pagkasira ng oven at mixer.</li>
<li><b>Mixed cost</b>: may bahaging fixed at bahaging variable, gaya ng kuryente na may minimum.</li>
</ul>

<h2 id="formula">Ang formula</h2>
<div class="ex"><span class="lb">Break-even</span><p>Contribution margin kada pack = presyo − variable cost kada pack</p><p>Break-even = fixed cost kada buwan ÷ contribution margin kada pack</p></div>
<p>Ang bawat pack na lampas sa break-even ay nagdadagdag ng buong contribution margin bilang tubo.</p>

<h2 id="halimbawa">Halimbawa</h2>
<ul>
<li>Presyo: ₱99 kada pack ng 4 cookies</li>
<li>Variable cost: ₱56.49 kada pack (sangkap, packaging, gas at labor)</li>
<li>Contribution margin: ₱99 − ₱56.49 = ₱42.51</li>
<li>Fixed cost: ₱2,500 kada buwan (bahagi ng renta, internet, permit, oven)</li>
<li>Break-even: ₱2,500 ÷ ₱42.51 = 58.8, kaya <b>59 pack kada buwan</b>, o mga 2 pack bawat araw</li>
</ul>
{CTA}
<h2 id="target">Para sa target na tubo</h2>
<div class="ex"><span class="lb">Ilang pack para sa target</span><p>(Fixed cost + target na tubo) ÷ contribution margin</p><p>Para sa ₱10,000 na tubo kada buwan: (₱2,500 + ₱10,000) ÷ ₱42.51 = 294.05, kaya <b>295 pack</b>.</p></div>
<p>Dahil kasama na ang bayad sa oras mo sa variable cost, ang ₱10,000 ay tubo ng negosyo bukod sa sahod mo.</p>
<h3>Kailan mababawi ang puhunan sa simula</h3>
<p>Kung ₱6,000 ang ginastos mo sa oven at gamit, at 150 pack ang benta mo kada buwan: tubo = 150 × ₱42.51 − ₱2,500 = ₱3,876.50 kada buwan. Mababawi ang ₱6,000 sa ₱6,000 ÷ ₱3,876.50 = <b>mga 1.6 na buwan</b>.</p>
<h3>Kung marami kang produkto</h3>
<p>Iba-iba ang natitira sa bawat benta ng bawat produkto, kaya ang break-even ay nakadepende sa halo ng benta mo. Ilista kung ilan ang balak mong ibenta sa bawat isa. Ang break-even ay ang parehong halo, pinaliit hanggang sa sapat lang ang kabuuang natitira para sa buwanang gastos. Ginagawa ito ng tab na Break-even sa Puhunan.</p>

<h2 id="gagawin">Kung masyadong mataas ang break-even</h2>
<ul>
<li><b>Itaas ang presyo</b> kung kaya ng merkado. Mabilis bumaba ang break-even: sa ₱109, ₱52.51 ang contribution margin at 48 pack na lang ang break-even.</li>
<li><b>Bawasan ang variable cost</b>: tingnan ang gabay sa pagtitipid sa production.</li>
<li><b>Bawasan ang fixed cost</b>: iwasan muna ang malaking renta o mamahaling gamit hanggang hindi pa sigurado ang benta.</li>
<li><b>Dagdagan ang benta</b>: reseller, bagong produkto gamit ang parehong gamit, o pang-regalong pack tuwing okasyon.</li>
</ul>
''',
  'faq':[('Ano ang break-even point?','Ang bilang ng piraso o pack na kailangang maibenta para mabayaran ang lahat ng gastos, wala pang tubo at wala ring lugi.'),
   ('Ano ang contribution margin?','Ang presyo bawas ang variable cost ng isang piraso o pack. Ito ang natitira para ipambayad sa fixed cost at maging tubo.'),
   ('Kasama ba ang sahod ko sa break-even?','Kung isinama mo ang bayad sa oras mo bilang labor sa variable cost, oo, bayad na ito bago pa ang tubo.'),
   ('Paano kung marami akong produkto?','Hatiin ang fixed cost sa mga produkto ayon sa dami ng batch, gaya ng ginagawa ng Puhunan, saka kuwentahin ang break-even ng bawat isa.')]},
 'en':{'title':'Break-even: how many pieces do you need to sell?',
  'desc':'How to work out break-even for a small food business: fixed and variable costs, contribution margin, how many packs to sell each month, and how many for a profit target. With an example.',
  'lede':'Even with the right price, you still lose money if sales are too few to pay the rent, internet and equipment. Break-even tells you how many you need.',
  'toc':[('gastos','Fixed and variable'),('formula','Formula'),('halimbawa','Example'),('target','For a profit target'),('gagawin','If break-even is high')],
  'cta':'In Puhunan\'s Break-even tab, see how many you must sell each month and each day, how many for a target profit, and when your start-up capital comes back.',
  'body':'''<h2 id="gastos">Fixed and variable costs</h2>
<p>Negosyo Center seminars teach the difference:</p>
<ul>
<li><b>Variable cost</b>: rises with output. Ingredients, packaging, each batch's gas, and hourly labor.</li>
<li><b>Fixed cost</b>: the same whether you make a little or a lot. Rent, internet, permits, and wear on the oven and mixer.</li>
<li><b>Mixed cost</b>: part fixed and part variable, like electricity with a minimum charge.</li>
</ul>

<h2 id="formula">The formula</h2>
<div class="ex"><span class="lb">Break-even</span><p>Contribution margin per pack = price − variable cost per pack</p><p>Break-even = fixed cost per month ÷ contribution margin per pack</p></div>
<p>Every pack sold past break-even adds its whole contribution margin as profit.</p>

<h2 id="halimbawa">Example</h2>
<ul>
<li>Price: ₱99 per pack of 4 cookies</li>
<li>Variable cost: ₱56.49 per pack (ingredients, packaging, gas and labor)</li>
<li>Contribution margin: ₱99 − ₱56.49 = ₱42.51</li>
<li>Fixed cost: ₱2,500 a month (share of rent, internet, permits, oven)</li>
<li>Break-even: ₱2,500 ÷ ₱42.51 = 58.8, so <b>59 packs a month</b>, or about 2 packs a day</li>
</ul>
{CTA}
<h2 id="target">For a profit target</h2>
<div class="ex"><span class="lb">Packs needed for a target</span><p>(Fixed cost + target profit) ÷ contribution margin</p><p>For ₱10,000 profit a month: (₱2,500 + ₱10,000) ÷ ₱42.51 = 294.05, so <b>295 packs</b>.</p></div>
<p>Because pay for your time is already in the variable cost, the ₱10,000 is business profit on top of your wage.</p>
<h3>When your start-up capital comes back</h3>
<p>If you spent ₱6,000 on an oven and tools, and you sell 150 packs a month: profit = 150 × ₱42.51 − ₱2,500 = ₱3,876.50 a month. The ₱6,000 comes back in ₱6,000 ÷ ₱3,876.50 = <b>about 1.6 months</b>.</p>
<h3>If you sell several products</h3>
<p>Each product leaves a different amount per sale, so break-even depends on your sales mix. List how many of each you plan to sell. Break-even is that same mix, scaled down until the total left from sales just covers monthly costs. Puhunan's Break-even tab does this for you.</p>

<h2 id="gagawin">If break-even is too high</h2>
<ul>
<li><b>Raise the price</b> if the market allows. Break-even falls fast: at ₱109 the contribution margin is ₱52.51 and break-even is 48 packs.</li>
<li><b>Cut variable costs</b>: see the guide to lowering production costs.</li>
<li><b>Cut fixed costs</b>: hold off on big rent or expensive equipment until sales are steady.</li>
<li><b>Sell more</b>: resellers, new products using the same equipment, or gift packs for occasions.</li>
</ul>
''',
  'faq':[('What is the break-even point?','The number of pieces or packs you must sell to pay all costs, with no profit and no loss.'),
   ('What is contribution margin?','The price minus the variable cost of one piece or pack. It is what is left to pay fixed costs and become profit.'),
   ('Is my wage part of break-even?','If you counted pay for your time as labor in the variable cost, yes: it is paid before profit.'),
   ('What if I have many products?','Share the fixed cost across products by number of batches, as Puhunan does, then work out break-even for each.')]}},
# ---------------------------------------------------------------- 7
{'tl_slug':'paano-gamitin-ang-puhunan','en_slug':'how-to-use-puhunan',
 'refs':['dti_cavite','ka','meralco','wage_dole'],
 'tl':{'title':'Paano gamitin ang Puhunan: costing app para sa food business',
  'desc':'Step-by-step na gabay sa Puhunan, ang libreng costing app ng Dunong Asenso: ilagay ang sangkap at buwanang gastos, gumawa ng produkto, tingnan ang gastos kada piraso at presyo, at i-export sa Tinda.',
  'lede':'Ang Puhunan ay libreng app para malaman ang tunay na gastos ng bawat piraso o pack na ginagawa mo, at ang tamang presyo. Gumagana sa phone, walang sign-up, at nasa phone mo lang ang records.',
  'toc':[('sangkap','1. Sangkap at packaging'),('buwanan','2. Buwanang gastos at rate'),('produkto','3. Produkto'),('resulta','4. Basahin ang resulta'),('data','5. Backup at Tinda')],
  'cta':'Subukan ang Puhunan gamit ang halimbawang chocolate chip cookies, saka palitan ng sarili mong recipe at presyo.',
  'body':'''<h2 id="sangkap">1. Ilagay ang sangkap at packaging</h2>
<ul>
<li>Sa tab na <b>Sangkap at packaging</b>, pindutin ang <b>+ Sangkap</b>.</li>
<li>Pumili sa listahan ng karaniwang sangkap (hal. harina, condensada, itlog) para mapunan ang karaniwang laki ng pack at ang timbang ng 1 tasa. Palitan kung iba ang sa iyo.</li>
<li>Ilagay ang laman ng pack na binili mo (hal. 390 g, 1 tray) at ang presyo.</li>
<li>Para sa packaging (pouch, kahon, sticker), pindutin ang <b>+ Packaging</b> at ilagay kung ilang piraso sa isang bili.</li>
<li>Kapag nagbago ang presyo, dito lang palitan. Naitatala ang dating presyo at nagbabago ang lahat ng produkto.</li>
<li>Kung tinimbang mo mismo ang 1 tasa ng sangkap, ilagay ito at i-check ang "Tinimbang ko mismo ang 1 tasa".</li>
</ul>

<h2 id="buwanan">2. Ilagay ang buwanang gastos at mga rate</h2>
<ul>
<li>Sa tab na <b>Buwanang gastos</b>, ilagay ang renta o bahagi nito, internet at load, permit (kada taon), at mga gamit gaya ng oven (presyo at ilang buwan magagamit).</li>
<li>Sa <b>Mga rate</b>, ilagay ang presyo ng tangke ng LPG at ilang oras ito tumatagal, ang rate ng kuryente (₱15.59 ang Meralco ngayong Disyembre 2026), at ang bayad sa paggawa kada oras.</li>
<li>Kung may buwis o fee na bawas sa bawat benta, ilagay ang porsiyento.</li>
<li>Piliin kung paano hahatiin ang buwanang gastos: pantay kada batch, ayon sa minuto sa oven o kalan, o ayon sa oras ng paggawa. Makikita ang bahagi ng bawat produkto.</li>
</ul>
{CTA}
<h2 id="produkto">3. Gumawa ng produkto</h2>
<ol>
<li>Pangalan, ilang piraso ang nagagawa sa isang batch, ilan ang sira, ilang piraso kada pack, at ilang batch kada buwan.</li>
<li>Ang mga sangkap ng isang batch. Puwedeng gramo, tasa, kutsara, kutsarita, ml, piraso o "buong pack o lata" (hal. ½ lata). Puwede ring isulat ang "1 1/2" o "¾".</li>
<li>Packaging kada piraso, kada pack o kada batch.</li>
<li>Gas o kuryente: minuto ng preheat, minuto kada salang, at ilang piraso ang kasya kada salang.</li>
<li>Oras ng paggawa.</li>
<li>Paraan ng pagpresyo: patong (markup) o tubo (margin), at ang porsiyento.</li>
</ol>
<p><b>Sub-recipe:</b> kung may dough, frosting, palaman o sauce na ginagamit sa ilang produkto, gawin itong produkto na ang Uri ay "Sub-recipe" at ilagay kung gaano karami ang nagagawa ng isang batch (hal. 800 g). Lalabas ito sa listahan ng sangkap ng ibang produkto, at isasama ang mga sangkap nito sa listahan ng bibilhin.</p>

<h2 id="resulta">4. Basahin ang resulta</h2>
<ul>
<li><b>Gastos kada pack at kada piraso</b>, at kung saan napupunta ang pera (sangkap, packaging, gas, labor, overhead).</li>
<li><b>Mungkahing presyo</b> at tubo, tubo kada batch at kada buwan, at break-even.</li>
<li><b>Presyo para sa reseller at delivery app.</b></li>
<li><b>Suriin</b>: babala kapag mukhang mali ang isang numero (hal. 1 g sa halip na 1 kg, sobrang dami, o napakalaking patong), at kapag tasa o kutsara ang sukat ng sangkap na hindi mo pa tinimbang, pati kung gaano kalaki ang puwedeng mali sa gastos.</li>
<li><b>Gabay para sa produktong ito</b>: pinakamalaking gastos, epekto ng 10% na pagtaas ng presyo, mataas na sira, hindi punong oven, at kung tumaas ang gastos mula nang itakda mo ang presyo.</li>
<li><b>Break-even</b> (sariling tab): ilan ang kailangang maibenta kada buwan at kada araw para sa buong negosyo, ilan para sa target na tubo, at kailan mababawi ang puhunan sa simula. May mabilisang kuwenta rin na hindi kailangan ng ibang nakalagay.</li>
<li><b>Listahan ng bibilhin</b> para sa ilang batch, at <b>costing sheet</b> na puwedeng i-print, gaya ng format na itinuturo sa mga seminar ng DTI.</li>
</ul>

<h2 id="data">5. Backup at Tinda</h2>
<ul>
<li>Nasa phone mo lang ang records. Pindutin ang <b>Backup</b> paminsan-minsan at itago ang file sa Google Drive o Messenger. Sa phone, puwede itong ipadala nang diretso. Gamitin ang <b>Ibalik ang backup</b> sa bagong phone.</li>
<li>Kapag 7 araw nang walang backup at may mga binago ka, magpapaalala ang Puhunan.</li>
<li>I-install ito sa home screen. Sa iPhone, puwedeng burahin ng Safari ang records ng website kung mga 7 araw na hindi nabubuksan, maliban kung naka-add sa Home Screen.</li>
<li><b>Live na link sa Tinda:</b> kung gamit mo rin ang <a href="/tinda/">Tinda</a>, ang libreng POS ng Dunong Asenso, sa parehong phone at browser, buksan sa Tinda ang <b>Iba pa › Ikabit sa Puhunan</b> at piliin ang item na katapat ng bawat produkto. Pagkatapos, kusang susunod sa Tinda ang bagong puhunan at presyo tuwing may binago ka sa Puhunan, gaya ng presyo ng sangkap. Para manatili ang sarili mong presyo sa isang item, i-off ang <b>Kunin ang presyo mula sa Puhunan</b> sa item na iyon.</li>
<li>Ang <b>I-export para sa Tinda</b> ay gumagawa ng CSV na may presyo at puhunan ng bawat produkto, para sa Tinda na nasa ibang phone o browser. I-import ito sa Tinda › Iba pa › Mag-import.</li>
</ul>
''',
  'faq':[('Libre ba ang Puhunan?','Oo, libre at walang sign-up.'),
   ('Saan naka-save ang mga inilagay ko?','Sa browser lang ng phone o computer mo. Walang ipinapadala. Gumawa ng backup para hindi mawala.'),
   ('Gumagana ba ito offline?','Oo, pagkatapos mabuksan nang isang beses habang may internet. Puwede rin itong i-add sa home screen.'),
   ('Puwede ba ito sa kakanin, ulam o inumin?','Oo. Gumagana ito sa anumang produktong may recipe at batch: kakanin, ulam, tinapay, cake, inumin at iba pa.')]},
 'en':{'title':'How to use Puhunan: a costing app for food businesses',
  'desc':'A step-by-step guide to Puhunan, the free costing app from Dunong Asenso: enter ingredients and monthly costs, build a product, see the cost per piece and price, and export to Tinda.',
  'lede':'Puhunan is a free app to find the true cost of every piece or pack you make, and the right price. It works on your phone, needs no sign-up, and records stay on your phone.',
  'toc':[('sangkap','1. Ingredients and packaging'),('buwanan','2. Monthly costs and rates'),('produkto','3. Products'),('resulta','4. Reading the results'),('data','5. Backup and Tinda')],
  'cta':'Try Puhunan with the example chocolate chip cookies, then replace them with your own recipe and prices.',
  'body':'''<h2 id="sangkap">1. Enter ingredients and packaging</h2>
<ul>
<li>In the <b>Ingredients and packaging</b> tab, tap <b>+ Ingredient</b>.</li>
<li>Pick from the list of common ingredients (e.g. flour, condensed milk, eggs) to fill in the usual pack size and the weight of 1 cup. Change them if yours differ.</li>
<li>Enter the size of the pack you bought (e.g. 390 g, 1 tray) and the price.</li>
<li>For packaging (pouches, boxes, stickers), tap <b>+ Packaging</b> and enter how many pieces come in one purchase.</li>
<li>When a price changes, update it here. The old price is recorded and every product updates.</li>
<li>If you weighed 1 cup of an ingredient yourself, enter it and tick "I weighed 1 cup myself".</li>
</ul>

<h2 id="buwanan">2. Enter monthly costs and rates</h2>
<ul>
<li>In the <b>Monthly costs</b> tab, enter rent or a share of it, internet and load, permits (yearly), and equipment like the oven (price and months of use).</li>
<li>Under <b>Rates</b>, enter the LPG tank price and how many hours it lasts, your electricity rate (Meralco is ₱15.59 in December 2026), and labor pay per hour.</li>
<li>If a tax or fee is taken from every sale, enter the percentage.</li>
<li>Choose how monthly costs are shared: equally per batch, by oven or stove minutes, or by labor hours. Each product's share is shown.</li>
</ul>
{CTA}
<h2 id="produkto">3. Build a product</h2>
<ol>
<li>Name, pieces made per batch, rejects, pieces per pack, and batches a month.</li>
<li>The ingredients for one batch. Use grams, cups, tablespoons, teaspoons, ml, pieces or "whole pack or can" (e.g. ½ can). You can type "1 1/2" or "¾".</li>
<li>Packaging per piece, per pack or per batch.</li>
<li>Gas or electricity: preheat minutes, minutes per load, and pieces that fit per load.</li>
<li>Labor hours.</li>
<li>Pricing method: markup or margin, and the percentage.</li>
</ol>
<p><b>Sub-recipes:</b> if a dough, frosting, filling or sauce goes into several products, make it a product with Type "Sub-recipe" and enter how much one batch makes (e.g. 800 g). It appears in other products' ingredient lists, and its ingredients are added to the shopping list.</p>

<h2 id="resulta">4. Reading the results</h2>
<ul>
<li><b>Cost per pack and per piece</b>, and where the money goes (ingredients, packaging, gas, labor, overhead).</li>
<li><b>Suggested price</b> and profit, profit per batch and per month, and break-even.</li>
<li><b>Reseller and delivery-app prices.</b></li>
<li><b>Check this</b>: warnings when a number looks wrong (e.g. 1 g instead of 1 kg, a huge amount, or a very large markup), and when an ingredient you have not weighed is measured in cups or spoons, with how far off its cost could be.</li>
<li><b>Guide for this product</b>: the biggest cost, the effect of a 10% price rise, high rejects, an oven that is not full, and whether your cost rose since you set the price.</li>
<li><b>Break-even</b> (its own tab): how many you must sell each month and each day for the whole business, how many for a target profit, and when your start-up capital comes back. There is also a quick calculator that needs nothing else entered.</li>
<li>A <b>shopping list</b> for several batches, and a printable <b>costing sheet</b> in the format taught in DTI seminars.</li>
</ul>

<h2 id="data">5. Backup and Tinda</h2>
<ul>
<li>Records stay on your phone. Tap <b>Backup</b> now and then and keep the file in Google Drive or Messenger. On a phone you can send it straight there. Use <b>Restore a backup</b> on a new phone.</li>
<li>After 7 days without a backup, if you have made changes, Puhunan reminds you.</li>
<li>Install it on your home screen. On iPhone, Safari may clear a website's records after about 7 days without opening it, unless it is added to the Home Screen.</li>
<li><b>Live link to Tinda:</b> if you also use <a href="/tinda/">Tinda</a>, the free POS from Dunong Asenso, on the same phone and browser, open <b>More › Link with Puhunan</b> in Tinda and pick the item that matches each product. After that, Tinda follows every new cost and price by itself whenever you change something in Puhunan, such as an ingredient price. To keep your own price on an item, turn off <b>Take the price from Puhunan</b> on that item.</li>
<li><b>Export for Tinda</b> makes a CSV with the price and cost of each product, for Tinda on another phone or browser. Import it in Tinda › More › Import.</li>
</ul>
''',
  'faq':[('Is Puhunan free?','Yes, free and with no sign-up.'),
   ('Where is my data saved?','Only in your phone or computer\'s browser. Nothing is sent. Make a backup so you do not lose it.'),
   ('Does it work offline?','Yes, after it has been opened once with internet. You can also add it to your home screen.'),
   ('Does it work for kakanin, dishes or drinks?','Yes. It works for any product with a recipe and batches: kakanin, dishes, bread, cakes, drinks and more.')]}},
]
