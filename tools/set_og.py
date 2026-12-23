"""Point each page's share image (og:image and twitter:image) at its app's preview.

Run from the repo root: python3 tools/set_og.py   (the guide generators also call apply_all at the end)
Images are made by tools/og_images.py. Pages not listed here use og.png (the whole Asenso section).
"""
import os, re, sys

BASE = "https://asenso.dunong.org/"
GROUPS = {
    "og-sahod.png": ["sahod", "arawang-sahod-sa-buwanang-sahod", "budget-ng-sahod-kada-kinsenas", "kaltas-sa-sahod",
                     "minimum-wage-2026", "paano-kuwentahin-ang-13th-month-pay", "pag-ibig-mp2", "sss-maternity-benefit",
                     "sss-philhealth-pag-ibig-contribution", "sss-retirement-pension",
                     "daily-rate-to-monthly-salary", "semi-monthly-budget-tithe-and-savings", "how-to-compute-13th-month-pay",
                     "minimum-wage-2026-by-region", "pag-ibig-mp2-savings-guide", "salary-deductions-and-take-home-pay",
                     "sss-maternity-benefit-guide", "sss-philhealth-pag-ibig-contributions-2026", "sss-retirement-pension-guide"],
    "og-hiram.png": ["hiram", "5-6-tunay-na-interes", "calamity-loan-sss-at-pag-ibig", "hinaharass-ng-online-lending-app",
                     "paano-makaalis-sa-utang-sa-online-loan", "paano-malaman-kung-legit-ang-online-lending-app",
                     "pag-ibig-multi-purpose-loan", "saan-pinakamura-mangutang", "sss-salary-loan", "tunay-na-interes-ng-online-loan",
                     "5-6-lending-true-interest", "cheapest-way-to-borrow-money-philippines", "how-to-check-if-an-online-lending-app-is-legit",
                     "how-to-get-out-of-online-loan-debt", "online-lending-app-harassment-your-rights", "pag-ibig-multi-purpose-loan-guide",
                     "sss-and-pag-ibig-calamity-loan-guide", "sss-salary-loan-guide", "true-cost-of-online-loans",
                     "lahat-ng-pautang-ng-gobyerno-2026", "government-loans-philippines-2026", "sss-loanlite-emergency-at-pension-loan", "sss-loanlite-emergency-and-pension-loans", "mga-loan-ng-gsis-2026", "gsis-loans-2026-guide", "pag-ibig-housing-loan-at-4ph", "pag-ibig-housing-loan-2026-guide", "pautang-pang-negosyo-ng-gobyerno", "government-business-loans-philippines", "pautang-para-sa-magsasaka-at-mangingisda", "farmer-and-fisherfolk-loans-philippines", "pautang-ng-lgu-at-city-hall", "lgu-and-city-hall-loans-philippines", "template-ng-sulat-para-sa-loan", "loan-request-letter-templates", "simpleng-business-plan-para-sa-loan", "simple-business-plan-template-for-loans", "checklist-ng-requirements-sa-loan", "government-loan-requirements-checklist"],
    "og-puhunan.png": ["puhunan", "break-even-ng-food-business", "costing-ng-leche-flan", "gastos-at-tubo-ng-carinderia",
                       "gastos-sa-lpg-at-kuryente-sa-pagluluto", "markup-vs-margin-presyo-ng-produkto", "paano-gamitin-ang-puhunan",
                       "paano-mag-costing-ng-produktong-pagkain", "paano-tipirin-ang-production-ng-maliit-na-food-business",
                       "sukat-at-conversion-sa-pagbe-bake",
                       "baking-measurements-cups-to-grams", "break-even-for-small-food-business", "carinderia-food-costing-and-profit",
                       "how-to-cost-a-food-product", "how-to-lower-production-costs-small-food-business", "how-to-use-puhunan",
                       "leche-flan-costing", "lpg-and-electricity-cost-per-batch", "markup-vs-margin-pricing-food-products"],
    "og-tinda.png": ["tinda", "bilang-ng-stock-at-supplier", "bir-para-sa-sari-sari-store", "cashier-pin-at-shift",
                     "paano-gamitin-ang-dunong-tinda", "paano-mag-backup-at-lumipat-sa-bagong-phone", "paano-maglista-ng-utang",
                     "paano-magsimula-ng-sari-sari-store", "presyo-at-patong-sa-sari-sari-store", "simpleng-imbentaryo-sa-tindahan",
                     "back-up-and-move-to-a-new-phone", "bir-registration-for-sari-sari-stores", "cashiers-pins-and-shifts",
                     "how-to-start-a-sari-sari-store", "how-to-use-dunong-tinda", "managing-customer-credit-utang",
                     "pricing-and-markup-for-sari-sari-stores", "simple-inventory-for-small-stores", "stock-count-adjustments-and-suppliers"],
}
GROUPS["og-kasama.png"] = ["kasama", "paano-magpasahod-ng-kasambahay", "sss-philhealth-pag-ibig-ng-kasambahay", "minimum-wage-ng-kasambahay",
                           "kontrata-ng-kasambahay", "pag-alis-ng-kasambahay-huling-sahod", "how-to-pay-a-kasambahay",
                           "kasambahay-sss-philhealth-pag-ibig-contributions", "kasambahay-minimum-wage-by-region",
                           "kasambahay-employment-contract", "kasambahay-final-pay-and-termination"]
BY_SLUG = {slug: img for img, slugs in GROUPS.items() for slug in slugs}
OG = re.compile(r'(<meta property="og:image" content=")https://asenso\.dunong\.org/og[-a-z]*\.png(")')
TW = re.compile(r'(<meta name="twitter:image" content=")https://asenso\.dunong\.org/og[-a-z]*\.png(")')


def image_for(rel_path):
    parts = rel_path.replace("\\", "/").split("/")
    slug = parts[-2] if len(parts) >= 2 else ""
    return BY_SLUG.get(slug, "og.png")


def apply_all(root="."):
    changed = 0
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if not d.startswith(".") and d not in ("node_modules", "tests", "tools", "sync")]
        for f in fn:
            if f != "index.html":
                continue
            p = os.path.join(dp, f)
            s = open(p, encoding="utf-8").read()
            img = BASE + image_for(os.path.relpath(p, root))
            t = OG.sub(lambda m: m.group(1) + img + m.group(2), s)
            t = TW.sub(lambda m: m.group(1) + img + m.group(2), t)
            if t != s:
                open(p, "w", encoding="utf-8").write(t)
                changed += 1
    return changed


if __name__ == "__main__":
    print("pages updated:", apply_all(sys.argv[1] if len(sys.argv) > 1 else "."))
