# Loan rates used on Dunong Asenso

Every number Hiram uses lives in `hiram/rates.js`; every payroll number Sahod uses lives in `sahod/rates.js`. The guides repeat some of them in text.
When a rate changes, update `hiram/rates.js`, then every page listed for that rate, then the
generator content if you use it, update the expected numbers in `tests/test_hiram.py` and `tests/test_sahod.py` (it pins each rate to worked examples, so a rate change makes it fail on purpose), and set `checked` in `hiram/rates.js` / `sahod/rates.js` and "Updated"/"Checked on" dates on changed pages.

Last full check: 2026-12-13

The guide `saan-pinakamura-mangutang` (and its English version) has a table of estimated true monthly rates (about 0.5%, 0.6–0.7%, 0.75%, 1.5%, up to 3%, up to 12%, about 20%). Recompute it in Hiram's Compare tab (/hiram/#compare) if any of these rates change.

| Rate | Current value | Official source to check | Also written in |
|---|---|---|---|
| SEC cap, small online loans (≤ ₱10,000, ≤ 4 months) | 6%/month nominal, 12%/month effective, 5%/month penalty, total ≤ 100% of principal (SEC MC 14 s.2025, from 2026-04-01) | sec.gov.ph (memorandum circulars, Lending Companies section) | guides `tunay-na-interes-ng-online-loan`, `true-cost-of-online-loans`, `paano-malaman-kung-legit-ang-online-lending-app`, `how-to-check-if-an-online-lending-app-is-legit`, `paano-makaalis-sa-utang-sa-online-loan`, `how-to-get-out-of-online-loan-debt`, `pag-ibig-multi-purpose-loan(-guide)`, `calamity-loan-sss-at-pag-ibig`, `sss-and-pag-ibig-calamity-loan-guide`; Hiram FAQ, `saan-pinakamura-mangutang`, `cheapest-way-to-borrow-money-philippines` (rate table) |
| SSS Salary Loan | 8%/year (10% after penalty condonation in past 5 yrs), 1% service fee, advance interest, 24 months, 36/72 contributions, MSC counted ₱5,000–₱20,000 (Circular 2025-004) | https://www.sss.gov.ph/salary-loan/ | guides `sss-salary-loan`, `sss-salary-loan-guide`, `pag-ibig-multi-purpose-loan(-guide)` (comparison), `saan-pinakamura-mangutang`, `cheapest-way-to-borrow-money-philippines` (rate table) |
| SSS Calamity Loan | 7%/year (10% after condonation), 1% fee, advance interest, 24 months, 36 contributions, 1 month's MSC (Circular 2025-006) | https://www.sss.gov.ph/calamity-loan/ | guides `calamity-loan-sss-at-pag-ibig`, `sss-and-pag-ibig-calamity-loan-guide`, `saan-pinakamura-mangutang`, `cheapest-way-to-borrow-money-philippines` (rate table) |
| Pag-IBIG Multi-Purpose Loan | 1.4583%/month diminishing (~17.5%/yr), up to 90% of TAV, 12 monthly savings, 12/24/36 months, 2-month grace (Circular 469) | https://www.pagibigfund.gov.ph/multipurposeloan.html and Pag-IBIG news releases | guides `pag-ibig-multi-purpose-loan`, `pag-ibig-multi-purpose-loan-guide`, `sss-salary-loan(-guide)` (comparison), `saan-pinakamura-mangutang`, `cheapest-way-to-borrow-money-philippines` (rate table) |
| Pag-IBIG Calamity Loan | 5.95%/year, up to 90% of savings, up to 3 years, 3-month grace, file within 90 days of declaration | https://www.pagibigfund.gov.ph/calamityloan.html and Pag-IBIG news releases | guides `calamity-loan-sss-at-pag-ibig`, `sss-and-pag-ibig-calamity-loan-guide`, `saan-pinakamura-mangutang`, `cheapest-way-to-borrow-money-philippines` (rate table) |
| SSS Regular SS max MSC for benefits | ₱20,000 | https://www.sss.gov.ph/sss-contribution-table/ | SSS guides |
| SSS Emergency Loan Program | 7%/year, 6-month moratorium then 24 months, 18 contributions (50% of MSC) or 36 (100%), opens only during a declared state of national calamity/emergency (Circular 2026-003); news says open until 2027-04-30 | https://www.sss.gov.ph/sss-emergency-loan-program/ | guides `saan-pinakamura-mangutang`, `cheapest-way-to-borrow-money-philippines`, and the government loan guides below (not in Hiram yet) |
| BSP credit card cap | 3%/month (36%/yr) on unpaid balance, cash advance fee ≤ ₱300, installment add-on ≤ 1.5%/month (BSP Circular 1242, s. 2026) | bsp.gov.ph (circulars) | guides `saan-pinakamura-mangutang`, `cheapest-way-to-borrow-money-philippines` |


## Government loan guides (guides only; built by `tools/guides/gob_gen.py`)

Text lives in `tools/guides/gob_*.py`, references in `gob_refs.py`. After a change, run `python3 tools/guides/gob_gen.py .`
(and `node tools/guides/gob_docx.js .` if a letter or the business plan changed), then revert unrelated pages the Dunong bar step touched.
Pages (TL / EN): hub `lahat-ng-pautang-ng-gobyerno-2026` / `government-loans-philippines-2026` repeats most rates below, so update it too.
Last full check: 2026-12-21

| Rate | Current value | Source to check | Written in |
|---|---|---|---|
| SSS LoanLite | ₱1,000–₱20,000, same rate as an initial Salary Loan (8%/yr), 15/30/60/90 days, 12 contributions; PFIs RCBC DiskarTech, UnionDigital (Landbank, UnionBank "coming") | https://www.sss.gov.ph/sss-loanlite/ | `gob_sss.py`, hub, checklist, `saan-pinakamura-mangutang` / `cheapest-way-...` (table row ~0.67%/month) |
| SSS Pension Loan | 10%/yr diminishing, 3/6/9/12× AMP, max ₱300,000 retiree / ₱150,000 survivor, 6/12/24 months, age ≤ 85 at end | https://www.sss.gov.ph/new-pension-loan-retiree/ | `gob_sss.py`, hub |
| SSS Conso Loan | penalty condonation, full or up to 60 months with 10% down | https://www.sss.gov.ph/sss-expanded-relief-programs/ | `gob_sss.py` |
| GSIS Ginhawa Go | ₱1,000–₱50,000, 6% (≥ 3 yrs premiums) / 7%, 30 days–24 months, GSIS Touch | GSIS news / DOF | `gob_gsis.py`, hub, `saan-pinakamura-mangutang` |
| GSIS MPL Flex | 6% / 7%, up to 15 years, up to 14× BMS (MOA agencies) | GSIS | `gob_gsis.py`, hub |
| GSIS Emergency Loan | up to ₱20,000 (₱40,000 with old balance), 6%, 36 months, 2-month grace, ₱655.56/month per ₱20,000; windows per calamity area | GSIS announcements | `gob_gsis.py`, hub, checklist |
| GSIS Pension Loan | up to 6× pension, max ₱500,000, 10%, 24 months (2021 details) | GSIS | `gob_gsis.py`, hub |
| GSIS Solar Energy Loan | up to ₱500,000, 5%/yr, 5 years, no fee | GSIS | `gob_gsis.py`, hub |
| Landbank PeER Loan | ₱100,000–₱300,000, 10%/yr, 1–3 years | https://www.landbank.com/landbank-pension-and-emergency-relief-loan-facility | `gob_gsis.py`, hub |
| Pag-IBIG housing | 3% (Expanded 4PH, 5 yrs + 5), income limits ₱47,856 NCR / ₱34,686 outside; promo 4.5% (to ₱4.9M) and 5.75% (to ₱10M) fixed 3 yrs, **apply by 2026-12-31**; regular 5.75% (1-yr) / 6.25% (3-yr); 24 savings; ₱10M max | https://www.pagibigfund.gov.ph/FAQ_HL.html and Pag-IBIG news | `gob_pagibig.py` (rate and payment tables), hub, checklist. **Check in January 2027 whether the promo was extended.** |
| Pag-IBIG SAFE Loan | closed 2026-09-08 | Pag-IBIG | hub, `gob_pagibig.py` |
| SB Corp P3 | ₱5,000–₱200,000, ≤ 2.5%/month all-in, no collateral | sbcorp.gov.ph | `gob_negosyo.py` (₱2,925 example), hub, business plan example in `gob_tpl_data.py` |
| SB Corp retail (ERF, BEF, FAF, WEF, OFW Negosyo Fund, MSME Business Fund) | see `gob_negosyo.py` table: 0% first 12 months then 1%/month (ERF, BEF, FAF); 1%/month (WEF, OFWNF, MBF); ₱30,000–₱20M | SB Corp Citizen's Charter, news | `gob_negosyo.py`, hub |
| DOST SETUP | 0%, refund in 3 years, 1-year grace, up to ~₱5M | DOST regional offices | `gob_negosyo.py`, hub |
| OWWA EDLP | ₱100,000–₱2M (₱5M groups), 7.5% fixed | landbank.com OFW Reintegration Program | `gob_negosyo.py`, hub |
| DA-ACPC | Agri-RECOVER ₱35,000 0%; SURE ₱25,000 0% + 3% fee; KAYA ≤ ₱500,000 0% (≤ 3.5% fee), 18–30; ANYO 0%, MSE ₱300k–₱15M; ANYO-Palay to 2028-12-31 | acpc.gov.ph | `gob_saka.py`, hub |
| Landbank AGRISENSO Plus | 3%–4% for SFF/ARBs (sources differ) | landbank.com | `gob_saka.py` |
| LGU programs (Muntinlupa, Parañaque, Pasig, QC, Manila, Valenzuela, Marikina) | see `gob_lgu.py` | city websites and news | `gob_lgu.py`, hub |

## Payroll rates (Sahod and Kasama, both from `sahod/rates.js`)

Kasama (`/kasama/`, for employers) has no rates of its own: it loads `sahod/rates.js`. Change a value there once and both apps change. After any change run `node tests/payroll_parity.mjs` and `tests/run_kasama.sh` (its expected numbers are written in plain Python in `tests/test_kasama.py`, so a real rate change fails on purpose there too).

Payroll rates last checked: 2026-12-23 (SSS, PhilHealth and Pag-IBIG had announced no change for 2027; DOLE Labor Advisory No. 21 s.2026 and the ₱90,000 cap confirmed; all 21 kasambahay minimum-wage rows match the NWPC list as of 2026-12-17). Remittance due dates used by Kasama: SSS last day of the following month, or of the month after the quarter for a household paying quarterly; PhilHealth on or before the 25th for a household employer (Circular 2015-016), by PEN last digit for others; Pag-IBIG by the first letter of the employer name, on the schedule in `pagibig.due` (corrected the same day: Circular 499-2026 moved the windows earlier from August 2026).

The five kasambahay guides (`paano-magpasahod-ng-kasambahay`, `sss-philhealth-pag-ibig-ng-kasambahay`, `minimum-wage-ng-kasambahay`, `kontrata-ng-kasambahay`, `pag-alis-ng-kasambahay-huling-sahod`, and their English versions) take every peso figure and the minimum-wage table from `sahod/rates.js`. After any payroll rate or wage-order change run `python3 tools/guides/kas_gen.py .` (then revert unrelated files the Dunong bar step touches). Their rules that are written as text, not computed: the Pag-IBIG remittance windows, the PhilHealth 25th, the SSS deadlines, the ₱10,000 to ₱40,000 fine, 5 days of notice, the 15-day indemnity, 30 days and 3 days under DOLE Labor Advisory 06-20.

To do in January 2027: the Sahod page and guides say "2026" in their titles and table headings (rates are unchanged, so only the labels), and `year` in `sahod/rates.js`. The 13th month deadline year now follows the calendar by itself.

| Rate | Current value | Official source to check | Also written in |
|---|---|---|---|
| SSS contributions | 15% of MSC (employee 5%, employer 10%), MSC ₱5,000–₱35,000 in ₱500 steps, MPF above ₱20,000, EC ₱10 below ₱15,000 MSC / ₱30 from ₱15,000 (Circular 2024-006, Jan 2025) | https://www.sss.gov.ph/?p=2292 and SSS circulars | guides `kaltas-sa-sahod`, `salary-deductions-and-take-home-pay`, `sss-philhealth-pag-ibig-contribution`, `sss-philhealth-pag-ibig-contributions-2026` (tables and examples); Sahod FAQ |
| PhilHealth premium | 5% of basic salary, floor ₱10,000, ceiling ₱100,000, 50/50 | philhealth.gov.ph advisories; PIA/PNA news | same guides as SSS; Sahod FAQ |
| Pag-IBIG contributions | employee 2% (1% if pay ≤ ₱1,500), employer 2%, max fund salary ₱10,000 (Circular 460) | pagibigfund.gov.ph; news | same guides as SSS; Sahod FAQ |
| Pag-IBIG remittance windows (`pagibig.due`, used by Kasama's due dates) | In the month after the period, by first letter of the registered employer name: A–F 1st–7th, G–N 5th–11th, O–Z, numbers and symbols 9th–15th (Pag-IBIG Circular 499-2026, in effect 2026-08-21; six-month transition to eSRS, over-the-counter until about 2027-02-21). Periods before August 2026 keep the HDMF Circular 275 windows (A–D 10–14, E–L 15–19, M–Q 20–24, R–Z 25–end) | pagibigfund.gov.ph circulars; PIA news | Kasama Dues tab note; kasambahay contributions guide (text) |
| BIR withholding tax on compensation | TRAIN table from Jan 1, 2023: ₱0 up to ₱20,833/month (₱250,000/yr), 15/20/25/30/35% | bir.gov.ph (withholding tax table, revenue regulations) | `kaltas-sa-sahod`, `salary-deductions-and-take-home-pay` (full table + examples); Sahod FAQ |
| 13th month pay | 1/12 of basic salary; deadline Dec 24 (DOLE Labor Advisory each year, No. 21 s.2026); tax-free up to ₱90,000 with other benefits (RA 10963) | dole.gov.ph advisories; Congress bills raising the ₱90,000 cap | `paano-kuwentahin-ang-13th-month-pay`, `how-to-compute-13th-month-pay`; Sahod FAQ; update `deadline` every year after DOLE's advisory (usually November) |
| Pag-IBIG MP2 dividend | 7.12% for 2025 (announced Feb 27, 2026); next declaration usually Feb–Mar | Pag-IBIG news releases (PNA, GMA, MB) | `pag-ibig-mp2`, `pag-ibig-mp2-savings-guide` (rate and ₱71,842 example); financial literacy guides from `tools/guides/pera_*.py` (MP2 vs others, where to put savings, inflation, scams; scenario tables in `pera_saan.py`); Sahod FAQ; `mp2.rate`, `rateYear`, `history` |
| Kasambahay rules (`kasambahay` block; used by Kasama and by Sahod's note) | employer pays every contribution when the monthly wage is under ₱5,000 (RA 10361 Sec. 30); kasambahay SSS table starts at MSC ₱1,000 (SSS Circular 2024-007); coverage mandatory after 1 month of service | sss.gov.ph circulars; dole.gov.ph (Batas Kasambahay) | Kasama's Guide tab and contract text (`kasama/app.js`) |
| Kasambahay monthly minimum wage per region (`kasambahay.minWage`, checked 2026-12-23) | NCR ₱7,800; Regions I ₱7,150, II ₱7,000, III ₱6,500 (₱7,500 from 2026-12-30), IV-A ₱7,500, IV-B ₱7,000, V ₱6,000, VI ₱7,000, VII ₱7,500, VIII ₱6,400/₱5,800, IX ₱6,000/₱5,500, X ₱6,500, XI ₱6,500, XII ₱6,450, Caraga ₱6,500, CAR ₱6,600 (₱7,000 from 2027-01-02), BARMM ₱5,500, Negros Occidental ₱7,000, Negros Oriental and Siquijor ₱7,500. **Taken mostly from a secondary source: confirm each against its wage order.** | nwpc.dole.gov.ph (wage orders for domestic workers) | Kasama only |
| NCR minimum wage (used as the example in the daily-to-monthly guide) | ₱755 non-agriculture, ₱718 agriculture and small retail/service/manufacturing, from Sep 26, 2026 (Wage Order NCR-28); NCR-27 (₱780 from Jan 20, 2027) is in court and not implemented | nwpc.dole.gov.ph (daily minimum wage rates, wage order matrix); dole.gov.ph news | `arawang-sahod-sa-buwanang-sahod`, `daily-rate-to-monthly-salary` (₱755 and ₱718 in the text, the conversion table rows, the take-home table and the ₱690.10 comparison) — recompute with daily × 313 ÷ 12 and Sahod's rules if it changes |


## SSS benefits (guides only; no calculator yet)

| Rule | Current value | Official source to check | Written in |
|---|---|---|---|
| SSS Maternity Benefit | 105/120/60 days; 3 contributions in 12 months before semester of contingency; 6 highest MSC ÷ 180 × days; MSC counted up to ₱20,000 (RA 11210) | https://www.sss.gov.ph/maternity-benefit/ | guides `sss-maternity-benefit`, `sss-maternity-benefit-guide` (table of examples) |
| SSS Retirement Pension | ages 60/65; 120 contributions; formula ₱300 + 20% AMSC + 2% AMSC × (CYS − 10), or 40% AMSC, min ₱1,200/₱2,400; +₱1,000; Pension Reform Program +10%/yr 2025–2027 | https://www.sss.gov.ph/retirement-benefit/ and https://www.sss.gov.ph/?p=193071 | guides `sss-retirement-pension`, `sss-retirement-pension-guide` (formula, example, increases) |

Guide paths are `guides/<slug>/index.html` (Tagalog) and `guides/en/<slug>/index.html` (English).
