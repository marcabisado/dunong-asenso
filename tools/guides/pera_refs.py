# References and groups for the financial literacy guides (pera_gen.py).
# Government sources (.gov.ph and Pag-IBIG's own Virtual Pag-IBIG site) are listed first on each page.
GRP={
 'ipon':('Budget at ipon','Budget and savings'),
 'saan':('Saan ilalagay ang ipon','Where to put your savings'),
 'protek':('Proteksyon ng pera','Protecting your money'),
}
R={
 # Pag-IBIG MP2
 'mp2_faq':('Pag-IBIG Fund. MP2 Savings FAQ: who can join, ₱500 minimum, 5-year term, tax-free dividends, early withdrawal.','https://www.pagibigfund.gov.ph/FAQ_MP2.html'),
 'mp2_tc':('Pag-IBIG Fund (Virtual Pag-IBIG). MP2 Savings Terms and Conditions: pre-termination rules and the 50% dividend penalty.','https://www.pagibigfundservices.com/VirtualPagIBIG/MP2TermsAndConditions.aspx'),
 'pna_mp2_25':('Philippine News Agency (Feb. 2026). Pag-IBIG logs record dividends; MP2 dividend rate 7.12% for 2025.','https://www.pna.gov.ph/articles/1270003'),
 'pna_mp2_24':('Philippine News Agency (Feb. 2025). Pag-IBIG Fund dividends hit record in 2024; MP2 7.10%.','https://www.pna.gov.ph/articles/1245076'),
 'pna_mp2_23':('Philippine News Agency (Feb. 2024). Pag-IBIG dividend rates hit 6.55% for regular savings, 7.05% for MP2 (2023).','https://alpha.pna.gov.ph/articles/1219691'),
 # Deposits, tax
 'pdic':('PDIC. Q&A on the New Maximum Deposit Insurance Coverage: ₱1 million per depositor per bank from March 15, 2025; digital banks included.','https://www.pdic.gov.ph/files/ccd/Q&A%20on%20the%20New%20MDIC.pdf'),
 'pdic_scam':('ABS-CBN News (March 2025). P1 million bank insurance not for scam victims: PDIC.','https://abs-cbn.com/news/business/2025/3/14/p1-million-bank-insurance-not-for-scam-victims-pdic-1649'),
 'dof_cmepa':('Department of Finance (2025). CMEPA: tax on interest income equalized at 20%; long-term deposits made before July 1, 2025 keep the old rate until maturity.','https://www.dof.gov.ph/?p=48337'),
 'pwc_cmepa':('PwC Philippines (2025). CMEPA: a new era for investment taxation: uniform 20% final tax on interest.','https://www.pwc.com/ph/en/tax/tax-publications/taxwise-or-otherwise/2025/cmepa-a-new-era-for-investment-taxation.html'),
 'db_rates':('Pinoy Adventurista (November 2026). Digital bank interest rates compared: Salmon, Maya, GoTyme, MariBank, Tonik, UNO.','https://www.pinoyadventurista.com/2026/11/digital-bank-interest-rates-in-the-philippines-compared-salmon-maya-gotyme-seabank-tonik-uno.html'),
 'db_rates2':('MoneyHub PH (2026). Top digital banks in the Philippines: base and maximum savings rates and conditions.','https://moneyhubph.com/banking/digital-banks-2026'),
 'trad_rate':('PesoHub (2026). How to choose the best savings account: big traditional banks pay 0.0625% a year on regular savings.','https://pesohub.ph/blog/best-savings-account-philippines-2026/'),
 'tonik_td':('Manila Bulletin (Feb. 2026). Tonik time deposit rates: 6% for 6 months, 7% for 9 months, 8% for 12 months (promotional, subject to change).','https://mb.com.ph/2026/02/13/tonik-supercharges-time-deposit-offering-up-to-8-rates-no-strings-attached'),
 # Bonds
 'rtb32':('The Philippine Star (Sept. 2026). Government raises P84.9 billion from retail bonds: RTB 32, 2.5 years, 6.875% coupon paid quarterly.','https://philstar.com/business/2026/09/30/2559821/government-raises-p849-billion-retail-bonds'),
 'rtb32_dbp':('Daily Tribune (Oct. 2026). DBP invites investors to RTB 32: ₱5,000 minimum, quarterly interest, matures April 12, 2029.','https://tribune.net.ph/2026/10/05/dbp-invites-investors-to-rtb-32-offering'),
 'rtb32_mb':('Metrobank (2026). RTB 32 offer: coupon 6.875% subject to 20% final withholding tax; offer period Sept. 29 to Oct. 7, 2026.','https://www.metrobank.com.ph/articles/new-retail-treasury-bond-offer-2026'),
 'gbonds':('Department of Finance (Aug. 2025). Recto on RTB 31: GBonds lets verified users invest in government bonds from ₱500.','https://www.dof.gov.ph/?p=48682'),
 'fmetro_bonds':('First Metro Securities (2026). Latest government securities offers: older RTBs and T-bills bought and sold before maturity at market prices.','https://help.firstmetrosec.com.ph/hc/en-us/articles/45734264991513-Latest-Government-Securities-Offers'),
 # Inflation, rates
 'infl_nov':('The Philippine Star (Dec. 2026). Inflation slows to 7.4% in November (PSA); average 5.8% for January to November.','https://philstar.com/headlines/2026/12/05/2574682/inflation-slows-74-percent-november'),
 'infl_b30':('Context.ph (Dec. 2026). Inflation eases to 7.4% in November; 9.1% for the bottom 30% of households.','https://context.ph/2026/12/04/inflation-eases-to-7-4-in-november-as-transport-costs-slow/'),
 'bsp_fcst':('GMA News (Oct. 2026). BSP hikes rates by 50 basis points; inflation forecast 6.1% for 2026 and 6.0% for 2027.','https://www.gmanetwork.com/news/money/economy/1006812/bsp-hikes-rates-by-50-basis-points-amid-expected-inflation-el-ni-o-effects/story/'),
 'infl_25':('The Philippine Star (Dec. 2025). Inflation slows to 1.5% in November 2025.','https://www.philstar.com/business/2025/12/05/2492087/inflation-slows-15-november-2025'),
 # PERA
 'ic_pera':('Insurance Commission. PERA FAQ: voluntary retirement savings, 5% tax credit on contributions, list of PERA administrators.','https://www.insurance.gov.ph/wp-content/uploads/2024/07/FAQ-PERA-as-of-28-Feb-2023.pdf'),
 'bsp_pera':('Bangko Sentral ng Pilipinas. PERA Frequently Asked Questions, including the "55 and 5" withdrawal rule.','https://www.bsp.gov.ph/Pages/InclusiveFinance/PERA_FAQs1.aspx'),
 'pera_limit':('The Philippine Star (March 2023). BSP raises ceiling for PERA contributions: ₱200,000 a year (₱400,000 for overseas Filipinos).','https://www.philstar.com/business/2023/03/07/2249748/bsp-raises-ceiling-pera-contributions'),
 'pera_rmc94':('PwC Philippines (Sept. 2026). RMC No. 94-2026: what the new guidelines mean for PERA savers (claiming the 5% tax credit).','https://www.pwc.com/ph/en/tax/tax-publications/taxwise-or-otherwise/2026/rmc-no-94-2026-what-the-new-guidelines-mean-for-retirement-savers.html'),
 'pera_online':('Manila Bulletin (March 2026). You can now open a PERA retirement account on GCash and banking apps.','https://mb.com.ph/2026/03/12/you-can-now-open-pera-retirement-account-on-gcash-banking-apps'),
 'pera_rmc91':('PwC Philippines (Aug. 2026). Tax Alert No. 43, RMC No. 91-2026: the 20% penalty on early PERA withdrawals.','https://www.pwc.com/ph/en/tax/tax-publications/tax-alerts/2026/tax-alert-43.html'),
 # UITF and stocks
 'bpi_uitf':('BPI Wealth (2025). BPI Balanced Fund minimum lowered to ₱1,000; UITFs are not deposits and not PDIC-insured.','https://www.bpi.com.ph/group/bpiwealth/news/important-advisory-reduction-of-bpi-balanced-fund-minimum'),
 'bdo_idx':('BDO. BDO Equity Index Fund fact sheet: tracks the PSEi; trust fee 1.00% a year; returns not guaranteed.','https://www.bdo.com.ph/business/trust-investments/peso-denominated-uitfs/bdo-equity-index-fund'),
 'gfunds':('GCash. GFunds (formerly GInvest) Terms and Conditions: funds offered by partner fund providers.','https://gcash.com/terms-and-conditions/gfunds-hc'),
 'kpmg_cmepa':('KPMG (Aug. 2025). CMEPA changes for individuals: tax on mutual fund and UITF redemptions, stock transaction tax.','https://assets.kpmg.com/content/dam/kpmgsites/xx/pdf/2025/08/fa25-150.pdf.coredownload.pdf'),
 # Scams and SEC
 'sec_check':('Securities and Exchange Commission. Check with SEC: verify a company\'s registration and secondary license.','https://checkwithsec.sec.gov.ph/disclaimer.html'),
 'sec_adv':('Securities and Exchange Commission. Advisories: a certificate of incorporation does not authorize investment-taking without a secondary license.','https://www.sec.gov.ph/category/advisories-2020/'),
 'sec_spoon':('Inquirer (2026). SEC flags Casa Spoonful\'s franchise co-ownership scheme promising guaranteed monthly returns.','https://business.inquirer.net/618258/sec-flags-casa-spoonfuls-investment-scheme'),
 'sec_10':('SunStar (2023). SEC warns public against 10 investment-taking entities, including an "online paluwagan".','https://www.sunstar.com.ph/cebu/local-news/sec-warns-public-against-10-investment-taking-entities'),
 'sec_crypto':('Inquirer (2020). SEC: a promise of very high returns with little or no risk should be flagged as a scam.','https://business.inquirer.net/294808/sec-flags-crypto-tech-investment-scams'),
 'afasa':('Republic Act No. 12010 (2024), Anti-Financial Account Scamming Act (AFASA). Full text on Lawphil.','https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html'),
 'afasa_senate':('Senate of the Philippines. Anti-Financial Account Scamming Act (AFASA) bill text: covers bank accounts and e-wallets.','https://legacy.senate.gov.ph/lisdata/4351440109!.pdf'),
 'afasa_reimb':('Manila Bulletin (July 2026). Banks may have to reimburse victims of online account fraud under AFASA.','https://mb.com.ph/2026/07/23/banks-now-forced-to-reimburse-victims-of-online-account-fraud'),
 'afasa_24h':('Divina Law (2025). Deep dive into AFASA: institutions should act within 24 to 48 hours of a report and may hold disputed funds.','https://www.divinalaw.com/dose-of-law/deep-dive-into-afasa-part-2/'),
 'cicc':('Cybercrime Investigation and Coordinating Center (CICC). Inter-Agency Response Center, hotline 1326.','https://cicc.gov.ph/'),
 'bsp_fined':('Bangko Sentral ng Pilipinas. Financial education and consumer protection campaigns.','https://www.bsp.gov.ph/Pages/InclusiveFinance/FinEdConsumerProtectionCampaigns.aspx'),
 'bsp_contact':('BDO (citing BSP). BSP consumer assistance: (02) 8708-7087, consumeraffairs@bsp.gov.ph, webchat at bsp.gov.ph.','https://bdo.com.ph/sites/default/files/pdf/PERA-ONLINE-infographic.pdf'),
 'scam_steps':('Respicio & Co. (2026). What to do if you have been scammed in the Philippines: bank, CICC 1326, PNP, NBI, BSP.','https://www.respicio.ph/commentaries/what-to-do-if-you-have-been-scammed-in-the-philippines'),
 # Insurance and PhilHealth
 'ic_freelook':('Insurance Commission (2019). Insurers must give a 15-day free-look period for health insurance policies longer than 6 months.','https://www.insurance.gov.ph/wp-content/uploads/2022/09/PR_IC-Orders-Insurers-to-Provide-Free-Look-Period-for-Health-Insurance-Policies.pdf'),
 'ic_home':('Insurance Commission. Official website: list of licensed insurers, HMOs and agents; consumer complaints.','https://www.insurance.gov.ph/'),
 'vul_cancel':('Respicio & Co. How to cancel an insurance policy and get a refund: older VULs return only the fund or surrender value.','https://www.respicio.ph/commentaries/how-to-cancel-an-insurance-policy-and-request-a-refund-in-the-philippines'),
 'bpi_terms':('BPI. Insurance terms you need to know: term life, VUL and whole life explained with examples.','https://www.bpi.com.ph/wealth/preferred/next/coaching/the-program/insurance-lingo-you-need-to-know'),
 'ph_yakap':('PhilHealth (May 2026). PhilHealth expands primary care access to over 33 million Filipinos through 4,287 YAKAP clinics.','https://www.philhealth.gov.ph/news/up/article/2026/news_6a0ab07d0e298.php'),
 'ph_ts05':('PhilHealth. Tamang Sagot on Circular 2026-0005: new case rates for maternal and gynecologic services; no payment in ward or basic accommodation.','https://www.philhealth.gov.ph/circulars/2026/TS-PC-2026-0005-Filipino.pdf'),
 'ph_yakap75':('Manila Bulletin (Feb. 2026). 75 free medicines and cancer screening now covered under expanded PhilHealth YAKAP.','https://mb.com.ph/2026/02/18/75-free-medicines-cancer-screening-now-covered-under-expanded-philhealth-yakap'),
 'ph_nbb':('Daily Tribune (Dec. 2026). DOH, PhilHealth expand primary care, medicine (GAMOT) and zero-billing coverage; No Balance Billing in basic or ward accommodation.','https://tribune.net.ph/2026/12/12/doh-philhealth-expand-primary-care-medicine-and-zero-billing-coverage'),
 'ph_20pct':('Daily Tribune (Nov. 2026). PhilHealth adds 20% to inpatient case rates for regular contributors from January 1, 2027.','https://tribune.net.ph/2026/11/24/philhealth-boosts-hospital-coverage-20'),
 'ph_50pct':('Daily Tribune (Feb. 2026). PhilHealth marks 31 years: case rates for about 9,000 packages raised 50% from January 1, 2025.','https://tribune.net.ph/2026/02/13/philhealth-marks-31-years-with-expanded-benefits'),
 'ph_solo':('Daily Tribune (Oct. 2026). PhilHealth Circular 2026-0015: solo parents and dependents covered, with No Co-payment / No Balance Billing.','https://tribune.net.ph/2026/10/01/solo-parents-dependents-get-philhealth-coverage'),
 # Budget, emergency fund, wages
 'bsp_ef':('CIMB Bank PH (2025). Ditch the "bahala na" mentality: the BSP recommends an emergency fund of three to six months of expenses.','https://www.cimbbank.com.ph/en/our-dna/newsroom/2025/ditch-the-bahala-na-mentality-and-be-ready-for-any-financial-emergency.html'),
 'wage_dole':('DOLE (Sept. 2026). Tolentino: P60 NCR wage hike in full effect today: ₱755 a day (Wage Order NCR-28).','https://dole.gov.ph/news/tolentino-p60-ncr-wage-hike-in-full-effect-today/'),
 'crown':('Crown Financial Ministries. Spending and budget guides: giving first, saving next, then living expenses.','https://www.crown.org/resources/spending-budget-guides/'),
 'mb_fined':('Metrobank. Why financial education matters: budget, debt, and an emergency fund of three to six months of expenses.','https://www.metrobank.com.ph/articles/learn/why-fin-ed-matters'),
}
EN_REF={}
