# Templates and checklists (gob_gen.py). {LETTER:key} and {BP:form}/{BP:example} are filled in by gob_gen.py.
GUIDES+=[
# ---------------------------------------------------------------- letter templates
{'grp':'tpl','tl_slug':'template-ng-sulat-para-sa-loan','en_slug':'loan-request-letter-templates','ic':'✉️',
 'cta_href':('/guides/simpleng-business-plan-para-sa-loan/','/guides/en/simple-business-plan-template-for-loans/'),'cta_btn':('Business plan template','Business plan template'),
 'refs':['mb_pque24','mb_pbqc','dost_ncr','munti_mefd'],
 'tl':{'title':'Template ng sulat para sa loan: sulat sa mayor, barangay certification, authorization at DOST',
  'desc':'Libreng template na puwedeng kopyahin, i-print o i-download sa Word: sulat sa mayor para sa livelihood loan, request para sa barangay certification, authorization letter, at letter of intent para sa DOST SETUP.',
  'lede':'Kapag humingi ng loan o ayuda sa city hall, barangay o DOST, kadalasang hinihingan ka ng sulat. Narito ang apat na handang template. Palitan lang ang nasa [bracket], at i-print o i-download sa Word.',
  'toc':[('paano','Paano gamitin'),('mayor','Sulat sa mayor'),('barangay','Barangay certification'),('auth','Authorization letter'),('dost','Letter of intent sa DOST')],
  'cta':'Kasama ng sulat, kadalasang hinihingi ang simpleng business plan. Gamitin ang libreng template namin.',
  'body':'''<h2 id="paano">Paano gamitin</h2>
<ol>
<li>Palitan ang lahat ng nasa <b>[bracket]</b>. Burahin ang hindi bagay sa iyo.</li>
<li>Itanong muna sa opisina kung kanino ipapangalan ang sulat at kung may sarili silang form. Kung may form sila, iyon ang gamitin.</li>
<li>I-print sa malinis na papel (A4 o short bond), pirmahan, at magdala ng <b>dalawang kopya</b>: isa para sa opisina at isa para sa iyo, na pipirmahan o tatatakan nila bilang "received."</li>
<li>Para mag-print mula sa page na ito, gamitin ang Print sa browser (Ctrl+P sa computer, o Share → Print sa phone), o i-download ang Word file.</li>
</ol>
<div class="warn"><p>Hindi kailangan ng sulat sa SSS, GSIS at Pag-IBIG loan: online ang mga ito sa My.SSS, GSIS Touch at Virtual Pag-IBIG, at ikaw mismo ang dapat mag-apply.</p></div>
<h2 id="mayor">1. Sulat sa mayor para sa livelihood loan</h2>
<p>Para sa loan o capital assistance ng city hall o munisipyo. Ipadaan sa opisinang humahawak (CDO, livelihood office o PESO).</p>
{LETTER:mayor}
{CTA}
<h2 id="barangay">2. Request para sa barangay certification</h2>
<p>Katibayan na residente ka, at kung meron, na may negosyo ka. Hinihingi ito sa maraming programa ng LGU at sa ilang loan.</p>
{LETTER:barangay}
<h2 id="auth">3. Authorization letter</h2>
<p>Kung may ibang magsusumite o kukuha ng dokumento para sa iyo. Hindi ito puwedeng gamitin para pumirma ng loan sa ngalan mo, at may ilang bangko na may sariling Special Power of Attorney (SPA) form.</p>
{LETTER:auth}
<h2 id="dost">4. Letter of intent para sa DOST SETUP</h2>
<p>Hinihingi ng DOST ang sulat na nagpapahayag ng interes at pangakong ibabalik ang tulong. Ipadala ito kasama ng project proposal sa DOST Provincial Science and Technology Office.</p>
{LETTER:dost}
''',
  'faq':[('Kailangan ba ng sulat para sa livelihood loan ng city hall?','Depende sa LGU. Ang ilan ay may sariling form o online application. Itanong muna sa opisina; kung sulat ang hinihingi, gamitin ang template na ito.'),
   ('Kanino ipapangalan ang sulat?','Kadalasan sa mayor, sa pamamagitan ng pinuno ng opisinang humahawak sa programa, gaya ng Cooperative Development Office o livelihood office.'),
   ('Puwede bang gamitin ang authorization letter para sa SSS o Pag-IBIG loan?','Hindi para sa mismong loan. Online at personal ang aplikasyon sa SSS, GSIS at Pag-IBIG. May sariling patakaran at form ang bawat ahensya para sa representante.'),
   ('Libre ba ang template?','Oo. Libre itong kopyahin, i-print at i-download sa Word.')]},
 'en':{'title':'Loan letter templates: letter to the mayor, barangay certification, authorization and DOST',
  'desc':'Free templates to copy, print or download in Word: a letter to the mayor for a livelihood loan, a barangay certification request, an authorization letter, and a letter of intent for DOST SETUP.',
  'lede':'When you ask a city hall, barangay or DOST for a loan or grant, you are often asked for a letter. Here are four ready templates. Replace what is in [brackets], then print or download in Word.',
  'toc':[('paano','How to use'),('mayor','Letter to the mayor'),('barangay','Barangay certification'),('auth','Authorization letter'),('dost','DOST letter of intent')],
  'cta':'Along with the letter, a simple business plan is often required. Use our free template.',
  'body':'''<h2 id="paano">How to use</h2>
<ol>
<li>Replace everything in <b>[brackets]</b>. Delete what does not apply to you.</li>
<li>Ask the office first who the letter should be addressed to and whether they have their own form. If they do, use theirs.</li>
<li>Print on clean paper (A4 or short bond), sign it, and bring <b>two copies</b>: one for the office and one for you, which they sign or stamp "received."</li>
<li>To print from this page, use your browser's Print (Ctrl+P on a computer, or Share → Print on a phone), or download the Word file.</li>
</ol>
<div class="warn"><p>SSS, GSIS and Pag-IBIG loans need no letter: they are online in My.SSS, GSIS Touch and Virtual Pag-IBIG, and you must apply yourself.</p></div>
<h2 id="mayor">1. Letter to the mayor for a livelihood loan</h2>
<p>For a city or municipal loan or capital assistance. Send it through the office in charge (CDO, livelihood office or PESO).</p>
{LETTER:mayor}
{CTA}
<h2 id="barangay">2. Barangay certification request</h2>
<p>Proof that you are a resident and, if any, that you run a business. Many LGU programs and some loans ask for it.</p>
{LETTER:barangay}
<h2 id="auth">3. Authorization letter</h2>
<p>If someone else will submit or claim documents for you. It cannot be used to sign a loan on your behalf, and some banks have their own Special Power of Attorney (SPA) form.</p>
{LETTER:auth}
<h2 id="dost">4. Letter of intent for DOST SETUP</h2>
<p>DOST asks for a letter stating your interest and your commitment to refund the assistance. Send it with your project proposal to the DOST Provincial Science and Technology Office.</p>
{LETTER:dost}
''',
  'faq':[('Do I need a letter for a city hall livelihood loan?','It depends on the LGU. Some have their own form or an online application. Ask the office first; if they want a letter, use this template.'),
   ('Who should the letter be addressed to?','Usually the mayor, through the head of the office handling the program, such as the Cooperative Development Office or livelihood office.'),
   ('Can I use the authorization letter for an SSS or Pag-IBIG loan?','Not for the loan itself. SSS, GSIS and Pag-IBIG applications are online and personal. Each agency has its own rules and forms for representatives.'),
   ('Are the templates free?','Yes. They are free to copy, print and download in Word.')]}},
# ---------------------------------------------------------------- business plan
{'grp':'tpl','tl_slug':'simpleng-business-plan-para-sa-loan','en_slug':'simple-business-plan-template-for-loans','ic':'📋',
 'cta_href':('/guides/pautang-pang-negosyo-ng-gobyerno/','/guides/en/government-business-loans-philippines/'),'cta_btn':('Tingnan ang pautang pang-negosyo','See business loans'),
 'refs':['sbc_cc','sbc_p3','dost_ncr','owwa_edlp'],
 'tl':{'title':'Simpleng business plan para sa loan: libreng template at kumpletong halimbawa',
  'desc':'Libreng template ng simpleng business plan para sa loan sa SB Corp, P3, LGU, DOST o OWWA, may kumpletong halimbawa ng sari-sari store: saan gagamitin ang pera, kita bago at pagkatapos, at kung kaya ang hulog.',
  'lede':'Hindi kailangang makapal ang business plan para sa maliit na loan. Ang gusto lang malaman ng nagpapautang: ano ang negosyo mo, saan mapupunta ang pera, at paano mo ito babayaran. Sagutin ang anim na bahaging ito.',
  'toc':[('bakit','Bakit kailangan'),('template','Ang template'),('halimbawa','Kumpletong halimbawa'),('tips','Mga paalala')],
  'cta':'Kapag handa na ang business plan, tingnan kung aling pautang ng gobyerno ang bagay sa negosyo mo.',
  'body':'''<h2 id="bakit">Bakit kailangan</h2>
<p>Ang SB Corp ay humihingi ng business plan gamit ang sarili nitong template para sa Business Expansion Financing. Ang DOST SETUP ay humihingi ng project proposal na may technical, marketing, management at financial na bahagi. Ang OWWA EDLP at maraming LGU ay humihingi rin. Ang template sa ibaba ay sumasagot sa mga karaniwang tanong ng lahat ng ito. Kung may sariling form ang nagpapautang, ilipat lang doon ang mga sagot mo.</p>
<h2 id="template">Ang template</h2>
<p>I-print ang page na ito o i-download ang Word file, at punan ang bawat linya.</p>
{BP:form}
{CTA}
<h2 id="halimbawa">Kumpletong halimbawa: sari-sari store na bibili ng freezer</h2>
<p>Si Aling Rosa ay may sari-sari store na apat na taon na. Gusto niyang magbenta ng malamig na inumin at frozen food, na wala sa dalawang tindahan sa kabilang kanto. Uutang siya ng ₱30,000 sa P3 sa 2.5% kada buwan, babayaran sa 12 buwan.</p>
{BP:example}
<p><b>Paano nakuha ang ₱2,925:</b> ₱30,000 sa 2.5% kada buwan, 12 buwang hulog sa diminishing balance. Puwede mong kuwentahin ang sarili mong hulog sa <a href="/hiram/">Hiram</a> (piliin ang installment loan).</p>
<h2 id="tips">Mga paalala</h2>
<ul>
<li><b>Gamitin ang totoong numero</b> mula sa talaan ng benta. Kung wala pang talaan, magsimula na ngayon, kahit sa notebook o sa <a href="/tinda/">Tinda</a>. Mas kapani-paniwala ang 2 hanggang 3 buwang talaan kaysa hula.</li>
<li><b>Maging konserbatibo sa inaasahang benta.</b> Mas mabuting lumampas sa plano kaysa kulangin. Para sa food business, kuwentahin muna ang <a href="/guides/paano-mag-costing-ng-produktong-pagkain/">gastos kada piraso</a> at ang <a href="/guides/break-even-ng-food-business/">break-even</a>; para sa tindahan, ang <a href="/guides/presyo-at-patong-sa-sari-sari-store/">patong at tubo</a>.</li>
<li><b>Ang hulog ay mas ligtas kung hindi lalampas sa sangkatlo (1/3) ng kita ng negosyo,</b> para may matira sa gastos ng bahay at sa biglaang pangangailangan.</li>
<li><b>Isama ang sariling pera,</b> kahit maliit. Ipinapakita nito na seryoso ka, at may programang humihingi nito (hal. hanggang 80% lang ng project cost ang ipinapautang ng BEF ng SB Corp).</li>
<li><b>Ihiwalay ang pera ng negosyo</b> sa pera ng bahay. Basahin ang <a href="/guides/ihiwalay-ang-pera-ng-negosyo/">gabay dito</a>.</li>
</ul>
''',
  'faq':[('Gaano kahaba dapat ang business plan para sa maliit na loan?','Sapat na ang 1 hanggang 2 pahina para sa loan na ₱5,000 hanggang ₱300,000: tungkol sa negosyo, produkto at customer, saan gagamitin ang pera, kita kada buwan, kakayahang magbayad, at plano.'),
   ('Paano malalaman kung kaya ko ang hulog?','Ibawas ang buwanang hulog sa kita ng negosyo pagkatapos ng lahat ng gastos. Mas ligtas kung hindi lalampas sa 1/3 ng kita ang hulog.'),
   ('Puwede bang gamitin ang template na ito sa SB Corp o DOST?','Oo, bilang gabay. Kung may sariling template o form ang SB Corp, DOST o LGU, ilipat doon ang mga sagot mo.'),
   ('Ano ang gagawin kung wala pa akong talaan ng benta?','Magsimula ngayon. Itala ang benta at gastos araw-araw nang 2 hanggang 3 buwan bago mag-apply, gamit ang notebook o libreng app gaya ng Tinda.')]},
 'en':{'title':'Simple business plan for a loan: free template and a complete example',
  'desc':'A free simple business plan template for SB Corp, P3, LGU, DOST or OWWA loans, with a complete sari-sari store example: where the money goes, income before and after, and whether the payment is affordable.',
  'lede':'A business plan for a small loan does not need to be thick. The lender only wants to know: what your business is, where the money goes, and how you will pay it back. Answer these six parts.',
  'toc':[('bakit','Why you need one'),('template','The template'),('halimbawa','A complete example'),('tips','Tips')],
  'cta':'Once your business plan is ready, see which government loan fits your business.',
  'body':'''<h2 id="bakit">Why you need one</h2>
<p>SB Corp asks for a business plan on its own template for Business Expansion Financing. DOST SETUP asks for a project proposal with technical, marketing, management and financial parts. OWWA EDLP and many LGUs ask for one too. The template below answers the questions they all share. If the lender has its own form, simply move your answers there.</p>
<h2 id="template">The template</h2>
<p>Print this page or download the Word file, and fill in each line.</p>
{BP:form}
{CTA}
<h2 id="halimbawa">A complete example: a sari-sari store buying a freezer</h2>
<p>Aling Rosa has run a sari-sari store for four years. She wants to sell cold drinks and frozen food, which the two stores on the next corner do not carry. She will borrow ₱30,000 from P3 at 2.5% a month, paid over 12 months.</p>
{BP:example}
<p><b>Where ₱2,925 comes from:</b> ₱30,000 at 2.5% a month, 12 monthly payments on a diminishing balance. You can compute your own payment in <a href="/hiram/">Hiram</a> (choose installment loan).</p>
<h2 id="tips">Tips</h2>
<ul>
<li><b>Use real numbers</b> from your sales records. If you have none yet, start now, even in a notebook or in <a href="/tinda/">Tinda</a>. Two to three months of records are more convincing than guesses.</li>
<li><b>Be conservative about expected sales.</b> Beating your plan is better than falling short. For a food business, first work out the <a href="/guides/en/how-to-cost-a-food-product/">cost per piece</a> and the <a href="/guides/en/break-even-for-small-food-business/">break-even</a>; for a store, the <a href="/guides/en/pricing-and-markup-for-sari-sari-stores/">markup and profit</a>.</li>
<li><b>The payment is safer if it stays below one third (1/3) of business income,</b> leaving room for household costs and emergencies.</li>
<li><b>Put in some of your own money,</b> even a little. It shows you are serious, and some programs require it (for example, SB Corp\'s BEF lends only up to 80% of the project cost).</li>
<li><b>Keep business and household money apart.</b> Read <a href="/guides/en/separate-business-and-personal-money/">our guide</a>.</li>
</ul>
''',
  'faq':[('How long should a business plan for a small loan be?','One to two pages is enough for loans of ₱5,000 to ₱300,000: the business, products and customers, where the money goes, monthly income, ability to pay, and the plan.'),
   ('How do I know whether I can afford the payment?','Subtract the monthly payment from business income after all expenses. It is safer if the payment stays below 1/3 of that income.'),
   ('Can I use this template for SB Corp or DOST?','Yes, as a guide. If SB Corp, DOST or the LGU has its own template or form, move your answers there.'),
   ('What if I have no sales records yet?','Start now. Record sales and expenses daily for 2 to 3 months before applying, in a notebook or a free app like Tinda.')]}},
]
