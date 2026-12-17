#!/usr/bin/env python3
"""Recomputes the worked figures in the financial literacy guides and checks that each one appears in the text.
Run after changing a rate: python3 tools/guides/pera_check.py   (exit code 1 if a figure is missing)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
GUIDES = []
for f in ('pera_ipon.py', 'pera_saan.py', 'pera_proteksyon.py'):
    exec(open(os.path.join(HERE, f)).read())
TEXT = ' '.join(g[l]['body'] + ' '.join(a for _, a in g[l]['faq']) for g in GUIDES for l in ('tl', 'en'))

def sim(m=0, once=0, rate=0.0, years=5):
    """Same method as Sahod's MP2 calculator: dividend credited yearly, monthly deposits earn for the months they are in."""
    bal = 0
    for y in range(1, years + 1):
        d = bal * rate
        if y == 1 and once:
            d += once * rate; bal += once
        d += sum(m * rate * (12 - mo) / 12 for mo in range(12))
        bal += 12 * m + d
    return bal

def peso(x): return '₱{:,.0f}'.format(round(x))
NET = lambda gross: gross * 0.8          # 20% final tax on deposit and RTB interest (CMEPA)
checks = {
    'MP2 ₱1,000/mo, 7.12%': peso(sim(1000, 0, 0.0712)),
    'savings ₱1,000/mo, 3.5% gross': peso(sim(1000, 0, NET(0.035))),
    'TD ₱1,000/mo, 6% gross': peso(sim(1000, 0, NET(0.06))),
    'MP2 ₱50,000, 7.12%': peso(sim(0, 50000, 0.0712)),
    'MP2 ₱50,000, 5.5%': peso(sim(0, 50000, 0.055)),
    'TD ₱50,000, 6% gross': peso(sim(0, 50000, NET(0.06))),
    'savings ₱50,000, 3.5% gross': peso(sim(0, 50000, NET(0.035))),
    'RTB 32 ₱50,000 per quarter': '₱{:,.2f}'.format(50000 * NET(0.06875) / 4),
    'RTB 32 ₱100,000 per quarter': '₱{:,.0f}'.format(100000 * NET(0.06875) / 4),
    'RTB 32 ₱50,000 over 2.5 years': peso(50000 * NET(0.06875) * 2.5),
    '₱100,000 after 5 years at 4% inflation': peso(100000 / 1.04 ** 5),
    '₱100,000 after 5 years at 5.8% inflation': peso(100000 / 1.058 ** 5),
    '₱100,000 after 5 years at 7.4% inflation': peso(100000 / 1.074 ** 5),
    '52-week ipon challenge': peso(sum(10 * w for w in range(1, 53))),
    'life cover example': peso(180000 * 10 + 200000 - 50000),
    'tax-equivalent of MP2': '{:.1f}%'.format(7.12 / 0.8),
}
bad = 0
for name, fig in checks.items():
    ok = fig in TEXT
    bad += not ok
    print(('ok   ' if ok else 'MISSING ') + name + ': ' + fig)
sys.exit(1 if bad else 0)
