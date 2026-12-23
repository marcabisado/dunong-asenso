# Text of the kasambahay guides (built by kas_gen.py, which supplies P, D, contrib, minw, split_table, detail_table, minw_table, DATE).
# Peso figures are computed from sahod/rates.js; do not type them by hand.
# Taglish rule: a word kept in English and plural gets no "mga" before it.
R = {
 'ra10361': ('Official Gazette. Republic Act No. 10361, the Domestic Workers Act or Batas Kasambahay (2013): contract, wages, pay slip, rest, leave, social benefits, termination, penalties.', 'https://www.officialgazette.gov.ph/2013/01/18/republic-act-no-10361/'),
 'bwsc': ('DOLE Bureau of Workers with Special Concerns. Q&A on Batas Kasambahay: who is covered, benefits, 13th month pay, the contract and barangay registration.', 'https://bwsc.dole.gov.ph/programs-and-projects-submenu1/59-programs-projects/kasambahay.html'),
 'nwpc': ('National Wages and Productivity Commission. Current minimum wage rates per region, including the wage orders for domestic workers.', 'https://nwpc.dole.gov.ph/'),
 'nwpc3': ('NWPC, Region III. Wage Order No. RTWPB III (Central Luzon)-DW-06 for domestic workers, in effect December 30, 2026.', 'https://nwpc.dole.gov.ph/region-iii/'),
 'sss_hr': ('SSS. Household Employer: registration under the Kasambahay Unified Registration System, duties, contributions and payment.', 'https://www.sss.gov.ph/household-employer/'),
 'sss_table': ('SSS. Contribution Table effective January 2025, including the table for household employers and kasambahay.', 'https://www.sss.gov.ph/sss-contribution-table/'),
 'sss_caravan': ('SSS (March 2026). SSS urges household employers to register their house helpers: who pays the contribution at ₱5,000 a month.', 'https://www.sss.gov.ph/news-and-updates/sss-urges-household-employers-to-register-their-house-helpers-through-kasambahay-caravan/'),
 'sss_ec': ('SSS. Employees\' Compensation Program: the employer, household employers included, pays the EC contribution.', 'https://www.sss.gov.ph/employees-compensation-program/'),
 'kur': ('SSS, PhilHealth and Pag-IBIG. Kasambahay Unified Registration Form (PPS-KUR).', 'https://www.sss.gov.ph/wp-content/uploads/2022/03/SSSForm_Unified_Registration_Form_Kasambahay.pdf'),
 'heur': ('SSS, PhilHealth and Pag-IBIG. Household Employment Unified Report Form.', 'https://www.sss.gov.ph/wp-content/uploads/2022/03/SSSForm_Household_Employment_Report_Form.pdf'),
 'ph16': ('PhilHealth Circular No. 016, s. 2015. Registration of household employers and kasambahay; premium due on or before the 25th of the following month.', 'https://www.philhealth.gov.ph/circulars/2015/circ016-2015.pdf'),
 'ph16ts': ('PhilHealth. "Tamang Sagot" on Circular 016-2015: forms, who pays the premium, how and where to pay.', 'https://www.philhealth.gov.ph/circulars/2015/TS_circ016-2015.pdf'),
 'pagibig': ('Pag-IBIG Fund. Regular savings (membership): contribution rates of members and employers.', 'https://www.pagibigfund.gov.ph/Membership_RegularSavings.html'),
 'pia_esrs': ('Philippine Information Agency (Nov. 2026). Pag-IBIG Circular No. 499-2026: eSRS for employers and the new remittance schedule by first letter of the employer name.', 'https://pia.gov.ph/news/pag-ibig-fund-calls-on-employers-to-shift-to-digital-remittances-via-esrs/'),
 'la21': ('DOLE. Labor Advisory No. 21, Series of 2026: Guidelines on the Payment of Thirteenth-Month Pay.', 'https://dole.gov.ph/news/labor-advisory-no-21-26-guidelines-on-the-payment-of-thirteenth-month-pay/'),
 'pd851': ('Official Gazette. Presidential Decree No. 851 (1975), requiring employers to pay a 13th month pay.', 'https://www.officialgazette.gov.ph/1975/12/16/presidential-decree-no-851-s-1975/'),
 'la06': ('DOLE. Labor Advisory No. 06-20: Guidelines on the Payment of Final Pay and Issuance of Certificate of Employment.', 'https://dole.gov.ph/news/labor-advisory-no-06-20-guidelines-on-the-payment-of-final-pay-and-issuance-of-certificate-of-emplo/'),
 'lawphil': ('LawPhil. Republic Act No. 10361, full text by section (Sections 11, 12, 16, 17, 20, 21, 24 to 26, 28 to 30, 32 to 35 and 40).', 'https://lawphil.net/statutes/repacts/ra2013/ra_10361_2013.html'),
 'philstar19': ('The Philippine Star (March 2019). SSS: contributions are due at the end of the following month; household employers may pay per quarter.', 'https://www.philstar.com/business/2019/03/14/1901185/business'),
}
OLD_TL = [('/guides/paano-kuwentahin-ang-13th-month-pay/', 'Paano kuwentahin ang 13th month pay'), ('/guides/sss-philhealth-pag-ibig-contribution/', 'SSS, PhilHealth at Pag-IBIG contribution ng empleyado')]
OLD_EN = [('/guides/en/how-to-compute-13th-month-pay/', 'How to compute 13th month pay'), ('/guides/en/sss-philhealth-pag-ibig-contributions-2026/', 'SSS, PhilHealth and Pag-IBIG contributions for employees')]

_ncr, _ = minw('NCR'); _w = _ncr[1]; _c = contrib(_w)
_lowest = min(minw(r[0])[0][1] for r in MINW); _highest = max(minw(r[0])[0][1] for r in MINW)
_wages = sorted({4800, _lowest, 6000, 6500, 7000, 7500, _w, 10000})
_cl = contrib(4800)
# worked example for leaving: started March 2, 2026, last day September 15, 2026, at the NCR minimum
_mar = round(_w * 30 / 31, 2); _sep = round(_w * 15 / 30, 2); _th = round((_mar + _w * 5 + _sep) / 12, 2); _unpaid = _sep - _c['ee']; _half = _w * 15 / 30
_n3, _n3next = minw('III'); _car, _carnext = minw('CAR')

GUIDES = [
# ------------------------------------------------------------------ 1
{'tl_slug': 'paano-magpasahod-ng-kasambahay', 'en_slug': 'how-to-pay-a-kasambahay', 'ic': '👥',
 'refs': ['ra10361', 'bwsc', 'nwpc', 'sss_hr', 'ph16', 'pagibig', 'la21', 'lawphil'],
 'tl': {'title': 'Paano magpasahod ng kasambahay nang tama: sahod, hulog, payslip at 13th month pay',
  'seo': 'Paano magpasahod ng kasambahay: sahod, hulog, payslip',
  'desc': f'Gabay para sa may kasambahay: minimum na sahod, SSS, PhilHealth at Pag-IBIG, payslip, 13th month pay at mga dapat itago. May halimbawa sa {P(_w)} na sahod sa Metro Manila.',
  'lede': 'May batas na sumasaklaw sa pagpapasahod ng kasambahay: ang Batas Kasambahay (RA 10361). Hindi ito mahirap sundin kapag alam mo ang limang bagay na ginagawa kada buwan at isa tuwing Disyembre.',
  'toc': [('dapat', 'Ano ang dapat matanggap'), ('buwan', 'Limang hakbang kada buwan'), ('halimbawa', 'Halimbawa'), ('13th', '13th month pay'), ('itago', 'Mga dapat itago'), ('multa', 'Kapag hindi sinunod')],
  'cta': 'Ginagawa ng Kasama ang kuwenta, payslip, kontrata at paalala sa due dates. Libre, walang sign-up.',
  'body': f'''<h2 id="dapat">Ano ang dapat matanggap ng kasambahay</h2>
<ul>
<li><b>Sahod na hindi bababa sa minimum ng rehiyon.</b> Sa Metro Manila, {P(_w)} kada buwan mula {D(_ncr[0], False)}. Tingnan ang <a href="/guides/minimum-wage-ng-kasambahay/">minimum sa bawat rehiyon</a>.</li>
<li><b>Bayad nang cash, direkta sa kanya, kahit isang beses kada buwan.</b> Bawal ang bayad na voucher, promissory note o paninda.</li>
<li><b>Payslip sa bawat sahod.</b></li>
<li><b>SSS, PhilHealth at Pag-IBIG</b> pagkatapos ng isang buwan ng serbisyo.</li>
<li><b>13th month pay</b> na hindi lalampas sa Disyembre 24.</li>
<li><b>Pahinga:</b> kabuuang 8 oras kada araw at 24 oras na tuloy-tuloy kada linggo.</li>
<li><b>5 araw na leave na may bayad</b> kada taon, pagkatapos ng isang taon ng serbisyo.</li>
<li><b>Libreng pagkain, maayos na tulugan kung stay-in, at tulong kapag nagkasakit.</b> Hindi ito ibinabawas sa sahod.</li>
<li><b>Nakasulat na kontrata</b> bago magsimula. Basahin ang <a href="/guides/kontrata-ng-kasambahay/">gabay sa kontrata</a>.</li>
</ul>
<p class="tipb">Ayon sa DOLE, hindi kasama sa depinisyon ng kasambahay ang family driver, ang batang nasa foster family arrangement, at ang paminsan-minsan lang na nagtatrabaho gaya ng labandera na pumupunta lang kapag kailangan.</p>
<h2 id="buwan">Limang hakbang kada buwan</h2>
<ol>
<li><b>Tiyaking pasok sa minimum ang sahod.</b> Nagbabago ang minimum kapag may bagong wage order, kaya i-check kahit isang beses kada taon.</li>
<li><b>Kuwentahin ang kaltas at ang ambag mo.</b> Kapag {P(KAS_LINE)} pataas ang buwanang sahod, may bahagi ang kasambahay na kinakaltas. Kapag mas mababa, ikaw ang sasagot ng lahat. Detalye sa <a href="/guides/sss-philhealth-pag-ibig-ng-kasambahay/">gabay sa hulog</a>.</li>
<li><b>Bayaran at bigyan ng payslip.</b> Nakasulat dito ang sahod, bawat kaltas at ang iuuwi niya.</li>
<li><b>Ihulog sa SSS, PhilHealth at Pag-IBIG sa tamang petsa.</b> Magkakaiba ang deadline ng tatlo.</li>
<li><b>Itago ang kopya.</b> Tatlong taon dapat nasa iyo ang kopya ng payslips.</li>
</ol>
{{CTA}}
<h2 id="halimbawa">Halimbawa: {P(_w)} kada buwan sa Metro Manila</h2>
{detail_table(_w, False)}
<ul>
<li>Iuuwi ng kasambahay: {P(_w)} − {P(_c['ee'])} = <b>{P(_w - _c['ee'])}</b></li>
<li>Ihuhulog mo sa tatlong ahensya: {P(_c['ee'])} + {P(_c['er'])} = <b>{P(_c['ee'] + _c['er'])}</b></li>
<li>Kabuuang gastos mo kada buwan: {P(_w)} + {P(_c['er'])} = <b>{P(_w + _c['er'])}</b>, hindi pa kasama ang pagkain at tirahan</li>
</ul>
<p>Sa SSS, kasama sa ambag ng employer ang {P(_c['ec'])} na Employees' Compensation (EC). Sa PhilHealth, {P(PH_FLOOR)} ang pinakamababang batayan, kaya {P(PH_FLOOR * PH_RATE)} ang kabuuang premium kahit mas mababa rito ang sahod.</p>
<h2 id="13th">13th month pay</h2>
<p>Kabuuang basic na sahod na kinita sa taon, hinati sa 12. May karapatan dito ang kasambahay na nakapagserbisyo nang hindi bababa sa isang buwan.</p>
<ul>
<li>Buong taon sa {P(_w)}: {P(_w)} × 12 ÷ 12 = <b>{P(_w)}</b></li>
<li>Nagsimula noong Hulyo 1 sa {P(_w)}: {P(_w)} × 6 ÷ 12 = <b>{P(_w / 2)}</b></li>
</ul>
<p>Ibigay nang hindi lalampas sa Disyembre 24. Kapag umalis siya bago matapos ang taon, ibibigay ito kasama ng <a href="/guides/pag-alis-ng-kasambahay-huling-sahod/">huling bayad</a>.</p>
<h2 id="itago">Mga dapat itago</h2>
<ul>
<li>Kontrata na pirmado ninyong dalawa (may kopya siya)</li>
<li>Kopya ng payslips, tatlong taon</li>
<li>Resibo o confirmation ng bawat hulog sa SSS, PhilHealth at Pag-IBIG</li>
<li>Katibayan na nairehistro mo siya sa barangay</li>
</ul>
<h2 id="multa">Kapag hindi sinunod</h2>
<p class="warn">Multang {P(10000)} hanggang {P(40000)} ang parusa sa paglabag sa Batas Kasambahay (Seksyon 40), bukod pa sa kasong sibil o kriminal na puwedeng isampa. May hiwalay ring multa ang SSS, PhilHealth at Pag-IBIG sa hulog na hindi nabayaran o nahuli.</p>''',
  'faq': [('Puwede bang ibawas sa sahod ang pagkain at tirahan ng kasambahay?', 'Hindi. Libre dapat ang hindi bababa sa tatlong sapat na kainan kada araw at ang maayos na tulugan ng stay-in na kasambahay. Ang puwede lang ibawas ay ang itinatakda ng batas, gaya ng bahagi niya sa SSS, PhilHealth at Pag-IBIG, at ang may nakasulat siyang pahintulot.'),
          ('Kailangan ba ng payslip kahit isa lang ang kasambahay ko?', 'Oo. Sa bawat araw ng sahod, dapat may payslip na nagpapakita ng halagang binayaran at ng bawat kaltas, at tatlong taon dapat nasa employer ang kopya.'),
          ('May 13th month pay ba ang kasambahay?', 'Mayroon. Katumbas ito ng kabuuang basic na sahod sa taon na hinati sa 12, at dapat maibigay nang hindi lalampas sa Disyembre 24. Kailangan lang na nakapagserbisyo siya nang hindi bababa sa isang buwan.')]},
 'en': {'title': 'How to pay a kasambahay correctly: wage, contributions, payslip and 13th month pay',
  'seo': 'How to pay a kasambahay: wage, contributions, payslip',
  'desc': f'A guide for households with a kasambahay: minimum wage, SSS, PhilHealth and Pag-IBIG, payslips, 13th month pay and records to keep. With a worked example at {P(_w)} in Metro Manila.',
  'lede': 'Paying a kasambahay is covered by a law: the Batas Kasambahay (RA 10361). It is not hard to follow once you know the five things to do every month and the one thing to do every December.',
  'toc': [('dapat', 'What a kasambahay must receive'), ('buwan', 'Five steps every month'), ('halimbawa', 'Worked example'), ('13th', '13th month pay'), ('itago', 'Records to keep'), ('multa', 'If you do not comply')],
  'cta': 'Kasama does the computation, the payslip, the contract and the due-date reminders. Free, no sign-up.',
  'body': f'''<h2 id="dapat">What a kasambahay must receive</h2>
<ul>
<li><b>A wage not below the regional minimum.</b> In Metro Manila it is {P(_w)} a month since {D(_ncr[0], True)}. See the <a href="/guides/en/kasambahay-minimum-wage-by-region/">minimum for every region</a>.</li>
<li><b>Payment in cash, directly to the worker, at least once a month.</b> Vouchers, promissory notes and payment in goods are not allowed.</li>
<li><b>A payslip with every payment.</b></li>
<li><b>SSS, PhilHealth and Pag-IBIG</b> after one month of service.</li>
<li><b>13th month pay</b> on or before December 24.</li>
<li><b>Rest:</b> a total of 8 hours every day and 24 straight hours every week.</li>
<li><b>5 days of paid leave</b> a year, after one year of service.</li>
<li><b>Free meals, decent sleeping quarters if stay-in, and help when sick.</b> None of these may be deducted from the wage.</li>
<li><b>A written contract</b> before work starts. Read the <a href="/guides/en/kasambahay-employment-contract/">contract guide</a>.</li>
</ul>
<p class="tipb">According to DOLE, the definition of kasambahay does not cover family drivers, children under a foster family arrangement, and people who work only occasionally, such as a laundrywoman who comes only when called.</p>
<h2 id="buwan">Five steps every month</h2>
<ol>
<li><b>Make sure the wage meets the minimum.</b> The minimum changes when a new wage order comes out, so check at least once a year.</li>
<li><b>Work out the deduction and your share.</b> At {P(KAS_LINE)} a month or more, the kasambahay has a share that is deducted. Below that, you pay everything. Details are in the <a href="/guides/en/kasambahay-sss-philhealth-pag-ibig-contributions/">contributions guide</a>.</li>
<li><b>Pay and hand over a payslip.</b> It shows the wage, every deduction and the take-home pay.</li>
<li><b>Remit to SSS, PhilHealth and Pag-IBIG on time.</b> The three have different deadlines.</li>
<li><b>Keep a copy.</b> You must keep copies of payslips for three years.</li>
</ol>
{{CTA}}
<h2 id="halimbawa">Worked example: {P(_w)} a month in Metro Manila</h2>
{detail_table(_w, True)}
<ul>
<li>The kasambahay takes home: {P(_w)} − {P(_c['ee'])} = <b>{P(_w - _c['ee'])}</b></li>
<li>You remit to the three agencies: {P(_c['ee'])} + {P(_c['er'])} = <b>{P(_c['ee'] + _c['er'])}</b></li>
<li>Your total cost each month: {P(_w)} + {P(_c['er'])} = <b>{P(_w + _c['er'])}</b>, before food and lodging</li>
</ul>
<p>For SSS, the employer share includes {P(_c['ec'])} for Employees' Compensation (EC). For PhilHealth, the lowest base is {P(PH_FLOOR)}, so the full premium is {P(PH_FLOOR * PH_RATE)} even when the wage is lower than that.</p>
<h2 id="13th">13th month pay</h2>
<p>It is the total basic wage earned in the year, divided by 12. A kasambahay who has served at least one month is entitled to it.</p>
<ul>
<li>A full year at {P(_w)}: {P(_w)} × 12 ÷ 12 = <b>{P(_w)}</b></li>
<li>Started on July 1 at {P(_w)}: {P(_w)} × 6 ÷ 12 = <b>{P(_w / 2)}</b></li>
</ul>
<p>Pay it on or before December 24. If the worker leaves before the year ends, it is paid with the <a href="/guides/en/kasambahay-final-pay-and-termination/">final pay</a>.</p>
<h2 id="itago">Records to keep</h2>
<ul>
<li>The contract signed by both of you (the worker keeps a copy)</li>
<li>Copies of payslips, for three years</li>
<li>The receipt or confirmation of every SSS, PhilHealth and Pag-IBIG payment</li>
<li>Proof that you registered the worker with the barangay</li>
</ul>
<h2 id="multa">If you do not comply</h2>
<p class="warn">Violations of the Batas Kasambahay carry a fine of {P(10000)} to {P(40000)} (Section 40), apart from any civil or criminal case that may be filed. SSS, PhilHealth and Pag-IBIG also charge their own penalties for unpaid or late contributions.</p>''',
  'faq': [('Can I deduct food and lodging from a kasambahay\'s wage?', 'No. At least three adequate meals a day and decent sleeping quarters for a stay-in kasambahay must be free. Only what the law requires, such as the worker\'s share in SSS, PhilHealth and Pag-IBIG, and what the worker has agreed to in writing may be deducted.'),
          ('Do I need a payslip if I only have one kasambahay?', 'Yes. Every payday there must be a payslip showing the amount paid and every deduction, and the employer must keep copies for three years.'),
          ('Is a kasambahay entitled to 13th month pay?', 'Yes. It equals the total basic wage for the year divided by 12 and must be paid on or before December 24. The worker only needs to have served at least one month.')]}},
# ------------------------------------------------------------------ 2
{'tl_slug': 'sss-philhealth-pag-ibig-ng-kasambahay', 'en_slug': 'kasambahay-sss-philhealth-pag-ibig-contributions', 'ic': '🧾', 'cta_hash': '#tao',
 'refs': ['ra10361', 'sss_hr', 'sss_table', 'sss_caravan', 'sss_ec', 'kur', 'heur', 'ph16', 'ph16ts', 'pagibig', 'pia_esrs', 'lawphil', 'philstar19'],
 'tl': {'title': 'SSS, PhilHealth at Pag-IBIG ng kasambahay: magkano, sino ang magbabayad, at kailan ang hulog',
  'seo': 'SSS, PhilHealth at Pag-IBIG ng kasambahay: magkano at kailan',
  'desc': f'Magkano ang hulog sa SSS, PhilHealth at Pag-IBIG ng kasambahay, sino ang magbabayad kapag mas mababa o lampas {P(KAS_LINE)} ang sahod, paano mag-register, at kailan ang deadline ng bawat isa.',
  'lede': 'Pagkatapos ng isang buwan ng serbisyo, dapat nang sakop ng SSS, PhilHealth at Pag-IBIG ang kasambahay. Ikaw na employer ang magrerehistro at maghuhulog.',
  'toc': [('sino', 'Sino ang magbabayad'), ('magkano', 'Magkano'), ('talaan', 'Talaan ayon sa sahod'), ('rehistro', 'Paano mag-register'), ('kailan', 'Kailan ang hulog'), ('huli', 'Kapag nahuli')],
  'cta': 'Ilagay ang sahod sa Kasama at makikita agad ang kaltas, ang ambag mo at ang petsa ng bawat hulog.',
  'body': f'''<h2 id="sino">Sino ang magbabayad</h2>
<ul>
<li><b>Sahod na mas mababa sa {P(KAS_LINE)} kada buwan:</b> employer ang sasagot ng buong hulog. Walang kaltas sa kasambahay.</li>
<li><b>Sahod na {P(KAS_LINE)} pataas:</b> may bahagi ang kasambahay na kinakaltas sa sahod, at may ambag ang employer.</li>
</ul>
<p>Dahil {P(_lowest)} na ang pinakamababang minimum sa alinmang rehiyon, halos lahat ng kasambahay ngayon ay nasa pangalawang kaso.</p>
<h2 id="magkano">Magkano</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th></th><th>Kasambahay</th><th>Employer</th></tr></thead><tbody>
<tr><td>SSS</td><td>{SSS_EE:.0%} ng monthly salary credit (MSC)</td><td>{SSS_ER:.0%} ng MSC, dagdag ang EC na {P(EC_LOW)} ({P(EC_HIGH)} kung MSC {P(EC_FROM)} pataas)</td></tr>
<tr><td>PhilHealth</td><td>{PH_RATE / 2:.1%}</td><td>{PH_RATE / 2:.1%}. Ang pinakamababang batayan ay {P(PH_FLOOR)}, kaya {P(PH_FLOOR * PH_RATE)} ang pinakamababang kabuuan</td></tr>
<tr><td>Pag-IBIG</td><td>{PI_EE:.0%} ({PI_LOWRATE:.0%} kung {P(PI_LOW)} pababa ang sahod)</td><td>{PI_ER:.0%}, hanggang {P(PI_CAP)} na sahod lang ang binibilang</td></tr>
</tbody></table></div>
<p>Ang MSC ay ang sahod na ni-round sa pinakamalapit na {P(MSC_STEP)}. Halimbawa, MSC na {P(contrib(_w)['msc'])} ang sahod na {P(_w)}.</p>
<h2 id="talaan">Talaan ayon sa sahod</h2>
{split_table(_wages, False)}
<p class="tipb">Sa {P(4800)} na sahod, walang kaltas at {P(_cl['er'])} ang sagot ng employer. Sa {P(_w)}, {P(_c['ee'])} ang kaltas at {P(_c['er'])} ang ambag ng employer.</p>
{{CTA}}
<h2 id="rehistro">Paano mag-register</h2>
<ol>
<li><b>Ikaw muna:</b> mag-register bilang household employer. Iisang set ng forms ang gamit ng tatlong ahensya, sa ilalim ng Kasambahay Unified Registration System. Puwede itong isumite sa alinmang opisina ng SSS, PhilHealth o Pag-IBIG, at bibigyan ka ng employer number sa bawat isa.</li>
<li><b>Ang kasambahay:</b> sasagutan niya ang Kasambahay Unified Registration Form para magkaroon ng sariling numero sa tatlo, kung wala pa.</li>
<li><b>I-report mo siya</b> gamit ang Household Employment Unified Report Form.</li>
<li><b>Simulan ang hulog</b> sa buwan na umabot na siya ng isang buwan ng serbisyo.</li>
</ol>
<h2 id="kailan">Kailan ang hulog</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th></th><th>Deadline para sa household employer</th></tr></thead><tbody>
<tr><td>SSS</td><td>Huling araw ng kasunod na buwan. Puwede ring kada quarter: huling araw ng buwan pagkatapos ng quarter.</td></tr>
<tr><td>PhilHealth</td><td>Hindi lalampas sa ika-25 ng kasunod na buwan.</td></tr>
<tr><td>Pag-IBIG</td><td>Sa kasunod na buwan, ayon sa unang letra ng pangalan ng employer: A hanggang F, ika-1 hanggang ika-7; G hanggang N, ika-5 hanggang ika-11; O hanggang Z at numero, ika-9 hanggang ika-15.</td></tr>
</tbody></table></div>
<p class="warn">Bago ang schedule ng Pag-IBIG. Nagkabisa ito noong Agosto 21, 2026 sa ilalim ng Circular 499-2026 at mas maaga kaysa sa dati. Online na rin ang hulog sa Virtual Pag-IBIG for Employers (eSRS), at may anim na buwang palugit para sa mga nagbabayad pa sa counter. Itanong sa Pag-IBIG branch mo kung paano ito gagawin ng household employer.</p>
<h2 id="huli">Kapag nahuli o hindi naghulog</h2>
<p>May multa sa bawat ahensya ang hulog na nahuli. Sa Pag-IBIG, 1/10 ng 1% ng halaga kada araw ng pagkaantala. Sa PhilHealth, kapag hindi nakapaghulog ang employer at nagamit ng kasambahay ang benepisyo, puwedeng singilin sa employer ang nagastos. Hindi rin puwedeng singilin sa kasambahay ang ambag ng employer.</p>''',
  'faq': [('Stay-out ang kasambahay ko. Kailangan pa rin ba ng SSS, PhilHealth at Pag-IBIG?', 'Oo. Sakop ng Batas Kasambahay ang stay-in at stay-out. Pagkatapos ng isang buwan ng serbisyo, dapat siyang sakop ng tatlo.'),
          (f'Bakit {P(PH_FLOOR * PH_RATE)} ang PhilHealth kahit {P(_w)} lang ang sahod?', f'Dahil {P(PH_FLOOR)} ang pinakamababang batayan ng PhilHealth. Kaya {P(PH_FLOOR * PH_RATE)} ang kabuuang premium kada buwan, hati kayong dalawa kung {P(KAS_LINE)} pataas ang sahod.'),
          ('Puwede bang kada quarter ang bayad sa SSS?', 'Oo, para sa household employer. Ang deadline ay ang huling araw ng buwan pagkatapos ng quarter. Halimbawa, ang Oktubre hanggang Disyembre ay babayaran hanggang katapusan ng Enero.')]},
 'en': {'title': 'SSS, PhilHealth and Pag-IBIG for a kasambahay: how much, who pays, and when to remit',
  'seo': 'Kasambahay SSS, PhilHealth, Pag-IBIG: how much and when',
  'desc': f'How much to pay SSS, PhilHealth and Pag-IBIG for a kasambahay, who pays when the wage is below or above {P(KAS_LINE)}, how to register, and each remittance deadline.',
  'lede': 'After one month of service, a kasambahay must be covered by SSS, PhilHealth and Pag-IBIG. You, the employer, register the worker and make the payments.',
  'toc': [('sino', 'Who pays'), ('magkano', 'How much'), ('talaan', 'Table by wage'), ('rehistro', 'How to register'), ('kailan', 'When to remit'), ('huli', 'If you are late')],
  'cta': 'Enter the wage in Kasama to see the deduction, your share and the date of each remittance.',
  'body': f'''<h2 id="sino">Who pays</h2>
<ul>
<li><b>A wage below {P(KAS_LINE)} a month:</b> the employer pays every contribution. Nothing is deducted from the kasambahay.</li>
<li><b>A wage of {P(KAS_LINE)} or more:</b> the kasambahay has a share that is deducted from the wage, and the employer adds a share.</li>
</ul>
<p>Since the lowest minimum in any region is now {P(_lowest)}, almost every kasambahay today falls under the second case.</p>
<h2 id="magkano">How much</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th></th><th>Kasambahay</th><th>Employer</th></tr></thead><tbody>
<tr><td>SSS</td><td>{SSS_EE:.0%} of the monthly salary credit (MSC)</td><td>{SSS_ER:.0%} of MSC, plus EC of {P(EC_LOW)} ({P(EC_HIGH)} if MSC is {P(EC_FROM)} or more)</td></tr>
<tr><td>PhilHealth</td><td>{PH_RATE / 2:.1%}</td><td>{PH_RATE / 2:.1%}. The lowest base is {P(PH_FLOOR)}, so the lowest total is {P(PH_FLOOR * PH_RATE)}</td></tr>
<tr><td>Pag-IBIG</td><td>{PI_EE:.0%} ({PI_LOWRATE:.0%} if the wage is {P(PI_LOW)} or less)</td><td>{PI_ER:.0%}, counted on up to {P(PI_CAP)} of wage only</td></tr>
</tbody></table></div>
<p>MSC is the wage rounded to the nearest {P(MSC_STEP)}. For example, a wage of {P(_w)} has an MSC of {P(contrib(_w)['msc'])}.</p>
<h2 id="talaan">Table by wage</h2>
{split_table(_wages, True)}
<p class="tipb">At {P(4800)}, nothing is deducted and the employer pays {P(_cl['er'])}. At {P(_w)}, {P(_c['ee'])} is deducted and the employer share is {P(_c['er'])}.</p>
{{CTA}}
<h2 id="rehistro">How to register</h2>
<ol>
<li><b>You first:</b> register as a household employer. The three agencies share one set of forms under the Kasambahay Unified Registration System. You may submit them at any SSS, PhilHealth or Pag-IBIG office, and you get an employer number from each.</li>
<li><b>The kasambahay:</b> fills in the Kasambahay Unified Registration Form to get a number from all three, if the worker has none yet.</li>
<li><b>Report the worker</b> on the Household Employment Unified Report Form.</li>
<li><b>Start remitting</b> in the month the worker completes one month of service.</li>
</ol>
<h2 id="kailan">When to remit</h2>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th></th><th>Deadline for a household employer</th></tr></thead><tbody>
<tr><td>SSS</td><td>The last day of the following month. Quarterly is also allowed: the last day of the month after the quarter.</td></tr>
<tr><td>PhilHealth</td><td>On or before the 25th of the following month.</td></tr>
<tr><td>Pag-IBIG</td><td>In the following month, by the first letter of the employer name: A to F, 1st to 7th; G to N, 5th to 11th; O to Z and numbers, 9th to 15th.</td></tr>
</tbody></table></div>
<p class="warn">The Pag-IBIG schedule is new. It took effect on August 21, 2026 under Circular 499-2026 and is earlier than before. Remittances also go online through Virtual Pag-IBIG for Employers (eSRS), with a six-month transition for those still paying over the counter. Ask your Pag-IBIG branch how a household employer should do this.</p>
<h2 id="huli">If you are late or do not remit</h2>
<p>Each agency charges a penalty for late payment. At Pag-IBIG it is 1/10 of 1% of the amount for every day of delay. At PhilHealth, if the employer has not remitted and the kasambahay uses a benefit, the employer may be made to reimburse the cost. The employer share may never be charged to the kasambahay.</p>''',
  'faq': [('My kasambahay is stay-out. Are SSS, PhilHealth and Pag-IBIG still required?', 'Yes. The Batas Kasambahay covers both stay-in and stay-out workers. After one month of service, the worker must be covered by all three.'),
          (f'Why is PhilHealth {P(PH_FLOOR * PH_RATE)} when the wage is only {P(_w)}?', f'Because the lowest PhilHealth base is {P(PH_FLOOR)}. That makes the full premium {P(PH_FLOOR * PH_RATE)} a month, split between the two of you when the wage is {P(KAS_LINE)} or more.'),
          ('Can I pay SSS every quarter?', 'Yes, if you are a household employer. The deadline is the last day of the month after the quarter. For example, October to December may be paid until the end of January.')]}},
# ------------------------------------------------------------------ 3
{'tl_slug': 'minimum-wage-ng-kasambahay', 'en_slug': 'kasambahay-minimum-wage-by-region', 'ic': '📍', 'cta_hash': '#tao',
 'refs': ['nwpc', 'nwpc3', 'ra10361', 'bwsc', 'lawphil'],
 'tl': {'title': 'Minimum na sahod ng kasambahay sa bawat rehiyon',
  'seo': 'Minimum wage ng kasambahay sa bawat rehiyon',
  'desc': f'Talaan ng minimum na buwanang sahod ng kasambahay sa bawat rehiyon: {P(_w)} sa Metro Manila, {P(_lowest)} hanggang {P(_highest)} sa buong bansa, kasama ang mga nakatakdang taas.',
  'lede': f'Walang iisang minimum para sa buong bansa. Itinatakda ito ng wage board ng bawat rehiyon, at ngayon ay mula {P(_lowest)} hanggang {P(_highest)} kada buwan.',
  'toc': [('talaan', 'Talaan'), ('alin', 'Aling rehiyon ang susundin'), ('kulang', 'Kung kulang ang ibinibigay mo'), ('dagdag', 'Bukod pa sa sahod')],
  'cta': 'Piliin ang rehiyon mo sa Kasama at sasabihin nito kapag mas mababa sa minimum ang sahod, o kapag may paparating na taas.',
  'body': f'''<h2 id="talaan">Talaan (sinuri noong {D(DATE, False)})</h2>
{minw_table(False)}
<p>Parehong halaga para sa stay-in at stay-out. Sa mga rehiyong may dalawang halaga, mas mataas sa mga lungsod at first class na bayan.</p>
{'<p class="tipb">May nakatakdang taas: ' + '; '.join(x for x in [(f'Central Luzon, {P(_n3next[1])} sa {D(_n3next[0], False)}' if _n3next else ''), (f'Cordillera, {P(_carnext[1])} sa {D(_carnext[0], False)}' if _carnext else '')] if x) + '. Itaas ang sahod sa petsang iyon kung mas mababa pa rito.</p>' if (_n3next or _carnext) else ''}
{{CTA}}
<h2 id="alin">Aling rehiyon ang susundin</h2>
<p>Ang rehiyon kung saan nagtatrabaho ang kasambahay, ibig sabihin kung nasaan ang bahay mo. Hindi ang probinsyang pinanggalingan niya. Kung taga-Samar siya at sa Quezon City nagtatrabaho, minimum ng Metro Manila ang susundin.</p>
<h2 id="kulang">Kung kulang ang ibinibigay mo</h2>
<ul>
<li>Itaas agad ang sahod sa minimum, mula sa petsang nagkabisa ang wage order.</li>
<li>Bayaran ang kulang sa mga nakaraang buwan. Puwede itong singilin ng kasambahay sa DOLE.</li>
<li>I-update ang kontrata at ang hulog sa SSS, PhilHealth at Pag-IBIG, dahil nakabatay ang mga ito sa sahod.</li>
</ul>
<h2 id="dagdag">Bukod pa sa sahod</h2>
<p>Ang minimum ay cash na sahod. Hindi kasama rito, at hindi puwedeng ibawas, ang pagkain, tirahan at tulong-medikal. Dagdag pa sa gastos mo ang ambag ng employer sa <a href="/guides/sss-philhealth-pag-ibig-ng-kasambahay/">SSS, PhilHealth at Pag-IBIG</a> at ang 13th month pay.</p>''',
  'faq': [('Magkano ang minimum na sahod ng kasambahay sa Metro Manila?', f'{P(_w)} kada buwan mula {D(_ncr[0], False)}, para sa stay-in at stay-out.'),
          ('Pareho ba ang minimum ng stay-in at stay-out?', 'Oo. Iisang buwanang minimum ang itinatakda ng wage order para sa kasambahay, stay-in man o stay-out.'),
          ('Gaano kadalas nagbabago ang minimum?', 'Walang takdang iskedyul. Nagbabago ito kapag naglabas ng bagong wage order ang wage board ng rehiyon, kadalasan isang beses kada taon. Tingnan ang nwpc.dole.gov.ph bago umasa sa isang halaga.')]},
 'en': {'title': 'Kasambahay minimum wage in every region',
  'seo': 'Kasambahay minimum wage by region',
  'desc': f'A table of the monthly minimum wage for a kasambahay in every region: {P(_w)} in Metro Manila, {P(_lowest)} to {P(_highest)} across the country, with the increases already scheduled.',
  'lede': f'There is no single national minimum. Each regional wage board sets its own, and today it runs from {P(_lowest)} to {P(_highest)} a month.',
  'toc': [('talaan', 'Table'), ('alin', 'Which region applies'), ('kulang', 'If you are paying less'), ('dagdag', 'On top of the wage')],
  'cta': 'Choose your region in Kasama and it tells you when a wage is below the minimum, or when an increase is coming.',
  'body': f'''<h2 id="talaan">Table (checked on {D(DATE, True)})</h2>
{minw_table(True)}
<p>The amount is the same for stay-in and stay-out workers. Where a region has two amounts, the higher one applies in cities and first class municipalities.</p>
{'<p class="tipb">Increases already scheduled: ' + '; '.join(x for x in [(f'Central Luzon, {P(_n3next[1])} on {D(_n3next[0], True)}' if _n3next else ''), (f'Cordillera, {P(_carnext[1])} on {D(_carnext[0], True)}' if _carnext else '')] if x) + '. Raise the wage on that date if it is still below this.</p>' if (_n3next or _carnext) else ''}
{{CTA}}
<h2 id="alin">Which region applies</h2>
<p>The region where the kasambahay works, meaning where your house is. Not the province the worker comes from. A worker from Samar who works in Quezon City gets the Metro Manila minimum.</p>
<h2 id="kulang">If you are paying less</h2>
<ul>
<li>Raise the wage to the minimum at once, counted from the date the wage order took effect.</li>
<li>Pay the shortfall for past months. The kasambahay may claim it through DOLE.</li>
<li>Update the contract and the SSS, PhilHealth and Pag-IBIG payments, because they are based on the wage.</li>
</ul>
<h2 id="dagdag">On top of the wage</h2>
<p>The minimum is the cash wage. Meals, lodging and medical help are not part of it and may not be deducted. Your cost also includes the employer share in <a href="/guides/en/kasambahay-sss-philhealth-pag-ibig-contributions/">SSS, PhilHealth and Pag-IBIG</a> and the 13th month pay.</p>''',
  'faq': [('How much is the kasambahay minimum wage in Metro Manila?', f'{P(_w)} a month since {D(_ncr[0], True)}, for stay-in and stay-out workers alike.'),
          ('Is the minimum the same for stay-in and stay-out?', 'Yes. A wage order sets one monthly minimum for a kasambahay, whether stay-in or stay-out.'),
          ('How often does the minimum change?', 'There is no fixed schedule. It changes when a regional wage board issues a new wage order, usually about once a year. Check nwpc.dole.gov.ph before relying on a figure.')]}},
# ------------------------------------------------------------------ 4
{'tl_slug': 'kontrata-ng-kasambahay', 'en_slug': 'kasambahay-employment-contract', 'ic': '📝', 'cta_hash': '#kontrata',
 'refs': ['ra10361', 'bwsc', 'lawphil'],
 'tl': {'title': 'Kontrata ng kasambahay: ano ang dapat nakasulat, at ano ang gagawin bago siya magsimula',
  'seo': 'Kontrata ng kasambahay: ano ang dapat nakasulat',
  'desc': 'Ano ang dapat laman ng kontrata ng kasambahay ayon sa Batas Kasambahay, anong dokumento ang puwedeng hingin, ilang taon ang puwedeng kunin, at paano siya irerehistro sa barangay.',
  'lede': 'Kailangan ng nakasulat na kontrata bago magsimula ang kasambahay. Dapat nasa wikang naiintindihan ninyong dalawa, at may kopya siya.',
  'toc': [('laman', 'Ano ang dapat nakasulat'), ('bago', 'Bago siya magsimula'), ('edad', 'Edad'), ('barangay', 'Rehistro sa barangay'), ('gawa', 'Paano gumawa')],
  'cta': 'May Kontrata sa Paglilingkod ang Kasama na napupunan na ng pangalan, sahod at petsa. I-print o kopyahin, Tagalog o English.',
  'body': '''<h2 id="laman">Ano ang dapat nakasulat (Seksyon 11)</h2>
<ol>
<li>Mga tungkulin at gawain</li>
<li>Tagal ng kontrata</li>
<li>Sahod</li>
<li>Mga kaltas na pinapayagan</li>
<li>Oras ng trabaho at dagdag na bayad kapag lumampas</li>
<li>Araw ng pahinga at mga leave</li>
<li>Pagkain, tirahan at tulong-medikal</li>
<li>Kasunduan tungkol sa gastos sa pagpunta, kung mayroon</li>
<li>Kasunduan tungkol sa utang, kung mayroon</li>
<li>Paano wawakasan ang kontrata</li>
<li>Iba pang kasunduang ayon sa batas</li>
</ol>
<p>May libreng model contract ang DOLE. Puwede mo itong gamitin, o ang sarili mong kontrata basta kumpleto ang nasa itaas.</p>
{CTA}
<h2 id="bago">Bago siya magsimula (Seksyon 12)</h2>
<p>Puwede mong hingin ang mga ito, pero <b>ikaw o ang agency ang sasagot ng gastos</b>, hindi ang kasambahay:</p>
<ul>
<li>Medical o health certificate mula sa health officer ng lokal na pamahalaan</li>
<li>Barangay at police clearance</li>
<li>NBI clearance</li>
<li>Birth certificate o ibang katibayan ng edad</li>
</ul>
<p>Sagot din ng employer ang gastos sa pagpunta ng kasambahay mula sa pinanggalingan niya, at bawal singilin siya ng recruitment o finder's fee.</p>
<h2 id="edad">Edad</h2>
<p class="warn">Bawal kumuha ng kasambahay na wala pang 15 taong gulang. Ang 15 hanggang wala pang 18 ay puwede pero may dagdag na proteksyon bilang working child: buong minimum na sahod at lahat ng benepisyo, at sakop pa rin ng mga batas na nagpoprotekta sa bata.</p>
<h2 id="barangay">Rehistro sa barangay (Seksyon 17)</h2>
<p>Irehistro ang kasambahay sa Registry of Domestic Workers ng barangay kung saan ka nakatira. Dalhin ang kopya ng kontrata.</p>
<h2 id="gawa">Paano gumawa ng kontrata sa Kasama</h2>
<ol>
<li>Sa <b>Tao</b>, ilagay ang pangalan, trabaho, petsa ng pagsisimula at sahod ng kasambahay.</li>
<li>Sa <b>Kontrata</b>, punan ang address niya, mga gawain, tagal, araw ng sahod at araw ng pahinga.</li>
<li>I-print nang tatlong kopya at pirmahan ninyong dalawa, kasama ang dalawang saksi.</li>
</ol>
<p class="tipb">Kapag nagbago ang sahod o ang usapan, gumawa ng bagong kontrata o nakasulat na dagdag na pirmado ninyong dalawa.</p>''',
  'faq': [('Kailangan bang notaryado ang kontrata ng kasambahay?', 'Hindi ito hinihingi ng Batas Kasambahay. Ang hinihingi ay nakasulat ito, nasa wikang naiintindihan ng dalawang panig, pirmado bago magsimula ang serbisyo, at may kopya ang kasambahay.'),
          ('Puwede bang English ang kontrata?', 'Puwede kung naiintindihan ito ng kasambahay. Ang batas ay humihingi ng wika o diyalektong naiintindihan ng employer at ng kasambahay.'),
          ('Sino ang magbabayad ng NBI clearance at medical ng kasambahay?', 'Ang employer, o ang private employment agency kung doon siya kinuha. Hindi puwedeng singilin sa kasambahay ang gastos sa mga pre-employment requirement.')]},
 'en': {'title': 'Kasambahay employment contract: what it must say, and what to do before work starts',
  'seo': 'Kasambahay employment contract: what it must say',
  'desc': 'What a kasambahay contract must contain under the Batas Kasambahay, which documents you may ask for, the minimum age, and how to register the worker with the barangay.',
  'lede': 'A written contract is required before a kasambahay starts work. It must be in a language both of you understand, and the worker keeps a copy.',
  'toc': [('laman', 'What it must say'), ('bago', 'Before work starts'), ('edad', 'Age'), ('barangay', 'Barangay registration'), ('gawa', 'How to make one')],
  'cta': 'Kasama has an employment contract already filled in with the name, wage and dates. Print or copy it, in Tagalog or English.',
  'body': '''<h2 id="laman">What it must say (Section 11)</h2>
<ol>
<li>Duties and responsibilities</li>
<li>Period of employment</li>
<li>Compensation</li>
<li>Authorized deductions</li>
<li>Hours of work and proportionate additional pay</li>
<li>Rest days and allowable leaves</li>
<li>Board, lodging and medical attention</li>
<li>Agreements on deployment expenses, if any</li>
<li>Loan agreement, if any</li>
<li>Termination of employment</li>
<li>Any other lawful condition agreed by both parties</li>
</ol>
<p>DOLE provides a model contract free of charge. You may use it, or your own contract as long as it covers everything above.</p>
{CTA}
<h2 id="bago">Before work starts (Section 12)</h2>
<p>You may ask for these, but <b>you or the agency pay for them</b>, not the kasambahay:</p>
<ul>
<li>A medical or health certificate from a local government health officer</li>
<li>Barangay and police clearances</li>
<li>NBI clearance</li>
<li>A birth certificate or other proof of age</li>
</ul>
<p>The employer also pays the cost of bringing the worker from the place of origin, and no recruitment or finder's fee may be charged to the worker.</p>
<h2 id="edad">Age</h2>
<p class="warn">It is unlawful to employ a kasambahay below 15 years old. Those aged 15 to below 18 may work but have added protection as working children: the full minimum wage and every benefit, and child-protection laws still apply.</p>
<h2 id="barangay">Barangay registration (Section 17)</h2>
<p>Register the kasambahay in the Registry of Domestic Workers of the barangay where you live. Bring a copy of the contract.</p>
<h2 id="gawa">How to make the contract in Kasama</h2>
<ol>
<li>Under <b>People</b>, enter the worker's name, job, start date and wage.</li>
<li>Under <b>Contract</b>, fill in the worker's address, the duties, the term, the payday and the rest day.</li>
<li>Print three copies and sign them, both of you, with two witnesses.</li>
</ol>
<p class="tipb">When the wage or the arrangement changes, make a new contract or a written addendum signed by both of you.</p>''',
  'faq': [('Does a kasambahay contract need to be notarized?', 'The Batas Kasambahay does not require it. What it requires is that the contract is written, in a language both parties understand, signed before service starts, and that the kasambahay has a copy.'),
          ('Can the contract be in English?', 'Yes, if the kasambahay understands it. The law asks for a language or dialect understood by both the employer and the worker.'),
          ('Who pays for the NBI clearance and medical exam?', 'The employer, or the private employment agency if the worker came through one. The cost of pre-employment requirements may not be charged to the kasambahay.')]}},
# ------------------------------------------------------------------ 5
{'tl_slug': 'pag-alis-ng-kasambahay-huling-sahod', 'en_slug': 'kasambahay-final-pay-and-termination', 'ic': '🚪', 'cta_hash': '#tao',
 'refs': ['ra10361', 'bwsc', 'la21', 'la06', 'sss_hr', 'ph16', 'lawphil'],
 'tl': {'title': 'Pag-alis ng kasambahay: abiso, huling sahod, 13th month pay at katibayan ng paglilingkod',
  'seo': 'Pag-alis ng kasambahay: huling sahod at 13th month pay',
  'desc': 'Ano ang dapat ibigay kapag umalis o pinaalis ang kasambahay: hindi pa bayad na sahod, 13th month pay hanggang sa huling araw, 15 araw na bayad-pinsala kung walang makatarungang dahilan, at katibayan ng paglilingkod.',
  'lede': 'Umalis man siya o pinaalis mo, may huling bayad na dapat kuwentahin. Narito kung ano ang kasama, ano ang hindi, at ano ang sinasabi ng Batas Kasambahay tungkol sa abiso at dahilan.',
  'toc': [('abiso', 'Abiso at dahilan'), ('bayad', 'Ano ang kasama sa huling bayad'), ('halimbawa', 'Halimbawa'), ('katibayan', 'Katibayan ng paglilingkod'), ('ahensya', 'SSS, PhilHealth at Pag-IBIG'), ('negosyo', 'Kung empleyado ng negosyo')],
  'cta': 'Sa Kasama, pindutin ang "Aalis na o umalis na" sa pangalan niya, ilagay ang huling araw, at lalabas ang huling bayad at ang katibayan ng paglilingkod na puwedeng i-print.',
  'body': f'''<h2 id="abiso">Abiso at dahilan (Seksyon 32 hanggang 34)</h2>
<ul>
<li><b>Walang takdang tagal ang kontrata:</b> puwedeng wakasan ng alinmang panig basta may abiso limang (5) araw bago ang pag-alis o pagpapaalis.</li>
<li><b>May takdang tagal ang kontrata:</b> hindi puwedeng wakasan nang maaga maliban kung may makatarungang dahilan, o kung pareho kayong sang-ayon.</li>
</ul>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>Puwedeng umalis ang kasambahay kapag (Sek. 33)</th><th>Puwedeng paalisin ng employer kapag (Sek. 34)</th></tr></thead><tbody>
<tr><td>Minura o inabuso siya sa salita o damdamin</td><td>Masamang asal o sadyang pagsuway sa makatwirang utos</td></tr>
<tr><td>Hindi makataong trato, kasama ang pananakit</td><td>Labis o paulit-ulit na kapabayaan sa trabaho</td></tr>
<tr><td>Krimen laban sa kanya ng employer o ng kasama nito sa bahay</td><td>Pandaraya o sadyang paglabag sa tiwala</td></tr>
<tr><td>Paglabag ng employer sa kontrata o sa batas</td><td>Krimen laban sa employer o sa pamilya nito</td></tr>
<tr><td>Sakit na makakasama sa kalusugan</td><td>Paglabag ng kasambahay sa kontrata o sa batas; sakit na makakasama sa kalusugan</td></tr>
</tbody></table></div>
<h2 id="bayad">Ano ang kasama sa huling bayad</h2>
<ol>
<li><b>Sahod na hindi pa nababayaran,</b> hanggang sa huling araw ng trabaho. Bawal ipitin ang sahod.</li>
<li><b>13th month pay hanggang sa huling araw:</b> kabuuang basic na sahod sa taon, hinati sa 12, kung nakapagserbisyo siya nang hindi bababa sa isang buwan.</li>
<li><b>Kung pinaalis nang walang makatarungang dahilan:</b> dagdag na bayad-pinsala na katumbas ng 15 araw na sahod.</li>
</ol>
<p><b>Hindi kasama:</b> ang hindi nagamit na leave. Hindi ito napapalitan ng pera at hindi nadadala sa susunod na taon (Seksyon 29).</p>
<p class="warn">Kung ang kasambahay ang umalis nang walang makatarungang dahilan, pinapayagan ng Seksyon 32 na hindi na ibigay ang hindi pa bayad na sahod na hindi hihigit sa 15 araw. Kung nangyari ito sa loob ng anim na buwan mula nang kunin siya, puwede ring bawiin ng employer ang ginastos sa pagpunta niya. Pinapayagan ito, hindi sapilitan.</p>
{{CTA}}
<h2 id="halimbawa">Halimbawa</h2>
<p>Nagsimula noong Marso 2, 2026 sa {P(_w)} kada buwan. Nagpaalam nang may abiso, at Setyembre 15, 2026 ang huling araw. Bayad na ang sahod hanggang Agosto.</p>
<div class="tw" tabindex="0"><table class="t"><tbody>
<tr><td>Sahod sa Setyembre 1 hanggang 15: {P(_w)} × 15 ÷ 30</td><td class="n">{P(_sep)}</td></tr>
<tr><td>Bawas ang bahagi niya sa SSS, PhilHealth at Pag-IBIG</td><td class="n">− {P(_c['ee'])}</td></tr>
<tr><td><b>Sahod na hindi pa bayad</b></td><td class="n"><b>{P(_unpaid)}</b></td></tr>
<tr><td>Basic na sahod sa taon: Marso {P(_mar)} (30 sa 31 araw) + Abril hanggang Agosto {P(_w * 5)} + Setyembre {P(_sep)}</td><td class="n">{P(_mar + _w * 5 + _sep)}</td></tr>
<tr><td><b>13th month pay:</b> hinati sa 12</td><td class="n"><b>{P(_th)}</b></td></tr>
<tr><td><b>Kabuuang huling bayad</b></td><td class="n"><b>{P(_unpaid + _th)}</b></td></tr>
</tbody></table></div>
<p>Kung pinaalis siya nang walang makatarungang dahilan, dagdag pa ang {P(_half)} (15 araw na sahod), kaya {P(_unpaid + _th + _half)} lahat.</p>
<h2 id="katibayan">Katibayan ng paglilingkod (Seksyon 35)</h2>
<p>Kapag humingi ang kasambahay, magbigay ng certificate of employment sa loob ng limang (5) araw. Nakasaad dito kung ano ang trabaho niya, gaano katagal siyang naglingkod, at kung paano siya nagtrabaho.</p>
<h2 id="ahensya">SSS, PhilHealth at Pag-IBIG</h2>
<p>Ihulog ang contributions hanggang sa huling buwan na nagtrabaho siya, at i-report sa tatlong ahensya na umalis na siya para hindi ka na singilin sa mga susunod na buwan. Sa kanya pa rin ang SSS, PhilHealth at Pag-IBIG number niya, at maitutuloy ito ng susunod niyang employer.</p>
<h2 id="negosyo">Kung empleyado ng maliit na negosyo</h2>
<p>Iba ang patakaran sa empleyado ng negosyo, na sakop ng Labor Code. Ayon sa DOLE Labor Advisory 06-20, dapat maibigay ang huling bayad sa loob ng <b>30 araw</b> mula sa pag-alis, at ang certificate of employment sa loob ng <b>3 araw</b> mula sa paghingi. Kasama sa huling bayad ang 13th month pay hanggang sa huling araw. Ang separation pay at ang bayad sa hindi nagamit na leave ay depende sa dahilan ng pag-alis at sa patakaran ng kumpanya.</p>''',
  'faq': [('Ilang araw ang abiso bago umalis o paalisin ang kasambahay?', 'Limang araw, kung walang takdang tagal ang kontrata. Kung may takdang tagal, hindi ito puwedeng wakasan nang maaga maliban kung may makatarungang dahilan sa ilalim ng Seksyon 33 o 34, o kung sang-ayon ang dalawang panig.'),
          ('May 13th month pay pa ba ang kasambahay na umalis sa gitna ng taon?', 'Mayroon, kung nakapagserbisyo siya nang hindi bababa sa isang buwan. Katumbas ito ng kabuuang basic na sahod niya sa taong iyon hanggang sa huling araw, hinati sa 12.'),
          ('Puwede bang hindi ibigay ang huling sahod dahil umalis siya nang walang paalam?', 'Bawal ipitin ang sahod. Ang pinapayagan lang ng Seksyon 32, kapag umalis ang kasambahay nang walang makatarungang dahilan, ay hindi ibigay ang hindi pa bayad na sahod na hindi hihigit sa 15 araw.')]},
 'en': {'title': 'When a kasambahay leaves: notice, final pay, 13th month pay and certificate of employment',
  'seo': 'When a kasambahay leaves: final pay and 13th month',
  'desc': 'What is due when a kasambahay leaves or is dismissed: unpaid wages, 13th month pay up to the last day, a 15-day indemnity when there is no just cause, and a certificate of employment.',
  'lede': 'Whether the worker leaves or you let the worker go, there is a final pay to work out. Here is what goes into it, what does not, and what the Batas Kasambahay says about notice and causes.',
  'toc': [('abiso', 'Notice and causes'), ('bayad', 'What goes into the final pay'), ('halimbawa', 'Worked example'), ('katibayan', 'Certificate of employment'), ('ahensya', 'SSS, PhilHealth and Pag-IBIG'), ('negosyo', 'For a business employee')],
  'cta': 'In Kasama, press "Leaving or has left" on the person, enter the last day, and the final pay and a printable certificate of employment appear.',
  'body': f'''<h2 id="abiso">Notice and causes (Sections 32 to 34)</h2>
<ul>
<li><b>A contract with no fixed term:</b> either party may end it by giving notice five (5) days before leaving or dismissal.</li>
<li><b>A contract with a fixed term:</b> it may not be ended early except for a just cause, or when both of you agree.</li>
</ul>
<div class="tw" tabindex="0"><table class="t"><thead><tr><th>The kasambahay may leave for (Sec. 33)</th><th>The employer may dismiss for (Sec. 34)</th></tr></thead><tbody>
<tr><td>Verbal or emotional abuse</td><td>Misconduct or willful disobedience of a lawful order</td></tr>
<tr><td>Inhuman treatment, including physical abuse</td><td>Gross or habitual neglect or inefficiency</td></tr>
<tr><td>A crime against the worker by the employer or a household member</td><td>Fraud or willful breach of trust</td></tr>
<tr><td>The employer's violation of the contract or the law</td><td>A crime against the employer or the employer's family</td></tr>
<tr><td>A disease prejudicial to health</td><td>The worker's violation of the contract or the law; a disease prejudicial to health</td></tr>
</tbody></table></div>
<h2 id="bayad">What goes into the final pay</h2>
<ol>
<li><b>Wages not yet paid,</b> up to the last day of work. Wages may not be withheld.</li>
<li><b>13th month pay up to the last day:</b> total basic wage for the year, divided by 12, if the worker has served at least one month.</li>
<li><b>If dismissed without a just cause:</b> an added indemnity equal to 15 days of wages.</li>
</ol>
<p><b>Not included:</b> unused leave. It is not convertible to cash and does not carry over to the next year (Section 29).</p>
<p class="warn">If it is the kasambahay who leaves without a justifiable reason, Section 32 allows the employer not to pay unpaid wages of up to 15 days. If this happens within six months of hiring, the employer may also recover the deployment expenses. This is allowed, not required.</p>
{{CTA}}
<h2 id="halimbawa">Worked example</h2>
<p>Started on March 2, 2026 at {P(_w)} a month. Gave notice, and the last day is September 15, 2026. Wages are paid up to August.</p>
<div class="tw" tabindex="0"><table class="t"><tbody>
<tr><td>Wage for September 1 to 15: {P(_w)} × 15 ÷ 30</td><td class="n">{P(_sep)}</td></tr>
<tr><td>Less the worker's share in SSS, PhilHealth and Pag-IBIG</td><td class="n">− {P(_c['ee'])}</td></tr>
<tr><td><b>Wages not yet paid</b></td><td class="n"><b>{P(_unpaid)}</b></td></tr>
<tr><td>Basic wage for the year: March {P(_mar)} (30 of 31 days) + April to August {P(_w * 5)} + September {P(_sep)}</td><td class="n">{P(_mar + _w * 5 + _sep)}</td></tr>
<tr><td><b>13th month pay:</b> divided by 12</td><td class="n"><b>{P(_th)}</b></td></tr>
<tr><td><b>Total final pay</b></td><td class="n"><b>{P(_unpaid + _th)}</b></td></tr>
</tbody></table></div>
<p>If the worker was dismissed without a just cause, add {P(_half)} (15 days of wages), for {P(_unpaid + _th + _half)} in all.</p>
<h2 id="katibayan">Certificate of employment (Section 35)</h2>
<p>When the kasambahay asks for one, issue a certificate of employment within five (5) days. It states the nature of the work, how long the worker served, and the work performance.</p>
<h2 id="ahensya">SSS, PhilHealth and Pag-IBIG</h2>
<p>Remit contributions up to the last month worked, and report the separation to the three agencies so that you are not billed for later months. The SSS, PhilHealth and Pag-IBIG numbers stay with the worker, and the next employer continues them.</p>
<h2 id="negosyo">For an employee of a small business</h2>
<p>The rules differ for a business employee, who is covered by the Labor Code. Under DOLE Labor Advisory 06-20, final pay must be released within <b>30 days</b> of separation, and a certificate of employment within <b>3 days</b> of a request. Final pay includes 13th month pay up to the last day. Separation pay and pay for unused leave depend on the reason for leaving and on company policy.</p>''',
  'faq': [('How many days of notice before a kasambahay leaves or is let go?', 'Five days, if the contract has no fixed term. If it has a fixed term, it may not be ended early except for a just cause under Section 33 or 34, or when both parties agree.'),
          ('Does a kasambahay who leaves mid-year still get 13th month pay?', 'Yes, if the worker has served at least one month. It equals the total basic wage for that year up to the last day, divided by 12.'),
          ('Can I withhold the last wage because the worker left without notice?', 'Wages may not be withheld. What Section 32 allows, when a kasambahay leaves without a justifiable reason, is not paying unpaid wages of up to 15 days.')]}},
]
