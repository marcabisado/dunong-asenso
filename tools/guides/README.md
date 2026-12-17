# Guide and Hiram page generator

Builds `hiram/index.html` and the loan guides (online loans, SSS, Pag-IBIG, calamity loans), Tagalog and English.
Text lives in `content.py`; the Hiram page in `hiram_page.py`.

    python3 tools/guides/gen.py .

The costing and pricing guides linked from Puhunan (7 guides, TL + EN) are built by a separate script; text lives in `costing_content.py`:

    python3 tools/guides/costing_gen.py .

The store guides (Tinda, pricing, inventory and others) are plain HTML files and are edited by hand.

The financial literacy guides (16 guides, TL + EN: budget and savings, where to put savings, protecting your money) are built by
`pera_gen.py`. References live in `pera_refs.py` (government sources are listed first on each page), text in `pera_ipon.py`,
`pera_saan.py` and `pera_proteksyon.py`, and the short search-result titles and descriptions in `pera_seo.py`:

    python3 tools/guides/pera_gen.py .

These guides repeat figures that change: the MP2 dividend (7.12% for 2025), digital bank rates (November 2026), RTB 32
(6.875%), inflation (7.4% in November 2026), and PhilHealth benefits. Update them when the source changes, re-run the
script, and check the scenario tables in `pera_saan.py` (computed the same way as Sahod's MP2 calculator).
`NO_POST=1` skips the Dunong bar and share-image steps; those steps also shorten long descriptions on other pages,
so revert unrelated files before committing.

