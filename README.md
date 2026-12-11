# Dunong Asenso

Free tools and guides for business, savings and money, for Filipinos.
Live at **https://asenso.dunong.org** · Part of [Dunong](https://dunong.org).

## Apps

| Path | App | What it does |
|---|---|---|
| `/tinda/` | **Dunong Tinda** | Free POS for sari-sari stores, carinderias, online sellers and other small businesses: fast selling with change, cash/GCash/Maya, customer credit (utang) with reminders, tingi and pack prices, stock and low-stock alerts, today's menu and servings for carinderias, expenses, profit report, daily cash count, receipts, CSV export, backup and restore. Tagalog and English. |

Dunong Tinda is a single HTML file with no server and no account. All records are kept in the
browser's IndexedDB on the user's own device. `tinda/sw.js` caches the app so it works offline,
and `tinda/manifest.webmanifest` lets it be installed on the home screen.

## Guides

Tagalog at `/guides/<slug>/`, English at `/guides/en/<slug>/`, linked with `hreflang`.
Each page has Article, BreadcrumbList and FAQPage structured data.

## Hosting

GitHub Pages from `main` (root), custom domain in `CNAME` (`asenso.dunong.org`).
Brand color `#48b327`.

## License

Free to use and share. Keep the visible "Made by Dunong" credit and do not sell it. See `LICENSE`.
