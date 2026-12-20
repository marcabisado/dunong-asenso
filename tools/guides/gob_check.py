# Requirements checklist (gob_gen.py).
def _ck(items): return '<ul class="chk">'+''.join('<li>'+i+'</li>' for i in items)+'</ul>'
_C={
 'tl':[
  ('sss','SSS LoanLite',['SS number at 12 posted na buwanang hulog','Verified na account sa partner bank app (RCBC DiskarTech o UnionDigital)','Walang past-due na Salary, Calamity o Emergency Loan','Edad 18 pataas, at wala pang 65 sa pagtatapos ng loan']),
  ('sss-elp','SSS Emergency Loan',['My.SSS account (website o SSS app)','18 buwanang hulog, 6 dito ay sa huling 12 buwan','Philippine home address sa record ng SSS','Disbursement account na naka-enroll sa DAEM (UMID ATM, MySSS card o bank account)','Hindi hihigit sa 3 buwan ang atraso sa dating loan']),
  ('sss-pl','SSS Pension Loan',['Naka-register sa My.SSS bilang pensioner','Hanggang 85 taong gulang sa pagtatapos ng loan','Walang ATM na kailangang isuko']),
  ('gsis','GSIS (Ginhawa Go, MPL Flex, Emergency, Pension, Solar)',['Naka-register sa GSIS Touch app','ATM account na naka-link sa GSIS','Para sa Emergency Loan: take-home pay na kahit ₱5,000 pagkatapos ng kaltas (empleyado), o 25% ng pension na matitira (pensioner)']),
  ('pagibig','Pag-IBIG Housing Loan',['24 na buwanang hulog (o bayad na lump sum)','Housing loan application form ng Pag-IBIG','Valid ID','Katibayan ng kita: payslip at certificate of employment, o ITR at dokumento ng negosyo (DTI, permit)','Dokumento ng property (kadalasang mula sa developer o may-ari: kopya ng titulo, tax declaration)','Para sa 3% ng Expanded 4PH: unang bahay, at kita na hindi lalampas sa limit']),
  ('p3','P3 (DTI-SB Corp, sa partner lender)',['Valid ID','Katibayan ng negosyo (barangay clearance o permit, litrato ng tindahan)','Itanong sa partner lender kung kailangan ng co-maker o savings']),
  ('sbcorp','SB Corp (SBCorp Money app)',['Government ID','Mayor\'s o business permit','DTI, SEC o CDA registration','3 litrato: karatula, paninda o imbentaryo, at gamit ng negosyo','Katibayan ng bank o e-wallet account','Business plan sa template ng SB Corp (para sa Business Expansion Financing)','Katibayan ng benta','Post-dated check kung lampas ₱100,000 hanggang ₱150,000 (depende sa programa)']),
  ('dost','DOST SETUP',['Project proposal (technical, marketing, management at financial na bahagi)','Letter of intent na nangangakong ibabalik ang tulong','Technical design o detalye ng makina o gamit na bibilhin','Iba pang dokumento ng negosyo na hihingin ng DOST (registration, financial statements)']),
  ('owwa','OWWA EDLP',['Katibayan ng OWWA membership (aktibo man o hindi)','Certificate ng Enhanced Entrepreneurial Development Training (EEDT)','Business plan','Endorsement ng OWWA','Requirements ng Landbank o DBP']),
  ('acpc','DA-ACPC (Agri-RECOVER, SURE, KAYA, ANYO)',['Government ID','Rehistro sa RSBSA','Para sa KAYA: diploma o certificate ng training sa agrikultura o pangisdaan','Para sa Agri-RECOVER at SURE: nakatira o nagsasaka sa lugar na may state of calamity','Para sa malaking loan: farm o business plan']),
  ('lgu','Loan o ayuda ng LGU',['Barangay certification ng pagiging residente','Valid ID','Certificate ng livelihood training (kung hinihingi)','Katibayan ng negosyo (DTI, permit o litrato)','Sulat sa mayor at simpleng business plan (kung hinihingi)']),
 ],
 'en':[
  ('sss','SSS LoanLite',['SS number and 12 posted monthly contributions','A verified account in a partner bank app (RCBC DiskarTech or UnionDigital)','No past-due Salary, Calamity or Emergency Loan','Aged 18 or older, and under 65 when the loan ends']),
  ('sss-elp','SSS Emergency Loan',['A My.SSS account (website or SSS app)','18 monthly contributions, 6 of them in the last 12 months','A Philippine home address on SSS records','A disbursement account enrolled in DAEM (UMID ATM, MySSS card or bank account)','Arrears on earlier loans of no more than 3 months']),
  ('sss-pl','SSS Pension Loan',['Registered in My.SSS as a pensioner','Aged 85 or below when the loan ends','No ATM card to surrender']),
  ('gsis','GSIS (Ginhawa Go, MPL Flex, Emergency, Pension, Solar)',['Registered in the GSIS Touch app','An ATM account linked to GSIS','For the Emergency Loan: take-home pay of at least ₱5,000 after deductions (employees), or 25% of the pension remaining (pensioners)']),
  ('pagibig','Pag-IBIG Housing Loan',['24 monthly savings (or paid as a lump sum)','Pag-IBIG housing loan application form','Valid ID','Proof of income: payslips and certificate of employment, or ITR and business documents (DTI, permit)','Property documents (usually from the developer or seller: copy of the title, tax declaration)','For the 3% Expanded 4PH rate: first home, and income within the limit']),
  ('p3','P3 (DTI-SB Corp, through a partner lender)',['Valid ID','Proof of business (barangay clearance or permit, photos of the store)','Ask the partner lender whether a co-maker or savings is required']),
  ('sbcorp','SB Corp (SBCorp Money app)',['Government ID','Mayor\'s or business permit','DTI, SEC or CDA registration','3 photos: signage, stock or inventory, and business equipment','Proof of a bank or e-wallet account','Business plan on SB Corp\'s template (for Business Expansion Financing)','Proof of sales','Post-dated checks for loans above ₱100,000 to ₱150,000 (depending on the program)']),
  ('dost','DOST SETUP',['Project proposal (technical, marketing, management and financial parts)','Letter of intent committing to refund the assistance','Technical design or details of the machine or equipment to buy','Other business documents DOST asks for (registration, financial statements)']),
  ('owwa','OWWA EDLP',['Proof of OWWA membership (active or not)','Enhanced Entrepreneurial Development Training (EEDT) certificate','Business plan','OWWA endorsement','Landbank or DBP requirements']),
  ('acpc','DA-ACPC (Agri-RECOVER, SURE, KAYA, ANYO)',['Government ID','RSBSA registration','For KAYA: diploma or certificate of agriculture or fisheries training','For Agri-RECOVER and SURE: living or farming in an area under a state of calamity','For larger loans: a farm or business plan']),
  ('lgu','LGU loan or grant',['Barangay certification of residency','Valid ID','Livelihood training certificate (if required)','Proof of business (DTI, permit or photos)','Letter to the mayor and a simple business plan (if required)']),
 ]}
def _sections(lang):
    return ''.join('<h3 id="'+a+'">'+t+'</h3>'+_ck(items) for a,t,items in _C[lang])
GUIDES+=[
{'grp':'tpl','tl_slug':'checklist-ng-requirements-sa-loan','en_slug':'government-loan-requirements-checklist','ic':'✅',
 'cta_href':('/guides/template-ng-sulat-para-sa-loan/','/guides/en/loan-request-letter-templates/'),'cta_btn':('Kunin ang template ng sulat','Get the letter templates'),
 'refs':['sss_loanlite','sss_elp','sss_pl','pi_hl_faq','sbc_cc','sbc_p3','dost_ncr','owwa_edlp','acpc_kaya','acpc_sure','mb_pbqc','mb_pque24','gma_gsis_el2','resp_pihl'],
 'tl':{'title':'Checklist ng requirements sa loan ng gobyerno: SSS, GSIS, Pag-IBIG, SB Corp, DOST, OWWA, DA at LGU',
  'desc':'Printable na checklist ng mga dokumento at kondisyon para sa bawat pautang ng gobyerno: SSS LoanLite, Emergency at Pension Loan, GSIS, Pag-IBIG housing, P3 at SB Corp, DOST SETUP, OWWA EDLP, DA-ACPC at LGU.',
  'lede':'Ang pinakakaraniwang dahilan ng pagkaantala ng loan ay kulang na dokumento. I-print ang checklist na ito, lagyan ng tsek ang bawat nakuha mo, at saka pumunta sa opisina o mag-apply online.',
  'toc':[('bago','Para sa lahat'),('listahan','Checklist bawat loan'),('tips','Mga paalala')],
  'cta':'Kung hinihingan ka ng sulat sa mayor, barangay certification o letter of intent, gamitin ang mga handang template namin.',
  'body':'''<h2 id="bago">Para sa lahat ng loan</h2>
<ul class="chk">
<li>Valid ID na may litrato at pirma (at photocopy, harap at likod)</li>
<li>Gumaganang cellphone number at email</li>
<li>Bank o e-wallet account sa sarili mong pangalan</li>
<li>Para sa negosyo: talaan ng benta at gastos ng huling 2 hanggang 3 buwan</li>
<li>Para sa negosyo: <a href="/guides/simpleng-business-plan-para-sa-loan/">simpleng business plan</a></li>
</ul>
{CTA}
<h2 id="listahan">Checklist bawat loan</h2>
<p>Ito ang mga karaniwang hinihingi ayon sa opisyal na impormasyon ng bawat ahensya. Puwedeng humingi ang opisina ng iba pa, kaya tumawag o tingnan muna ang kanilang page.</p>
{SECTIONS}
<h2 id="tips">Mga paalala</h2>
<ul>
<li>Magdala ng <b>dalawang photocopy</b> ng bawat dokumento.</li>
<li>Itago ang <b>reference o tracking number</b> ng aplikasyon mo, at i-screenshot ang confirmation.</li>
<li><b>Walang bayad ang pag-apply</b> sa ahensya ng gobyerno. Huwag magbayad sa fixer.</li>
<li>Para sa detalye ng bawat loan, basahin ang <a href="/guides/lahat-ng-pautang-ng-gobyerno-2026/">listahan ng lahat ng pautang ng gobyerno</a>.</li>
</ul>
''',
  'faq':[('Ano ang karaniwang requirements sa loan ng gobyerno?','Valid ID, bank o e-wallet account, at para sa negosyo, business permit, litrato ng negosyo at simpleng business plan. Ang SSS, GSIS at Pag-IBIG ay tumitingin din sa bilang ng hulog mo.'),
   ('Kailangan ba ng business permit para sa P3 o SB Corp?','Kadalasan, oo. Humihingi ang SB Corp ng Mayor\'s o business permit at DTI o SEC registration. Itanong sa partner lender ng P3 kung ano ang tinatanggap nila.'),
   ('Puwede bang i-print ang checklist?','Oo. Gamitin ang Print sa browser (Ctrl+P sa computer, o Share → Print sa phone).'),
   ('Ano ang gagawin kung kulang ang dokumento ko?','Itanong sa opisina kung ano ang puwedeng ipalit. Halimbawa, ang barangay certification ay madalas tinatanggap na katibayan ng residente o ng maliit na negosyo.')]},
 'en':{'title':'Government loan requirements checklist: SSS, GSIS, Pag-IBIG, SB Corp, DOST, OWWA, DA and LGUs',
  'desc':'A printable checklist of documents and conditions for each government loan: SSS LoanLite, Emergency and Pension Loans, GSIS, Pag-IBIG housing, P3 and SB Corp, DOST SETUP, OWWA EDLP, DA-ACPC and LGUs.',
  'lede':'The most common reason a loan is delayed is a missing document. Print this checklist, tick each item you have, and then go to the office or apply online.',
  'toc':[('bago','For every loan'),('listahan','Checklist per loan'),('tips','Tips')],
  'cta':'If you are asked for a letter to the mayor, a barangay certification or a letter of intent, use our ready templates.',
  'body':'''<h2 id="bago">For every loan</h2>
<ul class="chk">
<li>A valid ID with photo and signature (and a photocopy, front and back)</li>
<li>A working mobile number and email</li>
<li>A bank or e-wallet account in your own name</li>
<li>For a business: records of sales and expenses for the last 2 to 3 months</li>
<li>For a business: a <a href="/guides/en/simple-business-plan-template-for-loans/">simple business plan</a></li>
</ul>
{CTA}
<h2 id="listahan">Checklist per loan</h2>
<p>These are the usual requirements based on each agency\'s official information. Offices may ask for more, so call or check their page first.</p>
{SECTIONS}
<h2 id="tips">Tips</h2>
<ul>
<li>Bring <b>two photocopies</b> of each document.</li>
<li>Keep your application\'s <b>reference or tracking number</b>, and screenshot the confirmation.</li>
<li><b>Applying is free</b> at government agencies. Do not pay a fixer.</li>
<li>For details of each loan, read the <a href="/guides/en/government-loans-philippines-2026/">list of every government loan</a>.</li>
</ul>
''',
  'faq':[('What are the usual requirements for a government loan?','A valid ID, a bank or e-wallet account, and for a business, a business permit, photos of the business and a simple business plan. SSS, GSIS and Pag-IBIG also check your contributions.'),
   ('Do I need a business permit for P3 or SB Corp?','Usually, yes. SB Corp asks for a Mayor\'s or business permit and DTI or SEC registration. Ask the P3 partner lender what they accept.'),
   ('Can I print the checklist?','Yes. Use your browser\'s Print (Ctrl+P on a computer, or Share → Print on a phone).'),
   ('What if I am missing a document?','Ask the office what they accept instead. For example, a barangay certification is often accepted as proof of residency or of a small business.')]}},
]
for _g in GUIDES[-1:]:
    _g['tl']['body']=_g['tl']['body'].replace('{SECTIONS}',_sections('tl'))
    _g['en']['body']=_g['en']['body'].replace('{SECTIONS}',_sections('en'))
