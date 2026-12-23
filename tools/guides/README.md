# Guide and Hiram page generator

Builds `hiram/index.html` and the loan guides (online loans, SSS, Pag-IBIG, calamity loans), Tagalog and English.
Text lives in `content.py`; the Hiram page in `hiram_page.py`.

    python3 tools/guides/gen.py .

The costing and pricing guides linked from Puhunan (7 guides, TL + EN) are built by a separate script; text lives in `costing_content.py`:

    python3 tools/guides/costing_gen.py .

The store guides (Tinda, pricing, inventory and others) are plain HTML files and are edited by hand.

The financial literacy guides (24 guides, TL + EN: budget and savings, where to put savings, protecting your money, getting out of debt) are built by
`pera_gen.py`. References live in `pera_refs.py` (government sources are listed first on each page), text in `pera_ipon.py`,
`pera_saan.py`, `pera_proteksyon.py` and `pera_utang.py`, and the short search-result titles and descriptions in `pera_seo.py`:

    python3 tools/guides/pera_gen.py .

These guides repeat figures that change: the MP2 dividend (7.12% for 2025), digital bank rates (November 2026), RTB 32
(6.875%), inflation (7.4% in November 2026), and PhilHealth benefits. Update them when the source changes, re-run the
script, and check the scenario tables in `pera_saan.py` (computed the same way as Sahod's MP2 calculator).
`NO_POST=1` skips the Dunong bar and share-image steps; those steps also shorten long descriptions on other pages,
so revert unrelated files before committing.


The 8 debt guides ("Paglaya sa utang", `pera_utang.py`) write links to other guides as `{G:tagalog-slug|link text}`; the file turns
them into Tagalog or English URLs and stops with an error if a slug is unknown. Each guide sets its own `date`.
`python3 tools/guides/utang_check.py` recomputes their worked examples (snowball vs avalanche, the credit card minimum trap,
consolidation) and fails if a figure is missing from the text. Figures that can change: the BSP credit card caps (3% a month,
1.5% installment add-on, ₱300 cash advance fee, Circular 1242), the CIC/CIBI credit report fee (₱235), and the ₱1,000,000
small claims limit.

The kasambahay guides linked from Kasama (5 guides, TL + EN) are built by `kas_gen.py`; text and references live in `kas_content.py`.
Every peso figure and the minimum-wage table are computed from `sahod/rates.js`, so run it again after a rate or wage-order change:

    python3 tools/guides/kas_gen.py .

It also adds the guides' cards to `/guides/` and `/guides/en/` and their sitemap entries. The Dunong bar step at the end can touch
other pages; revert unrelated files before committing.

The government loan guides (10 guides, TL + EN: every government loan, SSS LoanLite/Emergency/Pension, GSIS, Pag-IBIG housing,
business loans, farmer loans, LGU loans, letter templates, business plan template, requirements checklist) are built by
`gob_gen.py` (same layout as `pera_gen.py`). Text: `gob_utang.py` (hub), `gob_sss.py`, `gob_gsis.py`, `gob_pagibig.py`,
`gob_negosyo.py`, `gob_saka.py`, `gob_lgu.py`, `gob_tpl.py`, `gob_check.py`. References and search titles: `gob_refs.py`.
Letters and the business plan live in `gob_tpl_data.py`, which also feeds the Word downloads in `guides/files/`:

    python3 tools/guides/gob_gen.py .
    node tools/guides/gob_docx.js .     # needs the docx npm package; reads /tmp/gob_tpl.json written by gob_gen.py

Rates and what to recheck are listed in RATES.md ("Government loan guides"). The Pag-IBIG promo rates end on 2026-12-31.
As with the other generators, revert unrelated pages that the Dunong bar step changes before committing.

Internal links between guide groups: `crosslinks.py` holds "Basahin din / Read next" paragraphs keyed by Tagalog slug, added
at the end of a guide's body by gen.py, pera_gen.py and costing_gen.py. Hand-made pages (5-6, sari-sari store, ihiwalay ang
pera, online selling) have the same paragraph in their HTML. The government loan guides link out inline in their text.
