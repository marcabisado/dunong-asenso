# Dunong Asenso

Free tools and guides for business, savings and money, for Filipinos.
Live at **https://asenso.dunong.org** · Part of [Dunong](https://dunong.org).

## Apps

| Path | App | What it does |
|---|---|---|
| `/tinda/` | **Tinda** (Beta) | Free POS for sari-sari stores, carinderias, online sellers and other small businesses: fast selling with change, cash/GCash/Maya, customer credit (utang) with reminders, item variants (flavors, colors, sizes with their own price and stock), your own categories with filters, tingi and pack prices, stock and low-stock alerts, today's menu and servings for carinderias, expenses, profit report, daily cash count, receipts, CSV export, backup and restore (one file shared with Puhunan, optional password), a backup reminder pop-up, an always-on "last backup" line and move-to-a-new-phone steps. Cashiers with PINs and roles, shifts with blind cash counts, timecards, sales by cashier. Stock counts (full or partial), adjustments with reasons, stock history, stock value, suppliers, purchase orders, recipes with ingredient deduction, EAN-13 barcode labels. Open tickets (save, split, merge), add-ons (modifiers), split payment, refunds and returns, suki points, and import of items, stock and customers from Loyverse or CSV. Optional multi-phone sync. Tagalog and English. |
| `/puhunan/` | **Puhunan** (Beta) | Product costing and pricing for home bakers and small food businesses: an ingredient and packaging list with pack sizes, prices and price history; recipes in grams, ml, cups, tablespoons, teaspoons, pieces or whole packs (½ can), converted with per-ingredient cup weights (King Arthur chart presets); yield and rejects, pieces per pack, packaging per piece/pack/batch, LPG or electric oven cost from minutes and loads, labor, other costs, and monthly overhead shared by batches. Shows cost per piece and pack, suggested price by markup or margin with sales deductions and rounding, reseller and delivery-app prices, monthly profit, break-even, a per-product savings guide, sub-recipes (doughs, frostings, fillings used inside other products, expanded in the shopping list, loops caught), monthly overhead shared equally per batch, by oven minutes or by labor hours, "Check this" warnings for likely typos and for unweighed cup measures (with the cost range), a backup reminder pop-up and an always-on "last backup" line, one backup file shared with Tinda (password optional when Tinda records are included), move-to-a-new-phone steps, persistent-storage request and install prompt, a Break-even tab (whole-business break-even from the planned sales mix with sales a month and a day, sales for a target profit, safety margin, plus a quick calculator with start-up capital payback), shopping list, printable DTI-style costing sheet, backup/restore, CSV and a Tinda import CSV. localStorage only. Tagalog and English. |
| `/hiram/` | **Hiram** | Loan calculator: the true monthly interest with fees taken out (by payments, by stated rate and fees, or a diminishing-balance installment loan with an amortization table); SSS Salary and Calamity Loan and Pag-IBIG MPL and Calamity Loan estimators; a comparison tab that ranks the loans you qualify for (SSS, Pag-IBIG, calamity loans, or an offer from an app, coop or bank) by true monthly rate; a check against the SEC limits for loans of ₱10,000 or less up to 4 months (SEC MC 14, s. 2025, from April 1, 2026) that also asks who lent the money, when, and the late penalty, and notes the BSP credit card cap (this replaced Dunong Presyo's Utang Check; presyo.dunong.org/utang/ forwards here), and a payoff planner for several loans (most expensive or smallest first). Nothing is sent; the payoff list stays in localStorage. Tagalog and English. |
| `/sahod/` | **Sahod** | Salary calculator: take-home pay after SSS (incl. MPF), PhilHealth, Pag-IBIG and BIR withholding tax (TRAIN monthly table); 13th month pay (full or prorated) with the ₱90,000 tax-free cap; 2026 contribution table with employer shares; Pag-IBIG MP2 projection (compounded or yearly payout). Rates in `sahod/rates.js`. Nothing is sent or saved. Tagalog and English. |
| `/kasama/` | **Kasama** (Beta) | Payroll for the employer side: a household with a kasambahay, or a small business. A list of workers, the SSS, PhilHealth and Pag-IBIG split per worker (including the kasambahay rules: the lower SSS bracket, the employer pays everything under ₱5,000, coverage after one month, the regional minimum wage), monthly payslips, 13th month pay from saved payslips, a Kontrata sa Paglilingkod, and remittance due dates with reminders. Records are kept in the browser (localStorage `dunong-kasama-v1`), with its own backup file (`kasama-backup-….json`, or copy as text), a restore that shows what will be replaced before replacing it, an always-on "Huling backup" line, a reminder pop-up (first notice, then after 30 days if something changed, with "Huwag nang ipaalala") and move-to-a-new-phone steps. Every stored or restored record is checked field by field (`cleanData` in `kasama/app.js`); add new fields there. Tagalog and English. **It is the partner of Sahod and has no rates of its own: it loads `/sahod/rates.js`.** |
| `/bodega/` | **Bodega** (test version, unlisted) | Inventory for groups that keep and use stock instead of selling it: companies, contractors, offices, churches. Items with stock and a minimum level per location, several locations, stock in, issue to a person, project or ministry, transfer, lend and return (with a due-back date, an overdue list, and "not coming back" for lost or broken items), adjustment with a reason, full or partial stock count, alerts for low, out and negative stock, a stock card per item, reversal by a new entry, backup file and CSV. Suppliers with payment terms; purchase orders (draft, ordered, partly received, received, closed, cancelled) with receiving into a chosen location, price history per item and an order text to copy into Messenger; payables (made when a delivery is received, or typed in) and receivables with due dates, partial payments and a due-soon and overdue list on the summary. **Steps 1 to 3 of `claude/bodega-plan.md`: one phone only, no server yet.** Records are in IndexedDB `dunong-bodega`, version 2 (`recs`: meta, locations, items, suppliers, POs, bills; `moves`: one entry per stock movement; `ents`: one entry per payment or collection). Entries are never edited, only reversed by a new entry. Stock is the sum of `moves`, a PO's received quantity is the sum of the `moves` that name it, and a bill's balance is its amount less its `ents`. The page is `noindex`, not in the sitemap and not linked from the home page until the Beta release. Tagalog and English. |

Tinda is a single HTML file with no account. All records are kept in the browser's IndexedDB
on the user's own device. Stock is never stored as a bare number: it is the sum of the stock
history (`invlog`) and the stock moves saved inside each sale, so phones can merge safely.

`tinda/index.html` holds the markup and styles and `tinda/app.js` holds the code. The page has a
Content Security Policy that forbids inline scripts, so text from imports, backups or other phones
cannot run as code even if an escaping bug slips in.

### Keeping records safe (Tinda and Puhunan)

Neither app has an account, so records live only in the browser. `shared/asenso-safe.js` is loaded by
both apps and holds the text and checks that protect them:

- **One backup file for both apps** (`asenso-backup-….json`, `{app:'dunong-asenso', puhunan, tinda}`).
  Each app reads the other's records read-only (Puhunan opens Tinda's IndexedDB without a version and
  never creates it). An optional password locks the whole file (AES-GCM, PBKDF2; same lock as Tinda's
  older password backups). Older Tinda-only and Puhunan-only files still restore.
- **Restoring:** Tinda restores its part through its own save path and, when asked, puts the Puhunan
  part back in `puhunan-v1` (Puhunan checks every field on load). Puhunan restores only its own part
  and tells the person to restore Tinda in Tinda.
- **Reminder pop-up:** a first notice once there are records, then again when the backup is old and
  records changed (Tinda: 3 days and 3 new sales/credits/expenses; Puhunan: 7 days and 3 changes),
  at most once a day ("Mamaya na"). "Huwag nang ipaalala" stops only the pop-up. Never shown over a
  panel, a dialog, the lock screen or an unfinished sale; in Tinda only to the owner or manager.
- **Always-on notes:** a "Huling backup" status line (green, yellow, red) on Tinda's Sell and Credit
  screens and above Puhunan's tabs, risk notes on the first screens, in Puhunan's Data box and FAQ,
  and "Lipat sa bagong phone" steps in both apps, linked to the guide.
- A backup made in one app that holds the other's records is noted in localStorage `asenso-bk`, so
  the other app counts it and does not nag. Tinda keeps its pop-up choices per phone in
  `tinda-bkpop`; Puhunan keeps them in `puhunan-v1.meta` (`bkAt`, `seen`, `snz`, `nopop`).

### Home-screen invite

`shared/install-card.js` is an exact copy of `assets/install-card.js` in `dunong-hub`: change it there first, then copy it to every site. Tinda shows it after the first sale, on every tab except Sell (there it would move the items under the seller's finger). Puhunan shows it on the product list once a product has a recipe. On iPhone and inside Facebook it reminds people to back up first, because records do not move to the installed app or another browser by themselves. Bump `C` in both `sw.js` files after changing it.

### Tests

`tests/run.sh` starts a local copy of the site and a local sync server, then runs the browser tests
in `tests/test_tinda.py`: selling and stock, import, tickets, refunds, staff PINs, two-phone sync
with server-side owner checks, hostile-text probes on every screen, back-button behaviour, layout at
320 px, WCAG A/AA checks, speed with 1,500 items and 30,000 sales, and the backup reminder, status line,
move-to-a-new-phone steps and the shared Tinda + Puhunan backup file (restored on a second phone, with a password). They also run on every push
(`.github/workflows/test.yml`). Pass a word to run matching tests only: `tests/run.sh staff`.

`tests/run_bodega.sh` runs the Bodega tests in `tests/test_bodega.py`: stock checked against an independent tally over 60 random movements in three locations, the everyday flows (issue, transfer, lend and return, the not-enough-stock warning, reversal), stock count, locations, purchases (suppliers, PO lines, partial receiving, the payable it makes, reopening on a reversed receipt), money (partial payments, overpaying, reversal, void, due levels, lost loans), an update from the first test version's database, backup and restore on a second phone, hostile backups and typed text, unreadable or blocked storage, speed with 3,000 items and 40,000 movements, layout at 320 px, WCAG A/AA in both languages, and offline opening. Groups: `tests/run_bodega.sh flows`. They run on pushes that touch Bodega (`.github/workflows/test-bodega.yml`).

`tests/run_puhunan.sh` runs the Puhunan tests in `tests/test_puhunan.py` against a plain local server: unit conversions (cups, spoons, pieces, whole packs), the worked cookie example to the centavo, the add-ingredient and product flow, saving across reloads, the back button, hostile-text probes, backup/restore (combined and older files), the Tinda CSV, the backup reminder pop-up and status line, layout at 320 px and WCAG A/AA checks. They run on pushes that touch Puhunan (`.github/workflows/test-puhunan.yml`).

### Multi-phone sync (optional)

`sync/` is a Cloudflare Worker with a D1 database. An owner puts a store online with a store PIN
and gets a Store ID (like `alingnena-4821`); other phones join with both. Each phone pushes changed
records in batches and pulls everything newer than its cursor. Later edits win per record; the server corrects each phone's clock and never accepts a time in the future. Staff records and store settings can only be changed from an owner phone (the phone that created the store, or one where the owner typed their PIN while online).
The deploy workflow `.github/workflows/deploy-sync.yml` creates the database, applies
`sync/migrations`, deploys the Worker and writes its URL into `SYNC_URL` in `tinda/index.html`.
It needs two repository secrets: `CLOUDFLARE_API_TOKEN` (Workers Scripts: Edit, D1: Edit) and
`CLOUDFLARE_ACCOUNT_ID`. Until `SYNC_URL` is set, the app hides the sync option. `tinda/sw.js` caches the app so it works offline,
and `tinda/manifest.webmanifest` lets it be installed on the home screen.

### Sahod and Kasama: one pair, one rates file

Sahod is for the employee (take-home pay, withholding tax, 13th month, MP2; nothing saved). Kasama is for the employer (workers, payslips, employer share, due dates; records saved in the browser). They stay separate apps and point to each other: Sahod's tool section, its take-home and Contributions results link to Kasama, and tell a kasambahay earning under ₱5,000 that the employer pays everything; Kasama's top note, Guide tab, payslip footer and footer link to Sahod. `kasama/app.js` derives every rate from `window.SAHOD_RATES` and uses the same rounding as Sahod's `peso()`.
`node tests/payroll_parity.mjs` (no browser) runs Sahod's `sssFor`, `phFor` and `piFor` against Kasama's `contrib` for every peso from ₱1 to ₱40,000 and beyond, checks that changing a rate moves both apps, and that no rate is typed in Kasama's code.

`tests/run_kasama.sh` runs that parity check and then the Kasama browser tests in `tests/test_kasama.py`, in seven groups: **accuracy** (every peso from ₱1 to ₱40,000 for a kasambahay and an employee against independent Python, then the People, Pay, Summary and Dues screens to the centavo), **rules** (due dates for six kinds of employer over five years, coverage after one month, 13th month, minimum wage by date, anniversaries, quarterly SSS), **leaving** (prorated last month, final pay for every reason, short service, the statement and certificate, dues after leaving), **reliability** (hostile text, odd amounts, ten kinds of broken stored records, storage blocked, nothing sent), **backup** (file download, restore on a new phone, confirm before replacing, junk refused, the reminder and the always-on line), **ui** (320/768/1280 px, light and dark, both languages, WCAG A/AA, and the ten kasambahay guides) and **ux** (links, language, contract, printing, page quality). Run one group with `tests/run_kasama.sh rules`. The browser clock is fixed to 2026-12-23. They run on pushes that touch Kasama or the shared rates (`.github/workflows/test-kasama.yml`).

Kasama also handles a worker who leaves: an end date on the person prorates the last month, stops dues after it, and opens a final pay card on the Pay tab (unpaid wages, 13th month pay up to the last day, the Sec. 32 indemnity or forfeiture for a kasambahay, other amounts, cash advance), with a printable final pay statement and certificate of employment (`finalPay` in `kasama/app.js`; the `leaving` test group).

Kasama's backup file is its own (it holds people's names and wages) and is not part of the Tinda + Puhunan backup file.

### Hiram tests

`tests/run_hiram.sh` runs the browser tests in `tests/test_hiram.py`: the loan math checked against independent Python and against SSS and Pag-IBIG's published examples, each tab's results on the page, the Compare ranking, the payoff plan, deep links, language, layout at 320 px in light and dark mode, and WCAG A/AA. The browser clock is fixed so SSS advance interest is the same on every run. They run on every push that touches Hiram (`.github/workflows/test-hiram.yml`). Pass a word to run matching tests only: `tests/run_hiram.sh compare`.

`tests/run_sahod.sh` runs the Sahod browser tests in `tests/test_sahod.py`, in five groups: **accuracy** (SSS, PhilHealth, Pag-IBIG and BIR tax checked for every peso from ₱0 to ₱40,000 against independent Python, and pinned to the guide and FAQ examples: ₱20,000 → ₱18,300, ₱35,000 → ₱30,473.70, the 2026 contribution table, the 13th month examples, MP2 ₱1,000 a month → ₱71,842), **reliability** (fuzzed and hostile input, no NaN or negative amounts, nothing sent or saved, works with storage blocked, speed on a slow phone, links), **intelligence** (MPF, kinsenas, minimum wage, daily-wage typo, prorating, tax on bonuses above ₱90,000, MP2 minimum and rate typos, the Nov 1–Dec 24 13th month season), **ui** (320/768/1280 px, light and dark, both languages, WCAG A/AA, tap sizes) and **ux** (deep links, keyboard, language toggle, hints, page quality). Run one group with `tests/run_sahod.sh accuracy`; `SHOTS=folder` saves screenshots. They run on every push that touches Sahod (`.github/workflows/test-sahod.yml`). Warnings (not failures) flag rates not checked in 45 days and a 13th month deadline from a past year.

## Release status (2026-12-16)

- **Released:** Sahod and Hiram. Dunong Asenso is linked from the dunong.org home, About, Guides and Privacy pages (repo `marcabisado/dunong-hub`).
- **Beta:** Tinda, Puhunan and Kasama (added 2026-12-23). A yellow BETA badge and a short "Beta pa ito" note with a feedback link appear on the Asenso home cards, each app's welcome/hero, and Tinda's app header. Remove them when the apps leave beta.
- **Done for beta:** backup warnings (reminder pop-up with "Huwag nang ipaalala", always-on last-backup line, risk notes, "Lipat sa bagong phone" steps and guide), see "Keeping records safe" above. Still open: a trial with real stores.

## Loan rates

Every rate Hiram uses lives in `hiram/rates.js`, and every payroll rate Sahod uses lives in `sahod/rates.js`. Kasama loads the same `sahod/rates.js` (it also holds the kasambahay rules and regional minimum wages), so Sahod and Kasama are updated in one place; `node tests/payroll_parity.mjs` checks that the two apps give the same contributions for every peso. `RATES.md` lists each value, its official source, and every guide that repeats it. A monthly scheduled check compares them with the official sources.

## Guides

Topics: running a small store (Tinda), backing up Tinda and Puhunan and moving to a new phone (hand-written HTML, linked from both apps), costing and pricing for food businesses (linked from Puhunan), online loans, SSS and Pag-IBIG loans, and debt (linked from Hiram); pay, 13th month pay, contributions and MP2 (linked from Sahod); paying a kasambahay, kasambahay contributions and due dates, kasambahay minimum wage by region, the kasambahay contract, and final pay when a kasambahay leaves (5 guides, TL + EN, linked from Kasama; built by `tools/guides/kas_gen.py` from `kas_content.py`, with every figure computed from `sahod/rates.js`); and financial literacy (16 guides, TL + EN, added 2026-12-17): budget and savings (emergency fund, saving on a small income, daily or irregular income, 50-30-20 and other budget methods), where to put savings (a where-to-put-it guide, MP2 vs digital bank vs time deposit vs RTB with worked scenarios, digital banks, RTBs, UITFs and stocks, PERA, savings and inflation), and protecting your money (investment scams, safe paluwagan, insurance basics, PhilHealth benefits 2026, what to do if scammed via GCash or a bank). These are linked from the home page section "Ipon at proteksyon ng pera". Every guide ends with a References list.

Tagalog at `/guides/<slug>/`, English at `/guides/en/<slug>/`, linked with `hreflang`.
Each page has Article, BreadcrumbList and FAQPage structured data.

## App icons

Tinda (sari-sari store), Puhunan (cupcake with ₱), Sahod (pay envelope) and Hiram (hand with a coin) have their own home-screen icons, drawn by `python3 tools/app_icons.py`. The files sit in each app's folder; the Android `maskable` one has no lamp badge because Android would cut it off. Bump `C` in the app's `sw.js` after changing them.

## Share images

Each app has its own Facebook/Messenger preview (1200×630): `og-sahod.png`, `og-hiram.png`, `og-puhunan.png`, `og-tinda.png`, `og-kasama.png`, and `og.png` for the home page and general guides. Make them with `python3 tools/og_images.py` (needs `pip install cairocffi` and the Inter fonts). `tools/set_og.py` points every page, guides included, at its app's image; the guide generators run it at the end. Add a new guide's slug to the right group in `set_og.py`. After changing an image, paste the page link into Facebook's Sharing Debugger and press "Scrape Again", because Facebook keeps old previews for a while.

## Hosting

GitHub Pages from `main` (root), custom domain in `CNAME` (`asenso.dunong.org`).
Brand color `#1b6b3a`.

## License

Free to use and share. Keep the visible "Made by Dunong" credit and do not sell it. See `LICENSE`.
