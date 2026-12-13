# Loan rates used on Dunong Asenso

Every number Hiram uses lives in `hiram/rates.js`. The guides repeat some of them in text.
When a rate changes, update `hiram/rates.js`, then every page listed for that rate, then the
generator content if you use it, and set `checked` in `hiram/rates.js` and "Updated"/"Checked on" dates on changed pages.

Last full check: 2026-12-13

| Rate | Current value | Official source to check | Also written in |
|---|---|---|---|
| SEC cap, small online loans (≤ ₱10,000, ≤ 4 months) | 6%/month nominal, 12%/month effective, 5%/month penalty, total ≤ 100% of principal (SEC MC 14 s.2025, from 2026-04-01) | sec.gov.ph (memorandum circulars, Lending Companies section) | guides `tunay-na-interes-ng-online-loan`, `true-cost-of-online-loans`, `paano-malaman-kung-legit-ang-online-lending-app`, `how-to-check-if-an-online-lending-app-is-legit`, `paano-makaalis-sa-utang-sa-online-loan`, `how-to-get-out-of-online-loan-debt`, `pag-ibig-multi-purpose-loan(-guide)`, `calamity-loan-sss-at-pag-ibig`, `sss-and-pag-ibig-calamity-loan-guide`; Hiram FAQ |
| SSS Salary Loan | 8%/year (10% after penalty condonation in past 5 yrs), 1% service fee, advance interest, 24 months, 36/72 contributions, MSC counted ₱5,000–₱20,000 (Circular 2025-004) | https://www.sss.gov.ph/salary-loan/ | guides `sss-salary-loan`, `sss-salary-loan-guide`, `pag-ibig-multi-purpose-loan(-guide)` (comparison) |
| SSS Calamity Loan | 7%/year (10% after condonation), 1% fee, advance interest, 24 months, 36 contributions, 1 month's MSC (Circular 2025-006) | https://www.sss.gov.ph/calamity-loan/ | guides `calamity-loan-sss-at-pag-ibig`, `sss-and-pag-ibig-calamity-loan-guide` |
| Pag-IBIG Multi-Purpose Loan | 1.4583%/month diminishing (~17.5%/yr), up to 90% of TAV, 12 monthly savings, 12/24/36 months, 2-month grace (Circular 469) | https://www.pagibigfund.gov.ph/multipurposeloan.html and Pag-IBIG news releases | guides `pag-ibig-multi-purpose-loan`, `pag-ibig-multi-purpose-loan-guide`, `sss-salary-loan(-guide)` (comparison) |
| Pag-IBIG Calamity Loan | 5.95%/year, up to 90% of savings, up to 3 years, 3-month grace, file within 90 days of declaration | https://www.pagibigfund.gov.ph/calamityloan.html and Pag-IBIG news releases | guides `calamity-loan-sss-at-pag-ibig`, `sss-and-pag-ibig-calamity-loan-guide` |
| SSS Regular SS max MSC for benefits | ₱20,000 | https://www.sss.gov.ph/sss-contribution-table/ | SSS guides |

Guide paths are `guides/<slug>/index.html` (Tagalog) and `guides/en/<slug>/index.html` (English).
