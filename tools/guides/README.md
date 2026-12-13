# Guide and Hiram page generator

Builds `hiram/index.html` and the loan guides (online loans, SSS, Pag-IBIG, calamity loans), Tagalog and English.
Text lives in `content.py`; the Hiram page in `hiram_page.py`.

    python3 tools/guides/gen.py .

The costing and pricing guides linked from Puhunan (7 guides, TL + EN) are built by a separate script; text lives in `costing_content.py`:

    python3 tools/guides/costing_gen.py .

The store guides (Tinda, pricing, inventory and others) are plain HTML files and are edited by hand.
