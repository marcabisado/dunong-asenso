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
| SSS Emergency Loan Program | 7%/year, 6-month moratorium then 24 months, 18 contributions (50% of MSC) or 36 (100%), opens only during a declared state of national calamity/emergency (Circular 2026-003); news says open until 2027-04-30 | https://www.sss.gov.ph/sss-emergency-loan-program/ | guides `saan-pinakamura-mangutang`, `cheapest-way-to-borrow-money-philippines` (not in Hiram yet) |
| BSP credit card cap | 3%/month (36%/yr) on unpaid balance, cash advance fee ≤ ₱300, installment add-on ≤ 1.5%/month (BSP Circular 1242, s. 2026) | bsp.gov.ph (circulars) | guides `saan-pinakamura-mangutang`, `cheapest-way-to-borrow-money-philippines` |


## Payroll rates (Sahod, `sahod/rates.js`)

| Rate | Current value | Official source to check | Also written in |
|---|---|---|---|
| SSS contributions | 15% of MSC (employee 5%, employer 10%), MSC ₱5,000–₱35,000 in ₱500 steps, MPF above ₱20,000, EC ₱10 below ₱15,000 MSC / ₱30 from ₱15,000 (Circular 2024-006, Jan 2025) | https://www.sss.gov.ph/?p=2292 and SSS circulars | guides `kaltas-sa-sahod`, `salary-deductions-and-take-home-pay`, `sss-philhealth-pag-ibig-contribution`, `sss-philhealth-pag-ibig-contributions-2026` (tables and examples); Sahod FAQ |
| PhilHealth premium | 5% of basic salary, floor ₱10,000, ceiling ₱100,000, 50/50 | philhealth.gov.ph advisories; PIA/PNA news | same guides as SSS; Sahod FAQ |
| Pag-IBIG contributions | employee 2% (1% if pay ≤ ₱1,500), employer 2%, max fund salary ₱10,000 (Circular 460) | pagibigfund.gov.ph; news | same guides as SSS; Sahod FAQ |
| BIR withholding tax on compensation | TRAIN table from Jan 1, 2023: ₱0 up to ₱20,833/month (₱250,000/yr), 15/20/25/30/35% | bir.gov.ph (withholding tax table, revenue regulations) | `kaltas-sa-sahod`, `salary-deductions-and-take-home-pay` (full table + examples); Sahod FAQ |
| 13th month pay | 1/12 of basic salary; deadline Dec 24 (DOLE Labor Advisory each year, No. 21 s.2026); tax-free up to ₱90,000 with other benefits (RA 10963) | dole.gov.ph advisories; Congress bills raising the ₱90,000 cap | `paano-kuwentahin-ang-13th-month-pay`, `how-to-compute-13th-month-pay`; Sahod FAQ; update `deadline` every year after DOLE's advisory (usually November) |
| Pag-IBIG MP2 dividend | 7.12% for 2025 (announced Feb 27, 2026); next declaration usually Feb–Mar | Pag-IBIG news releases (PNA, GMA, MB) | `pag-ibig-mp2`, `pag-ibig-mp2-savings-guide` (rate and ₱71,842 example); financial literacy guides from `tools/guides/pera_*.py` (MP2 vs others, where to put savings, inflation, scams; scenario tables in `pera_saan.py`); Sahod FAQ; `mp2.rate`, `rateYear`, `history` |
| NCR minimum wage (used as the example in the daily-to-monthly guide) | ₱755 non-agriculture, ₱718 agriculture and small retail/service/manufacturing, from Sep 26, 2026 (Wage Order NCR-28); NCR-27 (₱780 from Jan 20, 2027) is in court and not implemented | nwpc.dole.gov.ph (daily minimum wage rates, wage order matrix); dole.gov.ph news | `arawang-sahod-sa-buwanang-sahod`, `daily-rate-to-monthly-salary` (₱755 and ₱718 in the text, the conversion table rows, the take-home table and the ₱690.10 comparison) — recompute with daily × 313 ÷ 12 and Sahod's rules if it changes |


## SSS benefits (guides only; no calculator yet)

| Rule | Current value | Official source to check | Written in |
|---|---|---|---|
| SSS Maternity Benefit | 105/120/60 days; 3 contributions in 12 months before semester of contingency; 6 highest MSC ÷ 180 × days; MSC counted up to ₱20,000 (RA 11210) | https://www.sss.gov.ph/maternity-benefit/ | guides `sss-maternity-benefit`, `sss-maternity-benefit-guide` (table of examples) |
| SSS Retirement Pension | ages 60/65; 120 contributions; formula ₱300 + 20% AMSC + 2% AMSC × (CYS − 10), or 40% AMSC, min ₱1,200/₱2,400; +₱1,000; Pension Reform Program +10%/yr 2025–2027 | https://www.sss.gov.ph/retirement-benefit/ and https://www.sss.gov.ph/?p=193071 | guides `sss-retirement-pension`, `sss-retirement-pension-guide` (formula, example, increases) |

Guide paths are `guides/<slug>/index.html` (Tagalog) and `guides/en/<slug>/index.html` (English).
